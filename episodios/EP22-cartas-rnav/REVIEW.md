# EP22 · Cartas de aproximación RNAV — revisión (v1, 2026-12-05)

- Fuente: FAA-H-8083-15B, Cap. 1, RNAV Instrument Approach Charts, págs. 1-30 a 1-32 (Fig. 1-24).
- Carta real: KAVL RNAV (GPS) RWY 17 (AL-5061, d-TPP 2612, `referencias/cartas-2612/KAVL-05061r17.pdf`): WAAS CH 93641 / W17A, RNP APCH; LPV DA 2364-½ (HAT 200); LNAV/VNAV DA 2960-1¾ (796); LNAV MDA 2880-½ (716); GP 3.00°, TCH 55. Carta completa → zoom a encabezado, mínimos y perfil con recuadros sincronizados (regla 4A).
- Diagrama SVG comparativo de sendas: GLS, LPV, LNAV/VNAV, LNAV (MDA) y circulación.
- ACTUALIZACIÓN en pantalla: LAAS → GBAS (mínimos GLS). El contacto AeroNav Products del manual no se menciona.
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma continua.
- Portada de 10 s (`tools/intro.py`, video real de cabina) con "EP NN" visible desde el fotograma 0.
- Anclas → `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta` (nuevas sustituciones fonéticas añadidas a `tools/subtitulos.py`).
- Sin material con derechos de autor: gráficos SVG propios y carta FAA del d-TPP (dominio público, 17 U.S.C. §105).
- `check --json`: 0 errores. Avisos aceptados: nested_media y contraste de la portada (texto sobre video de nubes), composition_file_too_large, container_overflow de 3 px por el borde de `.k-panel`, line_unread de la etiqueta de fuente que se oculta al primer zoom.
- Snapshots revisados; cierre con cita FAA única, CTA textual y firma flyhnd / FlyWithMe · @flyhnd.
- Pendiente de escucha humana del audio.
- Render: renders/EP22-cartas-rnav.mp4 · h264/aac · 1080×1920 · 30 fps · 152,47 s (tope 180 s).
