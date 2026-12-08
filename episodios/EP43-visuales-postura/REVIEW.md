# EP43 · Ilusiones visuales + Consideraciones posturales — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 3, Visual Illusions (False Horizon, Autokinesis) y Postural Considerations,
  pág. 3-7, Fig. 3-8 (Sensations from centrifugal force).
- **Guion**: `guion/EP43_narracion.txt` (310 palabras), aprobado por el usuario el 2026-12-08.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 127,49 s.
- **Duración**: 138,99 s (portada 10 s + voz 127,49 s + cola 1,5 s), por debajo del tope de 180 s.
- Términos en español: falso horizonte, autocinesis, sistema postural, derrape (*skid*), resbale (*slip*),
  "volar por las sensaciones del asiento" (*seat of the pants*, solo citado en pantalla).
- Sin ACTUALIZACIONES ni cifras regulatorias. Regla 4C: el manual no distingue avión y helicóptero; no se menciona.
- `tools/subtitulos.py`: nueva sustitución "figura tres ocho" → "figura 3-8".

## Material gráfico (todo de libre uso)
- Pág. 3-7 de FAA-H-8083-15B, dominio público (17 U.S.C. §105): bloques Visual Illusions, False Horizon (sloping
  cloud, obscured horizon, aurora, ground lights and stars, geometric patterns, dangerous attitude), Autokinesis
  (stationary light, many seconds, lose), Postural Considerations (skin, joints, gravitational pull, Seat of the pants,
  fairly reliable, overpowering gravity, climbing turns, turbulence) y **Fig. 3-8** con zoom a Level skid, Forward slip,
  Uncoordinated turn y "forced sideways".
- SVG propios: noche con capa de nubes inclinada y luces del suelo; avión desde atrás que se alinea con el falso
  horizonte mientras el indicador de actitud muestra el alabeo real; luz fija frente a "lo que ves" (autocinesis);
  piloto con señales de piel, articulaciones y músculos → cerebro + gravedad.
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos: archivo grande y los de la portada (medios anidados, contraste de "SERIE"; diseño aprobado).

## Revisión de capturas
- Corregido: panel postural visible antes de su entrada; rótulo "HORIZONTE REAL" cortado en el borde; Fig. 3-8 muy
  pequeña (ahora zoom a cada caso y al pie de figura); nota de 4 líneas que rozaba los subtítulos; segunda toma del
  texto postural con mucho margen vacío.

## Render
- `renders/EP43-visuales-postura.mp4`: 139,00 s · 1080×1920 · 30 fps · h264/aac · 35,2 MB (ffprobe 2026-12-08).
