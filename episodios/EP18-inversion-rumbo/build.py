"""Genera las escenas del EP18 con tools/escena.py y tools/carta.py. Ejecutar desde la raíz: python episodios/EP18-inversion-rumbo/build.py"""
import sys
sys.path.insert(0, "tools")
from escena import gancho, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP18-inversion-rumbo"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'
W = 'stroke="#e9eef2" stroke-width="6" fill="none"'
A = 'stroke="var(--amber)" stroke-width="6" fill="none"'

# Las tres formas (esquema): viraje 45°/180°, espera en lugar de PT, lágrima. Curso de entrada hacia arriba.
TRES = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#0b1218" />
          <g id="f-pt"><path d="M110 40 L110 330" stroke="var(--magenta)" stroke-width="6" />
            <path d="M110 120 L110 250 L170 310 A30 30 0 0 0 190 260 L120 200" {A} />
            <text x="110" y="395" text-anchor="middle" {M} font-size="28" fill="var(--amber)">45°/180°</text></g>
          <g id="f-hold"><path d="M320 40 L320 330" stroke="var(--magenta)" stroke-width="6" />
            <path d="M320 140 L320 260 A35 35 0 0 0 390 260 L390 140 A35 35 0 0 0 320 140" stroke="var(--cyan)" stroke-width="6" fill="none" />
            <text x="355" y="395" text-anchor="middle" {M} font-size="28" fill="var(--cyan)">ESPERA</text></g>
          <g id="f-gota"><path d="M530 40 L530 330" stroke="var(--magenta)" stroke-width="6" />
            <path d="M530 120 L575 290 A35 35 0 0 1 510 310 L530 230" stroke="var(--green)" stroke-width="6" fill="none" />
            <text x="540" y="395" text-anchor="middle" {M} font-size="28" fill="var(--green)">LÁGRIMA</text></g>
          <text x="20" y="34" {M} font-size="28" fill="#8aa0b0">Esquema</text>
        </svg>"""

escenas = []

escenas.append(gancho(
    "18", "Inversión de rumbo", "PT · Espera · Lágrima",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1218" />
          <path d="M60 170 L600 170" stroke="var(--magenta)" stroke-width="6" />
          <path d="M520 170 L260 170 L180 110 A35 35 0 0 0 150 170 L240 170" {A} />
          <polygon points="600,170 570,155 570,185" fill="var(--magenta)" />
          <text x="320" y="300" text-anchor="middle" {M} font-size="34" fill="var(--amber)">45° / 180°</text>""",
    "Cap. 1 · Course Reversal Elements · pág. 1-20 a 1-21",
    {"carta": "radioayuda-0.1", "ep": "episodio-0.05", "sub": "inversión-0.1"},
))

MRN = Pagina(EP, "l3", "referencias/cartas-2612/KMRN-05707l3.pdf")
ORL = Pagina(EP, "il7", "referencias/cartas-2612/KORL-00305il7.pdf")
MLS = Pagina(EP, "v4", "referencias/cartas-2612/KMLS-00259v4.pdf")
m, o, s = MRN.caja, ORL.caja, MLS.caja

MRN_PT = (88, 288, 192, 362)        # viraje de procedimiento con flecha de púas (JWLGD)
MRN_PF = (18, 415, 118, 470)        # perfil: Remain within 10 NM · 5000
ORL_PL = (25, 285, 135, 350)        # espera en ESRAQ (planta)
ORL_PF = (18, 400, 110, 472)        # perfil: One Minute Holding Pattern · 2000
MLS_PL = (90, 240, 215, 365)        # lágrima en la planta
MLS_PF = (18, 415, 140, 500)        # perfil: 215° / 035° · 5000 → 3700

# 1) Las tres formas → distancia y altitud del perfil
escenas.append(carta(
    "tres", "t", "INVERSIÓN DE RUMBO", "Tres formas",
    {"ini": "carta-0.1", "pt": "cuarenta-0.1", "esp": "espera-0.1", "gota": "lágrima-0.1", "est": "establecido-0.1",
     "dis": "distancia-0.1", "alt": "altitud-0.1"},
    [Toma("0", MRN),
     Toma("T.dis-0.6", MRN, MRN_PF, marcas=[("T.dis", m("Remain"), "cyan"), ("T.dis+0.3", m("10 NM"), "cyan"),
                                            ("T.alt", (26, 446, 50, 458))])],
    [("T.ini", "cyan", "TRES FORMAS", "Viraje <b>45°/180°</b> · espera en lugar de PT · <b>lágrima</b>."),
     ("T.est", "green", "ESTABLECIDO DE ENTRADA", "Las tres te dejan en el <b>curso de entrada</b>."),
     ("T.dis", "amber", "EN EL PERFIL", "Dentro de la <b>distancia</b> y a la <b>altitud mínima</b>.")],
    fuente="KMRN · d-TPP 2612",
    paneles=[("t-tres", TRES, None, "T.dis-1.2")],
    extra_js=['tl.fromTo(["#f-pt", "#f-hold", "#f-gota"], { opacity: 0.15 }, { opacity: 0.15, duration: 0.01 }, 0);',
              'tl.to("#f-pt", { opacity: 1, duration: 0.35 }, T.pt);',
              'tl.to("#f-hold", { opacity: 1, duration: 0.35 }, T.esp);',
              'tl.to("#f-gota", { opacity: 1, duration: 0.35 }, T.gota);'],
))

