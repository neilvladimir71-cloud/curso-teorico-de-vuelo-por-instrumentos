"""Genera las escenas del EP24 con tools/escena.py. Ejecutar desde la raíz: python episodios/EP24-radar-transpondedor/build.py"""
import sys
sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar

EP = "episodios/EP24-radar-transpondedor"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'


def pantalla(p, extra, cx=200, cy=170, r=150):
    """Pantalla de radar del controlador (izquierda del panel) con barrido."""
    return f"""          <rect x="0" y="0" width="640" height="340" fill="#05080b" />
          <circle cx="{cx}" cy="{cy}" r="{r}" fill="#071a12" stroke="var(--green)" stroke-opacity="0.5" stroke-width="3" />
          <circle cx="{cx}" cy="{cy}" r="{r * 2 // 3}" fill="none" stroke="var(--green)" stroke-opacity="0.25" stroke-width="2" />
          <circle cx="{cx}" cy="{cy}" r="{r // 3}" fill="none" stroke="var(--green)" stroke-opacity="0.25" stroke-width="2" />
          <line id="{p}-sw" x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r}" stroke="var(--green)" stroke-width="4" stroke-opacity="0.8" />
{extra}"""


def barrido(p, cx=200, cy=170):
    return ("raw", f'tl.fromTo("#{p}-sw", {{ rotation: 0 }}, {{ rotation: 3600, svgOrigin: "{cx} {cy}", duration: 40, ease: "none" }}, 0);')


def bloque(id_, x, y, alt="065", col="var(--green)"):
    return (f'<g id="{id_}"><rect x="{x - 9}" y="{y - 9}" width="18" height="18" fill="none" stroke="{col}" stroke-width="3" />'
            f'<line x1="{x + 10}" y1="{y - 10}" x2="{x + 34}" y2="{y - 34}" stroke="{col}" stroke-width="2" />'
            f'<text x="{x + 38}" y="{y - 40}" {M} font-size="28" fill="{col}">N123</text>'
            f'<text x="{x + 38}" y="{y - 10}" {M} font-size="28" fill="{col}">{alt} 12</text></g>')


def xpdr(p, x=400, y=40, codigo="4521", modo="ALT"):
    return (f'<g id="{p}-xp"><rect x="{x}" y="{y}" width="224" height="150" rx="10" fill="#11181f" stroke="var(--panel-edge)" stroke-width="3" />'
            f'<text x="{x + 14}" y="{y + 34}" {M} font-size="28" fill="var(--ink-dim)">XPDR</text>'
            f'<circle id="{p}-rl" cx="{x + 196}" cy="{y + 26}" r="10" fill="var(--green)" fill-opacity="0.25" />'
            f'<rect x="{x + 14}" y="{y + 46}" width="196" height="52" rx="6" fill="#05080b" />'
            f'<text id="{p}-cod" x="{x + 112}" y="{y + 86}" text-anchor="middle" {M} font-size="40" fill="var(--green)">{codigo}</text>'
            f'<g id="{p}-alt"><rect x="{x + 14}" y="{y + 106}" width="90" height="36" rx="6" fill="var(--cyan)" fill-opacity="0.2" stroke="var(--cyan)" stroke-width="3" />'
            f'<text x="{x + 59}" y="{y + 134}" text-anchor="middle" {M} font-size="28" fill="var(--cyan)">{modo}</text></g>'
            f'<g id="{p}-id"><rect x="{x + 114}" y="{y + 106}" width="96" height="36" rx="6" fill="var(--amber)" fill-opacity="0.2" stroke="var(--amber)" stroke-width="3" />'
            f'<text x="{x + 162}" y="{y + 134}" text-anchor="middle" {M} font-size="28" fill="var(--amber)">IDENT</text></g></g>')


escenas = []

# 0) Gancho: un punto en la pantalla del controlador
escenas.append(gancho(
    "24", "Radar y XPDR", "Modo C · IDENT · ADS-B",
    pantalla("g", f"""          <circle id="g-pt" cx="260" cy="120" r="8" fill="var(--green)" />
          <text x="420" y="110" {M} font-size="30" fill="var(--amber)">¿QUIÉN ES?</text>
          <text x="420" y="160" {M} font-size="30" fill="var(--amber)">¿A QUÉ ALT.?</text>""", cx=200, cy=170, r=150),
    "Cap. 2 · Radar and Transponders · pág. 2-3",
    {"pun": "punto-0.1", "ep": "episodio-0.05", "sub": "transpondedor-0.1"},
    steps=[("pulse", "#g-pt", "T.pun", "260 120"), barrido("g")],
    cap=2,
))

