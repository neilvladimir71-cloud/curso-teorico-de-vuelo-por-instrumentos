# EP44 · Demostración de la desorientación espacial — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 3, Demonstration of Spatial Disorientation, págs. 3-7 y 3-8.
- **Guion**: `guion/EP44_narracion.txt` (390 palabras con cierre), aprobado por el usuario el 2026-12-08.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 157,82 s.
- **Duración**: 169,32 s (portada 10 s + voz 157,82 s + cola 1,5 s), por debajo del tope de 180 s.
- Contenido: 4 objetivos, la ausencia de sensación también demuestra que no se detecta el alabeo, advertencia de
  seguridad (nunca a baja altitud ni sin instructor o piloto de seguridad), las 6 maniobras (acelerar, viraje ≈ 50° /
  1,5 G / 90°, salida del viraje, derrape con alas niveladas, inversión a ≈ 45°, alabeo 30–40° con movimiento de
  cabeza) y la variante con el alumno a los mandos.
- Sin ACTUALIZACIONES ni cifras regulatorias. Regla 4C: el manual dice "aircraft" sin distinguir; no se inventan diferencias.
- `tools/subtitulos.py`: nuevas sustituciones "treinta o cuarenta grados", "cuarenta y cinco grados", "cincuenta grados",
  "uno coma cinco G", "noventa grados".

## Material gráfico (todo de libre uso)
- Págs. 3-7 y 3-8 de FAA-H-8083-15B, dominio público (17 U.S.C. §105), con zoom y resaltado de: Demonstration of
  Spatial Disorientation, objetivos 1–4, absence of sensation, low altitudes / instructor pilot / safety pilot y el
  título y la frase clave de cada maniobra.
- SVG propios en pantalla dividida (regla 4B): "LO QUE PASA" (aeronave real de perfil o desde atrás + indicador de
  actitud en sincronía) frente a "LO QUE SIENTES" (silueta magenta o piloto con la cabeza en movimiento).
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos: archivo grande y los de la portada (medios anidados, contraste; diseño aprobado).

## Revisión de capturas
- Corregido: nota del derrape demasiado larga para su tiempo en pantalla (`line_unread`), acortada.
- Aceptado: la toma de la advertencia de seguridad muestra el margen superior de la página (el texto está arriba de la pág. 3-8).

## Render
- `renders/EP44-demostracion-desorientacion.mp4`: 169,33 s · 1080×1920 · 30 fps · h264/aac · 41,7 MB (ffprobe 2026-12-08).
