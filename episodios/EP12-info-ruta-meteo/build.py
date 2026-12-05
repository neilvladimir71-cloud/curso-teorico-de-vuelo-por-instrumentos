"""Genera las escenas del EP12 con tools/escena.py. Ejecutar desde la raíz: python episodios/EP12-info-ruta-meteo/build.py"""
import sys
sys.path.insert(0, "tools")
from escena import contenido, gancho, cierre, montar

EP = "episodios/EP12-info-ruta-meteo"
INK = 'fill="var(--chart-ink)"'
F = 'font-family="Inter, sans-serif"'
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'


def vor(x, y, r=18):
    pts = " ".join(f"{x + dx * r / 18:.0f},{y + dy * r / 18:.0f}" for dx, dy in [(0, -20), (18, -10), (18, 10), (0, 20), (-18, 10), (-18, -10)])
    return f'<polygon points="{pts}" fill="#ffffff" stroke="var(--chart-ink)" stroke-width="4" /><circle cx="{x}" cy="{y}" r="4" {INK} />'


def cop(x, y, a, b):
    return (f'<path d="M{x} {y - 22} V{y + 22} M{x} {y - 22} H{x - 12} M{x} {y + 22} H{x + 12}" stroke="var(--chart-ink)" stroke-width="4" fill="none" />'
            f'<text x="{x - 10}" y="{y - 30}" text-anchor="end" {F} font-weight="700" font-size="28" {INK}>{a}</text>'
            f'<text x="{x + 10}" y="{y - 30}" {F} font-weight="700" font-size="28" {INK}>{b}</text>')


def serr(x, y1, y2, side=1):
    ticks = " ".join(f"M{x} {y} H{x + 16 * side}" for y in range(y1 + 10, y2, 26))
    return f'<path d="M{x} {y1} V{y2} {ticks}" stroke="var(--chart-blue)" stroke-width="4" fill="none" />'


escenas = []

escenas.append(gancho(
    "12", "Información de ruta", "COP · ARTCC · FSS · ASOS",
    f"""          <line x1="40" y1="170" x2="600" y2="170" stroke="var(--chart-ink)" stroke-width="4" />
          {vor(60, 170)}
          {vor(580, 170)}
          <g id="g-cop">{cop(260, 170, "22", "20")}</g>
          <g id="g-art">{serr(450, 40, 300)}
            <text x="436" y="70" text-anchor="end" {F} font-size="28" fill="var(--chart-blue)">MEMPHIS</text>
            <text x="476" y="70" {F} font-size="28" fill="var(--chart-blue)">ATLANTA</text></g>
          <text x="626" y="326" text-anchor="end" {M} font-size="28" fill="#5b5b57">Esquema</text>""",
    "Cap. 1 · Route Info · pág. 1-9 a 1-10",
    {"frq": "frecuencia-0.1", "centro": "centro-0.1", "ep": "episodio-0.05", "sub": "información-0.1"},
    steps=[("pulse", "#g-cop", "T.frq", "260 170"), ("pulse", "#g-art", "T.centro", "450 170")],
))

