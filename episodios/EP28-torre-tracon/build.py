"""Genera las escenas del EP28 con tools/escena.py y tools/carta.py.
Ejecutar desde la raíz: python episodios/EP28-torre-tracon/build.py"""
import shutil
import sys
from pathlib import Path

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta, K

EP = "episodios/EP28-torre-tracon"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'


class Foto:
    """Foto real usada como 'página' del visor de carta.py (unidades = píxeles de la foto / K)."""
    def __init__(self, ep_dir, clave, origen):
        from PIL import Image
        self.clave = clave
        self.src = f"assets/cartas/{clave}.jpg"
        dst = Path(ep_dir) / self.src
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(origen, dst)
        w, h = Image.open(origen).size
        self.w, self.h = w / K, h / K

    @staticmethod
    def px(x0, y0, x1, y1):
        return (x0 / K, y0 / K, x1 / K, y1 / K)


def pantalla(p, extra, cx=200, cy=170, r=150):
    """Pantalla de radar del controlador con barrido (igual que EP24)."""
    return f"""          <rect x="0" y="0" width="640" height="340" fill="#05080b" />
          <circle cx="{cx}" cy="{cy}" r="{r}" fill="#071a12" stroke="var(--green)" stroke-opacity="0.5" stroke-width="3" />
          <circle cx="{cx}" cy="{cy}" r="{r * 2 // 3}" fill="none" stroke="var(--green)" stroke-opacity="0.25" stroke-width="2" />
          <circle cx="{cx}" cy="{cy}" r="{r // 3}" fill="none" stroke="var(--green)" stroke-opacity="0.25" stroke-width="2" />
          <line id="{p}-sw" x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r}" stroke="var(--green)" stroke-width="4" stroke-opacity="0.8" />
{extra}"""


def barrido(p, cx=200, cy=170):
    return ("raw", f'tl.fromTo("#{p}-sw", {{ rotation: 0 }}, {{ rotation: 3600, svgOrigin: "{cx} {cy}", duration: 40, ease: "none" }}, 0);')


def torre(x, y, col="var(--ink)", s=1.0):
    """Torre de control (base en x, y)."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="-10" y="-120" width="20" height="120" fill="#2a3946" stroke="{col}" stroke-width="2" />'
            f'<path d="M-34 -150 L34 -150 L26 -120 L-26 -120 Z" fill="#11181f" stroke="{col}" stroke-width="3" />'
            f'<rect x="-28" y="-146" width="56" height="18" fill="var(--cyan)" fill-opacity="0.45" />'
            f'<rect x="-38" y="-158" width="76" height="8" fill="{col}" /></g>')


def heli(id_, x, y, col="var(--amber)"):
    """Helicóptero esquemático (vista lateral) centrado en x, y."""
    return (f'<g id="{id_}"><g transform="translate({x} {y})">'
            f'<ellipse cx="0" cy="0" rx="22" ry="12" fill="{col}" />'
            f'<rect x="18" y="-4" width="34" height="6" fill="{col}" />'
            f'<rect x="48" y="-12" width="5" height="14" fill="{col}" />'
            f'<line x1="-30" y1="-16" x2="30" y2="-16" stroke="{col}" stroke-width="4" />'
            f'<line x1="0" y1="-16" x2="0" y2="-10" stroke="{col}" stroke-width="4" />'
            f'<line x1="-16" y1="15" x2="14" y2="15" stroke="{col}" stroke-width="3" /></g></g>')


escenas = []

# 0) Gancho: la torre y el radar terminal
escenas.append(gancho(
    "28", "Torre y TRACON", "Local · Salida · MVA",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          <rect x="0" y="290" width="640" height="50" fill="#16261b" />
          <rect x="40" y="296" width="300" height="12" fill="#3b4652" />
          {torre(150, 296, s=1.2)}
          <circle cx="470" cy="150" r="120" fill="#071a12" stroke="var(--green)" stroke-opacity="0.6" stroke-width="3" />
          <circle cx="470" cy="150" r="80" fill="none" stroke="var(--green)" stroke-opacity="0.3" stroke-width="2" />
          <circle cx="470" cy="150" r="40" fill="none" stroke="var(--green)" stroke-opacity="0.3" stroke-width="2" />
          <line id="g-sw" x1="470" y1="150" x2="470" y2="30" stroke="var(--green)" stroke-width="4" />
          <circle id="g-pt" cx="520" cy="110" r="8" fill="var(--amber)" />
          <path d="M210 120 Q330 40 450 105" fill="none" stroke="var(--magenta)" stroke-width="4" stroke-dasharray="10 8" />
          <text x="236" y="70" {M} font-size="28" fill="var(--magenta)">RELEASE</text>""",
    "Cap. 2 · ATC Towers · TRACON · págs. 2-6 a 2-7",
    {"ep": "episodio-0.05", "sub": "tracon-0.1", "pun": "arriba-0.1"},
    steps=[("pulse", "#g-pt", "T.pun", "520 110"), barrido("g", 470, 150)],
    cap=2,
))

