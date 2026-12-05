"""Genera las escenas del EP17 con tools/escena.py y tools/carta.py. Ejecutar desde la raíz: python episodios/EP17-taa/build.py"""
import math
import sys
sys.path.insert(0, "tools")
from escena import gancho, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP17-taa"
F = 'font-family="Inter, sans-serif"'
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'


def cuna(cx, cy, r, a0, a1, color, id_):
    """Sector circular (grados SVG: 0 = este, 90 = abajo)."""
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    big = 1 if (a1 - a0) % 360 > 180 else 0
    return (f'<path id="{id_}" d="M{cx} {cy} L{x0:.1f} {y0:.1f} A{r} {r} 0 {big} 1 {x1:.1f} {y1:.1f} Z" '
            f'fill="{color}" fill-opacity="0.35" stroke="{color}" stroke-width="4" />')


# Esquema de TAA estándar (manual Fig. 1-12, redibujado): la aproximación vuela hacia ARRIBA de la pantalla,
# así la base izquierda del piloto queda a la izquierda.
IFX, IFY = 320, 300
TAA = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#0b1218" />
          {cuna(IFX, IFY, 200, 45, 135, "var(--green)", "a-si")}
          {cuna(IFX, IFY, 200, 135, 270, "var(--cyan)", "a-li")}
          {cuna(IFX, IFY, 200, 270, 405, "var(--magenta)", "a-ld")}
          <rect x="300" y="20" width="40" height="70" fill="#e9eef2" />
          <path d="M320 90 L320 300 M180 300 L460 300" stroke="#e9eef2" stroke-width="6" />
          <g {M} font-size="28" fill="#e9eef2" text-anchor="middle">
            <text x="320" y="410" fill="var(--green)">ENTRADA DIRECTA</text>
            <text x="120" y="190" fill="var(--cyan)">BASE</text><text x="120" y="222" fill="var(--cyan)">IZQ.</text>
            <text x="520" y="190" fill="var(--magenta)">BASE</text><text x="520" y="222" fill="var(--magenta)">DER.</text>
            <text x="250" y="340">IF/IAF</text>
          </g>
          <circle cx="180" cy="300" r="10" fill="var(--amber)" /><circle cx="460" cy="300" r="10" fill="var(--amber)" />
          <circle cx="320" cy="300" r="10" fill="var(--amber)" />
          <text x="20" y="40" {M} font-size="28" fill="#8aa0b0">Esquema</text>
        </svg>"""

# T básica (manual pág. 1-18): MAP en el umbral, FAF a 5 NM, IF a 5 NM del FAF
T_BAS = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#0b1218" />
          <rect x="304" y="20" width="32" height="60" fill="#e9eef2" />
          <path d="M320 80 L320 360" stroke="var(--magenta)" stroke-width="7" />
          <path d="M130 360 L510 360" stroke="var(--magenta)" stroke-width="5" />
          <g id="tb-map"><circle cx="320" cy="80" r="12" fill="var(--red)" />
            <text x="350" y="92" {M} font-size="28" fill="var(--red)">MAP · umbral</text></g>
          <g id="tb-faf"><path d="M320 205 m-14 0 l14 -14 l14 14 l-14 14 Z" fill="var(--amber)" />
            <text x="350" y="214" {M} font-size="28" fill="var(--amber)">FAF</text>
            <text x="290" y="150" text-anchor="end" {M} font-size="28" fill="#e9eef2">5 NM</text></g>
          <g id="tb-if"><circle cx="320" cy="360" r="12" fill="var(--green)" />
            <text x="290" y="290" text-anchor="end" {M} font-size="28" fill="#e9eef2">5 NM</text>
            <text x="320" y="405" text-anchor="middle" {M} font-size="28" fill="var(--green)">IF/IAF</text></g>
          <circle cx="130" cy="360" r="10" fill="var(--cyan)" /><circle cx="510" cy="360" r="10" fill="var(--cyan)" />
          <text x="130" y="335" text-anchor="middle" {M} font-size="28" fill="var(--cyan)">IAF</text>
          <text x="510" y="335" text-anchor="middle" {M} font-size="28" fill="var(--cyan)">IAF</text>
          <text x="20" y="40" {M} font-size="28" fill="#8aa0b0">T BÁSICA</text>
        </svg>"""

escenas = []

