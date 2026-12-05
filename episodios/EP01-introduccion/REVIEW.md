# REVIEW · EP01 Introducción

- **Entrega**: `renders/EP01-introduccion.mp4` · 1080×1920 · 30 fps · H.264 + AAC 48 kHz · 88,93 s
  (dentro de 60–90 s) · −16,7 LUFS integrados, pico −2,1 dBFS. `renders/EP01-post.txt`.
- **Decisiones**: guion condensado de 255 a 219 palabras sin quitar ningún tema del manual; voz
  es-MX-JorgeNeural +20 %. Siete escenas ancladas a palabras (`tools/sincronizar.py`). Requisitos de 61.65/61.57
  verificados en eCFR; la etiqueta "ACTUALIZACIÓN: PTS → ACS" aparece en la tarjeta del IPC. Referencia FAA visible 5,5 s en el cierre.
- **Medido**: check sin errores; snapshots de cada escena; ffprobe/ebur128 del MP4.
  **No escuchado**: la voz se midió, nadie la oyó, así que conviene revisar la pronunciación de las siglas (VOR, DME, ILS, GPS, IFR).
- **Sin música**: no hay fuente de música disponible; solo voz.
- **Plano más débil**: las tres maniobras de la escena de entrenamiento se dibujan rápido
  (~1 s cada una). Con más tiempo: más aire entre ellas o un solo panel grande.
- **Aviso mantenido**: `composition_file_too_large` en `subtitulos.html` (archivo generado).

## v2 (reglas 4 y 5)
- Guion condensado (sin perder cifras): +20 %, pausa 0.2 s → voz 88.06 s; total 89.27 s.
- Escena `cierre` rehecha: aclaración normativa FAA/OACI (narrada y en pantalla) + avance EP02 + referencia FAA.
- Nueva escena `cta` (Hotmart, textual, sin subtítulos, referencia FAA visible ≈12 s).
- Corregido: línea de suelo del perfil visible antes de tiempo; chip "PRÓXIMO" pegado a la nota.
- Render: 1080×1920 · 30 fps · H.264 + AAC · −16.8 LUFS.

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
- Render delivery 1080×1920 · 30 fps · H.264 + AAC · 79.10 s. `renders/EP01-post.txt` limpio.

## Portada de la serie (2026-12-05)

Re-render con la portada de 10 s (`tools/intro.py`, video real de cabina + POR + escudo FlyWithMe). Voz, escenas, marco y subtítulos retrasados 10 s con `sincronizar.py`. Duración final: 89.10 s · 1080×1920 · 30 fps · h264/aac. `check --json` sin errores.
