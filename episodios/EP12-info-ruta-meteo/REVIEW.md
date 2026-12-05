# EP12 · Otra información de ruta + meteorología y comunicaciones — revisión (v1, 2026-12-05)

- Fuente: FAA-H-8083-15B, Cap. 1, págs. 1-9 a 1-10 (Fig. 1-4). Simbología según FAA Chart Users' Guide (2026-07-09): COP, límites y sitios remotos ARTCC, recuadros FSS/RCO, A de ASOS/AWOS.
- ACTUALIZACIÓN: AFSS → FSS (recuadro sombreado solo en Alaska); HIWAS suspendido (2020); TWEB ya no existe.
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma continua.
- Escenas generadas con `tools/escena.py` desde `build.py`; anclas → `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta`.
- `check`: 0 errores (avisos aceptados: container_overflow del borde de .k-panel, composition_file_too_large en subtitulos.html).
- Snapshots revisados; cierre con cita FAA única, CTA textual y firma flyhnd / FlyWithMe · @flyhnd.
- Render: renders/EP12-info-ruta-meteo.mp4 · h264/aac · 1080×1920 · 30 fps · 173,00 s (tope 180 s) · 12,8 MB.
- Pendiente de escucha humana del audio (no se escuchó en la revisión automática).

## Portada de la serie (2026-12-05)

Re-render con la portada de 10 s (`tools/intro.py`, video real de cabina + POR + escudo FlyWithMe). Voz, escenas, marco y subtítulos retrasados 10 s con `sincronizar.py`. Guion recortado (muletillas y transiciones, sin tocar explicaciones ni anclas) y voz regenerada en una sola toma para no pasar de 180 s. Duración final: 178.50 s · 1080×1920 · 30 fps · h264/aac. `check --json` sin errores.

## Número de episodio en el fotograma 0 (2026-12-05)

La portada muestra "EP 12" grande desde el primer fotograma (≈2,2 s) para que la cuadrícula del perfil de TikTok/Reels distinga cada video. Re-render entregado.
