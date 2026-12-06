"""Genera las escenas del EP25 con tools/escena.py y tools/carta.py. Ejecutar desde la raíz: python episodios/EP25-comunicacion-fss/build.py"""
import sys
sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP25-comunicacion-fss"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'
F = 'font-family="Inter, sans-serif" font-weight="700"'

escenas = []

# 0) Gancho
escenas.append(gancho(
    "25", "Comunicación ATC", "Fonética · FSS",
    f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <rect x="30" y="40" width="270" height="110" rx="12" fill="#05080b" stroke="var(--red)" stroke-width="4" />
          <text x="165" y="115" text-anchor="middle" {M} font-size="64" fill="var(--red)">“B”</text>
          <line x1="50" y1="140" x2="280" y2="50" stroke="var(--red)" stroke-width="6" />
          <rect id="g-bra" x="340" y="40" width="270" height="110" rx="12" fill="#05080b" stroke="var(--green)" stroke-width="4" />
          <text x="475" y="115" text-anchor="middle" {M} font-size="56" fill="var(--green)">BRAVO</text>
          <text x="320" y="230" text-anchor="middle" {M} font-size="34" fill="var(--cyan)">ALFA · BRAVO · CHARLIE</text>
          <text x="320" y="290" text-anchor="middle" {M} font-size="34" fill="var(--amber)">NINER = 9</text>""",
    "Cap. 2 · Communication Procedures · FSS · pág. 2-4",
    {"bra": "bravo-0.1", "ep": "episodio-0.05", "sub": "comunicarte-0.1"},
    steps=[("pulse", "#g-bra", "T.bra", "475 95")],
    cap=2,
))

# 1) Claridad y glosario P/CG del AIM
escenas.append(contenido(
    "claridad", "c", "CLARIDAD", "Hablar igual",
    {"ini": "claridad-0.1", "ter": "términos-0.1", "glo": "glosario-0.1", "rev": "revisa-0.1", "rep": "repasarlo-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <g id="c-pil"><circle cx="90" cy="90" r="46" fill="var(--cyan)" fill-opacity="0.2" stroke="var(--cyan)" stroke-width="4" />
            <text x="90" y="100" text-anchor="middle" {M} font-size="28" fill="var(--cyan)">PIL</text></g>
          <g id="c-atc"><circle cx="550" cy="90" r="46" fill="var(--green)" fill-opacity="0.2" stroke="var(--green)" stroke-width="4" />
            <text x="550" y="100" text-anchor="middle" {M} font-size="28" fill="var(--green)">ATC</text></g>
          <path d="M146 90 H494" stroke="var(--ink-dim)" stroke-width="4" stroke-dasharray="12 8" />
          <g id="c-aim"><rect x="200" y="150" width="240" height="160" rx="10" fill="var(--chart-paper)" stroke="var(--amber)" stroke-width="5" />
            <text x="320" y="210" text-anchor="middle" {M} font-size="40" fill="var(--chart-ink)">AIM</text>
            <text x="320" y="260" text-anchor="middle" {M} font-size="28" fill="var(--chart-ink)">P/CG</text>
            <text x="320" y="294" text-anchor="middle" {M} font-size="28" fill="var(--chart-ink)">Glossary</text></g>
          <g id="c-rev"><rect x="470" y="200" width="150" height="90" rx="10" fill="var(--amber)" fill-opacity="0.18" stroke="var(--amber)" stroke-width="4" />
            <text x="545" y="240" text-anchor="middle" {M} font-size="30" fill="var(--amber)">2×</text>
            <text x="545" y="276" text-anchor="middle" {M} font-size="28" fill="var(--amber)">/ AÑO</text></g>"""}],
    [("CLARIDAD ESENCIAL", "cyan", "Términos que <b>piloto y controlador</b> entiendan igual.", "T.ini"),
     ("GLOSARIO PILOTO/CONTROLADOR", "amber", "En el <b>AIM</b>: se revisa <b>dos veces al año</b>; repásalo.", "T.glo")],
    ocultos=["#c-aim", "#c-rev"],
    steps=[("pulse", "#c-pil", "T.ter", "90 90"), ("pulse", "#c-atc", "T.ter+0.4", "550 90"), ("show", "#c-aim", "T.glo"),
           ("show", "#c-rev", "T.rev")],
))

