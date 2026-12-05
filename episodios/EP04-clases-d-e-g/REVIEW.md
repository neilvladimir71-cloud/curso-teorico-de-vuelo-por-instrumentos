# EP04 · Clases de espacio aéreo II (D, E, G) — revisión

- Fuente: FAA-H-8083-15B, Cap. 1, Airspace Classification, pág. 1-2 (Fig. 1-1).
- Voz es-MX-JorgeNeural +15 %, pausa 0.3 → 75.61 s; total 77.13 s · −16.7 LUFS.
- Escenas: gancho (miniatura D·E·G), clased (cilindro SFC–2500 AGL, a medida, IAP contenido, radio
  bidireccional), clasee (aerovía V desde 1200 AGL, transición desde 700 AGL, 14 500–18 000 MSL, E sobre
  FL 600), claseg (corte completo tipo Fig. 1-1, G no controlado, torre temporal), cierre (FAA/OACI +
  próximo EP05 uso especial + referencia), cta (Hotmart + marca @flyhnd).
- Corregidos tras snapshots: rótulo "ft" encimado con SFC; cierre compactado para no rozar subtítulos;
  avance P/R/W adelantado.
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
- Render delivery 1080×1920 · 30 fps · H.264 + AAC · 80.06 s. `renders/EP04-post.txt` limpio.

## Portada de la serie (2026-12-05)

Re-render con la portada de 10 s (`tools/intro.py`, video real de cabina + POR + escudo FlyWithMe). Voz, escenas, marco y subtítulos retrasados 10 s con `sincronizar.py`. Duración final: 90.07 s · 1080×1920 · 30 fps · h264/aac. `check --json` sin errores.

## Número de episodio en el fotograma 0 (2026-12-05)

La portada muestra "EP 04" grande desde el primer fotograma (≈2,2 s) para que la cuadrícula del perfil de TikTok/Reels distinga cada video. Re-render entregado.
