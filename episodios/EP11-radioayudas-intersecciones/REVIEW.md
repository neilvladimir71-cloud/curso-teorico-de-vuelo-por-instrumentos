# EP11 · Radioayudas e intersecciones — revisión (v5, 2026-12-05)

- Fuente: FAA-H-8083-15B, Cap. 1, Navigation Features: Types of NAVAIDs + Identifying Intersections, págs. 1-7 a 1-9 (Fig. 1-4 y 1-5). Guion contrastado frase a frase con el manual.
- Añadido fuera del manual, verificado: excepción de reporte obligatorio en "contacto radar" (AIM 5-3-2).
- ACTUALIZACIÓN en pantalla y en el post: AeroNav Products → FAA AIS.
- Simbología redibujada según FAA Chart Users' Guide (2026-07-09): caja VORTAC ALEXANDRIA 116.1 AEX 108 (ejemplo de la guía), NDB en marrón (ELMAR 335 EL rotulado "ejemplo"), △/▲, flecha de localizador con plumas (BC a la izquierda), punta hueca DME, símbolo D con distancia total.
- Guion y voz iniciados por otra sesión (ya eliminada); el usuario aprobó el guion tal cual el 2026-12-05 y se conservó esa voz.
- Voz: es-US-AlonsoNeural +2 % / -2 Hz, una sola toma, 177,82 s.
- Escenas: gancho 11,16 · radioayudas 31,01 · cajas 31,50 · triangulos 23,21 · ndbloc 33,70 · vordme 29,17 · cierre 11,85 · cta 7,73 (sin subtítulos).
- Subtítulos: nuevas sustituciones en tools/subtitulos.py (NDB, TACAN, episodio 11, forma de D, 2 o 3).
- `check`: 0 errores; avisos aceptados: composition_file_too_large (subtitulos.html), un content_overlap informativo LOC/BC durante el fundido.
- Snapshots revisados en 22 instantes; corregida la tarjeta del canal TACAN (3 líneas → 2) que rozaba los subtítulos.
- Render: renders/EP11-radioayudas-intersecciones.mp4 · h264/aac · 1080×1920 · 30 fps · 179,33 s (tope 180 s) · 13,0 MB.
- Pendiente de escucha humana del audio (no se escuchó en la revisión automática).

## Portada de la serie (2026-12-05)

Re-render con la portada de 10 s (`tools/intro.py`, video real de cabina + POR + escudo FlyWithMe). Voz, escenas, marco y subtítulos retrasados 10 s con `sincronizar.py`. Guion recortado (muletillas y transiciones, sin tocar explicaciones ni anclas) y voz regenerada en una sola toma para no pasar de 180 s. Duración final: 178.20 s · 1080×1920 · 30 fps · h264/aac. `check --json` sin errores.

## Número de episodio en el fotograma 0 (2026-12-05)

La portada muestra "EP 11" grande desde el primer fotograma (≈2,2 s) para que la cuadrícula del perfil de TikTok/Reels distinga cada video. Re-render entregado.
