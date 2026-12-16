"""Genera las escenas del EP51 con tools/escena.py, tools/carta.py y tools/instrumentos.py.
Ejecutar desde la raíz: python episodios/EP51-leyes-newton/build.py"""
import math
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M, avion_lateral, vario
from tablero import velocimetro

EP = "episodios/EP51-leyes-newton"
PDF = "../curso-vuelo-instrumentos.pdf"
F44, F45 = "FAA-H-8083-15B · pág. 4-4", "FAA-H-8083-15B · pág. 4-5"
P44 = Pagina(EP, "pag4-4", PDF, 80)
P45 = Pagina(EP, "pag4-5", PDF, 81)
BG = "#0b1a2a"
FIG44, FIG45, FIG46 = (30, 562, 372, 720), (280, 140, 530, 334), (62, 104, 318, 248)


def svg(cuerpo, h=420):
    return f'<svg viewBox="0 0 640 {h}" width="640" height="{h}"><rect x="0" y="0" width="640" height="{h}" fill="{BG}" />{cuerpo}</svg>'


def txt(x, y, s, col="var(--ink)", anchor="start", id_="", size=28):
    i = f'id="{id_}" ' if id_ else ""
    return f'<text {i}x="{x}" y="{y}" text-anchor="{anchor}" {M} font-size="{size}" fill="{col}">{s}</text>'


def flecha(id_, x1, y1, x2, y2, col, w=8):
    a = math.atan2(y2 - y1, x2 - x1)
    c, s = math.cos(a), math.sin(a)
    bx, by = x2 - 18 * c, y2 - 18 * s
    return (f'<g id="{id_}"><line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" stroke-width="{w}" />'
            f'<path d="M{x2} {y2} L{x2 - 22 * c + 12 * s:.1f} {y2 - 22 * s - 12 * c:.1f} L{x2 - 22 * c - 12 * s:.1f} {y2 - 22 * s + 12 * c:.1f} Z" fill="{col}" /></g>')


def flujo(id_, ds, col="var(--cyan)", op=0.75):
    return (f'<g id="{id_}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" opacity="{op}">'
            + "".join(f'<path d="{d}" stroke-dasharray="30 20" />' for d in ds) + "</g>")


def corre(id_, t, dur, vel=150):
    return f'tl.fromTo("#{id_} path", {{ strokeDashoffset: 0 }}, {{ strokeDashoffset: {-round(vel * dur)}, duration: {dur}, ease: "none" }}, {t});'


def ver(sel, t, dur=0.35):
    return f'tl.fromTo("{sel}", {{ opacity: 0 }}, {{ opacity: 1, duration: {dur} }}, {t});'


escenas = []

# 0) Gancho: el avión pierde potencia y empieza a bajar
escenas.append(gancho(
    "51", "Las leyes de Newton", "Inercia · momento · reacción",
    (f'<path d="M20 120 L300 120 Q470 120 620 250" fill="none" stroke="var(--cyan)" stroke-width="4" stroke-dasharray="14 10" opacity="0.7" />'
     + avion_lateral("g-av", 300, 120, col="#1b2a3a", s=1.2)
     + flecha("g-d", 150, 120, 40, 120, "var(--amber)", 12) + flecha("g-w", 300, 140, 300, 300, "var(--red)", 12)
     + txt(316, 290, "GRAVEDAD", "var(--red)") + txt(40, 165, "RESISTENCIA", "var(--amber)")),
    "Cap. 4 · Newton's Laws · págs. 4-4 y 4-5",
    {"ep": "episodio-0.05", "sub": "tres-0.1", "baj": "bajar-0.1"},
    steps=[("pulse", "#g-d", "T.baj", "150 120"),
           ("raw", 'tl.to("#g-av", { x: 140, y: 40, rotation: 12, svgOrigin: "300 120", duration: 2.2, ease: "power1.in" }, T.baj);')],
    cap=4,
))

