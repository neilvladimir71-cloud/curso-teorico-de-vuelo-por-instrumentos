"""Genera las escenas del EP23 con tools/escena.py. Ejecutar desde la raíz: python episodios/EP23-equipo-comunicacion/build.py"""
import sys
sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar

EP = "episodios/EP23-equipo-comunicacion"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'
F = 'font-family="Inter, sans-serif" font-weight="700"'


def lcd(x, y, w, h, txt, col, size=40, id_=None):
    g = f' id="{id_}"' if id_ else ""
    return (f'<g{g}><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#05080b" stroke="var(--panel-edge)" stroke-width="3" />'
            f'<text x="{x + w / 2}" y="{y + h / 2 + size * 0.36}" text-anchor="middle" {M} font-size="{size}" fill="{col}">{txt}</text></g>')


escenas = []

# 0) Gancho: radio NAV/COM
escenas.append(gancho(
    "23", "El sistema ATC", "Equipo de comunicación",
    f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <rect x="20" y="30" width="600" height="180" rx="14" fill="#11181f" stroke="var(--panel-edge)" stroke-width="4" />
          <text x="40" y="70" {M} font-size="28" fill="var(--ink-dim)">COM</text>
          <text x="340" y="70" {M} font-size="28" fill="var(--ink-dim)">NAV</text>
          {lcd(40, 86, 270, 100, "134.575", "var(--green)", 52, "g-com")}
          {lcd(340, 86, 260, 100, "112.10", "var(--cyan)", 52)}
          <path d="M40 300 Q160 230 320 280 T620 260" stroke="#ffffff" stroke-opacity="0.35" stroke-width="40" fill="none" />
          <text x="320" y="320" text-anchor="middle" {M} font-size="28" fill="var(--amber)">IMC · ¿CON QUIÉN HABLAS?</text>""",
    "Cap. 2 · Communication Equipment · pág. 2-1 a 2-3",
    {"rad": "radio-0.1", "ep": "episodio-0.05", "sub": "sistema-0.1"},
    steps=[("pulse", "#g-com", "T.rad", "175 136")],
    cap=2,
))

# 1) Qué veremos en el capítulo
fila = lambda i, y, col, n, txt: (f'<g id="k-f{i}"><rect x="30" y="{y}" width="580" height="84" rx="12" fill="{col}" fill-opacity="0.16" stroke="{col}" stroke-width="4" />'
                                 f'<text x="56" y="{y + 56}" {M} font-size="40" fill="{col}">{n}</text>'
                                 f'<text x="120" y="{y + 54}" {F} font-size="34" fill="var(--ink)">{txt}</text></g>')
escenas.append(contenido(
    "capitulo", "k", "CAPÍTULO 2", "El sistema ATC",
    {"ini": "capítulo-0.1", "eq": "equipo-0.1", "pro": "procedimientos-0.1", "dep": "dependencias-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          {fila(1, 20, "var(--green)", "1", "Equipo de comunicación")}
          {fila(2, 126, "var(--cyan)", "2", "Procedimientos con ATC")}
          {fila(3, 232, "var(--magenta)", "3", "Dependencias del ATC")}"""}],
    [("VUELO IFR EN EL NAS", "cyan", "Equipo, procedimientos y <b>FSS · Torre · TRACON · ARTCC</b>.", "T.ini")],
    ocultos=["#k-f1", "#k-f2", "#k-f3"],
    steps=[("show", "#k-f1", "T.eq"), ("show", "#k-f2", "T.pro"), ("show", "#k-f3", "T.dep")],
))

