"""Llena la carpeta de OneDrive "Publicar esta semana" para publicar desde el teléfono.

Uso:  python tools/semana_publicar.py            (usa la SEMANA de abajo)
Cada día es una carpeta "N - Día DD mes"; dentro, por publicación y en orden de hora:
    "1 CLIP 12h YouTube Facebook - C02-EP05.mp4"  (clip corto de mediodía, renders/clips-mediodia/)
    "2 VIDEO 19h Las 4 redes - EP16.mp4"          (episodio)   "2 VIDEO ... - INTRO-cap2.mp4" (introducción)
  y junto a cada video: "- TEXTO.txt", "- TITULO.txt" (salvo TikTok) y "- PORTADA.jpg" si existe.
TEXTO = post completo: se pega en TikTok, Instagram y Facebook, y en YouTube va en Descripción.
PORTADA = imagen para elegir como portada en las redes que lo permiten (TikTok, Reels; Shorts si el canal lo deja).
La carpeta se reemplaza entera cada vez que se prepara una semana nueva (la anterior se borra).
Los textos salen de *-post.txt (primera línea = título). Se puede volver a correr: reemplaza.
"""
import argparse
import shutil
import time
from pathlib import Path

RENDERS = Path("renders")
CLIPS = RENDERS / "clips-mediodia"
DEST = Path.home() / "OneDrive" / "Publicar esta semana"
REDES3 = "YouTube Instagram Facebook"
YTFB = "YouTube Facebook"

# (carpeta, [(red, hora, pieza)])  — calendario aprobado (CALENDARIO-PUBLICACION.md)
# pieza: "16" = episodio EP16 · "C02" = clip de mediodía C02 · "INTRO-cap2" = introducción de capítulo
# Prueba de clips de mediodía (aprobada 2026-12-20): 22–28 dic, solo YouTube y Facebook, 12h.
# El 20 dic no se publicaron EP13 ni EP14 (dato de Neil): la semana va dos episodios atrás. INTRO-cap2 va antes del EP23.
SEMANA = [
    ("1 - Lunes 21 dic", [("Las 4 redes", "19h", "13")]),
    ("2 - Martes 22 dic", [(YTFB, "12h", "C01"), ("Las 4 redes", "19h", "14")]),
    ("3 - Miercoles 23 dic", [(YTFB, "12h", "C02"), ("Las 4 redes", "19h", "15")]),
    ("4 - Jueves 24 dic", [(YTFB, "12h", "C03"), ("Las 4 redes", "19h", "16")]),
    ("5 - Viernes 25 dic", [(YTFB, "12h", "C04"), ("Las 4 redes", "19h", "17")]),
    ("6 - Sabado 26 dic", [(YTFB, "12h", "C05"), ("Las 4 redes", "19h", "18")]),
    ("7 - Domingo 27 dic", [("Las 4 redes", "10h", "19"), (YTFB, "12h", "C06"), ("Las 4 redes", "19h", "20")]),
    ("8 - Lunes 28 dic", [(YTFB, "12h", "C07"), ("Las 4 redes", "19h", "21")]),
]


def archivos(pieza):
    """(video, post.txt, portada.jpg o None, nombre corto) de un episodio, clip o introducción."""
    if pieza.startswith("C"):
        v = list(CLIPS.glob(f"{pieza}-EP*.mp4"))
        if len(v) != 1:
            raise SystemExit(f"{pieza}: esperaba 1 clip en {CLIPS}, hay {len(v)}")
        corto = "-".join(v[0].stem.split("-")[:2])  # C02-EP05
        return v[0], CLIPS / f"{corto}-post.txt", CLIPS / f"{corto}-portada.jpg", corto
    if pieza.startswith("INTRO"):
        return RENDERS / f"{pieza}.mp4", RENDERS / f"{pieza}-post.txt", None, pieza
    v = list(RENDERS.glob(f"EP{pieza}-*.mp4"))
    if len(v) != 1:
        raise SystemExit(f"EP{pieza}: esperaba 1 video en renders/, hay {len(v)}")
    return v[0], RENDERS / f"EP{pieza}-post.txt", RENDERS / f"EP{pieza}-portada.jpg", f"EP{pieza}"


def vaciar(dest):
    """Borra la semana anterior. OneDrive a veces bloquea una carpeta mientras sincroniza (Acceso denegado):
    se reintenta y, si sigue bloqueada, la carpeta vacía se deja y se avisa, sin detener el resto."""
    if not dest.exists():
        return
    for f in sorted(dest.rglob("*"), key=lambda x: len(x.parts), reverse=True):
        for intento in range(5):
            try:
                f.unlink() if f.is_file() else f.rmdir()
                break
            except PermissionError:
                time.sleep(1)
        else:
            if not (f.is_dir() and f.parent == dest and f.name in {c for c, _ in SEMANA}):
                print("AVISO: OneDrive no dejó borrar", f, "(bórrala a mano si queda vacía)")


def main():
    # Revisar todo ANTES de borrar nada: si falta un archivo, la carpeta de OneDrive queda como estaba.
    for _, pubs in SEMANA:
        for _, _, pieza in pubs:
            v, t, _, _ = archivos(pieza)
            for f in (v, t):
                if not f.exists():
                    raise SystemExit(f"Falta {f}: no se tocó la carpeta de OneDrive.")
    vaciar(DEST)
    for carpeta, pubs in SEMANA:
        d = DEST / carpeta
        d.mkdir(parents=True, exist_ok=True)  # OneDrive puede dejar la carpeta (bloqueada) vacía
        for i, (red, hora, pieza) in enumerate(pubs, 1):
            v, t, portada, corto = archivos(pieza)
            tipo = "CLIP" if pieza.startswith("C") else "VIDEO"  # pedido de Neil, 2026-12-22
            base = f"{i} {tipo} {hora} {red} - {corto}"
            shutil.copy2(v, d / f"{base}.mp4")
            texto = t.read_text(encoding="utf-8").strip()
            titulo, _, cuerpo = texto.partition("\n")
            # TEXTO = el post completo (TikTok, Instagram, Facebook; en YouTube va en Descripción)
            (d / f"{base} - TEXTO.txt").write_text(texto + "\n", encoding="utf-8")
            if red != "TikTok":
                (d / f"{base} - TITULO.txt").write_text(titulo.strip() + "\n", encoding="utf-8")
            if portada and portada.exists():
                shutil.copy2(portada, d / f"{base} - PORTADA.jpg")
        print(carpeta, [f"{h} {r}: {p}" for r, h, p in pubs])
    print("Listo en", DEST)


if __name__ == "__main__":
    # --help muestra la ayuda y sale sin tocar nada; cualquier otra opción desconocida da error y tampoco toca nada.
    argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="OJO: sin opciones, BORRA la carpeta de OneDrive y la vuelve a llenar con la SEMANA del script.",
    ).parse_args()
    main()
