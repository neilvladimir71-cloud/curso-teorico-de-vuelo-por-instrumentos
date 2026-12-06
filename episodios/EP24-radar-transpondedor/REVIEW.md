# EP24 · Radar, transpondedor y Modo C — revisión (v1, 2026-12-05)

- Fuente: FAA-H-8083-15B, Cap. 2, Radar and Transponders y Mode C (Altitude Reporting), pág. 2-3.
- Normativa verificada el 2026-12-05 en el texto vigente (eCFR vía Cornell LII, el eCFR oficial redirigió): 14 CFR 91.215(b)/(c) (Modo C en A, B, C y 30 NM; transpondedor operado en todo el espacio aéreo controlado) y 91.225 (ADS-B Out desde el 1-ene-2020; (f) transmitir en todo momento).
- ACTUALIZACIÓN en pantalla y narrada: ADS-B Out.
- Código 4521, N123 y 30.12 inHg son ilustrativos.
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma continua.
- Portada de 10 s (`tools/intro.py`, video real de cabina) con "EP NN" visible desde el fotograma 0.
- Anclas → `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta` (nuevas sustituciones fonéticas añadidas a `tools/subtitulos.py`).
- Sin material con derechos de autor: gráficos SVG propios.
- `check --json`: 0 errores. Avisos aceptados: nested_media y contraste de la portada (texto sobre video de nubes), composition_file_too_large, container_overflow de 3 px por el borde de `.k-panel`, outside_safe_zone del recuadro "EP 24" de la portada aprobada (23 px del borde, no el texto).
- Snapshots revisados; cierre con cita FAA única, CTA textual y firma flyhnd / FlyWithMe · @flyhnd.
- Pendiente de escucha humana del audio.
- Render: renders/EP24-radar-transpondedor.mp4 · h264/aac · 1080×1920 · 30 fps · 134,87 s (tope 180 s).
