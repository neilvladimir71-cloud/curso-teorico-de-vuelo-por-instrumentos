# EP16 · La vista en planta — revisión (v1, 2026-12-05)

- Fuente: FAA-H-8083-15B, Cap. 1, The Plan View, págs. 1-16 a 1-18 (Fig. 1-10 y 1-11).
- Carta real: KAVL ILS or LOC RWY 35 (Asheville Regional). Escenas: planta (rutas, IAF NURUE/TUXDO), terreno (+ panel de simbología de elevación/obstáculo, ejemplo), MSA BRA 25 NM 7600, radioayudas (SUGARLOAF MOUNTAIN, LOCALIZER I-AVL en recuadro grueso) y tipos de línea.
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma continua.
- Portada de 10 s (`tools/intro.py`, video real de cabina) con "EP NN" visible desde el fotograma 0.
- Escenas con `tools/escena.py` y `tools/carta.py` desde `build.py` (regla 4A: carta completa → acercamiento a la sección → alejamiento → nueva sección; recuadros sincronizados con la voz). Anclas → `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta`.
- Cartas: páginas oficiales del d-TPP ciclo 2612 (`referencias/cartas-2612/`), dominio público FAA (17 U.S.C. §105). Esquemas propios en SVG rotulados "Esquema". Sin material con derechos de autor.
- `check --json`: 0 errores (avisos aceptados: nested_media de la portada, composition_file_too_large, line_unread en notas breves y en la etiqueta de fuente que se oculta al primer zoom).
- Snapshots revisados; cierre con cita FAA única, CTA textual y firma flyhnd / FlyWithMe · @flyhnd.
- Pendiente de escucha humana del audio.
- Render: renders/EP16-vista-planta.mp4 · h264/aac · 1080×1920 · 30 fps · 142,13 s (tope 180 s).