# 1) Ecos primarios y secundarios
escenas.append(contenido(
    "radar", "r", "ECOS DE RADAR", "Dos tipos de eco",
    {"ini": "radar@1-0.1", "pri": "primarios-0.1", "reb": "rebota-0.1", "aut": "automatización-0.1", "sec": "secundarios-0.1",
     "res": "respuestas-0.1"},
    [{"kind": "panel", "svg": pantalla("r", f"""          <circle id="r-p" cx="250" cy="110" r="7" fill="var(--green)" fill-opacity="0.45" />
          {bloque("r-s", 140, 230)}
          <g id="r-l1"><rect x="390" y="60" width="230" height="56" rx="8" fill="var(--green)" fill-opacity="0.12" stroke="var(--green)" stroke-opacity="0.5" stroke-width="3" />
            <text x="406" y="98" {M} font-size="28" fill="var(--green)">PRIMARIO</text></g>
          <g id="r-l2"><rect x="390" y="200" width="230" height="56" rx="8" fill="var(--cyan)" fill-opacity="0.15" stroke="var(--cyan)" stroke-width="3" />
            <text x="406" y="238" {M} font-size="28" fill="var(--cyan)">SECUNDARIO</text></g>""")}],
    [("ECO PRIMARIO", "green", "Energía que <b>rebota</b> en la estructura metálica.", "T.pri"),
     ("ECO SECUNDARIO", "cyan", "La <b>respuesta del transpondedor</b>: hace posible la automatización.", "T.aut")],
    ocultos=["#r-p", "#r-s", "#r-l1", "#r-l2"],
    steps=[("show", "#r-p", "T.pri"), ("show", "#r-l1", "T.pri"), ("pulse", "#r-p", "T.reb", "250 110"),
           ("show", "#r-s", "T.sec"), ("show", "#r-l2", "T.sec"), barrido("r")],
))

# 2) El transpondedor: interrogación, código y luz de respuesta
escenas.append(contenido(
    "transpondedor", "t", "TRANSPONDEDOR", "El transpondedor",
    {"ini": "emisor-0.1", "pan": "panel-0.1", "gir": "gira-0.1", "int": "interroga-0.1", "cod": "código@1-0.1",
     "par": "parpadea-0.1", "asi": "asigna-0.1"},
    [{"kind": "panel", "svg": pantalla("t", f"""          <g id="t-ond"><path d="M330 150 Q360 170 330 190" stroke="var(--amber)" stroke-width="4" fill="none" />
            <path d="M350 136 Q390 170 350 204" stroke="var(--amber)" stroke-width="4" fill="none" />
            <text x="290" y="300" {M} font-size="28" fill="var(--amber)">INTERROGACIÓN</text></g>
          {bloque("t-b", 130, 240)}
          {xpdr("t")}""", cx=170, cy=170, r=140)}],
    [("TRANSPONDEDOR", "cyan", "Emisor-receptor de <b>baliza radar</b> en el panel.", "T.ini"),
     ("RESPONDE CON UN CÓDIGO", "green", "Aparece en la pantalla; la <b>luz de respuesta</b> parpadea.", "T.int"),
     ("CÓDIGO ASIGNADO", "amber", "El código te lo asigna <b>el control</b>.", "T.par")],
    ocultos=["#t-ond", "#t-b", "#t-xp"],
    steps=[("show", "#t-xp", "T.pan"), barrido("t", 170, 170), ("show", "#t-ond", "T.int"), ("show", "#t-b", "T.cod"),
           ("raw", 'tl.fromTo("#t-rl", { fillOpacity: 0.25 }, { fillOpacity: 1, duration: 0.18, yoyo: true, repeat: 7 }, T.par);'),
           ("pulse", "#t-cod", "T.asi", "512 112")],
))

# 3) IDENT
escenas.append(contenido(
    "ident", "i", "IDENT", "Ident",
    {"ini": "pide-0.1", "pre": "presiona@1-0.1", "int": "intensifica-0.1", "pra": "práctica-0.1"},
    [{"kind": "panel", "svg": pantalla("i", f"""          {bloque("i-b", 150, 200)}
          <circle id="i-glow" cx="150" cy="200" r="34" fill="var(--green)" fill-opacity="0.45" />
          {xpdr("i")}
          <text id="i-voz" x="400" y="260" {M} font-size="28" fill="var(--cyan)">“IDENT, N123”</text>""", cx=170, cy=170, r=140)}],
    [("“IDENT”", "amber", "Presiona <b>brevemente</b> el botón cuando te lo pidan.", "T.ini"),
     ("IDENTIFICACIÓN", "green", "Tu eco se <b>intensifica</b> en la pantalla del controlador.", "T.int"),
     ("BUENA PRÁCTICA", "cyan", "Confirma de viva voz el <b>cambio de código</b> o el ident.", "T.pra")],
    ocultos=["#i-glow", "#i-voz"],
    steps=[barrido("i", 170, 170), ("pulse", "#i-id", "T.pre", "562 164"),
           ("raw", 'tl.fromTo("#i-glow", { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1.3, svgOrigin: "150 200", duration: 0.5, yoyo: true, repeat: 3 }, T.int);'),
           ("show", "#i-voz", "T.pra")],
))

