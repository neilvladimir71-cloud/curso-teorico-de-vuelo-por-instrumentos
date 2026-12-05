"""Genera las escenas del EP15 con tools/escena.py. Ejecutar desde la raíz: python episodios/EP15-carta-aproximacion/build.py"""
import sys
sys.path.insert(0, "tools")
from escena import contenido, gancho, cierre, montar
from carta import Pagina, Toma, carta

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

IL7 = Pagina(EP, "il7", "referencias/cartas-2612/KORL-00305il7.pdf")
FTE = "KORL · d-TPP 2612"
c = IL7.caja
TIT = (255, 38, 378, 66)

# 1) Carta completa con sus seis secciones
escenas.append(carta(
    "iap", "i", "APROXIMACIÓN POR INSTRUMENTOS", "Carta IAP",
    {"carta": "carta@1-0.1", "efe": "efe-0.2", "terps": "terps-0.2", "seis": "seis-0.1", "mg": "margen-0.1", "br": "briefing-0.1",
     "pl": "planta-0.2", "pr": "perfil-0.2", "mi": "mínimos-0.1", "dg": "diagrama-0.1"},
    [Toma("0", IL7, marcas=[("T.mg", (14, 27, 375, 40), "cyan"), ("T.mg+0.2", (14, 554, 375, 588), "cyan"),
                            ("T.br", (16, 39, 375, 138), "amber"), ("T.pl", (16, 139, 375, 357), "green"),
                            ("T.pr", (16, 357, 256, 492), "magenta"), ("T.mi", (16, 492, 375, 554), "violet"),
                            ("T.dg", (256, 357, 375, 492), "coral")])],
    [("T.carta", "cyan", "ILS OR LOC RWY 7 · KORL", "Método para <b>descender y aterrizar</b> con poca visibilidad."),
     ("T.efe", "amber", "CRITERIOS TERPS", "La FAA analiza <b>obstáculos, terreno y radioayudas</b>."),
     ("T.seis", "green", "SEIS SECCIONES", "Margen, briefing, planta, perfil, mínimos y <b>diagrama</b>.")],
    fuente=FTE,
))

# 2) Margen: arriba (ciudad, número AL, fecha juliana) → abajo (enmienda, coordenadas)
escenas.append(carta(
    "margen", "m", "IDENTIFICACIÓN DEL MARGEN", "El margen",
    {"ini": "margen@1-0.1", "las": "las@1-0.1", "orl": "orlando@1-0.1", "en": "en@1-0.1", "num": "número@1-0.1",
     "man": "manual-0.2", "hoy": "hoy-0.1", "cero": "seis@1-0.3", "abajo": "abajo@2-0.1", "coord": "coordenadas-0.1"},
    [Toma("0", IL7, marcas=[("T.ini+0.3", (14, 27, 375, 66), "cyan"), ("T.ini+0.6", (14, 554, 375, 588), "cyan")]),
     Toma("T.las", IL7, (12, 26, 150, 66), marcas=[("T.orl", c("ORLANDO, FLORIDA"))]),
     Toma("T.en", IL7, (130, 26, 260, 50), marcas=[("T.num", IL7.une(c("AL-305"), c("(FAA)")))]),
     Toma("T.man", IL7, (262, 26, 380, 62), marcas=[("T.cero", c("26190"))]),
     Toma("T.abajo", IL7, (12, 552, 140, 580), marcas=[("T.abajo+0.6", IL7.une(c("Amdt 24C"), c("07SEP23")))]),
     Toma("T.coord", IL7, (140, 560, 260, 582), marcas=[("T.coord+0.1", IL7.une(c("28°33"), c("81°20")))], directo=True)],
    [("T.ini", "cyan", "MARGEN", "Arriba y abajo identifica <b>aeropuerto y procedimiento</b>."),
     ("T.las", "amber", "ORDEN EN EL TPP", "Por <b>ciudad</b>, luego aeropuerto y estado: Orlando → <b>O</b>."),
     ("T.en", "green", "NÚMERO DE REFERENCIA", "<b>AL-305 (FAA)</b>: autoridad que lo aprueba."),
     ("T.man", "red", "ACTUALIZACIÓN · FECHA JULIANA", "Hoy arriba: <b>26190</b> = día 190 de 2026."),
     ("T.abajo", "magenta", "MARGEN INFERIOR", "<b>Amdt 24C 07SEP23</b>: enmienda y fecha efectiva."),
     ("T.coord", "magenta", "COORDENADAS", "Del aeropuerto, al centro: <b>28°33′N 81°20′W</b>.")],
    fuente=FTE,
))