escenas.append(gancho(
    "17", "Llegada terminal", "TAA · RNAV · Sin viraje",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1218" />
          {cuna(320, 175, 150, 45, 135, "var(--green)", "g-si")}
          {cuna(320, 175, 150, 135, 270, "var(--cyan)", "g-li")}
          {cuna(320, 175, 150, 270, 405, "var(--magenta)", "g-ld")}
          <path d="M320 30 L320 175 M200 175 L440 175" stroke="#e9eef2" stroke-width="6" />
          <text x="560" y="320" text-anchor="middle" {M} font-size="34" fill="var(--amber)">TAA</text>""",
    "Cap. 1 · Terminal Arrival Area · pág. 1-18",
    {"carta": "ruta-0.1", "ep": "episodio-0.05", "sub": "área-0.1"},
))

R17 = Pagina(EP, "r17", "referencias/cartas-2612/KAVL-05061r17.pdf")
FTE = "KAVL · d-TPP 2612"
c = R17.caja
TIT = (238, 38, 374, 66)
PLAN = (18, 117, 370, 390)
ICO1 = (198, 124, 326, 250)          # icono TAA de ONZIQ (entrada directa)
ICO2 = (86, 226, 178, 304)           # icono TAA de OPIME (base derecha)
EST = (70, 120, 250, 330)            # estructura: OPIME, ONZIQ, espera, FAF, RW17
HOLDP = (108, 120, 204, 192)         # espera en la vista en planta
HOLDF = (16, 388, 110, 442)          # espera en el perfil

# 1) Qué es la TAA
escenas.append(carta(
    "taa", "a", "ÁREA DE LLEGADA TERMINAL", "La TAA",
    {"ini": "área@1-0.1", "gps": "ge-0.2", "eli": "elimina-0.1", "esp": "espacio-0.1", "rnav": "nav@2-0.3"},
    [Toma("0", R17),
     Toma("T.gps-0.5", R17, TIT, marcas=[("T.gps", R17.une(c("RNAV", clip=TIT), c("(GPS)", clip=TIT)))]),
     Toma("T.eli", R17, marcas=[("T.eli+0.4", PLAN, "green")])],
    [("T.ini", "cyan", "TAA · TERMINAL ARRIVAL AREA", "Transición para aeronaves <b>GPS o RNAV</b>."),
     ("T.eli", "green", "ELIMINA O REDUCE", "Rutas de alimentación, salidas y <b>virajes de procedimiento</b>."),
     ("T.esp", "amber", "ESPACIO CONTROLADO", "Asociado a las aproximaciones <b>RNAV</b>.")],
    fuente=FTE,
))

# 2) Las tres áreas (esquema) → límites reales en la carta → IAF → espera
escenas.append(carta(
    "areas", "r", "TRES ÁREAS", "Las tres áreas",
    {"ini": "estándar-0.1", "dir": "directa-0.1", "izq": "izquierda-0.1", "der": "derecha-0.1", "lim": "límites-0.1",
     "cer": "cercano-0.2", "cru": "cruzar-0.1", "way": "waypoint-0.1", "esp": "espera-0.1"},
    [Toma("0", R17),
     Toma("T.lim+0.5", R17, ICO1, marcas=[("T.lim+1.2", (205, 126, 300, 236), "green")]),
     Toma("T.cer-0.6", R17, EST, marcas=[("T.cer", R17.une(c("(IF/IAF)"), c("ONZIQ", clip=(140, 170, 175, 185)))),
                                         ("T.cer+0.4", R17.une(c("(IAF)"), c("OPIME", clip=(75, 195, 105, 210)))),
                                         ("T.esp", R17.une(c("HOLD", clip=EST), c("14000", clip=EST), c("6400", clip=(130, 130, 155, 142))), "cyan")])],
    [("T.ini", "cyan", "TAA ESTÁNDAR", "Entrada directa · base izquierda · <b>base derecha</b>."),
     ("T.lim", "green", "LÍMITES EN ARCO", "Son <b>parte publicada</b> de la aproximación."),
     ("T.cer", "amber", "DIRECTO AL IAF", "Al cruzar el límite o con autorización: <b>ONZIQ</b> u <b>OPIME</b>."),
     ("T.esp", "cyan", "EN TODAS LAS ÁREAS", "Puedes ir <b>directo a la espera</b>.")],
    fuente=FTE,
    paneles=[("r-taa", TAA, None, "T.lim-0.6")],
    extra_js=['tl.fromTo(["#a-si", "#a-li", "#a-ld"], { opacity: 0.15 }, { opacity: 0.15, duration: 0.01 }, 0);',
              'tl.to("#a-si", { opacity: 1, duration: 0.35 }, T.dir);',
              'tl.to("#a-li", { opacity: 1, duration: 0.35 }, T.izq);',
              'tl.to("#a-ld", { opacity: 1, duration: 0.35 }, T.der);'],
))

# 3) Diseño en T: NoPT en la carta → T básica (esquema)
escenas.append(carta(
    "te", "e", "DISEÑO EN T", "La T básica",
    {"ini": "diseño-0.1", "nopt": "verás-0.1", "bas": "básica-0.2", "map": "umbral@1-0.1", "faf": "final@1-0.1", "if": "intermedio-0.1"},
    [Toma("0", R17),
     Toma("T.ini+1.0", R17, (70, 118, 262, 330), marcas=[("T.nopt", (114, 178, 152, 198)),
                                         ("T.nopt+0.4", (234, 126, 259, 142))])],
    [("T.ini", "cyan", "FORMA DE T", "Normalmente <b>sin viraje de procedimiento</b>."),
     ("T.nopt", "amber", "NoPT", "En esta carta: <b>6400 NoPT</b> desde OPIME y desde el arco de ONZIQ."),
     ("T.bas", "green", "LA T BÁSICA", "Alineada con el <b>eje de pista</b>."),
     ("T.map", "red", "MAP · FAF · IF", "MAP en el umbral · FAF a <b>5 NM</b> · IF a <b>5 NM</b> del FAF.")],
    fuente=FTE,
    paneles=[("e-t", T_BAS, "T.bas-0.3", None)],
    extra_js=['tl.fromTo(["#tb-map", "#tb-faf", "#tb-if"], { opacity: 0 }, { opacity: 0, duration: 0.01 }, 0);',
              'tl.to("#tb-map", { opacity: 1, duration: 0.35 }, T.map);',
              'tl.to("#tb-faf", { opacity: 1, duration: 0.35 }, T.faf);',
              'tl.to("#tb-if", { opacity: 1, duration: 0.35 }, T.if);'],
))

# 4) Espera en lugar de PT: planta → perfil → IF/IAF central
escenas.append(carta(
    "espera", "h", "ESPERA EN LUGAR DE PT", "La espera",
    {"ini": "bajar-0.1", "alta": "alta-0.1", "esp": "espera-0.1", "dis": "distancia-0.1", "cen": "central-0.3"},
    [Toma("0", R17),
     Toma("T.alta-0.3", R17, HOLDP, marcas=[("T.esp", R17.une(c("HOLD", clip=HOLDP), c("14000", clip=HOLDP), c("6400", clip=(130, 130, 155, 142)))),
                                           ("T.esp+0.5", c("7 NM", clip=HOLDP), "cyan")]),
     Toma("T.dis", R17, HOLDF, marcas=[("T.dis+0.4", R17.une(c("14000", clip=HOLDF), c("6400", clip=HOLDF))),
                                       ("T.dis+0.8", R17.une(c("Holding", clip=HOLDF), c("7 NM", clip=HOLDF)), "cyan")]),
     Toma("T.cen-0.6", R17, HOLDP, marcas=[("T.cen+0.4", R17.une(c("(IF/IAF)"), c("ONZIQ", clip=(140, 170, 175, 185))), "green")])],
    [("T.ini", "cyan", "DESDE UNA ALTITUD ALTA", "Espera en lugar de PT: <b>14000 → 6400</b>."),
     ("T.dis", "amber", "DISTANCIA PARA DESCENDER", "Perfil: espera de <b>7 NM</b>."),
     ("T.cen", "green", "SIEMPRE EN EL IAF CENTRAL", "Aquí: <b>ONZIQ</b> (IF/IAF).")],
    fuente=FTE,
))

# 5) Iconos TAA en la planta; sin círculo MSA
escenas.append(carta(
    "iconos", "i", "ICONOS TAA", "Los iconos",
    {"ini": "icono-0.1", "col": "colocado-0.1", "lle": "llegas-0.1", "msa": "círculo-0.3"},
    [Toma("0", R17, marcas=[("T.ini", ICO1, "green"), ("T.ini+0.3", ICO2, "magenta")]),
     Toma("T.col", R17, ICO1, marcas=[("T.col+0.5", R17.une(c("7700"), c("8900"), c("8800"))),
                                      ("T.col+0.8", R17.une(c("6400", clip=(245, 168, 270, 180)), c("6400", clip=(270, 178, 292, 190))), "cyan")]),
     Toma("T.lle", R17, ICO2, directo=True, marcas=[("T.lle+0.5", R17.une(c("7300"), c("8600")))]),
     Toma("T.msa", R17)],
    [("T.ini", "green", "UN ICONO POR ÁREA", "Colocado según <b>desde dónde llegas</b>."),
     ("T.col", "amber", "ONZIQ · ENTRADA DIRECTA", "30 NM: <b>7700 · 8900 · 8800</b>; dentro de 7 NM: <b>6400</b>."),
     ("T.lle", "magenta", "OPIME · BASE", "<b>7300</b> hasta 7 NM y <b>8600</b> hasta 30 NM."),
     ("T.msa", "red", "SIN CÍRCULO MSA", "Con TAA, la carta <b>no lo muestra</b>.")],
    fuente=FTE,
))

escenas.append(cierre("18", "La inversión de rumbo",
    f"""        <rect x="20" y="10" width="600" height="120" fill="#0b1218" stroke="var(--green)" stroke-width="4" />
        <path d="M80 70 L380 70" stroke="var(--magenta)" stroke-width="5" />
        <path d="M380 70 L470 30 A40 40 0 0 1 500 100 L380 70" stroke="var(--amber)" stroke-width="5" fill="none" />
        <text x="140" y="115" {M} font-size="28" fill="#e9eef2">45° / 180°</text>""", "inversión-0.1"))

montar(EP, "17", "TAA", escenas)
print("EP17 escenas:", [e[0] for e in escenas])
