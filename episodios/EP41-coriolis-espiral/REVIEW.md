# EP41 · Ilusión de Coriolis + Espiral mortal — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 3, Vestibular Illusions → Coriolis Illusion y Graveyard Spiral, pág. 3-6 (Fig. 3-7).
- **Guion**: `guion/EP41_narracion.txt` (358 palabras), aprobado por el usuario el 2026-12-08.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 137,52 s.
- **Duración**: 149,02 s (portada 10 s + voz 137,52 s + cola 1,5 s), por debajo del tope de 180 s.
- Términos en español (preferencia del usuario): "espiral mortal" (*graveyard spiral*); "Coriolis" es nombre propio.
- Sin ACTUALIZACIONES ni cifras regulatorias. Regla 4C: el manual no distingue avión y helicóptero; no se menciona.
- La Fig. 3-7 también dibuja la *graveyard spin*; el texto del manual no la explica, así que solo se resaltan
  "Graveyard spiral" y "Correct path".

## Material gráfico (todo de libre uso)
- Pág. 3-6 (pág. PDF 73) de FAA-H-8083-15B, dominio público (17 U.S.C. §105): página completa → zoom a "Coriolis
  Illusion" (has been in a turn, move at the same, movement of the head in a different, entirely different axis) y al
  párrafo de "minimal head movement" (instrument cross-check or scan, retrieving charts, be alert for); Fig. 3-7 con
  "Graveyard spiral" (rojo) y "Correct path" (verde).
- SVG propios: cabeza vista desde arriba que gira en un viraje largo (giro falso en otro eje); maniobra falsa frente a
  la real; **espiral mortal con pantalla dividida (regla 4B)**: avión desde atrás + indicador de actitud, altímetro y
  variómetro en sincronía (viraje → nivelar → volver al viraje; tirar de los mandos → más alabeo, más descenso).
- Nuevo módulo común `tools/instrumentos.py` (avión desde atrás, indicador de actitud, altímetro, variómetro, piloto)
  para los episodios de maniobras.
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos: archivo grande y los de la portada (medios anidados, contraste del "EP 41" al disolverse;
  diseño aprobado).

## Revisión de capturas
- Corregido: ids del altímetro/variómetro; títulos en 2 líneas ("Maniobra falsa", "Cabeza quieta"); cifras del
  altímetro a 28 px (solo 0-2-4-6-8 para que no se amontonen); "LO QUE SIENTES" cortado en el borde; rótulos de
  fuente y nota "Al nivelar" visibles muy poco tiempo.

## Render
- `renders/EP41-coriolis-espiral.mp4`: 149,03 s · 1080×1920 · 30 fps · h264/aac · 32,1 MB (ffprobe 2026-12-08).
