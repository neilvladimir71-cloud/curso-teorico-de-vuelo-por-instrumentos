"""Genera las escenas del EP13 con tools/escena.py. Ejecutar desde la raíz: python episodios/EP13-nuevas-tecnologias/build.py"""
import sys
sys.path.insert(0, "tools")
from escena import contenido, gancho, cierre, montar

EP = "episodios/EP13-nuevas-tecnologias"
F = 'font-family="Inter, sans-serif"'
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'

escenas = []

escenas.append(gancho(
    "13", "Nuevas tecnologías", "MFD · MAPA MÓVIL · EFB",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1218" />
          <rect x="30" y="24" width="360" height="292" rx="16" fill="#05080b" stroke="var(--cyan)" stroke-width="4" />
          <path d="M70 260 L150 200 L240 210 L330 90" stroke="var(--magenta)" stroke-width="5" fill="none" />
          <path d="M60 80 Q140 40 220 90" stroke="var(--class-b)" stroke-width="4" fill="none" />
          <ellipse cx="300" cy="250" rx="46" ry="26" fill="var(--green)" fill-opacity="0.5" /><ellipse cx="300" cy="250" rx="20" ry="12" fill="var(--amber)" fill-opacity="0.8" />
          <polygon id="g-own" points="210,186 226,226 210,216 194,226" fill="#ffffff" />
          <rect x="420" y="40" width="190" height="260" rx="20" fill="#05080b" stroke="var(--green)" stroke-width="4" />
          <rect x="440" y="70" width="150" height="26" rx="6" fill="var(--chart-paper)" /><rect x="440" y="108" width="150" height="26" rx="6" fill="var(--chart-paper)" />
          <rect x="440" y="146" width="150" height="26" rx="6" fill="var(--chart-paper)" /><rect x="440" y="184" width="150" height="26" rx="6" fill="var(--chart-paper)" />
          <text x="515" y="270" text-anchor="middle" {M} font-size="30" fill="var(--green)">EFB</text>""",
    "Cap. 1 · New Tech · pág. 1-10 a 1-11",
    {"pan": "pantalla-0.1", "ep": "episodio-0.05", "sub": "nuevas-0.1"},
    steps=[("pulse", "#g-own", "T.pan", "210 206")],
))

escenas.append(contenido(
    "mfd", "m", "PANTALLAS MULTIFUNCIÓN", "El mapa móvil",
    {"av": "avances-0.1", "inc": "incluso-0.1", "mapa": "mapa@1-0.1", "rad": "radioayudas-0.1", "pun": "puntos-0.1", "esp": "espacio-0.1", "ter": "terreno-0.1", "met": "meteorología-0.1", "ade": "además-0.1", "term": "terminal-0.1", "ruta": "navegación-0.1", "apr": "aproximación-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#05080b" />
          <circle cx="320" cy="300" r="250" fill="none" stroke="var(--panel-edge)" stroke-width="2" />
          <circle cx="320" cy="300" r="150" fill="none" stroke="var(--panel-edge)" stroke-width="2" />
          <g id="m-ter"><path d="M0 340 L0 270 Q60 230 120 260 T240 300 L240 340 Z" fill="var(--amber)" fill-opacity="0.55" /><path d="M0 340 L0 300 Q50 280 90 300 T170 330 L170 340 Z" fill="var(--red)" fill-opacity="0.6" /></g>
          <g id="m-esp"><path d="M380 40 A170 170 0 0 1 620 200" stroke="var(--class-b)" stroke-width="5" fill="none" /><text x="560" y="70" {M} font-size="28" fill="var(--class-b)">B</text></g>
          <g id="m-met"><ellipse cx="470" cy="250" rx="70" ry="40" fill="var(--green)" fill-opacity="0.55" /><ellipse cx="480" cy="250" rx="34" ry="18" fill="var(--amber)" fill-opacity="0.9" /><ellipse cx="486" cy="250" rx="12" ry="7" fill="var(--red)" /></g>
          <path d="M320 300 L250 160 L330 60" stroke="var(--magenta)" stroke-width="5" fill="none" />
          <g id="m-rad"><polygon points="250,140 266,150 266,170 250,180 234,170 234,150" fill="none" stroke="var(--cyan)" stroke-width="4" /><text x="276" y="172" {M} font-size="28" fill="var(--cyan)">AEX</text></g>
          <g id="m-pun"><polygon points="330,44 336,56 350,58 340,68 342,82 330,75 318,82 320,68 310,58 324,56" fill="#ffffff" /><text x="358" y="72" {M} font-size="28" fill="#ffffff">SABAT</text></g>
          <polygon points="320,270 336,310 320,300 304,310" fill="#ffffff" />
          <g id="m-gps" {M} font-size="28">
            <rect x="16" y="14" width="170" height="44" rx="8" fill="var(--violet)" id="m-g1" /><text x="101" y="45" text-anchor="middle" fill="#ffffff">TERMINAL</text>
            <rect x="16" y="66" width="170" height="44" rx="8" fill="var(--violet)" /><text x="101" y="97" text-anchor="middle" fill="#ffffff">EN RUTA</text>
            <rect x="16" y="118" width="170" height="44" rx="8" fill="var(--violet)" /><text x="101" y="149" text-anchor="middle" fill="#ffffff">APROX.</text></g>"""}],
    [("MFD Y MAPAS MÓVILES", "cyan", "Cada vez más comunes en las <b>aeronaves nuevas</b>.", "T.av"),
     ("MODERNIZACIÓN", "green", "Las más antiguas también incorporan <b>cabina de cristal</b>.", "T.inc"),
     ("CONCIENCIA SITUACIONAL", "magenta", "Dónde estás frente a <b>radioayudas, puntos, espacio aéreo, terreno y meteo</b>.", "T.mapa"),
     ("GPS CERTIFICABLE", "violet", "Para <b>área terminal</b>, <b>en ruta</b> y como <b>guía de aproximación</b>.", "T.ade")],
    ocultos=["#m-ter", "#m-esp", "#m-met", "#m-rad", "#m-pun", "#m-gps"],
    steps=[("show", "#m-rad", "T.rad"), ("show", "#m-pun", "T.pun"), ("show", "#m-esp", "T.esp"), ("show", "#m-ter", "T.ter"),
           ("show", "#m-met", "T.met"), ("show", "#m-gps", "T.term"), ("pulse", "#m-gps", "T.apr", "101 88")],
))

