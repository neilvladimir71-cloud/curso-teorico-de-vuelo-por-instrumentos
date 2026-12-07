"""Genera las escenas del EP29 con tools/escena.py y tools/carta.py.
Ejecutar desde la raíz: python episodios/EP29-radar-tec-msaw/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP29-radar-tec-msaw"
PDF = "../curso-vuelo-instrumentos.pdf"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'


def avion(id_, x, y, rot=0, col="var(--amber)", s=1.4):
    """Avión esquemático en vista lateral (morro hacia la derecha), centrado en x, y."""
    return (f'<g id="{id_}"><g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-26 0 L18 -4 L28 0 L18 4 Z" fill="{col}" />'
            f'<path d="M-4 0 L-12 -15 L-6 -15 L8 0 Z" fill="{col}" />'
            f'<path d="M-24 0 L-30 -11 L-25 -11 L-17 0 Z" fill="{col}" /></g></g>')


def scope(p, cx=170, cy=170, r=140):
    """Pantalla de radar redonda con anillos y barrido."""
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#071a12" stroke="var(--green)" stroke-opacity="0.55" stroke-width="3" />'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 2 // 3}" fill="none" stroke="var(--green)" stroke-opacity="0.25" stroke-width="2" />'
            f'<circle cx="{cx}" cy="{cy}" r="{r // 3}" fill="none" stroke="var(--green)" stroke-opacity="0.25" stroke-width="2" />'
            f'<line id="{p}-sw" x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r}" stroke="var(--green)" stroke-width="4" stroke-opacity="0.8" />')


def barrido(p, cx=170, cy=170):
    return ("raw", f'tl.fromTo("#{p}-sw", {{ rotation: 0 }}, {{ rotation: 3600, svgOrigin: "{cx} {cy}", duration: 40, ease: "none" }}, 0);')


NIV = ["var(--green)", "var(--amber)", "var(--coral)", "var(--coral)", "var(--red)", "var(--red)"]


def barras(p, x0=60, paso=90, ancho=70, base=300):
    """Escala de 6 niveles de intensidad (ASR-9): barras crecientes con su número."""
    out = []
    for i, col in enumerate(NIV):
        h = 30 + i * 36
        x = x0 + i * paso
        out.append(f'<g id="{p}-b{i + 1}"><rect x="{x}" y="{base - h}" width="{ancho}" height="{h}" rx="6" fill="{col}" fill-opacity="0.75" stroke="{col}" stroke-width="3" />'
                   f'<text x="{x + ancho / 2}" y="{base - h - 12}" text-anchor="middle" {M} font-size="30" fill="{col}">{i + 1}</text></g>')
    return "".join(out)


def llave(id_, desde, texto, col, x0=60, paso=90, ancho=70, y=40):
    """Corchete sobre las barras desde el nivel `desde` hasta el 6."""
    xa = x0 + (desde - 1) * paso
    xb = x0 + 5 * paso + ancho
    return (f'<g id="{id_}"><path d="M{xa} {y + 14} L{xa} {y} L{xb} {y} L{xb} {y + 14}" fill="none" stroke="{col}" stroke-width="4" />'
            f'<text x="{(xa + xb) / 2}" y="{y - 10}" text-anchor="middle" {M} font-size="28" fill="{col}">{texto}</text></g>')


escenas = []

# 0) Gancho: radar con lluvia + perfil hacia un cerro
escenas.append(gancho(
    "29", "Radar del TRACON", "ASR · TEC · MSAW",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          {scope("g", 160, 170, 140)}
          <ellipse cx="200" cy="120" rx="54" ry="34" fill="var(--green)" fill-opacity="0.35" />
          <ellipse cx="208" cy="118" rx="30" ry="18" fill="var(--amber)" fill-opacity="0.6" />
          <ellipse cx="212" cy="116" rx="12" ry="8" fill="var(--red)" fill-opacity="0.8" />
          <rect x="104" y="196" width="14" height="14" fill="none" stroke="var(--green)" stroke-width="3" />
          <text x="126" y="236" {M} font-size="28" fill="var(--green)">040</text>
          <path d="M330 340 L330 300 L470 300 L560 150 L640 230 L640 340 Z" fill="var(--earth)" />
          <line x1="330" y1="300" x2="640" y2="300" stroke="var(--chart-green)" stroke-width="3" />
          <path d="M350 90 L520 182" stroke="var(--amber)" stroke-width="4" stroke-dasharray="12 8" />
          {avion("g-av", 350, 90, 28)}
          <circle id="g-hit" cx="532" cy="196" r="16" fill="none" stroke="var(--red)" stroke-width="5" />""",
    "Cap. 2 · TRACON · pág. 2-7",
    {"ep": "episodio-0.05", "sub": "tracon-0.1", "pun": "cerro-0.1"},
    steps=[("pulse", "#g-hit", "T.pun", "532 196"), barrido("g", 160, 170)],
    cap=2,
))

