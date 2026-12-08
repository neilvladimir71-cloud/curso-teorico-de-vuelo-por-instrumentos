# EP37 · Los ojos — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 3, Sensory Systems for Orientation → Eyes, págs. 3-2 y 3-3, Fig. 3-1 y 3-2.
- **Guion**: `guion/EP37_narracion.txt` (375 palabras), aprobado por el usuario el 2026-12-07.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 141,34 s.
- **Duración**: 152,84 s (portada 10 s + voz 141,34 s + cola 1,5 s), por debajo del tope de 180 s.
- Sin ACTUALIZACIONES: el contenido de visión no tiene cifras regulatorias. El manual no da grados para "mirar de lado";
  no se inventan. Regla 4C: el manual no distingue avión y helicóptero; no se menciona.

## Material gráfico (todo de libre uso)
- Fig. 3-1 (pág. PDF 69) y Fig. 3-2 (pág. PDF 70) de FAA-H-8083-15B: dominio público (17 U.S.C. §105), sin crédito de
  terceros. Página completa → zoom a la figura; cajas medidas a mano en puntos PDF (cuadro naranja en sombra, cuadro
  marrón de arriba, pieza marrón suelta; las dos mesas). La Fig. 3-1 se muestra tal cual, sin nombrar la marca del cubo
  (decisión comunicada al usuario al aprobar el guion).
- Resto: SVG propios (ojo en corte con conos y bastones, rodopsina y destello, gráfica altitud/visión, puntos ciegos,
  barrido nocturno, pistas 75 ft frente a pista ancha, bruma).
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos: archivo grande, desbordes breves de pulsos y un aviso transitorio de zona segura del "EP 37" de la
  portada al disolverse (diseño aprobado).

## Revisión de capturas
- Corregido: paneles de pistas/bruma visibles antes de tiempo (`tl.set` a opacidad 0); subtítulo del gancho partido
  (→ "De día y de noche"); marcas ✗ encima del ojo; rótulo DÍA/NERVIO encima del nervio; "TERRENO IRREGULAR" fuera del
  panel. Subtítulos: "75 ft" y "episodio 37" (tabla de `tools/subtitulos.py`).

## Render
- `renders/EP37-los-ojos.mp4`: 152,87 s · 1080×1920 · 30 fps · h264/aac · 32,7 MB (ffprobe 2026-12-07).