# 4) Modo C
escenas.append(contenido(
    "modoc", "c", "MODO C · ALTITUD", "Modo C",
    {"ini": "primario-0.1", "cod": "codificador-0.1", "alt": "ele@1-0.2", "env": "envía-0.1", "mc": "ce-0.1", "kol": "kollsman-0.1"},
    [{"kind": "panel", "svg": pantalla("c", f"""          <g id="c-rb"><line x1="170" y1="170" x2="250" y2="90" stroke="var(--ink-dim)" stroke-width="3" stroke-dasharray="8 6" />
            <circle cx="250" cy="90" r="7" fill="var(--green)" fill-opacity="0.5" /><text x="20" y="334" {M} font-size="28" fill="var(--ink-dim)">DIST + MARCACIÓN</text></g>
          {bloque("c-b", 130, 250, "065")}
          {xpdr("c")}
          <g id="c-kol"><rect x="400" y="210" width="224" height="60" rx="8" fill="#11181f" stroke="var(--panel-edge)" stroke-width="3" />
            <text x="512" y="250" text-anchor="middle" {M} font-size="30" fill="var(--cyan)">30.12 inHg</text>
            <text x="512" y="310" text-anchor="middle" {M} font-size="28" fill="var(--red)">ATC: IGUAL</text></g>""", cx=170, cy=170, r=140)}],
    [("SOLO PRIMARIO", "dim", "Da solo <b>distancia y marcación</b> desde la antena.", "T.ini"),
     ("MODO C · ALT", "cyan", "Con altímetro codificador envía tu <b>altitud de presión</b>.", "T.cod"),
     ("KOLLSMAN", "red", "Ajustarla <b>no cambia</b> la altitud que ve el controlador.", "T.kol")],
    ocultos=["#c-rb", "#c-b", "#c-kol"],
    steps=[barrido("c", 170, 170), ("show", "#c-rb", "T.ini"), ("pulse", "#c-alt", "T.alt", "459 164"), ("show", "#c-b", "T.env"),
           ("pulse", "#c-b", "T.mc", "160 230"), ("show", "#c-kol", "T.kol")],
))

# 5) Norma: transpondedor, Modo C y ADS-B Out (ACTUALIZACIÓN)
escenas.append(contenido(
    "norma", "n", "14 CFR 91.215 · 91.225", "¿Obligatorio?",
    {"ini": "encendido-0.1", "rep": "reporte-0.1", "cls": "clases-0.1", "vel": "círculo-0.1", "act": "actualización-0.1",
     "ads": "out-0.4"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <g id="n-vel"><circle cx="200" cy="170" r="150" fill="none" stroke="var(--amber)" stroke-width="4" stroke-dasharray="12 8" />
            <text x="200" y="300" text-anchor="middle" {M} font-size="28" fill="var(--amber)">30 NM</text></g>
          <g id="n-cls"><circle cx="200" cy="170" r="90" fill="var(--class-b)" fill-opacity="0.25" stroke="var(--class-b)" stroke-width="5" />
            <circle cx="200" cy="170" r="45" fill="var(--class-b)" fill-opacity="0.35" stroke="var(--class-b)" stroke-width="4" />
            <text x="200" y="182" text-anchor="middle" {M} font-size="34" fill="#ffffff">B</text></g>
          <g id="n-abc"><rect x="380" y="30" width="240" height="60" rx="8" fill="var(--class-a)" fill-opacity="0.25" stroke="var(--class-a)" stroke-width="3" />
            <text x="500" y="70" text-anchor="middle" {M} font-size="30" fill="var(--ink)">A · B · C</text>
            <text x="500" y="130" text-anchor="middle" {M} font-size="28" fill="var(--cyan)">MODO C</text></g>
          <g id="n-ads"><rect x="380" y="180" width="240" height="120" rx="10" fill="var(--red)" fill-opacity="0.15" stroke="var(--red)" stroke-width="4" />
            <text x="500" y="226" text-anchor="middle" {M} font-size="32" fill="var(--red)">ADS-B OUT</text>
            <text x="500" y="276" text-anchor="middle" {M} font-size="28" fill="var(--ink)">1 ENE 2020</text></g>"""}],
    [("ESPACIO AÉREO CONTROLADO", "green", "Si lo tienes, el transpondedor va <b>siempre encendido</b>.", "T.ini"),
     ("MODO C OBLIGATORIO", "cyan", "Clases <b>A, B y C</b> y en <b>30 NM</b> del aeropuerto principal de una B.", "T.rep"),
     ("ACTUALIZACIÓN", "red", "Desde 2020, <b>ADS-B Out</b> ahí, transmitiendo siempre.", "T.act")],
    ocultos=["#n-vel", "#n-cls", "#n-abc", "#n-ads"],
    steps=[("show", "#n-abc", "T.cls"), ("show", "#n-cls", "T.cls+0.6"), ("show", "#n-vel", "T.vel"), ("show", "#n-ads", "T.act"),
           ("pulse", "#n-ads", "T.ads", "500 240")],
))

escenas.append(cierre("25", "Procedimientos de comunicación",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--cyan)" stroke-width="4" />
        <text x="320" y="62" text-anchor="middle" {M} font-size="32" fill="var(--cyan)">ALFA · BRAVO · CHARLIE</text>
        <text x="320" y="110" text-anchor="middle" {M} font-size="30" fill="var(--green)">“LISTO PARA COPIAR”</text>""", "procedimientos-0.1"))

montar(EP, "24", "RADAR Y XPDR", escenas)
print("EP24 escenas:", [e[0] for e in escenas])
