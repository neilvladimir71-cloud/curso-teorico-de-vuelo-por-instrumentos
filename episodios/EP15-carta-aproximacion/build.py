"""Genera las escenas del EP15 con tools/escena.py. Ejecutar desde la raíz: python episodios/EP15-carta-aproximacion/build.py"""
import sys
sys.path.insert(0, "tools")
from escena import contenido, gancho, cierre, montar

EP = "episodios/EP15-carta-aproximacion"
INK = 'fill="var(--chart-ink)"'
F = 'font-family="Inter, sans-serif"'
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'
GRIS = 'fill="#5b5b57"'
ST = 'stroke="var(--chart-ink)" stroke-width="3"'


def tri(x, y, letra, na=False):
    s = (f'<polygon points="{x},{y - 26} {x + 26},{y + 20} {x - 26},{y + 20}" {INK} />'
         f'<text x="{x}" y="{y + 15}" text-anchor="middle" {F} font-weight="700" font-size="28" fill="#ffffff">{letra}</text>')
    if na:
        s += f'<text x="{x + 34}" y="{y + 18}" {F} font-weight="700" font-size="30" {INK}>NA</text>'
    return s


def seccion(id_, x, y, w, h, color, texto):
    return (f'<g id="{id_}"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" stroke="var(--chart-ink)" stroke-width="2" />'
            f'<text x="{x + w / 2:.0f}" y="{y + h / 2 + 10:.0f}" text-anchor="middle" {F} font-weight="700" font-size="28" fill="#05080b">{texto}</text></g>')


escenas = []

escenas.append(gancho(
    "15", "La carta IAP", "Margen · Briefing · Títulos",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#f4efe1" />
          {seccion("g-m", 10, 8, 620, 34, "#d9d4c4", "MARGEN")}
          {seccion("g-b", 10, 48, 620, 56, "var(--cyan)", "BRIEFING DEL PILOTO")}
          <rect x="10" y="110" width="620" height="140" fill="#ffffff" stroke="var(--chart-ink)" stroke-width="2" />
          <path d="M60 220 L250 160 L420 160" stroke="var(--magenta)" stroke-width="5" fill="none" />
          <text x="520" y="190" text-anchor="middle" {F} font-size="28" {GRIS}>planta</text>
          <rect x="10" y="256" width="620" height="40" fill="#ffffff" stroke="var(--chart-ink)" stroke-width="2" />
          <text x="320" y="286" text-anchor="middle" {F} font-size="28" {GRIS}>perfil · mínimos</text>
          <text x="626" y="330" text-anchor="end" {M} font-size="28" fill="#5b5b57">Esquema</text>""",
    "Cap. 1 · IAP Charts · pág. 1-12 a 1-16",
    {"carta": "carta-0.1", "ep": "episodio-0.05", "sub": "margen-0.1"},
    steps=[("pulse", "#g-m", "T.sub", "320 25"), ("pulse", "#g-b", "T.sub+0.7", "320 76")],
))

escenas.append(contenido(
    "iap", "i", "APROXIMACIÓN POR INSTRUMENTOS", "Carta IAP",
    {"carta": "carta@1-0.1", "efe": "efe-0.2", "terps": "terps-0.2", "seis": "seis-0.1", "mg": "margen-0.1", "br": "briefing-0.1",
     "pl": "planta-0.2", "pr": "perfil-0.2", "mi": "mínimos-0.1", "dg": "diagrama-0.1"},
    [{"svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#f4efe1" />
          <rect x="10" y="6" width="620" height="34" fill="none" stroke="#5b5b57" stroke-width="2" stroke-dasharray="8 6" /><rect x="10" y="46" width="620" height="50" fill="none" stroke="#5b5b57" stroke-width="2" stroke-dasharray="8 6" /><rect x="10" y="102" width="620" height="104" fill="none" stroke="#5b5b57" stroke-width="2" stroke-dasharray="8 6" /><rect x="10" y="212" width="620" height="50" fill="none" stroke="#5b5b57" stroke-width="2" stroke-dasharray="8 6" /><rect x="10" y="268" width="380" height="64" fill="none" stroke="#5b5b57" stroke-width="2" stroke-dasharray="8 6" /><rect x="400" y="268" width="230" height="64" fill="none" stroke="#5b5b57" stroke-width="2" stroke-dasharray="8 6" />
          {seccion("i-mg", 10, 6, 620, 34, "#d9d4c4", "1 · Margen")}
          {seccion("i-br", 10, 46, 620, 50, "var(--cyan)", "2 · Briefing y notas")}
          {seccion("i-pl", 10, 102, 620, 104, "var(--green)", "3 · Vista en planta")}
          {seccion("i-pr", 10, 212, 620, 50, "var(--magenta)", "4 · Vista de perfil")}
          {seccion("i-mi", 10, 268, 380, 64, "var(--amber)", "5 · Mínimos")}
          {seccion("i-dg", 400, 268, 230, 64, "var(--coral)", "6 · Aeropuerto")}
          <g id="i-tp"><rect x="200" y="120" width="240" height="80" rx="12" fill="#0b1218" />
            <text x="320" y="172" text-anchor="middle" {M} font-size="36" fill="var(--amber)">TERPS</text></g>"""}],
    [("CARTA IAP", "cyan", "Método para <b>descender y aterrizar</b> con poca visibilidad.", "T.carta"),
     ("CRITERIOS TERPS", "amber", "La FAA analiza <b>obstáculos, terreno y radioayudas</b>.", "T.efe"),
     ("SEIS SECCIONES", "green", "Margen, briefing, planta, perfil, mínimos y <b>diagrama</b>.", "T.seis")],
    ocultos=["#i-mg", "#i-br", "#i-pl", "#i-pr", "#i-mi", "#i-dg", "#i-tp"],
    steps=[("show", "#i-tp", "T.efe"), ("hide", "#i-tp", "T.seis"), ("show", "#i-mg", "T.mg"), ("show", "#i-br", "T.br"),
           ("show", "#i-pl", "T.pl"), ("show", "#i-pr", "T.pr"), ("show", "#i-mi", "T.mi"), ("show", "#i-dg", "T.dg")],
))

