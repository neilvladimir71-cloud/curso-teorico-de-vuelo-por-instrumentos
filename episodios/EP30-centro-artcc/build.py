"""Genera las escenas del EP30 con tools/escena.py y tools/carta.py.
Ejecutar desde la raíz: python episodios/EP30-centro-artcc/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP30-centro-artcc"
PDF = "../curso-vuelo-instrumentos.pdf"
CUG = "referencias/FAA-Chart-Users-Guide-2026-07-09.pdf"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'


def planta(id_, x, y, rot=0, col="var(--amber)", s=1.3):
    """Avión en vista cenital (morro hacia la derecha con rot=0), centrado en x, y."""
    return (f'<g id="{id_}"><g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-18 -2 L16 -2 L22 0 L16 2 L-18 2 Z" fill="{col}" />'
            f'<path d="M2 -2 L-6 -20 L-1 -20 L8 -2 Z M2 2 L-6 20 L-1 20 L8 2 Z" fill="{col}" />'
            f'<path d="M-14 -2 L-20 -9 L-16 -9 L-10 -2 Z M-14 2 L-20 9 L-16 9 L-10 2 Z" fill="{col}" /></g></g>')


def antena(x, y, col="var(--green)"):
    """Antena remota de transmisión/recepción (base en x, y)."""
    return (f'<g transform="translate({x} {y})"><path d="M-12 0 L0 -44 L12 0" fill="none" stroke="{col}" stroke-width="4" />'
            f'<line x1="-7" y1="-20" x2="7" y2="-20" stroke="{col}" stroke-width="3" />'
            f'<path d="M-16 -52 A20 20 0 0 1 16 -52" fill="none" stroke="{col}" stroke-width="3" /></g>')


escenas = []

# 0) Gancho: del TRACON a la ruta
escenas.append(gancho(
    "30", "El Centro (ARTCC)", "ARSR · Sectores · Frecuencias",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          <path d="M150 30 L620 20 L630 320 L170 320 Z" fill="var(--cyan)" fill-opacity="0.08" stroke="var(--cyan)" stroke-width="3" stroke-dasharray="14 8" />
          <text x="400" y="66" {M} font-size="30" fill="var(--cyan)">ARTCC</text>
          <circle cx="110" cy="230" r="80" fill="var(--magenta)" fill-opacity="0.15" stroke="var(--magenta)" stroke-width="3" />
          <text x="62" y="236" {M} font-size="28" fill="var(--magenta)">TRACON</text>
          <path d="M110 230 L560 140" stroke="var(--amber)" stroke-width="4" stroke-dasharray="12 8" />
          {planta("g-av", 420, 168, -11)}""",
    "Cap. 2 · ARTCC · págs. 2-7 y 2-10",
    {"ep": "episodio-0.05", "sub": "centro@1-0.1", "pun": "ruta-0.1"},
    steps=[("pulse", "#g-av", "T.pun", "420 168")],
    cap=2,
))

