# EP15 · Carta de aproximación: margen y briefing — revisión (v1, 2026-12-05)

- Fuente: FAA-H-8083-15B, Cap. 1, págs. 1-12 a 1-16 (Fig. 1-10). Formato de margen según FAA Chart Users' Guide (TPP Terms): AL-18 (FAA), fecha juliana arriba, enmienda y fecha efectiva abajo, coordenadas al centro. Datos del margen y del briefing rotulados como ejemplo.
- ACTUALIZACIÓN: la fecha juliana hoy va en el margen superior (el manual la sitúa abajo).
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma continua.
- Escenas generadas con `tools/escena.py` desde `build.py`; anclas → `sincronizar.py --cola 1.5` → `subtitulos.py --sin cta`.
- `check`: 0 errores (avisos aceptados: container_overflow del borde de .k-panel, composition_file_too_large en subtitulos.html).
- Snapshots revisados; cierre con cita FAA única, CTA textual y firma flyhnd / FlyWithMe · @flyhnd.
- Render: renders/EP15-carta-aproximacion.mp4 · h264/aac · 1080×1920 · 30 fps · 165,60 s (tope 180 s) · 12,5 MB.
- Pendiente de escucha humana del audio (no se escuchó en la revisión automática).

## Portada de la serie (2026-12-05)

Re-render con la portada de 10 s (`tools/intro.py`, video real de cabina + POR + escudo FlyWithMe). Voz, escenas, marco y subtítulos retrasados 10 s con `sincronizar.py`. Duración final: 175.60 s · 1080×1920 · 30 fps · h264/aac. `check --json` sin errores.

## Número de episodio en el fotograma 0 (2026-12-05)

La portada muestra "EP 15" grande desde el primer fotograma (≈2,2 s) para que la cuadrícula del perfil de TikTok/Reels distinga cada video. Re-render entregado.

## Carta original con zoom (2026-12-05)

Escenas centrales rehechas con `tools/carta.py` sobre las páginas oficiales del d-TPP ciclo 2612 de Orlando Executive (KORL), dominio público FAA (17 U.S.C. §105), en `referencias/cartas-2612/`: ILS or LOC RWY 7, NYTES TWO (RNAV) DP, MINEE SIX ARRIVAL (+ continuación) y TAKEOFF MINIMUMS SE-3 pág. L28. Carta completa → acercamiento a la sección → alejamiento → nueva sección; recuadros ámbar sincronizados con la voz. Voz sin cambios. `check --json` sin errores; snapshots revisados.

## Corrección de la fecha juliana (2026-12-05)

A pedido del usuario (≈1:12): la voz decía otra fecha distinta de la impresa. Ahora narra la fecha de la carta real, 26190 = día 190 de 2026, y resalta 26190 en el margen al nombrarla. Voz regenerada en una sola toma, re-sincronizada y re-renderizada: 177,00 s · 1080×1920 · 30 fps · h264/aac.
