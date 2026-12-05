# EP13 · Nuevas tecnologías — revisión (v1, 2026-12-05)

- Fuente: FAA-H-8083-15B, Cap. 1, págs. 1-10 a 1-11. Maquetas de MFD (mapa móvil) y EFB; base de datos cada 28 días.
- ACTUALIZACIÓN: A/FD → Chart Supplement.
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma continua.
- Escenas generadas con `tools/escena.py` desde `build.py`; anclas → `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta`.
- `check`: 0 errores (avisos aceptados: container_overflow del borde de .k-panel, composition_file_too_large en subtitulos.html).
- Snapshots revisados; cierre con cita FAA única, CTA textual y firma flyhnd / FlyWithMe · @flyhnd.
- Render: renders/EP13-nuevas-tecnologias.mp4 · h264/aac · 1080×1920 · 30 fps · 147,03 s (tope 180 s) · 11,0 MB.
- Pendiente de escucha humana del audio (no se escuchó en la revisión automática).

## Portada de la serie (2026-12-05)

Re-render con la portada de 10 s (`tools/intro.py`, video real de cabina + POR + escudo FlyWithMe). Voz, escenas, marco y subtítulos retrasados 10 s con `sincronizar.py`. Duración final: 157.03 s · 1080×1920 · 30 fps · h264/aac. `check --json` sin errores.

## Número de episodio en el fotograma 0 (2026-12-05)

La portada muestra "EP 13" grande desde el primer fotograma (≈2,2 s) para que la cuadrícula del perfil de TikTok/Reels distinga cada video. Re-render entregado.
