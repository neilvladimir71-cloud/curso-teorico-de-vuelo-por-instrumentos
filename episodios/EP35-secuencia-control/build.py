"""Genera las escenas del EP35 con tools/escena.py y tools/carta.py.
Ejecutar desde la raíz: python episodios/EP35-secuencia-control/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP35-secuencia-control"
PDF = "../curso-vuelo-instrumentos.pdf"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'
FONDO = '<rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />'


def planta(id_, x, y, rot=0, col="var(--amber)", s=1.2):
    return (f'<g id="{id_}"><g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-18 -2 L16 -2 L22 0 L16 2 L-18 2 Z" fill="{col}" />'
            f'<path d="M2 -2 L-6 -20 L-1 -20 L8 -2 Z M2 2 L-6 20 L-1 20 L8 2 Z" fill="{col}" />'
            f'<path d="M-14 -2 L-20 -9 L-16 -9 L-10 -2 Z M-14 2 L-20 9 L-16 9 L-10 2 Z" fill="{col}" /></g></g>')


def chip(x, y, txt, col, w=None, id_=None):
    w = w or (len(txt) * 18 + 24)
    i = f' id="{id_}"' if id_ else ""
    return (f'<g{i}><rect x="{x}" y="{y}" width="{w}" height="44" rx="8" fill="var(--panel)" stroke="{col}" stroke-width="3" />'
            f'<text x="{x + w / 2}" y="{y + 32}" text-anchor="middle" {M} font-size="28" fill="{col}">{txt}</text></g>')


def check(id_, x, y, txt, col="var(--green)"):
    return (f'<g><rect x="{x}" y="{y}" width="40" height="40" rx="6" fill="none" stroke="var(--ink-dim)" stroke-width="3" />'
            f'<g id="{id_}"><path d="M{x + 8} {y + 20} L{x + 17} {y + 30} L{x + 33} {y + 9}" fill="none" stroke="{col}" stroke-width="6" /></g>'
            f'<text x="{x + 58}" y="{y + 31}" {M} font-size="30" fill="var(--ink)">{txt}</text></g>')


escenas = []

# 0) Gancho: la cadena de dependencias de un vuelo IFR
escenas.append(gancho(
    "35", "Secuencia de control", "Del plan al aterrizaje",
    f"""          {FONDO}
          <path d="M40 92 L600 92 L600 250 L40 250" fill="none" stroke="var(--magenta)" stroke-width="3" stroke-dasharray="12 8" />
          {chip(20, 40, "FSS", "var(--cyan)", 90)}{chip(130, 40, "ATIS", "var(--cyan)", 100)}{chip(250, 40, "DEL", "var(--cyan)", 90)}
          {chip(360, 40, "GND", "var(--cyan)", 90)}{chip(470, 40, "TWR", "var(--green)", 100)}
          {chip(470, 200, "DEP", "var(--green)", 100)}{chip(330, 200, "CTR", "var(--magenta)", 100)}
          {chip(190, 200, "APP", "var(--amber)", 100)}{chip(50, 200, "TWR", "var(--green)", 100)}
          {planta("g-av", 560, 160, 90)}""",
    "Cap. 2 · Control Sequence · LOA · págs. 2-13 a 2-15",
    {"ep": "episodio-0.05", "sub": "secuencia-0.1", "pun": "orden-0.1"},
    steps=[("move", "#g-av", "T.pun", "{y: 90}", 4.0), ("pulse", "#g-av", "T.sub", "560 160")],
    cap=2,
))

# 1) Haz tu tarea
escenas.append(contenido(
    "tarea", "a", "CONTROL SEQUENCE", "Haz tu tarea",
    {"ini": "flexible-0.1", "fre": "frecuencias-0.1", "dep": "dependencias-0.1", "alt": "alternativa-0.1",
     "vis": "visual-0.1", "emp": "empeoran-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <g id="a-l"><text x="30" y="50" {M} font-size="28" fill="var(--cyan)">ANTES DEL VUELO</text>
            {check("a-v1", 30, 90, "FRECUENCIAS ANOTADAS")}
            {check("a-v2", 30, 160, "DEPENDENCIAS DE LA RUTA")}
            {check("a-v3", 30, 230, "UNA ALTERNATIVA")}</g>
          <g id="a-m"><rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
            <path d="M40 60 Q120 20 200 60 Q300 30 360 80 Q420 140 360 220 Q300 300 180 280 Q60 300 40 220 Q0 140 40 60 Z"
              fill="var(--ink-dim)" fill-opacity="0.45" />
            <text x="120" y="170" {M} font-size="30" fill="#ffffff">IMC</text>
            <rect x="440" y="40" width="180" height="260" rx="14" fill="var(--green)" fill-opacity="0.22" stroke="var(--green)" stroke-width="3" />
            <text x="470" y="90" {M} font-size="30" fill="var(--green)">VMC</text>
            <text x="456" y="280" {M} font-size="28" fill="var(--green)">MÁS CERCA</text>
            <path id="a-fl" d="M250 170 L470 170" stroke="var(--amber)" stroke-width="4" stroke-dasharray="10 8" />
            {planta("a-av", 230, 170, 0)}</g>"""}],
    [("EL SISTEMA ES FLEXIBLE", "cyan", "Si haces tu tarea: <b>frecuencias</b>, dependencias y <b>alternativa</b>.", "T.ini"),
     ("TIEMPO VISUAL MÁS CERCANO", "green", "Sabe dónde está la <b>VMC</b> para ir allá si todo empeora.", "T.vis")],
    ocultos=["#a-v1", "#a-v2", "#a-v3", "#a-m", "#a-fl"],
    steps=[("show", "#a-v1", "T.fre"), ("show", "#a-v2", "T.dep"), ("show", "#a-v3", "T.alt"),
           ("show", "#a-m", "T.vis"), ("hide", "#a-l", "T.vis+0.4"), ("show", "#a-fl", "T.emp-1.2"),
           ("move", "#a-av", "T.emp-1.0", "{x: 270}", 2.0)],
))

