"""Genera la voz en off de un episodio con edge-tts en UN SOLO bloque continuo.

Uso:
    python tools/narracion.py guion/EP01_narracion.txt episodios/EP01-introduccion/assets/audio/narracion.mp3
    python tools/narracion.py guion.txt salida.mp3 --voz es-US-AlonsoNeural --velocidad +2% --tono -2Hz

Formato del guion:
    ## nombre-escena        marca dónde empieza una escena (no produce silencio ni corte)
    # nota                  nota de dirección, no se narra
    cualquier otra línea    texto narrado

Todo el texto narrado se envía a edge-tts en una única llamada: las pausas salen de la
puntuación natural (comas, puntos, dos puntos). Nunca se sintetizan ni concatenan fragmentos.
Cada palabra devuelta por edge-tts (WordBoundary) se asigna a su escena por orden de aparición.

Produce:
    <salida>.mp3            narración completa (montada en index.html como <audio id="narracion">)
    <salida>.tiempos.json   {"duracion", "escenas":[{id,inicio,fin,texto}], "palabras":[{texto,inicio,fin,escena}]}
                            en segundos, para sincronizar animaciones y subtítulos con la voz.
"""

import argparse
import asyncio
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

import edge_tts

VOZ_POR_DEFECTO = "es-US-AlonsoNeural"
# Voz HeyGen elegida por el usuario el 2026-12-14 (más natural que edge-tts): Hernando, a velocidad normal (el 5 % sonaba acelerado en el episodio completo).
HERNANDO = "808183ead2aa4d57a4b5f432808bc73e"
HEYGEN_TTS = Path.home() / ".claude" / "skills" / "media-use" / "audio" / "scripts" / "heygen-tts.mjs"
VELOCIDAD_MAX = 5  # % — ritmo humano natural, nunca acelerar artificialmente
TICKS = 10_000_000  # edge-tts expresa offset/duración en unidades de 100 ns


def leer_escenas(ruta: Path) -> list[dict]:
    escenas, actual = [], None
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        l = linea.strip()
        if l.startswith("##"):
            actual = {"id": l.lstrip("#").strip(), "lineas": []}
            escenas.append(actual)
        elif l and not l.startswith("#"):
            if actual is None:
                actual = {"id": "escena-1", "lineas": []}
                escenas.append(actual)
            actual["lineas"].append(l)
    return [{"id": e["id"], "texto": " ".join(e["lineas"])} for e in escenas if e["lineas"]]


def norm(t: str) -> str:
    t = unicodedata.normalize("NFC", t.lower())
    return re.sub(r"[^a-z0-9áéíóúüñ]", "", t)


def duracion(mp3: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp3)],
        capture_output=True, text=True, check=True,
    )
    return float(out.stdout.strip())


async def sintetizar(texto: str, mp3: Path, voz: str, velocidad: str, tono: str) -> list[dict]:
    com = edge_tts.Communicate(texto, voz, rate=velocidad, pitch=tono, boundary="WordBoundary")
    palabras = []
    with mp3.open("wb") as f:
        async for t in com.stream():
            if t["type"] == "audio":
                f.write(t["data"])
            elif t["type"] == "WordBoundary":
                ini = t["offset"] / TICKS
                palabras.append({"texto": t["text"], "inicio": ini, "fin": ini + t["duration"] / TICKS})
    return palabras


def sintetizar_heygen(texto: str, mp3: Path, voz: str, velocidad: str) -> list[dict]:
    """Una sola llamada a HeyGen (bloque continuo), con marcas por palabra."""
    v = 1 + int(re.fullmatch(r"([+-]\d+)%", velocidad).group(1)) / 100
    txt, js = mp3.with_suffix(".txt"), mp3.with_suffix(".words.json")
    txt.write_text(texto, encoding="utf-8")
    subprocess.run(["node", str(HEYGEN_TTS), "--voice", voz, "--lang", "es", "--speed", f"{v:g}", "-o", str(mp3),
                    "--words", str(js), str(txt)], check=True)
    w = json.loads(js.read_text(encoding="utf-8")); w = w.get("words", w) if isinstance(w, dict) else w
    txt.unlink(); js.unlink()
    return [{"texto": x["text"], "inicio": x["start"], "fin": x["end"]} for x in w if norm(x["text"])]


