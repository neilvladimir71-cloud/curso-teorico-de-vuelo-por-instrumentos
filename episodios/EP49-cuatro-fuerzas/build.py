"""Genera las escenas del EP49 con tools/escena.py, tools/carta.py y tools/instrumentos.py.
Ejecutar desde la raíz: python episodios/EP49-cuatro-fuerzas/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M, avion_lateral, avion_atras

EP = "episodios/EP49-cuatro-fuerzas"
PDF = "../curso-vuelo-instrumentos.pdf"
F43 = "FAA-H-8083-15B · pág. 4-3"

P42 = Pagina(EP, "pag4-2", PDF, 78)
P43 = Pagina(EP, "pag4-3", PDF, 79)
FIG = (120, 40, 520, 302)
LIFT = (280, 338, 530, 490)
PESO = (66, 312, 318, 398)
EMPU = (66, 402, 318, 462)
RESI = (66, 466, 318, 528)


def flecha(id_, x1, y1, x2, y2, col, lab, lx, ly, anchor="middle"):
    """Flecha de fuerza #id_ (de x1,y1 a x2,y2) con rótulo."""
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    hx1, hy1 = x2 - 20 * math.cos(a) + 11 * math.sin(a), y2 - 20 * math.sin(a) - 11 * math.cos(a)
    hx2, hy2 = x2 - 20 * math.cos(a) - 11 * math.sin(a), y2 - 20 * math.sin(a) + 11 * math.cos(a)
    return (f'<g id="{id_}"><g id="{id_}-v"><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="8" />'
            f'<path d="M{x2} {y2} L{hx1:.1f} {hy1:.1f} L{hx2:.1f} {hy2:.1f} Z" fill="{col}" /></g>'
            f'<text x="{lx}" y="{ly}" text-anchor="{anchor}" {M} font-size="28" font-weight="700" fill="{col}">{lab}</text></g>')


def fuerzas(p, h=420):
    """Avión de perfil con las 4 fuerzas (#p-L, #p-W, #p-T, #p-D), CP (#p-cp) y CG (#p-cg). Avión en #p-av."""
    cy = h // 2
    return f"""<svg viewBox="0 0 640 {h}" width="640" height="{h}">
          <rect x="0" y="0" width="640" height="{h}" fill="#0b1a2a" />
          <g id="{p}-todo">
          {avion_lateral(f"{p}-av", 320, cy, s=1.1)}
          {flecha(f"{p}-L", 345, cy - 8, 345, cy - 150 * h // 420, "var(--green)", "SUSTENTACIÓN", 455, cy - 120 * h // 420)}
          {flecha(f"{p}-W", 312, cy + 10, 312, cy + 150 * h // 420, "var(--red)", "PESO", 380, cy + 140 * h // 420)}
          {flecha(f"{p}-T", 460, cy, 610, cy, "var(--cyan)", "EMPUJE", 560, cy - 24)}
          {flecha(f"{p}-D", 175, cy, 30, cy, "var(--amber)", "RESISTENCIA", 20, cy + 50, "start")}
          <g id="{p}-cp"><circle cx="345" cy="{cy}" r="8" fill="var(--green)" stroke="var(--ground)" stroke-width="3" /></g>
          <g id="{p}-cg"><circle cx="312" cy="{cy}" r="8" fill="var(--red)" stroke="var(--ground)" stroke-width="3" /></g>
          </g>
        </svg>"""


def crece(sel, t, origen):
    return f'tl.from("{sel}", {{ scale: 0, svgOrigin: "{origen}", duration: 0.6, ease: "back.out(1.6)" }}, {t});'


def nota_svg(i, txt, col, y=40):
    return f'<text id="{i}" x="20" y="{y}" {M} font-size="28" fill="{col}">{txt}</text>'


escenas = []

# 0) Gancho
escenas.append(gancho(
    "49", "Las cuatro fuerzas", "Y los tres ejes",
    fuerzas("g", 340).replace('<svg viewBox="0 0 640 340" width="640" height="340">', "").replace("</svg>", ""),
    "Cap. 4 · The Four Forces · págs. 4-2 y 4-3",
    {"ep": "episodio-0.05", "sub": "fuerzas-0.1", "eje": "ejes-0.1"},
    steps=[("pulse", "#g-todo", "T.sub", "320 170")],
    cap=4,
))

