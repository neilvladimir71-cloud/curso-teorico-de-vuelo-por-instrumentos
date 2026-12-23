# Serie educativa: Vuelo por Instrumentos (FAA-H-8083-15B) — reglas permanentes

Proyecto HyperFrames para producir una serie secuencial en **español** basada en el
*Instrument Flying Handbook* de la FAA (`../curso-vuelo-instrumentos.pdf`, 371 págs.).
Índice de episodios aprobado/propuesto: [EPISODIOS.md](EPISODIOS.md).

> Reglas técnicas de HyperFrames (contrato de render, CLI, lint): ver [AGENTS.md](AGENTS.md)
> y cargar siempre el skill `/hyperframes` antes de crear o editar composiciones.

## 0. Alcance: Básicos vs. Avanzados (decidido por el usuario el 2026-12-06)

- **Vuelo por Instrumentos Básicos** (esta serie, este repo): **Cap. 1 a Cap. 8** del manual — sistema del
  espacio aéreo, ATC, factores humanos, aerodinámica, instrumentos de vuelo y vuelo por actitud / maniobras
  básicas de avión (Cap. 6–7) y helicóptero (Cap. 8). La serie termina al cerrar el Cap. 8.
- **Vuelo por Instrumentos Avanzados** (otra serie, carpeta `../instrumentos-avanzados`): **desde el Cap. 9**
  (Navigation Systems: VOR/NDB/DME/GPS/ILS, interceptación de radiales, arcos), Cap. 10 (IFR Flight: salidas,
  esperas, aproximaciones) y Cap. 11 (emergencias) + apéndices. Sus temas prácticos siguen la regla 4D
  (explicación dibujada sobre carta FAA original).
- No se adelantan temas del Cap. 9+ en Básicos salvo como anuncio de los "3 temas avanzados".

## 1. Orden y fidelidad al manual

- Seguir **el orden exacto** de capítulos y subtemas del índice del manual. Un episodio = un
  subtema (o un grupo pequeño de subtemas contiguos). Nunca saltar ni reordenar.
- Cada episodio cita su origen en pantalla: `Cap. N · Sección · pág. N-NN`.
- El manual es la edición 2012. Cuando un dato esté desactualizado, usar el término vigente
  y marcarlo en pantalla con la etiqueta **ACTUALIZACIÓN** (ej.: A/FD → *Chart Supplement*;
  PTS → *ACS*; AeroNav Products → *FAA AIS*; NOTAM = *Notice to Air Missions*; LORAN y TWEB
  ya no existen). Verificar en internet (FAA/eCFR/AIM) cualquier cifra regulatoria antes de
  guionizarla.
- Cifras, altitudes y siglas: exactas como en el manual/regulación. Siglas en inglés con su
  traducción la primera vez: "MEA (altitud mínima en ruta)".

## 2. Formato universal 9:16

- **1080×1920, 30 fps**, MP4 H.264 + AAC, listo para YouTube Shorts, TikTok, Instagram Reels y
  Facebook Reels **sin recortes**.
- **Duración natural, sin mínimo (desde EP06)**: no hay duración mínima ni franja de 60–90 s.
  Cada episodio dura lo que el tema necesita para explicarse con calma, claridad y profundidad
  técnica real, con un **único tope de 3 minutos (180 s)** contando la portada y el cierre, para mantener la
  compatibilidad con TikTok, YouTube Shorts, Instagram Reels y Facebook Reels. Con Hernando (voz actual,
  **≈ 2,9–3,0 palabras/s**, medido en EP54–EP57 el 2026-12-20) el tope equivale a ≈ 500 palabras de guion,
  contando la marca final de 3,2 s (con Alonso eran ≈ 2,1–2,3 palabras/s y ≈ 380 palabras). La duración
  se regula con el texto, **nunca acelerando la voz** (`--velocidad` entre +0 % y +5 % como
  máximo) y **nunca cortando explicaciones**: si un subtema no cabe en 180 s, se divide en dos
  episodios. Verificar la duración con ffprobe antes de entregar.
- **Cita de fuente única (obligatoria)**: en el cierre (en pantalla, ≥ 28 px, visible al menos 4 s,
  dentro de la zona segura) y en el `.txt` de publicación va siempre, textualmente, esta cita:
  `Información basada en el manual Instrument Flying Handbook (FAA-H-8083-15B) de la FAA USA.`
  **No se añaden notas sobre diferencias entre países**, autoridades locales ni marco OACI
  como aclaración normativa (ni en narración, ni en pantalla, ni en el `.txt`). Mencionar la OACI
  sí está permitido cuando es contenido del propio manual (p. ej., la clasificación A–G).