# 2) Alfabeto fonético: Fig. 2-5 original del manual
MAN = Pagina(EP, "fig2-5", "../curso-vuelo-instrumentos.pdf", 54)
FILA = lambda y0: (262, y0 - 5, 522, y0 + 9)
TOP = (228, 40, 526, 132)
NUEVE = (228, 520, 526, 606)
escenas.append(carta(
    "fonetico", "f", "FIG. 2-5 · FONÉTICA", "Fonética",
    {"ini": "letras-0.1", "guia": "guía-0.1", "a": "alfa-0.1", "b": "bravo-0.1", "c": "charli-0.1", "d": "delta-0.1",
     "e": "eco-0.1", "num": "números@2-0.1", "nue": "náiner-0.2"},
    [Toma("0", MAN, (226, 34, 528, 612)),
     Toma("T.guia+0.2", MAN, TOP, marcas=[("T.a", FILA(75)), ("T.b", FILA(89.5), "cyan"), ("T.c", FILA(104), "green"),
                                         ("T.d", FILA(118.5), "magenta"), ("T.e", FILA(133), "violet")]),
     Toma("T.num", MAN, NUEVE, marcas=[("T.nue", FILA(577))])],
    [("T.ini", "cyan", "LETRAS Y NÚMEROS", "Las autorizaciones son <b>casi todo letras y números</b>."),
     ("T.a", "green", "ALFABETO FONÉTICO", "Alfa · Bravo · Charlie · Delta · Echo…"),
     ("T.num", "amber", "NÚMEROS", "El <b>9</b> se pronuncia <b>NI-NER</b>.")],
    fuente="FAA-H-8083-15B · Fig. 2-5",
))

# 3) Fraseología y cooperación
escenas.append(contenido(
    "fraseologia", "r", "FRASEOLOGÍA", "Formato fijo",
    {"ini": "manual-0.1", "pre": "precisa-0.1", "for": "formato-0.1", "est": "estudia-0.1", "esc": "escucha-0.1",
     "acl": "aclaren-0.1", "sen": "sencillo-0.1", "coo": "cooperación-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <g id="r-man"><rect x="24" y="24" width="190" height="130" rx="10" fill="var(--chart-paper)" stroke="var(--green)" stroke-width="4" />
            <text x="119" y="78" text-anchor="middle" {M} font-size="28" fill="var(--chart-ink)">MANUAL</text>
            <text x="119" y="118" text-anchor="middle" {M} font-size="28" fill="var(--chart-ink)">ATC</text></g>
          <g id="r-b1"><rect x="240" y="30" width="380" height="56" rx="28" fill="var(--green)" fill-opacity="0.18" stroke="var(--green)" stroke-width="3" />
            <text x="430" y="68" text-anchor="middle" {M} font-size="28" fill="var(--green)">“CLEARED TO…”</text></g>
          <g id="r-b2"><rect x="240" y="98" width="380" height="56" rx="28" fill="var(--cyan)" fill-opacity="0.18" stroke="var(--cyan)" stroke-width="3" />
            <text x="430" y="136" text-anchor="middle" {M} font-size="28" fill="var(--cyan)">“…READY TO COPY”</text></g>
          <g id="r-q"><rect x="24" y="186" width="596" height="64" rx="12" fill="var(--amber)" fill-opacity="0.15" stroke="var(--amber)" stroke-width="4" />
            <text x="322" y="228" text-anchor="middle" {M} font-size="30" fill="var(--amber)">“SAY AGAIN…” · ¿DUDAS? PREGUNTA</text></g>
          <g id="r-co"><text x="322" y="306" text-anchor="middle" {F} font-size="32" fill="var(--ink)">PILOTO + ATC = SEGURIDAD</text></g>"""}],
    [("MANUAL DE CONTROL", "green", "Fraseología <b>precisa</b> para cada situación.", "T.ini"),
     ("RECONOCE EL FORMATO", "cyan", "Sabrás <b>qué esperar</b> en la siguiente transmisión.", "T.for"),
     ("SI NO ENTIENDES", "amber", "Pide aclaración, <b>incluso en lenguaje sencillo</b>.", "T.acl"),
     ("COOPERACIÓN", "green", "Un vuelo seguro nace de <b>controlador y piloto</b> juntos.", "T.coo")],
    ocultos=["#r-b1", "#r-b2", "#r-q", "#r-co"],
    steps=[("show", "#r-b1", "T.pre"), ("show", "#r-b2", "T.for"), ("show", "#r-q", "T.acl"), ("show", "#r-co", "T.coo")],
))

# 4) Dependencias de control
nodo = lambda i, x, y, col, t1, t2: (f'<g id="d-n{i}"><rect x="{x}" y="{y}" width="280" height="130" rx="14" fill="{col}" fill-opacity="0.16" stroke="{col}" stroke-width="4" />'
                                     f'<text x="{x + 140}" y="{y + 58}" text-anchor="middle" {M} font-size="36" fill="{col}">{t1}</text>'
                                     f'<text x="{x + 140}" y="{y + 100}" text-anchor="middle" {F} font-size="28" fill="var(--ink)">{t2}</text></g>')
escenas.append(contenido(
    "dependencias", "d", "DEPENDENCIAS ATC", "Quién te atiende",
    {"ini": "responsabilidad-0.1", "sep": "separar-0.1", "fss": "estaciones-0.1", "twr": "torres-0.1", "tra": "aproximación-0.1",
     "cen": "centros-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          {nodo(1, 24, 26, "var(--amber)", "FSS", "Servicio de vuelo")}
          {nodo(2, 336, 26, "var(--green)", "ATCT", "Torre")}
          {nodo(3, 24, 184, "var(--cyan)", "TRACON", "Aproximación radar")}
          {nodo(4, 336, 184, "var(--magenta)", "ARTCC", "Centro en ruta")}"""}],
    [("TAREA PRINCIPAL", "cyan", "Separar a las aeronaves <b>IFR</b>.", "T.ini")],
    ocultos=["#d-n1", "#d-n2", "#d-n3", "#d-n4"],
    steps=[("show", "#d-n1", "T.fss"), ("show", "#d-n2", "T.twr"), ("show", "#d-n3", "T.tra"), ("show", "#d-n4", "T.cen")],
))

