"""Genera las escenas del EP48 con tools/escena.py, tools/carta.py y tools/instrumentos.py.
Ejecutar desde la raíz: python episodios/EP48-factores-aerodinamicos-ala/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M

EP = "episodios/EP48-factores-aerodinamicos-ala"
PDF = "../curso-vuelo-instrumentos.pdf"
F41 = "FAA-H-8083-15B · pág. 4-1"
F42 = "FAA-H-8083-15B · pág. 4-2"

P41 = Pagina(EP, "pag4-1", PDF, 77)
P42 = Pagina(EP, "pag4-2", PDF, 78)
PORTADA = (56, 135, 330, 480)
INTRO = (66, 262, 318, 466)
REPASO = (30, 286, 282, 412)
FIG41 = (70, 512, 520, 694)
FIG42 = (280, 45, 530, 240)
FIG41A = (66, 540, 300, 694)
FIG41B = (290, 540, 524, 694)
FIG41C = (250, 512, 490, 670)

PERFIL = "M80 220 C100 150 300 140 560 230 C380 240 130 260 80 220 Z"


def ala(p):
    """Perfil alar 640×420 construido por capas: #p-le/#p-te bordes, #p-ch cuerda, #p-len longitud,
    #p-cm curvatura media, #p-mx curvatura máxima."""
    return f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#0b1a2a" />
          <text x="20" y="44" {M} font-size="28" fill="var(--ink-dim)">PERFIL ALAR (CORTE DEL ALA)</text>
          <path id="{p}-af" d="{PERFIL}" fill="#3b4652" stroke="var(--ink)" stroke-width="4" />
          <g id="{p}-le"><circle cx="80" cy="220" r="10" fill="var(--amber)" />
            <text x="20" y="300" {M} font-size="28" fill="var(--amber)">BORDE DE</text>
            <text x="20" y="334" {M} font-size="28" fill="var(--amber)">ATAQUE</text></g>
          <g id="{p}-te"><circle cx="560" cy="230" r="10" fill="var(--amber)" />
            <text x="620" y="300" text-anchor="end" {M} font-size="28" fill="var(--amber)">BORDE DE</text>
            <text x="620" y="334" text-anchor="end" {M} font-size="28" fill="var(--amber)">SALIDA</text></g>
          <g id="{p}-ch"><line x1="80" y1="220" x2="560" y2="230" stroke="var(--cyan)" stroke-width="4" />
            <text x="320" y="300" text-anchor="middle" {M} font-size="28" fill="var(--cyan)">CUERDA</text></g>
          <g id="{p}-len"><line x1="80" y1="360" x2="560" y2="360" stroke="var(--cyan)" stroke-width="3" />
            <path d="M80 360 l16 -9 v18 Z M560 360 l-16 -9 v18 Z" fill="var(--cyan)" />
            <text x="320" y="400" text-anchor="middle" {M} font-size="28" fill="var(--cyan)">LONGITUD = CUERDA</text></g>
          <g id="{p}-cm"><path d="M80 220 C130 190 320 180 560 230" fill="none" stroke="var(--green)" stroke-width="4" stroke-dasharray="12 8" />
            <text x="320" y="120" text-anchor="middle" {M} font-size="28" fill="var(--green)">CURVATURA MEDIA</text></g>
          <g id="{p}-mx"><line x1="202" y1="196" x2="202" y2="223" stroke="var(--red)" stroke-width="5" />
            <circle cx="202" cy="196" r="6" fill="var(--red)" />
            <text x="202" y="380" text-anchor="middle" {M} font-size="28" fill="var(--red)">CURVATURA MÁXIMA</text>
            <line x1="202" y1="228" x2="202" y2="352" stroke="var(--red)" stroke-width="2" stroke-dasharray="4 6" /></g>
        </svg>"""


AOA = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#0b1a2a" />
          <g id="n-vr">{''.join(f'<line x1="10" y1="{y}" x2="70" y2="{y}" stroke="var(--cyan)" stroke-width="3" /><path d="M70 {y} l-12 -7 v14 Z" fill="var(--cyan)" />' for y in (150, 230, 310))}
            <text x="14" y="110" {M} font-size="28" fill="var(--cyan)">VIENTO RELATIVO →</text>
            <line x1="100" y1="230" x2="620" y2="230" stroke="var(--cyan)" stroke-width="3" stroke-dasharray="10 8" /></g>
          <g id="n-tr"><line x1="620" y1="405" x2="300" y2="405" stroke="var(--magenta)" stroke-width="4" />
            <path d="M300 405 l14 -8 v16 Z" fill="var(--magenta)" />
            <text x="300" y="388" {M} font-size="28" fill="var(--magenta)">← TRAYECTORIA</text></g>
          <g id="n-af"><path d="M100 230 C120 170 300 160 500 230 C340 245 140 260 100 230 Z" fill="#3b4652" stroke="var(--ink)" stroke-width="4" />
            <line x1="100" y1="230" x2="600" y2="230" stroke="var(--ink)" stroke-width="3" />
            <text x="330" y="282" text-anchor="middle" {M} font-size="28" fill="var(--ink)">CUERDA</text></g>
          <g id="n-arc"><path d="M580 230 A480 480 0 0 1 572.7 313.4" fill="none" stroke="var(--amber)" stroke-width="6" />
            <text x="630" y="214" text-anchor="end" {M} font-size="32" font-weight="700" fill="var(--amber)">AOA</text></g>
        </svg>"""