- **Cierre (obligatorio)**: el último bloque de cada episodio (en pantalla **y** narrado con voz
  natural) y el `.txt` de publicación incluyen siempre, textualmente:
  `Síguenos para más, muy pronto nuestra serie teórica de Vuelo por Instrumentos Avanzados.`
  **No se menciona Hotmart** ni ninguna otra plataforma de venta, ni en el video ni en el `.txt`.
  Durante ese bloque no se muestran subtítulos (el texto ya está en pantalla).
  En el **episodio inicial de cada capítulo nuevo**, antes del llamado, se enumeran brevemente
  **3 temas avanzados** de ese capítulo que formarán parte del programa completo (en los Cap. 3–8:
  temas de la serie Avanzados que se apoyan en ese capítulo, p. ej. Cap. 5 → el HSI para interceptar radiales).
- **Zona segura**: todo texto e información clave dentro de y 288–1248 px, x 120–888 px
  (x ≤ 780 px por debajo de y 840 por el riel de botones de TikTok). Fuera de ella solo
  textura/decoración. `npx hyperframes check` lo valida (`outside_safe_zone`).
- **Portada de la serie (obligatoria desde EP16)**: cada episodio abre con la portada de 10 s de
  `tools/intro.py`, aprobada por el usuario el 2026-12-05: **video real grabado por flyhnd** desde la
  cabina (`media/intro/nube.mp4`: salida de la nube sobre la costa → `media/intro/cabina.mp4`: cabina
  del helicóptero sobre la capa), el nombre `SERIE` / `VUELO POR INSTRUMENTOS` se acerca hasta verse
  en grande, queda ≈ 2 s y se disuelve "atravesándolo"; luego llega la firma `POR` + escudo FlyWithMe. Sonido:
  rotor real de los clips + música `media/intro/musica.m4a` (catálogo HeyGen, opción C "inspiradora
  aérea", elegida por el usuario) + SFX Pixabay (`media/intro/`). No se rediseña ni se
  sustituye por dibujos sin pedirlo. `escena.montar()` la instala (`intro=True`) y
  `sincronizar.py` retrasa voz, escenas, marco y subtítulos 10 s. El tope de 180 s **incluye** la
  portada (histórico: con la portada al inicio el guion disponía de ≈ 168 s; desde el comienzo directo, ver abajo, ya no
  se descuentan esos 10 s). EP01–EP15 se re-renderizaron con la portada el 2026-12-05 (EP06, EP09, EP11 y EP12 con recorte de muletillas en el guion para no pasar de 180 s).
- **Comienzo directo, portada al final (decidido por el usuario el 2026-12-14)**: los episodios **no** abren con la portada de 10 s
  (la gente decide en 3 s). El video arranca con la primera escena y la voz desde el segundo 0; encima, el **"EP NN" ámbar grande**
  para la cuadrícula del perfil; y tras "Síguenos para más…" van ≈3 s de marca (cabina + "VUELO POR INSTRUMENTOS" + escudo,
  tramo 6,8–10 s de la portada). Se aplica después del render con `python tools/sin_portada.py renders/EPNN-slug.mp4 --nuevo`
  (el render con portada queda en `respaldo-portada/`, fuera de git). Las **introducciones** (general y de capítulo) conservan su portada.
  Aplicado a EP01–EP50 el 2026-12-14.
  - **`--nuevo` solo con un render recién hecho (con portada).** Para volver a procesar un episodio ya recortado, correr **sin**
    `--nuevo` (parte de `respaldo-portada/`); con `--nuevo` se pisaría el original y se cortarían 10 s de la clase.
    Copia de seguridad de `respaldo-portada/` (58 videos, 2026-12-20) en el disco externo: `D:\respaldos-curso-ifr\`.
- **"EP NN" el mínimo tiempo + portada aparte (patrón viral aprobado por el usuario el 2026-12-20)**: el "EP NN" ámbar
  (Oswald 220 px) se ve entero hasta 0,35 s y desaparece a 0,55 s (antes ≈ 1,5 s): es solo identificación, nunca se quita.
  `sin_portada.py` guarda además `renders/EPNN-portada.jpg` (fotograma 0,2 s con el EP) para subirla como portada en cada red
  que lo permita (TikTok, Reels; Shorts con canal verificado). Aplicado a EP13–EP57 (los no publicados) el 2026-12-20.
  Si un patrón viral futuro muestra que los virales numeran episodios con un estilo común, se sigue ese tamaño/estilo.
- **Patrón viral semanal (skill `/patron-viral`, desde 2026-12-20)**: cada domingo 21:00 analiza los videos más virales de
  IFR y helicópteros y deja un patrón de FORMA en `Downloads\neil-claude\moldes-virales\AAAA-MM-DD\`. Se copia la forma
  (gancho, ritmo, cortes, colores, voz), nunca el fondo. Las reglas de forma de esta serie pueden cambiar si hay evidencia;
  el usuario decide cada cambio. **Prueba en curso: "apertura en movimiento" en EP58–EP60** (la imagen cambia antes de 1,5 s,
  con la figura original del manual desde el fotograma 0; ver `moldes-virales/2026-12-20/MOLDE.md` §7–§9); se compara con
  EP55–EP57 a las 72 h ("vistos frente a deslizados" / tasa de omisión / retención a los 3 s).
  **Segunda prueba (cambiada por Neil el 2026-12-21; sustituye al "dato curioso"), después de la primera: gancho de
  curiosidad en tercera persona y sin siglas en EP61–EP63** (p. ej. "¿Cómo sabe un piloto en qué punto exacto del cielo
  cambiar de radio?" en vez de "¿Sabes cuándo cambiar de frecuencia entre dos VOR?"): ≤ 12–15 palabras, **escrito grande en
  pantalla desde el fotograma 0** (la gente se va en el segundo 0:01, antes de oír la pregunta), tema y cifras del manual,
  sin anzuelo falso y **sin aligerar la clase** (el gancho abre la puerta; la clase filtra al estudiante). EP58–EP60
  conservan el gancho actual. Una prueba a la vez. **Al cumplir 72 h, evaluar cada prueba y avisar a Neil: continuar o parar.**
  Regla de decisión de la prueba 2: vistas, **seguidores por cada 1.000 vistas** (base 21 dic: Facebook ≈ 3, YouTube ≈ 12),
  guardados y peso de Honduras en el público. Si suben las vistas y se mantienen los seguidores por 1.000 o suben los
  guardados → se queda; si suben las vistas pero se desploman seguidores por 1.000 y guardados → se para.
- Fotograma 0 (**desde EP03**, pedido del usuario 2026-12-05): la portada muestra desde el primer
  fotograma un **"EP NN" grande en ámbar** (Oswald 220 px, recuadro, + "CURSO IFR") en el centro
  (y≈700–960), visible ≈2,2 s y disuelto antes del nombre de la serie; así la cuadrícula del perfil de
  TikTok/Reels muestra el número de cada video y no una pantalla llena de nubes iguales.
  `tools/intro.py` lo pone solo a partir del nombre de la carpeta (EP01–EP02 ya publicados sin él).
- Texto mínimo 28 px; títulos ≥ 72 px; máx. ~6 palabras por línea en afirmaciones.
- **Identidad de marca flyhnd / FlyWithMe (obligatoria)**: el emblema oficial es
  `../logo.jpg` (parche circular "FLY WITH ME" con helicóptero y alas), copiado en
  `assets/brand/logo.jpg` de la base y de cada episodio (HyperFrames solo resuelve rutas locales
  `assets/...`). Se recorta al círculo con `clip-path: circle()` (el JPG trae fondo blanco) y
  nunca se deforma, recolorea ni se le añaden filtros.
  - **Marca de agua** en todo el video: emblema de 48 px en la esquina superior izquierda del
    marco HUD, delante de la etiqueta de serie, sin tapar textos ni instrumentos.
  - **Cierre**: emblema nítido (≥ 96 px) junto al texto `flyhnd / FlyWithMe · @flyhnd`
    (≥ 28 px), visible al menos 4 s, dentro de la zona segura.

- **Videos de introducción (regla del usuario, 2026-12-10)**: una **introducción general** del curso y **una por
  capítulo**, antes de sus episodios. Guiones en `guion/INTRO-GENERAL_narracion.txt` e `INTRO-CAPN_narracion.txt`.
  Muestran 3–4 temas atractivos del capítulo, con emoción, clips coloridos y dinámicos, e invitan a ver el resto.
  Fotograma 0: **"CAPÍTULO N" + título del capítulo**, muy legible y distinto en cada una, para que no se vean
  iguales en la cuadrícula de las redes.

## 3. Estética: cabina técnica oscura

- Tokens definidos **una sola vez** en `:root` de `index.html` (fondo `--ground #05080b`,
  paneles, tinta, y colores de aviónica). No inventar colores fuera de los tokens; si hace falta
  un color nuevo (p. ej. los de una carta real), se añade primero como token.