# 1) ASR + ARTS en una pantalla → Fig. 2-9 original (ARTS III) — ACTUALIZACIÓN STARS
FIG9 = Pagina(EP, "fig2-9", PDF, 58)
PANEL_R = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#05080b" />
          {scope("r", 320, 262, 150)}
          <g id="r-l1"><text x="20" y="44" {M} font-size="28" fill="var(--amber)">ASR · ECO PRIMARIO</text></g>
          <g id="r-l2"><text x="20" y="84" {M} font-size="28" fill="var(--cyan)">ARTS · TRANSPONDEDOR</text></g>
          <g id="r-eco"><path d="M392 156 L408 156 M400 148 L400 164" stroke="var(--amber)" stroke-width="5" /></g>
          <g id="r-reb"><path d="M380 150 Q350 205 326 254" fill="none" stroke="var(--amber)" stroke-width="3" stroke-dasharray="6 6" />
            <path d="M386 170 Q362 215 334 258" fill="none" stroke="var(--amber)" stroke-width="3" stroke-dasharray="6 6" /></g>
          <g id="r-xp"><path d="M414 140 A22 22 0 0 1 414 172" fill="none" stroke="var(--cyan)" stroke-width="4" />
            <path d="M424 130 A36 36 0 0 1 424 182" fill="none" stroke="var(--cyan)" stroke-width="4" />
            <text x="440" y="132" {M} font-size="28" fill="var(--cyan)">4521</text></g>
          <g id="r-blk"><line x1="406" y1="148" x2="394" y2="164" stroke="var(--green)" stroke-width="4" />
            <line x1="410" y1="150" x2="446" y2="114" stroke="var(--green)" stroke-width="2" />
            <text x="450" y="100" {M} font-size="28" fill="var(--green)">N123 C172</text>
            <text x="450" y="132" {M} font-size="28" fill="var(--green)">040 12</text></g>
        </svg>"""
escenas.append(carta(
    "radar", "r", "ASR · ARTS", "Radar del TRACON",
    {"ini": "dos-0.1", "asr": "vigilancia-0.1", "eco": "ecos-0.1", "reb": "rebota-0.1", "arts": "automatizado-0.1",
     "sen": "señal-0.1", "com": "combinan-0.1", "pan": "pantalla-0.1", "hoy": "hoy-0.1", "sta": "estars-0.1"},
    [Toma("0", FIG9),
     Toma("T.hoy", FIG9, (150, 130, 420, 300),
          marcas=[("T.hoy+0.5", (334, 176, 362, 196), "green"), ("T.hoy+0.9", (216, 261, 246, 283), "green")])],
    notas=[("T.ini", "cyan", "DOS SISTEMAS", "En el TRACON, <b>ASR</b> y <b>ARTS</b> en la misma pantalla."),
           ("T.asr", "amber", "ASR · RADAR PRIMARIO", "Detecta el <b>eco</b> que rebota en la aeronave."),
           ("T.arts", "cyan", "ARTS · TRANSPONDEDOR", "Recibe la <b>señal</b> de tu transpondedor."),
           ("T.com", "green", "FIG. 2-9 · ARTS III", "Blancos seguidos con su <b>bloque de datos</b>."),
           ("T.hoy", "amber", "ACTUALIZACIÓN", "Hoy los TRACON usan <b>STARS</b> en lugar de ARTS.")],
    fuente="FAA-H-8083-15B · Fig. 2-9",
    paneles=[("r-capa", PANEL_R, None, "T.com")],
    extra_js=[
        'tl.fromTo(["#r-l1", "#r-l2", "#r-eco", "#r-reb", "#r-xp", "#r-blk"], { opacity: 0 }, { opacity: 0, duration: 0.01 }, 0);',
        'tl.fromTo("#r-sw", { rotation: 0 }, { rotation: 3600, svgOrigin: "320 262", duration: 40, ease: "none" }, 0);',
        'tl.to("#r-l1", { opacity: 1, duration: 0.35 }, T.asr);',
        'tl.to("#r-eco", { opacity: 1, duration: 0.35 }, T.eco);',
        'tl.to("#r-reb", { opacity: 1, duration: 0.35 }, T.reb);',
        'tl.to("#r-l2", { opacity: 1, duration: 0.35 }, T.arts);',
        'tl.to("#r-xp", { opacity: 1, duration: 0.35 }, T.sen);',
        'tl.to(["#r-reb", "#r-xp"], { opacity: 0, duration: 0.3 }, T.com - 0.9);',
        'tl.to("#r-blk", { opacity: 1, duration: 0.35 }, T.com - 0.9);',
        'tl.fromTo("#r-fuente", { opacity: 0 }, { opacity: 1, duration: 0.3 }, T.com + 0.5);',
    ],
))

# 2) Lluvia: ASR-3 sin intensidades / ASR-9 con 6 niveles
escenas.append(contenido(
    "lluvia", "l", "PRECIPITACIÓN", "Lluvia en radar",
    {"ini": "lluvia@1-0.1", "a3": "tres-0.1", "rep": "reportes-0.1", "a9": "nueve-0.1", "seis": "seis-0.1",
     "lig": "ligera-0.1", "mod": "moderada-0.1", "des": "desvío-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#05080b" />
          <g id="l-a3">{scope("l", 170, 170, 140)}
            <ellipse cx="200" cy="130" rx="70" ry="44" fill="var(--ink-dim)" fill-opacity="0.55" />
            <text x="340" y="60" {M} font-size="30" fill="var(--ink)">ASR-3</text>
            <text x="340" y="104" {M} font-size="28" fill="var(--ink-dim)">SIN NIVELES</text>
            <g id="l-pirep"><rect x="340" y="190" width="270" height="96" rx="14" fill="var(--cyan)" fill-opacity="0.15" stroke="var(--cyan)" stroke-width="3" />
              <text x="360" y="230" {M} font-size="28" fill="var(--cyan)">PIREP +</text>
              <text x="360" y="268" {M} font-size="28" fill="var(--cyan)">EXPERIENCIA</text></g></g>
          <g id="l-a9">{barras("l")}
            <text x="40" y="330" {M} font-size="28" fill="var(--ink)">ASR-9 · 6 NIVELES</text>
            {llave("l-k", 2, "PLANEA DESVÍO", "var(--amber)")}
            <text id="l-ok" x="95" y="224" text-anchor="middle" {M} font-size="34" fill="var(--green)">✓</text></g>"""}],
    [("ASR-3", "dim", "Sin intensidades: el controlador usa <b>PIREP</b> y experiencia.", "T.a3"),
     ("ASR-9", "cyan", "El controlador elige <b>hasta 6 niveles</b>.", "T.a9"),
     ("LIGERA", "green", "No exige <b>evitarla</b>.", "T.lig"),
     ("MODERADA · FUERTE · EXTREMA", "amber", "Deben hacerte <b>planear un desvío</b>.", "T.mod")],
    ocultos=["#l-a3", "#l-pirep", "#l-a9", "#l-k", "#l-ok"],
    steps=[barrido("l", 170, 170), ("show", "#l-a3", "T.a3"), ("show", "#l-pirep", "T.rep"),
           ("hide", "#l-a3", "T.a9-0.3"), ("show", "#l-a9", "T.a9"), ("pulse", "#l-b6", "T.seis", "545 300"),
           ("show", "#l-ok", "T.lig"), ("pulse", "#l-b1", "T.lig", "95 300"),
           ("show", "#l-k", "T.mod"), ("pulse", "#l-k", "T.des", "365 40")],
))