# 1) Las cuatro fuerzas en la Fig. 4-3
escenas.append(carta(
    "fuerzas", "f", "FIG. 4-3 · FOUR FORCES", "Cuatro fuerzas",
    {"ini": "cuatro-0.1", "sus": "sustentación-0.1", "pes": "peso-0.1", "emp": "empuje-0.1", "res": "resistencia-0.1",
     "fig": "figura-0.1", "eje": "ejes-0.1"},
    [Toma("0", P43, FIG, marcas=[("T.sus", P43.caja("Lift"), "green"), ("T.pes", P43.caja("Weight", n=1), "red"),
                                 ("T.emp", P43.caja("Thrust", n=1), "cyan"), ("T.res", P43.caja("Drag", n=1)),
                                 ("T.fig", P43.caja("Figure 4-3. The four forces and three axes of rotation."))])],
    notas=[("T.ini", "amber", "4 FUERZAS BÁSICAS", "Sustentación, peso, empuje y resistencia."),
           ("T.eje", "cyan", "Y 3 EJES DE ROTACIÓN", "Los verás al final del episodio.")],
    fuente="FAA-H-8083-15B · Fig. 4-3",
))

# 2) Sustentación
escenas.append(carta(
    "sustentacion", "s", "PÁG. 4-2 · LIFT", "Sustentación",
    {"ini": "sustentación-0.1", "per": "perpendicular-0.1", "cen": "centro-0.1", "tam": "tamaño-0.1", "vel": "velocidad-0.1",
     "den": "densidad-0.1", "for": "forma-0.1", "ata": "ataque-0.1", "rec": "recto-0.1"},
    [Toma("0", P42, LIFT, marcas=[("T.ini", P42.caja("Lift is a component of the total aerodynamic force on an")),
                                  ("T.per", P42.caja("acts perpendicular to the relative wind"), "green"),
                                  ("T.cen", P42.caja("center of pressure (CP), which is called the center of lift"), "cyan"),
                                  ("T.vel", P42.caja("speed, air density, shape and size of the airfoil, and AOA.")),
                                  ("T.rec", P42.caja("During straight-and-level flight, lift and weight are equal."), "green")])],
    notas=[("T.per", "green", "PERPENDICULAR", "Al <b>viento relativo</b>, desde el <b>centro de presión (CP)</b>."),
           ("T.tam", "amber", "DEPENDE DE", "<b>Velocidad</b>, <b>densidad</b>, <b>forma y tamaño</b> del perfil y <b>AOA</b>."),
           ("T.rec", "green", "VUELO RECTO Y NIVELADO", "<b>Sustentación = peso</b>.")],
    fuente="FAA-H-8083-15B · pág. 4-2",
    paneles=[("s-dib", fuerzas("s"), "T.tam-0.2", None)],
    extra_js=['tl.set(["#s-W", "#s-T", "#s-D", "#s-cg"], { opacity: 0 }, 0);',
              'tl.from("#s-L-v line", { attr: { y2: 202 }, duration: 0.6 }, T.tam);',
              'tl.from("#s-L-v path", { y: 140, duration: 0.6 }, T.tam);',
              'tl.to("#s-L-v line", { attr: { y2: 30 }, duration: 0.4 }, T.den);', 'tl.to("#s-L-v path", { y: -30, duration: 0.4 }, T.den);',
              'tl.to("#s-L-v line", { attr: { y2: 60 }, duration: 0.4 }, T.ata);', 'tl.to("#s-L-v path", { y: 0, duration: 0.4 }, T.ata);',
              'tl.to("#s-W", { opacity: 1, duration: 0.4 }, T.rec);'],
))

# 3) Peso
escenas.append(carta(
    "peso", "w", "PÁG. 4-3 · WEIGHT", "Peso",
    {"ini": "peso-0.1", "gra": "gravedad-0.1", "cen": "centro-0.1", "lej": "lejos-0.1", "con": "confundas-0.1",
     "des": "desciende-0.1", "may": "mayor-0.1"},
    [Toma("0", P43, PESO, zmax=2.0, marcas=[("T.gra", P43.caja("Weight is the force exerted by an aircraft from the pull of")),
                                            ("T.cen", P43.caja("center of gravity (CG)"), "red"),
                                            ("T.lej", P43.caja("center of lift, which can be significantly different from the"), "green"),
                                            ("T.des", P43.caja("weight is greater than lift."), "red")])],
    notas=[("T.cen", "red", "CENTRO DE GRAVEDAD (CG)", "El peso actúa <b>hacia abajo</b> desde el CG."),
           ("T.des", "red", "AL DESCENDER", "<b>Peso &gt; sustentación</b>.")],
    fuente=F43,
    paneles=[("w-dib", fuerzas("w"), "T.lej+0.2", None)],
    extra_js=['tl.set(["#w-T", "#w-D"], { opacity: 0 }, 0);',
              'tl.fromTo(["#w-cp circle", "#w-cg circle"], { scale: 1 }, { scale: 2, transformOrigin: "50% 50%", duration: 0.3, yoyo: true, repeat: 1 }, T.con);',
              'tl.to("#w-L-v line", { attr: { y2: 120 }, duration: 0.6 }, T.des);', 'tl.to("#w-L-v path", { y: 60, duration: 0.6 }, T.des);',
              'tl.to("#w-W-v line", { attr: { y2: 385 }, duration: 0.6 }, T.des);', 'tl.to("#w-W-v path", { y: 25, duration: 0.6 }, T.des);',
              'tl.to("#w-todo", { y: 50, duration: 2.4, ease: "none" }, T.des+0.3);'],
))

