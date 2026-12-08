# EP45 · Cómo afrontar la desorientación espacial — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 3, Coping with Spatial Disorientation, págs. 3-8 y 3-9.
- **Guion**: `guion/EP45_narracion.txt` (321 palabras con cierre), aprobado por el usuario el 2026-12-08.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 137,23 s.
- **Duración**: 148,73 s (portada 10 s + voz 137,23 s + cola 1,5 s), por debajo del tope de 180 s.
- Contenido: las 8 medidas del manual (entender + silla de Bárany / simulador de realidad virtual; informe
  meteorológico; visibilidad marginal < 3 millas o sin horizonte; mal tiempo, atardecer y noche + vigencia nocturna;
  referencias fijas; sin movimientos bruscos de cabeza; preparación física y factores que aumentan la vulnerabilidad;
  confiar en los instrumentos) y el párrafo final (sensaciones normales, entrenamiento y atención).
- Omitido por tiempo (no cambia la idea del punto 4): "Include cross-country and local operations at various airfields".
- Sin ACTUALIZACIONES ni cifras regulatorias. Regla 4C: el manual no distingue avión y helicóptero; no se menciona.
- `tools/subtitulos.py`: nueva sustitución "menos de tres millas" → "menos de 3 millas".

## Material gráfico (todo de libre uso)
- Págs. 3-8 y 3-9 de FAA-H-8083-15B, dominio público (17 U.S.C. §105), con zoom a cada punto y resaltado de las frases clave.
- SVG propios: silla de Bárany girando, agua de noche sin horizonte (VIS < 3 SM), piloto con la cabeza en movimiento brusco,
  panel de instrumentos (actitud, altímetro, variómetro) frente a la sensación tachada.
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos: archivo grande y los de la portada (medios anidados, contraste; diseño aprobado).

## Revisión de capturas
- Corregido: nota del punto 4 que tocaba los subtítulos (acortada).
- Aceptado: las tomas del punto 7 (final de la pág. 3-8 / inicio de la 3-9) muestran el margen de la página.

## Render
- `renders/EP45-afrontar-desorientacion.mp4`: 148,73 s · 1080×1920 · 30 fps · h264/aac · 37,2 MB (ffprobe 2026-12-08).
