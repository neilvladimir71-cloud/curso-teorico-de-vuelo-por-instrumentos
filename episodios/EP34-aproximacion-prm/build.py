"""Genera las escenas del EP34 con tools/escena.py y tools/carta.py.
Ejecutar desde la raíz: python episodios/EP34-aproximacion-prm/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP34-aproximacion-prm"
PDF = "../curso-vuelo-instrumentos.pdf"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'
FONDO = '<rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />'


def planta(id_, x, y, rot=0, col="var(--amber)", s=1.2):
    return (f'<g id="{id_}"><g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-18 -2 L16 -2 L22 0 L16 2 L-18 2 Z" fill="{col}" />'
            f'<path d="M2 -2 L-6 -20 L-1 -20 L8 -2 Z M2 2 L-6 20 L-1 20 L8 2 Z" fill="{col}" />'
            f'<path d="M-14 -2 L-20 -9 L-16 -9 L-10 -2 Z M-14 2 L-20 9 L-16 9 L-10 2 Z" fill="{col}" /></g></g>')


def antena(x, y, col="var(--green)"):
    return (f'<g transform="translate({x} {y})"><path d="M-12 0 L0 -44 L12 0" fill="none" stroke="{col}" stroke-width="4" />'
            f'<line x1="-7" y1="-20" x2="7" y2="-20" stroke="{col}" stroke-width="3" />'
            f'<path d="M-16 -52 A20 20 0 0 1 16 -52" fill="none" stroke="{col}" stroke-width="3" /></g>')


def pistas(x0=420, y1=110, y2=230, largo=200):
    """Dos pistas paralelas en planta (umbral a la izquierda en x0)."""
    return (f'<rect x="{x0}" y="{y1 - 9}" width="{largo}" height="18" fill="#3b4652" />'
            f'<rect x="{x0}" y="{y2 - 9}" width="{largo}" height="18" fill="#3b4652" />'
            f'<line x1="{x0 + 10}" y1="{y1}" x2="{x0 + largo - 10}" y2="{y1}" stroke="#ffffff" stroke-width="2" stroke-dasharray="12 10" />'
            f'<line x1="{x0 + 10}" y1="{y2}" x2="{x0 + largo - 10}" y2="{y2}" stroke="#ffffff" stroke-width="2" stroke-dasharray="12 10" />')


escenas = []

# 0) Gancho: dos aviones a pistas paralelas con la NTZ en medio
escenas.append(gancho(
    "34", "Aproximación y PRM", "Pistas paralelas · NTZ",
    f"""          {FONDO}
          {pistas(430, 110, 230, 190)}
          <path d="M20 110 L430 110 M20 230 L430 230" stroke="var(--magenta)" stroke-width="3" stroke-dasharray="12 8" />
          <rect id="g-ntz" x="20" y="150" width="410" height="40" fill="var(--red)" fill-opacity="0.45" />
          <text x="40" y="180" {M} font-size="28" fill="#ffffff">NTZ</text>
          {planta("g-a1", 120, 110, 0)}{planta("g-a2", 200, 230, 0, "var(--cyan)")}""",
    "Cap. 2 · Approach Control Facility · PRM · págs. 2-12 y 2-13",
    {"ep": "episodio-0.05", "sub": "monitor-0.1", "pun": "paralelas@1-0.1"},
    steps=[("move", "#g-a1", "T.pun", "{x: 200}", 4.0), ("move", "#g-a2", "T.pun", "{x: 140}", 4.0),
           ("pulse", "#g-ntz", "T.sub", "225 170")],
    cap=2,
))

# 1) El control de aproximación
escenas.append(contenido(
    "aproximacion", "a", "APPROACH CONTROL FACILITY", "Aproximación",
    {"ini": "dependencia-0.1", "lle": "llegan-0.1", "sal": "salen-0.1", "vis": "visuales-0.1", "rut": "ruta-0.1",
     "par": "paralelas-0.1", "ils": "i-0.1", "vig": "vigila-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <g id="a-t"><circle cx="200" cy="170" r="150" fill="var(--magenta)" fill-opacity="0.1" stroke="var(--magenta)" stroke-width="3" />
            <text x="380" y="214" {M} font-size="28" fill="var(--magenta)">TRACON</text>
            <rect x="170" y="166" width="60" height="10" fill="#3b4652" />
            <g id="a-in">{planta("a-l1", 80, 110, 30)}{planta("a-l2", 330, 250, -150)}
              <text x="20" y="300" {M} font-size="28" fill="var(--amber)">LLEGADAS</text></g>
            <g id="a-out">{planta("a-s1", 300, 90, -40, "var(--green)")}
              <text x="290" y="60" {M} font-size="28" fill="var(--green)">SALIDAS</text></g>
            <g id="a-vi"><text x="380" y="160" {M} font-size="28" fill="var(--ink)">VFR + IFR</text></g>
            <g id="a-en">{planta("a-e1", 560, 260, 0, "var(--cyan)")}<text x="420" y="320" {M} font-size="28" fill="var(--cyan)">EN RUTA</text></g></g>
          <g id="a-p"><rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
            {pistas(380, 110, 230, 230)}
            <path d="M20 110 L380 110 M20 230 L380 230" stroke="var(--magenta)" stroke-width="3" stroke-dasharray="12 8" />
            <text x="40" y="90" {M} font-size="28" fill="var(--magenta)">ILS / LDA</text>
            <g id="a-ojo"><rect x="40" y="148" width="320" height="44" rx="8" fill="var(--cyan)" fill-opacity="0.15" stroke="var(--cyan)" stroke-width="3" />
              <text x="56" y="180" {M} font-size="28" fill="var(--cyan)">MONITOREO</text></g></g>"""}],
    [("DEPENDENCIA TERMINAL", "magenta", "Llegadas y salidas <b>VFR e IFR</b>; a veces vuelos en ruta.", "T.ini"),
     ("PISTAS PARALELAS", "cyan", "Con ILS o LDA, además <b>vigila</b> esas aproximaciones.", "T.par")],
    ocultos=["#a-in", "#a-out", "#a-vi", "#a-en", "#a-p", "#a-ojo"],
    steps=[("show", "#a-in", "T.lle"), ("show", "#a-out", "T.sal"), ("show", "#a-vi", "T.vis"), ("show", "#a-en", "T.rut"),
           ("show", "#a-p", "T.par"), ("hide", "#a-t", "T.par+0.4"), ("show", "#a-ojo", "T.vig"), ("pulse", "#a-ojo", "T.vig+0.4", "200 170")],
))

