# EP03 · Clases de espacio aéreo I (A, B, C) — revisión

- Fuente: FAA-H-8083-15B, Cap. 1, Airspace Classification, pág. 1-2 (Fig. 1-1). Cifras sin cambios
  vigentes (14 CFR 71, 91.130, 91.131; AIM cap. 3).
- Voz es-MX-JorgeNeural +15 %, pausa 0.3 → 80.46 s; total 81.96 s (cola 1.5 s).
- Escenas: gancho (miniatura con las 6 clases y corte lateral), clasea (perfil 18 000 MSL–FL 600 +
  12 NM sobre el agua + SOLO IFR), claseb (pastel invertido por capas, 10 000 MSL, autorización ATC,
  separación), clasec (núcleo 5 NM SFC–4000 AGL, anillo 10 NM 1200–4000, área exterior, radio
  bidireccional), cierre (aclaración FAA/OACI + próximo EP04 + referencia), cta (Hotmart + marca @flyhnd).
- `check`: sin errores; aviso aceptado `composition_file_too_large` (subtítulos generados).
- Snapshots revisados en 20 instantes; corregidos: rótulo "costa" sobre la línea de 12 NM y
  "ÁREA EXTERIOR" tapado por el núcleo de la Clase C.
- Pendiente conocido: sin música; audio medido, no escuchado.

## v3 (2026-12-03)
- Narración regenerada en **una sola toma continua** de edge-tts (`tools/narracion.py` ya no concatena
  escenas), voz `es-US-AlonsoNeural` a ritmo natural (+0 %; EP01 +5 %), guion condensado.
- Cierre nuevo sin Hotmart ("Prepárate para dar el gran salto…"), en pantalla y narrado.
- `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta` → `check` sin errores.

## v4 (2026-12-03)
- Guion reescrito en estilo conversacional (gancho con ¿?), versión fonética para edge-tts;
  pantalla y subtítulos con siglas reales (`oaci` → OACI añadido a `subtitulos.py`).
- Voz es-US-AlonsoNeural +2 % / -2 Hz en una sola toma; anclas revisadas; `check` sin errores.

## v5 (2026-12-04)
- Cierre nuevo «Síguenos para más, muy pronto nuestra serie teórica de Vuelo por Instrumentos Avanzados.» (narrado y en pantalla, sin subtítulos).
- Cita única «Información basada en el manual Instrument Flying Handbook (FAA-H-8083-15B) de la FAA USA.»; eliminada la aclaración de diferencias entre países.
- Voz regenerada (es-US-AlonsoNeural +2 % / -2 Hz, una toma) → sincronizar --cola 1.5 → subtítulos --sin cta → check sin errores.
- Render delivery 1080×1920 · 30 fps · H.264 + AAC · 81.93 s. `renders/EP03-post.txt` limpio.

## Portada de la serie (2026-12-05)

Re-render con la portada de 10 s (`tools/intro.py`, video real de cabina + POR + escudo FlyWithMe). Voz, escenas, marco y subtítulos retrasados 10 s con `sincronizar.py`. Duración final: 91.93 s · 1080×1920 · 30 fps · h264/aac. `check --json` sin errores.

## Número de episodio en el fotograma 0 (2026-12-05)

La portada muestra "EP 03" grande desde el primer fotograma (≈2,2 s) para que la cuadrícula del perfil de TikTok/Reels distinga cada video. Re-render entregado.