# 2) Banda VHF y separación de 25 kHz
escenas.append(contenido(
    "vhf", "v", "BANDA VHF", "118 a 137 MHz",
    {"ini": "pilotos-0.1", "ban": "dieciocho-0.3", "sep": "veinticinco-0.1", "sin": "sintonizar-0.1",
     "eje": "ejemplo-0.1", "pide": "asigna-0.1"},
    [{"kind": "panel", "svg": f"""          <defs><linearGradient id="v-band" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="var(--cyan)" /><stop offset="1" stop-color="var(--violet)" /></linearGradient></defs>
          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <g id="v-banda"><rect x="30" y="40" width="580" height="50" rx="10" fill="url(#v-band)" />
            <text x="30" y="130" {M} font-size="30" fill="var(--cyan)">118.000</text>
            <text x="610" y="130" text-anchor="end" {M} font-size="30" fill="var(--violet)">136.975</text>
            <text x="320" y="74" text-anchor="middle" {M} font-size="30" fill="#05080b">VHF · MHz</text></g>
          <g id="v-pasos">
            <line x1="60" y1="190" x2="580" y2="190" stroke="var(--ink-dim)" stroke-width="3" />
            <line x1="60" y1="176" x2="60" y2="204" stroke="var(--ink)" stroke-width="4" />
            <line x1="233" y1="176" x2="233" y2="204" stroke="var(--ink)" stroke-width="4" />
            <line x1="407" y1="176" x2="407" y2="204" stroke="var(--ink)" stroke-width="4" />
            <line x1="580" y1="176" x2="580" y2="204" stroke="var(--ink)" stroke-width="4" />
            <text x="60" y="240" text-anchor="middle" {M} font-size="28" fill="var(--ink-dim)">.500</text>
            <text x="233" y="240" text-anchor="middle" {M} font-size="28" fill="var(--ink-dim)">.525</text>
            <text x="407" y="240" text-anchor="middle" {M} font-size="28" fill="var(--ink-dim)">.550</text>
            <text x="580" y="240" text-anchor="end" {M} font-size="28" fill="var(--amber)">.575</text>
            <text x="320" y="166" text-anchor="middle" {M} font-size="28" fill="var(--amber)">25 kHz</text></g>
          {lcd(160, 260, 320, 66, "134.575", "var(--green)", 44, "v-lcd")}"""}],
    [("COMUNICACIÓN CON ATC", "cyan", "VHF de <b>118.000</b> a <b>136.975 MHz</b>.", "T.ini"),
     ("SEPARACIÓN 25 kHz", "amber", "Ej.: 134.500 · <b>134.575</b> · 134.600.", "T.sep"),
     ("¿NO LA PUEDES SELECCIONAR?", "red", "Pide al control <b>otra frecuencia</b>.", "T.pide")],
    ocultos=["#v-banda", "#v-pasos", "#v-lcd"],
    steps=[("show", "#v-banda", "T.ban"), ("pulse", "#v-banda", "T.ban+2.2", "320 65"), ("show", "#v-pasos", "T.sep"), ("show", "#v-lcd", "T.sin"), ("pulse", "#v-lcd", "T.eje", "320 293")],
))