# 3) Hielo entre −20 °C y +5 °C
X = lambda t: 40 + (t + 40) * 560 / 60          # eje de temperatura −40 … +20 °C
escenas.append(contenido(
    "hielo", "h", "PRECIPITACIÓN + FRÍO", "Riesgo de hielo",
    {"ini": "temperatura-0.1", "m20": "menos-0.1", "p5": "más-0.1", "hie": "hielo-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          <g id="h-ice"><rect x="{X(-20):.0f}" y="60" width="{X(5) - X(-20):.0f}" height="190" fill="var(--cyan)" fill-opacity="0.22" stroke="var(--cyan)" stroke-width="3" />
            <text x="{(X(-20) + X(5)) / 2:.0f}" y="110" text-anchor="middle" {M} font-size="34" fill="var(--cyan)">HIELO</text></g>
          <g id="h-gotas">{''.join(f'<path d="M{x} {y} q-8 14 0 20 q8 -6 0 -20 Z" fill="var(--chart-blue)" />' for x, y in ((260, 140), (310, 170), (360, 135), (410, 175), (290, 205), (390, 210)))}</g>
          <g id="h-cris">{''.join(f'<text x="{x}" y="{y + 18}" text-anchor="middle" {M} font-size="30" fill="#ffffff">✱</text>' for x, y in ((260, 140), (310, 170), (360, 135), (410, 175), (290, 205), (390, 210)))}</g>
          <line x1="40" y1="270" x2="600" y2="270" stroke="var(--ink)" stroke-width="3" />
          {''.join(f'<line x1="{X(t):.0f}" y1="262" x2="{X(t):.0f}" y2="278" stroke="var(--ink-dim)" stroke-width="3" />' for t in (-40, -30, -20, -10, 0, 10, 20))}
          <g id="h-m20"><line x1="{X(-20):.0f}" y1="50" x2="{X(-20):.0f}" y2="282" stroke="var(--amber)" stroke-width="4" />
            <text x="{X(-20):.0f}" y="314" text-anchor="middle" {M} font-size="28" fill="var(--amber)">−20 °C</text></g>
          <g id="h-p5"><line x1="{X(5):.0f}" y1="50" x2="{X(5):.0f}" y2="282" stroke="var(--amber)" stroke-width="4" />
            <text x="{X(5) + 8:.0f}" y="314" text-anchor="middle" {M} font-size="28" fill="var(--amber)">+5 °C</text></g>"""}],
    [("−20 °C A +5 °C", "amber", "Hasta la lluvia <b>ligera</b> puede formar <b>hielo</b>.", "T.m20")],
    ocultos=["#h-ice", "#h-gotas", "#h-cris", "#h-m20", "#h-p5"],
    steps=[("show", "#h-gotas", "T.ini"), ("show", "#h-m20", "T.m20"), ("show", "#h-p5", "T.p5"),
           ("show", "#h-ice", "T.p5+0.4"), ("hide", "#h-gotas", "T.hie-0.2"), ("show", "#h-cris", "T.hie-0.2"),
           ("pulse", "#h-ice", "T.hie", "320 155")],
))

# 4) Pedir intensidades y evitar nivel 3+
escenas.append(contenido(
    "pedir", "q", "INTENSIDADES", "Pide los niveles",
    {"ini": "niveles-0.1", "tap": "tapar-0.1", "pid": "pides-0.1", "dud": "dudas-0.1", "pre": "pregunta-0.1",
     "peq": "pequeña-0.1", "tres": "tres-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#05080b" />
          <g id="q-sc">{scope("q", 170, 170, 140)}
            <rect x="196" y="146" width="14" height="14" fill="none" stroke="var(--green)" stroke-width="3" />
            <text x="216" y="120" {M} font-size="28" fill="var(--green)">N123</text>
            <text x="216" y="150" {M} font-size="28" fill="var(--green)">040 12</text>
            <g id="q-wx"><ellipse cx="258" cy="134" rx="92" ry="48" fill="var(--red)" fill-opacity="0.6" /><ellipse cx="262" cy="134" rx="56" ry="30" fill="var(--red)" fill-opacity="0.95" /></g>
            <g id="q-pid"><rect x="340" y="30" width="280" height="60" rx="12" fill="var(--amber)" fill-opacity="0.15" stroke="var(--amber)" stroke-width="3" />
              <text x="356" y="70" {M} font-size="28" fill="var(--amber)">SOLO SI PIDES</text></g>
            <g id="q-pre"><rect x="340" y="190" width="280" height="96" rx="14" fill="var(--cyan)" fill-opacity="0.15" stroke="var(--cyan)" stroke-width="3" />
              <text x="356" y="230" {M} font-size="28" fill="var(--cyan)">¿PUEDE MOSTRAR</text>
              <text x="356" y="268" {M} font-size="28" fill="var(--cyan)">INTENSIDADES?</text></g></g>
          <g id="q-bar">{barras("q")}{llave("q-k", 3, "EVITAR", "var(--red)")}</g>"""}],
    [("TAPAN LOS DATOS", "red", "Los niveles altos ocultan los <b>bloques de datos</b>.", "T.tap"),
     ("PREGUNTA", "cyan", "¿La dependencia puede <b>mostrar intensidades</b>?", "T.dud"),
     ("AERONAVE PEQUEÑA", "red", "Evita el <b>nivel 3 o superior</b>.", "T.peq")],
    ocultos=["#q-wx", "#q-pid", "#q-pre", "#q-bar", "#q-k"],
    steps=[barrido("q", 170, 170), ("show", "#q-wx", "T.tap"),
           ("show", "#q-pid", "T.pid"), ("show", "#q-pre", "T.pre"),
           ("hide", "#q-sc", "T.peq-0.3"), ("show", "#q-bar", "T.peq"), ("show", "#q-k", "T.peq+0.3"),
           ("pulse", "#q-k", "T.tres", "365 40")],
))