# 1) Primera ley: inercia (texto 4-4 y Fig. 4-4)
escenas.append(carta(
    "inercia", "i", "PÁG. 4-4 · 1.ª LEY", "Inercia",
    {"ini": "primera-0.1", "rep": "reposo-0.2", "mov": "movimiento-0.2", "ext": "externa-0.3", "ine": "inercia@2-0.4"},
    [Toma("0", P44, (36, 294, 276, 360), zmax=2.4, marcas=[("T.rep", P44.caja("a body at rest will remain at rest")),
                                                            ("T.mov", P44.caja("a body in motion"), "cyan"),
                                                            ("T.ext", P44.caja("until affected by an outside force"), "amber")]),
     Toma("T.ine-0.2", P44, (36, 360, 276, 385), zmax=2.4, directo=True, marcas=[("T.ine", P44.caja("is called the force of"), "magenta")])],
    notas=[("T.rep", "cyan", "1.ª LEY · INERCIA", "En reposo, <b>sigue en reposo</b>."),
           ("T.mov", "green", "EN MOVIMIENTO", "Misma <b>velocidad</b> y misma <b>dirección</b>…"),
           ("T.ext", "amber", "HASTA QUE…", "…una <b>fuerza externa</b> lo cambie."),
           ("T.ine", "magenta", "FUERZA DE INERCIA", "La <b>resistencia</b> de un cuerpo a cambiar.")],
    fuente=F44,
))

# 2) Las dos fuerzas externas: reduces potencia → la resistencia frena → menos sustentación → desciende (Fig. 4-4)
AX, AY = 300, 120
vuelo = svg(
    f'<path id="f-tray" d="M20 {AY} L{AX} {AY}" fill="none" stroke="var(--cyan)" stroke-width="4" stroke-dasharray="14 10" opacity="0.7" />'
    + f'<g id="f-grp">{avion_lateral("f-av", AX, AY, s=1.0)}'
    + f'<g id="f-gL">{flecha("f-L", AX + 10, AY - 14, AX + 10, 20, "var(--green)", 10)}</g>'
    + f'<g id="f-gD">{flecha("f-D", AX - 130, AY, AX - 250, AY, "var(--amber)", 10)}</g>'
    + f'<g id="f-gW">{flecha("f-W", AX - 10, AY + 14, AX - 10, 230, "var(--red)", 10)}</g></g>'
    + txt(AX + 30, 46, "SUSTENTACIÓN", "var(--green)", id_="f-Lt") + txt(20, AY + 40, "RESISTENCIA", "var(--amber)", id_="f-Dt")
    + txt(AX + 10, 220, "GRAVEDAD", "var(--red)", id_="f-Wt")
    + f'<g id="f-pot" opacity="0"><rect x="440" y="150" width="190" height="50" rx="10" fill="var(--amber)" />' + txt(535, 185, "POTENCIA ↓", "var(--ground)", "middle") + "</g>"
    + velocimetro("f-as", 200, 330, 72) + vario("f-vs", 450, 330, 72))