escenas.append(contenido(
    "distancias", "d", "DISTANCIAS EN LA CARTA", "Cuánto falta",
    {"dme": "eme@1-0.3", "equipo": "equipo-0.1", "muestra": "muestra-0.1", "punto": "punto@1-0.1", "caja": "recuadro@1-0.1", "coin": "coinciden-0.1", "to": "to-0.1"},
    [{"svg": f"""          <line x1="40" y1="170" x2="600" y2="170" stroke="var(--chart-ink)" stroke-width="4" />
          <line id="d-v2" x1="40" y1="290" x2="320" y2="170" stroke="var(--chart-ink)" stroke-width="4" />
          {vor(60, 170)}
          {vor(580, 170)}
          <polygon points="320,150 340,184 300,184" {INK} />
          <text x="60" y="226" text-anchor="middle" {F} font-size="28" {INK}>AEX</text>
          <text x="580" y="226" text-anchor="middle" {F} font-size="28" {INK}>LCH</text>
          <g id="d-seg" {F} font-weight="700" font-size="28" {INK}>
            <text x="190" y="158" text-anchor="middle">18</text><text x="450" y="158" text-anchor="middle">24</text></g>
          <g id="d-box"><rect x="380" y="70" width="70" height="44" fill="#ffffff" stroke="var(--chart-ink)" stroke-width="3" />
            <text x="415" y="102" text-anchor="middle" {F} font-weight="700" font-size="30" {INK}>42</text></g>
          <text id="d-to" x="370" y="102" text-anchor="end" {F} font-weight="700" font-size="28" fill="#c2410c">TO AEX</text>
          <g id="d-gs"><rect x="30" y="24" width="250" height="52" rx="10" fill="var(--violet)" />
            <text x="155" y="60" text-anchor="middle" {M} font-size="28" fill="#ffffff">GS 120 KT</text></g>
          <text x="626" y="326" text-anchor="end" {M} font-size="28" fill="#5b5b57">Esquema</text>"""}],
    [("DME Y GPS", "violet", "Te dan <b>distancia</b>, <b>posición</b> y <b>velocidad sobre el terreno</b>.", "T.dme"),
     ("SIN ESE EQUIPO", "amber", "La carta trae los datos para calcular con <b>tiempo y distancia</b>.", "T.equipo"),
     ("DISTANCIAS", "cyan", "De punto a punto y, <b>de VOR a VOR</b>, dentro de un recuadro.", "T.muestra"),
     ("SI DOS AEROVÍAS COINCIDEN", "coral", "<b>TO + identificador</b> del VOR a la izquierda del recuadro.", "T.coin")],
    ocultos=["#d-seg", "#d-box", "#d-to", "#d-v2"],
    steps=[("pulse", "#d-gs", "T.dme+0.4", "155 50"), ("hide", "#d-gs", "T.muestra"), ("show", "#d-seg", "T.punto"),
           ("show", "#d-box", "T.caja"), ("show", "#d-v2", "T.coin"), ("show", "#d-to", "T.to"), ("pulse", "#d-to", "T.to+0.3", "330 94")],
))

escenas.append(contenido(
    "cop", "o", "COP · PUNTO DE CAMBIO", "Cambia de VOR",
    {"sim": "símbolo-0.1", "num": "números-0.1", "rec": "puede@1-0.1", "si": "si-0.1", "mitad": "mitad-0.1", "inter": "punto@3-0.2", "equis": "veces-0.3", "x": "equis-0.1"},
    [{"svg": f"""          <line x1="40" y1="170" x2="600" y2="170" stroke="var(--chart-ink)" stroke-width="4" />
          {vor(60, 170)}
          {vor(580, 170)}
          <text x="60" y="226" text-anchor="middle" {F} font-size="28" {INK}>AEX</text>
          <text x="580" y="226" text-anchor="middle" {F} font-size="28" {INK}>LCH</text>
          <g id="o-cop">{cop(400, 170, "26", "16")}</g>
          <g id="o-mid"><line x1="320" y1="90" x2="320" y2="250" stroke="var(--magenta)" stroke-width="3" stroke-dasharray="8 6" />
            <text x="320" y="282" text-anchor="middle" {M} font-size="28" fill="var(--magenta)">MITAD</text></g>
          <g id="o-x"><path d="M178 154 L206 186 M206 154 L178 186" stroke="var(--chart-ink)" stroke-width="4" />
            <circle cx="192" cy="170" r="30" fill="none" stroke="var(--coral)" stroke-width="4" /></g>
          <text x="626" y="326" text-anchor="end" {M} font-size="28" fill="#5b5b57">Guía de cartas FAA</text>"""}],
    [("COP", "cyan", "Sus números: a qué distancia <b>cambiar la frecuencia</b> del VOR.", "T.sim"),
     ("POR QUÉ", "amber", "Por la <b>recepción de la señal</b> o por <b>interferencias</b>.", "T.rec"),
     ("SIN COP", "magenta", "Cambias la frecuencia <b>a mitad de camino</b> entre las estaciones.", "T.si"),
     ("COP EN UNA INTERSECCIÓN", "green", "Puede indicar un <b>cambio de curso</b>.", "T.inter"),
     ("LA EQUIS (x)", "coral", "Desglose de distancia o <b>fijo de navegación por computadora</b>.", "T.equis")],
    ocultos=["#o-mid", "#o-x"],
    steps=[("pulse", "#o-cop", "T.num", "400 170"), ("raw", 'tl.to("#o-cop", { opacity: 0.25, duration: 0.3 }, T.si);'),
           ("show", "#o-mid", "T.mitad"), ("hide", "#o-mid", "T.inter"), ("raw", 'tl.to("#o-cop", { opacity: 1, duration: 0.3 }, T.inter);'),
           ("show", "#o-x", "T.x")],
))