# 1) ARTCC, ARSR y ERAM
escenas.append(contenido(
    "artcc", "a", "AIR ROUTE TRAFFIC CONTROL CENTER", "El Centro",
    {"ini": "centro-0.1", "sep": "separados-0.1", "ifr": "i-0.1", "lar": "largo-0.1", "tra": "transpondedor-0.1",
     "ter": "terminal-0.1", "hoy": "hoy-0.1", "era": "eram-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          <g id="a-rad"><path d="M70 300 m-150 0 a150 150 0 0 1 300 0" fill="none" stroke="var(--green)" stroke-opacity="0.35" stroke-width="3" />
            <path d="M70 300 m-260 0 a260 260 0 0 1 520 0" fill="none" stroke="var(--green)" stroke-opacity="0.25" stroke-width="3" />
            <path d="M70 300 m-380 0 a380 380 0 0 1 760 0" fill="none" stroke="var(--green)" stroke-opacity="0.18" stroke-width="3" />
            {antena(70, 320)}
            <text x="100" y="322" {M} font-size="28" fill="var(--green)">ARSR</text></g>
          <line x1="20" y1="250" x2="620" y2="110" stroke="var(--magenta)" stroke-width="5" />
          {planta("a-av1", 180, 213, -13)}
          {planta("a-av2", 460, 147, -13)}
          <g id="a-sep"><path d="M190 180 L450 120" stroke="var(--cyan)" stroke-width="3" />
            <path d="M190 166 L190 194 M450 106 L450 134" stroke="var(--cyan)" stroke-width="3" />
            <text x="200" y="118" {M} font-size="28" fill="var(--cyan)" transform="rotate(-13 200 118)">SEPARACIÓN IFR</text></g>
          <g id="a-xp"><path d="M486 128 A26 26 0 0 1 486 166" fill="none" stroke="var(--cyan)" stroke-width="4" />
            <path d="M500 116 A42 42 0 0 1 500 178" fill="none" stroke="var(--cyan)" stroke-width="4" /></g>
          <g id="a-era"><rect x="420" y="250" width="200" height="66" rx="10" fill="var(--amber)" fill-opacity="0.15" stroke="var(--amber)" stroke-width="3" />
            <text x="520" y="294" text-anchor="middle" {M} font-size="30" fill="var(--amber)">ERAM</text></g>"""}],
    [("ARTCC", "cyan", "Separa los vuelos <b>IFR en la estructura en ruta</b>.", "T.ini"),
     ("ARSR", "green", "Radar de <b>largo alcance</b>: misma tecnología básica que el terminal.", "T.lar"),
     ("ACTUALIZACIÓN · ERAM", "amber", "Hoy los centros usan <b>ERAM</b> (≈ 2015).", "T.hoy")],
    ocultos=["#a-rad", "#a-sep", "#a-xp", "#a-era"],
    steps=[("show", "#a-sep", "T.sep"), ("show", "#a-rad", "T.lar"), ("show", "#a-xp", "T.tra"),
           ("pulse", "#a-av2", "T.tra", "460 147"), ("show", "#a-era", "T.era"), ("pulse", "#a-era", "T.era+0.3", "520 283")],
))

# 2) Lluvia en el radar antiguo del Centro — Fig. 2-11 y 2-12 originales
P210 = Pagina(EP, "pag2-10", PDF, 60)
escenas.append(carta(
    "lluvia", "l", "RADAR ANTIGUO DEL CENTRO", "Barras y letras H",
    {"ini": "lluvia@1-0.1", "ant": "antiguos-0.1", "bar": "barras-0.1", "hac": "hache-0.1", "mod": "moderada@1-0.1",
     "alt": "altos-0.1", "des": "desconfía-0.1", "mod2": "moderada@2-0.1", "peo": "peor-0.1"},
    [Toma("0", P210),
     Toma("T.ant+0.4", P210, (80, 315, 205, 430),
          marcas=[("T.bar", (119, 339, 150, 405), "cyan"), ("T.hac", (138, 347, 163, 385)),
                  ("T.mod2", (116, 336, 168, 408), "red")])],
    notas=[("T.ini", "cyan", "FIG. 2-11 · 2-12", "Pantallas del Centro: el <b>radar antiguo</b>."),
           ("T.bar", "cyan", "/// = LIGERA", "Barras inclinadas: precipitación <b>ligera</b>."),
           ("T.hac", "amber", "H = MODERADA", "Letras H: lluvia <b>moderada</b>."),
           ("T.des", "red", "¡DESCONFÍA DE LA H!", "No ve niveles más altos: adentro puede haber <b>algo peor</b>.")],
    fuente="FAA · Fig. 2-11 y 2-12",
))

# 3) Pantallas nuevas: tres tonos de azul
escenas.append(contenido(
    "azul", "z", "PANTALLA NUEVA", "Tres tonos de azul",
    {"ini": "pantallas-0.1", "tres": "tres-0.1", "azu": "azul-0.1", "eli": "elige-0.1", "tap": "tapar-0.1",
     "esp": "esperes-0.1", "pan": "pantalla-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#05080b" />
          <rect x="10" y="10" width="620" height="320" fill="none" stroke="var(--panel-edge)" stroke-width="3" />
          <g id="z-dat"><rect x="404" y="146" width="14" height="14" fill="none" stroke="var(--green)" stroke-width="3" />
            <line x1="418" y1="146" x2="440" y2="124" stroke="var(--green)" stroke-width="2" />
            <text x="444" y="104" {M} font-size="28" fill="var(--green)">AAL12</text>
            <text x="444" y="134" {M} font-size="28" fill="var(--green)">350 45</text></g>
          <g id="z-wx">
            <g id="z-b1"><ellipse cx="190" cy="170" rx="150" ry="110" fill="var(--class-d)" fill-opacity="0.35" /></g>
            <g id="z-b2"><ellipse cx="200" cy="170" rx="100" ry="72" fill="var(--sky)" fill-opacity="0.75" /></g>
            <g id="z-b3"><ellipse cx="210" cy="168" rx="52" ry="38" fill="var(--chart-blue)" /></g>
            <g id="z-big"><ellipse cx="440" cy="130" rx="110" ry="70" fill="var(--chart-blue)" fill-opacity="0.95" /></g></g>
          <g id="z-sel"><rect x="24" y="270" width="250" height="48" rx="8" fill="var(--panel)" stroke="var(--green)" stroke-width="3" />
            <text x="40" y="304" {M} font-size="28" fill="var(--green)">WX · NIVEL</text></g>
          <g id="z-off"><rect x="400" y="250" width="214" height="60" rx="8" fill="var(--amber)" fill-opacity="0.15" stroke="var(--amber)" stroke-width="3" />
            <text x="507" y="290" text-anchor="middle" {M} font-size="28" fill="var(--amber)">WX OFF</text></g>"""}],
    [("3 TONOS DE AZUL", "cyan", "Así muestran la lluvia las <b>pantallas nuevas</b>.", "T.tres"),
     ("EL CONTROLADOR ELIGE", "green", "Qué <b>nivel</b> quiere ver.", "T.eli"),
     ("TAPA LOS DATOS", "red", "Oculta los <b>bloques de datos</b>.", "T.tap"),
     ("NO SIEMPRE EN PANTALLA", "amber", "No esperes ver la lluvia <b>todo el tiempo</b>.", "T.esp")],
    ocultos=["#z-b1", "#z-b2", "#z-b3", "#z-big", "#z-sel", "#z-off"],
    steps=[("show", "#z-b1", "T.tres"), ("show", "#z-b2", "T.tres+0.3"), ("show", "#z-b3", "T.tres+0.6"),
           ("show", "#z-sel", "T.eli"), ("hide", "#z-b3", "T.eli+0.4"), ("hide", "#z-b2", "T.eli+0.8"),
           ("show", "#z-b2", "T.eli+1.4"), ("show", "#z-b3", "T.eli+1.8"),
           ("show", "#z-big", "T.tap"), ("hide", "#z-wx", "T.esp"), ("show", "#z-off", "T.esp")],
))