escenas.append(carta(
    "fuerzas", "f", "PÁG. 4-4 · FIG. 4-4", "Dos fuerzas",
    {"gra": "gravedad-0.2", "res": "resistencia-0.2", "cab": "cabeceo-0.2", "red": "reduces-0.2", "fre": "frena-0.2",
     "len": "lento-0.3", "sus": "sustentación-0.2", "des": "descender-0.4"},
    [Toma("0", P44, (36, 380, 276, 457), zmax=2.4, marcas=[("T.gra", P44.caja("in flight: gravity and drag."), "red"),
                                                            ("T.cab", P44.caja("The pilot uses pitch and thrust"), "cyan"),
                                                            ("T.red", P44.caja("If a pilot reduces power"), "amber")])],
    notas=[("T.gra", "red", "SIEMPRE PRESENTES", "<b>Gravedad</b> y <b>resistencia</b>."),
           ("T.cab", "cyan", "TÚ LAS COMPENSAS", "Con el <b>cabeceo</b> y la <b>potencia</b>."),
           ("T.red", "amber", "SI REDUCES POTENCIA", "La resistencia <b>frena</b> el avión…"),
           ("T.sus", "green", "MÁS LENTO", "…<b>menos sustentación</b> y la gravedad lo hace <b>descender</b>.")],
    fuente=F44,
    paneles=[("f-dib", vuelo, "T.red-0.3", None)],
    extra_js=['tl.set("#f-as-ag", { rotation: 200, svgOrigin: "200 330" }, 0);',
              'tl.to("#f-pot", { opacity: 1, duration: 0.3 }, T.red);',
              'tl.fromTo("#f-D", { scaleX: 1 }, { scaleX: 1.4, svgOrigin: "170 120", duration: 0.25, yoyo: true, repeat: 3 }, T.fre);',
              'tl.to("#f-as-ag", { rotation: 140, svgOrigin: "200 330", duration: 2.2, ease: "power1.out" }, T.fre);',
              'tl.to("#f-L", { scaleY: 0.55, svgOrigin: "310 106", duration: 1.0, ease: "power2.inOut" }, T.sus);',
              'tl.to("#f-grp", { y: 70, x: 60, duration: 2.0, ease: "power1.in" }, T.des-0.4);',
              'tl.to("#f-av", { rotation: 8, svgOrigin: "300 120", duration: 1.2 }, T.des-0.4);',
              'tl.to("#f-vs-ag", { rotation: -40, svgOrigin: "450 330", duration: 1.4, ease: "power2.out" }, T.des-0.2);'],
))

# 3) Segunda ley: momento (texto 4-4 y Fig. 4-5)
escenas.append(carta(
    "momento", "m", "PÁG. 4-4 · 2.ª LEY", "Momento",
    {"ini": "segunda-0.1", "dir": "dirección-0.3", "may": "mayor-0.2", "men": "menor-0.2", "ent": "entre-0.4"},
    [Toma("0", P44, (36, 470, 276, 540), zmax=2.4, marcas=[("T.dir", P44.caja("accelerate in the same direction"), "cyan"),
                                                            ("T.may", P44.caja("directly proportional to the net force"), "green"),
                                                            ("T.men", P44.caja("proportional to the mass of the body"), "amber")]),
     Toma("T.ent-0.4", P44, FIG45, zmax=2.4, marcas=[("T.ent", P44.une(P44.caja("Force"), P44.caja("Mass"), P44.caja("= Acceleration")), "amber")])],
    notas=[("T.ini", "cyan", "2.ª LEY · MOMENTO", "Acelera en la <b>dirección de la fuerza</b>."),
           ("T.may", "green", "MÁS FUERZA NETA", "<b>Más</b> aceleración."),
           ("T.men", "amber", "MÁS MASA", "<b>Menos</b> aceleración."),
           ("T.ent", "amber", "LA FÓRMULA", "<b>Fuerza ÷ masa = aceleración</b>   (F = m · a)")],
    fuente=F44,
))

# 4) Ejemplo de la Fig. 4-5: misma masa, distinta potencia
carrera = svg(
    '<line x1="40" y1="20" x2="40" y2="400" stroke="var(--ink)" stroke-width="4" stroke-dasharray="10 8" opacity="0.6" />'
    + txt(60, 50, "2,000 lb · 300 hp", "var(--green)") + avion_lateral("e-a1", 140, 120, s=0.75, col="var(--green)")
    + txt(60, 250, "2,000 lb · 150 hp", "var(--cyan)") + avion_lateral("e-a2", 140, 320, s=0.75, col="var(--cyan)")
    + '<g id="e-gana" opacity="0">' + txt(620, 120, "MÁS", "var(--green)", "end") + txt(620, 152, "ACELERACIÓN", "var(--green)", "end", size=22) + "</g>", 400)