# 1) "Clearance on request"
escenas.append(contenido(
    "pedido", "p", "CLEARANCE ON REQUEST", "Aún sin ficha",
    {"ini": "listo-0.1", "fic": "ficha-0.1", "tra": "autorización-0.1", "lla": "llamarán-0.1", "apr": "aprovechas-0.1", "rod": "rodaje-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          {torre(540, 320, s=1.1)}
          <g id="p-b1"><rect x="20" y="24" width="400" height="60" rx="12" fill="var(--cyan)" fill-opacity="0.15" stroke="var(--cyan)" stroke-width="3" />
            <text x="40" y="64" {M} font-size="30" fill="var(--cyan)">“READY TO COPY”</text></g>
          <g id="p-b2"><rect x="20" y="104" width="440" height="60" rx="12" fill="var(--amber)" fill-opacity="0.15" stroke="var(--amber)" stroke-width="3" />
            <text x="40" y="144" {M} font-size="30" fill="var(--amber)">“CLEARANCE ON REQUEST”</text></g>
          <g id="p-strip"><rect x="20" y="190" width="300" height="56" rx="4" fill="#f6f3ea" stroke="var(--chart-frame)" stroke-width="2" />
            <text x="34" y="226" {M} font-size="28" fill="#1d1d1b">FICHA · CENTER</text></g>
          <text id="p-x" x="336" y="230" {M} font-size="34" fill="var(--red)">✕</text>
          <g id="p-taxi"><rect x="20" y="268" width="380" height="52" rx="10" fill="var(--green)" fill-opacity="0.15" stroke="var(--green)" stroke-width="3" />
            <text x="36" y="304" {M} font-size="28" fill="var(--green)">RODAJE + CHEQUEOS</text></g>"""}],
    [("“LISTO PARA COPIAR”", "cyan", "Lo pides <b>antes</b> de que llegue tu ficha del Center.", "T.ini"),
     ("CLEARANCE ON REQUEST", "amber", "Autorización <b>en trámite</b>: te llaman al recibirla.", "T.tra"),
     ("APROVECHA EL TIEMPO", "green", "<b>Rodaje</b> y comprobaciones antes del despegue.", "T.apr")],
    ocultos=["#p-b1", "#p-b2", "#p-strip", "#p-x", "#p-taxi"],
    steps=[("show", "#p-b1", "T.ini"), ("show", "#p-strip", "T.fic"), ("show", "#p-x", "T.fic+0.4"),
           ("show", "#p-b2", "T.tra"), ("hide", "#p-x", "T.lla"), ("pulse", "#p-strip", "T.lla", "170 218"),
           ("show", "#p-taxi", "T.rod")],
))

# 2) Controlador local, torres IFR/VFR y los 500 ft cedidos
escenas.append(contenido(
    "local", "l", "CONTROLADOR LOCAL", "La torre",
    {"ini": "controlador-0.1", "ifr": "torres@1-0.1", "vis": "visual-0.3", "dos": "dos-0.1", "ced": "ceder-0.1",
     "vec": "vectorean-0.1", "coo": "coordina-0.1"},
    [{"kind": "panel", "svg": f"""          <defs><linearGradient id="l-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b2a4a" /><stop offset="1" stop-color="#123c5e" /></linearGradient></defs>
          <rect x="0" y="0" width="640" height="340" fill="url(#l-sky)" />
          <rect x="0" y="300" width="640" height="40" fill="#1d3a22" />
          <rect x="250" y="300" width="230" height="8" fill="#3b4652" />
          <g id="l-d"><rect x="150" y="90" width="430" height="210" fill="var(--class-d)" fill-opacity="0.22" stroke="var(--class-d)" stroke-width="4" stroke-dasharray="14 8" />
            <text x="166" y="290" {M} font-size="30" fill="var(--class-d)">CLASE D</text></g>
          <g id="l-top"><rect x="150" y="90" width="430" height="42" fill="var(--cyan)" fill-opacity="0.35" />
            <text x="232" y="121" {M} font-size="28" fill="#ffffff">500 ft → RADAR</text></g>
          <g id="l-esc"><line x1="120" y1="90" x2="120" y2="300" stroke="var(--amber)" stroke-width="3" />
            <line x1="110" y1="90" x2="130" y2="90" stroke="var(--amber)" stroke-width="3" />
            <text x="10" y="80" {M} font-size="28" fill="var(--amber)">2,500 ft</text>
            <text x="38" y="290" {M} font-size="28" fill="var(--amber)">AGL</text></g>
          <g id="l-pis"><rect x="250" y="296" width="230" height="16" fill="var(--green)" fill-opacity="0.6" /></g>
          {torre(530, 300, s=0.9)}
          <path id="l-ruta" d="M10 112 L630 112" stroke="var(--magenta)" stroke-width="4" stroke-dasharray="12 8" />
          {heli("l-h", 40, 112)}"""}],
    [("CONTROLADOR LOCAL", "green", "Se encarga de la <b>Clase D</b> y de las <b>pistas activas</b>.", "T.ini"),
     ("TORRE IFR · TORRE VFR", "cyan", "IFR: <b>puede dar vectores</b>. VFR: solo recibe del radar, <b>sin vectores</b>.", "T.ifr"),
     ("2,500 ft SOBRE EL CAMPO", "amber", "La torre suele ceder los <b>500 ft superiores</b> al radar.", "T.dos"),
     ("SOBREVUELO VECTOREADO", "magenta", "<b>No llamas a la torre</b>: el ATC coordina todo.", "T.vec")],
    ocultos=["#l-d", "#l-top", "#l-esc", "#l-ruta", "#l-h", "#l-pis"],
    steps=[("show", "#l-d", "T.ini"), ("show", "#l-pis", "T.ini+0.8"), ("show", "#l-esc", "T.dos"),
           ("show", "#l-top", "T.ced"), ("pulse", "#l-top", "T.ced+0.4", "365 111"),
           ("show", "#l-ruta", "T.vec"), ("show", "#l-h", "T.vec"),
           ("move", "#l-h", "T.vec", "{x: 520}", 5.0)],
))

# 3) Liberación de salida
escenas.append(contenido(
    "liberacion", "b", "RELEASE", "La liberación",
    {"ini": "reportas-0.1", "lib": "liberación-0.1", "flu": "flujo-0.1", "esp": "esperar-0.2"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          {torre(110, 250)}
          <text x="50" y="300" {M} font-size="28" fill="var(--ink)">TORRE</text>
          <g><rect x="440" y="120" width="170" height="130" rx="8" fill="#11181f" stroke="var(--magenta)" stroke-width="3" />
            <circle cx="525" cy="185" r="44" fill="#071a12" stroke="var(--green)" stroke-width="3" />
            <line id="b-sw" x1="525" y1="185" x2="525" y2="141" stroke="var(--green)" stroke-width="3" />
            <text x="452" y="300" {M} font-size="28" fill="var(--magenta)">TRACON</text></g>
          <g id="b-pide"><path d="M160 110 L430 150" stroke="var(--amber)" stroke-width="4" marker-end="url(#b-ar)" />
            <text x="200" y="98" {M} font-size="28" fill="var(--amber)">¿RELEASE?</text></g>
          <defs><marker id="b-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="var(--amber)" /></marker>
            <marker id="b-ag" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="var(--green)" /></marker></defs>
          <g id="b-ok"><path d="M430 210 L160 190" stroke="var(--green)" stroke-width="4" marker-end="url(#b-ag)" />
            <text x="220" y="240" {M} font-size="28" fill="var(--green)">RELEASED</text></g>
          <g id="b-hold"><rect x="170" y="20" width="250" height="52" rx="8" fill="var(--red)" fill-opacity="0.15" stroke="var(--red)" stroke-width="3" />
            <text x="186" y="56" {M} font-size="28" fill="var(--red)">HOLD FOR RELEASE</text></g>"""}],
    [("LISTO PARA DESPEGAR", "cyan", "Desde el <b>punto de espera</b>.", "T.ini"),
     ("LIBERACIÓN", "amber", "La torre se la pide al <b>TRACON</b>.", "T.lib"),
     ("FLUJO DE SALIDAS", "green", "Sin hueco en el flujo <b>no hay despegue</b>: quizá esperes.", "T.flu")],
    ocultos=["#b-pide", "#b-ok", "#b-hold"],
    steps=[("show", "#b-pide", "T.lib"), ("show", "#b-hold", "T.flu"), ("hide", "#b-hold", "T.esp-0.7"), ("show", "#b-ok", "T.esp-0.6"),
           ("raw", 'tl.fromTo("#b-sw", { rotation: 0 }, { rotation: 3600, svgOrigin: "525 185", duration: 40, ease: "none" }, 0);')],
))

