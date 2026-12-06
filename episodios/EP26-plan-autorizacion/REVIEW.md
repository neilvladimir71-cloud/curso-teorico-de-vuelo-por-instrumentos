# EP26 · Del plan de vuelo a la autorización — revisión (v1, 2026-12-05)

- Fuente: FAA-H-8083-15B, Cap. 2, FSS (cont.) y ATC Towers, pág. 2-5 (Fig. 2-6).
- Fig. 2-6 (flight strip) original del manual con recuadros en call sign, salida, altitud y destino.
- ACTUALIZACIÓN verificada en el AIM 5-2-7: si no despega antes del void time, avisar al ATC en ≤ 30 min o se inicia SAR. AIM 5-1: plan borrado como mínimo 2 h después; AIM 5-2-1: rodaje ≤ 10 min antes.
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma continua.
- Portada de 10 s (`tools/intro.py`, video real de cabina) con "EP NN" visible desde el fotograma 0.
- Anclas → `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta` (nuevas sustituciones fonéticas en `tools/subtitulos.py`).
- Sin material con derechos de autor: gráficos SVG propios y figura del manual FAA (dominio público). Fotos reales de cabina: aún no aportadas por el usuario (regla desde EP25); se usaron figuras FAA.
- `check --json`: 0 errores. Avisos aceptados: nested_media y contraste de la portada, composition_file_too_large, container_overflow de 3 px del borde de `.k-panel`, outside_safe_zone del recuadro "EP NN" de la portada aprobada.
- Snapshots revisados; cierre con cita FAA única, CTA textual y firma flyhnd / FlyWithMe · @flyhnd.
- Pendiente de escucha humana del audio.
- Render: renders/EP26-plan-autorizacion.mp4 · h264/aac · 1080×1920 · 30 fps · 141,97 s (tope 180 s).
