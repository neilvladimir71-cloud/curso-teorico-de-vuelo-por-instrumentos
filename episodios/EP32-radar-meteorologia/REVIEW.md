# EP32 · Meteorología en el radar de ATC — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 2, ATC Inflight Weather Avoidance Assistance → ATC Radar Weather Displays, pág. 2-11.
- **Guion**: `guion/EP32_narracion.txt` (397 palabras), aprobado por el usuario el 2026-12-07.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 161,42 s.
- **Duración**: 172,92 s (portada 10 s + voz 161,42 s + cola 1,5 s), por debajo del tope de 180 s.

## ACTUALIZACIONES (verificadas 2026-12-07)
- AIM vigente, 7-1-12 *ATC Inflight Weather Avoidance Assistance*
  (faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html): "LIGHT" < 26 dBZ y "MODERATE" 26 a 40 dBZ
  (el manual 2012 dice < 30 y 30 a 40). HEAVY (> 40 a 50) y EXTREME (> 50) sin cambios; WARP solo en ARTCC, datos de
  hasta 6 min; respaldo ARSR "MODERATE" (30–40) y "HEAVY TO EXTREME" (> 40); "INTENSITY UNKNOWN"; 20 millas de las
  tormentas. Se dice en voz y en pantalla.

## Material gráfico (todo de libre uso)
- SVG propios: haz y eco, nube/precipitación, escala de 4 niveles dBZ, pantalla del Centro, mosaico NEXRAD → WARP,
  respaldo ARSR, tormenta con turbulencia y 20 millas. "12 o'clock / 15 miles" es un ejemplo ilustrativo.
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos de plantilla iguales a EP28–EP31 (portada, archivo grande, paneles que se deslizan al entrar);
  solape informativo de "LIGHT" durante el fundido entre capas de la escena "centro".

## Revisión de capturas
- Corregido: título "Mosaico con retraso" partido (→ "Hasta 6 minutos"); tarjeta de ACTUALIZACIÓN que partía "7-1-12";
  etiqueta NEXRAD tapada por la antena; nombres de las barras a 28 px; tarjeta "precipitation" movida a su palabra.

## Render
- `renders/EP32-radar-meteorologia.mp4`: 172,93 s · 1080×1920 · 30 fps · h264/aac · 31,5 MB (ffprobe 2026-12-07).
