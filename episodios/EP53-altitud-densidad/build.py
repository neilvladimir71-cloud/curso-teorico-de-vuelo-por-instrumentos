"""Genera las escenas del EP53 (altitud de densidad) con tools/escena.py y tools/carta.py.
Regla de recursos (2026-12-16): primero el original del manual (págs. 4-5 y 4-6, Fig. 4-7) y los dibujos ENCIMA de él.
Ejecutar desde la raíz: python episodios/EP53-altitud-densidad/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M, avion_lateral

EP = "episodios/EP53-altitud-densidad"
PDF = "../curso-vuelo-instrumentos.pdf"
F45, F46 = "FAA-H-8083-15B · pág. 4-5", "FAA-H-8083-15B · pág. 4-6"
P45 = Pagina(EP, "pag4-5", PDF, 81)
P46 = Pagina(EP, "pag4-6", PDF, 82)
BG = "#0b1a2a"
DA = (321, 532, 561, 709)            # sección "Density Altitude" en la pág. 4-5 (pt)
KOCH = (62, 84, 258, 328)            # Figura 4-7 completa (pt)
REGLA = (36, 343, 276, 442)          # párrafo de los 120 ft por °C (pág. 4-6)


def svg(cuerpo, h=420):
    return f'<svg viewBox="0 0 640 {h}" width="640" height="{h}"><rect x="0" y="0" width="640" height="{h}" fill="{BG}" />{cuerpo}</svg>'


def txt(x, y, s, col="var(--ink)", anchor="start", id_="", size=28):
    i = f'id="{id_}" ' if id_ else ""
    return f'<text {i}x="{x}" y="{y}" text-anchor="{anchor}" {M} font-size="{size}" fill="{col}">{s}</text>'


def ver(sel, t, dur=0.35):
    return f'tl.fromTo("{sel}", {{ opacity: 0 }}, {{ opacity: 1, duration: {dur} }}, {t});'


def ocultar(*sels):
    return f'tl.set({list(sels)!r}, {{ opacity: 0 }}, 0);'.replace("'", '"')


escenas = []

# 0) Gancho: el mismo avión, carrera corta en la mañana fría y larga en la tarde de calor
pista = ""
for i, (nom, col, largo, k) in enumerate([("MAÑANA FRÍA", "var(--cyan)", 220, "f"), ("TARDE DE CALOR", "var(--red)", 450, "c")]):
    y = 120 + i * 160
    pista += (txt(30, y - 64, nom, col)
              + f'<rect x="20" y="{y + 18}" width="600" height="14" rx="4" fill="#3a4a5a" />'
              + avion_lateral(f"g-av{k}", 110, y, "#1b2a3a", 0.55)
              + f'<path id="g-fl{k}" d="M120 {y + 46} L{120 + largo} {y + 46}" stroke="{col}" stroke-width="8" stroke-linecap="round" />'
              + f'<path d="M{108 + largo} {y + 36} L{126 + largo} {y + 46} L{108 + largo} {y + 56} Z" fill="{col}" id="g-pu{k}" />')
escenas.append(gancho(
    "53", "Altitud de densidad", "Calor, altura y rendimiento", pista,
    "Cap. 4 · Density Altitude · págs. 4-5 y 4-6",
    {"ep": "episodio-0.05", "sub": "densidad-0.2", "cal": "calor-0.2", "fri": "fría-0.2"},
    steps=[("raw", 'tl.fromTo("#g-flc", { strokeDasharray: 460, strokeDashoffset: 460 }, { strokeDashoffset: 0, duration: 1.0, ease: "power1.in" }, T.cal);'),
           ("raw", 'tl.fromTo("#g-flf", { strokeDasharray: 230, strokeDashoffset: 230 }, { strokeDashoffset: 0, duration: 0.6, ease: "power1.in" }, T.fri);')],
    cap=4,
))

# 1) Definición, sobre el texto original de la pág. 4-5
escenas.append(carta(
    "definicion", "d", "PÁG. 4-5 · DENSITY ALTITUDE", "Qué es",
    {"ant": "anterior-0.2", "cor": "corregida-0.3", "tem": "temperatura-0.2", "atm": "atmósfera-0.3", "mis": "mismo-0.2"},
    [Toma("0", P45),
     Toma("T.ant", P45, DA, zmax=2.4, marcas=[("T.cor", P45.caja("pressure altitude corrected for nonstandard"), "amber"),
                                               ("T.atm", P45.caja("vertical distance above sea level in the"), "cyan"),
                                               ("T.mis", P45.caja("a given density is to be found"), "cyan")])],
    notas=[("T.ant", "cyan", "EP 52", "Vimos la <b>altitud de presión</b>."),
           ("T.cor", "amber", "ALTITUD DE DENSIDAD", "Altitud de presión <b>corregida por temperatura</b> no estándar."),
           ("T.atm", "cyan", "DICHO DE OTRA FORMA", "La altura de la <b>ISA</b> donde está <b>el mismo aire</b> que tienes hoy.")],
    fuente=F45,
))

# 2) Rendimiento: más densidad → DA baja → rinde más (y al revés). Avión y helicóptero.
heli = ('<g id="r-he"><g transform="translate(470 300) scale(0.62)">'
        '<path d="M-40 -30 Q30 -50 70 -10 Q80 20 40 30 L-40 30 Q-60 0 -40 -30 Z" fill="var(--ink)" />'
        '<path d="M30 -30 Q62 -20 70 -6 L36 -6 Z" fill="#3b5a7a" />'
        '<path d="M-50 -10 L-190 -4 L-190 4 L-50 12 Z" fill="var(--ink)" /><path d="M-190 -4 L-200 -40 L-186 -40 L-180 0 Z" fill="var(--ink)" />'
        '<path d="M-4 -40 L-4 -58 L6 -58 L6 -40 Z" fill="var(--ink)" /><rect x="-170" y="-64" width="340" height="7" rx="3" fill="var(--ink)" />'
        '<path d="M-30 30 L-36 48 M30 30 L36 48 M-60 48 L70 48" stroke="var(--ink)" stroke-width="6" stroke-linecap="round" /></g></g>')
ambos = svg(txt(320, 70, "VALE PARA LOS DOS", "var(--amber)", "middle", size=34)
            + avion_lateral("r-av", 170, 300, "var(--ink)", 1.0) + heli
            + txt(170, 390, "AVIÓN", "var(--cyan)", "middle") + txt(470, 390, "HELICÓPTERO", "var(--cyan)", "middle"))
escenas.append(carta(
    "rendimiento", "r", "PÁG. 4-5 · RENDIMIENTO", "Rendimiento",
    {"imp": "importante-0.2", "den": "denso@1-0.2", "mas": "más@2-0.2", "men": "menos@1-0.2", "sub": "sube-0.2",
     "aer": "aeropuerto-0.3", "avi": "esto-0.3"},
    [Toma("0", P45, DA, zmax=2.4, marcas=[("T.den", P45.caja("As the density of the air increases (lower"), "green"),
                                           ("T.mas", P45.caja("aircraft performance increases"), "green"),
                                           ("T.men", P45.caja("as air density decreases (higher density altitude)"), "red"),
                                           ("T.sub", P45.caja("performance decreases"), "red")])],
    notas=[("T.den", "green", "AIRE MÁS DENSO", "Altitud de densidad <b>más baja</b> → la aeronave <b>rinde más</b>."),
           ("T.men", "red", "AIRE MENOS DENSO", "Altitud de densidad <b>más alta</b> → <b>rinde menos</b>, en el mismo aeropuerto."),
           ("T.avi", "cyan", "AVIÓN Y HELICÓPTERO", "El manual no los distingue aquí: <b>vale para ambos</b>.")],
    fuente=F45,
    paneles=[("r-dib", ambos, "T.avi-0.3", None)],
))

# 3) Día estándar: PA = DA; se usa para el rendimiento
escenas.append(carta(
    "estandar", "e", "PÁG. 4-5 · DÍA ESTÁNDAR", "Día estándar",
    {"est": "estándar-0.2", "coi": "coinciden-0.3", "nun": "nunca-0.2", "ren": "rendimiento-0.3"},
    [Toma("0", P45, DA, zmax=2.4, marcas=[("T.coi", P45.caja("standard conditions, pressure altitude and density altitude"), "cyan"),
                                           ("T.ren", P45.caja("Density altitude is used in calculating aircraft"), "amber")])],
    notas=[("T.est", "cyan", "SOLO EN UN DÍA ISA", "Altitud de presión = <b>altitud de densidad</b>."),
           ("T.nun", "amber", "CASI NUNCA PASA", "Por eso la <b>altitud de densidad</b> se usa para calcular el <b>rendimiento</b>.")],
    fuente=F45,
))

# 4) Carta de Koch: Figura 4-7 ORIGINAL; se repasa encima su recta de ejemplo (100 °F → 6,000 ft)
A, B = (92.5, 163.8), (212.5, 247.0)          # extremos de la recta roja original (pt)
XC = 174.0                                     # eje de las escalas centrales (pt)
YC = A[1] + (XC - A[0]) / (B[0] - A[0]) * (B[1] - A[1])
LARGO = ((B[0] - A[0]) ** 2 + (B[1] - A[1]) ** 2) ** 0.5
sobre_koch = (
    f'<line id="k-rec" x1="{A[0]}" y1="{A[1]}" x2="{B[0]}" y2="{B[1]}" stroke="#ffb020" stroke-width="3.2" stroke-linecap="round" opacity="0.85" />'
    f'<circle id="k-ta" cx="{A[0]}" cy="{A[1]}" r="4.2" fill="none" stroke="#22d3ee" stroke-width="1.6" />'
    f'<circle id="k-tb" cx="{B[0]}" cy="{B[1]}" r="4.2" fill="none" stroke="#22d3ee" stroke-width="1.6" />'
    f'<circle id="k-tc" cx="{XC}" cy="{YC:.1f}" r="4.2" fill="#ffb020" fill-opacity="0.35" stroke="#ffb020" stroke-width="1.6" />')
escenas.append(carta(
    "koch", "k", "FIG. 4-7 · CARTA DE KOCH", "Carta de Koch",
    {"cal": "calcula-0.2", "com": "computador-0.2", "coc": "coc-0.3", "une": "unes-0.2", "rec": "recta-0.2",
     "tem": "temperatura-0.2", "aer": "aeropuerto-0.3", "lee": "lees-0.2", "ala": "alarga-0.3", "baj": "baja-0.3"},
    [Toma("0", P46, (36, 40, 280, 330), zmax=2.4, marcas=[("T.com", P46.caja("a flight computer with a density altitude"), "cyan")]),
     Toma("T.coc", P46, KOCH, zmax=2.4, marcas=[("T.une", P46.caja("CONNECT"), "amber"),
                                                 ("T.tem", P46.caja("100", n=1), "cyan"),
                                                 ("T.aer", P46.caja("Airport pressure altitude"), "cyan")]),
     Toma("T.lee", P46, (140, 170, 212, 285), directo=True, marcas=[("T.ala", P46.caja("Add this percent to your"), "amber"),
                                                                     ("T.baj", P46.caja("Percent decrease"), "green")])],
    notas=[("T.com", "cyan", "DOS FORMAS", "Un <b>computador de vuelo</b> o la <b>carta de Koch</b>."),
           ("T.une", "amber", "EJEMPLO DE LA FIGURA", "Recta de <b>100 °F</b> a <b>6,000 ft</b>. La escala de temperatura va en <b>°F</b>."),
           ("T.lee", "green", "LEES DOS COSAS", "<b>+ %</b> de carrera de despegue y <b>− %</b> de régimen de ascenso.")],
    fuente=F46,
    sobre={"pag4-6": sobre_koch},
    extra_js=[ocultar("#k-rec", "#k-ta", "#k-tb", "#k-tc"),
              f'tl.fromTo("#k-rec", {{ opacity: 0.85, strokeDasharray: {LARGO:.1f}, strokeDashoffset: {LARGO:.1f} }}, '
              f'{{ strokeDashoffset: 0, duration: 1.4, ease: "power1.inOut" }}, T.rec);',
              ver("#k-ta", "T.tem"), ver("#k-tb", "T.aer"), ver("#k-tc", "T.lee+0.6"),
              'tl.fromTo("#k-tc", { scale: 1 }, { scale: 1.6, transformOrigin: "50% 50%", duration: 0.3, yoyo: true, repeat: 3 }, T.ala);'],
))

# 5) Regla rápida: 120 ft por cada °C sobre la ISA
escenas.append(carta(
    "regla", "g", "PÁG. 4-6 · SIN CARTA", "El atajo",
    {"car": "carta-0.2", "ata": "atajo-0.2", "cie": "ciento-0.2"},
    [Toma("0", P46, REGLA, zmax=2.4, marcas=[("T.car", P46.caja("If a chart is not available"), "cyan"),
                                              ("T.cie", P46.caja("adding 120 feet for every degree Celsius above the ISA"), "amber")])],
    notas=[("T.ata", "amber", "SIN CARTA", "Suma <b>120 ft por cada °C</b> por encima de la <b>ISA</b>.")],
    fuente=F46,
))

# 6) Ejemplo numérico del manual, marcado sobre el párrafo original
barras = svg(
    '<line x1="40" y1="380" x2="600" y2="380" stroke="var(--ink)" stroke-width="4" />'
    + '<rect id="x-b1" x="110" y="200" width="150" height="180" fill="var(--cyan)" />'
    + '<rect id="x-b2" x="380" y="143" width="150" height="237" fill="var(--amber)" />'
    + txt(185, 186, "3,000 ft", "var(--cyan)", "middle") + txt(455, 129, "4,320 ft", "var(--amber)", "middle")
    + txt(185, 414, "PRESIÓN", "var(--ink)", "middle") + txt(455, 414, "DENSIDAD", "var(--ink)", "middle")
    + txt(320, 60, "RINDE COMO A +1,320 ft", "var(--red)", "middle", id_="x-tx"))
escenas.append(carta(
    "ejemplo", "x", "PÁG. 4-6 · EJEMPLO", "Ejemplo",
    {"tre": "tres@1-0.2", "pre": "predice-0.2", "nue": "nueve-0.2", "vei": "veinte@1-0.2", "onc": "once@1-0.2",
     "da": "da-0.2", "sum": "súmalos-0.2", "cua": "cuatro-0.2", "ren": "rendir-0.3"},
    [Toma("0", P46, REGLA, zmax=2.4, marcas=[("T.tre", P46.caja("3,000 feet PA"), "cyan"),
                                              ("T.nue", P46.caja("prediction is 9", n=1), "cyan"),
                                              ("T.vei", P46.caja("actual temperature is 20"), "red"),
                                              ("T.onc", P46.caja("(11 °C more"), "red"),
                                              ("T.da", P46.caja("1,320", n=1), "amber"),
                                              ("T.cua", P46.caja("4,320 feet", n=1), "amber")])],
    notas=[("T.tre", "cyan", "3,000 FT DE ALTITUD DE PRESIÓN", "La ISA predice <b>15 − 6 = 9 °C</b>."),
           ("T.vei", "red", "HOY HACE 20 °C", "Son <b>11 °C</b> de más → <b>11 × 120 = 1,320 ft</b>."),
           ("T.sum", "amber", "ALTITUD DE DENSIDAD", "<b>3,000 + 1,320 = 4,320 ft</b>.")],
    fuente=F46,
    paneles=[("x-dib", barras, "T.ren-0.2", None)],
    extra_js=['tl.from("#x-b2", { scaleY: 0.76, svgOrigin: "455 380", duration: 0.9, ease: "power2.out" }, T.ren+0.2);',
              ocultar("#x-tx"), ver("#x-tx", "T.ren+0.8")],
))

# 7) Repaso
rep = (f'<rect x="0" y="0" width="640" height="340" fill="{BG}" />'
       + '<g id="r2-a">' + txt(40, 80, "CALOR Y ALTURA", "var(--ink)") + txt(40, 130, "DA ↑ · RINDE MENOS", "var(--red)", size=40) + "</g>"
       + '<g id="r2-b">' + txt(40, 220, "ATAJO", "var(--ink)") + txt(40, 270, "+120 ft por °C sobre ISA", "var(--amber)", size=38) + "</g>")
escenas.append(contenido(
    "repaso", "q", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "ata": "atajo-0.3"},
    [{"kind": "panel", "svg": rep}],
    [("ALTITUD DE DENSIDAD", "amber", "La base para calcular el <b>rendimiento</b>.", "T.ini+0.3")],
    steps=[("raw", ocultar("#r2-b")), ("show", "#r2-b", "T.ata")],
))

escenas.append(cierre("54", "Sustentación y cabeceo/potencia",
    f'        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--amber)" stroke-width="4" />\n'
    f'        {txt(320, 82, "SUSTENTACIÓN · AOA", "var(--amber)", "middle")}', "sustentación-0.1"))

montar(EP, "53", "Aerodinámica", escenas)
print("EP53 escenas:", [e[0] for e in escenas])