# 4) Sectores: planta, altos/bajos y antenas remotas
escenas.append(contenido(
    "sectores", "s", "SECTORES DEL CENTRO", "Sectores",
    {"ini": "divide-0.1", "ter": "terminal-0.1", "alt": "altitud-0.1", "alto": "altos-0.1", "baj": "bajos-0.1",
     "cad": "cada-0.1", "fre": "frecuencias-0.1", "ant": "antenas-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          <g id="s-pl"><path d="M40 40 L600 30 L620 310 L30 320 Z" fill="none" stroke="var(--cyan)" stroke-width="4" />
            <path d="M40 40 L300 36 L320 170 L36 180 Z" fill="var(--cyan)" fill-opacity="0.18" />
            <path d="M300 36 L600 30 L610 160 L320 170 Z" fill="var(--magenta)" fill-opacity="0.16" />
            <path d="M36 180 L320 170 L330 316 L30 320 Z" fill="var(--green)" fill-opacity="0.16" />
            <path d="M320 170 L610 160 L620 310 L330 316 Z" fill="var(--violet)" fill-opacity="0.22" />
            <path d="M300 36 L330 316 M36 180 L610 160" stroke="var(--cyan)" stroke-width="3" stroke-dasharray="10 6" />
            <text x="120" y="120" {M} font-size="28" fill="var(--ink)">SECTOR 1</text>
            <text x="400" y="110" {M} font-size="28" fill="var(--ink)">SECTOR 2</text>
            <text x="110" y="260" {M} font-size="28" fill="var(--ink)">SECTOR 3</text>
            <text x="410" y="250" {M} font-size="28" fill="var(--ink)">SECTOR 4</text></g>
          <g id="s-v"><rect x="40" y="30" width="560" height="140" fill="var(--violet)" fill-opacity="0.25" stroke="var(--violet)" stroke-width="3" />
            <rect x="40" y="170" width="560" height="130" fill="var(--cyan)" fill-opacity="0.18" stroke="var(--cyan)" stroke-width="3" />
            <rect x="40" y="300" width="560" height="30" fill="var(--earth)" />
            <text id="s-ta" x="320" y="110" text-anchor="middle" {M} font-size="34" fill="var(--violet)">SECTOR ALTO</text>
            <text id="s-tb" x="320" y="250" text-anchor="middle" {M} font-size="34" fill="var(--cyan)">SECTOR BAJO</text></g>
          <g id="s-net"><rect x="270" y="130" width="100" height="70" rx="8" fill="var(--panel)" stroke="var(--cyan)" stroke-width="3" />
            <text x="320" y="176" text-anchor="middle" {M} font-size="28" fill="var(--cyan)">ARTCC</text>
            <g id="s-ants"><path d="M270 150 L90 90 M370 150 L540 80 M270 185 L110 280 M370 185 L540 290" stroke="var(--green)" stroke-width="3" stroke-dasharray="8 6" />
              {antena(80, 100)}{antena(560, 90)}{antena(100, 300)}{antena(560, 310)}
              <text x="110" y="70" {M} font-size="28" fill="var(--amber)">133.35</text>
              <text x="420" y="60" {M} font-size="28" fill="var(--amber)">127.7</text>
              <text x="130" y="320" {M} font-size="28" fill="var(--amber)">132.45</text>
              <text x="380" y="320" {M} font-size="28" fill="var(--amber)">126.45</text></g></g>"""}],
    [("SECTORES", "cyan", "Como en el <b>espacio terminal</b>.", "T.ini"),
     ("ALTOS Y BAJOS", "violet", "Casi todo el Centro se divide <b>por altitud</b>.", "T.alt"),
     ("EQUIPO + FRECUENCIAS", "green", "Cada sector con sus controladores y <b>antenas remotas</b>.", "T.cad")],
    ocultos=["#s-pl", "#s-v", "#s-ta", "#s-tb", "#s-net", "#s-ants"],
    steps=[("show", "#s-pl", "T.ini"), ("hide", "#s-pl", "T.alt-0.3"), ("show", "#s-v", "T.alt"),
           ("show", "#s-ta", "T.alto"), ("show", "#s-tb", "T.baj"),
           ("hide", "#s-v", "T.cad-0.3"), ("show", "#s-net", "T.cad"), ("show", "#s-ants", "T.ant")],
))

# 5) Frecuencias — Fig. 2-13 original (listado del A/FD) — ACTUALIZACIÓN Chart Supplement
escenas.append(carta(
    "frecuencias", "f", "FRECUENCIAS DEL CENTRO", "¿Dónde están?",
    {"ini": "dónde-0.1", "man": "manual-0.1", "fnl": "final-0.1", "dir": "directorio-0.1", "hoy": "hoy-0.1",
     "car": "cartas-0.1"},
    [Toma("0", P210),
     Toma("T.man", P210, (292, 44, 570, 200),
          marcas=[("T.fnl", (296, 48, 522, 66)), ("T.dir", (330, 80, 412, 94), "cyan"), ("T.dir+0.4", (486, 65, 520, 81), "cyan")])],
    notas=[("T.ini", "cyan", "FRECUENCIAS", "Cada Centro publica sus <b>sitios y frecuencias</b>."),
           ("T.man", "amber", "FIG. 2-13 · A/FD", "Listado de <b>Fort Worth Center</b> en el manual."),
           ("T.hoy", "amber", "ACTUALIZACIÓN", "Hoy: <b>Chart Supplement</b> y también las <b>cartas en ruta</b>.")],
    fuente="FAA-H-8083-15B · Fig. 2-13",
))

# 6) Varios estados, mismo controlador — símbolo real de carta en ruta (FAA Chart User's Guide)
CUGP = Pagina(EP, "cug-enroute", CUG, 87)
MAPA = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#0b1a2a" />
          <path d="M20 40 L220 30 L230 200 L30 210 Z M220 30 L420 40 L410 190 L230 200 Z M420 40 L620 30 L610 200 L410 190 Z
                   M30 210 L230 200 L240 390 L20 400 Z M230 200 L410 190 L430 380 L240 390 Z M410 190 L610 200 L620 400 L430 380 Z"
                fill="var(--chart-green)" fill-opacity="0.18" stroke="var(--ink-dim)" stroke-width="2" />
          <path id="e-ctr" d="M60 70 L560 60 L580 360 L70 370 Z" fill="var(--cyan)" fill-opacity="0.12" stroke="var(--cyan)" stroke-width="5" stroke-dasharray="16 8" />
          <text x="320" y="230" text-anchor="middle" {M} font-size="34" fill="var(--cyan)">1 CENTRO</text>
          <text x="320" y="272" text-anchor="middle" {M} font-size="28" fill="var(--ink)">VARIOS ESTADOS</text>
          {antena(140, 160)}{antena(500, 150)}{antena(150, 340)}{antena(510, 340)}
        </svg>"""
escenas.append(carta(
    "estados", "e", "VARIOS ESTADOS", "Un solo Centro",
    {"ini": "área-0.1", "est": "estados-0.1", "por": "eso-0.1", "vol": "volar-0.1", "rem": "remota-0.1",
     "mis": "mismo-0.1", "con": "controlador-0.1", "fre": "frecuencias-0.1"},
    [Toma("0", CUGP),
     Toma("T.por", CUGP, (455, 252, 580, 318),
          marcas=[("T.rem", (459, 287, 505, 315), "magenta"), ("T.con", (462, 289, 503, 298), "green"),
                  ("T.fre", (465, 304, 498, 314))])],
    notas=[("T.ini", "cyan", "ÁREA DEL CENTRO", "Un Centro cubre <b>varios estados</b>."),
           ("T.vol", "magenta", "FAA CHART USER'S GUIDE", "Sitio remoto del Centro con <b>su frecuencia</b> en la carta en ruta."),
           ("T.mis", "green", "MISMO CONTROLADOR", "Otra antena, <b>otra frecuencia</b>.")],
    paneles=[("e-mapa", MAPA, None, "T.por-0.3")],
))

# 7) Repaso
escenas.append(contenido(
    "repaso", "r", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "sep": "separa-0.1", "llu": "lluvia-0.1", "fre": "frecuencias-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          <g transform="translate(0 60)"><g id="r-a"><line x1="20" y1="120" x2="200" y2="80" stroke="var(--magenta)" stroke-width="4" />
            {planta("r-av", 110, 100, -13)}
            <text x="30" y="190" {M} font-size="28" fill="var(--cyan)">EN RUTA</text></g>
          <g id="r-b"><ellipse cx="320" cy="110" rx="70" ry="50" fill="var(--ink-dim)" fill-opacity="0.3" />
            <text x="290" y="124" {M} font-size="40" fill="var(--amber)">H</text>
            <text x="268" y="190" {M} font-size="28" fill="var(--red)">¿PEOR?</text></g>
          <g id="r-c"><rect x="450" y="60" width="150" height="100" rx="6" fill="none" stroke="var(--chart-blue)" stroke-width="3" stroke-dasharray="4 3" />
            <text x="525" y="100" text-anchor="middle" {M} font-size="28" fill="var(--class-d)">CENTER</text>
            <text x="525" y="140" text-anchor="middle" {M} font-size="28" fill="var(--amber)">132.15</text>
            <text x="440" y="190" {M} font-size="28" fill="var(--green)">FRECUENCIAS</text></g></g>"""}],
    [("EN RUTA", "cyan", "El Centro te <b>separa</b>.", "T.ini"),
     ("H = MODERADA", "red", "Puede esconder <b>algo peor</b>.", "T.llu"),
     ("FRECUENCIAS", "green", "<b>Chart Supplement</b> y cartas en ruta.", "T.fre")],
    ocultos=["#r-a", "#r-b", "#r-c"],
    steps=[("show", "#r-a", "T.sep"), ("show", "#r-b", "T.llu"), ("show", "#r-c", "T.fre")],
))

escenas.append(cierre("31", "Centro: aproximación y salida",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--cyan)" stroke-width="4" />
        <path d="M40 110 L140 110 L300 40" fill="none" stroke="var(--amber)" stroke-width="4" />
        <text x="330" y="62" {M} font-size="30" fill="var(--cyan)">CENTER · MVA</text>
        <text x="330" y="108" {M} font-size="30" fill="var(--amber)">“WHEN ABLE”</text>""", "centro-0.1"))

montar(EP, "30", "CENTRO ARTCC", escenas)
print("EP30 escenas:", [e[0] for e in escenas])