- **Paleta más colorida (desde EP06)**: sobre la base oscura, usar una paleta más viva y
  contrastada (rellenos saturados, degradados de cielo/terreno, acentos de color por capa),
  sin romper la convención de color de aviónica de abajo.
- Convención de color glass cockpit: **cian** = valores seleccionados/referencias,
  **magenta** = curso/navegación activa, **verde** = activo/correcto, **ámbar** = precaución
  y cifras clave, **rojo** = prohibido/advertencia.
- Clases de espacio aéreo con colores fijos en toda la serie: `--class-a` … `--class-g`.
- Tipografías incluidas: **Oswald** (títulos, mayúsculas), **Inter** (texto),
  **JetBrains Mono** (lecturas, cifras, frecuencias, altitudes).
- Elementos recurrentes: retícula técnica tenue, marco HUD con esquinas cian sobre la zona
  segura, chip ámbar `EP NN`, etiqueta de sección del manual en mono gris.

## 4. Gráficos según el tipo de tema

**Prioridad de recursos visuales (regla del usuario, 2026-12-16; vale para todos los episodios e introducciones)**:
1. **Primero, lo original**: figuras, tablas y gráficas de los manuales FAA, cartas y publicaciones oficiales (d-TPP,
   Chart Supplement, cartas en ruta…), mostradas tal cual (página o figura renderizada en alta resolución).
