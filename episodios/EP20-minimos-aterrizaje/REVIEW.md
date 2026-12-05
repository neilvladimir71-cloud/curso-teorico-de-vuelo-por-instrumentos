# EP20 · Mínimos de aterrizaje — revisión (v1, 2026-12-05)

- Fuente: FAA-H-8083-15B, Cap. 1, Landing Minimums, págs. 1-23 a 1-27.
- Cartas reales: KAVL ILS or LOC RWY 35 (S-ILS 2360/24, CIRCLING Cat A 3200-1¼) y leyenda TPP "Landing Minima" (págs. 3 y 4: formato DA/MDA/HAT/HAA, categorías, RVR, triángulo A / A NA).
- Verificado en eCFR (2026-12-05): 14 CFR 97.3 — categorías por VREF, o 1,3 VSO si no hay VREF (A < 91 kt, B 91–120, C 121–140, D 141–165, E ≥ 166); helicópteros pueden usar mínimos Cat A y reducir la visibilidad a la mitad en aproximaciones Cat I que no son solo COPTER, nunca por debajo de ¼ SM o RVR 1200. 14 CFR 91.169(c): alternativa 600-2 precisión, 800-2 no precisión; helicópteros techo +200 ft sobre el mínimo y 1 SM.
- ACTUALIZACIÓN: las categorías se basan en VREF (el manual de 2012 usa 1,3 VSO).
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma continua.
- Portada de 10 s (`tools/intro.py`, video real de cabina) con "EP NN" visible desde el fotograma 0.
- Escenas con `tools/escena.py` y `tools/carta.py` desde `build.py` (regla 4A: carta completa → acercamiento a la sección → alejamiento → nueva sección; recuadros sincronizados con la voz). Anclas → `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta`.
- Cartas y leyendas: páginas oficiales del d-TPP ciclo 2612 (`referencias/cartas-2612/`, incluida la sección general `TPP-frntmatter.pdf`), dominio público FAA (17 U.S.C. §105). Sin material con derechos de autor.
- `check --json`: 0 errores (avisos aceptados: nested_media de la portada, composition_file_too_large, line_unread en notas breves y en la etiqueta de fuente que se oculta al primer zoom).
- Snapshots revisados; cierre con cita FAA única, CTA textual y firma flyhnd / FlyWithMe · @flyhnd.
- Pendiente de escucha humana del audio.
- Render: renders/EP20-minimos-aterrizaje.mp4 · h264/aac · 1080×1920 · 30 fps · 156,83 s (tope 180 s).
