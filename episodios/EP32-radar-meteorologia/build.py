"""Genera las escenas del EP32 con tools/escena.py.
Ejecutar desde la raíz: python episodios/EP32-radar-meteorologia/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar

EP = "episodios/EP32-radar-meteorologia"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'

# Colores de intensidad (LIGHT, MODERATE, HEAVY, EXTREME), solo tokens
NIV = ["var(--green)", "var(--amber)", "var(--coral)", "var(--red)"]


def scope(p, cx=170, cy=170, r=140):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#071a12" stroke="var(--green)" stroke-opacity="0.55" stroke-width="3" />'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 2 // 3}" fill="none" stroke="var(--green)" stroke-opacity="0.25" stroke-width="2" />'
            f'<circle cx="{cx}" cy="{cy}" r="{r // 3}" fill="none" stroke="var(--green)" stroke-opacity="0.25" stroke-width="2" />'
            f'<line id="{p}-sw" x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r}" stroke="var(--green)" stroke-width="4" stroke-opacity="0.8" />')


def barrido(p, cx=170, cy=170):
    return ("raw", f'tl.fromTo("#{p}-sw", {{ rotation: 0 }}, {{ rotation: 3600, svgOrigin: "{cx} {cy}", duration: 40, ease: "none" }}, 0);')


def celda(cx, cy, s=1.0, niveles=(0, 1, 2, 3)):
    """Celda de precipitación: anillos concéntricos de intensidad."""
    out = []
    for k, i in enumerate(niveles):
        rx, ry = (60 - k * 14) * s, (40 - k * 10) * s
        out.append(f'<ellipse cx="{cx + k * 3 * s}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{NIV[i]}" fill-opacity="{0.45 + k * 0.15}" />')
    return "".join(out)


def antena(x, y, col="var(--green)"):
    return (f'<g transform="translate({x} {y})"><path d="M-12 0 L0 -44 L12 0" fill="none" stroke="{col}" stroke-width="4" />'
            f'<line x1="-7" y1="-20" x2="7" y2="-20" stroke="{col}" stroke-width="3" />'
            f'<path d="M-16 -52 A20 20 0 0 1 16 -52" fill="none" stroke="{col}" stroke-width="3" /></g>')


def nube(x, y, s=1.0, op=0.85):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="#dfe8ee" fill-opacity="{op}">'
            '<circle cx="0" cy="0" r="38" /><circle cx="44" cy="-14" r="48" /><circle cx="92" cy="2" r="36" />'
            '<rect x="-30" y="0" width="150" height="34" rx="17" /></g>')


def lluvia(x0, y0, n=6, paso=16, largo=40, col="var(--cyan)"):
    return "".join(f'<line x1="{x0 + i * paso}" y1="{y0}" x2="{x0 + i * paso - 8}" y2="{y0 + largo}" stroke="{col}" stroke-width="3" />'
                   for i in range(n))


def planta(id_, x, y, rot=0, col="var(--amber)", s=1.3):
    return (f'<g id="{id_}"><g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-18 -2 L16 -2 L22 0 L16 2 L-18 2 Z" fill="{col}" />'
            f'<path d="M2 -2 L-6 -20 L-1 -20 L8 -2 Z M2 2 L-6 20 L-1 20 L8 2 Z" fill="{col}" />'
            f'<path d="M-14 -2 L-20 -9 L-16 -9 L-10 -2 Z M-14 2 L-20 9 L-16 9 L-10 2 Z" fill="{col}" /></g></g>')


def avion(id_, x, y, rot=0, col="var(--amber)", s=1.3):
    return (f'<g id="{id_}"><g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-26 0 L18 -4 L28 0 L18 4 Z" fill="{col}" />'
            f'<path d="M-4 0 L-12 -15 L-6 -15 L8 0 Z" fill="{col}" />'
            f'<path d="M-24 0 L-30 -11 L-25 -11 L-17 0 Z" fill="{col}" /></g></g>')


def turb(x, y, n=3, col="var(--red)", amp=8):
    d = f"M{x} {y} " + " ".join(f"q 10 {-amp if i % 2 == 0 else amp} 20 0" for i in range(n))
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" />'


escenas = []

# 0) Gancho
escenas.append(gancho(
    "32", "Lluvia en el radar", "dBZ · WARP · ARSR",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#05080b" />
          {scope("g", 170, 170, 150)}
          <g id="g-c">{celda(230, 120, 0.9)}{celda(110, 230, 0.6, (0, 1, 2))}</g>
          <text x="360" y="120" {M} font-size="30" fill="var(--green)">LIGHT</text>
          <text x="360" y="170" {M} font-size="30" fill="var(--amber)">MODERATE</text>
          <text x="360" y="220" {M} font-size="30" fill="var(--coral)">HEAVY</text>
          <text x="360" y="270" {M} font-size="30" fill="var(--red)">EXTREME</text>""",
    "Cap. 2 · ATC Radar Weather Displays · pág. 2-11",
    {"ep": "episodio-0.05", "sub": "meteorología-0.1", "pun": "lluvia-0.1"},
    steps=[barrido("g", 170, 170), ("pulse", "#g-c", "T.pun", "230 120")],
    cap=2,
))