escenas.append(contenido(
    "espera", "e", "ESPERAS Y LÍMITES ARTCC", "Quién te controla",
    {"inf": "informatizado-0.6", "si": "si-0.1", "pub": "publicado-0.2", "lim": "límites-0.2", "azul": "dentado-0.1", "nom": "nombre@1-0.1", "sit": "sitios-0.2"},
    [{"svg": f"""          <line x1="20" y1="120" x2="620" y2="120" stroke="var(--chart-ink)" stroke-width="4" />
          <path id="e-hold" d="M330 120 H520 A50 50 0 0 1 520 220 H330 A50 50 0 0 1 330 120 Z" fill="none" stroke="var(--chart-ink)" stroke-width="4" />
          <polygon points="330,100 350,134 310,134" {INK} />
          <text x="330" y="80" text-anchor="middle" {F} font-size="28" {INK}>SABAT</text>
          <g id="e-pub"><rect x="120" y="250" width="400" height="52" rx="10" fill="var(--amber)" />
            <text x="320" y="286" text-anchor="middle" {M} font-size="28" fill="#05080b">"SEGÚN LO PUBLICADO"</text></g>
          <text x="626" y="326" text-anchor="end" {M} font-size="28" fill="#5b5b57">Esquema</text>""", "fin": "T.lim-0.3"},
     {"svg": f"""          <g id="e-art">{serr(320, 20, 280)}
            <text x="300" y="70" text-anchor="end" {F} font-weight="700" font-size="30" fill="var(--chart-blue)">MEMPHIS</text>
            <text x="352" y="70" {F} font-weight="700" font-size="30" fill="var(--chart-blue)">ATLANTA</text></g>
          <g id="e-rem"><rect x="40" y="170" width="250" height="110" fill="#ffffff" stroke="var(--chart-blue)" stroke-width="4" />
            <path d="M52 170 V158 M80 170 V158 M108 170 V158 M136 170 V158 M164 170 V158 M192 170 V158 M220 170 V158 M248 170 V158 M276 170 V158" stroke="var(--chart-blue)" stroke-width="4" />
            <text x="165" y="206" text-anchor="middle" {F} font-weight="700" font-size="28" fill="var(--chart-blue)">MEMPHIS</text>
            <text x="165" y="238" text-anchor="middle" {F} font-size="28" fill="var(--chart-blue)">Sector</text>
            <text x="165" y="270" text-anchor="middle" {F} font-size="28" fill="var(--chart-blue)">000.00</text></g>
          <text x="626" y="326" text-anchor="end" {M} font-size="28" fill="#5b5b57">Guía de cartas FAA</text>""", "t": "T.lim"}],
    [("ESPERAS EN RUTA", "cyan", "Ya casi no hacen falta, pero aún hay <b>esperas publicadas</b> para el flujo del tráfico.", "T.inf"),
     ("ESPERA PUBLICADA", "amber", "El controlador puede darte solo la <b>dirección</b> y decir \"según lo publicado\".", "T.si"),
     ("LÍMITE ARTCC", "blue", "Dentado azul, con el <b>nombre de cada centro</b> en su lado.", "T.lim"),
     ("SITIO REMOTO ARTCC", "blue", "Recuadro azul dentado: <b>centro, sector y frecuencia</b>.", "T.sit")],
    ocultos=["#e-pub", "#e-rem"],
    steps=[("pulse", "#e-hold", "T.si+0.4", "425 170"), ("show", "#e-pub", "T.pub"),
           ("pulse", "#e-art", "T.azul", "320 170"), ("show", "#e-rem", "T.sit")],
))

