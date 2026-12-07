"""Genera las escenas del EP33 con tools/escena.py.
Ejecutar desde la raíz: python episodios/EP33-evitar-mal-tiempo/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar

EP = "episodios/EP33-evitar-mal-tiempo"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'
NIV = ["var(--green)", "var(--amber)", "var(--coral)", "var(--red)"]
FONDO = '<rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />'


def celda(cx, cy, s=1.0, niveles=(1, 2, 3)):
    out = []
    for k, i in enumerate(niveles):
        rx, ry = (60 - k * 16) * s, (44 - k * 12) * s
        out.append(f'<ellipse cx="{cx + k * 3 * s}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{NIV[i]}" fill-opacity="{0.45 + k * 0.18}" />')
    return "".join(out)


def planta(id_, x, y, rot=0, col="var(--amber)", s=1.2):
    return (f'<g id="{id_}"><g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-18 -2 L16 -2 L22 0 L16 2 L-18 2 Z" fill="{col}" />'
            f'<path d="M2 -2 L-6 -20 L-1 -20 L8 -2 Z M2 2 L-6 20 L-1 20 L8 2 Z" fill="{col}" />'
            f'<path d="M-14 -2 L-20 -9 L-16 -9 L-10 -2 Z M-14 2 L-20 9 L-16 9 L-10 2 Z" fill="{col}" /></g></g>')


def chip(id_, x, y, w, texto, col, fs=28):
    return (f'<g id="{id_}"><rect x="{x}" y="{y}" width="{w}" height="46" rx="8" fill="{col}" fill-opacity="0.16" stroke="{col}" stroke-width="3" />'
            f'<text x="{x + 14}" y="{y + 33}" {M} font-size="{fs}" fill="{col}">{texto}</text></g>')


def marca(id_, x, y, n, col="var(--amber)"):
    return (f'<g id="{id_}"><circle cx="{x}" cy="{y}" r="20" fill="{col}" />'
            f'<text x="{x}" y="{y + 10}" text-anchor="middle" {M} font-size="28" fill="#05080b">{n}</text></g>')


def turb(x, y, n=3, col="var(--red)", amp=8):
    d = f"M{x} {y} " + " ".join(f"q 10 {-amp if i % 2 == 0 else amp} 20 0" for i in range(n))
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" />'


escenas = []

# 0) Gancho
escenas.append(gancho(
    "33", "Evitar el mal tiempo", "Desvíos · 91.3 · PIREP",
    f"""          {FONDO}
          <path d="M20 170 L620 170" stroke="var(--magenta)" stroke-width="4" stroke-dasharray="14 8" />
          <g id="g-c">{celda(330, 170, 1.4)}</g>
          <path d="M40 170 L180 170 Q330 30 480 170 L620 170" fill="none" stroke="var(--green)" stroke-width="5" />
          {planta("g-av", 120, 170, 0)}""",
    "Cap. 2 · Weather Avoidance Assistance · págs. 2-11 y 2-12",
    {"ep": "episodio-0.05", "sub": "ayuda-0.1", "pun": "tormenta-0.1"},
    steps=[("pulse", "#g-c", "T.pun", "330 170")],
    cap=2,
))

# 1) Prioridades del controlador
escenas.append(contenido(
    "prioridad", "p", "WEATHER AVOIDANCE", "Primero, separar",
    {"ini": "prioridad-0.1", "sep": "separar-0.1", "ale": "alertas-0.1", "pue": "puede-0.1", "rad": "radar-0.1",
     "tra": "tráfico-0.1", "fre": "frecuencia-0.1", "car": "carga-0.1", "inf": "informa-0.1", "ayu": "ayuda-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <g id="p-1"><rect x="20" y="20" width="600" height="90" rx="12" fill="var(--green)" fill-opacity="0.18" stroke="var(--green)" stroke-width="4" />
            <text x="40" y="58" {M} font-size="30" fill="var(--green)">1 · SEPARAR AVIONES</text>
            <text x="40" y="96" {M} font-size="28" fill="var(--green)">+ ALERTAS DE SEGURIDAD</text></g>
          <g id="p-2"><rect x="20" y="130" width="600" height="64" rx="12" fill="var(--amber)" fill-opacity="0.14" stroke="var(--amber)" stroke-width="3" stroke-dasharray="10 6" />
            <text x="40" y="172" {M} font-size="28" fill="var(--amber)">SI PUEDE: METEOROLOGÍA</text></g>
          {chip("p-r", 20, 214, 140, "RADAR", "var(--cyan)")}
          {chip("p-t", 172, 214, 170, "TRÁFICO", "var(--cyan)")}
          {chip("p-f", 354, 214, 266, "FRECUENCIA", "var(--cyan)")}
          {chip("p-c", 20, 274, 600, "CARGA DE TRABAJO", "var(--cyan)")}"""}],
    [("PRIORIDAD N.º 1", "green", "<b>Separar aviones</b> y emitir <b>alertas de seguridad</b>.", "T.ini"),
     ("SI SE LO PIDES", "amber", "Te informa del mal tiempo y te <b>ayuda a evitarlo</b>.", "T.inf")],
    ocultos=["#p-1", "#p-2", "#p-r", "#p-t", "#p-f", "#p-c"],
    steps=[("show", "#p-1", "T.sep"), ("pulse", "#p-1", "T.ale", "320 65"), ("show", "#p-2", "T.pue"),
           ("show", "#p-r", "T.rad"), ("show", "#p-t", "T.tra"), ("show", "#p-f", "T.fre"), ("show", "#p-c", "T.car"),
           ("pulse", "#p-2", "T.ayu", "320 162")],
))