# 1) El haz y el eco
escenas.append(contenido(
    "haz", "h", "ATC RADAR WEATHER DISPLAYS", "Haz y eco",
    {"ini": "radar-0.1", "env": "envía-0.1", "got": "gotas-0.1", "gra": "granizo-0.1", "nie": "nieve-0.1",
     "mie": "mientras-0.1", "eco": "eco-0.1", "dec": "decibelios-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          {antena(60, 300)}
          <g id="h-haz"><path d="M76 246 L600 120 L600 300 Z" fill="var(--green)" fill-opacity="0.12" />
            <line x1="76" y1="246" x2="600" y2="210" stroke="var(--green)" stroke-width="3" stroke-dasharray="12 8" /></g>
          <g id="h-got">{''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="var(--cyan)" />' for x, y in ((300, 200), (320, 226), (340, 190), (312, 250)))}
            <text x="280" y="160" {M} font-size="28" fill="var(--cyan)">LLUVIA</text></g>
          <g id="h-gra">{''.join(f'<circle cx="{x}" cy="{y}" r="13" fill="#ffffff" />' for x, y in ((430, 190), (460, 226), (440, 256)))}
            <text x="400" y="150" {M} font-size="28" fill="#ffffff">GRANIZO</text></g>
          <g id="h-nie">{''.join(f'<text x="{x}" y="{y}" {M} font-size="30" fill="var(--ink)">✱</text>' for x, y in ((540, 196), (566, 232), (536, 270)))}
            <text x="520" y="130" {M} font-size="28" fill="var(--ink)">NIEVE</text></g>
          <g id="h-eco"><path d="M420 290 L110 300" stroke="var(--amber)" stroke-width="10" stroke-linecap="round" />
            <path d="M300 316 L110 318" stroke="var(--amber)" stroke-width="3" stroke-linecap="round" />
            <text x="130" y="40" {M} font-size="30" fill="var(--amber)">ECO FUERTE</text></g>
          <g id="h-dbz"><rect x="440" y="18" width="180" height="60" rx="10" fill="var(--amber)" />
            <text x="530" y="60" text-anchor="middle" {M} font-size="34" fill="#05080b">dBZ</text></g>"""}],
    [("EL HAZ", "cyan", "Rebota en <b>gotas</b>, <b>granizo</b> o <b>nieve</b>.", "T.env"),
     ("MÁS GRANDE O DENSO", "amber", "<b>Eco más fuerte</b>. Se mide en <b>dBZ</b>.", "T.mie")],
    ocultos=["#h-haz", "#h-got", "#h-gra", "#h-nie", "#h-eco", "#h-dbz"],
    steps=[("show", "#h-haz", "T.env"), ("show", "#h-got", "T.got"), ("show", "#h-gra", "T.gra"), ("show", "#h-nie", "T.nie"),
           ("show", "#h-eco", "T.eco"), ("show", "#h-dbz", "T.dec"), ("pulse", "#h-dbz", "T.dec+0.4", "530 48")],
))

# 2) No ve nubes: todo es "precipitation"
escenas.append(contenido(
    "nubes", "n", "LO QUE NO VE", "No ve las nubes",
    {"ini": "ojo-0.1", "nub": "nubes-0.1", "pue": "puede-0.1", "llu": "lluvia-0.1", "nie": "nieve-0.1",
     "gra": "granizo-0.1", "vir": "virga-0.1", "pre": "precipitación-0.1"},
    [{"kind": "panel", "svg": f"""          {'<defs><linearGradient id="n-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--sky-top)" /><stop offset="1" stop-color="var(--sky-low)" /></linearGradient></defs>'}
          <rect x="0" y="0" width="640" height="340" fill="url(#n-sky)" />
          <g id="n-nb">{nube(60, 80, 1.3)}</g>
          <g id="n-ll">{lluvia(70, 140, 9, 18, 120)}</g>
          <rect x="0" y="300" width="640" height="40" fill="var(--earth)" />
          <g id="n-x"><line x1="40" y1="40" x2="250" y2="140" stroke="var(--red)" stroke-width="6" />
            <line x1="250" y1="40" x2="40" y2="140" stroke="var(--red)" stroke-width="6" /></g>
          <g id="n-rx"><rect x="40" y="150" width="190" height="130" rx="40" fill="var(--green)" fill-opacity="0.35" stroke="var(--green)" stroke-width="3" />
            <text x="135" y="225" text-anchor="middle" {M} font-size="28" fill="#ffffff">ECO</text></g>
          <g id="n-q1"><text x="330" y="60" {M} font-size="30" fill="#ffffff">LLUVIA ?</text></g>
          <g id="n-q2"><text x="330" y="105" {M} font-size="30" fill="#ffffff">NIEVE ?</text></g>
          <g id="n-q3"><text x="330" y="150" {M} font-size="30" fill="#ffffff">GRANIZO ?</text></g>
          <g id="n-q4"><text x="330" y="195" {M} font-size="30" fill="#ffffff">VIRGA ?</text></g>
          <g id="n-pr"><rect x="300" y="222" width="320" height="60" rx="10" fill="var(--panel)" stroke="var(--amber)" stroke-width="4" />
            <text x="460" y="263" text-anchor="middle" {M} font-size="28" fill="var(--amber)">“PRECIPITATION”</text></g>"""}],
    [("NO DETECTA NUBES", "red", "Ve el <b>agua</b>, no la nube.", "T.nub"),
     ("NO SABE QUÉ ES", "amber", "Por eso todo se llama <b>“precipitation”</b>.", "T.pre")],
    ocultos=["#n-x", "#n-rx", "#n-q1", "#n-q2", "#n-q3", "#n-q4", "#n-pr"],
    steps=[("show", "#n-x", "T.nub"), ("show", "#n-rx", "T.pue"), ("show", "#n-q1", "T.llu"), ("show", "#n-q2", "T.nie"),
           ("show", "#n-q3", "T.gra"), ("show", "#n-q4", "T.vir"), ("show", "#n-pr", "T.pre"), ("pulse", "#n-pr", "T.pre+0.4", "460 252")],
))

# 3) Los cuatro niveles en dBZ — ACTUALIZACIÓN AIM 7-1-12
NOMBRES = ["LIGHT", "MODERATE", "HEAVY", "EXTREME"]
RANGOS = ["&lt; 26", "26–40", "&gt;40–50", "&gt; 50"]
barras = []
for i in range(4):
    x, h = 20 + i * 155, 80 + i * 50
    barras.append(
        f'<g id="v-b{i + 1}"><rect x="{x}" y="{300 - h}" width="140" height="{h}" rx="8" fill="{NIV[i]}" fill-opacity="0.8" />'
        f'<text x="{x + 70}" y="{300 - h - 14}" text-anchor="middle" {M} font-size="28" fill="{NIV[i]}">{NOMBRES[i]}</text>'
        f'<text id="v-r{i + 1}" x="{x + 70}" y="290" text-anchor="middle" {M} font-size="28" fill="#05080b">{RANGOS[i]}</text></g>')
escenas.append(contenido(
    "niveles", "v", "INTENSIDAD · dBZ", "Cuatro palabras",
    {"ini": "dependencias-0.1", "lig": "ligera-0.1", "mod": "moderada-0.1", "fue": "fuerte-0.1", "ext": "extrema-0.1",
     "man": "manual-0.1", "aim": "vigente-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          <line x1="10" y1="300" x2="630" y2="300" stroke="var(--ink-dim)" stroke-width="2" />
          {''.join(barras)}
          <g id="v-old"><text x="90" y="60" text-anchor="middle" {M} font-size="28" fill="var(--ink-dim)">2012: &lt; 30</text>
            <line x1="12" y1="50" x2="168" y2="50" stroke="var(--red)" stroke-width="4" /></g>"""}],
    [("4 NIVELES", "cyan", "Ligera · moderada · fuerte · extrema.", "T.ini"),
     ("ACTUALIZACIÓN", "amber", "Manual 2012: &lt; 30 y 30–40. Hoy, en el AIM: <b>&lt; 26</b> y <b>26–40 dBZ</b>.", "T.man")],
    ocultos=["#v-b1", "#v-b2", "#v-b3", "#v-b4", "#v-old"],
    steps=[("show", "#v-b1", "T.lig"), ("show", "#v-b2", "T.mod"), ("show", "#v-b3", "T.fue"), ("show", "#v-b4", "T.ext"),
           ("show", "#v-old", "T.man"), ("pulse", "#v-b1", "T.aim", "90 270"), ("pulse", "#v-b2", "T.aim+0.3", "245 245")],
))