def asignar_escenas(escenas: list[dict], palabras: list[dict]) -> None:
    """Etiqueta cada palabra con su escena recorriendo el guion token a token."""
    tokens = []  # (token normalizado, escena) en el orden del texto
    for e in escenas:
        tokens += [(norm(w), e["id"]) for w in e["texto"].split() if norm(w)]
    i = 0
    for p in palabras:
        n = norm(p["texto"])
        # avanza hasta el token que coincide (edge-tts puede unir/separar alguna palabra)
        j = i
        while j < len(tokens) and tokens[j][0] != n and not (n and tokens[j][0].startswith(n)):
            j += 1
        if j < len(tokens) and j - i <= 3:
            i = j
        p["escena"] = tokens[min(i, len(tokens) - 1)][1]
        if i < len(tokens) and tokens[i][0] == n:
            i += 1


async def generar(guion: Path, salida: Path, voz: str, velocidad: str, tono: str, motor: str = "edge") -> None:
    escenas = leer_escenas(guion)
    salida.parent.mkdir(parents=True, exist_ok=True)
    texto = " ".join(e["texto"] for e in escenas)
    if motor == "heygen":
        palabras = sintetizar_heygen(texto, salida, voz, velocidad)
    else:
        palabras = await sintetizar(texto, salida, voz, velocidad, tono)
    asignar_escenas(escenas, palabras)

    total = duracion(salida)
    info = []
    for e in escenas:
        pal = [p for p in palabras if p["escena"] == e["id"]]
        if not pal:
            sys.exit(f"La escena {e['id']} no recibió palabras: revisa el guion")
        info.append({"id": e["id"], "inicio": round(pal[0]["inicio"], 3), "fin": round(pal[-1]["fin"], 3), "texto": e["texto"]})
    todas = [{"texto": p["texto"], "inicio": round(p["inicio"], 3), "fin": round(p["fin"], 3), "escena": p["escena"]} for p in palabras]
    tiempos = salida.with_suffix(".tiempos.json")
    tiempos.write_text(
        json.dumps({"duracion": round(total, 3), "voz": voz, "velocidad": velocidad,
                    "escenas": info, "palabras": todas}, ensure_ascii=False, indent=1),
        encoding="utf-8",
    )
    n_pal = len(texto.split())
    print(f"OK {salida} ({total:.2f} s, {len(escenas)} escenas, {n_pal} palabras en el guion, voz {voz} {velocidad})")
    for e in info:
        print(f"  {e['id']:<14} {e['inicio']:7.2f} -> {e['fin']:7.2f}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("guion", type=Path)
    p.add_argument("salida", type=Path)
    p.add_argument("--motor", choices=["edge", "heygen"], default="heygen",
                   help="heygen (por defecto desde 2026-12-14, voz Hernando) o edge (Alonso, la voz original)")
    p.add_argument("--voz", default=None)
    p.add_argument("--velocidad", default=None)
    p.add_argument("--tono", default="-2Hz")
    a = p.parse_args()
    a.voz = a.voz or (HERNANDO if a.motor == "heygen" else VOZ_POR_DEFECTO)
    a.velocidad = a.velocidad or ("+0%" if a.motor == "heygen" else "+2%")
    m = re.fullmatch(r"([+-]\d+)%", a.velocidad)
    if not m or not 0 <= int(m.group(1)) <= VELOCIDAD_MAX:
        sys.exit(f"--velocidad debe estar entre +0% y +{VELOCIDAD_MAX}% (ritmo natural). Ajusta el guion, no la velocidad.")
    asyncio.run(generar(a.guion, a.salida, a.voz, a.velocidad, a.tono, a.motor))


if __name__ == "__main__":
    main()
