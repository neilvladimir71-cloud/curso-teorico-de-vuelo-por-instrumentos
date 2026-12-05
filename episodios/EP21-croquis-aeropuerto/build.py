"""Genera las escenas del EP21 con tools/escena.py y tools/carta.py. Ejecutar desde la raíz: python episodios/EP21-croquis-aeropuerto/build.py"""
import sys
sys.path.insert(0, "tools")
from escena import gancho, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP21-croquis-aeropuerto"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'

escenas = []

escenas.append(gancho(
    "21", "Croquis", "Aeropuerto · Luces · INOP",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#ffffff" />
          <rect x="10" y="10" width="300" height="50" fill="none" stroke="var(--chart-ink)" stroke-width="3" />
          <text x="24" y="46" {M} font-size="30" fill="var(--chart-ink)">ELEV 2164</text>
          <path d="M440 40 L300 320" stroke="var(--chart-ink)" stroke-width="18" />
          <path d="M360 120 L520 160" stroke="#9aa4ad" stroke-width="12" />
          <circle cx="300" cy="320" r="14" fill="none" stroke="var(--amber)" stroke-width="5" />
          <text x="24" y="320" {M} font-size="30" fill="var(--chart-ink)">TDZE 2141</text>
          <text x="626" y="80" text-anchor="end" {M} font-size="28" fill="var(--red)">INOP</text>""",
    "Cap. 1 · Airport Sketch · Inoperative Components · pág. 1-27 a 1-30",
    {"carta": "incursiones-0.1", "ep": "episodio-0.05", "sub": "croquis-0.1"},
))

AV = Pagina(EP, "il35", "referencias/cartas-2612/KAVL-05061il35.pdf")
L15 = Pagina(EP, "aeropuerto", "referencias/cartas-2612/TPP-frntmatter.pdf", 15)
L2 = Pagina(EP, "inop", "referencias/cartas-2612/TPP-frntmatter.pdf", 2)
c, a, i = AV.caja, L15.caja, L2.caja
F_AV = "KAVL · d-TPP 2612"
F_LG = "Leyenda TPP · 2612"
REF = (20, 205, 200, 240)             # leyenda: hot spot y marcas de espera en pista
SK_TOP = (18, 354, 132, 400)          # croquis: ELEV / TDZE
SK_TAB = (16, 498, 134, 558)          # croquis: luces y tabla de tiempo/velocidad
RWYS = (22, 60, 212, 104)             # leyenda: tipos de superficie
EJEM = (24, 450, 252, 516)            # leyenda: pista de ejemplo
INOP1 = (70, 180, 312, 230)
INOP0 = (20, 116, 372, 154)

# 1) Estudiar el aeropuerto antes del vuelo
escenas.append(carta(
    "estudio", "e", "PLANIFICACIÓN", "Planifica",
    {"ini": "estudia-0.1", "alt": "alternos-0.1", "rod": "rodaje-0.1", "cri": "críticos-0.1", "int": "intersecciones-0.1",
     "cru": "cruces-0.1", "ent": "entrada-0.1", "con": "control-0.1"},
    [Toma("0", L15),
     Toma("T.cri-0.6", L15, REF, marcas=[("T.int", a("Hot Spot")), ("T.cru", a("Runway Holding Position"), "red")])],
    [("T.ini", "cyan", "ANTES DE CADA VUELO", "Todos los aeropuertos, <b>incluidos los alternos</b>."),
     ("T.cri", "amber", "PUNTOS CRÍTICOS", "Intersecciones complejas (<b>Hot Spot</b>) y <b>cruces de pista</b>."),
     ("T.con", "green", "SIN SORPRESAS", "No aprendas el aeropuerto <b>mientras te dan instrucciones</b>.")],
    fuente=F_LG,
))

# 2) El croquis de KAVL: ELEV, TDZE y tabla de tiempo
escenas.append(carta(
    "croquis", "c", "CROQUIS DEL AEROPUERTO", "El croquis",
    {"ini": "croquis-0.1", "ash": "asheville-0.1", "ele": "elevación@1-0.1", "tdz": "contacto-0.1", "deb": "debajo-0.1",
     "fij": "fijo-0.1", "nov": "noventa-0.1"},
    [Toma("0", AV),
     Toma("T.ash", AV, SK_TOP, marcas=[("T.ele", (20, 358, 62, 370)),
                                       ("T.tdz", (81, 358, 125, 370), "cyan")]),
     Toma("T.deb", AV, SK_TAB, marcas=[("T.fij", AV.une(c("FAF to MAP"), c("5.7 NM")), "magenta"),
                                       ("T.nov", AV.une(c("90", clip=(60, 537, 76, 547)), c("3:48")))])],
    [("T.ini", "green", "AIRPORT SKETCH · KAVL", "Abajo en la carta."),
     ("T.ele", "amber", "ELEV 2164", "Elevación del aeropuerto, <b>arriba a la izquierda</b>."),
     ("T.tdz", "cyan", "TDZE 2141", "La más alta de los <b>primeros 3000 ft</b> de pista."),
     ("T.deb", "magenta", "TIEMPO Y VELOCIDAD", "FAF a MAP <b>5.7 NM</b>: a 90 kt, <b>3:48</b>.")],
    fuente=F_AV,
))

# 3) Luces en el croquis
escenas.append(carta(
    "luces", "l", "LUCES", "Las luces",
    {"ini": "luces@1-0.1", "ico": "iconos-0.1", "pil": "piloto-0.1", "pis": "pista-0.1", "bor": "borde-0.1", "eje": "eje-0.1"},
    [Toma("0", AV),
     Toma("T.ini+0.4", AV, (16, 466, 134, 528), marcas=[("T.ico", (73, 483, 90, 500)),
                                                         ("T.pil", (64, 510, 76, 520), "cyan"),
                                                         ("T.bor", c("HIRL", clip=(18, 508, 40, 520)), "green"),
                                                         ("T.eje", c("TDZL/RCLS"), "magenta")])],
    [("T.ico", "amber", "ICONO A5", "Luces de aproximación <b>MALSR</b> (leyenda TPP)."),
     ("T.pil", "cyan", "CÍRCULO NEGRO CON L", "Luces <b>controladas por el piloto</b> (PCL)."),
     ("T.pis", "green", "LUCES DE PISTA", "<b>HIRL</b> (borde, alta intensidad) · <b>TDZL/RCLS</b> (zona y eje).")],
    fuente=F_AV,
))

# 4) Diagrama: superficies y datos de pista (leyenda TPP)
escenas.append(carta(
    "diagrama", "d", "DIAGRAMA DEL AEROPUERTO", "El diagrama",
    {"ini": "diagrama-0.1", "neg": "negro-0.1", "gri": "gris-0.1", "num": "número-0.1", "dim": "dimensiones-0.1",
     "rum": "rumbo-0.1", "pen": "pendiente-0.1"},
    [Toma("0", L15),
     Toma("T.ini+0.4", L15, RWYS, marcas=[("T.neg", (28, 64, 50, 92)), ("T.gri", (100, 64, 132, 92), "cyan")]),
     Toma("T.num+0.3", L15, EJEM, marcas=[("T.num+0.9", (40, 474, 54, 496), "green"),
                                          ("T.dim+0.4", a("9000 X 200")),
                                          ("T.rum", a("023", clip=EJEM), "magenta"),
                                          ("T.pen", a("0.7% UP"), "cyan")])],
    [("T.neg", "amber", "PISTAS PAVIMENTADAS", "En <b>negro</b>; rodaje y plataformas en <b>gris</b>."),
     ("T.num", "green", "DATOS DE CADA PISTA", "Número, <b>dimensiones</b>, rumbo magnético y <b>pendiente</b>.")],
    fuente=F_LG,
))

# 5) Tabla de componentes inoperativos
escenas.append(carta(
    "inop", "i", "COMPONENTES INOPERATIVOS", "INOP",
    {"ini": "componentes@1-0.1", "tab": "tabla-0.1", "fal": "fallan-0.1", "cua": "cuarto-0.1", "not": "nota-0.1", "cir": "circulación-0.1"},
    [Toma("0", L2),
     Toma("T.tab", L2, INOP1, marcas=[("T.fal", i("All ALS types")), ("T.cua", (268, 214, 290, 227), "red")]),
     Toma("T.not-0.3", L2, INOP0, marcas=[("T.not", i("unless amended by notes"), "cyan"),
                                          ("T.cir", i("does not apply to Circling"), "red")])],
    [("T.ini", "cyan", "INOPERATIVE COMPONENTS TABLE", "Algunos procedimientos <b>se vuelan igual</b>."),
     ("T.fal", "amber", "ILS · ALS INOPERATIVAS", "Visibilidad mínima <b>+¼ de milla</b>."),
     ("T.not", "cyan", "NOTAS DE LA CARTA", "Pueden <b>modificar</b> la tabla."),
     ("T.cir", "red", "CIRCLING", "La tabla <b>no aplica</b> a los mínimos de circulación.")],
    fuente=F_LG,
))

escenas.append(cierre("22", "Cartas RNAV",
    f"""        <rect x="20" y="10" width="600" height="120" fill="#ffffff" stroke="var(--green)" stroke-width="4" />
        <text x="320" y="62" text-anchor="middle" {M} font-size="34" fill="var(--chart-ink)">LPV · LNAV/VNAV</text>
        <text x="320" y="110" text-anchor="middle" {M} font-size="34" fill="var(--chart-ink)">LNAV · CIRCLING</text>""", "cartas-0.1"))

montar(EP, "21", "CROQUIS", escenas)
print("EP21 escenas:", [e[0] for e in escenas])