# 2) PRM: Fig. 2-14 original (pantallas de alta resolución)
P212 = Pagina(EP, "pag2-12", PDF, 62)
escenas.append(carta(
    "prm", "p", "PRECISION RUNWAY MONITOR", "Qué es el PRM",
    {"ini": "existe-0.1", "mon": "monitor-0.1", "per": "permite-0.1", "tre": "tres-0.1", "rad": "radar-0.1",
     "pan": "pantallas-0.1", "con": "controladores-0.1"},
    [Toma("0", P212),
     Toma("T.per", P212, (286, 320, 522, 527),
          marcas=[("T.pan", (286, 352, 350, 441)), ("T.pan+0.5", (284, 512, 484, 526), "cyan")])],
    notas=[("T.ini", "cyan", "PRM", "<b>Precision Runway Monitor</b>: monitor de precisión de pistas."),
           ("T.per", "amber", "PARALELAS MÁS CERCA", "Permite usar pistas paralelas <b>más próximas</b>."),
           ("T.tre", "green", "3 PARTES", "Radar · <b>pantallas</b> · controladores <b>certificados</b>.")],
    fuente="FAA-H-8083-15B · Fig. 2-14",
))

# 3) El radar del PRM
escenas.append(contenido(
    "radar", "r", "PRM RADAR · MSSR", "Hasta cada 1 s",
    {"ini": "radar@1-0.1", "mon": "monopulso-0.1", "bar": "barrido-0.1", "gir": "gira-0.1", "seg": "segundo-0.1",
     "con": "convencional-0.1", "sig": "sigue-0.1", "tre": "treinta-0.1", "qui": "quince-0.1", "ale": "alertas-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <g id="r-a"><text x="30" y="44" {M} font-size="28" fill="var(--cyan)">MSSR · BARRIDO ELECTRÓNICO</text>
            <g id="r-el">{''.join(f'<rect x="{60 + i * 26}" y="80" width="18" height="70" rx="3" fill="var(--cyan)" fill-opacity="{0.45 + (i % 3) * 0.2}" />' for i in range(8))}
              <text x="60" y="190" {M} font-size="30" fill="var(--green)">≤ 1 s</text></g>
            <g id="r-cv"><g transform="translate(470 150)"><rect x="-60" y="-12" width="120" height="24" rx="6" fill="var(--ink-dim)" />
              <line x1="0" y1="12" x2="0" y2="50" stroke="var(--ink-dim)" stroke-width="6" /></g>
              <path d="M400 110 A80 30 0 1 1 540 110" fill="none" stroke="var(--ink-dim)" stroke-width="3" stroke-dasharray="6 6" />
              <text x="370" y="240" {M} font-size="28" fill="var(--ink-dim)">CONVENCIONAL</text>
              <text x="410" y="276" {M} font-size="28" fill="var(--ink-dim)">(GIRA)</text></g></g>
          <g id="r-b"><rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
            {antena(80, 300, "var(--cyan)")}
            <path d="M96 250 L600 120 L600 300 L96 290 Z" fill="var(--cyan)" fill-opacity="0.1" />
            <g id="r-30"><line x1="96" y1="320" x2="600" y2="320" stroke="var(--amber)" stroke-width="4" />
              <text x="300" y="312" {M} font-size="30" fill="var(--amber)">&gt; 30 NM</text></g>
            <g id="r-15"><line x1="620" y1="300" x2="620" y2="40" stroke="var(--amber)" stroke-width="4" />
              <text x="380" y="70" {M} font-size="30" fill="var(--amber)">&gt; 15,000 ft</text></g>
            {planta("r-av", 380, 200, 180, "var(--magenta)")}
            <g id="r-al"><rect x="130" y="90" width="210" height="56" rx="10" fill="var(--red)" fill-opacity="0.85" />
              <text x="235" y="128" text-anchor="middle" {M} font-size="28" fill="#ffffff">ALERTA ◉ ♪</text></g></g>"""}],
    [("RADAR SECUNDARIO MONOPULSO", "cyan", "Antenas de <b>barrido electrónico</b>, sin antena que gire.", "T.ini"),
     ("ACTUALIZA HASTA CADA 1 s", "green", "Mejor posición y <b>hacia dónde va</b> cada avión.", "T.seg"),
     ("COBERTURA", "amber", "&gt; 30 NM y &gt; 15,000 ft; <b>alertas visuales y sonoras</b>.", "T.sig")],
    ocultos=["#r-el", "#r-cv", "#r-b", "#r-30", "#r-15", "#r-al"],
    steps=[("show", "#r-el", "T.bar"), ("show", "#r-cv", "T.gir"), ("pulse", "#r-el", "T.seg", "150 115"),
           ("show", "#r-b", "T.sig"), ("hide", "#r-a", "T.sig+0.4"), ("show", "#r-30", "T.tre"), ("show", "#r-15", "T.qui"),
           ("show", "#r-al", "T.ale"), ("pulse", "#r-al", "T.ale+0.4", "235 118")],
))

# 4) La NTZ: Fig. 2-15 original
P213 = Pagina(EP, "pag2-13", PDF, 63)
escenas.append(carta(
    "ntz", "n", "PRM BENEFITS · NTZ", "La NTZ",
    {"ini": "dobles-0.1", "cua": "cuatro-0.1", "tre": "tres-0.1", "zon": "zona-0.1", "ene": "ene-0.1",
     "dos": "controladores-0.1", "pan": "pantalla-0.1", "ale": "alertas-0.1"},
    [Toma("0", P213),
     Toma("T.cua", P213, (66, 276, 526, 714)),
     Toma("T.zon", P213, (296, 396, 500, 692), directo=True,
          marcas=[("T.ene", (330, 455, 428, 582)), ("T.dos", (366, 596, 392, 608), "cyan"), ("T.dos+0.4", (416, 595, 438, 608), "cyan")])],
    notas=[("T.ini", "amber", "EJES PARALELOS", "Menos de <b>4,300 ft</b>, pero no menos de <b>3,000 ft</b>."),
           ("T.zon", "red", "NTZ", "<b>No Transgression Zone</b> entre los dos cursos finales."),
           ("T.dos", "cyan", "2 CONTROLADORES", "Uno por aproximación: ID, posición, velocidad, <b>posición proyectada</b>.")],
    fuente="FAA-H-8083-15B · Fig. 2-15",
))

# 5) Hoy: ACTUALIZACIÓN AIM 5-4-16
escenas.append(contenido(
    "hoy", "h", "ACTUALIZACIÓN · AIM 5-4-16", "PRM hoy",
    {"ini": "hoy-0.1", "tit": "título-0.1", "ent": "entrenamiento-0.1", "pag": "página-0.1", "seg": "segunda-0.1",
     "otr": "otro-0.1", "sac": "saca-0.1", "bre": "breakout-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <g id="h-a"><rect x="20" y="16" width="600" height="56" rx="6" fill="var(--chart-paper)" stroke="var(--chart-frame)" stroke-width="2" />
            <text x="36" y="54" {M} font-size="30" fill="var(--chart-ink)">ILS <tspan text-decoration="underline">PRM</tspan> RWY 33L</text>
            <text x="440" y="54" {M} font-size="28" fill="var(--chart-ink)">(ejemplo)</text>
            <g id="h-e"><text x="30" y="122" {M} font-size="28" fill="var(--green)">✓ ENTRENAMIENTO</text></g>
            <g id="h-p"><text x="30" y="170" {M} font-size="28" fill="var(--green)">✓ AAUP</text></g>
            <g id="h-f"><text x="30" y="218" {M} font-size="28" fill="var(--green)">✓ 2.ª FRECUENCIA</text>
              <rect x="350" y="96" width="270" height="56" rx="8" fill="var(--panel)" stroke="var(--cyan)" stroke-width="3" />
              <text x="366" y="134" {M} font-size="28" fill="var(--cyan)">TOWER</text>
              <rect x="350" y="166" width="270" height="56" rx="8" fill="var(--panel)" stroke="var(--magenta)" stroke-width="3" />
              <text x="366" y="204" {M} font-size="28" fill="var(--magenta)">PRM MONITOR</text></g></g>
          <g id="h-b"><rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
            {pistas(430, 110, 230, 190)}
            <path d="M20 110 L430 110 M20 230 L430 230" stroke="var(--magenta)" stroke-width="3" stroke-dasharray="12 8" />
            <rect x="20" y="150" width="410" height="40" fill="var(--red)" fill-opacity="0.4" />
            <path d="M120 230 Q180 220 200 180" fill="none" stroke="var(--red)" stroke-width="4" />
            {planta("h-i", 200, 176, -60, "var(--red)")}
            <g id="h-br"><path d="M230 110 Q300 110 330 40" fill="none" stroke="var(--green)" stroke-width="5" />
              <text x="350" y="50" {M} font-size="30" fill="var(--green)">BREAKOUT</text></g>
            {planta("h-av", 230, 110, 0)}</g>"""}],
    [("EN LA CARTA", "red", "“PRM” en el <b>título</b> del procedimiento.", "T.ini"),
     ("REQUISITOS", "green", "Entrenamiento · <b>AAUP</b> · escuchar la <b>2.ª frecuencia</b>.", "T.ent"),
     ("BREAKOUT", "amber", "Si otro avión entra en la NTZ, <b>te sacan del final</b> con un rumbo.", "T.otr")],
    ocultos=["#h-e", "#h-p", "#h-f", "#h-b", "#h-br"],
    steps=[("show", "#h-e", "T.ent"), ("show", "#h-p", "T.pag"), ("show", "#h-f", "T.seg"),
           ("show", "#h-b", "T.otr"), ("hide", "#h-a", "T.otr+0.4"), ("show", "#h-br", "T.sac"), ("pulse", "#h-br", "T.bre", "300 70")],
))