# 2) Vuelo con torre (salida): Fig. 2-16 original, fila a fila
P214 = Pagina(EP, "pag2-14", PDF, 64)
COL = 38, 200  # primera columna de la Fig. 2-16 (pt)


def fila(y0, y1):
    return (COL[0], y0, COL[1], y1)


R_FSS, R_ATIS, R_DEL = fila(398, 452), fila(240, 303), fila(305, 339)
R_GND, R_TWR, R_DEP = fila(454, 489), fila(584, 630), fila(193, 238)
R_HIW, R_EFAS = fila(491, 526), fila(632, 660)

escenas.append(carta(
    "torre", "t", "FIG. 2-16 · CON TORRE", "Con torre",
    {"ini": "veamos-0.1", "est": "estación-0.1", "ati": "atis-0.1", "ent": "entrega-0.1", "tie": "tierra-0.1",
     "tor": "torre@2-0.1", "tra": "transpondedor-0.1", "sal": "salida@3-0.1"},
    [Toma("0", P214),
     Toma("T.est-0.6", P214, R_FSS, marcas=[("T.est+0.4", R_FSS)]),
     Toma("T.ati-0.4", P214, R_ATIS, directo=True, marcas=[("T.ati+0.3", R_ATIS)]),
     Toma("T.ent-0.4", P214, R_DEL, directo=True, marcas=[("T.ent+0.3", R_DEL)]),
     Toma("T.tie-0.4", P214, R_GND, directo=True, marcas=[("T.tie+0.3", R_GND)]),
     Toma("T.tor-0.4", P214, R_TWR, directo=True, marcas=[("T.tor+0.3", R_TWR, "green")]),
     Toma("T.tra", P214, R_DEP, directo=True, marcas=[("T.sal", R_DEP, "green")])],
    notas=[("T.ini", "cyan", "SALIDA Y LLEGADA CON TORRE", "Las dependencias, <b>en orden</b>, en la Fig. 2-16."),
           ("T.est", "amber", "1 · FSS", "Pronóstico y plan de vuelo: <b>1-800-WX-BRIEF</b>."),
           ("T.ent", "amber", "2 · ATIS → 3 · CLEARANCE", "Condiciones, aproximación en uso y <b>autorización de salida</b>."),
           ("T.tie", "green", "4 GND · 5 TWR · 6 DEP", "Rodaje, despegue y, con tu <b>transpondedor</b> en radar, salida.")],
    fuente="FAA-H-8083-15B · Fig. 2-16",
))

