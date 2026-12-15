# IG02 · El six-pack (infografía, carrusel 4:5) — revisión

- Segunda infografía del piloto (aprobada por el usuario el 2026-12-15). 3 láminas 1080×1350: `IG02-1.png` (panel en 3D con las
  dos familias por color), `IG02-2.png` (pitot-estáticos vs. giroscópicos), `IG02-3.png` (qué indica cada uno). Texto: `IG02-post.txt`.
- Generación: `python infografias/IG02-six-pack/build.py` → `snapshot --at 0.5,1.5,2.5`. Plantilla común: `tools/infografia.py`
  (IG01 regenerada con ella: HTML idéntico).

## Verificación de datos (FAA-H-8083-15B, Cap. 5)
- Velocímetro: presión dinámica = total (pitot) − estática; casi siempre en nudos (5-8).
- Altímetro y variómetro: presión estática; el VSI marca la tendencia con unos segundos de retraso (5-7, 5-8).
- Giróscopos con fuentes eléctricas o neumáticas separadas: una sola falla no deja sin instrumentos (5-17).
- Actitud: marcas de alabeo 10°, 20°, 30°, 45° y 60° (5-18). Rumbo: deriva aparente 15°/h, compararlo con la brújula al menos
  cada 15 min (5-19). Coordinador: siente alabeo y guiñada; esfera "2 MIN TURN" (5-20).
- Las marcas de color y cifras del velocímetro, y las lecturas de las agujas, son ilustrativas (no corresponden a una aeronave concreta).

## Material
- Dibujo SVG propio; emblema FlyWithMe. Sin material de terceros.
