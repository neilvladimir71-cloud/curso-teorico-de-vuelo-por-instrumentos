"""Crea un proyecto de episodio a partir de la base de la serie.

Uso:  python tools/nuevo_episodio.py 01 introduccion
Crea: episodios/EP01-introduccion/ con index.html, compositions/, assets/, hyperframes.json,
      package.json y meta.json copiados de la base, y guion/EP01_narracion.txt vacío.
"""

import json
import shutil
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
COPIAR = ["index.html", "compositions", "hyperframes.json", "package.json", "AGENTS.md", "assets/brand"]


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    num, slug = sys.argv[1].zfill(2), sys.argv[2]
    nombre = f"EP{num}-{slug}"
    destino = BASE / "episodios" / nombre
    if destino.exists():
        sys.exit(f"Ya existe: {destino}")
    destino.mkdir(parents=True)
    for item in COPIAR:
        src = BASE / item
        if src.is_dir():
            shutil.copytree(src, destino / item)
        elif src.exists():
            shutil.copy2(src, destino / item)
    (destino / "assets" / "audio").mkdir(parents=True)
    (destino / "meta.json").write_text(json.dumps({"id": nombre.lower(), "name": nombre}, indent=2), encoding="utf-8")
    html = destino / "index.html"
    html.write_text(html.read_text(encoding="utf-8").replace('"default":"EP 00"', f'"default":"EP {num}"'), encoding="utf-8")
    guion = BASE / "guion" / f"EP{num}_narracion.txt"
    guion.parent.mkdir(exist_ok=True)
    if not guion.exists():
        guion.write_text(f"# Guion EP{num} · {slug}\n# Líneas con # no se narran.\n", encoding="utf-8")
    print(f"OK {destino}\n   guion: {guion}")


if __name__ == "__main__":
    main()