# 3) En ruta y llegada (planta)
escenas.append(contenido(
    "ruta", "r", "CONTROL SEQUENCE · EN RUTA", "En ruta y llegada",
    {"ini": "centro@1-0.1", "ent": "centros-0.1", "tra": "transferencias-0.1", "ant": "antes-0.1", "ati": "atis-0.1",
     "met": "meteorología-0.1", "avi": "avísale-0.1", "cen": "centro@2-0.1", "apr": "aproximación-0.1",
     "tor": "torre-0.1", "cie": "cierra-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <rect x="0" y="0" width="300" height="340" fill="var(--magenta)" fill-opacity="0.12" />
          <rect x="300" y="0" width="340" height="340" fill="var(--magenta)" fill-opacity="0.06" />
          <text x="20" y="44" {M} font-size="28" fill="var(--magenta)">CENTRO 1</text>
          <text x="320" y="44" {M} font-size="28" fill="var(--magenta)">CENTRO 2</text>
          <line id="r-lim" x1="300" y1="0" x2="300" y2="340" stroke="var(--magenta)" stroke-width="4" stroke-dasharray="10 8" />
          <path d="M20 200 L620 200" stroke="var(--magenta)" stroke-width="3" />
          <g id="r-ap"><circle cx="560" cy="200" r="70" fill="var(--amber)" fill-opacity="0.14" stroke="var(--amber)" stroke-width="3" />
            <text x="580" y="122" {M} font-size="28" fill="var(--amber)">APP</text></g>
          <g id="r-tw"><rect x="545" y="194" width="40" height="12" fill="#3b4652" />
            <text x="536" y="262" {M} font-size="28" fill="var(--green)">TWR</text></g>
          <g id="r-bu"><rect x="20" y="70" width="440" height="88" rx="12" fill="var(--panel)" stroke="var(--cyan)" stroke-width="3" />
            <text x="40" y="106" {M} font-size="28" fill="var(--cyan)">ATIS · METEOROLOGÍA</text>
            <g id="r-ok"><text x="40" y="144" {M} font-size="28" fill="var(--green)">✓ AVISA A ATC ANTES</text></g></g>
          <g id="r-ce"><rect x="330" y="70" width="210" height="56" rx="10" fill="var(--green)" fill-opacity="0.85" />
            <text x="435" y="108" text-anchor="middle" {M} font-size="28" fill="#ffffff">IFR CERRADO</text></g>
          {planta("r-av", 60, 200, 0)}"""}],
    [("CENTRO (ARTCC)", "magenta", "Te lleva en ruta; entre centros <b>coordinan</b> las transferencias.", "T.ini"),
     ("ANTES DE DEJAR LA FRECUENCIA", "cyan", "Para el ATIS o la meteorología, <b>avisa al controlador</b>.", "T.ant"),
     ("APROXIMACIÓN → TORRE", "green", "La torre <b>cierra tu plan</b> de vuelo al aterrizar.", "T.cen")],
    ocultos=["#r-ap", "#r-tw", "#r-bu", "#r-ok", "#r-ce"],
    steps=[("move", "#r-av", "T.ini", "{x: 200}", 3.0), ("pulse", "#r-lim", "T.tra", "300 170"),
           ("move", "#r-av", "T.tra", "{x: 300}", 1.6), ("show", "#r-bu", "T.ati"), ("show", "#r-ok", "T.avi"),
           ("hide", "#r-bu", "T.cen-0.2"), ("show", "#r-ap", "T.apr"), ("move", "#r-av", "T.apr", "{x: 470}", 2.0),
           ("show", "#r-tw", "T.tor"), ("move", "#r-av", "T.tor+0.2", "{x: 500}", 1.2), ("show", "#r-ce", "T.cie")],
))

# 4) ACTUALIZACIÓN: EFAS y HIWAS ya no existen (Fig. 2-16)
escenas.append(carta(
    "hoy", "h", "ACTUALIZACIÓN · EFAS / HIWAS", "Ya no existen",
    {"ini": "manual-0.1", "efa": "efas-0.1", "hiw": "jaiwas-0.1", "exi": "existen-0.1", "hoy": "hoy-0.1",
     "fli": "flight-0.1", "fis": "efe-0.1", "atc": "propio-0.1"},
    [Toma("0", P214),
     Toma("T.ini+0.2", P214, R_EFAS, marcas=[("T.ini+1.1", R_EFAS, "red")]),
     Toma("T.hiw+0.8", P214, R_HIW, directo=True, marcas=[("T.hiw+1.7", R_HIW, "red")])],
    notas=[("T.efa", "red", "EFAS · HIWAS", "EFAS <b>ya no existe</b>; HIWAS, <b>suspendido en 2020</b>."),
           ("T.hoy", "green", "HOY", "<b>Flight Service</b> por radio · <b>FIS-B</b> · el propio ATC.")],
    fuente="FAA-H-8083-15B · Fig. 2-16 · Federal Register 2019-26386",
))

# 5) Sin torre
escenas.append(contenido(
    "sintorre", "s", "CONTROL SEQUENCE · SIN TORRE", "Sin torre",
    {"ini": "torre-0.1", "lla": "llamas-0.1", "lat": "latitud-0.1", "aut": "autorización-0.1", "tel": "teléfono-0.1",
     "uni": "unicom-0.1", "hor": "hora@1-0.1", "air": "aire-0.1", "des": "despegue-0.1", "cen": "centro-0.1",
     "apr": "aproximación-0.1", "vis": "visual-0.1", "can": "cancelar-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <g id="s-a">{chip(20, 20, "FSS ☎", "var(--cyan)", 150)}
            <g id="s-ll"><text x="200" y="52" {M} font-size="28" fill="var(--cyan)">LAT / LONG</text></g>
            <g id="s-cl">{chip(20, 90, "☎ / UNICOM", "var(--amber)", 230)}
              <text x="270" y="122" {M} font-size="28" fill="var(--amber)">AUTORIZACIÓN</text></g>
            <g id="s-vo"><circle cx="90" cy="250" r="56" fill="none" stroke="var(--red)" stroke-width="5" />
              <line x1="90" y1="250" x2="90" y2="210" stroke="var(--red)" stroke-width="5" />
              <line x1="90" y1="250" x2="120" y2="262" stroke="var(--red)" stroke-width="5" />
              <text x="170" y="240" {M} font-size="30" fill="var(--red)">VOID TIME</text>
              <text x="170" y="282" {M} font-size="28" fill="var(--ink)">en el aire antes</text></g></g>
          <g id="s-b"><rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
            <path d="M40 260 Q200 80 360 120 T600 260" fill="none" stroke="var(--magenta)" stroke-width="3" stroke-dasharray="12 8" />
            <rect x="20" y="262" width="60" height="10" fill="#3b4652" /><rect x="570" y="262" width="60" height="10" fill="#3b4652" />
            <g id="s-ct">{chip(170, 30, "CTR", "var(--magenta)", 100)}</g>
            <g id="s-ap">{chip(420, 80, "APP", "var(--amber)", 100)}</g>
            <g id="s-vm"><rect x="340" y="180" width="290" height="56" rx="10" fill="var(--green)" fill-opacity="0.85" />
              <text x="485" y="218" text-anchor="middle" {M} font-size="28" fill="#ffffff">VMC: CANCEL IFR</text></g></g>"""}],
    [("SIN TORRE", "amber", "FSS: plan de vuelo y <b>lat/long</b> del aeródromo.", "T.ini"),
     ("VOID TIME", "red", "Debes estar en el aire <b>antes</b> de la hora límite.", "T.hor"),
     ("CANCELAR IFR", "green", "Si el tiempo es visual, puedes cancelar <b>antes de aterrizar</b>.", "T.vis")],
    ocultos=["#s-ll", "#s-cl", "#s-vo", "#s-b", "#s-ct", "#s-ap", "#s-vm"],
    steps=[("show", "#s-ll", "T.lat"), ("show", "#s-cl", "T.aut"), ("show", "#s-vo", "T.hor"), ("pulse", "#s-vo", "T.air", "90 250"),
           ("show", "#s-b", "T.des"), ("hide", "#s-a", "T.des+0.4"), ("show", "#s-ct", "T.cen"), ("show", "#s-ap", "T.apr"),
           ("show", "#s-vm", "T.can"), ("pulse", "#s-vm", "T.can+0.4", "485 208")],
))

