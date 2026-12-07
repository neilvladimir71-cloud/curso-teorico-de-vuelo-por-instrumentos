# EP30 · El Centro (ARTCC) — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 2, Air Route Traffic Control Center, pág. 2-7 + Fig. 2-11 a 2-13 (pág. 2-10).
- **Guion**: `guion/EP30_narracion.txt` (362 palabras), aprobado por el usuario el 2026-12-07.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 139,85 s.
- **Duración**: 151,35 s (portada 10 s + voz 139,85 s + cola 1,5 s), por debajo del tope de 180 s.

## ACTUALIZACIONES (verificadas 2026-12-07)
- A/FD → *Chart Supplement* (frecuencias del Centro).
- ERAM sustituyó al sistema HOST en los 20 centros (operativo entre fines de 2014 y 2015;
  storyboard.faa.gov/detailedwebpages/eram.html). En pantalla: "≈ 2015".

## Material gráfico (todo de libre uso)
- Fig. 2-11, 2-12 y 2-13 de FAA-H-8083-15B (pág. PDF 61): dominio público (17 U.S.C. §105). Las figuras son
  rasterizadas: las cajas de resaltado se midieron a mano en puntos PDF.
- Símbolo real de carta en ruta (recuadro ARTCC "NEW YORK / Barnegat / 132.15" y límite de Centros):
  *FAA Chart User's Guide* (`referencias/FAA-Chart-Users-Guide-2026-07-09.pdf`, pág. 88), publicación FAA de dominio público.
- Resto: SVG propios (ruta y separación, ARSR, tonos de azul, sectores, antenas remotas, mapa de estados).
  Las frecuencias de las antenas del esquema de sectores son reales del listado de Fort Worth (Fig. 2-13) y se usan solo como ejemplo.
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos de plantilla iguales a EP28–EP29 (portada, contraste del título al disolverse, archivo grande,
  paneles que se deslizan 20 px al entrar).

## Revisión de capturas
- Corregido: título "Mismo controlador" partido en dos líneas y tapado por la carta (→ "Un solo Centro");
  zoom a la Fig. 2-12 más cerrado sobre las barras y las H; zoom a la Fig. 2-13 solo a la cabecera y primeras
  líneas (antes ilegible) y sin cortar "FORT WORTH"; fuente de la Fig. 2-11/2-12 y tarjeta "Tapa los datos" acortadas
  para que se lean; panel del repaso centrado.

## Render
- `renders/EP30-centro-artcc.mp4`: 151,37 s · 1080×1920 · 30 fps · h264/aac · 33,4 MB (ffprobe 2026-12-07).
