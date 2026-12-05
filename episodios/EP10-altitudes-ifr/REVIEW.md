# EP10 · Altitudes IFR publicadas (MEA, MOCA, MRA, MCA, MAA, «T» lateral) — revisión

- Fuente: FAA-H-8083-15B, Cap. 1, Charted IFR Altitudes, págs. 1-6 a 1-7 (Fig. 1-2 y 1-4).
- 1,000 / 2,000 ft y MOCA a 22 NM contrastados con 14 CFR 91.177 (eCFR). ACTUALIZACIÓN (solo en el .txt): AeroNav → FAA AIS.
- Voz es-US-AlonsoNeural +2 % / -2 Hz, una sola toma, 207 palabras → 83,09 s; total 84,59 s (cola 1,5 s).
- Escenas: gancho (perfil MAA/MEA/MOCA), mea (señal + 1,000 ft llano / 2,000 ft montaña, sin garantía de comunicación),
  moca (22 NM, rótulo 4000 / *3400), mra (intersección desde VOR fuera de ruta, MRA 9300, DME), mca (ascenso a la MCA,
  V24 8000 SE), maa (MAA-15000 + «T» de lado), cierre (FAA/OACI + próximo EP11 + referencia), cta.
- `check`: 0 errores; aviso aceptado `composition_file_too_large` en `subtitulos.html` (generado).
- Corregidos tras snapshots: fuente de portada en 2 líneas; rótulo MCA sobre la trayectoria; título del avance EP11 en 2 líneas.
- Render: h264 1080x1920 30 fps + AAC, 84,60 s, volumen medio -19,7 dB. Sin música; audio medido, no escuchado.

## v5 (2026-12-04)
- Guion ampliado (ritmo pausado, ≤ 180 s); versión anterior en `guion/archivo/`.
- Voz es-US-AlonsoNeural +2 % / -2 Hz, una sola toma → sincronizar --cola 1.5 → subtítulos --sin cta.
- Escenas rediseñadas con paleta más colorida y fragmentos redibujados en SVG de cartas FAA (simbología de la FAA Chart Users' Guide; los ejemplos ilustrativos van rotulados): mea (perfil señal/terreno, 1,000/2,000 ft, MEA GAP y MEA direccionales SABAT–LAMON 13000/10000/*8100), moca (22 NM, 15000/13300G/*13300 + *3400 del manual), mra (línea de vista, DME, bandera R MRA 10000 + MRA 9300 del manual), mca (perfil de ascenso, bandera X V24 8000 SE), maa (MAA-15000, T de lado, aerovía cortada sin símbolo).
- Cierre con cita única FAA y nuevo llamado «Síguenos para más…» (sin subtítulos durante el bloque).
- `check`: sin errores ni avisos (salvo `composition_file_too_large` en `subtitulos.html`, generado). Snapshots revisados.
- Render delivery 1080×1920 · 30 fps · H.264 + AAC · 161.47 s. `renders/EP10-post.txt` limpio.
- Pendiente conocido: audio medido, no escuchado.

## Portada de la serie (2026-12-05)

Re-render con la portada de 10 s (`tools/intro.py`, video real de cabina + POR + escudo FlyWithMe). Voz, escenas, marco y subtítulos retrasados 10 s con `sincronizar.py`. Duración final: 171.47 s · 1080×1920 · 30 fps · h264/aac. `check --json` sin errores.

## Número de episodio en el fotograma 0 (2026-12-05)

La portada muestra "EP 10" grande desde el primer fotograma (≈2,2 s) para que la cuadrícula del perfil de TikTok/Reels distinga cada video. Re-render entregado.
