# EP14 · TPP, DP y STAR — revisión (v1, 2026-12-05)

- Fuente: FAA-H-8083-15B, Cap. 1, págs. 1-11 a 1-12 (Fig. 1-8 y 1-9).
- Publicación real: texto del ODP de ADA MUNI (ADH), AMDT 3 09127, tomado de la Fig. 1-8 del manual y rotulado "Fig. 1-8 · no vigente". STAR y plan de vuelo ("NO STAR" en Remarks) como esquema.
- ACTUALIZACIÓN: AeroNav Products → FAA AIS.
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma continua.
- Escenas generadas con `tools/escena.py` desde `build.py`; anclas → `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta`.
- `check`: 0 errores (avisos aceptados: container_overflow del borde de .k-panel, composition_file_too_large en subtitulos.html).
- Snapshots revisados; cierre con cita FAA única, CTA textual y firma flyhnd / FlyWithMe · @flyhnd.
- Render: renders/EP14-salidas-llegadas.mp4 · h264/aac · 1080×1920 · 30 fps · 159,23 s (tope 180 s) · 12,6 MB.
- Pendiente de escucha humana del audio (no se escuchó en la revisión automática).

## Portada de la serie (2026-12-05)

Re-render con la portada de 10 s (`tools/intro.py`, video real de cabina + POR + escudo FlyWithMe). Voz, escenas, marco y subtítulos retrasados 10 s con `sincronizar.py`. Duración final: 169.23 s · 1080×1920 · 30 fps · h264/aac. `check --json` sin errores.