2. **Las explicaciones se hacen sobre ese original**: zoom, resaltados ámbar y dibujos/animaciones encima de la carta o
   figura, sincronizados con la voz (como en la regla 4D).
3. **Fotos y videos reales propios** (flyhnd: cabina, Garmin G1000 del Écureuil, colectivo, radios…) siempre que haya
   material disponible y aporte.
4. **Solo si no existe original**, se redibuja en SVG / se anima desde cero.
Los primeros episodios se veían faltos de recursos: evitar escenas de solo texto o dibujo cuando hay material real.

**A) Episodios normativos, de espacio aéreo, cartas y procedimientos** (Introducción,
Cap. 1, Cap. 2, partes regulatorias):
- Diagramas aeronáuticos animados en **SVG inline** construidos a mano (no imágenes rasterizadas).
- **Perfiles verticales** de clases de espacio aéreo (corte lateral con escala de altitud en
  pies MSL/AGL y FL), plantas cenitales de rutas/aerovías, esquemas de cartas (plan view,
  profile view, mínimos) redibujados de forma limpia.
- Construir el diagrama por capas en sincronía con la narración (aparece cada capa cuando la
  voz la nombra) y resaltar en ámbar la cifra que se está diciendo.
- **Recursos reales de cartas OACI/FAA (desde EP06)**: siempre que el tema lo amerite, incluir
  ejemplos prácticos sobre segmentos visuales **fieles a cartas reales** (en ruta, aproximación,
  descenso, STAR/SID, Chart Supplement u otras publicaciones oficiales FAA/OACI), respetando sus
  símbolos, tipografía, códigos y colores reales, para que el espectador se familiarice con las
  publicaciones auténticas. Se redibujan en SVG (no capturas rasterizadas) e indican la carta o
  publicación de referencia; si el dato no es vigente o es un ejemplo, se rotula como tal.
- **Carta original con zoom (obligatorio desde la revisión de EP14–EP15, 2026-12-05)**: cuando el
  episodio explica información **dentro** de una publicación (salidas DP/SID/ODP, STAR, cartas de
  aproximación, descensos, Chart Supplement…), se usa la **página original** de la publicación FAA
  (PDF oficial del d-TPP u otra publicación, renderizado en alta resolución; esto sustituye aquí al
  redibujo SVG):
  1. se muestra primero la **carta completa**;
  2. **acercamiento** de cámara a la sección que nombra la voz;
  3. al cambiar de sección, **alejamiento** a la carta completa y nuevo acercamiento a la siguiente;
  4. las **letras o cifras** de la sección se **resaltan** (recuadro/subrayado ámbar) en el momento
     en que la voz las menciona, sincronizadas por anclas.
  Rotular siempre la carta (aeropuerto, procedimiento, ciclo AIRAC) y, si no está vigente, como ejemplo.
- **Solo material de libre uso**: nada con derechos de autor. Publicaciones FAA = dominio público
  (17 U.S.C. §105); no usar Jeppesen ni fotos/videos de terceros. Música y SFX solo del catálogo
  HeyGen, Pixabay o grabados por el usuario; anotar la fuente en `REVIEW.md`.
- **Fotografías reales de equipos de cabina (desde EP25, pedido del usuario 2026-12-05)**: cuando
  enriquezca el tema (radios COM/NAV, panel de audio, transpondedor, GPS, pantallas…), ilustrar con
  **fotos reales de la cabina mostrando sus controles y pantalla**, combinadas con los gráficos SVG
  (p. ej. foto con recuadros/zoom ámbar sobre el control que nombra la voz). Fuentes, por orden de
  preferencia: 1) fotos/video del propio usuario (flyhnd), 2) imágenes del gobierno de EE. UU. de dominio
  público (figuras del manual FAA, FAA, NASA) sin crédito "courtesy of" de un fabricante, 3) fotos con
  licencia libre (Pixabay, CC0/dominio público). Nunca fotos de terceros con copyright. Anotar origen y
  licencia de cada foto en `REVIEW.md`. Solo cuando aporte; si no hay foto válida, se usa el dibujo SVG.