# 2) Qué pedir: 3 opciones del manual + vectores (AIM)
escenas.append(contenido(
    "opciones", "o", "AVISO METEOROLÓGICO", "Qué pedir",
    {"ini": "aviso-0.1", "acu": "acusas-0.1", "des": "desviarte-0.1", "alt": "altitud-0.1", "rut": "ruta-0.1",
     "vec": "vectores-0.1", "gar": "garantiza-0.1", "dis": "distancia-0.1", "vol": "volver-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <path d="M20 210 L390 210" stroke="var(--magenta)" stroke-width="4" stroke-dasharray="14 8" />
          {celda(200, 210, 1.1)}
          <g id="o-d"><path d="M40 210 L90 210 Q200 70 310 210 L390 210" fill="none" stroke="var(--green)" stroke-width="5" />
            <text x="140" y="104" {M} font-size="28" fill="var(--green)">20° RIGHT</text></g>
          <g id="o-ds"><circle cx="200" cy="210" r="96" fill="none" stroke="#ffffff" stroke-width="3" stroke-dasharray="6 6" />
            <text x="210" y="330" {M} font-size="28" fill="#ffffff">X NM</text></g>
          <g id="o-v"><text x="300" y="290" {M} font-size="28" fill="var(--green)">RESUME</text></g>
          {planta("o-av", 40, 210, 0)}
          {chip("o-1", 410, 20, 220, "1 DESVÍO", "var(--green)")}
          {chip("o-2", 410, 78, 220, "2 ALTITUD", "var(--green)")}
          {chip("o-3", 410, 136, 220, "3 RUTA", "var(--green)")}
          {chip("o-4", 410, 194, 220, "4 VECTORES", "var(--cyan)")}
          <g id="o-x"><rect x="410" y="262" width="220" height="56" rx="8" fill="var(--red)" fill-opacity="0.85" />
            <text x="520" y="300" text-anchor="middle" {M} font-size="28" fill="#ffffff">SIN GARANTÍA</text></g>"""}],
    [("ACUSA Y PIDE", "cyan", "Lado y <b>grados o millas</b>, altitud o ruta.", "T.acu"),
     ("ACTUALIZACIÓN", "amber", "El AIM 7-1-12 agrega <b>pedir vectores radar</b>.", "T.vec"),
     ("EL RADAR NO VE NUBES", "red", "Di a qué <b>distancia</b> pasar y avisa al <b>volver</b>.", "T.gar")],
    ocultos=["#o-d", "#o-ds", "#o-v", "#o-1", "#o-2", "#o-3", "#o-4", "#o-x"],
    steps=[("show", "#o-1", "T.des"), ("show", "#o-d", "T.des+0.3"), ("show", "#o-2", "T.alt"), ("show", "#o-3", "T.rut"),
           ("show", "#o-4", "T.vec"), ("show", "#o-x", "T.gar"), ("show", "#o-ds", "T.dis"), ("show", "#o-v", "T.vol")],
))

# 3) Autorización, 6 min vs 6,000 fpm, 91.3
escenas.append(contenido(
    "autorizacion", "a", "IFR", "Autorización",
    {"ini": "vuelo-0.1", "sin": "autorización-0.1", "pla": "planifica-0.1", "ima": "imagen-0.1", "cre": "crecer-0.1",
     "mil": "mil-0.1", "pel": "peligro-0.1", "eme": "emergencia-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <g id="a-x"><path d="M20 170 L620 170" stroke="var(--magenta)" stroke-width="4" stroke-dasharray="14 8" />
            <path d="M80 170 Q200 60 320 170" fill="none" stroke="var(--red)" stroke-width="5" stroke-dasharray="10 6" />
            {planta("a-av", 80, 170, 0)}
            <rect x="380" y="60" width="240" height="60" rx="10" fill="var(--red)" fill-opacity="0.85" />
            <text x="500" y="100" text-anchor="middle" {M} font-size="28" fill="#ffffff">SIN AUTORIZ.</text></g>
          <g id="a-g"><rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
            <rect x="0" y="300" width="640" height="40" fill="var(--earth)" />
            <g id="a-t1"><rect x="80" y="230" width="120" height="70" rx="30" fill="#c9d4dc" /></g>
            <g id="a-t2"><rect x="92" y="150" width="96" height="90" rx="30" fill="#c9d4dc" /></g>
            <g id="a-t3"><rect x="100" y="60" width="80" height="100" rx="30" fill="#c9d4dc" />
              <path d="M60 64 L220 64" stroke="#c9d4dc" stroke-width="16" stroke-linecap="round" /></g>
            <path d="M240 280 L240 70" stroke="var(--red)" stroke-width="5" /><path d="M228 86 L240 62 L252 86 Z" fill="var(--red)" />
            <text x="262" y="150" {M} font-size="30" fill="var(--red)">&gt; 6,000 fpm</text>
            <g id="a-6"><circle cx="420" cy="230" r="44" fill="var(--panel)" stroke="var(--amber)" stroke-width="4" />
              <line x1="420" y1="230" x2="420" y2="200" stroke="var(--amber)" stroke-width="4" />
              <line x1="420" y1="230" x2="444" y2="240" stroke="var(--amber)" stroke-width="4" />
              <text x="330" y="310" {M} font-size="28" fill="var(--amber)">imagen 6 min</text></g></g>
          <g id="a-e"><rect x="40" y="110" width="560" height="120" rx="14" fill="var(--panel)" stroke="var(--red)" stroke-width="5" />
            <text x="320" y="160" text-anchor="middle" {M} font-size="32" fill="var(--red)">EMERGENCIA</text>
            <text x="320" y="204" text-anchor="middle" {M} font-size="30" fill="var(--ink)">14 CFR 91.3</text></g>"""}],
    [("IFR", "red", "<b>Sin autorización</b> no cambias curso ni altitud.", "T.ini"),
     ("PLANIFICA CON TIEMPO", "amber", "Imagen de <b>6 min</b>; tormenta a <b>más de 6,000 fpm</b>.", "T.pla"),
     ("PELIGRO INMEDIATO", "red", "Autoridad de emergencia: <b>91.3</b>.", "T.pel")],
    ocultos=["#a-g", "#a-t1", "#a-t2", "#a-t3", "#a-6", "#a-e"],
    steps=[("pulse", "#a-x", "T.sin", "500 90"), ("show", "#a-g", "T.pla"), ("hide", "#a-x", "T.pla+0.4"),
           ("show", "#a-6", "T.ima"), ("show", "#a-t1", "T.cre-0.4"), ("show", "#a-t2", "T.cre+0.4"), ("show", "#a-t3", "T.mil"),
           ("show", "#a-e", "T.eme"), ("hide", "#a-g", "T.eme+0.4"), ("pulse", "#a-e", "T.eme+0.6", "320 170")],
))

