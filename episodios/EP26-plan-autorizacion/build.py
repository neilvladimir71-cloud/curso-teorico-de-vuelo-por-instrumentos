"""Genera las escenas del EP26 con tools/escena.py y tools/carta.py. Ejecutar desde la raíz: python episodios/EP26-plan-autorizacion/build.py"""
import sys
sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP26-plan-autorizacion"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'
F = 'font-family="Inter, sans-serif" font-weight="700"'

escenas = []

# 0) Gancho
escenas.append(gancho(
    "26", "Plan de vuelo", "Fichas · Hora límite · Torre",
    f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <rect x="30" y="40" width="200" height="130" rx="10" fill="var(--chart-paper)" stroke="var(--amber)" stroke-width="4" />
          <text x="130" y="96" text-anchor="middle" {M} font-size="30" fill="var(--chart-ink)">IFR</text>
          <text x="130" y="140" text-anchor="middle" {M} font-size="28" fill="var(--chart-ink)">PLAN</text>
          <path id="g-fl" d="M240 105 H400" stroke="var(--cyan)" stroke-width="6" />
          <polygon points="400,90 430,105 400,120" fill="var(--cyan)" />
          <rect x="440" y="40" width="170" height="130" rx="10" fill="#05080b" stroke="var(--green)" stroke-width="4" />
          <text x="525" y="116" text-anchor="middle" {M} font-size="30" fill="var(--green)">ATC</text>
          <rect x="30" y="220" width="580" height="80" rx="8" fill="#05080b" stroke="var(--panel-edge)" stroke-width="3" />
          <text x="50" y="272" {M} font-size="34" fill="var(--green)">N123 · CLEARED TO KSAC</text>""",
    "Cap. 2 · FSS · ATC Towers · pág. 2-5",
    {"pla": "plan-0.1", "ep": "episodio-0.05", "sub": "autorización-0.1"},
    steps=[("pulse", "#g-fl", "T.pla", "320 105")],
    cap=2,
))

# 1) Fichas de progreso: flujo + Fig. 2-6 original
MAN = Pagina(EP, "fig2-6", "../curso-vuelo-instrumentos.pdf", 55)
c = MAN.caja
nodo = lambda i, x, y, col, t: (f'<g id="h-n{i}"><rect x="{x}" y="{y}" width="190" height="70" rx="12" fill="{col}" fill-opacity="0.18" stroke="{col}" stroke-width="4" />'
                                f'<text x="{x + 95}" y="{y + 45}" text-anchor="middle" {M} font-size="28" fill="{col}">{t}</text></g>')
flujo = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#0b1218" />
          {nodo(0, 225, 20, "var(--amber)", "FSS")}
          <path d="M320 90 V130" stroke="var(--ink-dim)" stroke-width="4" />
          {nodo(5, 225, 130, "var(--magenta)", "ARTCC · PC")}
          <g id="h-l1"><path d="M320 200 L110 290" stroke="var(--green)" stroke-width="4" />{nodo(1, 20, 290, "var(--green)", "TORRE")}</g>
          <g id="h-l2"><path d="M320 200 V290" stroke="var(--cyan)" stroke-width="4" />{nodo(2, 225, 290, "var(--cyan)", "SALIDA")}</g>
          <g id="h-l3"><path d="M320 200 L530 290" stroke="var(--magenta)" stroke-width="4" />{nodo(3, 430, 290, "var(--magenta)", "CENTRO")}</g>
          <text x="320" y="400" text-anchor="middle" {M} font-size="28" fill="var(--amber)">FICHAS · 30 MIN ANTES</text>
        </svg>"""
escenas.append(carta(
    "fichas", "h", "FICHAS DE PROGRESO", "Las fichas",
    {"ini": "especialista-0.1", "pc": "computador@1-0.1", "twr": "torre-0.1", "rad": "radar-0.1", "cen": "controlador-0.1",
     "lle": "llegan-0.1", "t30": "treinta@1-0.1", "ruta": "ruta@2-0.1", "t30b": "treinta@2-0.1"},
    [Toma("0", MAN, (60, 570, 550, 712)),
     Toma("T.lle+0.3", MAN, (60, 576, 550, 692), marcas=[("T.lle+0.8", MAN.une(c("Call sign"), c("Northwest 196"), (66, 634, 113, 654)), "cyan"),
                                                          ("T.lle+1.6", MAN.une(c("Departure point"), c("San Diego"), (304, 627, 330, 642)), "green"),
                                                          ("T.t30", MAN.une(c("Altitude", 1), c("37,000"), (232, 633, 258, 653))),
                                                          ("T.ruta", MAN.une(c("Destination", 1), c("Minneapolis"), (304, 662, 331, 677)), "magenta")],
          directo=True)],
    [("T.ini", "amber", "PLAN → CENTRO", "El especialista lo envía al <b>computador del ARTCC</b>."),
     ("T.lle", "cyan", "FIG. 2-6 · FLIGHT STRIP", "Llega <b>≈30 min</b> antes de la hora propuesta de salida."),
     ("T.ruta", "magenta", "EN RUTA", "<b>30 min</b> antes de entrar en el espacio de cada dependencia.")],
    fuente="FAA-H-8083-15B · Fig. 2-6",
    paneles=[("h-flujo", flujo, None, "T.lle-0.2")],
    extra_js=['tl.fromTo(["#h-l1", "#h-l2", "#h-l3", "#h-n5"], { opacity: 0 }, { opacity: 0, duration: 0.01 }, 0);',
              'tl.to("#h-n5", { opacity: 1, duration: 0.3 }, T.pc);',
              'tl.to("#h-l1", { opacity: 1, duration: 0.3 }, T.twr);',
              'tl.to("#h-l2", { opacity: 1, duration: 0.3 }, T.rad);',
              'tl.to("#h-l3", { opacity: 1, duration: 0.3 }, T.cen);'],
))

# 2) Caducidad del plan
escenas.append(contenido(
    "caduca", "d", "PLAN NO ACTIVADO", "Caduca en 2 h",
    {"ini": "activas-0.1", "dos": "horas@1-0.1", "ret": "retraso-0.1", "avi": "avisa-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <line x1="40" y1="170" x2="600" y2="170" stroke="var(--ink-dim)" stroke-width="4" />
          <g id="d-etd"><line x1="100" y1="140" x2="100" y2="200" stroke="var(--cyan)" stroke-width="6" />
            <text x="100" y="120" text-anchor="middle" {M} font-size="30" fill="var(--cyan)">ETD</text></g>
          <g id="d-2h"><rect x="100" y="150" width="400" height="40" fill="var(--amber)" fill-opacity="0.3" />
            <text x="300" y="235" text-anchor="middle" {M} font-size="34" fill="var(--amber)">+2 h</text>
            <line x1="500" y1="130" x2="500" y2="210" stroke="var(--red)" stroke-width="6" />
            <text x="500" y="110" text-anchor="middle" {M} font-size="30" fill="var(--red)">CADUCA</text></g>
          <g id="d-avi"><rect x="120" y="262" width="400" height="56" rx="10" fill="var(--green)" fill-opacity="0.18" stroke="var(--green)" stroke-width="3" />
            <text x="320" y="300" text-anchor="middle" {M} font-size="28" fill="var(--green)">NUEVA HORA → ATC</text></g>"""}],
    [("TIME OUT", "amber", "Sin activar, el plan caduca <b>2 h</b> después de la hora propuesta.", "T.ini"),
     ("RETRASO ≥ 2 h", "green", "Avisa al control de tu <b>nueva hora</b> de salida.", "T.ret")],
    ocultos=["#d-2h", "#d-avi"],
    steps=[("show", "#d-2h", "T.dos"), ("show", "#d-avi", "T.avi")],
))

# 3) Clase G: hora límite y hora de liberación
escenas.append(contenido(
    "claseg", "g", "SALIDA EN CLASE G", "Void y release",
    {"ini": "clase-0.1", "fss": "servicio-0.1", "lim": "límite@1-0.1", "air": "aire-0.1", "lib": "liberación@1-0.1", "ant": "antes@2-0.1",
     "ej": "diez@1-0.1", "des": "despegas-0.1", "val": "vale-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <line x1="30" y1="200" x2="610" y2="200" stroke="var(--ink-dim)" stroke-width="4" />
          <g id="g-rel"><line x1="150" y1="160" x2="150" y2="240" stroke="var(--green)" stroke-width="6" />
            <text x="150" y="146" text-anchor="middle" {M} font-size="28" fill="var(--green)">RELEASE</text></g>
          <g id="g-void"><line x1="470" y1="160" x2="470" y2="240" stroke="var(--red)" stroke-width="6" />
            <text x="470" y="146" text-anchor="middle" {M} font-size="28" fill="var(--red)">VOID 10:10</text>
            <rect x="160" y="190" width="300" height="20" fill="var(--green)" fill-opacity="0.35" />
            <text x="310" y="276" text-anchor="middle" {M} font-size="28" fill="var(--green)">EN EL AIRE ANTES</text></g>
          <g id="g-x"><text x="470" y="80" text-anchor="middle" {M} font-size="36" fill="var(--red)">10:10 ✗</text>
            <polygon points="470,96 486,124 470,116 454,124" fill="var(--red)" /></g>"""}],
    [("CLASE G · FSS", "amber", "Autorización IFR de la <b>FSS</b> por radio o teléfono.", "T.ini"),
     ("VOID TIME", "red", "Hora límite: debes estar <b>en el aire antes</b>.", "T.lim"),
     ("RELEASE TIME", "green", "Hora de liberación: <b>no despegues antes</b>.", "T.lib"),
     ("EJEMPLO", "red", "Void 10:10 y despegas a las 10:10: <b>ya no vale</b>.", "T.ej")],
    ocultos=["#g-rel", "#g-void", "#g-x"],
    steps=[("show", "#g-void", "T.lim"), ("show", "#g-rel", "T.lib"), ("show", "#g-x", "T.des"), ("pulse", "#g-x", "T.val", "470 80")],
))

# 4) ACTUALIZACIÓN AIM 5-2-7: aviso en 30 min
escenas.append(contenido(
    "limite", "l", "AIM 5-2-7", "Avisa a tiempo",
    {"ini": "actualización-0.1", "avi": "avisa-0.1", "tre": "treinta-0.1", "sar": "búsqueda-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <line x1="30" y1="170" x2="610" y2="170" stroke="var(--ink-dim)" stroke-width="4" />
          <line x1="120" y1="130" x2="120" y2="210" stroke="var(--red)" stroke-width="6" />
          <text x="120" y="116" text-anchor="middle" {M} font-size="28" fill="var(--red)">VOID</text>
          <g id="l-win"><rect x="120" y="150" width="360" height="40" fill="var(--amber)" fill-opacity="0.35" />
            <text x="300" y="236" text-anchor="middle" {M} font-size="34" fill="var(--amber)">≤ 30 MIN → ATC</text></g>
          <g id="l-sar"><rect x="490" y="120" width="130" height="100" rx="10" fill="var(--red)" fill-opacity="0.2" stroke="var(--red)" stroke-width="4" />
            <text x="555" y="180" text-anchor="middle" {M} font-size="34" fill="var(--red)">SAR</text></g>"""}],
    [("ACTUALIZACIÓN", "red", "AIM: si no despegas antes del void time, <b>avisa al ATC</b>.", "T.ini"),
     ("MÁXIMO 30 MIN", "amber", "Si no, te consideran <b>atrasado</b> y empieza la búsqueda.", "T.tre")],
    ocultos=["#l-win", "#l-sar"],
    steps=[("show", "#l-win", "T.tre"), ("show", "#l-sar", "T.sar")],
))

# 5) Torre: entrega de autorizaciones, tierra, rodaje
pos = lambda i, y, col, t: (f'<g id="t-p{i}"><rect x="300" y="{y}" width="320" height="56" rx="10" fill="{col}" fill-opacity="0.18" stroke="{col}" stroke-width="3" />'
                            f'<text x="316" y="{y + 38}" {M} font-size="28" fill="{col}">{t}</text></g>')
escenas.append(contenido(
    "torre", "t", "TORRE DE CONTROL", "En la torre",
    {"ini": "torre-0.1", "ent": "entrega-0.1", "cs": "supplement-0.3", "car": "carta-0.1", "tie": "tierra-0.1",
     "con": "congestionados-0.1", "diez": "diez-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <polygon points="80,40 240,40 220,110 100,110" fill="var(--cyan)" fill-opacity="0.25" stroke="var(--cyan)" stroke-width="4" />
          <rect x="130" y="110" width="60" height="200" fill="var(--panel-edge)" />
          <rect x="60" y="300" width="200" height="20" fill="var(--ink-dim)" />
          {pos(1, 20, "var(--amber)", "CLEARANCE DEL.")}
          {pos(2, 90, "var(--green)", "GROUND")}
          {pos(3, 160, "var(--cyan)", "PRE-TAXI")}
          <g id="t-10"><rect x="300" y="236" width="320" height="80" rx="12" fill="#05080b" stroke="var(--amber)" stroke-width="4" />
            <text x="460" y="288" text-anchor="middle" {M} font-size="34" fill="var(--amber)">≤ 10 MIN</text></g>"""}],
    [("ENTREGA DE AUTORIZACIONES", "amber", "Frecuencia en el <b>Chart Supplement</b> y en la carta de aproximación.", "T.ent"),
     ("SIN ESA POSICIÓN", "green", "La función la cumple el <b>controlador de tierra</b>.", "T.tie"),
     ("RODAJE", "cyan", "Pídelo <b>no más de 10 min</b> antes de la hora prevista.", "T.diez-0.8")],
    ocultos=["#t-p1", "#t-p2", "#t-p3", "#t-10"],
    steps=[("show", "#t-p1", "T.ent"), ("show", "#t-p2", "T.tie"), ("show", "#t-p3", "T.con"), ("show", "#t-10", "T.diez")],
))

escenas.append(cierre("27", "El método C-R-A-F-T",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--chart-paper)" stroke="var(--amber)" stroke-width="4" />
        <text x="320" y="86" text-anchor="middle" {M} font-size="56" fill="var(--chart-ink)">C · R · A · F · T</text>""", "copiar-0.1"))

montar(EP, "26", "PLAN IFR", escenas)
print("EP26 escenas:", [e[0] for e in escenas])