# 4) En el Centro no hay "LIGHT"; "INTENSITY UNKNOWN"
escenas.append(contenido(
    "centro", "c", "EN LA FRECUENCIA", "Lo que escucharás",
    {"ini": "centro-0.1", "lig": "ligera-0.1", "pro": "procesador-0.1", "equ": "equipo-0.1", "pos": "posición-0.1",
     "des": "intensidad@3-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#05080b" />
          <g id="c-a">{scope("c", 170, 170, 150)}
            {celda(220, 130, 0.8, (1, 2, 3))}
            <text x="350" y="80" {M} font-size="30" fill="var(--cyan)">CENTER</text>
            <g id="c-l"><text x="350" y="150" {M} font-size="32" fill="var(--green)">LIGHT</text>
              <line x1="344" y1="140" x2="460" y2="140" stroke="var(--red)" stroke-width="5" /></g>
            <text x="350" y="210" {M} font-size="28" fill="var(--amber)">MODERATE</text>
            <text x="350" y="250" {M} font-size="28" fill="var(--coral)">HEAVY</text>
            <text x="350" y="290" {M} font-size="28" fill="var(--red)">EXTREME</text></g>
          <g id="c-b"><rect x="0" y="0" width="640" height="340" fill="#05080b" />
            {scope("c2", 170, 170, 150)}
            <ellipse cx="230" cy="110" rx="60" ry="38" fill="var(--ink-dim)" fill-opacity="0.5" stroke="var(--ink)" stroke-width="2" stroke-dasharray="8 6" />
            {planta("c-av", 120, 240, -50, "var(--magenta)", 1.0)}
            <text x="340" y="110" {M} font-size="28" fill="var(--ink)">12 o’clock</text>
            <text x="340" y="150" {M} font-size="28" fill="var(--ink)">15 miles</text>
            <g id="c-iu"><rect x="330" y="190" width="290" height="96" rx="10" fill="var(--panel)" stroke="var(--amber)" stroke-width="4" />
              <text x="475" y="232" text-anchor="middle" {M} font-size="28" fill="var(--amber)">“INTENSITY</text>
              <text x="475" y="270" text-anchor="middle" {M} font-size="28" fill="var(--amber)">UNKNOWN”</text></g></g>"""}],
    [("CENTER", "red", "No usa <b>“light”</b>: el WARP no la muestra.", "T.lig"),
     ("SIN MEDIR INTENSIDAD", "amber", "Da la <b>posición</b> y dice <b>“intensity unknown”</b>.", "T.equ")],
    ocultos=["#c-l", "#c-b", "#c-iu"],
    steps=[barrido("c", 170, 170), barrido("c2", 170, 170), ("show", "#c-l", "T.lig"), ("pulse", "#c-l", "T.pro", "400 140"),
           ("show", "#c-b", "T.equ"), ("hide", "#c-a", "T.equ+0.4"), ("show", "#c-iu", "T.des"), ("pulse", "#c-iu", "T.des+0.4", "475 238")],
))

# 5) WARP: mosaico NEXRAD con retraso; respaldo ARSR de 2 niveles
escenas.append(contenido(
    "warp", "w", "ARTCC · WARP", "Hasta 6 minutos",
    {"ini": "centros-0.1", "war": "warp@1-0.1", "mos": "mosaico-0.1", "nex": "nexrad-0.1", "ret": "retraso-0.1",
     "sei": "seis-0.1", "res": "respaldo-0.1", "ban": "banda-0.1", "dos": "dos-0.1", "mod": "moderada-0.1", "fue": "fuerte-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          <g id="w-a">
            <g id="w-nx">{''.join(f'<g>{antena(x, y, "var(--cyan)")}<circle cx="{x}" cy="{y - 30}" r="70" fill="var(--cyan)" fill-opacity="0.08" stroke="var(--cyan)" stroke-width="2" stroke-dasharray="6 6" /></g>' for x, y in ((70, 120), (70, 300), (210, 220)))}
              <text x="150" y="326" {M} font-size="28" fill="var(--cyan)">NEXRAD</text></g>
            <g id="w-ar"><path d="M290 180 L350 180" stroke="var(--green)" stroke-width="5" /><path d="M350 166 L374 180 L350 194 Z" fill="var(--green)" />
              <rect x="390" y="60" width="230" height="240" rx="12" fill="#071a12" stroke="var(--green)" stroke-width="3" />
              <text x="505" y="100" text-anchor="middle" {M} font-size="30" fill="var(--green)">WARP</text>
              {celda(500, 190, 0.9, (1, 2, 3))}</g>
            <g id="w-t"><circle cx="560" cy="270" r="36" fill="var(--panel)" stroke="var(--amber)" stroke-width="4" />
              <line x1="560" y1="270" x2="560" y2="246" stroke="var(--amber)" stroke-width="4" />
              <line x1="560" y1="270" x2="578" y2="278" stroke="var(--amber)" stroke-width="4" />
              <text x="380" y="330" {M} font-size="28" fill="var(--amber)">≤ 6 min</text></g></g>
          <g id="w-b"><rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
            <text x="30" y="56" {M} font-size="30" fill="var(--cyan)">RESPALDO: ARSR</text>
            <text x="30" y="94" {M} font-size="28" fill="var(--ink-dim)">banda estrecha · 2 niveles</text>
            <g id="w-m"><rect x="30" y="130" width="580" height="70" rx="10" fill="var(--amber)" fill-opacity="0.85" />
              <text x="50" y="176" {M} font-size="30" fill="#05080b">MODERATE · 30–40 dBZ</text></g>
            <g id="w-h"><rect x="30" y="220" width="580" height="70" rx="10" fill="var(--red)" fill-opacity="0.85" />
              <text x="50" y="266" {M} font-size="28" fill="#ffffff">HEAVY TO EXTREME · &gt; 40</text></g></g>"""}],
    [("WARP · SOLO ARTCC", "cyan", "Mosaico de <b>varios NEXRAD</b>.", "T.ini"),
     ("RETRASO", "amber", "Lo que ve el controlador puede tener <b>hasta 6 minutos</b>.", "T.ret"),
     ("SIN WARP", "red", "ARSR: solo <b>moderate</b> y <b>heavy to extreme</b>.", "T.res")],
    ocultos=["#w-nx", "#w-ar", "#w-t", "#w-b", "#w-m", "#w-h"],
    steps=[("show", "#w-ar", "T.war"), ("show", "#w-nx", "T.nex-0.6"), ("show", "#w-t", "T.ret"), ("pulse", "#w-t", "T.sei", "560 270"),
           ("show", "#w-b", "T.res"), ("hide", "#w-a", "T.res+0.4"), ("show", "#w-m", "T.mod"), ("show", "#w-h", "T.fue")],
))