# 4) Los 6 datos para pedir un desvío
escenas.append(contenido(
    "datos", "d", "PEDIR UN DESVÍO", "Los 6 datos",
    {"ini": "desvío@1-0.1", "emp": "empieza-0.1", "ext": "extensión-0.1", "vue": "vuelves-0.1", "con": "condiciones-0.1",
     "rad": "radar-0.1", "otr": "cualquier-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <path d="M20 110 L620 110" stroke="var(--magenta)" stroke-width="4" stroke-dasharray="14 8" />
          {celda(320, 110, 1.0)}
          <g id="d-r"><path d="M150 110 Q320 -10 490 110" fill="none" stroke="var(--green)" stroke-width="5" /></g>
          {marca("d-1", 150, 110, 1)}
          {marca("d-2", 320, 50, 2)}
          {marca("d-3", 490, 110, 3)}
          <g id="d-4"><text x="30" y="230" {M} font-size="28" fill="var(--ink)">4  IMC / VMC</text></g>
          <g id="d-5"><text x="30" y="272" {M} font-size="28" fill="var(--ink)">5  RADAR A BORDO</text></g>
          <g id="d-6"><text x="30" y="314" {M} font-size="28" fill="var(--ink)">6  OTRO DESVÍO</text></g>
          <g id="d-l"><text x="60" y="176" {M} font-size="28" fill="var(--amber)">INICIO</text>
            <text x="270" y="176" {M} font-size="28" fill="var(--amber)">DIR + NM</text>
            <text x="450" y="176" {M} font-size="28" fill="var(--amber)">REGRESO</text></g>"""}],
    [("PARA PEDIR UN DESVÍO", "amber", "Punto de inicio · ruta y extensión · punto de regreso.", "T.emp"),
     ("Y ADEMÁS", "cyan", "IMC o VMC · radar a bordo · otro desvío posible.", "T.con")],
    ocultos=["#d-r", "#d-1", "#d-2", "#d-3", "#d-4", "#d-5", "#d-6", "#d-l"],
    steps=[("show", "#d-1", "T.emp"), ("show", "#d-l", "T.emp"), ("show", "#d-r", "T.ext"), ("show", "#d-2", "T.ext"),
           ("show", "#d-3", "T.vue"), ("show", "#d-4", "T.con"), ("show", "#d-5", "T.rad"), ("show", "#d-6", "T.otr")],
))

# 5) En ruta vs. área terminal
escenas.append(contenido(
    "terminal", "t", "DÓNDE ES MÁS FÁCIL", "Ruta vs. terminal",
    {"ini": "ruta-0.1", "fac": "fácil-0.1", "ter": "terminal-0.1", "dif": "difícil-0.1", "den": "densidad-0.1",
     "dud": "dudes-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <line x1="320" y1="20" x2="320" y2="320" stroke="var(--ink-dim)" stroke-width="2" />
          <g id="t-r"><text x="30" y="50" {M} font-size="30" fill="var(--cyan)">EN RUTA</text>
            {planta("t-a1", 100, 140, 20)}{planta("t-a2", 220, 230, -30)}
            <text x="30" y="300" {M} font-size="28" fill="var(--green)">MÁS FÁCIL</text></g>
          <g id="t-t"><text x="340" y="50" {M} font-size="30" fill="var(--cyan)">TERMINAL</text>
            <rect x="460" y="160" width="60" height="10" fill="#3b4652" />
            {''.join(f'<path d="M{x} {y} Q490 {y + 40} 490 165" fill="none" stroke="var(--magenta)" stroke-width="2" stroke-dasharray="6 6" />' for x, y in ((340, 80), (620, 90), (350, 250), (620, 240)))}
            {planta("t-b1", 380, 100, 30, "var(--amber)", 0.9)}{planta("t-b2", 590, 110, 150, "var(--amber)", 0.9)}
            {planta("t-b3", 380, 230, -30, "var(--amber)", 0.9)}{planta("t-b4", 590, 220, -150, "var(--amber)", 0.9)}
            {planta("t-b5", 430, 140, 40, "var(--amber)", 0.9)}
            <text x="340" y="300" {M} font-size="28" fill="var(--red)">MÁS DIFÍCIL</text></g>"""}],
    [("EN RUTA", "green", "Menos tráfico: <b>más libertad</b> para desviarte.", "T.fac"),
     ("ÁREA TERMINAL", "red", "Densidad de tráfico y rutas de llegada y salida.", "T.dif"),
     ("AUN ASÍ", "amber", "<b>Avisa</b> el mal tiempo que veas.", "T.dud")],
    ocultos=["#t-r", "#t-t"],
    steps=[("show", "#t-r", "T.ini"), ("show", "#t-t", "T.ter")],
))

