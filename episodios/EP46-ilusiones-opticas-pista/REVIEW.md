# EP46 · Ilusiones ópticas I: ancho de pista, pendientes y terreno sin rasgos — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 3, Optical Illusions (introducción), Runway Width Illusion, Runway and Terrain
  Slopes Illusion y Featureless Terrain Illusion, pág. 3-9; Fig. 3-9 (Runway width and slope illusions), pág. 3-10.
- **Guion**: `guion/EP46_narracion.txt` (336 palabras con cierre), aprobado por el usuario el 2026-12-08.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 127,39 s.
- **Duración**: 138,89 s (portada 10 s + voz 127,39 s + cola 1,5 s), por debajo del tope de 180 s.
- Sin ACTUALIZACIONES ni cifras regulatorias. Regla 4C: el manual no distingue avión y helicóptero; no se menciona.
- `tools/subtitulos.py`: nueva sustitución "figura tres nueve" → "figura 3-9".

## Material gráfico (todo de libre uso)
- Pág. 3-9 y **Fig. 3-9** (pág. 3-10) de FAA-H-8083-15B, dominio público (17 U.S.C. §105), con zoom y resaltado.
- SVG propios en pantalla dividida (regla 4B): arriba "LO QUE VES" (pista angosta/ancha, en pendiente, luces de pista
  en la oscuridad); abajo "DE PERFIL" con la senda normal (verde) y la senda por la ilusión (magenta, baja o alta).
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos: archivo grande y los de la portada (medios anidados, contraste, "EP 46" a 2 px del borde
  derecho de la zona segura de TikTok: diseño de portada aprobado e igual en toda la serie).

## Revisión de capturas
- Corregido: subtítulo del gancho que se metía en el panel ("Pistas que engañan"); paneo superpuesto en la pista
  de pendiente; la Fig. 3-9 completa era ilegible: ahora acerca a los textos 3-9A y 3-9B y resalta cada caso.

## Render
- `renders/EP46-ilusiones-opticas-pista.mp4`: 138,90 s · 1080×1920 · 30 fps · h264/aac · 33,2 MB (ffprobe 2026-12-08).