# 6) Turbulencia: no la detecta; 20 millas de las tormentas
escenas.append(contenido(
    "turbulencia", "t", "TURBULENCIA", "Tampoco la ve",
    {"ini": "clave-0.1", "tur": "turbulencia@1-0.1", "gen": "general-0.1", "esp": "espérala-0.1", "cla": "claro-0.1",
     "tor": "tormenta-0.1", "sev": "severa-0.1", "vei": "veinte-0.1", "peo": "peor-0.1"},
    [{"kind": "panel", "svg": f"""          {'<defs><linearGradient id="t-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--sky-top)" /><stop offset="1" stop-color="var(--sky-low)" /></linearGradient></defs>'}
          <rect x="0" y="0" width="640" height="340" fill="url(#t-sky)" />
          <g id="t-cb"><path d="M420 300 L440 150 Q400 140 410 100 Q420 40 500 40 Q590 40 600 100 Q620 140 580 150 L600 300 Z" fill="#c9d4dc" fill-opacity="0.9" />
            <path d="M370 40 L640 40" stroke="#c9d4dc" stroke-width="16" stroke-linecap="round" />
            {lluvia(450, 220, 8, 18, 70)}
            <path d="M520 170 L500 210 L520 210 L498 250" fill="none" stroke="var(--amber)" stroke-width="5" /></g>
          <rect x="0" y="300" width="640" height="40" fill="var(--earth)" />
          <g id="t-rq">{turb(430, 120, 4)}{turb(460, 190, 4)}</g>
          <g id="t-ac">{turb(250, 90, 3, "var(--amber)", 6)}
            <text x="180" y="60" {M} font-size="28" fill="var(--amber)">AIRE CLARO</text></g>
          <g id="t-20"><line x1="120" y1="250" x2="410" y2="250" stroke="var(--red)" stroke-width="4" stroke-dasharray="12 8" />
            <path d="M120 236 L100 250 L120 264 Z" fill="var(--red)" />
            <text x="160" y="236" {M} font-size="30" fill="var(--red)">&lt; 20 millas</text></g>
          {avion("t-av", 70, 180, 0)}"""}],
    [("NO DETECTA TURBULENCIA", "red", "Más <b>lluvia</b>, normalmente <b>más turbulencia</b>.", "T.tur"),
     ("CONVECCIÓN", "amber", "Espérala cerca, <b>incluso en aire claro</b>.", "T.esp"),
     ("TORMENTAS", "red", "Turbulencia <b>severa o mayor</b>: precaución a <b>&lt; 20 millas</b>.", "T.tor")],
    ocultos=["#t-rq", "#t-ac", "#t-20"],
    steps=[("show", "#t-rq", "T.gen"), ("show", "#t-ac", "T.cla"), ("pulse", "#t-cb", "T.sev", "510 170"),
           ("show", "#t-20", "T.vei"), ("pulse", "#t-20", "T.peo", "260 250")],
))

