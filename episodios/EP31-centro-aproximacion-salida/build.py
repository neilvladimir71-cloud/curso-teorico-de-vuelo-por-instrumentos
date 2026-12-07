"""Genera las escenas del EP31 con tools/escena.py y tools/carta.py.
Ejecutar desde la raíz: python episodios/EP31-centro-aproximacion-salida/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP31-centro-aproximacion-salida"
TO = "referencias/cartas-2612/KORL-se3to.pdf"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'


def avion(id_, x, y, rot=0, col="var(--amber)", s=1.4):
    """Avión en vista lateral (morro a la derecha), centrado en x, y."""
    return (f'<g id="{id_}"><g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-26 0 L18 -4 L28 0 L18 4 Z" fill="{col}" />'
            f'<path d="M-4 0 L-12 -15 L-6 -15 L8 0 Z" fill="{col}" />'
            f'<path d="M-24 0 L-30 -11 L-25 -11 L-17 0 Z" fill="{col}" /></g></g>')


def planta(id_, x, y, rot=0, col="var(--amber)", s=1.3):
    """Avión en vista cenital (morro a la derecha con rot=0)."""
    return (f'<g id="{id_}"><g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-18 -2 L16 -2 L22 0 L16 2 L-18 2 Z" fill="{col}" />'
            f'<path d="M2 -2 L-6 -20 L-1 -20 L8 -2 Z M2 2 L-6 20 L-1 20 L8 2 Z" fill="{col}" />'
            f'<path d="M-14 -2 L-20 -9 L-16 -9 L-10 -2 Z M-14 2 L-20 9 L-16 9 L-10 2 Z" fill="{col}" /></g></g>')


def torre(x, y, col="var(--ink)", s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="-10" y="-120" width="20" height="120" fill="#2a3946" stroke="{col}" stroke-width="2" />'
            f'<path d="M-34 -150 L34 -150 L26 -120 L-26 -120 Z" fill="#11181f" stroke="{col}" stroke-width="3" />'
            f'<rect x="-28" y="-146" width="56" height="18" fill="var(--cyan)" fill-opacity="0.45" />'
            f'<rect x="-38" y="-158" width="76" height="8" fill="{col}" /></g>')


def antena(x, y, col="var(--green)"):
    return (f'<g transform="translate({x} {y})"><path d="M-12 0 L0 -44 L12 0" fill="none" stroke="{col}" stroke-width="4" />'
            f'<line x1="-7" y1="-20" x2="7" y2="-20" stroke="{col}" stroke-width="3" />'
            f'<path d="M-16 -52 A20 20 0 0 1 16 -52" fill="none" stroke="{col}" stroke-width="3" /></g>')


def arboles(x, y, n=3, col="var(--chart-green)"):
    return "".join(f'<g transform="translate({x + i * 22} {y})"><rect x="-3" y="-14" width="6" height="14" fill="var(--chart-brown)" />'
                   f'<path d="M-12 -12 L0 -44 L12 -12 Z" fill="{col}" /></g>' for i in range(n))


CIELO = ('<defs><linearGradient id="{p}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--sky-top)" />'
         '<stop offset="1" stop-color="var(--sky-low)" /></linearGradient></defs>'
         '<rect x="0" y="0" width="640" height="{h}" fill="url(#{p}-sky)" />')

escenas = []

# 0) Gancho
escenas.append(gancho(
    "31", "Centro: llegada y salida", "Sin radar terminal",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          <path d="M20 20 L620 20 L620 320 L20 320 Z" fill="var(--cyan)" fill-opacity="0.07" stroke="var(--cyan)" stroke-width="3" stroke-dasharray="14 8" />
          <text x="40" y="60" {M} font-size="30" fill="var(--cyan)">CENTER</text>
          <rect x="400" y="240" width="140" height="10" fill="#3b4652" />
          <text x="400" y="290" {M} font-size="28" fill="var(--ink)">SIN TRACON</text>
          {antena(110, 280)}
          <path d="M130 220 Q300 120 440 220" fill="none" stroke="var(--green)" stroke-width="3" stroke-dasharray="8 6" />
          {avion("g-av", 470, 200, -14)}""",
    "Cap. 2 · Center Approach/Departure · págs. 2-7 y 2-10",
    {"ep": "episodio-0.05", "sub": "centro-0.1", "pun": "terminal-0.1"},
    steps=[("pulse", "#g-av", "T.pun", "470 200")],
    cap=2,
))