# 4) Empuje
escenas.append(carta(
    "empuje", "e", "PÁG. 4-3 · THRUST", "Empuje",
    {"ini": "empuje-0.1", "mot": "motor-0.1", "rot": "rotor-0.1", "opo": "opone-0.1", "par": "paralelo-0.1"},
    [Toma("0", P43, EMPU, zmax=2.4, marcas=[("T.ini", P43.caja("Thrust is the forward force produced by the powerplant/")),
                                            ("T.rot", P43.caja("propeller or rotor."), "cyan"),
                                            ("T.opo", P43.caja("It opposes or overcomes the force of drag.")),
                                            ("T.par", P43.caja("parallel to the longitudinal axis."), "green")])],
    notas=[("T.mot", "cyan", "HÉLICE O ROTOR", "Fuerza <b>hacia adelante</b> que vence a la resistencia."),
           ("T.par", "green", "REGLA GENERAL", "<b>Paralelo al eje longitudinal</b>.")],
    fuente=F43,
    paneles=[("e-dib", fuerzas("e"), "T.opo+0.2", None)],
    extra_js=['tl.set(["#e-L", "#e-W", "#e-cp", "#e-cg"], { opacity: 0 }, 0);',
              crece("#e-T", "T.opo+0.4", "460 210"), crece("#e-D", "T.opo+0.8", "175 210"),
              'tl.from("#e-ax", { opacity: 0, duration: 0.4 }, T.par);'],
))
escenas[-1] = (escenas[-1][0], escenas[-1][1].replace(
    '<g id="e-todo">',
    '<g id="e-ax"><line x1="10" y1="210" x2="630" y2="210" stroke="var(--green)" stroke-width="3" stroke-dasharray="10 8" />'
    '<text x="630" y="300" text-anchor="end" font-family="var(--font-mono)" font-size="28" fill="var(--green)">EJE LONGITUDINAL</text></g>\n'
    '          <g id="e-todo">'))

# 5) Resistencia
escenas.append(carta(
    "resistencia", "r", "PÁG. 4-3 · DRAG", "Resistencia",
    {"ini": "resistencia-0.1", "par": "paralela-0.1", "sum": "suma-0.1", "ind": "inducida-0.1", "pas": "parásita-0.1",
     "pro": "próximo-0.1"},
    [Toma("0", P43, RESI, zmax=2.4, marcas=[("T.ini", P43.caja("Drag is the net aerodynamic force parallel to the relative")),
                                            ("T.ind", P43.caja("induced", n=1), "cyan"),
                                            ("T.pas", P43.caja("drag and parasite drag."), "magenta")])],
    notas=[("T.par", "amber", "PARALELA AL VIENTO RELATIVO", "Fuerza aerodinámica <b>neta</b> hacia atrás."),
           ("T.sum", "cyan", "DOS PARTES", "<b>Inducida</b> + <b>parásita</b>: en el próximo episodio.")],
    fuente=F43,
    paneles=[("r-dib", fuerzas("r"), "T.par+0.6", None)],
    extra_js=['tl.set(["#r-L", "#r-W", "#r-T", "#r-cp", "#r-cg"], { opacity: 0 }, 0);',
              crece("#r-D", "T.par+0.8", "175 210")],
))

