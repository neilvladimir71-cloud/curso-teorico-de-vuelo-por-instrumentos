# EP05 · Espacio aéreo de uso especial I (P, R, W) — revisión

- Fuente: FAA-H-8083-15B, Cap. 1, Special Use Airspace, págs. 1-2 a 1-4.
- ACTUALIZACIONES en pantalla: áreas W desde 3 NM de la costa (AIM 3-4-4 / FAA JO 7400.2 cap. 24; el manual
  dice 12 NM); cartas en ruta de FAA AIS (antes AeroNav Products).
- Voz es-US-AlonsoNeural +2 % / -2 Hz, una sola toma, 205 palabras → 84,05 s; total 85,55 s (cola 1,5 s).
- Escenas: gancho (mapa cenital P·R·W con ruta que cruza P), definicion (confina / limita + campos de la
  carta), prohibida (P-123 rayada, directa descartada y desvío), restringida (R-5701 inactiva → cruce
  directo; activa → ruta que la evita), advertencia (costa, W-123, regla 12 NM tachada / 3 NM vigente),
  cierre (FAA/OACI + próximo EP06 + referencia), cta (cierre del curso + marca @flyhnd).
- `check`: sin errores; aviso aceptado `composition_file_too_large` en `subtitulos.html` (generado).
- Corregidos tras snapshots: etiqueta de serie que pisaba el chip EP; título W en dos líneas; texto de
  peligros que pisaba el mapa R.
- Pendiente conocido: sin música; audio medido, no escuchado.

## v5 (2026-12-04)
- Cierre nuevo «Síguenos para más, muy pronto nuestra serie teórica de Vuelo por Instrumentos Avanzados.» (narrado y en pantalla, sin subtítulos).
- Cita única «Información basada en el manual Instrument Flying Handbook (FAA-H-8083-15B) de la FAA USA.»; eliminada la aclaración de diferencias entre países.
- Voz regenerada (es-US-AlonsoNeural +2 % / -2 Hz, una toma) → sincronizar --cola 1.5 → subtítulos --sin cta → check sin errores.
- Render delivery 1080×1920 · 30 fps · H.264 + AAC · 79.36 s. `renders/EP05-post.txt` limpio.

## Portada de la serie (2026-12-05)

Re-render con la portada de 10 s (`tools/intro.py`, video real de cabina + POR + escudo FlyWithMe). Voz, escenas, marco y subtítulos retrasados 10 s con `sincronizar.py`. Duración final: 89.37 s · 1080×1920 · 30 fps · h264/aac. `check --json` sin errores.

## Número de episodio en el fotograma 0 (2026-12-05)

La portada muestra "EP 05" grande desde el primer fotograma (≈2,2 s) para que la cuadrícula del perfil de TikTok/Reels distinga cada video. Re-render entregado.