**B) Episodios de maniobras o instrumentos de vuelo** (Cap. 4 en adelante: instrumentos,
actitud, virajes, ascensos, aproximaciones, recuperaciones):
- **Pantalla dividida vertical**: arriba la **aeronave animada** desde el ángulo más exacto
  para la maniobra; abajo los **instrumentos reaccionando en sincronía** (mismo valor de
  cabeceo/alabeo/rumbo/altitud/velocidad en el mismo fotograma, derivados de una sola
  función de estado del vuelo).
  - Lateral: cabeceo, ascensos, descensos, cambios de velocidad, planeo.
  - Frontal o trasero: alabeo, virajes, coordinación (bola), virajes estándar.
  - Superior (cenital): trayectorias, rumbos, esperas (holding), interceptaciones, arcos DME.
- Instrumentos estilo "six-pack" o PFD según el contexto del capítulo; solo los relevantes
  a la maniobra, el resto atenuado.
- Se mantienen los dibujos vectoriales de aeronave e instrumentos en los temas de actitud o
  maniobras; cuando ayude, se combinan con segmentos de cartas reales (regla A) y con la paleta
  más colorida de la sección 3.

**C) Ala rotativa y ala fija**: en los capítulos de instrumentos y maniobras, integrar
ejemplos y perspectivas de **helicóptero y de avión** según el manual de la FAA (diferencias
de instrumentos, actitud, potencia, velocidades y técnicas que el manual señale para cada
tipo). Cuando el manual no distinga, decirlo y no inventar diferencias.

**D) Episodios prácticos de procedimiento sobre carta original (pedido del usuario 2026-12-06)**: los temas
"más prácticos que teóricos" (interceptar radiales inbound/outbound, interceptar y volar arcos DME, entradas
al patrón de espera, procedure turn / inversión de rumbo, incorporarse al curso de aproximación final desde
otro ángulo, descensos, y temas similares) se explican **siempre sobre una carta original FAA**:
1. se muestra la **carta completa** (d-TPP: aproximación, espera, en ruta; rotulada con aeropuerto,
   procedimiento y ciclo, o "ejemplo" si no está vigente);
2. **acercamiento** al elemento del que se habla (patrón de espera, radial, arco, FAF…);
3. ya ahí, se **dibuja encima de la carta** (capa SVG animada alineada con la carta): la aeronave, su rumbo
   actual, el radial o curso que debe interceptar, el ángulo de intercepción, el viraje y la trayectoria
   resultante, paso a paso y sincronizado con la voz;
