# EP35 · La secuencia de control y las LOA — revisión

- **Fuente**: FAA-H-8083-15B, Cap. 2, Control Sequence y Letters of Agreement (LOA), págs. 2-13 a 2-15, Fig. 2-16.
  Cierra el Cap. 2.
- **Guion**: `guion/EP35_narracion.txt` (406 palabras), aprobado por el usuario el 2026-12-07.
- **Voz**: es-US-AlonsoNeural, +2 %, −2 Hz, un solo bloque continuo: 160,27 s.
- **Duración**: 171,77 s (portada 10 s + voz 160,27 s + cola 1,5 s), por debajo del tope de 180 s.

## ACTUALIZACIONES (verificadas 2026-12-07)
- HIWAS suspendido en los 48 estados contiguos desde el 8 de enero de 2020 (Federal Register 2019-26386,
  govinfo.gov/content/pkg/FR-2019-12-09/html/2019-26386.htm; FAA N JO 7110.768). Alternativas que cita la FAA:
  FIS-B, especialistas de Flight Service por radio y ATC.
- EFAS / Flight Watch ya no existe (ya señalado en EP25). 1-800-WX-BRIEF sigue vigente (EP25).
- Fonética: "jaiwas" (como en EP12) para que edge-tts no lea "iwas".

## Material gráfico (todo de libre uso)
- Fig. 2-16 (pág. PDF 65) de FAA-H-8083-15B: dominio público (17 U.S.C. §105). La figura es una imagen (sin texto
  extraíble): cajas de cada fila de la primera columna medidas a mano en puntos PDF. Página completa → zoom a la
  fila AFSS → paneo fila a fila (ATIS, Clearance, Ground, Tower, Approach/Departure) al ritmo de la voz; en la
  escena de ACTUALIZACIÓN, zoom a EFAS y HIWAS con resaltado rojo.
- Resto: SVG propios (cadena de dependencias, IMC/VMC, sectores de Centro, sin torre con void time, LOA y carta en
  ruta rotulada "ejemplo").
- Portada: video de flyhnd + música HeyGen + SFX Pixabay (`media/intro/`).

## Check
- 0 errores. Avisos de plantilla iguales a EP28–EP34 (portada, archivo grande) y un desborde breve del pulso del
  reloj en "sin torre".

## Revisión de capturas
- Corregido: subtítulo del gancho que se partía dentro del panel (→ "Del plan al aterrizaje"); subtítulo "episodio
  30 y 5" (→ sustitución en `tools/subtitulos.py`, más EFAS, FIS-B, UNICOM y LOA); ids de casillas que chocaban con
  las tarjetas (`a-c1`, `k-c1`); nota de 3 líneas en "con torre" y de 4 en ACTUALIZACIÓN (acortadas); rótulos TWR/APP
  e "IFR CERRADO" encimados; "VMC: CANCEL IFR" fuera de su caja; "HANDOFF" en ámbar sobre papel (→ tinta de carta).

## Render
- `renders/EP35-secuencia-control.mp4`: 171,80 s · 1080×1920 · 30 fps · h264/aac · 33,9 MB (ffprobe 2026-12-07).
