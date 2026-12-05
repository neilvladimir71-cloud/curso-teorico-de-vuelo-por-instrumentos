# EP02 · NAS — revisión

- Render: `renders/EP02-nas.mp4` · 80.37 s · 1080×1920 · 30 fps · H.264 + AAC 48 kHz · −16.9 LUFS integrado.
- `check`: sin errores; único aviso aceptado: `composition_file_too_large` en `subtitulos.html` (generado).
- Snapshots revisados en 19 instantes (0–80 s). Corregido tras revisión:
  - `capitulo`: rótulo "CLASIFICACIÓN DEL ESPACIO AÉREO" recortado arriba → movido dentro de la banda A;
    etiqueta "TERMINAL" izquierda cruzada por la línea de ascenso → reubicada a la derecha de la línea.
  - `evolucion`: el tween `x` del satélite anulaba su `translate` (quedaba sobre el rótulo FL) →
    grupo exterior con la posición, satélite y señal desplazados a la derecha.
- Reglas de la serie: referencia FAA visible ≈13 s en el cierre (28 px); CTA Hotmart textual en pantalla y
  narrado (≈13 s, sin subtítulos); aclaración FAA/OACI narrada y en pantalla (escena `oaci`) y en el `.txt`;
  3 temas avanzados por ser el primer episodio del Cap. 1.
- Pendiente conocido: sin música ambiental (no hay pista en el proyecto); audio medido, no escuchado.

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
- Render delivery 1080×1920 · 30 fps · H.264 + AAC · 71.86 s. `renders/EP02-post.txt` limpio.

## Portada de la serie (2026-12-05)

Re-render con la portada de 10 s (`tools/intro.py`, video real de cabina + POR + escudo FlyWithMe). Voz, escenas, marco y subtítulos retrasados 10 s con `sincronizar.py`. Duración final: 81.87 s · 1080×1920 · 30 fps · h264/aac. `check --json` sin errores.
