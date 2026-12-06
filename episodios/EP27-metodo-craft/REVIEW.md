# EP27 · Método C-R-A-F-T — revisión (v1, 2026-12-05)

- Fuente: FAA-H-8083-15B, Cap. 2, ATC Towers (clearance copying), págs. 2-5 a 2-6.
- Ejemplo del propio manual (Seattle → Sacramento, V23, 7000 ft, SEATTLE TWO), rotulado como ejemplo 2012. "50 (ej.)" y el código 4521 son ilustrativos.
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma continua.
- Portada de 10 s (`tools/intro.py`, video real de cabina) con "EP NN" visible desde el fotograma 0.
- Anclas → `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta` (nuevas sustituciones fonéticas en `tools/subtitulos.py`).
- Sin material con derechos de autor: gráficos SVG propios. Fotos reales de cabina: aún no aportadas por el usuario (regla desde EP25); se usaron figuras FAA.
- `check --json`: 0 errores. Avisos aceptados: nested_media y contraste de la portada, composition_file_too_large, container_overflow de 3 px del borde de `.k-panel`, outside_safe_zone del recuadro "EP NN" de la portada aprobada.
- Snapshots revisados; cierre con cita FAA única, CTA textual y firma flyhnd / FlyWithMe · @flyhnd.
- Pendiente de escucha humana del audio.
- Render: renders/EP27-metodo-craft.mp4 · h264/aac · 1080×1920 · 30 fps · 148,43 s (tope 180 s).