# 3) Símplex y dúplex
escenas.append(contenido(
    "simplex", "s", "SÍMPLEX · DÚPLEX", "Símplex y dúplex",
    {"ini": "típica-0.1", "act": "activa-0.1", "res": "reserva-0.1", "sim": "símplex-0.1", "fss": "estaciones-0.1",
     "tx": "veintidós-0.1", "rx": "vor-0.1", "dup": "dúplex-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <text x="30" y="44" {M} font-size="28" fill="var(--ink-dim)">COM</text>
          <text x="340" y="44" {M} font-size="28" fill="var(--ink-dim)">NAV</text>
          {lcd(30, 60, 140, 70, "121.10", "var(--green)", 34, "s-act")}
          {lcd(176, 60, 140, 70, "124.65", "var(--ink-dim)", 34, "s-res")}
          {lcd(340, 60, 270, 70, "VOR 114.9", "var(--cyan)", 34)}
          <text x="100" y="160" text-anchor="middle" {M} font-size="28" fill="var(--green)">ACTIVA</text>
          <text x="246" y="160" text-anchor="middle" {M} font-size="28" fill="var(--ink-dim)">RESERVA</text>
          <g id="s-sim"><path d="M100 180 V230" stroke="var(--green)" stroke-width="5" /><polygon points="100,176 90,194 110,194" fill="var(--green)" /><polygon points="100,234 90,216 110,216" fill="var(--green)" />
            <text x="130" y="220" {M} font-size="28" fill="var(--green)">TX + RX</text></g>
          <g id="s-dup">
            {lcd(30, 250, 230, 64, "TX 122.1", "var(--amber)", 34)}
            {lcd(380, 250, 230, 64, "RX VOR", "var(--cyan)", 34)}
            <path d="M270 282 H370" stroke="var(--amber)" stroke-width="5" stroke-dasharray="10 8" />
            <text x="320" y="240" text-anchor="middle" {M} font-size="28" fill="var(--amber)">FSS</text></g>"""}],
    [("SÍMPLEX", "green", "Una frecuencia <b>activa</b> para transmitir y recibir; otra en reserva.", "T.act"),
     ("DÚPLEX · FSS", "amber", "Transmites en <b>122.1</b> y escuchas por la frecuencia de un <b>VOR</b>.", "T.fss")],
    ocultos=["#s-sim", "#s-dup"],
    steps=[("pulse", "#s-act", "T.act", "100 95"), ("pulse", "#s-res", "T.res", "246 95"), ("show", "#s-sim", "T.sim"),
           ("show", "#s-dup", "T.tx"), ("pulse", "#s-dup", "T.dup", "320 282")],
))

# 4) Panel de audio, auriculares, COM1/COM2
btn = lambda id_, x, txt, col: (f'<g id="{id_}"><rect x="{x}" y="40" width="110" height="64" rx="8" fill="{col}" fill-opacity="0.2" stroke="{col}" stroke-width="4" />'
                               f'<text x="{x + 55}" y="82" text-anchor="middle" {M} font-size="28" fill="{col}">{txt}</text></g>')
escenas.append(contenido(
    "audio", "p", "PANEL DE AUDIO", "Panel de audio",
    {"ini": "panel-0.1", "vol": "volumen-0.1", "tx": "transmisor@1-0.1", "alt": "altavoz-0.1", "auri": "auriculares@2-0.1",
     "rui": "ruido-0.1", "com": "cambiar-0.1", "atis": "atis-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <rect x="14" y="20" width="612" height="104" rx="12" fill="#11181f" stroke="var(--panel-edge)" stroke-width="3" />
          {btn("p-b1", 30, "COM1", "var(--green)")}
          {btn("p-b2", 150, "COM2", "var(--cyan)")}
          {btn("p-nav", 270, "NAV", "var(--cyan)")}
          {btn("p-spk", 390, "SPKR", "var(--ink-dim)")}
          {btn("p-phn", 510, "PHONE", "var(--amber)")}
          <g id="p-head"><path d="M60 300 V230 Q60 160 140 160 Q220 160 220 230 V300" stroke="var(--ink)" stroke-width="10" fill="none" />
            <rect x="40" y="240" width="40" height="70" rx="12" fill="var(--amber)" /><rect x="200" y="240" width="40" height="70" rx="12" fill="var(--amber)" />
            <path d="M80 296 Q130 330 170 300" stroke="var(--ink)" stroke-width="6" fill="none" /><circle cx="172" cy="298" r="10" fill="var(--amber)" /></g>
          <g id="p-atis">{lcd(290, 150, 330, 64, "COM2 · ATIS", "var(--cyan)", 32)}{lcd(290, 240, 330, 64, "COM1 · ATC", "var(--green)", 32)}</g>"""}],
    [("PANEL DE AUDIO", "cyan", "Volumen de cada receptor y <b>selección del transmisor</b>.", "T.ini"),
     ("MICRÓFONO DE BRAZO", "amber", "Pegado a los labios: el <b>ruido de cabina</b> no tapa tu voz.", "T.auri"),
     ("COM1 / COM2", "green", "Escucha el <b>ATIS</b> por una radio y habla con ATC por la otra.", "T.com")],
    ocultos=["#p-head", "#p-atis"],
    steps=[("pulse", "#p-spk", "T.alt", "445 72"), ("pulse", "#p-phn", "T.alt+0.6", "565 72"), ("show", "#p-head", "T.auri"),
           ("pulse", "#p-b1", "T.com", "85 72"), ("pulse", "#p-b2", "T.com+0.5", "205 72"), ("show", "#p-atis", "T.atis")],
))

