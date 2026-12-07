# Tráiler del canal FlyWithMe — revisión

| Archivo (`canal/entregables/`) | Uso | Formato | Duración |
|---|---|---|---|
| `presentacion-vertical-1080x1920.mp4` | Video fijado en TikTok, Instagram y YouTube Shorts | 1080×1920, 30 fps, h264/aac | 62.6 s |
| `presentacion-horizontal-1920x1080.mp4` | Tráiler del canal de YouTube y video de la Página de Facebook | 1920×1080, 30 fps, h264/aac | 62.6 s |
| `presentacion-post.txt` | Texto para publicar (igual en todas las redes) | — | — |

- Guion: `guion/CANAL_presentacion.txt` (aprobado por el usuario). Voz: edge-tts es-US-AlonsoNeural +2 % / -2 Hz, una toma (51.14 s).
- Construcción: `canal/presentacion/build_vertical.py` (escenas de la serie + `sincronizar.py` + `subtitulos.py`) y
  `canal/presentacion/build_horizontal.py` (un solo index.html; reutiliza los clips de la vertical y la secuencia de `tools/intro.py`).
- v2 (2026-12-07, aprobada por el usuario): "la cabina real del helicóptero que vuelo" → "fotos de equipos reales de cabina" (su helicóptero no es IFR); nueva tarjeta SIMULADOR (PC o consola) en "Para ti".
- Portada: video real de flyhnd (`media/intro/`), en la horizontal recortado a 16:9 a pantalla completa.
- Imágenes: foto del panel de radios de flyhnd (GNS 530 / GTX 330), presentada como equipo real, no como cabina IFR; fragmentos de EP04, EP16 y EP28 (propios).
- Música HeyGen (opción C) y SFX Pixabay de la portada, como en la serie.
- `check` sin errores en ambas (HyperFrames 0.10.17; la 0.10.18 aún no se podía descargar de npm). Avisos aceptados:
  archivo de composición grande, densidad del timeline, 2 líneas de subtítulo rápidas en la horizontal.
- Renderizado el 2026-12-07 con `render -q delivery`.