escenas.append(carta(
    "ejemplo", "e", "PÁG. 4-4 · FIG. 4-5", "Ejemplo",
    {"mil": "mil-0.3", "tre": "trescientos-0.2", "cie": "ciento-0.2", "mis": "misma-0.2", "ace": "acelera-0.2"},
    [Toma("0", P44, FIG45, zmax=2.4, marcas=[("T.mil", P44.caja("2,000 lb", n=1), "amber"), ("T.mil", P44.caja("2,000 lb", n=2), "amber"),
                                             ("T.tre", P44.caja("300 hp"), "green"), ("T.cie", P44.caja("150 hp"), "cyan")])],
    notas=[("T.mil", "amber", "MISMA MASA", "Los dos pesan <b>2,000 lb</b>."),
           ("T.tre", "green", "DISTINTA FUERZA", "<b>300 hp</b> contra <b>150 hp</b>."),
           ("T.ace", "green", "RESULTADO", "El de <b>más potencia</b> acelera más.")],
    fuente=F44,
    paneles=[("e-dib", carrera, "T.mis-0.3", None)],
    extra_js=['tl.to("#e-a1", { x: 260, duration: 2.4, ease: "power2.in" }, T.mis);',
              'tl.to("#e-a2", { x: 170, duration: 2.4, ease: "power2.in" }, T.mis);',
              'tl.to("#e-gana", { opacity: 1, duration: 0.3 }, T.ace);'],
))

# 5) Acelerar es también frenar, subir, bajar y virar
casos = [("frenar", "FRENAR"), ("subir", "SUBIR"), ("bajar", "BAJAR"), ("virar", "VIRAR")]
lista = svg("".join(
    f'<g id="a-k{i}" opacity="0.25"><rect x="40" y="{30 + i * 92}" width="560" height="74" rx="14" fill="#13283d" stroke="var(--amber)" stroke-width="3" />'
    + txt(80, 78 + i * 92, f"{i + 1}", "var(--amber)") + txt(130, 78 + i * 92, nom, "var(--ink)") + "</g>"
    for i, (_, nom) in enumerate(casos)), 400)
escenas.append(carta(
    "aceleraciones", "a", "PÁG. 4-4 · ACELERACIONES", "Acelerar es…",
    {"ojo": "ojo-0.1", **{k: f"{k}-0.2" for k, _ in casos}, "con": "controlas-0.2", "emp": "empuje-0.3"},
    [Toma("0", P44, (285, 43, 525, 117), zmax=2.4, marcas=[("T.ojo", P44.caja("Speeding up, slowing down, entering"), "amber"),
                                                            ("T.con", P44.caja("controlled by attitude (both pitch and bank)"), "cyan")])],
    notas=[("T.ojo", "amber", "NO SOLO IR MÁS RÁPIDO", "Todo cambio de <b>velocidad</b> o de <b>trayectoria</b>."),
           ("T.con", "cyan", "LAS CONTROLAS TÚ", "<b>Actitud</b> (cabeceo y alabeo) + <b>empuje</b>.")],
    fuente=F44,
    paneles=[("a-dib", lista, "T.frenar-0.6", "T.con-0.3")],
    extra_js=['tl.set("#a-dib", { opacity: 0 }, 0);'] + [f'tl.to("#a-k{i}", {{ opacity: 1, duration: 0.25 }}, T.{k});' for i, (k, _) in enumerate(casos)],
))

