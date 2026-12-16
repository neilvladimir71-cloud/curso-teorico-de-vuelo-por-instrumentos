"""Llena la carpeta de OneDrive "Publicar esta semana" para publicar desde el teléfono.

Uso:  python tools/semana_publicar.py            (usa la SEMANA de abajo)
Cada día es una carpeta "N - Día DD mes"; dentro, por publicación y en orden:
    "1 TikTok 19h - EP08.mp4" + "... - TEXTO.txt"
    "2 YouTube Instagram Facebook 19h - EP05.mp4" + "- TITULO.txt" (solo YouTube) + "- TEXTO.txt"
TEXTO = post completo: se pega en TikTok, Instagram y Facebook, y en YouTube va en Descripción.
La carpeta se reemplaza entera cada vez que se prepara una semana nueva (la anterior se borra).
Los textos salen de renders/EPNN-post.txt (primera línea = título). Se puede volver a correr: reemplaza.
"""
import argparse
import shutil
from pathlib import Path

RENDERS = Path("renders")
DEST = Path.home() / "OneDrive" / "Publicar esta semana"
REDES3 = "YouTube Instagram Facebook"

# (carpeta, [(red, hora, episodio)])  — calendario aprobado (CALENDARIO-PUBLICACION.md)
SEMANA = [
    ("1 - Martes 15 dic", [("TikTok", "19h", "08"), (REDES3, "19h", "05"), (REDES3, "19h", "06")]),
    ("2 - Miercoles 16 dic", [("TikTok", "19h", "09"), (REDES3, "19h", "07"), (REDES3, "19h", "08")]),
    ("3 - Jueves 17 dic", [("TikTok", "19h", "10"), (REDES3, "19h", "09"), (REDES3, "19h", "10")]),
    ("4 - Viernes 18 dic", [("Las 4 redes", "19h", "11")]),
    ("5 - Sabado 19 dic", [("Las 4 redes", "19h", "12")]),
    ("6 - Domingo 20 dic", [("Las 4 redes", "10h", "13"), ("Las 4 redes", "19h", "14")]),
    ("7 - Lunes 21 dic", [("Las 4 redes", "19h", "15")]),
]


def video(ep):
    v = [p for p in RENDERS.glob(f"EP{ep}-*.mp4")]
    if len(v) != 1:
        raise SystemExit(f"EP{ep}: esperaba 1 video en renders/, hay {len(v)}")
    return v[0]


def main():
    if DEST.exists():
        shutil.rmtree(DEST)
    for carpeta, pubs in SEMANA:
        d = DEST / carpeta
        d.mkdir(parents=True)
        for i, (red, hora, ep) in enumerate(pubs, 1):
            base = f"{i} {red} {hora} - EP{ep}"
            shutil.copy2(video(ep), d / f"{base}.mp4")
            texto = (RENDERS / f"EP{ep}-post.txt").read_text(encoding="utf-8").strip()
            titulo, _, cuerpo = texto.partition("\n")
            # TEXTO = el post completo (TikTok, Instagram, Facebook; en YouTube va en Descripción)
            (d / f"{base} - TEXTO.txt").write_text(texto + "\n", encoding="utf-8")
            if red != "TikTok":
                (d / f"{base} - TITULO.txt").write_text(titulo.strip() + "\n", encoding="utf-8")
        print(carpeta, [f"{r} EP{e}" for r, _, e in pubs])
    print("Listo en", DEST)


if __name__ == "__main__":
    # --help muestra la ayuda y sale sin tocar nada; cualquier otra opción desconocida da error y tampoco toca nada.
    argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="OJO: sin opciones, BORRA la carpeta de OneDrive y la vuelve a llenar con la SEMANA del script.",
    ).parse_args()
    main()