# 3) Título: ILS · RWY 7 · "or" en la carta real; los demás formatos como ejemplos
escenas.append(carta(
    "titulo", "t", "TÍTULO DEL PROCEDIMIENTO", "Lee el título",
    {"ini": "título@1-0.1", "rad": "radioayuda-0.1", "si1": "si@1-0.1", "pista": "pista@2-0.1", "si2": "si@2-0.1", "letra": "letra@1-0.1",
     "barra": "barra@1-0.1", "pal": "palabra@1-0.1", "rep": "repetidas-0.4", "hel": "helicóptero-0.1"},
    [Toma("0", IL7),
     Toma("T.rad", IL7, TIT, marcas=[("T.rad+0.8", IL7.une(c("ILS", clip=TIT), c("LOC", clip=TIT))),
                                     ("T.pista", IL7.une(c("RWY", clip=TIT), c("7", clip=TIT))),
                                     ("T.pal", c("or", clip=TIT), "green")])],
    [("T.ini", "cyan", "TÍTULO", "La radioayuda de la <b>guía final</b>: ILS o LOC."),
     ("T.si1", "green", "CURSO ≤ 30° CON LA PISTA", "Lleva el <b>número de pista</b>: aterrizaje directo."),
     ("T.si2", "amber", "OTRO EJEMPLO · VOR-A", "Letra = <b>circulación</b> (&gt; 30° o &gt; 400 ft/NM)."),
     ("T.barra", "magenta", "OTRO EJEMPLO · VOR/DME", "La barra exige <b>los dos equipos</b>."),
     ("T.pal", "green", "\"OR\" EN ESTA CARTA", "ILS <b>or</b> LOC: acepta <b>cualquiera de los dos</b>."),
     ("T.rep", "coral", "OTRO EJEMPLO · ILS Z RWY 28", "Repetidas: letra del <b>final del alfabeto</b>."),
     ("T.hel", "cyan", "OTRO EJEMPLO · COPTER", "Las de helicóptero llevan la palabra <b>COPTER</b>.")],
    fuente=FTE,
))

# 4) Briefing: fila superior → notas → comunicaciones (en orden de uso)
BR = (14, 38, 150, 66)
NOT = (14, 64, 150, 117)
COM1 = (14, 114, 140, 139)
COM2 = (128, 114, 254, 139)
COM3 = (250, 114, 376, 139)
escenas.append(carta(
    "briefing", "b", "BRIEFING DEL PILOTO", "El briefing",
    {"ini": "arriba-0.1", "nav": "radioayuda-0.1", "crs": "curso-0.1", "pista": "datos-0.1", "notas": "notas-0.2",
     "tri": "triángulo-0.1", "uno": "uno-0.1", "na": "ene-0.3", "frq": "frecuencias-0.2", "orden": "orden-0.1"},
    [Toma("0", IL7),
     Toma("T.nav-0.4", IL7, BR, marcas=[("T.nav+0.6", IL7.une(c("LOC", clip=BR), c("109.9", clip=BR))),
                                    ("T.crs", c("073°", clip=BR)),
                                    ("T.pista", IL7.une(c("Rwy", clip=BR), c("113", clip=BR)))]),
     Toma("T.notas", IL7, NOT, marcas=[("T.tri", (19, 76.5, 33.5, 86.5)), ("T.uno", (18, 87, 32.5, 97))]),
     Toma("T.frq", IL7, COM1, marcas=[("T.frq+0.8", c("127.25")), ("T.frq+1.4", IL7.une(c("119.4"), c("125.225")))]),
     Toma("T.orden-0.2", IL7, COM2, directo=True, dur=0.7, marcas=[("T.orden+0.4", c("118.7"))]),
     Toma("T.orden+1.2", IL7, COM3, directo=True, dur=0.7, marcas=[("T.orden+1.7", c("121.4")), ("T.orden+2.2", c("122.95"))])],
    [("T.ini", "cyan", "BRIEFING DEL PILOTO", "LOC <b>109.9</b>, curso <b>073°</b> y datos de pista."),
     ("T.notas", "cyan", "NOTAS", "Restricciones y avisos del procedimiento."),
     ("T.tri", "amber", "TRIÁNGULO CON T", "Mínimos de <b>despegue</b> no estándar."),
     ("T.uno", "amber", "TRIÁNGULO CON A", "Mínimos de <b>alternativa</b> no estándar."),
     ("T.na", "red", "A NA (NO EN ESTA CARTA)", "<b>No autorizado</b> como alternativa."),
     ("T.frq", "green", "COMUNICACIONES", "ATIS → APP → TORRE → GND: <b>en orden de uso</b>.")],
    fuente=FTE,
))

escenas.append(cierre("16", "La vista en planta",
    f"""        <rect x="20" y="10" width="300" height="120" fill="#ffffff" stroke="var(--green)" stroke-width="4" />
        <path d="M50 110 L170 50 L300 50" stroke="var(--magenta)" stroke-width="4" fill="none" />
        <polygon points="170,38 182,60 158,60" fill="var(--chart-ink)" />
        <circle cx="300" cy="50" r="10" fill="none" stroke="var(--chart-ink)" stroke-width="4" />
        <rect x="360" y="10" width="200" height="120" rx="14" fill="#0b1218" stroke="var(--amber)" stroke-width="4" />
        <text x="460" y="82" text-anchor="middle" {M} font-size="34" fill="var(--amber)">PLAN</text>""", "vista-0.1"))

montar(EP, "15", "CARTA IAP", escenas)
print("EP15 escenas:", [e[0] for e in escenas])
