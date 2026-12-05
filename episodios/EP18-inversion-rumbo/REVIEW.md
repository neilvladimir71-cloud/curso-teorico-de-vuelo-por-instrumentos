# EP18 · Inversión de rumbo — revisión (v1, 2026-12-05)

- Fuente: FAA-H-8083-15B, Cap. 1, Course Reversal Elements, págs. 1-20 a 1-21 (Fig. 1-13 a 1-15). Cifras contrastadas con AIM 5-4-9 (200 KIAS máx.; 10 NM; 5 NM Cat A/helicóptero; hasta 15 NM alto rendimiento).
- Cartas reales: KMRN LOC RWY 3 (viraje 45°: 211° → 256°/076°, Remain within 10 NM, 5000), KORL ILS or LOC RWY 7 (espera de 1 minuto en ESRAQ IF/IAF, 2000) y KMLS VOR RWY 4 (lágrima 215°/035° desde el IAF MILES CITY, 5000 → 3700). Esquema propio de las tres formas.
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma continua.
- Portada de 10 s (`tools/intro.py`, video real de cabina) con "EP NN" visible desde el fotograma 0.
- Escenas con `tools/escena.py` y `tools/carta.py` desde `build.py` (regla 4A: carta completa → acercamiento a la sección → alejamiento → nueva sección; recuadros sincronizados con la voz). Anclas → `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta`.
- Cartas: páginas oficiales del d-TPP ciclo 2612 (`referencias/cartas-2612/`), dominio público FAA (17 U.S.C. §105). Esquemas propios en SVG rotulados "Esquema". Sin material con derechos de autor.
- `check --json`: 0 errores (avisos aceptados: nested_media de la portada, composition_file_too_large, line_unread en notas breves y en la etiqueta de fuente que se oculta al primer zoom).
- Snapshots revisados; cierre con cita FAA única, CTA textual y firma flyhnd / FlyWithMe · @flyhnd.
- Pendiente de escucha humana del audio.
- Render: renders/EP18-inversion-rumbo.mp4 · h264/aac · 1080×1920 · 30 fps · 123,99 s (tope 180 s).
