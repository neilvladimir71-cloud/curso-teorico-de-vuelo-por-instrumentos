# Bitácora – Vuelo por Instrumentos Básicos

> Claude lee este archivo al empezar cada chat del curso y lo actualiza al terminar.
> Solo trata de este curso; los otros proyectos tienen su propia bitácora.

**Última actualización:** 20 de diciembre de 2026

## En qué punto está

| Qué | Estado |
|---|---|
| Introducción general + introducciones del Cap. 1 al Cap. 8 | ✅ Listas (15 dic) |
| EP01–EP57 (Cap. 1 completo, Cap. 2, Cap. 3 y Cap. 4 hasta la pág. 4-9) | ✅ Renderizados, con su `post.txt`, en GitHub |
| Video extra: la temperatura ISA | ✅ Hecho y publicado en YouTube (enlace ya en los post de EP52 y EP53) |
| Portadas de YouTube (EP02, INTRO-cap1) y mensaje a instructores | ✅ Hechos (16 dic, último trabajo) |
| Infografía IG01 (clases de espacio aéreo) | ✅ Hecha |
| Infografía IG02 (el six-pack) | ⏳ Pendiente |
| Skill **`/patron-viral`** (ingeniería inversa de virales, 7 agentes) | ✅ Creada y probada (20 dic). Corre sola cada domingo 9:07 p. m. |
| Primer patrón viral (semana 2026-12-20) | ✅ Aprobado por el Revisor. `Downloads\neil-claude\moldes-virales\2026-12-20\RESUMEN-PARA-NEIL.md` |
| Clips de mediodía C01–C07 (prueba 22–28 dic, YouTube y Facebook, 12h) | ✅ Hechos (20 dic) en `renders/clips-mediodia/` con su texto y portada |
| **EP58: aviones grandes, ascensos y aceleración en crucero (pág. 4-10)** | ⏳ **Siguiente. Sin guion todavía** (el patrón propone su apertura) |

Publicación: Neil publica un episodio diario a las 19:00 (Honduras) en las 4 redes (domingo también 10:00). Desde el
22 dic, prueba de 2 semanas: + 1 clip corto a las 12:00 solo en YouTube y Facebook. La semana 21–28 dic ya está en
OneDrive "Publicar esta semana" (corregida el 20 dic: el EP13 y el EP14 no se publicaron el domingo 20, así que el lunes 21 va el EP13 y
el domingo 27 el EP19 y el EP20; la INTRO del Cap. 2 pasa a la semana siguiente, justo antes del EP23).

## Decisiones recientes

