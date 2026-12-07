# EP31 · El Centro como control de aproximación y salida — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 2, Center Approach/Departure Control, págs. 2-7 y 2-10.
- **Guion**: `guion/EP31_narracion.txt`, aprobado por el usuario el 2026-12-07.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 164,06 s.
- **Duración**: 175,56 s (portada 10 s + voz 164,06 s + cola 1,5 s), por debajo del tope de 180 s.

## ACTUALIZACIONES (verificadas 2026-12-07)
- El manual manda revisar árboles y cables en el A/FD; hoy esos obstáculos se publican como
  *Takeoff Obstacle Notes* en *Takeoff Minimums and (Obstacle) Departure Procedures* del d-TPP.

## Material gráfico (todo de libre uso)
- Carta original FAA d-TPP ciclo 2612, SE-3 Takeoff Minimums (`referencias/cartas-2612/KORL-se3to.pdf`,
  pág. 15): INVERNESS, FL (INF), ORIG 05APR12. Dominio público (17 U.S.C. §105). Carta completa → zoom al
  bloque de INF con resaltado de "TAKEOFF OBSTACLE NOTES", la nota de árboles y "420' per NM to 500".
- El ejemplo "contact Houston Center on 126.5" y "when able, direct Astoria VOR" son los ejemplos del manual.
- Resto: SVG propios (mapa del Centro, torre, perfiles de ascenso, MVA, pantalla del Centro).
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos de plantilla iguales a EP28–EP30 (portada, contraste del "EP 31" al disolverse,
  archivo grande, paneles que se deslizan al entrar).

## Revisión de capturas
- Corregido: capas de la escena "directo" que se apilaban (ahora se oculta la anterior); id duplicado
  `v-c1` con la tarjeta (→ `v-k1…3`); títulos "Gradiente y obstáculos" y "Hablas con el Centro" partidos
  (→ "¿Cuánto subir?" y "Con el Centro"); contraste de "CABINA"; escala "1 NM ≈ 1/28 in" cortada en el borde.

## Render
- `renders/EP31-centro-aproximacion-salida.mp4`: 175,57 s · 1080×1920 · 30 fps · h264/aac · 33,7 MB (ffprobe 2026-12-07).