# 6) PIREP
escenas.append(contenido(
    "pirep", "q", "PIREP", "Tus reportes",
    {"ini": "reportes-0.1", "tur": "turbulencia-0.1", "vis": "visibilidad-0.1", "bas": "bases-0.1", "hie": "hielo-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <g id="q-1">{turb(30, 60, 3)}<text x="110" y="70" {M} font-size="30" fill="var(--ink)">TURBULENCIA</text></g>
          <g id="q-2"><circle cx="58" cy="140" r="20" fill="none" stroke="var(--cyan)" stroke-width="4" /><circle cx="58" cy="140" r="7" fill="var(--cyan)" />
            <text x="110" y="150" {M} font-size="30" fill="var(--ink)">VISIBILIDAD</text></g>
          <g id="q-3"><path d="M30 230 L86 230 M30 200 L86 200" stroke="#c9d4dc" stroke-width="6" />
            <text x="110" y="226" {M} font-size="30" fill="var(--ink)">BASES Y TOPES</text></g>
          <g id="q-4"><path d="M58 270 L44 300 L60 300 L48 326" fill="none" stroke="var(--amber)" stroke-width="5" />
            <text x="110" y="306" {M} font-size="30" fill="var(--ink)">HIELO · GRANIZO · RAYOS</text></g>"""}],
    [("PIREP", "cyan", "Tus reportes <b>ayudan a todos</b> los pilotos.", "T.ini")],
    ocultos=["#q-1", "#q-2", "#q-3", "#q-4"],
    steps=[("show", "#q-1", "T.tur"), ("show", "#q-2", "T.vis"), ("show", "#q-3", "T.bas"), ("show", "#q-4", "T.hie")],
))

# 7) Repaso
escenas.append(contenido(
    "repaso", "r", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "tie": "tiempo-0.1", "esp": "específico-0.1", "sin": "sin-0.1", "eme": "emergencia-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <g id="r-1"><text x="40" y="90" {M} font-size="34" fill="var(--green)">✓ PIDE CON TIEMPO</text></g>
          <g id="r-2"><text x="40" y="170" {M} font-size="34" fill="var(--green)">✓ SÉ ESPECÍFICO</text></g>
          <g id="r-3"><text x="40" y="250" {M} font-size="34" fill="var(--red)">✗ SIN AUTORIZACIÓN</text>
            <text x="90" y="300" {M} font-size="28" fill="var(--amber)">salvo emergencia</text></g>"""}],
    [("DESVÍOS IFR", "amber", "Con tiempo, específico y <b>con autorización</b>.", "T.ini")],
    ocultos=["#r-1", "#r-2", "#r-3"],
    steps=[("show", "#r-1", "T.tie"), ("show", "#r-2", "T.esp"), ("show", "#r-3", "T.sin")],
))

escenas.append(cierre("34", "Aproximación y PRM",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--cyan)" stroke-width="4" />
        <rect x="380" y="40" width="200" height="14" fill="#3b4652" /><rect x="380" y="88" width="200" height="14" fill="#3b4652" />
        <path d="M60 47 L380 47 M60 95 L380 95" stroke="var(--magenta)" stroke-width="3" stroke-dasharray="10 8" />
        <rect x="60" y="64" width="320" height="14" fill="var(--red)" fill-opacity="0.5" />
        <text x="420" y="82" {M} font-size="28" fill="var(--red)">NTZ</text>""", "control-0.1"))

montar(EP, "33", "MAL TIEMPO", escenas)
print("EP33 escenas:", [e[0] for e in escenas])
