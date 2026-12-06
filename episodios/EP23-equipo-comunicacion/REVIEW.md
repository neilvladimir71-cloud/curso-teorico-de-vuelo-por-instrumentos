# EP23 · Cap. 2 · Equipo de comunicación — revisión (v1, 2026-12-05)

- Fuente: FAA-H-8083-15B, Cap. 2, Introduction y Communication Equipment, págs. 2-1 a 2-3 (Fig. 2-1 a 2-4).
- Episodio inicial del capítulo 2: enumera 3 temas avanzados (copia C-R-A-F-T, MVA/MSAW, radar meteorológico ATC) antes del CTA.
- Datos: VHF 118.000–136.975 MHz, 25 kHz (134.500/134.575/134.600), símplex, dúplex FSS 122.1 + VOR, panel de audio, micrófono de brazo, COM1/COM2 con ATIS, radiobalizas 75 MHz, GPS-COM. Frecuencias de las pantallas (121.10, 124.65, VOR 114.9, 119.65) son ilustrativas.
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma continua.
- Portada de 10 s (`tools/intro.py`, video real de cabina) con "EP NN" visible desde el fotograma 0.
- Anclas → `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta` (nuevas sustituciones fonéticas añadidas a `tools/subtitulos.py`).
- Sin material con derechos de autor: gráficos SVG propios.
- `check --json`: 0 errores. Avisos aceptados: nested_media y contraste de la portada (texto sobre video de nubes), composition_file_too_large, container_overflow de 3 px por el borde de `.k-panel`.
- Snapshots revisados; cierre con cita FAA única, CTA textual y firma flyhnd / FlyWithMe · @flyhnd.
- Pendiente de escucha humana del audio.
- Render: renders/EP23-equipo-comunicacion.mp4 · h264/aac · 1080×1920 · 30 fps · 154,6 s (tope 180 s).