# 5) Radiobalizas 75 MHz y GPS-COM
escenas.append(contenido(
    "balizas", "b", "MARCADORES · GPS-COM", "Balizas y GPS",
    {"ini": "radiobalizas-0.1", "mhz": "setenta-0.1", "gps": "combinan-0.1", "lim": "límite-0.1", "fre": "correcta-0.3"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <g id="b-mkr"><rect x="20" y="20" width="600" height="110" rx="12" fill="#11181f" stroke="var(--panel-edge)" stroke-width="3" />
            <circle cx="80" cy="75" r="30" fill="var(--chart-blue)" /><text x="80" y="85" text-anchor="middle" {M} font-size="28" fill="#ffffff">O</text>
            <circle cx="160" cy="75" r="30" fill="var(--amber)" /><text x="160" y="85" text-anchor="middle" {M} font-size="28" fill="#05080b">M</text>
            <circle cx="240" cy="75" r="30" fill="var(--ink)" /><text x="240" y="85" text-anchor="middle" {M} font-size="28" fill="#05080b">I</text>
            <text x="300" y="86" {M} font-size="34" fill="var(--amber)">MKR · 75 MHz</text></g>
          <g id="b-gps"><rect x="20" y="150" width="600" height="176" rx="12" fill="#05080b" stroke="var(--green)" stroke-width="3" />
            <path d="M330 150 Q300 240 360 326" stroke="var(--class-c)" stroke-width="6" fill="none" />
            <path d="M60 300 L420 190" stroke="var(--magenta)" stroke-width="5" />
            <polygon id="b-av" points="230,250 246,270 232,266 220,280" fill="#ffffff" />
            <g id="b-fre">{lcd(400, 250, 200, 60, "119.65", "var(--green)", 34)}<text x="500" y="236" text-anchor="middle" {M} font-size="28" fill="var(--green)">SUGERIDA</text></g></g>"""}],
    [("RADIOBALIZAS", "amber", "Todas en <b>75 MHz</b>: no hay selector de frecuencia.", "T.ini"),
     ("GPS-COM", "green", "Detecta el <b>límite de espacio aéreo</b> y propone la frecuencia.", "T.gps")],
    ocultos=["#b-gps", "#b-fre"],
    steps=[("pulse", "#b-mkr", "T.mhz", "320 75"), ("show", "#b-gps", "T.gps"), ("move", "#b-av", "T.lim-0.8", "{x: 110, y: -34}", 1.2),
           ("show", "#b-fre", "T.fre")],
))

# 6) Tres temas avanzados del capítulo 2 (episodio inicial de capítulo)
escenas.append(contenido(
    "avanzado", "a", "PROGRAMA COMPLETO", "3 temas avanzados",
    {"ini": "programa-0.1", "t1": "copia-0.1", "t2": "vectoreo-0.3", "t3": "lectura-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          {fila(1, 20, "var(--cyan)", "1", "Copia: C-R-A-F-T").replace('k-f1', 'a-f1')}
          {fila(2, 126, "var(--amber)", "2", "MVA y alertas MSAW").replace('k-f2', 'a-f2')}
          {fila(3, 232, "var(--green)", "3", "Radar meteorológico ATC").replace('k-f3', 'a-f3')}"""}],
    [("VUELO POR INSTRUMENTOS AVANZADOS", "amber", "Tres temas del <b>capítulo 2</b> a fondo.", "T.ini")],
    ocultos=["#a-f1", "#a-f2", "#a-f3"],
    steps=[("show", "#a-f1", "T.t1"), ("show", "#a-f2", "T.t2"), ("show", "#a-f3", "T.t3")],
))

escenas.append(cierre("24", "Radar y transpondedor",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--green)" stroke-width="4" />
        <text x="60" y="84" {M} font-size="44" fill="var(--green)">XPDR 4521</text>
        <text x="350" y="84" {M} font-size="32" fill="var(--amber)">ALT · IDENT</text>""", "radar-0.1"))

montar(EP, "23", "SISTEMA ATC", escenas)
print("EP23 escenas:", [e[0] for e in escenas])
