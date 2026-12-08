# EP38 · Visión con poca y con mucha luz — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 3, Eyes → Vision Under Dim and Bright Illumination, pág. 3-3 (sin figura propia).
- **Guion**: `guion/EP38_narracion.txt` (338 palabras), aprobado por el usuario el 2026-12-07.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 133,10 s.
- **Duración**: 144,6 s (portada 10 s + voz 133,1 s + cola 1,5 s), por debajo del tope de 180 s.
- Sin ACTUALIZACIONES: no hay cifras regulatorias (30 min, 20 min y 5,000 ft son del propio manual). Regla 4C: el manual
  no distingue avión y helicóptero; no se menciona.

## Material gráfico (todo de libre uso)
- Pág. 3-3 (pág. PDF 70) de FAA-H-8083-15B: dominio público (17 U.S.C. §105). Página completa → zoom a la columna
  izquierda (dark adaptation, 30 minutes, dim red, 20 minutes) y a la derecha (5,000 feet, carbon monoxide, vitamin A,
  bright sunlight), resaltados en ámbar con la voz.
- Resto: SVG propios (carta bajo luz roja frente a blanca tenue, piloto que cierra un ojo con la linterna, relámpago,
  VMC frente a IMC con los 4 pasos, repaso).
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos: archivo grande, desbordes breves de pulsos y avisos transitorios de contraste/zona segura del
  "EP 38" de la portada al disolverse (diseño aprobado).

## Revisión de capturas
- Corregido: título de destellos partido (→ "Destellos de luz"); marcas ✗/✓ de la escena roja recolocadas; rótulo de
  fuente visible < 1 s (zoom retrasado); paneles ocultos al inicio. Subtítulos: "5,000 ft", "20 minutos" y
  "episodio 38" (tabla de `tools/subtitulos.py`).

## Render
- `renders/EP38-vision-luz.mp4`: 144,60 s · 1080×1920 · 30 fps · h264/aac · 30,7 MB (ffprobe 2026-12-07).
