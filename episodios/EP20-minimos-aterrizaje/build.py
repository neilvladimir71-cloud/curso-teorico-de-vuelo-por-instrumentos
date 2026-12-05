"""Genera las escenas del EP20 con tools/escena.py y tools/carta.py. Ejecutar desde la raíz: python episodios/EP20-minimos-aterrizaje/build.py"""
import sys
sys.path.insert(0, "tools")
from escena import gancho, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP20-minimos-aterrizaje"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'

escenas = []

escenas.append(gancho(
    "20", "Mínimos", "DA · MDA · RVR · Categorías",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#ffffff" />
          <path d="M20 60 L620 60 M20 130 L620 130 M20 200 L620 200 M20 270 L620 270 M180 60 L180 270" stroke="var(--chart-ink)" stroke-width="3" />
          <text x="40" y="108" {M} font-size="30" fill="var(--chart-ink)">S-ILS</text>
          <text x="40" y="178" {M} font-size="30" fill="var(--chart-ink)">S-LOC</text>
          <text x="40" y="248" {M} font-size="30" fill="var(--chart-ink)">CIRCLING</text>
          <text x="400" y="110" text-anchor="middle" {M} font-size="40" fill="var(--amber)">2360/24</text>
          <text x="400" y="180" text-anchor="middle" {M} font-size="40" fill="var(--chart-ink)">3200/40</text>
          <text x="400" y="250" text-anchor="middle" {M} font-size="40" fill="var(--chart-ink)">3200-1¼</text>
          <text x="626" y="325" text-anchor="end" {M} font-size="28" fill="#5b5b57">KAVL ILS 35</text>""",
    "Cap. 1 · Landing Minimums · pág. 1-23 a 1-27",
    {"carta": "pista-0.1", "ep": "episodio-0.05", "sub": "mínimos-0.1"},
))

AV = Pagina(EP, "il35", "referencias/cartas-2612/KAVL-05061il35.pdf")
LG = Pagina(EP, "minima", "referencias/cartas-2612/TPP-frntmatter.pdf", 3)
L4 = Pagina(EP, "minima2", "referencias/cartas-2612/TPP-frntmatter.pdf", 4)
c, g, h = AV.caja, LG.caja, L4.caja
F_AV = "KAVL · d-TPP 2612"
F_LG = "Leyenda TPP · 2612"
MIN = (130, 484, 374, 560)           # sección de mínimos KAVL
CAT = (20, 446, 372, 545)            # categorías (leyenda)
FMT = (20, 92, 372, 186)             # formato de mínimos (leyenda)
COP = (20, 64, 372, 244)             # COPTER (leyenda)
ALTN = (16, 505, 300, 535)           # triángulo A / A NA

# 1) La sección de mínimos
escenas.append(carta(
    "seccion", "s", "MÍNIMOS DE ATERRIZAJE", "La sección",
    {"ini": "sección-0.1", "dir": "directa-0.1", "cir": "circulación-0.1", "cat": "categoría-0.1", "lin": "línea-0.1", "amb": "ambas-0.1"},
    [Toma("0", AV, marcas=[("T.ini+0.3", MIN, "green")]),
     Toma("T.dir-0.5", AV, MIN, marcas=[("T.dir", AV.une(c("S-ILS", clip=(130, 496, 160, 506)), c("S-LOC"))),
                                        ("T.cir", c("CIRCLING", clip=MIN), "cyan"),
                                        ("T.cat", (165, 486, 372, 496), "magenta"),
                                        ("T.amb", c("2360/24"), "green")])],
    [("T.ini", "green", "MINIMUMS · KAVL ILS 35", "La <b>altitud y visibilidad</b> más bajas."),
     ("T.dir", "amber", "DIRECTA O CIRCULACIÓN", "S-ILS, S-LOC… y <b>CIRCLING</b>."),
     ("T.cat", "magenta", "BAJO CADA CATEGORÍA", "A · B · C · D."),
     ("T.lin", "green", "SIN LÍNEA DIVISORIA", "El mínimo vale para <b>todas esas categorías</b>.")],
    fuente=F_AV,
))

# 2) Categorías de aeronave (leyenda TPP)
escenas.append(carta(
    "categorias", "c", "CATEGORÍAS DE APROXIMACIÓN", "Categorías",
    {"ini": "categoría-0.1", "ref": "referencia-0.1", "uno": "uno-0.1", "a": "menos-0.3", "rap": "rápido-0.1", "sig": "siguiente-0.1"},
    [Toma("0", LG),
     Toma("T.ref-0.6", LG, (20, 450, 200, 482), marcas=[("T.ref", g("VREF", clip=(165, 466, 190, 476))),
                                                        ("T.uno", g("1.3 VSO"), "cyan")]),
     Toma("T.a-0.2", LG, (40, 506, 340, 544), marcas=[("T.a+0.6", g("0-90"), "green"), ("T.a+1.2", g("91-120"), "cyan")]),
     Toma("T.sig-0.8", LG, (170, 478, 372, 500), marcas=[("T.sig", g("applicable higher"), "red")])],
    [("T.ini", "red", "ACTUALIZACIÓN", "Se basa en <b>VREF</b>, o en <b>1,3 VSO</b> si no hay VREF."),
     ("T.a", "green", "CAT A · MENOS DE 91 KT", "B 91–120 · C 121–140 · D 141–165 · E +165."),
     ("T.rap", "red", "MÁS RÁPIDO", "Ej.: circular a <b>más de 91 kt</b> en Cat A → mínimos de <b>Cat B</b>.")],
    fuente=F_LG,
))

# 3) DA / MDA / HAT / HAA (leyenda TPP)
escenas.append(carta(
    "terminos", "t", "DA · MDA · HAT · HAA", "Los términos",
    {"ini": "precisión@1-0.1", "dec": "decisión-0.1", "toma": "toma-0.1", "mda": "mínima-0.1", "mar": "mar-0.1",
     "aer": "aeropuerto-0.1", "par": "paréntesis-0.1"},
    [Toma("0", LG),
     Toma("T.ini+0.5", LG, (60, 95, 300, 185), marcas=[("T.dec", LG.une(g("DA", clip=(110, 103, 122, 113)), g("1352/24"))),
                                        ("T.toma", g("HAT", clip=(210, 104, 230, 114)), "cyan"),
                                        ("T.mda", LG.une(g("MDA", clip=FMT), g("1540-1")), "magenta"),
                                        ("T.aer", g("HAA"), "green"),
                                        ("T.par", g("(300-", clip=(220, 139, 240, 150)), "red")])],
    [("T.ini", "amber", "PRECISIÓN · DA", "Altitud de decisión, referida a la <b>HAT</b>."),
     ("T.mda", "magenta", "NO PRECISIÓN · MDA", "En pies MSL: <b>HAT</b> en directa, <b>HAA</b> en circulación."),
     ("T.par", "red", "ENTRE PARÉNTESIS", "Mínimos <b>militares</b>: no aplican a civiles.")],
    fuente=F_LG,
))

# 4) Visibilidad y RVR en KAVL
escenas.append(carta(
    "visibilidad", "v", "VISIBILIDAD Y RVR", "La visibilidad",
    {"ini": "visibilidad-0.1", "ash": "asheville-0.1", "bar": "barra-0.6", "rvr": "alcance-0.1", "hor": "horizontal-0.1",
     "cir": "circulación-0.1"},
    [Toma("0", AV),
     Toma("T.ash", AV, MIN, marcas=[("T.bar", c("2360/24")),
                                    ("T.rvr", (254, 497, 268, 506), "cyan"),
                                    ("T.cir", c("3200-1", clip=(180, 538, 212, 550)), "green")])],
    [("T.ini", "cyan", "DESPUÉS DE LA ALTITUD", "Millas terrestres o <b>RVR</b> en cientos de pies."),
     ("T.bar", "amber", "S-ILS 35 · 2360/24", "<b>2360 ft</b> MSL con RVR <b>2400 ft</b>."),
     ("T.hor", "cyan", "RVR", "Alcance visual <b>horizontal</b>, no oblicuo."),
     ("T.cir", "green", "CIRCLING CAT A · 3200-1¼", "<b>3200 ft</b> y <b>1¼</b> millas terrestres.")],
    fuente=F_AV,
))

# 5) Alternativos (14 CFR 91.169) y triángulo A / A NA
escenas.append(carta(
    "alterno", "a", "AEROPUERTO ALTERNO", "El alterno",
    {"ini": "alterno-0.1", "pre": "precisión@1-0.1", "nop": "ochocientos-0.1", "tri": "triángulo-0.1", "na": "ene-0.2"},
    [Toma("0", L4),
     Toma("T.tri-0.6", L4, ALTN, marcas=[("T.tri", L4.une(h("Alternate", clip=(30, 514, 75, 523)), (16, 513, 126, 523))),
                                         ("T.na", (16, 522, 220, 532), "red")])],
    [("T.ini", "amber", "MÍNIMOS ESTÁNDAR · 14 CFR 91.169", "Precisión: <b>600-2</b>."),
     ("T.nop", "amber", "NO PRECISIÓN", "<b>800-2</b> (techo en ft · visibilidad en SM)."),
     ("T.tri", "cyan", "TRIÁNGULO CON A", "Mínimos de alternativa <b>no estándar</b>."),
     ("T.na", "red", "A NA", "Como alternativa <b>no autorizado</b>.")],
    fuente=F_LG,
))

# 6) Helicópteros (14 CFR 97.3 y 91.169)
escenas.append(carta(
    "helicoptero", "h", "HELICÓPTEROS", "Helicópteros",
    {"ini": "helicópteros-0.1", "cat": "categoría@1-0.1", "mit": "mitad-0.1", "nun": "nunca-0.1", "alt": "alterno-0.1"},
    [Toma("0", LG),
     Toma("T.cat-0.7", LG, (20, 62, 200, 86), marcas=[("T.cat", LG.une(g("In the absence"), (23, 70, 200, 78)))]),
     Toma("T.alt-0.6", LG, (70, 188, 330, 240), marcas=[("T.alt", (78, 196, 322, 222), "cyan")])],
    [("T.ini", "green", "SIN COPTER MINIMA", "Pueden usar los mínimos de <b>Cat A</b>."),
     ("T.mit", "amber", "VISIBILIDAD A LA MITAD", "En aprox. Cat I que no son solo COPTER (14 CFR 97.3)."),
     ("T.nun", "red", "NUNCA MENOS DE", "<b>¼ SM</b> o <b>RVR 1200</b>."),
     ("T.alt", "cyan", "ALTERNO HELICÓPTERO", "Techo <b>+200 ft</b> sobre el mínimo y <b>1 SM</b>.")],
    fuente=F_LG,
))

escenas.append(cierre("21", "Croquis del aeropuerto",
    f"""        <rect x="20" y="10" width="600" height="120" fill="#ffffff" stroke="var(--green)" stroke-width="4" />
        <path d="M120 115 L330 25" stroke="var(--chart-ink)" stroke-width="12" />
        <text x="420" y="62" {M} font-size="30" fill="var(--chart-ink)">ELEV 2164</text>
        <text x="420" y="106" {M} font-size="30" fill="var(--chart-ink)">TDZE 2141</text>""", "croquis-0.1"))

montar(EP, "20", "MÍNIMOS", escenas)
print("EP20 escenas:", [e[0] for e in escenas])
