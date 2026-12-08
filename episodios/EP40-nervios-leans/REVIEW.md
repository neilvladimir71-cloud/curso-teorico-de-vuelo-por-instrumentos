# EP40 · Nervios + Ilusiones vestibulares I: las inclinaciones — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 3, Nerves → Illusions Leading to Spatial Disorientation → Vestibular Illusions →
  The Leans, pág. 3-5.
- **Guion**: `guion/EP40_narracion.txt` (361 palabras), aprobado por el usuario el 2026-12-08.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 146,95 s. *The Leans* se nombra en español:
  "las inclinaciones" (pedido del usuario, 2026-12-08).
- **Duración**: 158,45 s (portada 10 s + voz 146,95 s + cola 1,5 s), por debajo del tope de 180 s.
- Sin ACTUALIZACIONES ni cifras regulatorias. Regla 4C: el manual no distingue avión y helicóptero; no se menciona.
- Términos: *skid* = derrape, *slip* = resbale.

## Material gráfico (todo de libre uso)
- Pág. 3-5 (pág. PDF 72) de FAA-H-8083-15B, dominio público (17 U.S.C. §105): página completa → zoom a
  "Illusions Leading to Spatial Disorientation" con "most of the illusions", "vestibular system" y
  "Visual illusions can also" resaltados con la voz.
- SVG propios: piloto sentado (piel, músculos, articulaciones, empuje al acelerar); 4 causas (fuerzas en viraje,
  derrape/resbale con la bola, turbulencia, fatiga); **las inclinaciones con pantalla dividida (regla 4B)**: arriba el avión
  visto desde atrás, abajo el indicador de actitud y el piloto, todo en sincronía (alabeo lento −20° sin sensación,
  nivelado brusco, sensación magenta de alabeo a la derecha); el error (volver a la izquierda / inclinar el cuerpo);
  repaso con el indicador de actitud.
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos: archivo grande, los de la portada (medios anidados, contraste del "EP 40" al disolverse;
  diseño aprobado) y desborde de 3 px del SVG sobre el borde de los paneles (común a la serie, invisible).

## Revisión de capturas
- Corregido: título del gancho en 2 líneas que pisaba el subtítulo (→ "Las inclinaciones" / "Nervios e ilusión vestibular");
  "ARTICULACIONES" y "FATIGA · ENFERMEDAD" salían de su recuadro; "LO QUE SIENTES" con poco contraste sobre el
  cielo (→ fondo oscuro); tarjeta "Señales constantes" y rótulo de fuente de la pág. 3-5 visibles muy poco tiempo.

## Render
- `renders/EP40-nervios-leans.mp4`: 158,47 s · 1080×1920 · 30 fps · h264/aac · 29,9 MB (ffprobe 2026-12-08).

## Corrección 2026-12-08 (pedido del usuario)
- "The leans" → "las inclinaciones" en voz, títulos, chips, subtítulos y post.txt (#TheLeans → #IlusionesVestibulares);
  voz regenerada, re-sincronizada y re-renderizada.