# 5) Rutas TEC — Fig. 2-10 original (lista TEC de Nueva York, del A/FD) — ACTUALIZACIÓN Chart Supplement
FIG10 = Pagina(EP, "fig2-10", PDF, 59)          # figura rasterizada: cajas medidas a mano en pt
escenas.append(carta(
    "tec", "t", "TOWER EN ROUTE CONTROL", "Rutas TEC",
    {"ini": "lugares-0.1", "rut": "rutas-0.1", "tec": "te@1-0.1", "diez": "diez-0.1", "hoy": "hoy-0.1",
     "usa": "usarlas-0.1", "obs": "observaciones-0.1", "lim": "limitado-0.1", "ny": "nueva-0.1",
     "tre": "treinta-0.1", "bra": "bradley-0.1", "har": "hartford-0.1"},
    [Toma("0", FIG10),
     Toma("T.rut", FIG10, (88, 462, 534, 592),
          marcas=[("T.tec", (420, 465, 452, 590)), ("T.diez", (423, 576, 450, 588), "red")]),
     Toma("T.hoy", FIG10, (60, 560, 540, 632), directo=True, marcas=[("T.hoy+0.4", (335, 612, 361, 628))]),
     Toma("T.lim", FIG10, (318, 318, 478, 456),
          marcas=[("T.ny", (348, 422, 372, 444), "magenta"), ("T.bra", (383, 349, 406, 372), "cyan"),
                  ("T.har", (396, 368, 421, 389), "green")])],
    notas=[("T.ini", "cyan", "IFR SIN SALIR DEL TERMINAL", "Un vuelo completo entre <b>TRACON vecinos</b>."),
           ("T.rut", "green", "TEC", "Rutas en general <b>por debajo de 10,000 ft</b>."),
           ("T.hoy", "amber", "ACTUALIZACIÓN", "El manual cita el <b>A/FD</b>: hoy están en el <b>Chart Supplement</b>."),
           ("T.obs", "cyan", "PLAN DE VUELO", "Escribe <b>TEC</b> en <b>observaciones</b> (remarks)."),
           ("T.lim", "magenta", "NO SOLO GRANDES AEROPUERTOS", "Desde Nueva York a cualquiera a <b>≈30 mi de Bradley</b>, como <b>Hartford</b>.")],
    fuente="FAA-H-8083-15B · Fig. 2-10",
))