4. se explica con **un ejemplo concreto y numérico** ("vienes con rumbo 090 y debes interceptar el radial
   180 inbound…"), en lenguaje **tan claro que lo entienda un niño de escuela**: pocas ideas por escena,
   una acción a la vez, repetir la idea clave al final;
5. cuando ayude, se suma el instrumento (CDI/HSI, RMI, DME) reaccionando a la misma trayectoria (regla B),
   para que el espectador vea la aguja moverse mientras el avión o helicóptero intercepta.
El objetivo es que el espectador **se familiarice y se ubique dentro de las cartas originales**. Se mantiene
la regla de material libre (solo publicaciones FAA, nada de Jeppesen) y el tope de 180 s (si no cabe, se divide).

## 5. Narración y audio

- **Voz (desde el 2026-12-14): HeyGen "Hernando" a velocidad normal** (id `808183ead2aa4d57a4b5f432808bc73e`; al 5 % sonaba acelerado en el episodio completo), elegida por el
  usuario por sonar más natural que edge-tts; distinta de Gustavo (serie ¡Aspas al vuelo!). `tools/narracion.py` la usa por defecto
  (`--motor heygen`), una sola llamada continua con marcas por palabra; ≈ 60 créditos por episodio. `--motor edge` vuelve a Alonso
  (`es-US-AlonsoNeural`); la voz anterior de cada episodio queda en `assets/audio/narracion-alonso.*`. Rehacer en lote:
  `bash tools/rehacer_voz.sh 04 05 …` (registro en `rehacer_voz.log`).
- **Voz continua, fluida y natural (cero cortes)**: toda la narración del episodio se sintetiza
  en **una sola llamada de edge-tts, un único bloque de audio continuo**. Las pausas salen de la
  puntuación natural del texto (comas, puntos, dos puntos); **nunca** se sintetizan frases o
  escenas por separado ni se concatenan fragmentos. Los `## escena` del guion solo marcan dónde
  empieza cada escena en las marcas de tiempo; no generan silencios ni cortes.
- **Parámetros de voz natural**: por defecto `rate="+2%"` (`--velocidad +2%`) y un tono
  ligeramente más grave y cálido `pitch="-2Hz"` (`--tono -2Hz`), siempre en un único bloque
  continuo de audio. El rango permitido de velocidad sigue siendo **+0 % a +5 %** como máximo,
  con locución pausada y clara. Si el episodio supera 180 s, se ajusta el texto (o se divide el
  episodio), nunca la velocidad.

### Redacción fonética del guion (para que edge-tts suene natural, sin pausas mecánicas)

1. **Estilo conversacional**: la narración se redacta en **párrafos fluidos**, como hablaría
   un instructor de vuelo real explicándole algo a su alumno. Nada de frases telegráficas
   ni de listas recitadas, y sin comas innecesarias (cada coma es una micropausa de la voz).
   Cada episodio **empieza con una pregunta o gancho natural** escrito con signos `¿…?` para
   que la voz tome entonación expresiva (ej.: "¿Qué pasa cuando entras en una nube y
   desaparece el horizonte?").
2. **Guion fonético separado del texto visual**: hay dos versiones del mismo contenido.
   - **Texto en pantalla** (escenas, subtítulos, `.txt` de publicación): limpio y técnico,
     con las siglas y cifras reales: "FAA", "IFR", "OACI", "18,000 ft", "6-6-HIT".
   - **Guion para edge-tts** (`guion/EPNN_narracion.txt`): adaptado fonéticamente para una
     lectura fluida en español: "la efe a a", "vuelo i efe erre", "la oaci",
     "dieciocho mil pies", "regla seis seis hit".
   Nunca se manda a edge-tts una sigla o cifra que pueda leer mal, y nunca se muestra en
   pantalla la forma fonética. `tools/subtitulos.py` convierte la forma fonética a la escrita
   (tabla `SUSTITUCIONES`): cada sigla o cifra nueva que se pronuncie en un guion se añade ahí.
- El guion vive en `guion/EPNN_narracion.txt`; líneas con `#` = notas de dirección (no se leen).
- El script produce `assets/audio/narracion.mp3` y `narracion.tiempos.json` (marcas por
  palabra): **animar en base a esas marcas**, no a tiempos inventados.
- La narración se monta como `<audio id="narracion">` en `index.html` y queda **mezclada en el
  MP4 final** al renderizar. La duración del video = duración de la voz + ~1,5 s de cierre.
- Subtítulos quemados opcionales en la franja inferior de la zona segura (muchos ven sin sonido).
- Música ambiental muy suave bajo la voz (≈ -22 dB) y SFX sutiles de interfaz solo si no
  compiten con la narración.
- Números en el guion escritos como se pronuncian si edge-tts los lee mal
  ("dieciocho mil pies").
- **Niveles de vuelo, dígito por dígito** (regla del usuario, 2026-12-11): en la narración un nivel de vuelo se dice número por número, como en la radio: FL 450 → "nivel de vuelo cuatro cinco cero", FL240 → "nivel de vuelo dos cuatro cero" (nunca "cuatrocientos cincuenta"). Igual para las cifras de cartas en centenas de pies (240/100 → "dos cuatro cero sobre uno cero cero"). En pantalla y subtítulos: "FL 450" (añadir la forma dígito por dígito a `SUSTITUCIONES` de `tools/subtitulos.py`).

## 6. Estructura y flujo de trabajo

```
index.html                 base: tokens + escena de portada (plantilla de la serie)
compositions/              escenas reutilizables (portada, …)
episodios/EPNN-slug/       un proyecto HyperFrames por episodio (copia de la base)
guion/                     guiones de narración
tools/narracion.py         TTS con edge-tts
tools/nuevo_episodio.py    crea episodios/EPNN-slug a partir de la base
renders/                   MP4 finales: EPNN-slug.mp4
```

1. Crear episodio: `python tools/nuevo_episodio.py 01 introduccion`.
2. Guion (fiel al manual, extensión natural, máx. 180 s incluido el cierre) → aprobación del usuario.
3. Narración con `tools/narracion.py` → animación sincronizada con los tiempos.
4. `npx hyperframes check --json` sin errores + snapshots revisados.
   **Tres preguntas antes de pedir el render (aprobadas por el usuario el 2026-12-22, idea tomada de Impeccable, sin instalarlo)**:
   mirar los snapshots a tamaño de teléfono y decirle a Neil lo encontrado:
   1. **¿Se lee en un teléfono?** Ninguna letra que obligue a acercarse, tampoco la del manual original (hacer más zoom).
   2. **¿Hay algún momento vacío?** Nunca la pantalla sin imagen mientras habla la voz (ojo con los cambios de escena).
   3. **¿Se aprovecha la pantalla?** La figura o el dibujo, lo más grande posible dentro de la zona segura.
   En EP58–EP60 solo se corrigen fallas claras; el diseño general no cambia, para no alterar la prueba de apertura.
5. Previsualizar y **renderizar solo cuando el usuario lo apruebe**.
6. **Archivo listo para publicar (obligatorio en cada render)**: junto a `renders/EPNN-slug.mp4`
   guardar `renders/EPNN-post.txt`.
   - **Solo texto final limpio, listo para copiar y pegar** tal cual en TikTok / Reels / Shorts:
     **sin encabezados** (nada de "TÍTULO SUGERIDO", "DESCRIPCIÓN", "HASHTAGS", "FUENTE"…),
     **sin títulos alternativos**, **sin líneas separadoras** (`────`, `---`, `===`), sin datos
     técnicos del archivo (resolución, fps, duración, voz) y sin notas internas. Los párrafos se
     separan solo con una línea en blanco. Los datos técnicos y de revisión van en
     `episodios/EPNN-slug/REVIEW.md`, nunca en el `.txt`.
   - Contenido, en este orden y como párrafos de texto corrido:
     1. **título** en una sola línea (≤ 70 caracteres, válido para Shorts/TikTok/Reels; desde el patrón viral del
        2026-12-20 se apunta a **≤ 60**, con la pregunta en ≤ 45; una de las frases de la descripción puede ser una
        pregunta corta al público para provocar comentarios),
     1b. **invitación a guardar** (desde 2026-12-21, tras la revisión de resultados: en Instagram el EP10 despegó por
        35 guardados y 42 envíos), textual y justo bajo el título, porque es lo que se ve sin abrir "más":
        `📌 Guárdalo para repasar y compártelo con tu compañero de vuelo.`
     2. **descripción** breve (2–3 frases); si hay una **ACTUALIZACIÓN**, va aquí en una frase; termina siempre con la
        frase de **palabras clave** (para que TikTok no lo muestre solo en Honduras, 92,7 % del público del EP10):
        `Curso IFR en español, paso a paso, para pilotos y estudiantes de aviación.`,
     3. la **cita de fuente única** textual (regla de la sección 2):
        `Información basada en el manual Instrument Flying Handbook (FAA-H-8083-15B) de la FAA USA.`
        (sin notas sobre diferencias entre países),
     4. la **nota educativa breve**, textual:
        `Material de apoyo teórico con fines educativos. No sustituye la instrucción de un instructor de vuelo certificado.`,
     5. el **llamado a la acción** textual, sin mencionar Hotmart (regla de la sección 2):
        `Síguenos para más, muy pronto nuestra serie teórica de Vuelo por Instrumentos Avanzados.`,
     6. la **firma** `flyhnd / FlyWithMe · @flyhnd`,
     7. al final, el **bloque de 5 hashtags** (desde 2026-12-21: Instagram limita a 5 por publicación desde dic. 2025
        y en TikTok el texto pesa más que los hashtags; antes eran 12–15). Base fija, en español:
        `#VueloPorInstrumentos #IFR #Piloto #EstudiantesDeAviacion` (dos específicos del curso, uno amplio para avión y
        helicóptero, uno de público) + **1 del tema** del episodio, en español y que la gente busque
        (p. ej. #CartaDeAproximacion, #DesorientacionEspacial, #Aerodinamica; #Helicoptero en el Cap. 8).
        Es una hipótesis inicial: se revisa con las estadísticas y el `/patron-viral`.

7. **Clip del momento más llamativo (obligatorio desde EP58, pedido del usuario el 2026-12-22)**: tras cada render final se saca
   también un clip de ≈ 15–30 s con la parte más emotiva o llamativa del episodio (un riesgo, una sorpresa, un "imagina que…"), que se
   entienda solo y empiece y termine en frase completa: `python tools/clip_corto.py candidatos NN` y luego `hacer NN NN ini fin`.
   Desde EP58 el número del clip es el del episodio (`C58-EP58-…`), con su `C58-EP58-post.txt` y su portada. Se publica
   después del episodio completo, nunca antes.
   **Todo clip empieza con una pregunta de entrada (Neil, 2026-12-22)**: escrita grande desde el fotograma 0 y dicha por Hernando,
   sin siglas y que la entienda alguien que no es piloto, con el tema y el dibujo ya hecho debajo. La mayoría no lee la descripción:
   el video solo tiene que decir de qué trata. Se define en `media/clips-voz/clips.json` y la voz va en `media/clips-voz/CNN.mp3`.

## 7. Sincronización por anclas

Las animaciones no usan segundos escritos a mano: cada escena declara
`const ANCLAS = {...}` (nombre → palabra del guion, p. ej. `"vor"`, `"seis@2"`, `"clase+0.2"`)
y `tools/sincronizar.py episodios/EPNN-slug` calcula `const T = {...}`, los `data-start` /
`data-duration` de cada escena, la duración total y el audio en `index.html`. Tras regenerar la
voz: `narracion.py` → `sincronizar.py` → `subtitulos.py` → `check`.

## 8. Comandos exactos, referencias y control de versiones

- **CLI HyperFrames**: `node C:/Users/USUARIO/.claude/skills/hyperframes/scripts/plugin-cli.mjs <check|snapshot|render>`
  dentro de `episodios/EPNN-slug` (equivale a `npx hyperframes …`). Render final: `render -q delivery`.
- **Pipeline completo** de un episodio:
  `python tools/narracion.py guion/EPNN_narracion.txt episodios/EPNN-slug/assets/audio/narracion.mp3` → `python episodios/EPNN-slug/build.py` (incluye la portada) → `python tools/sincronizar.py episodios/EPNN-slug --cola 1.5` →
  `python tools/subtitulos.py episodios/EPNN-slug --sin cta` → `check --json` → `snapshot` → (aprobación) → render
  → `ffprobe` para confirmar ≤ 180 s, 1080×1920, 30 fps, h264/aac → `renders/EPNN-post.txt` → `REVIEW.md`.
- **Anclas**: `"palabra@n±desfase"`, donde `@n` es la n-ésima aparición (base 1) **dentro de la escena**.
- **Maqueta común de escenas** (EP06–EP10): clases `.k-chip`, `.k-tit` (título a top 440, 72 px Oswald,
  ≈ 18 caracteres antes de partir línea: acortar títulos), `.k-panel` / `.k-paper` (top 568, alto 340,
  SVG 640×340; `.k-paper` = fondo papel de carta), `.k-card` (top 928). Reutilizar EP10 como plantilla. Desde EP12 las escenas se generan con `tools/escena.py` (ver `episodios/EP14-salidas-llegadas/build.py`).
- **Escenas de carta original** (regla 4A): `tools/carta.py` → `Pagina(EP, clave, pdf, pagina)` renderiza la
  página PDF a `assets/cartas/clave.png` (6 px/pt) y ubica texto con `.caja("texto", n=, clip=)`;
  `carta(id, pfx, chip, tit, ANCLAS, tomas=[Toma(t, pagina, region_pt, rot=0|±90, marcas=[(t, caja, color)], directo=)],
  notas=[(t, color, CLAVE, html)], fuente="KORL · d-TPP 2612", paneles=[...])`. Visor 640×420 en y 528, nota en y 958
  (máx. 3 líneas para no tocar los subtítulos). Dos tomas con zoom seguidas pasan solas por la carta completa.
  Ejemplos: `episodios/EP14-salidas-llegadas/build.py` y `EP15-carta-aproximacion/build.py`. Las cartas descargadas
  del d-TPP viven en `referencias/cartas-AAAA/` (ciclo) y se renderizan por episodio.
- **Referencias** en `referencias/` (copia única; `renders/` es solo MP4 + post.txt):
  `FAA-Chart-Users-Guide-2026-07-09.pdf` (simbología real de cartas, regla 4A) y el
  *Instrument Procedures Handbook* FAA-H-8083-16B. Manual base: `../curso-vuelo-instrumentos.pdf`;
  emblema original: `../logo.jpg`.
- **Git / GitHub**: este directorio es el repo privado
  `neilvladimir71-cloud/curso-teorico-de-vuelo-por-instrumentos` (rama `main`). Al terminar y
  entregar cada episodio: commit (guion, episodio, render y post.txt) y `git push`. No subir
  `.hyperframes/` ni `.render.log` (ya en `.gitignore`).
- **Estado**: EP01–EP59 renderizados y entregados, todos con portada (EP23 abre el Cap. 2; EP28 estrena la foto real de radios de flyhnd, `media/fotos/`; EP35 cierra el Cap. 2; EP36 abre el Cap. 3; EP47 cierra el Cap. 3; EP48 abre el Cap. 4). Se produce **uno por uno**: guion → aprobación → producción → aprobación → render. El Cap. 3 (Factores humanos) se dividió en EP36–EP47 (aprobado 2026-12-07). El Cap. 4 (Factores aerodinámicos) se divide en EP48–EP64 (aprobado 2026-12-08). Introducciones terminadas el 2026-12-15: general + Cap. 1 a Cap. 8 (`episodios/INTRO-*`, `tools/trailer.py`). Video extra de la ISA hecho (`episodios/EXTRA-ISA`, 2026-12-16): su enlace va en la descripción de los episodios que nombran la ISA, y esos episodios lo mencionan al final con la voz. Siguiente: EP60 (coordinación de timón y alerones, factor de carga), según [EPISODIOS.md](EPISODIOS.md).