# 6) Letters of Agreement
escenas.append(contenido(
    "loa", "l", "LETTERS OF AGREEMENT (LOA)", "Las LOA",
    {"ini": "casualidad-0.1", "don": "dónde-0.1", "alt": "altitud-0.1", "fij": "fijan-0.1", "car": "cartas-0.1",
     "loa": "ele-0.1", "inf": "información-0.1", "nin": "ninguna-0.1", "ano": "anota-0.1", "tra": "transferencias-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <g id="l-a"><rect x="0" y="0" width="320" height="340" fill="var(--magenta)" fill-opacity="0.14" />
            <rect x="320" y="0" width="320" height="340" fill="var(--cyan)" fill-opacity="0.12" />
            <text x="20" y="44" {M} font-size="28" fill="var(--magenta)">DEPENDENCIA A</text>
            <text x="340" y="44" {M} font-size="28" fill="var(--cyan)">DEPENDENCIA B</text>
            <line x1="320" y1="0" x2="320" y2="340" stroke="var(--ink)" stroke-width="3" stroke-dasharray="10 8" />
            <path d="M20 230 L620 230" stroke="var(--magenta)" stroke-width="3" />
            <g id="l-pt"><circle cx="320" cy="230" r="14" fill="var(--amber)" />
              <text x="336" y="290" {M} font-size="28" fill="var(--amber)">HANDOFF · ALT</text></g>
            <g id="l-doc"><rect x="250" y="80" width="140" height="90" rx="8" fill="var(--chart-paper)" stroke="var(--amber)" stroke-width="4" />
              <text x="320" y="138" text-anchor="middle" {M} font-size="32" fill="var(--chart-ink)">LOA</text></g>
            {planta("l-av", 80, 230, 0)}</g>
          <g id="l-b"><rect x="0" y="0" width="640" height="340" fill="var(--chart-paper)" />
            <text x="20" y="40" {M} font-size="28" fill="var(--chart-ink)">CARTA EN RUTA (ejemplo)</text>
            <path d="M20 200 L620 200" stroke="var(--chart-ink)" stroke-width="3" />
            <path d="M320 140 L320 250" stroke="var(--chart-ink)" stroke-width="2" stroke-dasharray="4 6" />
            <g id="l-no"><circle cx="320" cy="200" r="22" fill="none" stroke="var(--amber)" stroke-width="5" />
              <path d="M346 186 L420 120" stroke="var(--amber)" stroke-width="4" />
              <text x="380" y="110" {M} font-size="30" fill="var(--chart-ink)">HANDOFF</text></g>
            <g id="l-x"><text x="40" y="290" {M} font-size="28" fill="var(--red)">✗ NO PUBLICADO POR LA FAA</text></g></g>"""}],
    [("NADA ES CASUALIDAD", "amber", "Las LOA fijan <b>dónde</b> y a qué <b>altitud</b> te transfieren.", "T.don"),
     ("NO PUBLICADAS", "red", "No aparecen en ninguna <b>publicación de la FAA</b>.", "T.inf"),
     ("BUENA PRÁCTICA", "green", "Anota en tu carta en ruta <b>los puntos de transferencia</b>.", "T.ano")],
    ocultos=["#l-pt", "#l-doc", "#l-b", "#l-no", "#l-x"],
    steps=[("move", "#l-av", "T.don", "{x: 240}", 2.4), ("show", "#l-pt", "T.alt"), ("show", "#l-doc", "T.car"),
           ("pulse", "#l-doc", "T.loa", "320 125"), ("show", "#l-b", "T.inf"), ("hide", "#l-a", "T.inf+0.4"),
           ("show", "#l-x", "T.nin"), ("show", "#l-no", "T.ano+0.4"), ("pulse", "#l-no", "T.tra", "320 200")],
))

# 7) Repaso
escenas.append(contenido(
    "repaso", "k", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "fre": "frecuencias-0.1", "alt": "alternativa-0.1", "vis": "visual-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          {check("k-v1", 40, 60, "FRECUENCIAS ANOTADAS")}
          {check("k-v2", 40, 140, "UNA ALTERNATIVA")}
          {check("k-v3", 40, 220, "VMC MÁS CERCANA")}"""}],
    [("SECUENCIA DE CONTROL", "amber", "Frecuencias, alternativa y <b>tiempo visual</b> localizado.", "T.ini")],
    ocultos=["#k-v1", "#k-v2", "#k-v3"],
    steps=[("show", "#k-v1", "T.fre"), ("show", "#k-v2", "T.alt"), ("show", "#k-v3", "T.vis")],
))

escenas.append(cierre("36", "Cap. 3 · Factores humanos",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--cyan)" stroke-width="4" />
        <text x="44" y="82" {M} font-size="28" fill="var(--cyan)">HUMAN FACTORS · CAP. 3</text>""", "capítulo-0.1"))

montar(EP, "35", "Secuencia", escenas)
print("EP35 escenas:", [e[0] for e in escenas])
