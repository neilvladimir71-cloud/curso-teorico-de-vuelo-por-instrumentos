# EP49 · Las cuatro fuerzas y los tres ejes — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 4, The Four Forces: Lift (pág. 4-2), Weight, Thrust y Drag (definición, pág. 4-3);
  Fig. 4-3 (The four forces and three axes of rotation).
- **División**: el usuario aprobó el 2026-12-08 dividir las cuatro fuerzas en EP49 (fuerzas + ejes) y EP50 (tipos de
  resistencia + balance de fuerzas); el Cap. 4 queda en EP48–EP64 (`EPISODIOS.md`).
- **Guion**: `guion/EP49_narracion.txt` (356 palabras con cierre), aprobado por el usuario el 2026-12-08.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 141,98 s.
- **Duración**: 153,48 s (portada 10 s + voz 141,98 s + cola 1,5 s), por debajo del tope de 180 s.
- Sin ACTUALIZACIONES ni cifras regulatorias. Regla 4C: el manual dice que el empuje lo produce el motor con la
  hélice "o el rotor"; se rotula "HÉLICE O ROTOR" y no se inventan otras diferencias.
- `tools/subtitulos.py`: nueva sustitución "figura cuatro tres" → "figura 4-3".

## Material gráfico (todo de libre uso)
- Págs. 4-2 y 4-3 y Fig. 4-3 de FAA-H-8083-15B, dominio público (17 U.S.C. §105), con zoom y resaltado.
- SVG propios: avión de perfil con las 4 fuerzas (verde sustentación, rojo peso, cian empuje, ámbar resistencia),
  CP y CG; la sustentación cambia de largo con velocidad/densidad; descenso con peso > sustentación; eje
  longitudinal; los 3 ejes con su mando (vista trasera para alabeo, lateral para cabeceo, cenital para guiñada).
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos: archivo grande y los de la portada (medios anidados, contraste, "EP 49" a 2 px del borde
  derecho de la zona segura de TikTok: diseño de portada aprobado e igual en toda la serie).

## Revisión de capturas
- Corregido: el rótulo "SUSTENTACIÓN" se encogía con la flecha (texto < 28 px): ahora solo cambia el largo de la
  flecha; la flecha de sustentación se descolocaba al escalar: se anima por longitud; "RESISTENCIA" pisaba la cola.

## Render
- `renders/EP49-cuatro-fuerzas.mp4`: 153,50 s · 1080×1920 · 30 fps · h264/aac · 32,5 MB (ffprobe 2026-12-08).
