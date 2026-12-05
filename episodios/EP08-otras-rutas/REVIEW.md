# EP08 · Otras rutas IFR (preferentes, TEC, NRP) — revisión

- Fuente: FAA-H-8083-15B, Cap. 1, Other Routing, págs. 1-5 a 1-6. NRP contrastado con AC 90-91K (FL 290, 200 NM).
- ACTUALIZACIÓN en pantalla: A/FD → Chart Supplement.
- Voz es-US-AlonsoNeural +2 % / -2 Hz, una sola toma, 229 palabras → 87,19 s; total 88,70 s (cola 1,5 s).
- Escenas: gancho (DEP→ARR por NRP/PREF/TEC), preferentes (planta entre terminales, baja/alta, beneficios,
  ACTUALIZACIÓN y consulta salida/llegada/ruta), tec (radares de aproximación superpuestos, de torre en torre,
  ventajas y dependencia de carga ATC), nrp (EE. UU. + Canadá FL 290+, radios de 200 NM, ruta óptima),
  cierre (FAA/OACI + próximo EP09 cartas IFR en ruta + referencia), cta.
- `check`: 0 errores; aviso aceptado `composition_file_too_large` en `subtitulos.html` (generado).
- Corregidos tras snapshots: fuente de portada en 2 líneas; «AUTORIZACIÓN IFR» sobre los radares; rótulo de ruta
  óptima pisando «200 NM».
- Render: h264 1080x1920 30 fps + AAC, 88,70 s, volumen medio -19,9 dB. Pendiente conocido: sin música; audio medido, no escuchado.

## v5 (2026-12-04)
- Guion ampliado (ritmo pausado, ≤ 180 s); versión anterior en `guion/archivo/`.
- Voz es-US-AlonsoNeural +2 % / -2 Hz, una sola toma → sincronizar --cola 1.5 → subtítulos --sin cta.
- Escenas rediseñadas con paleta más colorida y fragmentos redibujados en SVG de cartas FAA (simbología de la FAA Chart Users' Guide; los ejemplos ilustrativos van rotulados): preferentes (mapa + tabla PREFERRED IFR ROUTES ilustrativa, ACTUALIZACIÓN Chart Supplement), tec (radares APP superpuestos), nrp (FL 290, AC 90-91, 200 NM).
- Cierre con cita única FAA y nuevo llamado «Síguenos para más…» (sin subtítulos durante el bloque).
- `check`: sin errores ni avisos (salvo `composition_file_too_large` en `subtitulos.html`, generado). Snapshots revisados.
- Render delivery 1080×1920 · 30 fps · H.264 + AAC · 133.40 s. `renders/EP08-post.txt` limpio.
- Pendiente conocido: audio medido, no escuchado.

## Portada de la serie (2026-12-05)

Re-render con la portada de 10 s (`tools/intro.py`, video real de cabina + POR + escudo FlyWithMe). Voz, escenas, marco y subtítulos retrasados 10 s con `sincronizar.py`. Duración final: 143.40 s · 1080×1920 · 30 fps · h264/aac. `check --json` sin errores.

## Número de episodio en el fotograma 0 (2026-12-05)

La portada muestra "EP 08" grande desde el primer fotograma (≈2,2 s) para que la cuadrícula del perfil de TikTok/Reels distinga cada video. Re-render entregado.
