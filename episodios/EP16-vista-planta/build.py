"""Genera las escenas del EP16 con tools/escena.py y tools/carta.py. Ejecutar desde la raíz: python episodios/EP16-vista-planta/build.py"""
import sys
sys.path.insert(0, "tools")
from escena import gancho, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP16-vista-planta"
INK = 'fill="var(--chart-ink)"'
F = 'font-family="Inter, sans-serif"'
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'

escenas = []

escenas.append(gancho(
    "16", "Vista en planta", "Rutas · Terreno · MSA · Líneas",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#f4efe1" />
          <path d="M40 300 Q120 230 70 160 Q40 100 120 60 L200 40 L150 140 Q190 220 120 300 Z" fill="#e6d3ad" />
          <circle cx="520" cy="90" r="70" fill="none" stroke="var(--chart-ink)" stroke-width="3" />
          <text x="520" y="100" text-anchor="middle" {M} font-size="28" fill="#05080b">MSA</text>
          <path d="M250 20 L400 320" stroke="var(--chart-ink)" stroke-width="7" />
          <path d="M520 160 L330 180" stroke="var(--magenta)" stroke-width="5" />
          <path d="M210 250 L320 200" stroke="var(--magenta)" stroke-width="5" />
          <path d="M255 30 Q220 60 230 110" stroke="var(--chart-ink)" stroke-width="3" stroke-dasharray="6 8" fill="none" />
          <polygon points="322,170 338,196 306,196" fill="none" stroke="var(--chart-ink)" stroke-width="3" />
          <text x="626" y="330" text-anchor="end" {M} font-size="28" fill="#5b5b57">Esquema</text>""",
    "Cap. 1 · The Plan View · pág. 1-16 a 1-18",
    {"carta": "aerovía-0.1", "ep": "episodio-0.05", "sub": "vista-0.1"},
))

AV = Pagina(EP, "il35", "referencias/cartas-2612/KAVL-05061il35.pdf")
FTE = "KAVL · d-TPP 2612"
c = AV.caja
PLAN = (18, 125, 370, 400)          # vista en planta completa
RUTAS = (110, 178, 370, 400)        # rutas de alimentación y fijos iniciales
TER = (18, 195, 160, 372)           # sombreado de terreno (oeste) + ELEV
MSA = (290, 134, 372, 220)
SUGB = (288, 231, 369, 261)
LOCB = (52, 204, 122, 236)

# 1) Qué es la vista en planta y el segmento inicial
escenas.append(carta(
    "planta", "p", "VISTA EN PLANTA", "La planta",
    {"ini": "vista@1-0.1", "cen": "central-0.2", "rut": "rutas-0.1", "iaf": "inicial@1-0.1", "efe": "efe@1-0.2",
     "seg": "segmento-0.1", "rad": "radial-0.1", "cur": "curso@1-0.1", "rdr": "radar-0.1"},
    [Toma("0", AV, marcas=[("T.cen", PLAN, "green")]),
     Toma("T.rut", AV, RUTAS, marcas=[("T.rut+0.5", AV.une(c("6200", clip=(250, 220, 285, 252)), c("(12.7)"))),
                                      ("T.efe", AV.une(c("(IF/IAF)"), c("NURUE", clip=(125, 285, 170, 310)), c("11.4"))),
                                      ("T.efe+0.6", AV.une(c("(IAF)"), c("TUXDO"), c("19.8"))),
                                      ("T.seg", (186, 290, 232, 392), "magenta"),
                                      ("T.rad", c("R-232"), "cyan"),
                                      ("T.cur", AV.une(c("052°"), c("(5.7)")), "cyan"),
                                      ("T.rdr", AV.une(c("UMUXE"), c("RADAR")), "cyan")])],
    [("T.ini", "cyan", "PLAN VIEW · KAVL ILS 35", "El procedimiento <b>visto desde arriba</b>."),
     ("T.rut", "amber", "RUTAS DE ALIMENTACIÓN", "De la estructura en ruta al <b>IAF</b>: NURUE y TUXDO."),
     ("T.seg", "magenta", "APROXIMACIÓN INICIAL", "Hacia el segmento <b>intermedio o final</b>."),
     ("T.rad", "cyan", "CÓMO SE VUELA", "Arco, radial, curso, rumbo, <b>vectores radar</b>.")],
    fuente=FTE,
))

# 2) Terreno, elevaciones y obstáculos
SIMB = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#f4efe1" />
          <text x="320" y="48" text-anchor="middle" {M} font-size="28" fill="#5b5b57">SIMBOLOGÍA FAA · EJEMPLO</text>
          <g id="t-s1"><circle cx="110" cy="190" r="8" {INK} />
            <text x="110" y="250" text-anchor="middle" {F} font-weight="700" font-size="34" {INK}>2864</text>
            <text x="110" y="330" text-anchor="middle" {F} font-size="28" fill="#5b5b57">elevación</text></g>
          <g id="t-s2"><path d="M300 210 L320 160 L340 210" fill="none" stroke="var(--chart-ink)" stroke-width="4" />
            <circle cx="320" cy="200" r="5" {INK} />
            <text x="320" y="250" text-anchor="middle" {F} font-weight="700" font-size="34" {INK}>2549</text>
            <text x="320" y="330" text-anchor="middle" {F} font-size="28" fill="#5b5b57">obstáculo</text></g>
          <g id="t-s3"><path d="M505 220 L535 140 L565 220" fill="none" stroke="var(--chart-ink)" stroke-width="9" />
            <circle cx="535" cy="206" r="8" {INK} />
            <text x="535" y="262" text-anchor="middle" {F} font-weight="700" font-size="40" {INK}>3108</text>
            <text x="535" y="330" text-anchor="middle" {F} font-size="28" fill="#5b5b57">el más alto</text></g>
        </svg>"""
escenas.append(carta(
    "terreno", "t", "TERRENO Y OBSTÁCULOS", "El terreno",
    {"ini": "sombreado-0.1", "cua": "cuatro-0.1", "elev": "elevación@1-0.1", "seis": "seis-0.1", "dos": "dos-0.1",
     "con": "elevaciones-0.1", "obs": "obstáculo-0.1", "alto": "alto-0.1"},
    [Toma("0", AV, marcas=[("T.ini+0.2", (18, 195, 160, 358), "amber")]),
     Toma("T.ini+0.8", AV, TER, marcas=[("T.cua", c("4000", clip=TER)),
                                        ("T.elev", AV.une(c("ELEV"), c("2164", clip=(35, 355, 65, 372))), "cyan"),
                                        ("T.dos", c("3000", clip=(25, 262, 45, 287)))])],
    [("T.ini", "amber", "SOMBREADO DE TERRENO", "Se dibuja si supera <b>4000 ft</b> sobre la elevación del aeropuerto…"),
     ("T.seis", "amber", "O EN 6 NM", "…o si dentro de <b>6 NM</b> sube <b>2000 ft</b> o más."),
     ("T.con", "cyan", "ELEVACIONES Y OBSTÁCULOS", "Punto = elevación MSL · Λ con punto = <b>obstáculo</b>."),
     ("T.alto", "red", "EL MÁS ALTO", "Símbolo <b>más grande y más grueso</b>.")],
    fuente=FTE,
    paneles=[("t-simb", SIMB, "T.con-0.2", None)],
    extra_js=['tl.fromTo(["#t-s2", "#t-s3"], { opacity: 0 }, { opacity: 0, duration: 0.01 }, 0);',
              'tl.to("#t-s2", { opacity: 1, duration: 0.35 }, T.obs);',
              'tl.to("#t-s3", { opacity: 1, duration: 0.35 }, T.alto);'],
))

# 3) Círculo MSA
escenas.append(carta(
    "msa", "s", "ALTITUD MÍNIMA DE SEGURIDAD", "El círculo MSA",
    {"ini": "círculo-0.1", "eme": "eme-0.2", "emer": "emergencias-0.1", "mil": "mil-0.1", "vei": "veinticinco-0.1",
     "enc": "encabezado-0.1", "cen": "centro-0.1", "rec": "recuadros-0.1"},
    [Toma("0", AV, marcas=[("T.ini+0.3", MSA, "green")]),
     Toma("T.eme", AV, MSA, marcas=[("T.mil", c("7600"), "green"),
                                    ("T.vei", (333, 142, 358, 161)),
                                    ("T.enc", (303, 142, 358, 161), "cyan"),
                                    ("T.cen", (325, 175, 339, 189), "magenta"),
                                    ("T.rec", (320, 160, 343, 172))])],
    [("T.ini", "green", "MSA · SOLO EMERGENCIAS", "Altitud mínima de seguridad."),
     ("T.mil", "amber", "FRANQUEAMIENTO", "<b>1000 ft</b> sobre obstáculos en su sector, normalmente <b>25 NM</b>."),
     ("T.enc", "cyan", "ENCABEZADO · BRA 25 NM", "Radioayuda o waypoint del centro: <b>BRA</b>."),
     ("T.rec", "amber", "ALTITUDES EN RECUADRO", "Aquí un solo sector: <b>7600</b> ft MSL.")],
    fuente=FTE,
))

# 4) Radioayudas: recuadro normal → recuadro de línea gruesa (radioayuda principal)
escenas.append(carta(
    "navaid", "n", "RADIOAYUDAS", "Radioayudas",
    {"ini": "radioayudas@1-0.1", "nom": "nombre-0.1", "ide": "identificador@1-0.1", "mor": "morse-0.1", "frq": "frecuencia-0.1",
     "can": "canal-0.1", "gru": "recuadro-0.1", "pri": "principal-0.1", "i": "guion-0.6", "loc": "localizador-0.1"},
    [Toma("0", AV),
     Toma("T.ini+0.6", AV, SUGB, marcas=[("T.nom", AV.une(c("SUGARLOAF"), c("MOUNTAIN"))),
                                         ("T.ide", c("SUG", clip=SUGB), "cyan"),
                                         ("T.mor", (335, 240, 354, 251), "cyan"),
                                         ("T.frq", c("112.2", clip=SUGB), "green"),
                                         ("T.can", c("Chan", clip=SUGB), "green")]),
     Toma("T.gru", AV, LOCB, marcas=[("T.pri", (54, 206, 120, 234), "magenta"),
                                     ("T.i", c("I-AVL", clip=LOCB)),
                                     ("T.loc", c("LOCALIZER"), "green")])],
    [("T.ini", "cyan", "SUGARLOAF MOUNTAIN", "Nombre, <b>SUG</b>, morse, <b>112.2</b> y Chan 59."),
     ("T.gru", "magenta", "RECUADRO DE LÍNEA GRUESA", "La radioayuda <b>principal</b> de la aproximación."),
     ("T.i", "amber", "I-AVL", "La <b>I</b> delante del identificador = <b>localizador</b>.")],
    fuente=FTE,
))

# 5) Tipos de línea
LIN = (96, 120, 372, 400)
escenas.append(carta(
    "lineas", "l", "TIPOS DE LÍNEA", "Las líneas",
    {"ini": "líneas-0.1", "pri": "principal-0.1", "ali": "alimentación-0.1", "rad": "radiales-0.1", "fru": "frustrada-0.1"},
    [Toma("0", AV),
     Toma("T.ini+0.5", AV, LIN, marcas=[("T.pri+0.2", (160, 196, 236, 398), "magenta"),
                                        ("T.ali", AV.une(c("FREEZ"), c("052°"), c("(5.7)")), "amber"),
                                        ("T.ali+0.4", AV.une(c("6200", clip=(250, 220, 285, 252)), c("(12.7)")), "amber"),
                                        ("T.rad", c("R-251"), "cyan"),
                                        ("T.rad+0.3", c("R-205"), "cyan"),
                                        ("T.fru", (146, 124, 184, 184), "red")])],
    [("T.ini", "cyan", "LAS LÍNEAS HABLAN", "Cada grosor y trazo tiene un significado."),
     ("T.pri", "magenta", "LÍNEA GRUESA Y CONTINUA", "Curso principal y <b>aproximación final</b>."),
     ("T.ali", "amber", "LÍNEA MEDIA · ALIMENTACIÓN", "Con <b>rumbo, altitud y distancia</b>: 052° · 6200 · 5.7"),
     ("T.rad", "cyan", "LÍNEA FINA", "Radiales: <b>R-251</b>, <b>R-205</b>."),
     ("T.fru", "red", "FINA CON RAYAS Y FLECHA", "Aproximación <b>frustrada</b>.")],
    fuente=FTE,
))

escenas.append(cierre("17", "Área de llegada terminal",
    f"""        <rect x="20" y="10" width="600" height="120" fill="#ffffff" stroke="var(--green)" stroke-width="4" />
        <path d="M120 120 A200 200 0 0 1 520 120" fill="none" stroke="var(--chart-ink)" stroke-width="4" />
        <path d="M320 120 L320 30 M200 60 L440 60" stroke="var(--magenta)" stroke-width="5" />
        <text x="320" y="110" text-anchor="middle" {M} font-size="34" fill="var(--chart-ink)">TAA</text>""", "área-0.1"))

montar(EP, "16", "VISTA EN PLANTA", escenas)
print("EP16 escenas:", [e[0] for e in escenas])
