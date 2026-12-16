# Video extra · La temperatura ISA (Cap. 4, págs. 4-5 y 4-6)

- Pedido por el usuario el 2026-12-16: video extra (fuera de la numeración) para explicar de dónde sale la temperatura ISA, cómo se
  calcula y dónde está la temperatura real; muy claro, "con chapitas". Su enlace va en las descripciones de los episodios que nombran la ISA (EP52, EP53…).
- Guion: `guion/EXTRA-ISA_narracion.txt`, aprobado el 2026-12-16. Voz HeyGen Hernando (velocidad normal), 99.11 s, 311 palabras.
- Fuentes: pág. 4-5 (ISA: 15 °C y 29.92 "Hg al nivel del mar; −2 °C por 1,000 ft; altímetro en 29.92 para la altitud de presión);
  pág. 4-6 (atajo de 120 ft por °C sobre la ISA). Temperatura real: ATIS, METAR (grupo T/Td en °C), AWOS/ASOS, OAT en vuelo.
- Gráficos (originales primero): págs. 4-5 y 4-6 originales con zoom y recuadros; dibujo propio: termómetro con sello "NADIE",
  escalera de temperaturas 0–5,000 ft, fuentes (ATIS/METAR/AWOS/ASOS), METAR rotulado EJEMPLO (no es un reporte real),
  termómetro OAT, altímetro con 29.92 y comparación ISA 9 °C vs. real 20 °C (ejemplo del EP53).
- Marca: chip "EXTRA" en el marco; gancho "VIDEO EXTRA · CAP. 4"; cierre "Repasa el ejemplo · EP 53". Insignia inicial "EXTRA / ISA · CURSO IFR"
  (`tools/sin_portada.py` ahora admite videos EXTRA-*).
- Subtítulos: nuevas sustituciones (15 °C, 20/12, 15 − 6, 15 − 10, 2 °C por cada 1,000 ft, 5 °C, METAR, 120 ft de altitud).
- check: 0 errores (avisos conocidos de la portada). Snapshots revisados y corregidos (contraste en el gancho, textos cortados, líneas sobre etiquetas).
- Material: manual FAA (dominio público), dibujos SVG propios; marca final con video de flyhnd; música HeyGen; SFX Pixabay.
- Render: renders/EXTRA-ISA.mp4 (103.83 s tras sin_portada.py: insignia EXTRA al inicio, marca al final; 1080×1920, 30 fps, h264/aac), aprobado por el usuario el 2026-12-16. Post: renders/EXTRA-ISA-post.txt Publicado en YouTube: https://youtu.be/0huAS44sS6U (añadido a renders/EP52-post.txt y EP53-post.txt el 2026-12-16).
