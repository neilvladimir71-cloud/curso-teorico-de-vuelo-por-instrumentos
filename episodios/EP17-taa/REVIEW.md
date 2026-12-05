# EP17 · El área de llegada terminal (TAA) — revisión (v1, 2026-12-05)

- Fuente: FAA-H-8083-15B, Cap. 1, Terminal Arrival Area, pág. 1-18 (Fig. 1-12).
- Carta real: KAVL RNAV (GPS) RWY 17 (Asheville Regional): iconos TAA de ONZIQ (entrada directa, 7700/8900/8800, 6400 dentro de 7 NM) y OPIME (7300/8600), IF/IAF ONZIQ, IAF OPIME, NoPT, espera 14000/6400 de 7 NM. Esquemas propios de la TAA estándar (tres áreas) y de la T básica (MAP en el umbral, FAF a 5 NM, IF a 5 NM del FAF).
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma continua.
- Portada de 10 s (`tools/intro.py`, video real de cabina) con "EP NN" visible desde el fotograma 0.
- Escenas con `tools/escena.py` y `tools/carta.py` desde `build.py` (regla 4A: carta completa → acercamiento a la sección → alejamiento → nueva sección; recuadros sincronizados con la voz). Anclas → `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta`.
- Cartas: páginas oficiales del d-TPP ciclo 2612 (`referencias/cartas-2612/`), dominio público FAA (17 U.S.C. §105). Esquemas propios en SVG rotulados "Esquema". Sin material con derechos de autor.
- `check --json`: 0 errores (avisos aceptados: nested_media de la portada, composition_file_too_large, line_unread en notas breves y en la etiqueta de fuente que se oculta al primer zoom).
- Snapshots revisados; cierre con cita FAA única, CTA textual y firma flyhnd / FlyWithMe · @flyhnd.
- Pendiente de escucha humana del audio.
- Render: renders/EP17-taa.mp4 · h264/aac · 1080×1920 · 30 fps · 126,90 s (tope 180 s).
