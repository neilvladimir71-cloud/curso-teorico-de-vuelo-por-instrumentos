# EP25 · Comunicación con el control y FSS — revisión (v1, 2026-12-05)

- Fuente: FAA-H-8083-15B, Cap. 2, Communication Procedures, Communication Facilities y FSS, pág. 2-4 (Fig. 2-5).
- Fig. 2-5 original del manual (página PDF renderizada) con zoom y recuadros en Alfa…Echo y Nine (NI-NER).
- ACTUALIZACIONES verificadas en el AIM vigente (faa.gov, 2026-12-05): NOTAM = Notice to Air Missions; EFAS/Flight Watch ya no figura en el AIM; A/FD → Chart Supplement; 1-800-WX-BRIEF vigente (AIM 5-1).
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma continua.
- Portada de 10 s (`tools/intro.py`, video real de cabina) con "EP NN" visible desde el fotograma 0.
- Anclas → `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta` (nuevas sustituciones fonéticas en `tools/subtitulos.py`).
- Sin material con derechos de autor: gráficos SVG propios y figura del manual FAA (dominio público, 17 U.S.C. §105). Fotos reales de cabina: aún no aportadas por el usuario (regla desde EP25); se usaron figuras FAA.
- `check --json`: 0 errores. Avisos aceptados: nested_media y contraste de la portada, composition_file_too_large, container_overflow de 3 px del borde de `.k-panel`, outside_safe_zone del recuadro "EP NN" de la portada aprobada.
- Snapshots revisados; cierre con cita FAA única, CTA textual y firma flyhnd / FlyWithMe · @flyhnd.
- Pendiente de escucha humana del audio.
- Render: renders/EP25-comunicacion-fss.mp4 · h264/aac · 1080×1920 · 30 fps · 155,27 s (tope 180 s).
