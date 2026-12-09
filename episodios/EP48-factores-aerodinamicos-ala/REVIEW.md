# EP48 · Introducción al Cap. 4, el ala y repaso de aerodinámica (abre el Cap. 4) — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 4, Introduction, The Wing y Review of Basic Aerodynamics (inicio), págs. 4-1 y 4-2;
  Fig. 4-1 (The airfoil) y Fig. 4-2 (Angle of attack and relative wind).
- **División del Cap. 4**: EP48–EP63, aprobada por el usuario el 2026-12-08 (ver `EPISODIOS.md`).
- **Guion**: `guion/EP48_narracion.txt` (≈ 363 palabras con cierre), aprobado por el usuario el 2026-12-08.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 142,44 s.
- **Duración**: 153,94 s (portada 10 s + voz 142,44 s + cola 1,5 s), por debajo del tope de 180 s.
- **3 temas avanzados** (verificados en el índice del manual): esperas (Cap. 10, Holding Procedures, 10-10),
  cabeceo/potencia en la senda del ILS (Cap. 9, 9-35) y encuentro inadvertido con hielo (Cap. 11, 11-2).
- Sin ACTUALIZACIONES ni cifras regulatorias. Regla 4C: estas páginas tratan el ala del avión; el manual no compara
  con el helicóptero y no se inventan diferencias.
- `tools/subtitulos.py`: nuevas sustituciones "episodio cuarenta y ocho/nueve" → "episodio 48/49" (sin ellas salía
  "episodio 40 y ocho").

## Material gráfico (todo de libre uso)
- Págs. 4-1 y 4-2, Fig. 4-1 y Fig. 4-2 de FAA-H-8083-15B, dominio público (17 U.S.C. §105), con zoom y resaltado.
- SVG propios: perfil alar por capas (bordes de ataque y de salida, cuerda y su longitud, curvatura media y máxima);
  viento relativo, trayectoria y ángulo de ataque animado (el perfil gira 10° y aparece el arco AOA).
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos: archivo grande y los de la portada (medios anidados, contraste, "EP 48" a 2 px del borde
  derecho de la zona segura de TikTok: diseño de portada aprobado e igual en toda la serie).

## Revisión de capturas
- Corregido: subtítulo "episodio 40 y ocho"; la Fig. 4-1 completa quedaba pequeña: ahora acerca a cada rótulo
  (Leading edge, Trailing edge, Mean chord line, Mean camber line, Upper/Lower camber); arco AOA diminuto y con el
  perfil girado al revés (ángulo negativo): ahora borde de ataque arriba, arco grande y rótulos sin solaparse.

## Render
- `renders/EP48-factores-aerodinamicos-ala.mp4`: 153,97 s · 1080×1920 · 30 fps · h264/aac · 35,4 MB (ffprobe 2026-12-08).
