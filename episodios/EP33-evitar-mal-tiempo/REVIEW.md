# EP33 · Ayuda de ATC para evitar el mal tiempo — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 2, Weather Avoidance Assistance, págs. 2-11 y 2-12.
- **Guion**: `guion/EP33_narracion.txt`, aprobado por el usuario el 2026-12-07.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 154,03 s.
- **Duración**: 165,53 s (portada 10 s + voz 154,03 s + cola 1,5 s), por debajo del tope de 180 s.

## ACTUALIZACIONES (verificadas 2026-12-07)
- AIM vigente 7-1-12 (faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_1.html): a las tres solicitudes
  del manual (desvío, altitud, ruta) añade **pedir vectores radar** alrededor del área. Prioridades del controlador,
  los 6 datos del desvío, ruta vs. terminal y autoridad de emergencia (14 CFR 91.3) coinciden con el manual.

## Material gráfico (todo de libre uso)
- SVG propios: escalera de prioridades, planta con celda y desvío, crecimiento de la tormenta (> 6,000 fpm) frente a la
  imagen de 6 min, sello 91.3, planta con los puntos 1–2–3 del desvío, ruta vs. terminal, iconos de PIREP.
  "20° RIGHT" y "X NM" son ejemplos ilustrativos.
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos de plantilla iguales a EP28–EP32 (portada, archivo grande, paneles que se deslizan al entrar).

## Revisión de capturas
- Corregido: recuadro EMERGENCIA encimado sobre el dibujo de la tormenta (ahora se oculta la capa anterior);
  reloj y "imagen 6 min" fuera de la zona segura (movidos a la izquierda).

## Render
- `renders/EP33-evitar-mal-tiempo.mp4`: 165,53 s · 1080×1920 · 30 fps · h264/aac · 30,8 MB (ffprobe 2026-12-07).