def fila(id_, y, col, n, txt):
    return (f'<g id="{id_}"><rect x="20" y="{y}" width="600" height="88" rx="12" fill="var(--ground)" stroke="{col}" stroke-width="3" />'
            f'<circle cx="66" cy="{y + 44}" r="26" fill="{col}" />'
            f'<text x="66" y="{y + 55}" text-anchor="middle" {M} font-size="30" fill="var(--ground)">{n}</text>'
            f'<text x="110" y="{y + 54}" {M} font-size="28" fill="var(--ink)">{txt}</text></g>')


escenas = []

# 0) Gancho
escenas.append(gancho(
    "48", "Factores aerodinámicos", "Empieza el capítulo 4",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          {''.join(f'<path d="M0 {y} C200 {y} 260 {y - 40} 640 {y - 20}" fill="none" stroke="var(--cyan)" stroke-width="3" opacity="0.6" />' for y in (90, 150, 290))}
          <g id="g-af"><path d="{PERFIL}" fill="#3b4652" stroke="var(--ink)" stroke-width="4" /></g>
          <text x="20" y="44" {M} font-size="28" fill="var(--amber)">¿CÓMO VUELA EL ALA?</text>""",
    "Cap. 4 · Aerodynamic Factors · págs. 4-1 y 4-2",
    {"ep": "episodio-0.05", "sub": "empezamos-0.1", "fac": "factores-0.1"},
    steps=[("pulse", "#g-af", "T.fac", "320 220")],
    cap=4,
))

# 1) Introducción: los tres factores
escenas.append(carta(
    "introduccion", "i", "PÁG. 4-1 · INTRODUCTION", "Tres factores",
    {"ini": "manual-0.1", "atm": "atmósfera-0.1", "pre": "predecir-0.1", "apr": "aproximaciones-0.1", "esp": "esperas-0.1",
     "vel": "velocidad-0.1"},
    [Toma("0", P41, PORTADA, marcas=[("T.ini", P41.caja("Aerodynamic"))]),
     Toma("T.atm-0.6", P41, INTRO, marcas=[("T.atm", P41.caja("atmosphere, aerodynamics, and aircraft icing.")),
                                           ("T.pre", P41.caja("of aircraft response to control inputs, especially with regard"), "cyan"),
                                           ("T.apr", P41.caja("to instrument approaches, while holding, and when operating"), "green"),
                                           ("T.vel", P41.caja("at reduced airspeed in instrument meteorological conditions"), "green")])],
    notas=[("T.atm", "amber", "3 FACTORES", "Atmósfera, aerodinámica y <b>hielo</b>."),
           ("T.pre", "cyan", "PREDECIR LA RESPUESTA", "Sobre todo en <b>aproximaciones</b>, <b>esperas</b> y a <b>baja velocidad</b> en IMC.")],
    fuente=F41,
))

# 2) VFR frente a IFR y la base del capítulo
escenas.append(carta(
    "ifr", "f", "PÁGS. 4-1 Y 4-2", "Solo instrumentos",
    {"ini": "visual-0.1", "con": "controla-0.1", "bas": "base-0.1", "new": "newton-0.1", "ala": "ala-0.1"},
    [Toma("0", P41, INTRO, marcas=[("T.ini", P41.caja("visual flight rules (VFR), they must be even more thoroughly")),
                                   ("T.con", P41.caja("rules (IFR). Instrument pilots rely strictly on instrument"), "green")]),
     Toma("T.bas-0.6", P42, REPASO, marcas=[("T.bas", P42.caja("basis for this understanding is found in the four forces acting")),
                                            ("T.new", P42.caja("Newton’s Three Laws of Motion"), "cyan")])],
    notas=[("T.ini", "green", "VFR → IFR", "El piloto IFR controla el avión <b>solo con los instrumentos</b>."),
           ("T.bas", "amber", "LA BASE", "<b>Cuatro fuerzas</b> y <b>tres leyes de Newton</b>.")],
    fuente="FAA-H-8083-15B · págs. 4-1 y 4-2",
))

# 3) El perfil alar: bordes y cuerda (Fig. 4-1)
escenas.append(carta(
    "perfil", "p", "FIG. 4-1 · THE AIRFOIL", "El perfil alar",
    {"ini": "corte-0.1", "per": "perfil-0.1", "ata": "ataque-0.1", "sal": "salida-0.1", "rec": "recta-0.1", "lon": "longitud-0.1"},
    [Toma("0", P42, FIG41, marcas=[("T.per", P42.caja("Figure 4-1. The airfoil."))]),
     Toma("T.ata-0.5", P42, FIG41A, zmax=2.6, marcas=[("T.ata", P42.caja("Leading edge"))]),
     Toma("T.sal-0.4", P42, FIG41B, zmax=2.6, directo=True, marcas=[("T.sal", P42.caja("Trailing edge"))]),
     Toma("T.rec-0.4", P42, FIG41A, zmax=2.6, directo=True, marcas=[("T.rec", P42.caja("Mean chord line"), "cyan")])],
    notas=[("T.ata", "amber", "BORDES", "<b>Ataque</b> adelante, <b>salida</b> atrás."),
           ("T.rec", "cyan", "CUERDA", "La <b>línea recta</b> que une los dos bordes.")],
    fuente="FAA-H-8083-15B · Fig. 4-1",
    paneles=[("p-dib", ala("p"), "T.rec+0.6", None)],
    extra_js=['tl.set(["#p-cm", "#p-mx", "#p-len"], { opacity: 0 }, 0);',
              'tl.from("#p-ch line", { attr: { x2: 80, y2: 220 }, duration: 0.8 }, T.rec+0.8);',
              'tl.to("#p-len", { opacity: 1, duration: 0.4 }, T.lon);'],
))

# 4) Curvatura media y máxima
escenas.append(carta(
    "curvatura", "u", "PÁG. 4-2 · THE WING", "Curvatura",
    {"ini": "curvatura-0.1", "arr": "arriba-0.1", "aba": "abajo-0.1", "jun": "junta-0.1", "cua": "cualidades-0.1",
     "max": "máxima-0.1", "com": "comparar-0.1"},
    [Toma("0", P42, FIG41C, zmax=2.6, marcas=[("T.ini", P42.caja("Mean camber line")), ("T.arr", P42.caja("Upper camber")),
                                   ("T.aba", P42.caja("Lower camber"))])],
    notas=[("T.ini", "green", "CURVATURA MEDIA", "A <b>mitad de camino</b> entre la superficie de arriba y la de abajo."),
           ("T.max", "red", "CURVATURA MÁXIMA", "Cuánto se separa de la cuerda y dónde: <b>compara perfiles</b>.")],
    fuente=F42,
    paneles=[("u-dib", ala("u"), "T.aba+0.8", None)],
    extra_js=['tl.set(["#u-cm", "#u-mx", "#u-len"], { opacity: 0 }, 0);',
              'tl.to("#u-cm", { opacity: 1, duration: 0.5 }, T.jun);',
              'tl.fromTo(["#u-le circle", "#u-te circle"], { scale: 1 }, { scale: 1.8, transformOrigin: "50% 50%", duration: 0.3, yoyo: true, repeat: 1 }, T.jun+0.6);',
              'tl.to("#u-mx", { opacity: 1, duration: 0.5 }, T.max);'],
))

# 5) Viento relativo, trayectoria y ángulo de ataque (Fig. 4-2)
escenas.append(carta(
    "angulo", "n", "FIG. 4-2 · ANGLE OF ATTACK", "Ángulo de ataque",
    {"ini": "viento-0.1", "tra": "trayectoria-0.1", "ata": "ataque-0.1", "agu": "agudo-0.1", "rec": "recuérdalo-0.1"},
    [Toma("0", P42, FIG42, zmax=2, marcas=[("T.ini", P42.caja("Relative wind")), ("T.ata", P42.caja("Chord line"))])],
    notas=[("T.ini", "cyan", "VIENTO RELATIVO", "Dirección del aire <b>respecto al perfil</b>."),
           ("T.ata", "amber", "ÁNGULO DE ATAQUE (AOA)", "Ángulo agudo entre el <b>viento relativo</b> y la <b>cuerda</b>.")],
    fuente="FAA-H-8083-15B · Fig. 4-2",
    paneles=[("n-dib", AOA, "T.ata+0.6", None)],
    extra_js=['tl.set(["#n-arc"], { opacity: 0 }, 0);',
              'tl.from("#n-tr", { opacity: 0, duration: 0.4 }, T.ata+0.8);',
              'tl.fromTo("#n-af", { rotation: 0 }, { rotation: 10, svgOrigin: "100 230", duration: 1.0, ease: "power2.inOut", immediateRender: false }, T.agu-0.3);',
              'tl.to("#n-arc", { opacity: 1, duration: 0.4 }, T.agu+0.7);',
              'tl.fromTo("#n-arc", { scale: 1 }, { scale: 1.2, svgOrigin: "576 270", duration: 0.3, yoyo: true, repeat: 1 }, T.rec);'],
))

# 6) Tres temas avanzados del capítulo 4 (episodio inicial de capítulo)
escenas.append(contenido(
    "avanzado", "a", "PROGRAMA COMPLETO", "3 temas avanzados",
    {"ini": "programa-0.1", "t1": "espera-0.1", "t2": "cabeceo-0.1", "t3": "hielo-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          {fila("a-f1", 20, "var(--cyan)", "1", "Esperas: velocidad y control")}
          {fila("a-f2", 126, "var(--magenta)", "2", "Cabeceo/potencia en el ILS")}
          {fila("a-f3", 232, "var(--red)", "3", "Hielo inesperado en IFR")}"""}],
    [("VUELO POR INSTRUMENTOS AVANZADOS", "amber", "Tres temas del <b>capítulo 4</b> a fondo.", "T.ini")],
    ocultos=["#a-f1", "#a-f2", "#a-f3"],
    steps=[("show", "#a-f1", "T.t1"), ("show", "#a-f2", "T.t2"), ("show", "#a-f3", "T.t3")],
))

escenas.append(cierre("49", "Las cuatro fuerzas",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--cyan)" stroke-width="4" />
        <path d="M80 70 L200 70 M140 40 L140 100" stroke="var(--ink)" stroke-width="6" />
        <line x1="140" y1="60" x2="140" y2="22" stroke="var(--green)" stroke-width="5" />
        <line x1="140" y1="80" x2="140" y2="118" stroke="var(--red)" stroke-width="5" />
        <line x1="210" y1="70" x2="250" y2="70" stroke="var(--cyan)" stroke-width="5" />
        <line x1="70" y1="70" x2="34" y2="70" stroke="var(--amber)" stroke-width="5" />
        <text x="290" y="82" {M} font-size="28" fill="var(--cyan)">4 FUERZAS</text>""", "fuerzas-0.1"))

montar(EP, "48", "Aerodinámica", escenas)
print("EP48 escenas:", [e[0] for e in escenas])