- **16 dic:** todo se movió a `Downloads\neil-claude\`. Los chats viejos que usan la carpeta antigua
  (`Downloads\curso-vuelo-instrumentos`) dan "archivo no encontrado". Usar solo chats de la carpeta nueva.
- **16 dic:** el chat "Curso Vuelo por Instrumentos" (fijado) quedó con "Papeles al Día" colgado debajo, porque se abrió
  desde ahí. Al apretar el nombre del curso a veces se ve Papeles al Día.
- **17 dic:** se crea esta bitácora. Regla nueva: si Neil pide algo de otro proyecto en este chat, Claude le recuerda
  que está en el chat equivocado (Fijados → ese proyecto) y espera.

- **20 dic — skill `/patron-viral`** (en `C:\Users\USUARIO\.claude\skills\patron-viral\`; agentes en
  `C:\Users\USUARIO\.claude\agents\`; resultados en `Downloads\neil-claude\moldes-virales\`). Reglas de Neil:
  - Se copia la **forma** de los virales, nunca el **fondo** (el tema es nuestro). Las reglas de forma de la serie
    (voz, portada, duración, colores…) son flexibles si hay evidencia; Neil decide cada cambio.
  - El **"EP NN"** se queda siempre **dentro del video, el mínimo tiempo (≈ 0,5 s)**, y además en una **portada aparte**
    si la red deja subirla. Su tamaño sigue a los virales solo si estos numeran episodios con un patrón parecido.
  - Todo cambio debe quedar **funcionando o con plan B** (la skill revisa sus herramientas al empezar: `verificar.py`).
- **20 dic — limpieza de disco:** Unsloth Studio desinstalado por completo (modelos, programa, carpetas y PATH);
  C: pasó de 221 a 270 GB libres. Se conservó solo el modelo del transcriptor de `/patron-viral`
  (`.cache\huggingface`, faster-whisper-small, 0,5 GB). Disco externo Toshiba (D:): mecánico, ≈ 80 MB/s, sano;
  sirve para archivar, no para trabajar. Su Papelera guarda 883 imágenes de WhatsApp de la PC anterior (1,6 GB).
- **Dato medido 20 dic:** Hernando habla a ≈ 2,9–3,0 palabras/s: el tope de 180 s ≈ 500 palabras (ya en CLAUDE.md).
- **20 dic — patrón aprobado por Neil y aplicado:** "EP NN" de 0,5 s + `renders/EPNN-portada.jpg` en EP13–EP57
  (los no publicados; respaldo de los originales en `D:\respaldos-curso-ifr\`); títulos de EP51 y EP54 acortados;
  CLAUDE.md al día; prueba "apertura en movimiento" en EP58–EP60.
- **20 dic — ¿2 o 3 episodios al día?** No: la reserva (EP13–EP57) duraría hasta el 4–11 ene y quedaría un hueco hasta
  Hotmart (1 mar). En su lugar, **clips cortos de mediodía** (15–30 s recortados de episodios ya publicados, sin voz
  nueva): `tools/clip_corto.py` (ver su ayuda). Nombres `CNN-EPxx-tema.mp4`; en el video sale "CLIP NN" 0,5 s y al
  final "EPISODIO COMPLETO · EP xx en el perfil". Se mide en las revisiones del 28 dic y del 4 ene.
- **20 dic — Cap. 3 para público general:** títulos y descripciones de EP36–EP47 reescritos como pregunta cotidiana
  ("¿Por qué al acelerar sientes que subes?"), con datos del guion y una pregunta al público. Los videos no cambian.
  Al publicarlos, medir también seguidores por cada 1.000 vistas: si traen vistas sin seguidores, no empujarlo más.
- `tools/semana_publicar.py` ahora acepta clips (`C01`) e introducciones (`INTRO-cap2`) y copia la PORTADA.jpg.
  OneDrive a veces bloquea carpetas vacías: la herramienta avisa y sigue (borrarlas a mano).

## Próximos pasos

0. **Neil:** borrar a mano en OneDrive "Publicar esta semana" las 7 carpetas vacías de la semana pasada (15–21 dic)
   y subir cada video con su PORTADA.jpg donde la red lo deje.
1. **EP58**: guion → aprobación de Neil → producción → aprobación → render → GitHub.
   Pruebas aprobadas (20 dic), una a la vez: **inicio en movimiento en EP58–EP60** (gancho sin tocar) y después
   **gancho de "dato curioso" en EP61–EP63**. Claude evalúa cada una a las 72 h de publicada y avisa: continuar o parar.
   En la revisión del lunes 21, mirar si EP52/EP54/EP55 ("¿sabías que…?") retienen más que EP56/EP57.
2. Luego EP59 (virajes: fuerzas, régimen y radio, Fig. 4-14 y 4-15) y EP60 (coordinación y factor de carga).
   Orden completo en `EPISODIOS.md`. Un episodio a la vez.
3. **Lunes 21 dic:** revisar juntos los resultados de la primera semana en las redes.
4. **Lunes 28 dic:** segunda revisión (también mide las infografías y los clips de mediodía: vistas, seguidores
   y si suben las visitas a los episodios completos). Antes, preparar los clips C08–C14 para la 2.ª semana de prueba.
5. Pendiente sin fecha: infografía IG02 (six-pack).