# 6) Tercera ley: reacción (texto 4-4 y Fig. 4-6)
ala = svg(
    flujo("r-fl", ["M620 80 C430 80 320 100 200 170 C130 210 60 240 10 260", "M620 140 C440 140 330 160 220 220 C150 260 70 290 10 310"], op=0.6)
    + '<path transform="translate(340 150)" d="M130 0 C125 -42 40 -48 -130 0 C-40 14 110 26 130 0 Z" fill="var(--ink)" />'
    + f'<g id="r-ab">{flecha("r-A", 200, 250, 130, 360, "var(--coral)", 10)}' + txt(30, 400, "AIRE HACIA ABAJO", "var(--coral)") + "</g>"
    + f'<g id="r-ar">{flecha("r-L", 360, 130, 360, 20, "var(--green)", 10)}' + txt(380, 50, "ALA HACIA ARRIBA", "var(--green)") + "</g>", 420)
escenas.append(carta(
    "reaccion", "r", "PÁG. 4-4 · 3.ª LEY", "Reacción",
    {"ini": "tercera-0.1", "opu": "opuesta-0.4", "hel": "hélice-0.3", "ade": "adelante-0.4", "sus": "sustentación-0.2",
     "aba": "abajo-0.3", "arr": "arriba-0.3"},
    [Toma("0", P44, (285, 345, 525, 420), zmax=2.4, marcas=[("T.ini", P44.caja("for every action there is an equal and"), "cyan")]),
     Toma("T.hel-0.6", P45, FIG46, zmax=2.4, marcas=[("T.hel", P45.caja("Action", n=1), "coral"), ("T.ade", P45.caja("Reaction", n=1), "green")])],
    notas=[("T.ini", "cyan", "3.ª LEY · REACCIÓN", "A toda acción, una reacción <b>igual y opuesta</b>."),
           ("T.hel", "coral", "MOTOR O HÉLICE", "Empujan el aire atrás: el avión va <b>adelante</b>."),
           ("T.sus", "green", "PARTE DE LA SUSTENTACIÓN", "El ala desvía el aire <b>abajo</b>; el aire la empuja <b>arriba</b>.")],
    fuente=F45,
    paneles=[("r-dib", ala, "T.sus", None)],
    extra_js=[corre("r-fl", "T.sus", 6), ver("#r-ab", "T.aba"), ver("#r-ar", "T.arr")],
))

# 7) Repaso
leyes = [("INERCIA", "var(--cyan)", "inercia"), ("MOMENTO · F = m · a", "var(--amber)", "momento"), ("REACCIÓN", "var(--green)", "reacción")]
rep = (f'<rect x="0" y="0" width="640" height="340" fill="{BG}" />' + "".join(
    f'<g id="k-l{i}" opacity="0"><rect x="30" y="{30 + i * 100}" width="580" height="80" rx="14" fill="#13283d" stroke="{c}" stroke-width="4" />'
    + txt(70, 82 + i * 100, f"{i + 1}", c) + txt(120, 82 + i * 100, n, "var(--ink)") + "</g>" for i, (n, c, _) in enumerate(leyes)))
escenas.append(contenido(
    "repaso", "k", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", **{f"l{i}": f"{a}-0.2" for i, (_, _, a) in enumerate(leyes)}, "vue": "vuelan-0.2"},
    [{"kind": "panel", "svg": rep}],
    [("TRES LEYES", "amber", "Vuelan contigo en <b>cada maniobra</b>.", "T.vue")],
    steps=[("show", f"#k-l{i}", f"T.l{i}") for i in range(len(leyes))],
))

# 8) Cierre: próximo episodio, la atmósfera
capas = "".join(f'<rect x="20" y="{10 + i * 30}" width="600" height="28" fill="{c}" opacity="0.8" />' for i, c in enumerate(("#1b2a5a", "#23407a", "#2f5a9c", "#4a7fc0")))
escenas.append(cierre("52", "La atmósfera y la atmósfera estándar",
    f'        {capas}\n        {txt(320, 80, "ATMÓSFERA · ISA", "var(--ink)", "middle")}', "atmósfera-0.1"))

montar(EP, "51", "Aerodinámica", escenas)
print("EP51 escenas:", [e[0] for e in escenas])