escenas.append(contenido(
    "margen", "m", "IDENTIFICACIÓN DEL MARGEN", "El margen",
    {"ini": "margen@1-0.1", "las": "las@1-0.1", "orl": "orlando@1-0.1", "en": "en@1-0.1", "num": "número@1-0.1",
     "man": "manual-0.2", "hoy": "hoy-0.1", "cero": "cero@1-0.1", "abajo": "abajo@2-0.1", "coord": "coordenadas-0.1"},
    [{"svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#f4efe1" />
          <g id="m-top">
            <text id="m-al" x="230" y="40" text-anchor="middle" {M} font-size="28" {INK}>AL-18 (FAA)</text>
            <text id="m-jul" x="626" y="40" text-anchor="end" {M} font-size="28" fill="#c2410c">05300</text>
            <text x="626" y="82" text-anchor="end" {F} font-weight="700" font-size="34" {INK}>ILS RWY 7</text>
            <text x="626" y="118" text-anchor="end" {F} font-weight="700" font-size="28" {INK}>ORLANDO EXECUTIVE (ORL)</text>
            <line x1="10" y1="134" x2="630" y2="134" {ST} /></g>
          <rect x="10" y="142" width="620" height="60" fill="#ffffff" stroke="#5b5b57" stroke-width="2" stroke-dasharray="8 6" />
          <text x="320" y="182" text-anchor="middle" {F} font-size="28" {GRIS}>… carta (ejemplo de formato) …</text>
          <g id="m-bot"><line x1="10" y1="210" x2="630" y2="210" {ST} />
            <text id="m-cd" x="14" y="246" {F} font-weight="700" font-size="28" {INK}>ORLANDO, FLORIDA</text>
            <text id="m-am" x="14" y="282" {M} font-size="28" fill="#c2410c">Amdt 2  15OCT26</text>
            <text x="626" y="246" text-anchor="end" {F} font-weight="700" font-size="28" {INK}>ILS RWY 7</text>
            <text x="626" y="282" text-anchor="end" {F} font-size="28" {INK}>ORLANDO EXEC (ORL)</text>
            <text id="m-co" x="320" y="326" text-anchor="middle" {M} font-size="28" {INK}>28°33'N-81°20'W</text></g>"""}],
    [("MARGEN", "cyan", "Arriba y abajo identifica <b>aeropuerto y procedimiento</b>.", "T.ini"),
     ("ORDEN EN EL TPP", "amber", "Por <b>ciudad</b>, luego aeropuerto y estado: Orlando → <b>O</b>.", "T.las"),
     ("NÚMERO AL", "green", "Referencia FAA con la <b>autoridad que aprueba</b>.", "T.en"),
     ("ACTUALIZACIÓN", "red", "Fecha juliana <b>arriba</b>: 05300 = día 300 de 2005.", "T.man"),
     ("MARGEN INFERIOR", "magenta", "<b>Enmienda</b> con fecha efectiva y, al centro, <b>coordenadas</b>.", "T.abajo")],
    ocultos=["#m-bot", "#m-co"],
    steps=[("show", "#m-bot", "T.ini+1.2"), ("pulse", "#m-cd", "T.orl", "120 240"), ("pulse", "#m-al", "T.num", "230 32"),
           ("pulse", "#m-jul", "T.cero", "580 32"), ("pulse", "#m-am", "T.abajo+0.6", "120 276"), ("show", "#m-co", "T.coord")],
))


def fila(i, id_, titulo, nota, color):
    y = 6 + i * 56
    return (f'<g id="{id_}"><rect x="10" y="{y}" width="620" height="50" rx="8" fill="#0b1218" stroke="{color}" stroke-width="3" />'
            f'<text x="26" y="{y + 36}" {M} font-size="28" fill="{color}">{titulo}</text>'
            f'<text x="614" y="{y + 36}" text-anchor="end" {F} font-size="28" fill="#e9eef2">{nota}</text></g>')


escenas.append(contenido(
    "titulo", "t", "TÍTULO DEL PROCEDIMIENTO", "Lee el título",
    {"ini": "título@1-0.1", "si1": "si@1-0.1", "si2": "si@2-0.1", "letra": "letra@1-0.1", "barra": "barra@1-0.1",
     "pal": "palabra@1-0.1", "rep": "repetidas-0.4", "z": "zeta-0.6", "hel": "helicóptero-0.1", "cop": "copter-0.2"},
    [{"kind": "panel", "svg": f"""          {fila(0, "t-1", "ILS RWY 28", "directa ≤ 30°", "var(--green)")}
          {fila(1, "t-2", "VOR-A", "circulación", "var(--amber)")}
          {fila(2, "t-3", "VOR/DME RWY 31", "ambos", "var(--magenta)")}
          {fila(3, "t-4", "VOR or GPS RWY 15", "cualquiera", "var(--violet)")}
          {fila(4, "t-5", "ILS Z RWY 28", "repetida", "var(--coral)")}
          {fila(5, "t-6", "COPTER LOC/DME 25L", "helicóptero", "var(--cyan)")}"""}],
    [("TÍTULO", "cyan", "Sale de la radioayuda que da la <b>guía en la final</b>.", "T.ini"),
     ("CURSO ≤ 30° CON LA PISTA", "green", "Número de pista: <b>aterrizaje directo</b>.", "T.si1"),
     ("LETRA · CIRCULACIÓN", "amber", "Curso &gt; 30° o descenso &gt; <b>400 ft/NM</b>.", "T.si2"),
     ("BARRA ( / )", "magenta", "Exige <b>los dos equipos</b>.", "T.barra"),
     ("PALABRA \"OR\"", "violet", "Acepta <b>cualquiera de los dos</b>.", "T.pal"),
     ("REPETIDAS", "coral", "Letra del final del alfabeto: <b>ILS Z</b>.", "T.rep"),
     ("HELICÓPTERO", "cyan", "Llevan la palabra <b>COPTER</b>.", "T.hel")],
    ocultos=["#t-1", "#t-2", "#t-3", "#t-4", "#t-5", "#t-6"],
    steps=[("show", "#t-1", "T.si1+0.6"), ("show", "#t-2", "T.letra"), ("show", "#t-3", "T.barra"), ("show", "#t-4", "T.pal"),
           ("show", "#t-5", "T.z"), ("show", "#t-6", "T.cop")],
))

escenas.append(contenido(
    "briefing", "b", "BRIEFING DEL PILOTO", "El briefing",
    {"ini": "arriba-0.1", "nav": "radioayuda-0.1", "crs": "curso-0.1", "pista": "datos-0.1", "notas": "notas-0.2",
     "tri": "triángulo-0.1", "uno": "uno-0.1", "na": "ene-0.3", "frq": "frecuencias-0.2", "orden": "orden-0.1"},
    [{"svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#f4efe1" />
          <g id="b-nav"><rect x="10" y="8" width="200" height="90" fill="#ffffff" {ST} />
            <text x="22" y="44" {F} font-size="28" {GRIS}>LOC I-XXX</text><text x="22" y="82" {M} font-size="30" {INK}>109.9</text></g>
          <g id="b-crs"><rect x="220" y="8" width="200" height="90" fill="#ffffff" {ST} />
            <text x="232" y="44" {F} font-size="28" {GRIS}>APP CRS</text><text x="232" y="82" {M} font-size="30" {INK}>070°</text></g>
          <g id="b-rwy"><rect x="430" y="8" width="200" height="90" fill="#ffffff" {ST} />
            <text x="442" y="44" {F} font-size="28" {GRIS}>Rwy Idg</text><text x="442" y="82" {M} font-size="30" {INK}>6004</text></g>
          <g id="b-not"><rect x="10" y="106" width="620" height="90" fill="#ffffff" {ST} />
            <g id="b-t">{tri(60, 152, "T")}</g>
            <g id="b-a">{tri(170, 152, "A")}</g>
            <g id="b-na">{tri(280, 152, "A", True)}</g>
            <text x="620" y="164" text-anchor="end" {F} font-size="28" {GRIS}>Notas</text></g>
          <g id="b-f1"><rect x="10" y="204" width="148" height="96" fill="#ffffff" {ST} /><text x="22" y="240" {F} font-size="28" {GRIS}>ATIS</text><text x="22" y="282" {M} font-size="26" {INK}>127.25</text></g>
          <g id="b-f2"><rect x="167" y="204" width="148" height="96" fill="#ffffff" {ST} /><text x="179" y="240" {F} font-size="28" {GRIS}>APP</text><text x="179" y="282" {M} font-size="26" {INK}>121.1</text></g>
          <g id="b-f3"><rect x="324" y="204" width="148" height="96" fill="#ffffff" {ST} /><text x="336" y="240" {F} font-size="28" {GRIS}>TWR</text><text x="336" y="282" {M} font-size="26" {INK}>118.7</text></g>
          <g id="b-f4"><rect x="481" y="204" width="149" height="96" fill="#ffffff" {ST} /><text x="493" y="240" {F} font-size="28" {GRIS}>GND</text><text x="493" y="282" {M} font-size="26" {INK}>121.4</text></g>
          <text x="626" y="332" text-anchor="end" {M} font-size="28" fill="#5b5b57">Datos de ejemplo</text>"""}],
    [("BRIEFING DEL PILOTO", "cyan", "Radioayuda, frecuencia, <b>curso final</b> y datos de pista.", "T.ini"),
     ("TRIÁNGULO CON T", "amber", "Mínimos de <b>despegue</b> no estándar.", "T.tri"),
     ("TRIÁNGULO CON A", "amber", "Mínimos de <b>alternativa</b> no estándar.", "T.uno"),
     ("A NA", "red", "<b>No autorizado</b> como alternativa.", "T.na"),
     ("COMUNICACIONES", "green", "En el <b>orden en que las usarás</b> en la aproximación.", "T.frq")],
    ocultos=["#b-t", "#b-a", "#b-na", "#b-f1", "#b-f2", "#b-f3", "#b-f4"],
    steps=[("pulse", "#b-nav", "T.nav", "110 53"), ("pulse", "#b-crs", "T.crs", "320 53"), ("pulse", "#b-rwy", "T.pista", "530 53"),
           ("pulse", "#b-not", "T.notas", "320 151"), ("show", "#b-t", "T.tri"), ("show", "#b-a", "T.uno"), ("show", "#b-na", "T.na"),
           ("show", "#b-f1", "T.orden"), ("show", "#b-f2", "T.orden+0.4"), ("show", "#b-f3", "T.orden+0.8"), ("show", "#b-f4", "T.orden+1.2")],
))

escenas.append(cierre("16", "La vista en planta",
    f"""        <rect x="20" y="10" width="300" height="120" fill="#ffffff" stroke="var(--green)" stroke-width="4" />
        <path d="M50 110 L170 50 L300 50" stroke="var(--magenta)" stroke-width="4" fill="none" />
        <polygon points="170,38 182,60 158,60" fill="var(--chart-ink)" />
        <circle cx="300" cy="50" r="10" fill="none" stroke="var(--chart-ink)" stroke-width="4" />
        <rect x="360" y="10" width="200" height="120" rx="14" fill="#0b1218" stroke="var(--amber)" stroke-width="4" />
        <text x="460" y="82" text-anchor="middle" {M} font-size="34" fill="var(--amber)">PLAN</text>""", "vista-0.1"))

montar(EP, "15", "CARTA IAP", escenas, intro=False)  # entregado antes de la portada
print("EP15 escenas:", [e[0] for e in escenas])