doc = lambda i, y, txt, col: (f'<g id="f-d{i}"><rect x="300" y="{y}" width="300" height="42" rx="8" fill="{col}" />'
                              f'<text x="316" y="{y + 30}" {M} font-size="28" fill="#05080b">{txt}</text></g>')
escenas.append(contenido(
    "efb", "f", "EFB · MALETÍN ELECTRÓNICO", "Todo en la tableta",
    {"otro": "otro-0.1", "bib": "biblioteca-0.3", "pue": "puede-0.1", "tpp": "procedimientos-0.1", "ruta": "cartas@3-0.1", "dir": "directorio-0.1", "hoy": "hoy-0.1", "cfr": "catorce-0.1", "aim": "eme-0.2", "tac": "táctil-0.6"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1218" />
          <rect x="30" y="20" width="240" height="300" rx="22" fill="#05080b" stroke="var(--green)" stroke-width="5" />
          <circle cx="150" cy="300" r="8" fill="var(--green)" />
          <g id="f-chart"><rect x="56" y="48" width="188" height="230" rx="6" fill="var(--chart-paper)" />
            <circle cx="150" cy="140" r="58" fill="none" stroke="var(--chart-ink)" stroke-width="3" />
            <path d="M150 100 V230" stroke="var(--chart-ink)" stroke-width="4" /><polygon points="150,92 160,112 140,112" fill="var(--chart-ink)" />
            <text x="150" y="266" text-anchor="middle" {M} font-size="28" fill="var(--chart-ink)">ILS 28</text></g>
          {doc(1, 24, "TPP", "var(--cyan)")}
          {doc(2, 74, "EN RUTA", "var(--cyan)")}
          {doc(3, 124, "CHART SUPP.", "var(--amber)")}
          {doc(4, 174, "14 CFR", "var(--cyan)")}
          {doc(5, 224, "AIM", "var(--cyan)")}
          <text id="f-afd" x="300" y="300" {F} font-weight="700" font-size="28" fill="#ff8a8a">ACTUALIZ.: antes A/FD</text>"""}],
    [("EFB", "green", "Maletín de vuelo electrónico: <b>documentos electrónicos</b> en la cabina.", "T.otro"),
     ("BIBLIOTECA", "cyan", "Con <b>alimentación propia</b>: guarda y muestra cartas y documentos.", "T.bib"),
     ("QUÉ GUARDA", "cyan", "TPP, cartas en ruta, Chart Supplement, <b>14 CFR</b> y <b>AIM</b>.", "T.pue"),
     ("PANTALLA TÁCTIL", "magenta", "Ves cartas de <b>aproximación y de área</b> mientras vuelas.", "T.tac")],
    ocultos=["#f-chart", "#f-d1", "#f-d2", "#f-d3", "#f-d4", "#f-d5", "#f-afd"],
    steps=[("show", "#f-d1", "T.tpp"), ("show", "#f-d2", "T.ruta"), ("show", "#f-d3", "T.dir"), ("show", "#f-afd", "T.hoy"),
           ("pulse", "#f-d3", "T.hoy+0.3", "450 145"), ("show", "#f-d4", "T.cfr"), ("show", "#f-d5", "T.aim"), ("show", "#f-chart", "T.tac")],
))

chip = lambda i, y, txt: (f'<g id="p-k{i}"><rect x="40" y="{y}" width="330" height="42" rx="8" fill="var(--chart-paper)" stroke="var(--chart-ink)" stroke-width="2" />'
                          f'<text x="56" y="{y + 30}" {M} font-size="28" fill="var(--chart-ink)">{txt}</text>'
                          f'<path d="M340 {y + 21} l10 10 l18 -22" stroke="var(--green)" stroke-width="6" fill="none" /></g>')
escenas.append(contenido(
    "papel", "p", "CON APROBACIÓN DE LA FAA", "Adiós al papel",
    {"apr": "aprobación-0.3", "car": "cartas-0.1", "mel": "equipo-0.1", "sop": "operativos-0.1", "sid": "salidas-0.1", "chk": "chequeo-0.1", "man": "manuales-0.1", "list": "listas@1-0.3"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1218" />
          {chip(1, 14, "CARTAS")}
          {chip(2, 67, "MEL")}
          {chip(3, 120, "SOP")}
          {chip(4, 173, "SID / STAR")}
          {chip(5, 226, "CHECKLISTS")}
          {chip(6, 279, "MANUALES")}
          <rect x="430" y="40" width="180" height="260" rx="22" fill="#05080b" stroke="var(--green)" stroke-width="5" />
          <text id="p-efb" x="520" y="180" text-anchor="middle" {M} font-size="40" fill="var(--green)">EFB</text>"""}],
    [("CON APROBACIÓN DE LA FAA", "amber", "Un operador puede <b>reemplazar el papel</b> por el EFB.", "T.apr"),
     ("QUÉ REEMPLAZA", "green", "Cartas, <b>MEL</b>, <b>SOP</b>, <b>SID y STAR</b>, listas de chequeo y manuales de cabina.", "T.list")],
    ocultos=["#p-k1", "#p-k2", "#p-k3", "#p-k4", "#p-k5", "#p-k6"],
    steps=[("show", "#p-k1", "T.car"), ("show", "#p-k2", "T.mel"), ("show", "#p-k3", "T.sop"), ("show", "#p-k4", "T.sid"),
           ("show", "#p-k5", "T.chk"), ("show", "#p-k6", "T.man"), ("pulse", "#p-efb", "T.man+0.5", "520 168")],
))