# 1) Hablas directamente con el Centro: con torre / sin torre
escenas.append(contenido(
    "directo", "d", "CENTER APPROACH / DEPARTURE", "Con el Centro",
    {"ini": "mayoría-0.1", "cen": "centro-0.1", "tor": "sales-0.1", "sin": "operando-0.9", "ent": "entrar-0.1",
     "hou": "houston-0.1", "fre": "punto-0.4"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          <g id="d-m"><rect x="10" y="10" width="620" height="320" fill="var(--cyan)" fill-opacity="0.06" stroke="var(--cyan)" stroke-width="3" stroke-dasharray="14 8" />
            <text x="30" y="50" {M} font-size="30" fill="var(--cyan)">CENTER</text>
            <circle cx="150" cy="210" r="90" fill="var(--magenta)" fill-opacity="0.15" stroke="var(--magenta)" stroke-width="3" />
            <text x="96" y="216" {M} font-size="28" fill="var(--magenta)">TRACON</text>
            {''.join(f'<g><rect x="{x - 26}" y="{y - 5}" width="52" height="10" fill="var(--amber)" /></g>' for x, y in ((360, 110), (450, 230), (560, 140), (400, 290)))}
            <text x="330" y="80" {M} font-size="28" fill="var(--amber)">AEROPUERTOS IAP</text>
            <path id="d-lk" d="M450 230 L600 60" stroke="var(--green)" stroke-width="3" stroke-dasharray="8 6" /></g>
          <g id="d-t"><rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
            {torre(120, 300)}
            <path d="M190 160 L420 160" stroke="var(--green)" stroke-width="4" />
            <path d="M420 148 L440 160 L420 172 Z" fill="var(--green)" />
            <text x="200" y="140" {M} font-size="28" fill="var(--green)">“CONTACT CENTER”</text>
            {antena(520, 220, "var(--cyan)")}<text x="470" y="270" {M} font-size="28" fill="var(--cyan)">CENTER</text></g>
          <g id="d-s"><rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
            <rect x="30" y="50" width="580" height="220" rx="6" fill="var(--chart-paper)" stroke="var(--chart-frame)" stroke-width="3" />
            <text x="54" y="110" {M} font-size="30" fill="var(--chart-ink)">UPON ENTERING</text>
            <text x="54" y="150" {M} font-size="30" fill="var(--chart-ink)">CONTROLLED AIRSPACE,</text>
            <text x="54" y="190" {M} font-size="30" fill="var(--chart-ink)">CONTACT HOUSTON CENTER</text>
            <text id="d-f" x="54" y="236" {M} font-size="34" fill="var(--chart-blue)">ON 126.5</text></g>"""}],
    [("SIN RADAR TERMINAL", "cyan", "La mayoría de los aeropuertos con IAP: hablas con el <b>Center</b>.", "T.ini"),
     ("CON TORRE", "green", "La torre te dice <b>cómo contactar</b> al Center.", "T.tor"),
     ("SIN TORRE OPERANDO", "amber", "Lo trae tu <b>autorización</b>.", "T.sin")],
    ocultos=["#d-lk", "#d-t", "#d-s"],
    steps=[("show", "#d-lk", "T.cen"), ("show", "#d-t", "T.tor"), ("hide", "#d-m", "T.tor+0.4"), ("show", "#d-s", "T.sin"), ("hide", "#d-t", "T.sin+0.4"),
           ("pulse", "#d-f", "T.fre", "130 226")],
))

# 2) Terreno: tuyo hasta la MVA, "radar contact" no cambia nada
escenas.append(contenido(
    "terreno", "t", "RESPONSABILIDAD", "El terreno es tuyo",
    {"ini": "responsable-0.1", "ter": "terreno-0.1", "mva": "eme-0.1", "rad": "contacto-0.1", "qui": "quita-0.1"},
    [{"kind": "panel", "svg": f"""          {CIELO.format(p="t", h=340)}
          <g id="t-pil"><rect x="0" y="120" width="640" height="220" fill="var(--amber)" fill-opacity="0.16" />
            <text x="440" y="180" {M} font-size="30" fill="var(--amber)">PILOTO</text></g>
          <path d="M0 340 L0 300 L180 300 L260 210 L330 290 L420 190 L500 280 L640 260 L640 340 Z" fill="var(--earth)" />
          <rect x="20" y="294" width="140" height="8" fill="#3b4652" />
          <g id="t-mva"><line x1="0" y1="120" x2="640" y2="120" stroke="var(--cyan)" stroke-width="4" stroke-dasharray="14 8" />
            <text x="520" y="108" {M} font-size="30" fill="var(--cyan)">MVA</text></g>
          <path d="M150 296 L370 150" stroke="var(--amber)" stroke-width="3" stroke-dasharray="8 6" />
          {avion("t-av", 300, 197, -34)}
          <g id="t-rc"><rect x="30" y="20" width="300" height="56" rx="12" fill="#ffffff" />
            <text x="48" y="58" {M} font-size="28" fill="var(--chart-ink)">“RADAR CONTACT”</text></g>
          <g id="t-x"><text x="350" y="62" {M} font-size="30" fill="var(--red)">≠ ATC</text></g>"""}],
    [("HASTA LA MVA", "amber", "Separarte del <b>terreno</b> es responsabilidad <b>tuya</b>.", "T.ini"),
     ("“RADAR CONTACT”", "red", "<b>No</b> te quita esa responsabilidad.", "T.rad")],
    ocultos=["#t-pil", "#t-mva", "#t-rc", "#t-x"],
    steps=[("show", "#t-pil", "T.ter"), ("show", "#t-mva", "T.mva"), ("pulse", "#t-mva", "T.mva+0.3", "320 120"),
           ("show", "#t-rc", "T.rad"), ("show", "#t-x", "T.qui"), ("pulse", "#t-pil", "T.qui+0.3", "320 230")],
))

# 3) Gradiente y obstáculos — carta original Takeoff Minimums SE-3 (Inverness, FL) — ACTUALIZACIÓN
TOP = Pagina(EP, "se3to-inf", TO, 14)
PERFIL = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          {CIELO.format(p="g", h=420)}
          <rect x="0" y="370" width="640" height="50" fill="var(--earth)" />
          <rect x="20" y="364" width="150" height="8" fill="#3b4652" />
          <text x="30" y="406" {M} font-size="28" fill="#ffffff">DER</text>
          <g id="g-std"><path d="M170 366 L620 276" stroke="var(--cyan)" stroke-width="4" stroke-dasharray="12 8" />
            <text x="420" y="300" {M} font-size="28" fill="var(--cyan)">200 ft/NM</text></g>
          <g id="g-obs">{arboles(330, 370, 4)}</g>
          <g id="g-emp"><path d="M170 366 L560 120" stroke="var(--amber)" stroke-width="5" />
            <text x="250" y="190" {M} font-size="28" fill="var(--amber)">&gt; 200 ft/NM</text></g>
        </svg>"""
escenas.append(carta(
    "gradiente", "g", "TAKEOFF MINIMUMS · SE-3", "¿Cuánto subir?",
    {"ini": "obstáculos@1-0.1", "emp": "empinado-0.1", "dos": "doscientos-0.1", "avi": "avisa-0.1", "rev": "revisar-0.1",
     "arb": "árboles-0.1", "hoy": "hoy-0.1", "not": "notas-0.1", "dud": "dudas-0.1", "gra": "gradiente-0.1"},
    [Toma("0", TOP),
     Toma("T.hoy", TOP, (14, 38, 215, 124),
          marcas=[("T.not", (29, 90, 118, 100)), ("T.not+0.4", (31, 111, 207, 122), "red"),
                  ("T.gra", (129, 82, 185, 93), "cyan")])],
    notas=[("T.ini", "cyan", "200 ft/NM", "Gradiente de ascenso <b>estándar</b>."),
           ("T.emp", "amber", "MÁS EMPINADO", "Si los obstáculos lo exigen, el <b>controlador te avisa</b>."),
           ("T.rev", "red", "ÁRBOLES Y CABLES", "Revisarlos <b>te toca a ti</b>."),
           ("T.hoy", "amber", "ACTUALIZACIÓN", "Manual: A/FD. Hoy: <b>Takeoff Obstacle Notes</b> del d-TPP."),
           ("T.dud", "cyan", "INVERNESS (INF) · RWY 1", "Exige <b>420 ft/NM</b> hasta 500 ft. Si dudas, <b>pregunta</b>.")],
    fuente="INF · Takeoff Mins SE-3 · d-TPP 2612",
    paneles=[("g-capa", PERFIL, None, "T.rev")],
    extra_js=[
        'tl.fromTo(["#g-std", "#g-obs", "#g-emp"], { opacity: 0 }, { opacity: 0, duration: 0.01 }, 0);',
        'tl.to("#g-obs", { opacity: 1, duration: 0.35 }, T.ini);',
        'tl.to("#g-emp", { opacity: 1, duration: 0.35 }, T.emp);',
        'tl.to("#g-std", { opacity: 1, duration: 0.35 }, T.dos);',
        'tl.fromTo("#g-fuente", { opacity: 0 }, { opacity: 1, duration: 0.3 }, T.rev + 0.4);',
    ],
))

# 4) "When able, proceed direct Astoria VOR"
escenas.append(contenido(
    "cuando", "w", "“WHEN ABLE”", "Cuando pueda",
    {"ini": "común-0.1", "pro": "proceda-0.1", "ast": "astoria-0.1", "sig": "significa-0.1", "nav": "navegar-0.1",
     "equ": "equipos-0.1", "sen": "señal-0.1", "vis": "visual-0.1", "ter": "terreno-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          <g id="w-tx"><rect x="20" y="16" width="600" height="56" rx="8" fill="var(--chart-paper)" />
            <text x="36" y="54" {M} font-size="28" fill="var(--chart-ink)">WHEN ABLE, PROCEED DIRECT AST</text></g>
          <g id="w-vor"><path d="M520 140 l14 -24 h28 l14 24 l-14 24 h-28 Z" transform="translate(-28 0)" fill="none" stroke="var(--chart-blue)" stroke-width="4" />
            <circle cx="520" cy="140" r="4" fill="var(--chart-blue)" />
            <text x="480" y="200" {M} font-size="28" fill="var(--class-d)">AST VOR</text></g>
          <path id="w-dir" d="M120 260 L520 140" stroke="var(--magenta)" stroke-width="4" stroke-dasharray="12 8" />
          {planta("w-av", 120, 260, -17)}
          <g id="w-ok"><rect x="20" y="276" width="270" height="50" rx="8" fill="var(--green)" fill-opacity="0.15" stroke="var(--green)" stroke-width="3" />
            <text x="34" y="311" {M} font-size="28" fill="var(--green)">NAV ✓  SEÑAL ✓</text></g>
          <g id="w-vfr"><path d="M300 340 L360 270 L420 340 Z M380 340 L450 250 L520 340 Z" fill="var(--earth)" />
            <text x="340" y="236" {M} font-size="28" fill="var(--amber)">VFR: TERRENO</text></g>"""}],
    [("“WHEN ABLE”", "cyan", "“Cuando pueda, proceda directo al <b>VOR de Astoria</b>”.", "T.ini"),
     ("CUANDO PUEDAS NAVEGAR", "green", "Con tus <b>equipos</b> y una <b>señal utilizable</b>.", "T.sig"),
     ("VUELO VISUAL", "amber", "El <b>terreno</b> sigue siendo <b>tu responsabilidad</b>.", "T.vis")],
    ocultos=["#w-dir", "#w-ok", "#w-vfr"],
    steps=[("pulse", "#w-vor", "T.ast", "520 140"), ("show", "#w-ok", "T.equ"), ("show", "#w-dir", "T.sen+0.4"),
           ("move", "#w-av", "T.sen+0.6", "{x: 300, y: -90}", 3.0), ("show", "#w-vfr", "T.vis")],
))

# 5) Viraje seguro a 2 NM / 400 ft y la responsabilidad que pasa al ATC
escenas.append(contenido(
    "viraje", "v", "TERRENO Y OBSTÁCULOS", "¿Quién responde?",
    {"ini": "gradiente-0.1", "dos": "dos-0.1", "cua": "cuatrocientos-0.1", "vir": "virar-0.1", "cen": "centro-0.1",
     "rum": "rumbo-0.1", "dir": "directa-0.1", "dcp": "directo-0.1", "res": "responsable-0.1"},
    [{"kind": "panel", "svg": f"""          {CIELO.format(p="v", h=340)}
          <g id="v-p"><rect x="0" y="300" width="640" height="40" fill="var(--earth)" />
            <rect x="20" y="294" width="120" height="8" fill="#3b4652" />
            <text x="40" y="332" {M} font-size="28" fill="#ffffff">DER</text>
            <path d="M140 296 L520 136" stroke="var(--cyan)" stroke-width="4" />
            <g id="v-2"><line x1="140" y1="316" x2="520" y2="316" stroke="var(--amber)" stroke-width="3" />
              <text x="300" y="290" {M} font-size="30" fill="var(--amber)">2 NM</text></g>
            <g id="v-4"><line x1="540" y1="136" x2="540" y2="300" stroke="var(--amber)" stroke-width="3" />
              <text x="460" y="110" {M} font-size="30" fill="var(--amber)">400 ft AGL</text></g>
            <g id="v-t"><path d="M520 136 Q600 110 600 50" fill="none" stroke="var(--green)" stroke-width="5" />
              <text x="380" y="50" {M} font-size="28" fill="var(--green)">VIRAJE</text></g>
            {avion("v-av", 520, 136, -23)}</g>
          <g id="v-r"><rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
            <g id="v-k1"><rect x="30" y="40" width="250" height="56" rx="10" fill="var(--cyan)" fill-opacity="0.15" stroke="var(--cyan)" stroke-width="3" />
              <text x="50" y="78" {M} font-size="28" fill="var(--cyan)">RUMBO</text></g>
            <g id="v-k2"><rect x="30" y="120" width="250" height="56" rx="10" fill="var(--cyan)" fill-opacity="0.15" stroke="var(--cyan)" stroke-width="3" />
              <text x="50" y="158" {M} font-size="28" fill="var(--cyan)">RUTA DIRECTA</text></g>
            <g id="v-k3"><rect x="30" y="200" width="250" height="90" rx="10" fill="var(--cyan)" fill-opacity="0.15" stroke="var(--cyan)" stroke-width="3" />
              <text x="50" y="238" {M} font-size="28" fill="var(--cyan)">DIRECTO</text>
              <text x="50" y="274" {M} font-size="28" fill="var(--cyan)">WHEN ABLE</text></g>
            <g id="v-atc"><path d="M300 170 L380 170" stroke="var(--green)" stroke-width="5" /><path d="M380 156 L404 170 L380 184 Z" fill="var(--green)" />
              <rect x="420" y="110" width="200" height="120" rx="12" fill="var(--green)" fill-opacity="0.15" stroke="var(--green)" stroke-width="3" />
              <text x="520" y="160" text-anchor="middle" {M} font-size="30" fill="var(--green)">ATC</text>
              <text x="520" y="200" text-anchor="middle" {M} font-size="28" fill="var(--ink)">TERRENO</text></g></g>"""}],
    [("200 ft/NM × 2 NM", "amber", "= <b>400 ft AGL</b> antes de virar con seguridad.", "T.dos"),
     ("RUMBO · DIRECTO", "green", "El controlador pasa a ser <b>responsable del terreno</b>.", "T.rum")],
    ocultos=["#v-2", "#v-4", "#v-t", "#v-r", "#v-k1", "#v-k2", "#v-k3", "#v-atc"],
    steps=[("show", "#v-2", "T.dos"), ("show", "#v-4", "T.cua"), ("show", "#v-t", "T.vir"),
           ("show", "#v-r", "T.cen-0.3"), ("show", "#v-k1", "T.rum"), ("show", "#v-k2", "T.dir"), ("show", "#v-k3", "T.dcp"),
           ("show", "#v-atc", "T.res"), ("pulse", "#v-atc", "T.res+0.4", "520 170")],
))

# 6) "Leaving (altitude), fly (heading)": sigue en la cabina
escenas.append(contenido(
    "dejando", "j", "“LEAVING… FLY…”", "Sigue en la cabina",
    {"ini": "dejando-0.1", "vue": "vuele-0.1", "cab": "cabina-0.1", "min": "mínima-0.1", "no": "darte-0.1",
     "sal": "salvo-0.1", "vis": "visuales-0.1"},
    [{"kind": "panel", "svg": f"""          {CIELO.format(p="j", h=340)}
          <g id="j-tx"><rect x="20" y="16" width="600" height="56" rx="8" fill="var(--chart-paper)" />
            <text x="36" y="54" {M} font-size="28" fill="var(--chart-ink)">LEAVING (ALT), FLY (HDG)</text></g>
          <g id="j-cab"><rect x="0" y="150" width="640" height="190" fill="var(--amber)" fill-opacity="0.18" />
            <text x="420" y="250" {M} font-size="30" fill="#ffffff">CABINA</text></g>
          <path d="M0 340 L0 300 L200 300 L300 230 L380 300 L640 290 L640 340 Z" fill="var(--earth)" />
          <g id="j-min"><line x1="0" y1="150" x2="640" y2="150" stroke="var(--cyan)" stroke-width="4" stroke-dasharray="14 8" />
            <text x="20" y="138" {M} font-size="28" fill="var(--cyan)">ALT. MÍNIMA IFR</text></g>
          {avion("j-av", 150, 230, -30)}
          <g id="j-no"><rect x="380" y="86" width="240" height="52" rx="8" fill="var(--red)" fill-opacity="0.85" />
            <text x="500" y="122" text-anchor="middle" {M} font-size="28" fill="#ffffff">SIN IFR DEBAJO</text></g>
          <g id="j-vmc"><rect x="380" y="86" width="240" height="52" rx="8" fill="var(--green)" fill-opacity="0.85" />
            <text x="500" y="122" text-anchor="middle" {M} font-size="28" fill="#05080b">SALVO VMC</text></g>"""}],
    [("“LEAVING… FLY…”", "amber", "La responsabilidad sigue <b>en la cabina</b> hasta la altitud mínima IFR.", "T.ini"),
     ("SIN AUTORIZACIÓN IFR DEBAJO", "red", "Salvo que puedas <b>ascender en condiciones visuales</b>.", "T.no")],
    ocultos=["#j-cab", "#j-min", "#j-no", "#j-vmc"],
    steps=[("show", "#j-cab", "T.cab"), ("show", "#j-min", "T.min"), ("show", "#j-no", "T.no"),
           ("hide", "#j-no", "T.sal"), ("show", "#j-vmc", "T.sal"),
           ("move", "#j-av", "T.ini", "{x: 120, y: -70}", 6.0)],
))

# 7) Pantalla del Centro: 1 NM ≈ 1/28 in, alcance ≤ 125 NM
escenas.append(contenido(
    "pantalla", "p", "PANTALLA DEL CENTRO", "Pocos vectores",
    {"ini": "milla-0.1", "vei": "veintiochoavo-0.1", "vec": "vectores@1-0.1", "alc": "alcance-0.1", "cie": "ciento-0.1",
     "lej": "lejos-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#05080b" />
          <circle cx="200" cy="170" r="150" fill="#071a12" stroke="var(--green)" stroke-opacity="0.55" stroke-width="3" />
          <circle cx="200" cy="170" r="100" fill="none" stroke="var(--green)" stroke-opacity="0.25" stroke-width="2" />
          <circle cx="200" cy="170" r="50" fill="none" stroke="var(--green)" stroke-opacity="0.25" stroke-width="2" />
          {antena(200, 190)}
          <g id="p-esc"><line x1="346" y1="60" x2="350" y2="60" stroke="var(--amber)" stroke-width="10" />
            <text x="362" y="70" {M} font-size="28" fill="var(--amber)">1 NM ≈ 1/28 in</text></g>
          <g id="p-125"><circle cx="200" cy="170" r="150" fill="none" stroke="var(--cyan)" stroke-width="5" />
            <text x="380" y="150" {M} font-size="28" fill="var(--cyan)">≤ 125 NM</text></g>
          <g id="p-far"><rect x="312" y="66" width="30" height="8" fill="var(--amber)" />
            {planta("p-av", 300, 110, -60, "var(--magenta)", 1.0)}
            <text x="380" y="240" {M} font-size="28" fill="var(--red)">LEJOS:</text>
            <text x="380" y="276" {M} font-size="28" fill="var(--red)">POCOS VECTORES</text></g>"""}],
    [("1 NM ≈ 1/28 in", "amber", "Así de pequeña se ve una milla en la <b>pantalla del Centro</b>.", "T.ini"),
     ("ALCANCE ≤ 125 NM", "cyan", "Para dar <b>vectores al final</b>.", "T.alc"),
     ("LEJOS DE LA ANTENA", "red", "Espera <b>pocos vectores</b>.", "T.lej")],
    ocultos=["#p-esc", "#p-125", "#p-far"],
    steps=[("show", "#p-esc", "T.vei"), ("pulse", "#p-esc", "T.vei+0.3", "348 60"),
           ("show", "#p-125", "T.cie"), ("show", "#p-far", "T.lej")],
))

# 8) Repaso
escenas.append(contenido(
    "repaso", "r", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "mva": "eme-0.1", "rad": "contacto-0.1"},
    [{"kind": "panel", "svg": f"""          {CIELO.format(p="r", h=340)}
          <rect x="0" y="130" width="640" height="210" fill="var(--amber)" fill-opacity="0.18" />
          <line x1="0" y1="130" x2="640" y2="130" stroke="var(--cyan)" stroke-width="4" stroke-dasharray="14 8" />
          <text x="520" y="118" {M} font-size="30" fill="var(--cyan)">MVA</text>
          <path d="M0 340 L0 300 L200 300 L300 220 L400 300 L640 290 L640 340 Z" fill="var(--earth)" />
          <text x="400" y="200" {M} font-size="30" fill="var(--amber)">TUYO</text>
          {avion("r-av", 180, 220, -30)}"""}],
    [("HASTA LA MVA", "amber", "El terreno es <b>tuyo</b>: “radar contact” no lo cambia.", "T.ini")],
    steps=[("pulse", "#r-av", "T.rad", "180 220")],
))

escenas.append(cierre("32", "Lluvia en el radar de ATC",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--cyan)" stroke-width="4" />
        <ellipse cx="110" cy="70" rx="70" ry="40" fill="var(--green)" fill-opacity="0.5" />
        <ellipse cx="116" cy="70" rx="40" ry="22" fill="var(--amber)" fill-opacity="0.8" />
        <ellipse cx="120" cy="70" rx="16" ry="10" fill="var(--red)" />
        <text x="220" y="62" {M} font-size="30" fill="var(--cyan)">LIGHT · MODERATE</text>
        <text x="220" y="108" {M} font-size="30" fill="var(--red)">HEAVY · EXTREME</text>""", "lluvia-0.1"))

montar(EP, "31", "CENTRO APP/DEP", escenas)
print("EP31 escenas:", [e[0] for e in escenas])
