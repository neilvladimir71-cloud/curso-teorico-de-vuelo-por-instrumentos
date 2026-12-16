# EP53 · Altitud de densidad (Cap. 4, págs. 4-5 y 4-6)

- Guion: `guion/EP53_narracion.txt`, aprobado por el usuario el 2026-12-16. Voz HeyGen Hernando (velocidad normal), 123.38 s, 379 palabras.
- Fuentes: Density Altitude (pág. 4-5) y Fig. 4-7 "Density altitude chart" (Koch) con su párrafo (pág. 4-6).
  Cifras: DA = altitud de presión corregida por temperatura no estándar; DA = PA en condiciones estándar; atajo +120 ft por cada °C
  sobre la ISA; ejemplo del manual: 3,000 ft PA, ISA 9 °C, real 20 °C → 11 × 120 = 1,320 → DA 4,320 ft.
- Ala fija y rotativa (regla 4C): el manual no distingue en esta sección; se dice "vale para los dos" con avión y helicóptero.
- Gráficos (regla "originales primero", 2026-12-16): págs. 4-5 y 4-6 originales con zoom y recuadros sincronizados (verde = rinde más,
  rojo = rinde menos); Fig. 4-7 original con la recta de ejemplo del propio manual (100 °F → 6,000 ft) repasada en ámbar encima
  (nueva capa `sobre` de `tools/carta.py`); la escala de temperatura de la carta va en °F (rotulado). Dibujo propio solo en el gancho
  (dos despegues, mañana fría vs. tarde de calor), panel de barras 3,000 vs 4,320 ft y repaso.
- Subtítulos: nuevas sustituciones (4,320 ft, 1,320 ft, 120 ft por cada °C, 11 × 120, 3,000 ft, 15/9/20/11 °C, carta de Koch).
- check: 0 errores (avisos conocidos de la portada: composition_file_too_large, contrast_aa_failure, nested_media_start_basis_ambiguous). Snapshots revisados.
- Material: manual FAA (dominio público), dibujos SVG propios; marca final con video de flyhnd; música HeyGen; SFX Pixabay.
- Render: renders/EP53-altitud-densidad.mp4 (128.10 s tras sin_portada.py: EP 53 encima al inicio, marca al final; 1080×1920, 30 fps, h264/aac),
  aprobado por el usuario el 2026-12-16. Respaldo con portada en respaldo-portada/. Post: renders/EP53-post.txt.
