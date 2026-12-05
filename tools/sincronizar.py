"""Sincroniza un episodio con su narración (anclas de palabra -> segundos).

Uso:  python tools/sincronizar.py episodios/EP01-introduccion [--cola 2.4]

Lee assets/audio/narracion.tiempos.json y:
  1. index.html: data-start/data-duration de cada escena (host con id = nombre de escena del guion),
     duración total (voz + cola), marco, subtítulos y audio.
  2. compositions/<escena>.html: reescribe la línea `const T = {...};` a partir de
     `const ANCLAS = {...};`. Sintaxis de un ancla: "palabra", "palabra@2" (2.ª aparición en la
     escena), con desfase opcional "+0.2" / "-0.15". Añade T.dur (duración de la escena) y
     T.fin (momento de iniciar la salida, dur - 0.33).
  3. compositions/marco.html: `const TOTAL = ...;`
"""

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path


def norm(t: str) -> str:
    t = unicodedata.normalize("NFC", t.lower())
    return re.sub(r"[^a-z0-9áéíóúüñ]", "", t)


def resolver(ancla: str, palabras: list[dict], inicio: float, escena: str) -> float:
    m = re.fullmatch(r"(.+?)(?:@(\d+))?([+-]\d+(?:\.\d+)?)?", ancla.strip())
    if not m:
        sys.exit(f"Ancla inválida en {escena}: {ancla!r}")
    palabra, n, desfase = norm(m.group(1)), int(m.group(2) or 1), float(m.group(3) or 0)
    hits = [w for w in palabras if norm(w["texto"]) == palabra]
    if len(hits) < n:
        sys.exit(f"[{escena}] la palabra {palabra!r} aparece {len(hits)} vez/veces; se pidió la #{n}")
    return round(max(0.0, hits[n - 1]["inicio"] - inicio + desfase), 3)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("episodio", type=Path)
    ap.add_argument("--cola", type=float, default=2.4, help="segundos tras la última palabra")
    a = ap.parse_args()
    ep = a.episodio
    datos = json.loads((ep / "assets/audio/narracion.tiempos.json").read_text(encoding="utf-8"))
    escenas = datos["escenas"]
    total = round(datos["duracion"] + a.cola, 2)

    # --- index.html ---
    idx = ep / "index.html"
    html = idx.read_text(encoding="utf-8")
    # Portada de la serie (tools/intro.py): todo lo narrado se retrasa INTRO segundos
    mi = re.search(r'<div id="intro"[^>]*?data-duration="([\d.]+)"', html, re.S)
    intro = float(mi.group(1)) if mi else 0.0

    def fijar(html: str, id_: str, start: float, dur: float) -> str:
        pat = re.compile(r'(<(?:div|audio)\s[^>]*?id="' + re.escape(id_) + r'"[^>]*>)', re.S)
        m = pat.search(html)
        if not m:
            sys.exit(f"No encuentro el elemento id={id_} en index.html")
        tag = m.group(1)
        tag2 = re.sub(r'data-start="[^"]*"', f'data-start="{start:g}"', tag)
        tag2 = re.sub(r'data-duration="[^"]*"', f'data-duration="{dur:g}"', tag2)
        return html[: m.start(1)] + tag2 + html[m.end(1):]

    for i, e in enumerate(escenas):
        ini = 0.0 if i == 0 else e["inicio"]
        fin = escenas[i + 1]["inicio"] if i + 1 < len(escenas) else total
        e["slot"] = (round(ini, 2), round(fin - ini, 2))
        html = fijar(html, e["id"], round(e["slot"][0] + intro, 2), e["slot"][1])
    html = fijar(html, "root", 0, round(total + intro, 2))
    html = fijar(html, "marco", intro, total)
    html = fijar(html, "subtitulos", intro, total)
    html = fijar(html, "narracion", intro, round(datos["duracion"], 2))
    idx.write_text(html, encoding="utf-8")

    # --- escenas ---
    for e in escenas:
        f = ep / "compositions" / f"{e['id']}.html"
        src = f.read_text(encoding="utf-8")
        m = re.search(r"const ANCLAS = (\{.*?\});", src, re.S)
        if not m:
            sys.exit(f"{f.name}: falta `const ANCLAS = {{...}};`")
        anclas = json.loads(m.group(1))
        pal = [w for w in datos["palabras"] if w["escena"] == e["id"]]
        t = {k: resolver(v, pal, e["slot"][0], e["id"]) for k, v in anclas.items()}
        t["dur"] = e["slot"][1]
        t["fin"] = round(e["slot"][1] - 0.33, 3)
        nueva = "const T = " + json.dumps(t) + ";"
        src, n = re.subn(r"const T = \{.*?\};", nueva, src, count=1, flags=re.S)
        if n != 1:
            sys.exit(f"{f.name}: falta `const T = {{}};`")
        f.write_text(src, encoding="utf-8")
        print(f"  {e['id']:<14} {e['slot'][0]:7.2f} +{e['slot'][1]:6.2f}  {len(anclas)} anclas")

    marco = ep / "compositions" / "marco.html"
    if marco.exists():
        s = marco.read_text(encoding="utf-8")
        s = re.sub(r"const TOTAL = [\d.]+;", f"const TOTAL = {total};", s)
        marco.write_text(s, encoding="utf-8")
    final = round(total + intro, 2)
    print(f"OK duración total {final} s (portada {intro} s + voz {datos['duracion']} s + cola {a.cola} s)")
    if final > 180:
        print(f"AVISO: {final} s supera el tope de 180 s (CLAUDE.md §2)")


if __name__ == "__main__":
    main()
