"""Genera las escenas del EP57 (compensación + vuelo a baja velocidad + aviones pequeños) con tools/escena.py y tools/carta.py.
Originales primero: págs. 4-8 y 4-9 (texto, Fig. 4-12 flaps, Fig. 4-13 generadores de vórtices) y Fig. 4-11 (puntos A y C),
con zoom y resaltados. Dibujo propio solo donde no hay figura: la aleta compensadora en acción y el velocímetro del ejemplo.
Ejecutar desde la raíz: python episodios/EP57-compensacion-baja-velocidad/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M, avion_lateral

EP = "episodios/EP57-compensacion-baja-velocidad"
PDF = "../curso-vuelo-instrumentos.pdf"
F48, F49 = "FAA-H-8083-15B · pág. 4-8", "FAA-H-8083-15B · pág. 4-9"
P48 = Pagina(EP, "pag4-8", PDF, 84)
P49 = Pagina(EP, "pag4-9", PDF, 85)
BG = "#0b1a2a"
FIG11 = (30, 404, 282, 600)
TRIM = (285, 288, 525, 462)
TVEL = (285, 468, 525, 562)
TLEN = (285, 568, 525, 704)
TFLA = (72, 40, 312, 195)
FIG12 = (72, 200, 312, 395)
TVOR = (72, 402, 312, 520)
FIG13 = (321, 40, 561, 494)
TPEQ = (72, 527, 312, 706)
TPC = (321, 545, 561, 700)


def txt(x, y, s, col="var(--ink)", anchor="start", id_="", size=28):
    i = f'id="{id_}" ' if id_ else ""
    return f'<text {i}x="{x}" y="{y}" text-anchor="{anchor}" {M} font-size="{size}" fill="{col}">{s}</text>'


def ocultar(*sels):
    return f'tl.set({list(sels)!r}, {{ opacity: 0 }}, 0);'.replace("'", '"')


def ver(sel, t, dur=0.35):
    return f'tl.fromTo("{sel}", {{ opacity: 0 }}, {{ opacity: 1, duration: {dur} }}, {t});'


def ang(v):
    """Velocímetro de ejemplo: 40 kt → -150°, 140 kt → +150° (90 kt queda arriba)."""
    return -150 + (v - 40) * 3


def velocimetro(pfx, cx, cy, r=140):
    s = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0a0f14" stroke="#3b4652" stroke-width="8" />']
    for v in range(40, 141, 10):
        a = ang(v)
        largo = 22 if v % 20 == 0 else 12
        s.append(f'<line x1="{cx}" y1="{cy - r + 6}" x2="{cx}" y2="{cy - r + 6 + largo}" stroke="var(--ink)" stroke-width="4" '
                 f'transform="rotate({a} {cx} {cy})" />')
        if v % 20 == 0:
            import math
            rr = r - 60
            x = cx + rr * math.sin(math.radians(a))
            y = cy - rr * math.cos(math.radians(a)) + 10
            s.append(txt(round(x), round(y), v, "var(--ink)", "middle", size=28))
    s.append(txt(cx, cy - 26, "KT", "#8fa3b8", "middle", size=28))
    s.append(f'<g id="{pfx}-agu"><path d="M{cx - 6} {cy + 18} L{cx} {cy - r + 18} L{cx + 6} {cy + 18} Z" fill="var(--amber)" /></g>'
             f'<circle cx="{cx}" cy="{cy}" r="10" fill="var(--ink)" />')
    return "".join(s)


escenas = []

# 0) Gancho: avión volando nivelado, compensado
g = (avion_lateral("g-av", 330, 190, "#1b2a3a", 1.0)
     + txt(320, 56, "¿EMPUJAR TODO EL VUELO?", "#1b2a3a", "middle")
     + f'<g id="g-ok">{txt(320, 312, "COMPENSADO = MANOS LIBRES", "#0b7a3e", "middle")}</g>')
escenas.append(gancho(
    "57", "Compensación", "y vuelo a baja velocidad", g,
    "Cap. 4 · Trim · Slow-Speed Flight · págs. 4-8 y 4-9",
    {"ep": "episodio-0.05", "sub": "compensación-0.2", "por": "compensa-0.2"},
    steps=[("show", "#g-ok", "T.por")],
    cap=4,
))

# 1) Qué es compensar (texto original)
escenas.append(carta(
    "trim", "t", "PÁG. 4-8 · TRIM", "Compensar",
    {"com": "compensar-0.2", "ale": "aleta-0.2", "est": "estabilizador-0.2"},
    [Toma("0", P48, TRIM, zmax=2.4, marcas=[("T.com", (285, 312, 525, 348), "green"), ("T.ale", (285, 349, 525, 385), "amber"),
                                             ("T.est", (285, 374, 525, 398), "cyan")])],
    notas=[("T.com", "green", "COMPENSAR", "Ajustar fuerzas para <b>no sostener presión</b> en los mandos."),
           ("T.ale", "amber", "ALETA COMPENSADORA", "En el <b>borde de salida</b> del timón de profundidad, alerón o timón de dirección."),
           ("T.est", "cyan", "OTRA OPCIÓN", "<b>Estabilizador ajustable</b> para el cabeceo.")],
    fuente=F48,
))

# 2) La aleta se mueve al lado contrario (dibujo: no hay figura en esta sección)
ale = (f'<rect x="0" y="0" width="640" height="340" fill="{BG}" />'
       + "".join(f'<g id="l-f{i}"><line x1="10" y1="{y}" x2="64" y2="{y}" stroke="var(--cyan)" stroke-width="4" />'
                 f'<path d="M64 {y - 8} L78 {y} L64 {y + 8} Z" fill="var(--cyan)" /></g>' for i, y in enumerate((110, 170, 230)))
       + '<path d="M90 170 Q110 146 180 144 L380 162 L380 178 L180 196 Q110 196 90 170 Z" fill="#5d6f82" />'
       + '<g id="l-elev"><path d="M383 162 L520 167 L520 173 L383 178 Z" fill="#8fa3b8" />'
         '<g id="l-tab"><path d="M523 167 L590 169 L590 171 L523 173 Z" fill="var(--amber)" /></g></g>'
       + '<g id="l-air">' + "".join(f'<line x1="{x}" y1="276" x2="{x + 8}" y2="226" stroke="var(--cyan)" stroke-width="5" />'
                                    f'<path d="M{x - 2} 234 L{x + 9} 214 L{x + 16} 236 Z" fill="var(--cyan)" />' for x in (540, 574))
       + txt(630, 322, "EL AIRE LA EMPUJA", "var(--cyan)", "end", size=28) + '</g>'
       + txt(220, 250, "ESTABILIZADOR", "#8fa3b8", "middle", size=28)
       + f'<g id="l-t1">{txt(630, 100, "TIMÓN DE PROF. ↑", "#8fa3b8", "end", size=28)}</g>'
       + f'<g id="l-t2">{txt(470, 250, "ALETA ↓", "var(--amber)", "middle", size=28)}</g>')
escenas.append(contenido(
    "aleta", "l", "LA ALETA", "Al lado contrario",
    {"tru": "truco-0.1", "con": "contrario-0.3", "air": "aire-0.2", "mue": "mueve@2-0.2", "nec": "necesitas-0.2"},
    [{"kind": "panel", "svg": ale}],
    [("SIN FUERZA EN EL MANDO", "amber", "Aleta <b>abajo</b> → el aire la empuja → el timón <b>sube</b>.", "T.mue")],
    steps=[("raw", ocultar("#l-air", "#l-t1", "#l-t2")),
           ("raw", 'tl.to("#l-tab", { rotation: 26, svgOrigin: "523 170", duration: 0.8, ease: "power2.inOut" }, T.con);'),
           ("show", "#l-t2", "T.con+0.3"),
           ("raw", 'tl.fromTo(["#l-f0", "#l-f1", "#l-f2"], { x: -20 }, { x: 0, duration: 0.6, stagger: 0.12 }, T.air);'),
           ("show", "#l-air", "T.air"),
           ("raw", 'tl.to("#l-elev", { rotation: -14, svgOrigin: "383 170", duration: 1.0, ease: "power2.inOut" }, T.mue);'),
           ("show", "#l-t1", "T.mue+0.3")],
))

# 3) La compensación depende de la velocidad (texto original)
escenas.append(carta(
    "velocidad", "v", "PÁG. 4-8 · TRIM", "Y la velocidad",
    {"dep": "depende-0.2", "bus": "busca-0.3", "ins": "instrumentos-0.3"},
    [Toma("0", P48, TVEL, zmax=2.4, marcas=[("T.dep", (285, 474, 525, 498), "amber"), ("T.bus", (285, 499, 525, 523), "green"),
                                             ("T.ins", (285, 524, 525, 560), "cyan")])],
    notas=[("T.dep", "amber", "CAMBIAS DE VELOCIDAD", "→ <b>vuelves a compensar</b>."),
           ("T.ins", "cyan", "VUELO POR INSTRUMENTOS", "Siempre compensado = <b>mucho menos trabajo</b>.")],
    fuente=F48,
))

# 4) Vuelo a baja velocidad (texto original)
escenas.append(carta(
    "lento", "w", "PÁG. 4-8 · SLOW-SPEED FLIGHT", "Vuelo lento",
    {"cer": "cerca-0.2", "pes": "pesa-0.2", "men": "menos-0.2"},
    [Toma("0", P48, TLEN, zmax=2.4, marcas=[("T.cer", (285, 590, 525, 639), "amber"), ("T.pes", (285, 640, 525, 664), "cyan"),
                                             ("T.men", (285, 653, 525, 689), "red")])],
    notas=[("T.cer", "amber", "VUELO LENTO", "Cerca de la <b>pérdida</b> o en la <b>región inversa</b>."),
           ("T.pes", "cyan", "4,000 LB DE PESO", "= 4,000 lb de sustentación. Con <b>menos</b>, el avión desciende.")],
    fuente=F48,
))

# 5) Flaps (Fig. 4-12 original)
escenas.append(carta(
    "flaps", "f", "FIG. 4-12 · FLAPS", "Flaps",
    {"fla": "flaps@1-0.2", "com": "comunes-0.3", "sim": "simple-0.2", "par": "partido-0.2", "ojo": "ojo-0.2",
     "die": "dieciocho@1-0.2", "sus": "sustentación-0.2"},
    [Toma("0", P49, TFLA, zmax=2.4, marcas=[("T.fla", (72, 55, 312, 92), "green")]),
     Toma("T.com-0.6", P49, FIG12, zmax=2.4, marcas=[("T.sim", (180, 254, 215, 274), "cyan"), ("T.par", (181, 352, 214, 372), "amber")]),
     Toma("T.ojo", P49, TFLA, zmax=2.4, marcas=[("T.die", (72, 118, 312, 167), "red"), ("T.sus", (72, 155, 312, 192), "green")])],
    notas=[("T.fla", "green", "FLAPS", "Cambian la <b>curvatura</b> del ala: <b>simple</b> y <b>partido</b>."),
           ("T.die", "red", "PÉRDIDA CON MENOS ÁNGULO", "Sin flaps <b>18°</b> · con flaps <b>15°</b> … pero con <b>más sustentación</b>.")],
    fuente=F49,
))

# 6) Generadores de vórtices (Fig. 4-13 original)
escenas.append(carta(
    "vortices", "x", "FIG. 4-13 · VÓRTICES", "Vórtices",
    {"otr": "otra-0.2", "liv": "livianos-0.2", "tir": "tiras-0.2", "mez": "mezclan-0.2"},
    [Toma("0", P49, TVOR, zmax=2.4, marcas=[("T.otr", (72, 405, 312, 431), "cyan"), ("T.liv", (72, 443, 312, 467), "amber"),
                                             ("T.tir", (72, 468, 312, 492), "amber")]),
     Toma("T.mez-0.4", P49, FIG13, zmax=2.0, marcas=[("T.mez+0.6", (385, 230, 493, 243), "red"), ("T.mez+1.8", (397, 455, 482, 468), "green")])],
    notas=[("T.liv", "amber", "EN AVIONES LIVIANOS", "Tiras de metal <b>delante de las superficies de control</b>."),
           ("T.mez+0.6", "green", "SIN ↑ · CON ↓", "Mezclan aire con energía con la <b>capa límite</b>.")],
    fuente=F49,
))

# 7) Ejemplo de un avión pequeño: 50 / 65 / 90 kt → punto A
asi = (f'<svg viewBox="0 0 640 420" width="640" height="420"><rect x="0" y="0" width="640" height="420" fill="{BG}" />'
       + velocimetro("e", 190, 210)
       + f'<g id="e-l1">{txt(360, 150, "VSO 50 KT", "var(--red)")}</g>'
       + f'<g id="e-l2">{txt(360, 210, "NORMAL 65 KT", "var(--cyan)")}</g>'
       + f'<g id="e-l3">{txt(360, 270, "FINAL IFR 90 KT", "var(--green)")}{txt(360, 306, "= 1.8 VSO", "var(--green)", size=28)}</g>'
       + '</svg>')
escenas.append(carta(
    "pequenos", "e", "PÁG. 4-9 · AVIONES PEQUEÑOS", "Un avión pequeño",
    {"cin": "cincuenta-0.2", "ses": "sesenta-0.2", "nov": "noventa-0.2", "tre": "tren-0.2", "pa": "punto-0.3", "cab": "cabeceo-0.2"},
    [Toma("0", P49, TPEQ, zmax=2.4, marcas=[("T.tre", (72, 606, 312, 667), "green")]),
     Toma("T.pa", P48, FIG11, zmax=2.4, marcas=[("T.pa+0.6", (206, 464, 224, 487), "green")])],
    notas=[("T.tre", "green", "FINAL POR INSTRUMENTOS", "90 KT · <b>tren abajo</b> · flap intermedio."),
           ("T.cab", "green", "PUNTO A", "Leves cambios de <b>cabeceo</b> sin tocar la potencia: la velocidad <b>vuelve sola</b>.")],
    fuente=F49,
    paneles=[("e-asi", asi, "T.cin-0.3", "T.tre+0.9")],
    extra_js=[ocultar("#e-asi", "#e-l1", "#e-l2", "#e-l3"),
              f'tl.fromTo("#e-agu", {{ rotation: {ang(40)}, svgOrigin: "190 210" }}, {{ rotation: {ang(50)}, svgOrigin: "190 210", duration: 0.6 }}, T.cin);',
              f'tl.to("#e-agu", {{ rotation: {ang(65)}, svgOrigin: "190 210", duration: 0.6 }}, T.ses);',
              f'tl.to("#e-agu", {{ rotation: {ang(90)}, svgOrigin: "190 210", duration: 0.8 }}, T.nov);',
              ver("#e-l1", "T.cin"), ver("#e-l2", "T.ses"), ver("#e-l3", "T.nov")],
))

# 8) Antes de aterrizar: 65 kt → punto C
asi2 = (f'<svg viewBox="0 0 640 420" width="640" height="420"><rect x="0" y="0" width="640" height="420" fill="{BG}" />'
        + velocimetro("c", 190, 210)
        + txt(360, 190, "65 KT", "var(--cyan)", size=34) + txt(360, 236, "= 1.3 VSO", "var(--cyan)") + '</svg>')
escenas.append(carta(
    "puntoC", "c", "PÁG. 4-9 · ANTES DE ATERRIZAR", "Punto C: precisión",
    {"ses": "sesenta-0.2", "pc": "punto-0.3", "coo": "coordina-0.2", "fla": "flaps-0.2"},
    [Toma("0", P48, FIG11, zmax=2.4, marcas=[("T.pc+0.4", (127, 521, 145, 543), "cyan")]),
     Toma("T.coo-0.3", P49, TPC, zmax=2.4, marcas=[("T.coo+0.3", (321, 586, 561, 623), "cyan"), ("T.fla", (321, 661, 561, 698), "red")])],
    notas=[("T.pc", "cyan", "65 KT · CERCA DEL PUNTO C", "La velocidad <b>ya no vuelve sola</b>."),
           ("T.fla", "red", "FLAPS DE ATERRIZAJE", "Coordina cabeceo y potencia; atento al <b>cabeceo</b> cerca del suelo.")],
    fuente=F49,
    paneles=[("c-asi", asi2, "T.ses-0.4", "T.pc-0.2")],
    extra_js=[ocultar("#c-asi"),
              f'tl.fromTo("#c-agu", {{ rotation: {ang(90)}, svgOrigin: "190 210" }}, {{ rotation: {ang(65)}, svgOrigin: "190 210", duration: 1.0 }}, T.ses);'],
))

# 9) Repaso
rep = (f'<rect x="0" y="0" width="640" height="340" fill="{BG}" />'
       '<rect x="20" y="30" width="290" height="280" rx="14" fill="#10263a" stroke="var(--amber)" stroke-width="4" />'
       '<path d="M60 170 Q75 152 120 151 L210 160 L210 172 L120 186 Q75 186 60 170 Z" fill="#5d6f82" />'
       '<path d="M212 160 L262 152 L262 158 L212 172 Z" fill="#8fa3b8" /><path d="M264 152 L290 168 L286 171 L263 158 Z" fill="var(--amber)" />'
       + txt(165, 90, "COMPENSA", "var(--amber)", "middle", size=32) + txt(165, 260, "en cada cambio", "var(--ink)", "middle", size=28)
       + txt(165, 292, "de velocidad", "var(--ink)", "middle", size=28)
       + '<g id="q-b"><rect x="330" y="30" width="290" height="280" rx="14" fill="#10263a" stroke="var(--cyan)" stroke-width="4" />'
       + txt(475, 90, "VUELO LENTO", "var(--cyan)", "middle", size=32) + txt(475, 170, "CABECEO", "var(--ink)", "middle", size=30)
       + txt(475, 210, "+", "var(--cyan)", "middle", size=30) + txt(475, 250, "POTENCIA", "var(--ink)", "middle", size=30)
       + txt(475, 292, "van juntos", "var(--ink)", "middle", size=28) + '</g>')
escenas.append(contenido(
    "repaso", "q", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "len": "lento-0.2"},
    [{"kind": "panel", "svg": rep}],
    [],
    steps=[("raw", ocultar("#q-b")), ("show", "#q-b", "T.len")],
))

escenas.append(cierre("58", "Aviones grandes y ascensos",
    f'        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--amber)" stroke-width="4" />\n'
    f'        {txt(320, 82, "GRANDES · ASCENSOS · CRUCERO", "var(--amber)", "middle")}', "aviones-0.1"))

montar(EP, "57", "Aerodinámica", escenas)
print("EP57 escenas:", [e[0] for e in escenas])
