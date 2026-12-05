# EP07 · Aerovías federales (Victor, Jet, RNAV) — revisión

- Fuente: FAA-H-8083-15B, Cap. 1, Federal Airways, págs. 1-4 a 1-5 (Fig. 1-2).
- Cifras contrastadas con AIM 5-3-4 / AIP ENR 3 (Jet 18,000 MSL–FL 450; Q alta, T baja).
- Voz es-US-AlonsoNeural +2 % / -2 Hz, una sola toma, 197 palabras → 78,34 s; total 79,84 s (cola 1,5 s).
- Escenas: gancho (red de aerovías entre VOR), eje (planta con 4 NM a cada lado + perfil 1,200 AGL y hueco
  de área P), victor (perfil 1,200 AGL–18,000 MSL + planta V23 impar / V520 par + V287-495-500), jet
  (perfil 18,000 MSL–FL 450 en Clase A, J12), rnav (Q/T en azul, RNAV aleatoria entre WPT con radar y
  responsabilidad del piloto), cierre (FAA/OACI + próximo EP08 + referencia), cta.
- `check`: 0 errores; aviso aceptado `composition_file_too_large` en `subtitulos.html` (generado).
- Corregidos tras snapshots: título de portada que pisaba el subtítulo; rótulo TEC sobre el círculo.
- Pendiente conocido: sin música; audio medido, no escuchado.

## v5 (2026-12-04)
- Guion ampliado (ritmo pausado, ≤ 180 s); versión anterior en `guion/archivo/`.
- Voz es-US-AlonsoNeural +2 % / -2 Hz, una sola toma → sincronizar --cola 1.5 → subtítulos --sin cta.
- Escenas rediseñadas con paleta más colorida y fragmentos redibujados en SVG de cartas FAA (simbología de la FAA Chart Users' Guide; los ejemplos ilustrativos van rotulados): eje (VOR, V520, ±4 NM, piso 1,200 AGL), victor (Fig. 1-2: V23, V520, impares/pares), jet (Clase A, J12 en carta HIGH), rnav (leyenda Q/T azul, RNAV aleatoria).
- Cierre con cita única FAA y nuevo llamado «Síguenos para más…» (sin subtítulos durante el bloque).
- `check`: sin errores ni avisos (salvo `composition_file_too_large` en `subtitulos.html`, generado). Snapshots revisados.
- Render delivery 1080×1920 · 30 fps · H.264 + AAC · 148.70 s. `renders/EP07-post.txt` limpio.
- Pendiente conocido: audio medido, no escuchado.

## Portada de la serie (2026-12-05)

Re-render con la portada de 10 s (`tools/intro.py`, video real de cabina + POR + escudo FlyWithMe). Voz, escenas, marco y subtítulos retrasados 10 s con `sincronizar.py`. Duración final: 158.70 s · 1080×1920 · 30 fps · h264/aac. `check --json` sin errores.

## Número de episodio en el fotograma 0 (2026-12-05)

La portada muestra "EP 07" grande desde el primer fotograma (≈2,2 s) para que la cuadrícula del perfil de TikTok/Reels distinga cada video. Re-render entregado.