# 6) Repaso
escenas.append(contenido(
    "repaso", "k", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "cur": "curso-0.1", "esc": "escucha-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          {pistas(430, 110, 230, 190)}
          <path d="M20 110 L430 110 M20 230 L430 230" stroke="var(--magenta)" stroke-width="4" />
          <rect x="20" y="150" width="410" height="40" fill="var(--red)" fill-opacity="0.4" />
          <text x="40" y="180" {M} font-size="28" fill="#ffffff">NTZ</text>
          {planta("k-av", 160, 110, 0)}
          <g id="k-f"><text x="40" y="300" {M} font-size="30" fill="var(--cyan)">TOWER + PRM MONITOR</text></g>"""}],
    [("APROXIMACIÓN PRM", "amber", "Curso <b>preciso</b> y escucha <b>las dos frecuencias</b>.", "T.ini")],
    ocultos=["#k-f"],
    steps=[("move", "#k-av", "T.cur", "{x: 200}", 3.0), ("show", "#k-f", "T.esc")],
))

escenas.append(cierre("35", "Secuencia de control",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--cyan)" stroke-width="4" />
        <text x="44" y="82" {M} font-size="28" fill="var(--cyan)">FSS › ATIS › DEL › GND › TWR › DEP</text>""", "secuencia-0.1"))

montar(EP, "34", "PRM", escenas)
print("EP34 escenas:", [e[0] for e in escenas])
