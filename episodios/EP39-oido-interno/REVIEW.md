# EP39 · El oído interno — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 3, Sensory Systems → Ears, págs. 3-4 y 3-5 (Fig. 3-3, 3-4, 3-5 y 3-6).
- **Guion**: `guion/EP39_narracion.txt` (≈ 378 palabras), aprobado por el usuario el 2026-12-08.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 159,48 s.
- **Duración**: 170,98 s (portada 10 s + voz 159,48 s + cola 1,5 s), por debajo del tope de 180 s.
- Sin ACTUALIZACIONES: no hay cifras regulatorias (15–20 s es del propio manual). Regla 4C: el manual no distingue
  avión y helicóptero; no se menciona.

## Material gráfico (todo de libre uso)
- Págs. 3-4 y 3-5 (págs. PDF 71 y 72) de FAA-H-8083-15B: dominio público (17 U.S.C. §105).
  - Fig. 3-3: página completa → oído interno ("Semicircular canals") → órgano otolito; corte del canal con
    Endolymph fluid / Cupola / Hair cells / Vestibular nerve resaltados con la voz.
  - Fig. 3-4: avión con ROLL / PITCH / YAW resaltados al nombrar alabeo, cabeceo y guiñada.
  - Fig. 3-5: viñetas No turning → Start of turn → (texto "15–20 seconds" de la pág. 3-4) → Constant rate turn →
    Turn stopped.
  - Fig. 3-6: Normal → Accelerating → Head tilted back.
- SVG propios: gancho (cabeza con ojos cerrados y giro), viraje visto desde arriba (sensación contraria → reentrada),
  despegue en vista lateral (lo que sientes frente a la senda real, bajar la nariz), repaso, avance del EP40.
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos: archivo grande y los de la portada (medios anidados, contraste del "EP 39" al disolverse;
  diseño aprobado).

## Revisión de capturas
- Corregido: la Fig. 3-4 completa se veía pequeña (→ encuadre solo del avión con sus 3 ejes); recuadro del oído
  interno de la Fig. 3-3 reencuadrado; rótulo de fuente de "Dos partes" visible 0,5 s (→ zoom hasta "canales").
- Subtítulos: "15 a 20 segundos" añadido a la tabla de `tools/subtitulos.py`; "episodio 39" ya existía.

## Render
- `renders/EP39-oido-interno.mp4`: 171,00 s · 1080×1920 · 30 fps · h264/aac · 38,4 MB (ffprobe 2026-12-08).

## Corrección 2026-12-08 (pedido del usuario)
- "Pelos" → "vellosidades" (sensoriales) o "vellos" (que se doblan / se enderezan) en voz, tarjetas y subtítulos;
  voz regenerada, re-sincronizada y re-renderizada.
- Rótulo del avance del EP40 en el cierre: "THE LEANS" → "LAS INCLINACIONES"; re-render (171,00 s · 38,4 MB).
