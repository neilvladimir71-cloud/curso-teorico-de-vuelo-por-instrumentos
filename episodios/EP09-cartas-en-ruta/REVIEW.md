# EP09 · Cartas IFR en ruta + Información de aeropuertos — revisión

- Fuente: FAA-H-8083-15B, Cap. 1, IFR En Route Charts + Airport Information, págs. 1-5 a 1-6 (Fig. 1-3).
- ACTUALIZACIÓN en pantalla: AeroNav Products → FAA AIS. Ciclo de 56 días verificado en faa.gov (IFR Enroute Low Altitude).
- Voz es-US-AlonsoNeural +2 % / -2 Hz, una sola toma, 231 palabras → 87,67 s; total 89,17 s (cola 1,5 s).
- Escenas: gancho (recorte de carta en ruta), objetivo (corredor de aerovía + altitud autorizada + ACTUALIZACIÓN),
  alta (J12, Q120, VOR 117.9, distancia, área R), baja (portada: mapa índice, OROCA, fecha; ciclo 56 días),
  aeropuertos (azul/verde, marrón, estrella, caja C/D), cierre (FAA/OACI + próximo EP10 + referencia), cta.
- `check`: 0 errores; aviso aceptado `composition_file_too_large` en `subtitulos.html` (generado).
- Corregidos tras snapshots: fuente de portada y títulos en 2 líneas; distancia «84» sobre la J12; rótulos del avance EP10;
  `line_unread` del cuadro ACTUALIZACIÓN (aparece antes).
- Render: h264 1080x1920 30 fps + AAC, 89,20 s, volumen medio -19,9 dB. Sin música; audio medido, no escuchado.

## v5 (2026-12-04)
- Guion ampliado (ritmo pausado, ≤ 180 s); versión anterior en `guion/archivo/`.
- Voz es-US-AlonsoNeural +2 % / -2 Hz, una sola toma → sincronizar --cola 1.5 → subtítulos --sin cta.
- Escenas rediseñadas con paleta más colorida y fragmentos redibujados en SVG de cartas FAA (simbología de la FAA Chart Users' Guide; los ejemplos ilustrativos van rotulados): objetivo (carta baja de ejemplo: V330, PINE, caja JACKSON, OROCA 16¹; ACTUALIZACIÓN FAA AIS), alta (J12, Q00, caja ALEXANDRIA 116.1 AEX, ≤ 260 NM), baja (portada esquemática con mapa índice, OROCA 12⁵, IR-499, leyenda, ciclo 56 días), aeropuertos (bloque de datos de la guía de cartas FAA, Jackson Hole verde / Alpine 46U marrón, estrellas, caja D).
- Cierre con cita única FAA y nuevo llamado «Síguenos para más…» (sin subtítulos durante el bloque).
- `check`: sin errores ni avisos (salvo `composition_file_too_large` en `subtitulos.html`, generado). Snapshots revisados.
- Render delivery 1080×1920 · 30 fps · H.264 + AAC · 174.10 s. `renders/EP09-post.txt` limpio.
- Pendiente conocido: audio medido, no escuchado.

## Portada de la serie (2026-12-05)

Re-render con la portada de 10 s (`tools/intro.py`, video real de cabina + POR + escudo FlyWithMe). Voz, escenas, marco y subtítulos retrasados 10 s con `sincronizar.py`. Guion recortado (muletillas y transiciones, sin tocar explicaciones ni anclas) y voz regenerada en una sola toma para no pasar de 180 s. Duración final: 178.20 s · 1080×1920 · 30 fps · h264/aac. `check --json` sin errores.

## Número de episodio en el fotograma 0 (2026-12-05)

La portada muestra "EP 09" grande desde el primer fotograma (≈2,2 s) para que la cuadrícula del perfil de TikTok/Reels distinga cada video. Re-render entregado.
