"""Versión cuadrada (1080×1080) de las láminas de una infografía, para publicaciones de YouTube (las recorta a 1:1).
La lámina 4:5 se reduce entera (nada se recorta) sobre un fondo hecho con la misma lámina, ampliada, desenfocada y oscurecida.
Uso: python tools/infografia_cuadrada.py infografias/IG01-espacio-aereo   → crea <carpeta>/YouTube/IGNN-N-cuadrada.png
     --centrada: la lámina ocupa solo el 66 % central (la vista previa de YouTube recorta ≈ 67 % del centro) → IGNN-N-centrada.png
"""
import sys
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter

LADO = 1080

carpeta = Path(sys.argv[1])
centrada = "--centrada" in sys.argv
salida = carpeta / "YouTube"
salida.mkdir(exist_ok=True)
for png in sorted(carpeta.glob("IG*-[0-9].png")):
    lam = Image.open(png).convert("RGB")
    fondo = lam.resize((LADO, round(lam.height * LADO / lam.width)), Image.LANCZOS)
    y0 = (fondo.height - LADO) // 2
    fondo = fondo.crop((0, y0, LADO, y0 + LADO)).filter(ImageFilter.GaussianBlur(28))
    fondo = ImageEnhance.Brightness(fondo).enhance(0.35)
    alto = round(LADO * 0.66) if centrada else LADO - 40
    chica = lam.resize((round(lam.width * alto / lam.height), alto), Image.LANCZOS)
    fondo.paste(chica, ((LADO - chica.width) // 2, (LADO - chica.height) // 2))
    destino = salida / f"{png.stem}-{'centrada' if centrada else 'cuadrada'}.png"
    fondo.save(destino)
    print(destino, fondo.size)