# 6) MSAW: proyección de 2 minutos contra el terreno
escenas.append(contenido(
    "msaw", "m", "MSAW", "Alerta MSAW",
    {"ini": "alerta@1-0.1", "pro": "proyecta-0.1", "dos": "dos-0.1", "cho": "choca-0.1", "ter": "terreno-0.1",
     "ale": "alerta@2-0.1", "des": "descenso-0.1", "rap": "rápido-0.1", "pre": "precisión-0.1"},
    [{"kind": "panel", "svg": f"""          <defs><linearGradient id="m-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--sky-top)" /><stop offset="1" stop-color="var(--sky-low)" /></linearGradient></defs>
          <rect x="0" y="0" width="640" height="340" fill="url(#m-sky)" />
          <g id="m-g1"><path d="M0 340 L0 300 L300 300 L420 150 L520 230 L640 250 L640 340 Z" fill="var(--earth)" />
            <path d="M60 95 L200 140" stroke="var(--amber)" stroke-width="4" />
            <g id="m-pro"><path d="M200 140 L393 184" stroke="var(--amber)" stroke-width="4" stroke-dasharray="12 8" />
              <text x="250" y="140" {M} font-size="28" fill="var(--amber)">2 MIN</text></g>
            <circle id="m-hit" cx="393" cy="161" r="16" fill="none" stroke="var(--red)" stroke-width="5" />
            {avion("m-av", 60, 95, 18)}</g>
          <g id="m-g2"><path d="M0 340 L0 300 L280 300 Q360 200 440 300 L640 300 L640 340 Z" fill="var(--earth)" />
            <rect x="500" y="294" width="130" height="10" fill="#3b4652" />
            <path d="M100 110 L560 296" stroke="var(--green)" stroke-width="3" stroke-dasharray="6 10" stroke-opacity="0.8" />
            <g id="m-pro2"><path d="M100 110 L350 252" stroke="var(--magenta)" stroke-width="4" stroke-dasharray="12 8" />
              <text x="20" y="262" {M} font-size="28" fill="var(--magenta)">NO PRECISIÓN</text></g>
            <circle id="m-hit2" cx="350" cy="252" r="16" fill="none" stroke="var(--red)" stroke-width="5" />
            {avion("m-av2", 100, 110, 30, "var(--magenta)")}</g>
          <g id="m-al"><rect x="150" y="16" width="340" height="52" rx="8" fill="var(--red)" fill-opacity="0.9" />
            <text x="320" y="52" text-anchor="middle" {M} font-size="28" fill="#ffffff">LOW ALTITUDE ALERT</text></g>"""}],
    [("MSAW", "red", "Alerta de <b>altitud mínima segura</b> del radar terminal.", "T.ini"),
     ("PROYECCIÓN 2 MIN", "amber", "Según tu <b>trayectoria actual</b>.", "T.pro"),
     ("ALERTA DE SEGURIDAD", "red", "Si choca con el <b>terreno</b> o un <b>obstáculo</b>.", "T.cho"),
     ("DESCENSO RÁPIDO", "magenta", "En una <b>aproximación de no precisión</b> puede activarla.", "T.des")],
    ocultos=["#m-pro", "#m-hit", "#m-g2", "#m-pro2", "#m-hit2", "#m-al"],
    steps=[("move", "#m-av", "T.ini", "{x: 140, y: 45}", 4.5),
           ("show", "#m-pro", "T.pro+0.6"), ("show", "#m-hit", "T.cho"), ("pulse", "#m-hit", "T.ter", "393 161"),
           ("show", "#m-al", "T.ale"), ("pulse", "#m-al", "T.ale+0.4", "320 42"),
           ("hide", "#m-al", "T.des-0.4"), ("hide", "#m-g1", "T.des-0.3"), ("show", "#m-g2", "T.des"),
           ("show", "#m-pro2", "T.rap"), ("show", "#m-hit2", "T.pre-0.4"), ("show", "#m-al", "T.pre"),
           ("pulse", "#m-hit2", "T.pre", "350 252")],
))