# 6) Los tres ejes con sus mandos
VMIN = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#0b1a2a" />
          <g id="x-r"><text x="20" y="40" {M} font-size="28" fill="var(--cyan)">ALABEO · ALERONES</text>
            <text x="20" y="72" {M} font-size="28" fill="var(--ink-dim)">EJE LONGITUDINAL</text>
            <g id="x-ra">{avion_atras("x-rb", 500, 70, s=0.55)}</g></g>
          <g id="x-p"><text x="20" y="170" {M} font-size="28" fill="var(--green)">CABECEO · ELEVADOR</text>
            <text x="20" y="202" {M} font-size="28" fill="var(--ink-dim)">EJE LATERAL</text>
            <g id="x-pa">{avion_lateral("x-pb", 520, 200, s=0.55)}</g></g>
          <g id="x-y"><text x="20" y="300" {M} font-size="28" fill="var(--amber)">GUIÑADA · TIMÓN</text>
            <text x="20" y="332" {M} font-size="28" fill="var(--ink-dim)">EJE VERTICAL</text>
            <g id="x-ya"><path d="M520 300 L528 318 L590 330 L590 340 L528 336 L524 372 L540 382 L540 388 L520 384 L500 388 L500 382 L516 372 L512 336 L450 340 L450 330 L512 318 Z" fill="var(--ink)" /></g></g>
        </svg>"""
escenas.append(carta(
    "ejes", "x", "FIG. 4-3 · THREE AXES", "Los tres ejes",
    {"ini": "ejes-0.1", "ale": "alerones-0.1", "lon": "longitudinal-0.1", "ele": "elevador-0.1", "lat": "lateral-0.1",
     "tim": "timón-0.1", "ver": "vertical-0.1"},
    [Toma("0", P43, FIG, marcas=[("T.ale", P43.caja("Roll")), ("T.ale+0.3", P43.caja("Right aileron")),
                                 ("T.ele", P43.caja("Pitch"), "green"), ("T.ele+0.3", P43.caja("Elevator"), "green"),
                                 ("T.tim", P43.caja("Yaw", n=1), "red"), ("T.tim+0.3", P43.caja("Rudder"), "red")])],
    notas=[("T.ini", "cyan", "3 EJES Y 3 MANDOS", "Alerones, elevador y timón de dirección.")],
    fuente="FAA-H-8083-15B · Fig. 4-3",
    paneles=[("x-dib", VMIN, "T.lon+0.3", None)],
    extra_js=['tl.set(["#x-p", "#x-y"], { opacity: 0.25 }, 0);',
              'tl.fromTo("#x-ra", { rotation: -20 }, { rotation: 20, svgOrigin: "500 70", duration: 0.8, yoyo: true, repeat: 1, immediateRender: false }, T.lon+0.5);',
              'tl.to("#x-r", { opacity: 0.25, duration: 0.3 }, T.ele);', 'tl.to("#x-p", { opacity: 1, duration: 0.3 }, T.ele);',
              'tl.fromTo("#x-pa", { rotation: -15 }, { rotation: 15, svgOrigin: "520 200", duration: 0.8, yoyo: true, repeat: 1, immediateRender: false }, T.lat);',
              'tl.to("#x-p", { opacity: 0.25, duration: 0.3 }, T.tim);', 'tl.to("#x-y", { opacity: 1, duration: 0.3 }, T.tim);',
              'tl.fromTo("#x-ya", { rotation: -20 }, { rotation: 20, svgOrigin: "520 340", duration: 0.8, yoyo: true, repeat: 1, immediateRender: false }, T.ver);',
              'tl.to(["#x-r", "#x-p"], { opacity: 1, duration: 0.4 }, T.ver+2.0);'],
))

# 7) Repaso
escenas.append(contenido(
    "repaso", "k", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "pes": "peso-0.1", "emp": "empuje-0.1", "res": "resistencia-0.1", "rec": "recto-0.1",
     "may": "mayor-0.1"},
    [{"kind": "panel", "svg": fuerzas("k", 340).replace('<svg viewBox="0 0 640 340" width="640" height="340">', "").replace("</svg>", "")}],
    [("EN EQUILIBRIO", "green", "Recto y nivelado: <b>sustentación = peso</b>. Al descender: <b>peso mayor</b>.", "T.rec")],
    ocultos=["#k-L", "#k-W", "#k-T", "#k-D"],
    steps=[("show", "#k-L", "T.ini"), ("show", "#k-W", "T.pes"), ("show", "#k-T", "T.emp"), ("show", "#k-D", "T.res")],
))

escenas.append(cierre("50", "Resistencia inducida y parásita",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--amber)" stroke-width="4" />
        {flecha("c-dd", 250, 70, 60, 70, "var(--amber)", "", 0, 0)}
        <text x="290" y="82" {M} font-size="28" fill="var(--amber)">INDUCIDA · PARÁSITA</text>""", "resistencia-0.1"))

montar(EP, "49", "Aerodinámica", escenas)
print("EP49 escenas:", [e[0] for e in escenas])