# 2) Viraje de procedimiento 45°/180° en Morganton (KMRN LOC RWY 3)
escenas.append(carta(
    "pt", "p", "VIRAJE DE PROCEDIMIENTO", "El viraje 45°",
    {"ini": "morganton-0.1", "fle": "flecha@1-0.1", "pua": "púas-0.1", "cri": "criterio-0.1", "aut": "autorizado-0.1",
     "dos": "doscientos-0.1", "diez": "diez-0.1", "cin": "cinco-0.1", "qui": "quince-0.1", "baj": "bajas-0.1", "nopt": "pe@1-0.3"},
    [Toma("0", MRN),
     Toma("T.fle", MRN, MRN_PT, marcas=[("T.pua", (108, 310, 146, 340)),
                                        ("T.pua+0.8", (124, 334, 140, 352), "cyan")]),
     Toma("T.dos", MRN, MRN_PF, marcas=[("T.diez", MRN.une(m("Remain"), m("within"), m("10 NM")), "cyan"),
                                        ("T.baj", (26, 446, 50, 458))])],
    [("T.ini", "cyan", "KMRN · LOC RWY 3", "Viraje <b>45°/180°</b>: salida 211°, viraje a 256°, regreso por 076°."),
     ("T.pua", "amber", "FLECHA CON PÚAS", "Indica <b>de qué lado</b> se hace el viraje."),
     ("T.cri", "green", "A TU CRITERIO", "Dónde empiezas y <b>qué tipo de viraje</b> haces."),
     ("T.aut", "red", "SIN FLECHA", "Viraje <b>no autorizado</b>."),
     ("T.dos", "amber", "MÁXIMO 200 KIAS", "Dentro de <b>10 NM</b> · 5 NM Cat A/helicóptero · hasta 15 NM."),
     ("T.baj", "red", "NO DESCIENDAS ANTES", "Solo <b>establecido de entrada</b>. Sin PT: NoPT, vectores o cronometrada.")],
    fuente="KMRN · d-TPP 2612",
))

# 3) Espera en lugar de PT en Orlando Executive (KORL ILS or LOC RWY 7)
escenas.append(carta(
    "hold", "h", "ESPERA EN LUGAR DE PT", "La espera",
    {"ini": "espera-0.1", "fij": "intermedio-0.1", "orl": "orlando-0.1", "dis": "distancia-0.1", "tie": "tiempo-0.1",
     "aut": "autorizado-0.1", "avi": "avisa-0.1"},
    [Toma("0", ORL),
     Toma("T.fij-0.3", ORL, ORL_PL, marcas=[("T.orl", (38, 300, 92, 338)),
                                        ("T.orl+1.0", ORL.une(o("(IF/IAF)"), o("ESRAQ", clip=ORL_PL)), "green")]),
     Toma("T.dis", ORL, ORL_PF, marcas=[("T.tie", ORL.une(o("One Minute"), o("Holding", clip=ORL_PF)), "cyan"),
                                        ("T.aut", o("2000", clip=(18, 445, 45, 462)))])],
    [("T.ini", "cyan", "SOBRE UN FIJO", "Se establece sobre un fijo <b>intermedio o final</b>."),
     ("T.orl", "green", "KORL · ESRAQ (IF/IAF)", "Espera de <b>1 minuto</b> en el fijo intermedio."),
     ("T.dis", "amber", "RESPETA EL PERFIL", "<b>One Minute Holding Pattern</b> · 2000 ft."),
     ("T.aut", "green", "YA AUTORIZADO Y EN ALTITUD", "No hacen falta <b>más vueltas</b>; si las quieres, <b>avisa al ATC</b>.")],
    fuente="KORL · d-TPP 2612",
))

# 4) Lágrima en Miles City (KMLS VOR RWY 4)
escenas.append(carta(
    "gota", "g", "LA LÁGRIMA", "La lágrima",
    {"ini": "lágrima-0.1", "mil": "miles-0.1", "deb": "debes-0.1", "efe": "efe-0.2", "cur": "curso-0.1", "int": "interceptar-0.1",
     "per": "perdiendo-0.1"},
    [Toma("0", MLS),
     Toma("T.mil", MLS, MLS_PL, marcas=[("T.mil+0.6", (170, 262, 210, 300)),
                                        ("T.efe", MLS.une(s("IAF"), s("MILES CITY", clip=MLS_PL)), "green"),
                                        ("T.cur", s("215", clip=(190, 274, 208, 292)), "cyan"),
                                        ("T.int", s("035", clip=(150, 292, 172, 314)), "magenta")]),
     Toma("T.per", MLS, MLS_PF, marcas=[("T.per+0.2", (20, 458, 45, 472)), ("T.per+1.0", (113, 486, 137, 498), "red")])],
    [("T.ini", "green", "KMLS · VOR RWY 4", "Si necesitas invertir el rumbo, <b>debes volarla</b>."),
     ("T.efe", "cyan", "DESDE EL IAF", "Sales por <b>215°</b> e interceptas <b>035°</b> de entrada."),
     ("T.per", "red", "MUCHO DESCENSO", "En poco espacio: <b>5000 → 3700</b> ft.")],
    fuente="KMLS · d-TPP 2612",
))

escenas.append(cierre("19", "La vista de perfil",
    f"""        <rect x="20" y="10" width="600" height="120" fill="#ffffff" stroke="var(--green)" stroke-width="4" />
        <path d="M50 40 L200 40 L520 110 L600 110" stroke="var(--chart-ink)" stroke-width="5" fill="none" />
        <text x="60" y="80" {M} font-size="28" fill="var(--chart-ink)">5000</text>""", "vista-0.1"))

montar(EP, "18", "INVERSIÓN", escenas)
print("EP18 escenas:", [e[0] for e in escenas])