# 7) Repaso
escenas.append(contenido(
    "repaso", "z", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "tres": "tres-0.1", "dos": "dos-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#05080b" />
          <g id="z-a">{barras("z", x0=20, paso=46, ancho=34)}{llave("z-k", 3, "NIVEL 3+", "var(--red)", x0=20, paso=46, ancho=34)}</g>
          <g id="z-b"><path d="M330 340 L330 300 L470 300 L560 160 L640 240 L640 340 Z" fill="var(--earth)" />
            <path d="M350 120 L540 190" stroke="var(--amber)" stroke-width="4" stroke-dasharray="12 8" />
            {avion("z-av", 350, 120, 20)}
            <text x="400" y="120" {M} font-size="28" fill="var(--amber)">2 MIN</text></g>"""}],
    [("NIVEL 3 O MÁS", "red", "Se <b>evita</b>.", "T.tres"),
     ("MSAW · 2 MIN", "amber", "Mira <b>2 minutos adelante</b> contra el terreno.", "T.dos")],
    ocultos=["#z-a", "#z-b"],
    steps=[("show", "#z-a", "T.tres"), ("show", "#z-b", "T.dos")],
))

escenas.append(cierre("30", "El Centro (ARTCC)",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--cyan)" stroke-width="4" />
        <path d="M40 30 L200 30 L200 110 L40 110 Z" fill="var(--class-e)" fill-opacity="0.25" stroke="var(--class-e)" stroke-width="3" />
        <path d="M200 30 L300 30 L300 110 L200 110 Z" fill="var(--cyan)" fill-opacity="0.2" stroke="var(--cyan)" stroke-width="3" />
        <text x="330" y="62" {M} font-size="30" fill="var(--cyan)">ARTCC · ARSR</text>
        <text x="330" y="108" {M} font-size="30" fill="var(--amber)">SECTORES</text>""", "centro-0.1"))

montar(EP, "29", "RADAR TRACON", escenas)
print("EP29 escenas:", [e[0] for e in escenas])