escenas.append(contenido(
    "base", "b", "BASE DE DATOS", "Siempre vigente",
    {"ojo": "ojo-0.2", "vig": "vigente-0.1", "bas": "bases-0.2", "v28": "veintiocho-0.1", "ant": "antes-0.2", "man": "manejo-0.1", "cap": "capacidades-0.1", "lim": "limitaciones-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1218" />
          <circle cx="170" cy="170" r="120" fill="none" stroke="var(--panel-edge)" stroke-width="18" />
          <circle id="b-ring" cx="170" cy="170" r="120" fill="none" stroke="var(--green)" stroke-width="18" stroke-dasharray="754" stroke-dashoffset="754" transform="rotate(-90 170 170)" />
          <text x="170" y="172" text-anchor="middle" {M} font-size="64" fill="#ffffff">28</text>
          <text x="170" y="216" text-anchor="middle" {M} font-size="28" fill="var(--ink-dim)">DÍAS</text>
          <g id="b-vig"><rect x="330" y="30" width="280" height="56" rx="10" fill="var(--green)" /><text x="470" y="68" text-anchor="middle" {M} font-size="30" fill="#05080b">BASE VIGENTE</text></g>
          <g id="b-k1"><text x="340" y="150" {M} font-size="30" fill="var(--cyan)">✓ MANEJO</text></g>
          <g id="b-k2"><text x="340" y="210" {M} font-size="30" fill="var(--cyan)">✓ CAPACIDADES</text></g>
          <g id="b-k3"><text x="340" y="270" {M} font-size="30" fill="var(--amber)">✓ LIMITACIONES</text></g>"""}],
    [("OJO", "red", "Debe estar <b>vigente</b>: radioayudas, puntos y procedimientos.", "T.ojo"),
     ("CADA 28 DÍAS", "green", "Se actualiza cada <b>28 días</b>; la ofrecen proveedores comerciales.", "T.bas"),
     ("ANTES DE USARLO", "amber", "Conoce su <b>manejo</b>, sus <b>capacidades</b> y sus <b>limitaciones</b>.", "T.ant")],
    ocultos=["#b-vig", "#b-k1", "#b-k2", "#b-k3"],
    steps=[("show", "#b-vig", "T.vig"), ("raw", 'tl.to("#b-ring", { strokeDashoffset: 0, duration: 1.6, ease: "power1.inOut" }, T.v28 - 0.6);'),
           ("show", "#b-k1", "T.man"), ("show", "#b-k2", "T.cap"), ("show", "#b-k3", "T.lim")],
))

escenas.append(cierre("14", "Salidas (DP) y llegadas (STAR)",
    f"""        <rect x="20" y="100" width="200" height="22" fill="var(--ink-dim)" />
        <path d="M200 108 L470 20" stroke="var(--green)" stroke-width="5" fill="none" />
        <text x="300" y="100" {M} font-size="30" fill="var(--amber)">200 ft/NM</text>
        <path d="M480 20 L620 100" stroke="var(--magenta)" stroke-width="5" stroke-dasharray="12 8" fill="none" />
        <text x="560" y="130" {M} font-size="30" fill="var(--magenta)">STAR</text>""", "procedimientos-0.1"))

montar(EP, "13", "TECNOLOGÍA", escenas, intro=False)  # entregado antes de la portada
print("EP13 escenas:", [e[0] for e in escenas])
