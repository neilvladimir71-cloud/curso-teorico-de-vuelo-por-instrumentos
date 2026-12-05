# EP21 · Croquis del aeropuerto e INOP — revisión (v1, 2026-12-05)

- Fuente: FAA-H-8083-15B, Cap. 1, Airport Sketch/Airport Diagram e Inoperative Components, págs. 1-27 a 1-30.
- Cartas reales: KAVL ILS or LOC RWY 35 (croquis: ELEV 2164, TDZE 2141, FAF a MAP 5.7 NM → 3:48 a 90 kt, icono A5, PCL, HIRL, TDZL/RCLS), leyenda TPP "Airport Diagram/Airport Sketch" (pág. 15: hot spot, marcas de espera en pista, superficies, pista de ejemplo 9000 X 200, 023, 0.7% UP) y tabla "Inoperative Components or Visual Aids" (pág. 2: ALS inoperativas en ILS → +¼ de milla; notas de la carta; no aplica a circulación).
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma continua.
- Portada de 10 s (`tools/intro.py`, video real de cabina) con "EP NN" visible desde el fotograma 0.
- Escenas con `tools/escena.py` y `tools/carta.py` desde `build.py` (regla 4A: carta completa → acercamiento a la sección → alejamiento → nueva sección; recuadros sincronizados con la voz). Anclas → `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta`.
- Cartas y leyendas: páginas oficiales del d-TPP ciclo 2612 (`referencias/cartas-2612/`, incluida la sección general `TPP-frntmatter.pdf`), dominio público FAA (17 U.S.C. §105). Sin material con derechos de autor.
- `check --json`: 0 errores (avisos aceptados: nested_media de la portada, composition_file_too_large, line_unread en notas breves y en la etiqueta de fuente que se oculta al primer zoom).
- Snapshots revisados; cierre con cita FAA única, CTA textual y firma flyhnd / FlyWithMe · @flyhnd.
- Pendiente de escucha humana del audio.
- Render: renders/EP21-croquis-aeropuerto.mp4 · h264/aac · 1080×1920 · 30 fps · 139,33 s (tope 180 s).
