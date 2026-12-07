# EP34 · Control de aproximación y PRM — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 2, Approach Control Facility, Precision Runway Monitor (PRM), PRM Radar y PRM Benefits,
  págs. 2-12 y 2-13, Fig. 2-14 y 2-15.
- **Guion**: `guion/EP34_narracion.txt` (377 palabras), aprobado por el usuario el 2026-12-07.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 150,91 s.
- **Duración**: 162,41 s (portada 10 s + voz 150,91 s + cola 1,5 s), por debajo del tope de 180 s.

## ACTUALIZACIONES (verificadas 2026-12-07)
- AIM vigente 5-4-16 *Simultaneous Close Parallel PRM Approaches and SOIA*
  (faa.gov/air_traffic/publications/atpubs/aim_html/chap5_section_4.html): "PRM" en el título de la carta, entrenamiento
  del piloto, AAUP (Attention All Users Page), segunda frecuencia del controlador monitor y "breakout" (vector fuera del
  final si otro avión penetra la NTZ). El AIM sigue describiendo estas aproximaciones; las cifras 1 s, 30 NM, 15,000 ft
  y 3,000–4,300 ft se presentan como del manual. "ILS PRM RWY 33L" se rotula como ejemplo.

## Material gráfico (todo de libre uso)
- Fig. 2-14 (pág. PDF 63) y Fig. 2-15 (pág. PDF 64) de FAA-H-8083-15B: dominio público (17 U.S.C. §105), sin crédito
  de terceros; página completa → zoom con resaltado de la pantalla PRM y de la NTZ. Cajas medidas a mano en puntos PDF.
- Resto: SVG propios (TRACON, pistas paralelas con NTZ, antena MSSR frente a radar giratorio, cobertura, breakout).
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos de plantilla iguales a EP28–EP33 (portada, archivo grande, paneles que se deslizan al entrar).

## Revisión de capturas
- Corregido: tarjeta "3 PARTES" de 4 líneas que tocaba los subtítulos (acortada); rótulo TRACON encimado al círculo;
  "PRM" en rojo sobre papel con poco contraste (→ subrayado); tarjeta "PRM en el título" que se leía 2 s (→ al inicio);
  fuente de la Fig. 2-15 que no se alcanzaba a leer (zoom retrasado a "cuatro mil").

## Render
- `renders/EP34-aproximacion-prm.mp4`: 162,43 s · 1080×1920 · 30 fps · h264/aac · 32,3 MB (ffprobe 2026-12-07).