escenas.append(contenido(
    "meteo", "w", "METEOROLOGÍA Y COMUNICACIONES", "Meteo y radio",
    {"met": "las@1", "man": "manual@1-0.2", "hoy": "hoy-0.1", "lin": "línea-0.3", "alg": "algunas-0.2", "a": "blanca-0.3", "man2": "manual@2-0.2", "susp": "suspendieron-0.2"},
    [{"svg": f"""          <g id="w-fsss"><rect x="48" y="78" width="330" height="96" fill="#5b5b57" /></g>
          <rect x="40" y="70" width="330" height="96" fill="#ffffff" stroke="var(--chart-ink)" stroke-width="4" />
          <text x="56" y="108" {F} font-weight="700" font-size="30" {INK}>ALEXANDRIA</text>
          <text x="56" y="150" {F} font-weight="700" font-size="30" {INK}>116.1 AEX</text>
          <text id="w-frq" x="40" y="56" {F} font-weight="700" font-size="28" {INK}>122.35</text>
          <g id="w-a"><circle cx="370" cy="70" r="22" {INK} /><text x="370" y="80" text-anchor="middle" {F} font-weight="700" font-size="28" fill="#ffffff">A</text></g>
          <g id="w-ht">
            <circle cx="470" cy="70" r="22" fill="#5b5b57" /><text x="470" y="80" text-anchor="middle" {F} font-weight="700" font-size="28" fill="#ffffff">H</text>
            <circle cx="540" cy="70" r="22" fill="#5b5b57" /><text x="540" y="80" text-anchor="middle" {F} font-weight="700" font-size="28" fill="#ffffff">T</text>
            <path d="M440 100 L570 40" stroke="#c2410c" stroke-width="6" /></g>
          <g id="w-rco"><text x="420" y="212" {F} font-weight="700" font-size="28" {INK}>122.1R</text>
            <rect x="420" y="224" width="200" height="60" fill="#ffffff" stroke="var(--chart-ink)" stroke-width="2" />
            <text x="520" y="264" text-anchor="middle" {F} font-size="28" {INK}>RCO</text></g>
          <text x="40" y="300" {F} font-size="28" fill="#5b5b57">(ejemplo)</text>"""}],
    [("RADIOAYUDAS EN RUTA", "cyan", "También dan <b>meteorología y comunicaciones</b>.", "T.met"),
     ("RECUADRO SOMBREADO", "dim", "Estación de servicio de vuelo asociada, con sus <b>frecuencias encima</b>.", "T.man"),
     ("ACTUALIZACIÓN", "red", "AFSS → <b>FSS</b>. El recuadro sombreado hoy <b>solo se usa en Alaska</b>.", "T.hoy"),
     ("RCO · LÍNEA FINA", "green", "Punto remoto de comunicaciones con la <b>frecuencia de la estación</b> que lo controla.", "T.lin"),
     ("ASOS / AWOS", "amber", "Una <b>A</b> blanca en círculo negro en la esquina del recuadro.", "T.alg"),
     ("ACTUALIZACIÓN", "red", "<b>HIWAS</b> (H) se suspendió en 2020 y <b>TWEB</b> (T) ya no existe.", "T.man2")],
    ocultos=["#w-fsss", "#w-frq", "#w-a", "#w-ht", "#w-rco"],
    steps=[("show", "#w-fsss", "T.man+0.6"), ("show", "#w-frq", "T.man+1.2"), ("raw", 'tl.to("#w-fsss", { opacity: 0.3, duration: 0.3 }, T.hoy+0.6);'),
           ("show", "#w-rco", "T.lin"), ("show", "#w-a", "T.a"), ("pulse", "#w-a", "T.a+0.4", "370 70"), ("show", "#w-ht", "T.man2+0.4")],
))

escenas.append(cierre("13", "Nuevas tecnologías en cabina",
    f"""        <rect x="20" y="10" width="300" height="120" rx="12" fill="#0b1218" stroke="var(--cyan)" stroke-width="4" />
        <path d="M60 100 L140 60 L220 80 L290 30" stroke="var(--magenta)" stroke-width="4" fill="none" />
        <polygon points="140,48 152,72 128,72" fill="var(--amber)" />
        <rect x="360" y="10" width="200" height="120" rx="14" fill="#0b1218" stroke="var(--green)" stroke-width="4" />
        <text x="460" y="82" text-anchor="middle" {M} font-size="34" fill="var(--green)">EFB</text>""", "nuevas-0.1"))

montar(EP, "12", "INFO DE RUTA", escenas, intro=False)  # entregado antes de la portada
print("EP12 escenas:", [e[0] for e in escenas])
