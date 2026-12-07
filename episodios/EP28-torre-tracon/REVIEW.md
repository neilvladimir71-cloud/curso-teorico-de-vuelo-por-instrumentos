# EP28 · La torre y el TRACON — revisión (v1, 2026-12-06)

- Fuente: FAA-H-8083-15B, Cap. 2, ATC Towers (cont.) y Terminal Radar Approach Control (TRACON), págs. 2-6 a 2-7
  (hasta el bloque de datos). ASR/ARTS y meteorología, TEC y MSAW pasan a EP29 por el tope de 180 s.
- ACTUALIZACIÓN: el manual (2012) pide transpondedor en STBY hasta la autorización de despegue; AIM 4-1-20 vigente
  (leído en faa.gov el 2026-12-06): transpondedor en modo altitud y ADS-B Out activos en toda el área de movimiento,
  desde el pushback o el inicio del rodaje.
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma continua (157,5 s). Duración total 169,01 s con portada y cola.
- Portada de 10 s (`tools/intro.py`) con "EP 28" visible desde el fotograma 0.
- Anclas → `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta` (nuevas sustituciones: TRACON, clase D, 2,500 ft,
  500 ft superiores, 30 NM, 10,000 ft, 120.4, MVA, episodio 28).
- Material y licencias:
  - Fotos reales de cabina (regla desde EP25, fuente 1 = propias), tomadas por flyhnd en su helicóptero
    (PMA7000B, GNS 530, Garmin GTX 330 en ALT, código 2536). En pantalla se usa la 2.ª foto
    (`media/fotos/flyhnd-panel-radios-2.jpg`, más legible: "ALT 2536 PRESSURE ALT FL028"), recortada sin el bolígrafo
    publicitario ni el teléfono (`flyhnd-panel-2-sin-boligrafo.jpg`). La 1.ª foto queda en `media/fotos/` para otros
    episodios. Sin EXIF GPS. Corregido el modelo: era GTX 330, no GTX 327.
  - Fig. 2-8 (carta MVA) del manual FAA, dominio público (17 U.S.C. §105), con zoom y resaltado.
  - Resto: gráficos SVG propios. Bloque de datos "N123 B407 019 12" rotulado como ejemplo.
- `check --json`: 0 errores. Avisos aceptados (los de siempre): nested_media y contraste de la portada,
  composition_file_too_large. Corregidos: tarjetas demasiado breves (line_unread) y texto de 26 px.
- Snapshots revisados: títulos en una línea, zoom del transpondedor encuadrado con marcas sobre STBY / ALT / 2536 /
  FL028, Fig. 2-8 con 1500 · 2000 · 3000 y "MVA between 160 and 250 degrees". Cierre con cita FAA única, CTA y firma.
- Pendiente de escucha humana del audio.
- Render: renders/EP28-torre-tracon.mp4 · h264/aac · 1080×1920 · 30 fps · 169,03 s (tope 180 s). Fotograma 145,5 s verificado (GTX 330, ALT 2536, FL028).