# 4) El TRACON: 30 NM, 10,000 ft, sectores y "Approach"
SEC = [("var(--cyan)", -90, 0), ("var(--magenta)", 0, 90), ("var(--green)", 90, 180), ("var(--violet)", 180, 270)]


def sector(i, col, a0, a1, cx=200, cy=170, r=150):
    import math
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    return (f'<path id="t-s{i}" d="M{cx} {cy} L{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f} Z" '
            f'fill="{col}" fill-opacity="0.22" stroke="{col}" stroke-width="3" />')


escenas.append(contenido(
    "tracon", "t", "TERMINAL RADAR APPROACH CONTROL", "El TRACON",
    {"ini": "tracon-0.1", "une": "une-0.1", "tre": "treinta-0.1", "diez": "diez-0.1", "sec": "sectores-0.1",
     "apr": "aproximación@2-0.1", "sal": "contacte-0.1", "f": "cuatro-0.5"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          <circle cx="200" cy="170" r="150" fill="#0f2740" stroke="var(--magenta)" stroke-width="4" />
          <g id="t-sec">{''.join(sector(i, *s) for i, s in enumerate(SEC))}</g>
          <g id="t-ruta"><line x1="200" y1="170" x2="390" y2="40" stroke="var(--ink-dim)" stroke-width="3" stroke-dasharray="10 8" />
            <text x="392" y="40" {M} font-size="28" fill="var(--ink-dim)">EN RUTA</text></g>
          <g id="t-r"><line x1="200" y1="170" x2="350" y2="170" stroke="var(--amber)" stroke-width="4" />
            <text x="236" y="206" {M} font-size="28" fill="var(--amber)">30 NM</text></g>
          <rect x="190" y="160" width="20" height="20" fill="#ffffff" />
          <g id="t-alt"><rect x="420" y="90" width="40" height="140" fill="var(--magenta)" fill-opacity="0.25" stroke="var(--magenta)" stroke-width="3" />
            <text x="470" y="100" {M} font-size="28" fill="var(--amber)">10,000</text><text x="470" y="134" {M} font-size="28" fill="var(--amber)">ft</text></g>
          <g id="t-f"><rect x="410" y="250" width="216" height="56" rx="8" fill="var(--magenta)" fill-opacity="0.2" stroke="var(--magenta)" stroke-width="3" />
            <text x="424" y="288" {M} font-size="28" fill="var(--ink)">DEP 120.4</text></g>"""}],
    [("TRACON", "magenta", "Enlace entre el aeropuerto y la <b>estructura en ruta</b>.", "T.ini"),
     ("30 NM · 10,000 ft", "amber", "Dimensiones <b>típicas</b>; varían mucho.", "T.tre"),
     ("SECTORES", "cyan", "Cada sector con su <b>propia frecuencia</b>.", "T.sec"),
     ("“APPROACH”", "green", "Salvo otra indicación: “Contact departure on <b>120.4</b>”.", "T.apr")],
    ocultos=["#t-sec", "#t-ruta", "#t-r", "#t-alt", "#t-f"],
    steps=[("show", "#t-ruta", "T.une"), ("show", "#t-r", "T.tre"), ("show", "#t-alt", "T.diez"),
           ("show", "#t-sec", "T.sec"), ("pulse", "#t-s1", "T.sec+0.8", "200 170"),
           ("show", "#t-f", "T.sal"), ("pulse", "#t-f", "T.f", "518 278")],
))

# 5) MVA — Fig. 2-8 original del manual (dominio público)
FIG = Pagina(EP, "fig2-8", "../curso-vuelo-instrumentos.pdf", 56)
escenas.append(carta(
    "mva", "v", "MVA · ALTITUD DE VECTOREO", "Las MVA",
    {"ini": "asignarte-0.1", "mva": "eme-0.1", "baj": "bajas-0.1", "ves": "ves-0.1", "con": "controlador-0.1",
     "pre": "pregunta-0.1", "par": "parece-0.1"},
    [Toma("0", FIG, (282, 312, 530, 584)),
     Toma("T.baj", FIG, (355, 395, 455, 480), marcas=[("T.baj+0.5", (406, 417, 430, 431)), ("T.baj+0.9", (418, 447, 442, 461))]),
     Toma("T.con", FIG, (312, 440, 412, 560), marcas=[("T.con+0.6", (366, 462, 391, 476)), ("T.con+0.9", (305, 534, 371, 556), "cyan")])],
    notas=[("T.ini", "cyan", "MVA", "Altitud mínima de <b>vectoreo</b>: puede ser <b>más baja</b> que las publicadas."),
           ("T.ves", "amber", "SOLO EN EL RADAR", "No se publican: están en la <b>pantalla del controlador</b>."),
           ("T.par", "red", "¿TE PARECE MUY BAJA?", "<b>Pregunta</b> al controlador antes de descender.")],
    fuente="FAA-H-8083-15B · Fig. 2-8",
))

# 6) Contacto con salida y bloque de datos
escenas.append(contenido(
    "contacto", "c", "DEPARTURE", "Llamar a salida",
    {"ini": "despegue-0.1", "rep": "repitas-0.1", "lla": "llama-0.1", "blo": "bloque-0.1", "id": "identificación-0.1",
     "tip": "tipo-0.1", "alt": "altitud-0.1", "vel": "velocidad-0.1"},
    [{"kind": "panel", "svg": pantalla("c", f"""          <g id="c-b"><rect x="141" y="211" width="18" height="18" fill="none" stroke="var(--green)" stroke-width="3" />
            <line x1="160" y1="210" x2="184" y2="186" stroke="var(--green)" stroke-width="2" />
            <text id="c-id" x="188" y="150" {M} font-size="28" fill="var(--green)">N123</text>
            <text id="c-tip" x="268" y="150" {M} font-size="28" fill="var(--green)">B407</text>
            <text id="c-alt" x="188" y="182" {M} font-size="28" fill="var(--green)">019</text>
            <text id="c-vel" x="268" y="182" {M} font-size="28" fill="var(--green)">12</text></g>
          <g id="c-lab"><text x="420" y="110" {M} font-size="28" fill="var(--cyan)">ID · TIPO</text>
            <text x="420" y="150" {M} font-size="28" fill="var(--cyan)">ALT · VEL</text>
            <text x="420" y="200" {M} font-size="28" fill="var(--ink-dim)">(EJEMPLO)</text></g>
          <g id="c-no"><rect x="404" y="240" width="224" height="72" rx="10" fill="var(--red)" fill-opacity="0.15" stroke="var(--red)" stroke-width="3" />
            <text x="418" y="270" {M} font-size="28" fill="var(--red)">NO REPETIR</text>
            <text x="418" y="300" {M} font-size="28" fill="var(--red)">LA AUTORIZ.</text></g>""", cx=170, cy=170, r=140)}],
    [("YA TE ESPERAN", "green", "Salida tiene tu <b>ficha</b> o tus datos en pantalla.", "T.ini"),
     ("NO REPITAS", "red", "<b>Solo establece contacto</b> cuando la torre te lo indique.", "T.rep"),
     ("BLOQUE DE DATOS", "cyan", "<b>Identificación, tipo, altitud y velocidad</b>.", "T.blo")],
    ocultos=["#c-b", "#c-lab", "#c-no"],
    steps=[barrido("c", 170, 170), ("show", "#c-no", "T.rep"), ("show", "#c-b", "T.blo"), ("show", "#c-lab", "T.blo+0.3"),
           ("pulse", "#c-id", "T.id", "220 140"), ("pulse", "#c-tip", "T.tip", "300 140"),
           ("pulse", "#c-alt", "T.alt", "210 172"), ("pulse", "#c-vel", "T.vel", "282 172")],
))

# 7) Transpondedor: foto real de flyhnd (Garmin GTX 330 en ALT, 2.ª foto, más legible) — ACTUALIZACIÓN AIM 4-1-20
FOTO = Foto(EP, "xpdr-flyhnd", "media/fotos/flyhnd-panel-2-sin-boligrafo.jpg")
XP = Foto.px(880, 1809, 2680, 2990)       # transpondedor completo (encuadre 640:420, abajo del visor)
STBY = Foto.px(1100, 2680, 1190, 2805)
ALTB = Foto.px(1169, 2664, 1277, 2775)
LCD = Foto.px(1425, 2609, 1924, 2747)
FL = Foto.px(1980, 2683, 2220, 2747)
_, html_x = carta(
    "transpondedor", "x", "XPDR · ACTUALIZACIÓN", "Transpondedor",
    {"ini": "manual-0.1", "esp": "espera-0.1", "cod": "código-0.1", "hoy": "hoy-0.1", "alt": "altitud-0.1",
     "ads": "out-0.4", "are": "área-0.1", "rod": "rodaje-0.1"},
    [Toma("0", FOTO),
     Toma("T.ini", FOTO, XP, marcas=[("T.esp", STBY, "red")]),
     Toma("T.hoy", FOTO, XP, directo=True, marcas=[("T.alt", ALTB, "green"), ("T.alt+0.4", LCD, "green"), ("T.ads", FL, "amber")])],
    notas=[("T.ini", "red", "MANUAL 2012", "Transpondedor en <b>STBY</b> hasta la autorización de despegue."),
           ("T.hoy", "amber", "ACTUALIZACIÓN · AIM 4-1-20", "<b>ALT</b> y <b>ADS-B Out</b> activos en toda el área de movimiento, desde el rodaje.")],
    fuente="Foto: flyhnd · GTX 330",
)
escenas.append(("transpondedor", html_x.replace("background: #ffffff;", "background: #05080b;")))

escenas.append(cierre("29", "Radar del TRACON, TEC y MSAW",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--cyan)" stroke-width="4" />
        <circle cx="90" cy="70" r="46" fill="#071a12" stroke="var(--green)" stroke-width="3" />
        <path d="M70 50 Q100 40 112 70 Q100 96 76 84 Z" fill="var(--amber)" fill-opacity="0.6" />
        <text x="170" y="62" {M} font-size="30" fill="var(--cyan)">ASR · ARTS · TEC</text>
        <text x="170" y="108" {M} font-size="30" fill="var(--red)">MSAW · 2 MIN</text>""", "radar-0.1"))

montar(EP, "28", "TORRE Y TRACON", escenas)
print("EP28 escenas:", [e[0] for e in escenas])
