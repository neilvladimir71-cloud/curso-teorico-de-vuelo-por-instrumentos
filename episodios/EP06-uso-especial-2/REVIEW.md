# EP06 · Espacio aéreo de uso especial II (MOA, A, MTR, TFR, NSA) — revisión

- Fuente: FAA-H-8083-15B, Cap. 1, Special Use Airspace, pág. 1-4.
- ACTUALIZACIÓN en pantalla: NOTAM = Notice to Air Missions (antes Notice to Airmen).
- Voz es-US-AlonsoNeural +2 % / -2 Hz, una sola toma, 202 palabras → 87,5 s; total 89,0 s (cola 1,5 s).
- Escenas: gancho (mapa cenital MOA·A·TFR·NSA + MTR con reactor), moa (cruce con separación / desvío),
  alerta (A-123 con tráfico, precaución, todos evitan colisiones), mtr (perfil 10 000 MSL / 1500 AGL,
  >250 KT, IR1206·VR1207 vs IR206·VR207), tfr (incendio + causas + NOTAM), nsa (instalación en tierra,
  14 CFR Part 99), cierre (FAA/OACI + próximo EP07 aerovías + referencia), cta.
- `check`: 0 errores; aviso aceptado `composition_file_too_large` en `subtitulos.html` (generado).
- Corregidos tras snapshots: textos a dos líneas solapados (alerta, TFR, NSA), escalados SVG que se
  deformaban (sustituidos por fundidos), V23 bajo 28 px, tiempos de lectura de NOTAM / NSA / IR206.
- Pendiente conocido: sin música; audio medido, no escuchado.

## v5 (2026-12-04)
- Guion ampliado (ritmo pausado, ≤ 180 s); versión anterior en `guion/archivo/`.
- Voz es-US-AlonsoNeural +2 % / -2 Hz, una sola toma → sincronizar --cola 1.5 → subtítulos --sin cta.
- Escenas rediseñadas con paleta más colorida y fragmentos redibujados en SVG de cartas FAA (simbología de la FAA Chart Users' Guide; los ejemplos ilustrativos van rotulados): moa (planta + BOARDMAN MOA rayada), alerta (A-123), mtr (perfil 1,500 AGL + IR-499/VR-207 en carta), tfr (NOTAM FDC ilustrativo, ACTUALIZACIÓN Notice to Air Missions), nsa (CFR Part 99).
- Cierre con cita única FAA y nuevo llamado «Síguenos para más…» (sin subtítulos durante el bloque).
- `check`: sin errores; avisos aceptados: `composition_file_too_large` en `subtitulos.html` (generado) y lectura breve de la caja NOTAM de fondo en tfr. Snapshots revisados.
- Render delivery 1080×1920 · 30 fps · H.264 + AAC · 175.17 s. `renders/EP06-post.txt` limpio.
- Pendiente conocido: audio medido, no escuchado.

## Portada de la serie (2026-12-05)

Re-render con la portada de 10 s (`tools/intro.py`, video real de cabina + POR + escudo FlyWithMe). Voz, escenas, marco y subtítulos retrasados 10 s con `sincronizar.py`. Guion recortado (muletillas y transiciones, sin tocar explicaciones ni anclas) y voz regenerada en una sola toma para no pasar de 180 s. Duración final: 178.23 s · 1080×1920 · 30 fps · h264/aac. `check --json` sin errores.

## Número de episodio en el fotograma 0 (2026-12-05)

La portada muestra "EP 06" grande desde el primer fotograma (≈2,2 s) para que la cuadrícula del perfil de TikTok/Reels distinga cada video. Re-render entregado.