# 7) Repaso
escenas.append(contenido(
    "repaso", "r", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "agu": "agua-0.1", "nub": "nubes-0.1", "tur": "turbulencia-0.1", "sei": "seis-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          <g id="r-1"><text x="40" y="80" {M} font-size="34" fill="var(--green)">✓ AGUA</text></g>
          <g id="r-2"><text x="40" y="150" {M} font-size="34" fill="var(--red)">✗ NUBES</text></g>
          <g id="r-3"><text x="40" y="220" {M} font-size="34" fill="var(--red)">✗ TURBULENCIA</text></g>
          <g id="r-4"><text x="40" y="290" {M} font-size="34" fill="var(--amber)">≤ 6 min de retraso</text></g>"""}],
    [("RADAR DE ATC", "cyan", "Ve <b>agua</b>: no nubes ni turbulencia.", "T.ini")],
    ocultos=["#r-1", "#r-2", "#r-3", "#r-4"],
    steps=[("show", "#r-1", "T.agu"), ("show", "#r-2", "T.nub"), ("show", "#r-3", "T.tur"), ("show", "#r-4", "T.sei")],
))

escenas.append(cierre("33", "Evitar el mal tiempo",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--cyan)" stroke-width="4" />
        {celda(330, 70, 0.7, (1, 2, 3))}
        <path d="M60 100 L200 100 Q330 140 460 100 L590 100" fill="none" stroke="var(--magenta)" stroke-width="4" stroke-dasharray="10 8" />
        <text x="440" y="56" {M} font-size="28" fill="var(--cyan)">DESVÍO</text>""", "cómo-0.1"))

montar(EP, "32", "RADAR METEO", escenas)
print("EP32 escenas:", [e[0] for e in escenas])
