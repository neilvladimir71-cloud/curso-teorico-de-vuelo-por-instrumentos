# IG01 · Clases de espacio aéreo (infografía, carrusel 4:5) — revisión

- **Piloto de infografías** aprobado por el usuario el 2026-12-15 (estilo inspirado en una infografía ajena, dibujo y contenido 100 % propios).
- **Formato**: 3 láminas 1080×1350 (4:5) para carrusel de Instagram/Facebook y modo foto de TikTok: `IG01-1.png` (3D isométrico),
  `IG01-2.png` (requisito de entrada y separación), `IG01-3.png` (dimensiones). Texto de publicación: `IG01-post.txt`.
- **Generación**: `python infografias/IG01-espacio-aereo/build.py` → `snapshot --at 0.5,1.5,2.5` en la carpeta.

## Verificación de datos (2026-12-15)
- Límites de cada clase: FAA-H-8083-15B, Cap. 1, págs. 1-1 a 1-3 y fig. 1-1 (A 18,000 MSL–FL 600 sobre los 48 estados y Alaska
  y 12 NM de su costa; B superficie–10,000 MSL; C superficie–4,000 sobre el aeropuerto, núcleo 5 NM, anillo 10 NM desde 1,200;
  D superficie–2,500 sobre el aeropuerto; E desde superficie, 700 o 1,200 AGL, 14,500 MSL si no se designa más bajo, hasta 18,000 sin
  incluirlo y sobre FL 600; G lo que no es A–E).
- Separación por clase: AIM vigente 3-2 (faa.gov, leído el 2026-12-15): B separa a todos; C separa VFR de IFR; D y E sin separación
  para VFR; IFR siempre separado en espacio controlado.
- Errores detectados en la infografía de referencia (Touch&Go) y evitados aquí: decía "OACI" con límites de EE. UU. y omitía la clase F.

## Material
- Dibujo SVG propio; emblema FlyWithMe. Sin material de terceros.
