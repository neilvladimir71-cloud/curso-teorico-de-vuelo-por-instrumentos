# EP19 · La vista de perfil — revisión (v1, 2026-12-05)

- Fuente: FAA-H-8083-15B, Cap. 1, The Profile View, págs. 1-21 a 1-23.
- Cartas reales: KAVL ILS or LOC RWY 35 (perfil: 4000, GS 3.00°, TCH 56, UMUXE/NURUE, espera de 1 minuto; frustrada 2700 → viraje a la derecha a 6800, SUG R-313 a JUNOE) y leyenda TPP "Profile View" (pág. 12 de la sección general: FAF, fijo de escalón, VDP, rayas de altitudes, VDA 2.93°/TCH 50).
- ACTUALIZACIÓN: el VDP se representa hoy con un triángulo negro (el manual de 2012 dice una "V" en negrita); verificado en la leyenda TPP 2612.
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma continua.
- Portada de 10 s (`tools/intro.py`, video real de cabina) con "EP NN" visible desde el fotograma 0.
- Escenas con `tools/escena.py` y `tools/carta.py` desde `build.py` (regla 4A: carta completa → acercamiento a la sección → alejamiento → nueva sección; recuadros sincronizados con la voz). Anclas → `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta`.
- Cartas y leyendas: páginas oficiales del d-TPP ciclo 2612 (`referencias/cartas-2612/`, incluida la sección general `TPP-frntmatter.pdf`), dominio público FAA (17 U.S.C. §105). Sin material con derechos de autor.
- `check --json`: 0 errores (avisos aceptados: nested_media de la portada, composition_file_too_large, line_unread en notas breves y en la etiqueta de fuente que se oculta al primer zoom).
- Snapshots revisados; cierre con cita FAA única, CTA textual y firma flyhnd / FlyWithMe · @flyhnd.
- Pendiente de escucha humana del audio.
- Render: renders/EP19-vista-perfil.mp4 · h264/aac · 1080×1920 · 30 fps · 147,70 s (tope 180 s).
