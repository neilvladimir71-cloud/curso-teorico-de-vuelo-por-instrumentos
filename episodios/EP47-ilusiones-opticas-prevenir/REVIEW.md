# EP47 · Ilusiones ópticas II y cómo prevenir errores de aterrizaje (cierra el Cap. 3) — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 3, Water Refraction, Haze, Fog, Ground Lighting Illusions y How To Prevent
  Landing Errors Due to Optical Illusions, págs. 3-9 y 3-10 (fin del Cap. 3).
- **Guion**: `guion/EP47_narracion.txt` (360 palabras con cierre), aprobado por el usuario el 2026-12-08.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 145,22 s.
- **Duración**: 156,72 s (portada 10 s + voz 145,22 s + cola 1,5 s), por debajo del tope de 180 s.
- **ACTUALIZACIÓN**: el manual cita el A/FD (Airport/Facility Directory); hoy es el *Chart Supplement* (FAA AIS).
- Regla 4C: el manual no distingue avión y helicóptero; no se menciona. Los 3 temas avanzados irán en el EP48 (abre el Cap. 4).
- `tools/subtitulos.py`: nuevas sustituciones "el vasi" → "el VASI", "el papi" → "el PAPI", "capítulo cuatro" → "capítulo 4".

## Material gráfico (todo de libre uso)
- Págs. 3-9 y 3-10 de FAA-H-8083-15B, dominio público (17 U.S.C. §105), con zoom y resaltado del texto que nombra la voz.
- SVG propios en pantalla dividida (regla 4B): "LO QUE VES" (lluvia en el parabrisas, bruma, aire claro, niebla,
  fila de luces de carretera, pista iluminada de noche) y "DE PERFIL" con la senda normal (verde) y la de la
  ilusión (magenta: baja, alta o empinada); PAPI (4 blancas = alto; 2 + 2 = en senda) y perfil con MDA y VDP.
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos: archivo grande y los de la portada (medios anidados, contraste, "EP 47" a 2 px del borde
  derecho de la zona segura de TikTok: diseño de portada aprobado e igual en toda la serie).

## Revisión de capturas
- Corregido: ancla de "iluminada" (la 1.ª aparición era la carretera), notas y paneles PAPI/VDP con poco tiempo en
  pantalla, rojo del PAPI sin token en la subcomposición, "SUSTENTACIÓN" fuera de la zona segura, contraste de la
  niebla y rótulo "DESCIENDE AQUÍ" encima de la senda.

## Render
- `renders/EP47-ilusiones-opticas-prevenir.mp4`: 156,73 s · 1080×1920 · 30 fps · h264/aac · 37,5 MB (ffprobe 2026-12-08).
