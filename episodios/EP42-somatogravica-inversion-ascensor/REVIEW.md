# EP42 · Ilusiones somatográvica, de inversión y del ascensor — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 3, Vestibular Illusions → Somatogravic Illusion, Inversion Illusion y Elevator
  Illusion, págs. 3-6 y 3-7 (Fig. 3-6 de la pág. 3-5 para los otolitos).
- **Guion**: `guion/EP42_narracion.txt` (305 palabras), aprobado por el usuario el 2026-12-08.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 125,26 s.
- **Duración**: 136,76 s (portada 10 s + voz 125,26 s + cola 1,5 s), por debajo del tope de 180 s.
- Términos en español: somatográvica, de inversión, del ascensor; nariz arriba / abajo, picada, entrada en pérdida.
- Sin ACTUALIZACIONES ni cifras regulatorias. Regla 4C: el manual no distingue avión y helicóptero; no se menciona.

## Material gráfico (todo de libre uso)
- Págs. 3-5 y 3-6 de FAA-H-8083-15B, dominio público (17 U.S.C. §105): Fig. 3-6 ("Accelerating", "Head tilted
  back"); bloques "Somatogravic Illusion" (rapid acceleration, tilting the, rapid deceleration, nose-up or stall),
  "Inversion Illusion" (climb to straight-and-level) y "Elevator Illusion" (updraft) con zoom y resaltado.
- SVG propios, **pantalla dividida lateral (regla 4B)**: avión de perfil real + silueta magenta "lo que sientes";
  abajo indicador de actitud, altímetro y variómetro en sincronía. Nuevo `avion_lateral` en `tools/instrumentos.py`.
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos: archivo grande y los de la portada (medios anidados, contraste de "SERIE"; diseño aprobado).

## Revisión de capturas
- Corregido: título "Al reducir potencia" en 2 líneas → "Al frenar"; rótulo "NARIZ ARRIBA" del ascensor salía con el
  primer "arriba" (ancla `arriba@2`); fromTo repetidos de los rótulos de alerta.

## Render
- `renders/EP42-somatogravica-inversion-ascensor.mp4`: 136,77 s · 1080×1920 · 30 fps · h264/aac · 31,9 MB (ffprobe 2026-12-08).