# 5) FSS: servicios
chip = lambda i, y, col, txt: (f'<g id="s-k{i}"><rect x="250" y="{y}" width="370" height="46" rx="10" fill="{col}" fill-opacity="0.18" stroke="{col}" stroke-width="3" />'
                               f'<text x="268" y="{y + 33}" {M} font-size="28" fill="{col}">{txt}</text></g>')
escenas.append(contenido(
    "fss", "s", "FSS · SERVICIO DE VUELO", "La FSS",
    {"ini": "primer-0.1", "tel": "teléfono-0.1", "bri": "briefing-0.1", "pla": "plan-0.1", "aut": "autorizaciones-0.1",
     "not": "notam-0.1", "met": "meteorológica-0.1", "efa": "asesoramiento-0.1", "ya": "existe-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <rect x="24" y="40" width="200" height="260" rx="16" fill="var(--amber)" fill-opacity="0.12" stroke="var(--amber)" stroke-width="4" />
          <text x="124" y="150" text-anchor="middle" {M} font-size="48" fill="var(--amber)">FSS</text>
          <text x="124" y="200" text-anchor="middle" {M} font-size="28" fill="var(--ink-dim)">RADIO</text>
          <text x="124" y="236" text-anchor="middle" {M} font-size="28" fill="var(--ink-dim)">TELÉFONO</text>
          {chip(1, 10, "var(--cyan)", "BRIEFING")}
          {chip(2, 64, "var(--cyan)", "PLAN DE VUELO")}
          {chip(3, 118, "var(--green)", "AUTORIZACIONES")}
          {chip(4, 172, "var(--amber)", "NOTAM")}
          {chip(5, 226, "var(--cyan)", "METEOROLOGÍA")}
          <g id="s-efas">{chip(6, 280, "var(--red)", "EFAS").replace('id="s-k6"', '')}<line x1="260" y1="303" x2="610" y2="303" stroke="var(--red)" stroke-width="5" /></g>"""}],
    [("PRIMER CONTACTO", "amber", "Normalmente con la <b>FSS</b>, por radio o por teléfono.", "T.ini"),
     ("ACTUALIZACIÓN", "red", "NOTAM = <b>Notice to Air Missions</b>.", "T.not"),
     ("ACTUALIZACIÓN", "red", "El servicio <b>EFAS (Flight Watch)</b> ya no existe.", "T.efa")],
    ocultos=["#s-k1", "#s-k2", "#s-k3", "#s-k4", "#s-k5", "#s-efas"],
    steps=[("show", "#s-k1", "T.bri"), ("show", "#s-k2", "T.pla"), ("show", "#s-k3", "T.aut"), ("show", "#s-k4", "T.not"),
           ("show", "#s-k5", "T.met"), ("show", "#s-efas", "T.efa")],
))

# 6) Cómo contactar
via = lambda i, y, col, txt: (f'<g id="k-v{i}"><path d="M200 170 L330 {y + 22}" stroke="{col}" stroke-width="4" />'
                              f'<rect x="330" y="{y}" width="290" height="44" rx="10" fill="{col}" fill-opacity="0.18" stroke="{col}" stroke-width="3" />'
                              f'<text x="346" y="{y + 32}" {M} font-size="28" fill="{col}">{txt}</text></g>')
escenas.append(contenido(
    "contacto", "k", "CONTACTO CON FSS", "Cómo llamar",
    {"ini": "teléfono-0.1", "num": "brif-0.6", "rad": "radio-0.1", "dir": "directo-0.1", "rco": "remotas-0.1", "gco": "terrestres-0.1",
     "dup": "dúplex-0.1", "cs": "supplement-0.4", "sec": "seccionales-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <g id="k-tel"><rect x="20" y="16" width="600" height="70" rx="12" fill="#05080b" stroke="var(--green)" stroke-width="4" />
            <text x="320" y="64" text-anchor="middle" {M} font-size="40" fill="var(--green)">1-800-WX-BRIEF</text></g>
          <g id="k-rad"><circle cx="150" cy="200" r="58" fill="var(--cyan)" fill-opacity="0.15" stroke="var(--cyan)" stroke-width="4" />
            <text x="150" y="210" text-anchor="middle" {M} font-size="28" fill="var(--cyan)">RADIO</text></g>
          {via(1, 100, "var(--cyan)", "DIRECTA")}
          {via(2, 156, "var(--green)", "RCO")}
          {via(3, 212, "var(--amber)", "GCO")}
          {via(4, 268, "var(--magenta)", "DÚPLEX · VOR")}"""}],
    [("TELÉFONO", "green", "<b>1-800-WX-BRIEF</b> desde cualquier lugar de EE. UU.", "T.ini"),
     ("POR RADIO", "cyan", "Directa, <b>RCO</b>, <b>GCO</b> o <b>dúplex</b> por una radioayuda.", "T.rad"),
     ("ACTUALIZACIÓN", "red", "Frecuencias: <b>Chart Supplement</b> (antes A/FD) y cartas seccionales.", "T.cs")],
    ocultos=["#k-rad", "#k-v1", "#k-v2", "#k-v3", "#k-v4"],
    steps=[("pulse", "#k-tel", "T.num", "320 51"), ("show", "#k-rad", "T.rad"), ("show", "#k-v1", "T.dir"), ("show", "#k-v2", "T.rco"),
           ("show", "#k-v3", "T.gco"), ("show", "#k-v4", "T.dup")],
))

escenas.append(cierre("26", "Plan de vuelo y autorización",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--cyan)" stroke-width="4" />
        <text x="320" y="62" text-anchor="middle" {M} font-size="32" fill="var(--cyan)">FLIGHT STRIP · 30 MIN</text>
        <text x="320" y="110" text-anchor="middle" {M} font-size="30" fill="var(--amber)">VOID TIME · RELEASE</text>""", "plan-0.1"))

montar(EP, "25", "COMUNICACIÓN", escenas)
print("EP25 escenas:", [e[0] for e in escenas])
