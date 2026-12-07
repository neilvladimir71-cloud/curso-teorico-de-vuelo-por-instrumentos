# EP29 · Radar del TRACON, TEC y MSAW — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 2, pág. 2-7 (ASR/ARTS, meteorología ASR-3/ASR-9, TEC, MSAW).
- **Guion**: `guion/EP29_narracion.txt` (418 palabras), aprobado por el usuario el 2026-12-07.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 165,43 s.
- **Duración**: 176,93 s (portada 10 s + voz 165,43 s + cola 1,5 s), por debajo del tope de 180 s.

## ACTUALIZACIONES (verificadas 2026-12-07)
- A/FD → *Chart Supplement*: las rutas TEC se publican hoy ahí (AIM 4-1-19).
- ARTS → STARS: el programa TAMR de la FAA sustituyó ARTS por STARS en los TRACON (grandes TRACON en 2017;
  faa.gov/air_traffic/technology/tamr). No hay fecha publicada del último ARTS: se dice "lo reemplazó" sin año.
- Los "6 niveles" del ASR-9 se comunican hoy con 4 términos en dBZ: se trata en EP32 (pág. 2-11), no aquí.

## Material gráfico (todo de libre uso)
- Fig. 2-9 (ARTS III / DBRITE) y Fig. 2-10 (lista TEC de Nueva York, del A/FD), FAA-H-8083-15B:
  dominio público (17 U.S.C. §105). Renderizadas desde el PDF del manual (págs. PDF 59 y 60).
  La Fig. 2-10 es rasterizada: las cajas de resaltado se midieron a mano en puntos PDF.
- Resto: SVG propios (radar, escala de 6 niveles, termómetro, perfil MSAW).
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`), igual que EP16+.

## Check (`hyperframes check`)
- 0 errores.
- Avisos que ya trae la plantilla (también en EP28): tiempos locales en la portada (`nested_media_start_basis_ambiguous`),
  contraste del título de la portada mientras se disuelve, archivo `index.html` grande.
- `container_overflow` en `#l-p1` y `#m-p1`: el panel se desliza 20 px al entrar (igual que EP28); en las capturas no hay recortes.

## Revisión de capturas
- Corregido: etiqueta de serie encima del chip EP (→ "RADAR TRACON"), fuente del gancho partida en dos líneas,
  "0" pegado a "+5 °C", mancha de precipitación que no tapaba el bloque de datos, rótulo "NO PRECISIÓN" sobre la
  línea punteada, radar de la escena 1 rozando las etiquetas.
- Alargado el tiempo en pantalla de textos que pasaban muy rápido: fuente de la Fig. 2-9 (zoom movido a "hoy"),
  tarjeta de temperatura (una sola tarjeta) y nota del A/FD (la siguiente nota entra en "observaciones").

## Render
- `renders/EP29-radar-tec-msaw.mp4`: 176,93 s · 1080×1920 · 30 fps · h264/aac · 36,1 MB (ffprobe 2026-12-07).
