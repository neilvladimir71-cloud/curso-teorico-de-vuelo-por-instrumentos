"""Video EXTRA del curso: la temperatura ISA (de dónde sale, cómo se calcula y dónde está la temperatura real).
Pedido por el usuario el 2026-12-16: muy claro, "con chapitas" (una idea por escena, cifras grandes).
Originales primero: pág. 4-5 (ISA, altímetro en 29.92) y pág. 4-6 (atajo de 120 ft) con resaltados; dibujo propio solo para
la escalera de temperaturas, las fuentes (ATIS/METAR/AWOS/ASOS), el METAR de ejemplo, el OAT, el altímetro y la comparación.
Ejecutar desde la raíz: python episodios/EXTRA-ISA/build.py"""
import sys
from pathlib import Path

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M, altimetro

EP = "episodios/EXTRA-ISA"
PDF = "../curso-vuelo-instrumentos.pdf"
F45, F46 = "FAA-H-8083-15B · pág. 4-5", "FAA-H-8083-15B · pág. 4-6"
P45 = Pagina(EP, "pag4-5", PDF, 81)
P46 = Pagina(EP, "pag4-6", PDF, 82)
BG = "#0b1a2a"
ISA = (316, 38, 566, 182)          # "In the standard atmosphere…" (columna derecha, pág. 4-5)
ALT = (316, 450, 566, 500)         # altímetro en 29.92 "Hg
REGLA = (36, 343, 276, 442)        # 120 ft por °C (pág. 4-6)


def svg(cuerpo, h=420):
    return f'<svg viewBox="0 0 640 {h}" width="640" height="{h}"><rect x="0" y="0" width="640" height="{h}" fill="{BG}" />{cuerpo}</svg>'


def txt(x, y, s, col="var(--ink)", anchor="start", id_="", size=28, extra=""):
    i = f'id="{id_}" ' if id_ else ""
    return f'<text {i}x="{x}" y="{y}" text-anchor="{anchor}" {M} font-size="{size}" fill="{col}" {extra}>{s}</text>'


def termometro(id_, x, grados, col, etiqueta, base=360, k=11, izq=False):
    """Termómetro vertical: bulbo en (x, base); columna de 'grados' × k px."""
    h = grados * k
    return (f'<g id="{id_}"><rect x="{x - 18}" y="{base - 232}" width="36" height="232" rx="18" fill="#0a0f14" stroke="#3b4652" stroke-width="4" />'
            f'<rect id="{id_}-c" x="{x - 10}" y="{base - h}" width="20" height="{h}" rx="10" fill="{col}" />'
            f'<circle cx="{x}" cy="{base + 14}" r="28" fill="{col}" stroke="#3b4652" stroke-width="4" />'
            + (txt(x - 34, base - h + 12, f"{grados} °C", col, "end", size=34) if izq else txt(x + 34, base - h + 12, f"{grados} °C", col, size=34))
            + txt(x, 30, etiqueta, col, "middle") + "</g>")


def ver(sel, t, dur=0.35):
    return f'tl.fromTo("{sel}", {{ opacity: 0 }}, {{ opacity: 1, duration: {dur} }}, {t});'


def ocultar(*sels):
    return f'tl.set({list(sels)!r}, {{ opacity: 0 }}, 0);'.replace("'", '"')


escenas = []

# 0) Gancho: ¿quién te da la temperatura ISA de hoy? Nadie.
g = (termometro("g-te", 110, 15, "var(--cyan)", "ISA", base=290, k=10)
     + txt(400, 120, "¿HOY?", "#1b2a3a", "middle", size=64)
     + f'<g id="g-na"><rect x="250" y="170" width="300" height="96" rx="12" fill="none" stroke="var(--red)" stroke-width="8" transform="rotate(-6 400 218)" />'
     + txt(400, 240, "NADIE", "var(--red)", "middle", size=64, extra='transform="rotate(-6 400 218)"') + "</g>"
     + txt(400, 318, "LA CALCULAS TÚ", "#1b2a3a", "middle", id_="g-tu", size=34))
escenas.append(gancho(
    "EXTRA", "Temperatura ISA", "¿De dónde sale?", g,
    "Cap. 4 · International Standard Atmosphere · págs. 4-5 y 4-6",
    {"ep": "extra-0.1", "sub": "nadie-0.1", "nad": "nadie-0.1", "tu": "explico-0.2"},
    steps=[("raw", 'tl.fromTo("#g-na", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, svgOrigin: "400 218", duration: 0.35, ease: "back.out(2)" }, T.nad);'),
           ("raw", ver("#g-tu", "T.tu"))],
    cap=4,
))

# 1) Qué es: un día modelo; al nivel del mar 15 °C y 29.92 "Hg (pág. 4-5 original)
escenas.append(carta(
    "que-es", "a", "PÁG. 4-5 · ISA", "Qué es la ISA",
    {"mod": "modelo-0.2", "reg": "regla-0.2", "qui": "quince-0.2", "vei": "veintinueve-0.2"},
    [Toma("0", P45),
     Toma("T.mod-0.6", P45, ISA, zmax=2.4, marcas=[("T.qui", (321, 55, 561, 67), "amber"),
                                                    ("T.vei", (321, 43, 561, 54), "cyan")])],
    notas=[("T.mod", "cyan", "UN DÍA MODELO", "La <b>atmósfera estándar internacional</b>: una regla para comparar."),
           ("T.qui", "amber", "AL NIVEL DEL MAR", "<b>15 °C</b> y <b>29.92 \"Hg</b>.")],
    fuente=F45,
))

# 2) Cómo se calcula: 15 °C menos 2 °C por cada 1,000 ft (escalera de temperaturas)
filas = ""
for k in range(6):
    y = 380 - k * 56
    t = 15 - 2 * k
    alt = "0 ft" if k == 0 else f"{k},000 ft"
    filas += (f'<g id="c-f{k}"><rect id="c-r{k}" x="20" y="{y - 38}" width="600" height="50" rx="8" fill="#12263a" />'
              + txt(44, y, alt, "var(--ink)")
              + f'<rect x="300" y="{y - 26}" width="{t * 12}" height="26" rx="6" fill="var(--cyan)" opacity="0.8" />'
              + txt(600, y, f"{t} °C", "var(--amber)", "end", size=32) + "</g>")
esc = svg(txt(320, 40, "15 °C − 2 °C POR CADA 1,000 ft", "var(--amber)", "middle") + filas)
escenas.append(carta(
    "calculo", "c", "PÁG. 4-5 · ISA", "Cómo se calcula",
    {"fij": "fijo-0.2", "cal": "calculas-0.2", "emp": "empiezas-0.2", "res": "restas-0.2", "tre": "tres-0.2", "cin": "cinco@1-0.2"},
    [Toma("0", P45, ISA, zmax=2.4, marcas=[("T.fij", (321, 93, 561, 117), "amber")])],
    notas=[("T.fij", "amber", "NO CAMBIA CON EL CLIMA", "Es un <b>modelo fijo</b>: la temperatura ISA <b>la calculas tú</b>."),
           ("T.tre", "cyan", "EJEMPLOS", "3,000 ft: <b>15 − 6 = 9 °C</b> · 5,000 ft: <b>15 − 10 = 5 °C</b>.")],
    fuente=F45,
    paneles=[("c-dib", esc, "T.emp-0.3", None)],
    extra_js=[ocultar("#c-dib", *[f"#c-f{k}" for k in range(1, 6)])]
             + [ver(f"#c-f{k}", f"T.res+{0.25 * k:.2f}", 0.25) for k in range(1, 6)]
             + ['tl.to("#c-r3", { fill: "#7a5200", duration: 0.3 }, T.tre);',
                'tl.to("#c-r3", { fill: "#12263a", duration: 0.3 }, T.cin-0.1);',
                'tl.to("#c-r5", { fill: "#7a5200", duration: 0.3 }, T.cin);'],
))

# 3) La temperatura real: ATIS, METAR, AWOS/ASOS; el METAR de ejemplo; el OAT en vuelo
fuentes = (f'<rect x="0" y="0" width="640" height="340" fill="{BG}" />'
           + '<g id="r-a1">' + txt(40, 80, "ATIS", "var(--cyan)", size=44) + txt(250, 78, "la escuchas por radio", "var(--ink)") + "</g>"
           + '<g id="r-a2">' + txt(40, 190, "METAR", "var(--amber)", size=44) + txt(250, 188, "la lees en el reporte", "var(--ink)") + "</g>"
           + '<g id="r-a3">' + txt(40, 300, "AWOS/ASOS", "var(--green)", size=36) + txt(290, 298, "estación automática", "var(--ink)") + "</g>")
metar = (f'<rect x="0" y="0" width="640" height="340" fill="{BG}" />'
         + '<rect x="20" y="16" width="150" height="40" rx="6" fill="var(--amber)" />' + txt(95, 46, "EJEMPLO", "#05080b", "middle")
         + txt(30, 110, "METAR KMIA 161453Z 09010KT", "var(--ink)", size=30)
         + f'<text x="30" y="160" {M} font-size="30" fill="var(--ink)">10SM FEW030 <tspan id="r-t" fill="var(--ink)">20</tspan>/'
           f'<tspan id="r-d" fill="var(--ink)">12</tspan> A3001</text>'
         + '<g id="r-lt"><path d="M262 172 L200 234" stroke="var(--red)" stroke-width="4" />' + txt(30, 262, "TEMPERATURA 20 °C", "var(--red)") + "</g>"
         + '<g id="r-ld"><path d="M322 172 L440 292" stroke="var(--cyan)" stroke-width="4" />' + txt(300, 326, "PUNTO DE ROCÍO 12 °C", "var(--cyan)") + "</g>")
oat = (f'<rect x="0" y="0" width="640" height="340" fill="{BG}" />'
       + '<circle cx="320" cy="160" r="122" fill="#0a0f14" stroke="#3b4652" stroke-width="10" />'
       + "".join(txt(320 + 90 * __import__("math").sin(__import__("math").radians(a)), 170 - 90 * __import__("math").cos(__import__("math").radians(a)),
                     str(v), "var(--ink)", "middle") for v, a in ((-40, -120), (-20, -60), (0, 0), (20, 60), (40, 120)))
       + txt(320, 230, "OAT °C", "var(--cyan)", "middle")
       + '<g id="r-ag"><path d="M314 172 L320 62 L326 172 Z" fill="var(--amber)" /></g><circle cx="320" cy="160" r="9" fill="var(--amber)" />'
       + txt(320, 326, "TERMÓMETRO DE AIRE EXTERIOR", "var(--ink)", "middle"))
escenas.append(contenido(
    "real", "r", "TEMPERATURA REAL", "La de hoy",
    {"cam": "cambia-0.2", "ati": "atis-0.2", "met": "métar@1-0.2", "awo": "awos-0.2", "num": "número-0.2",
     "vei": "veinte-0.2", "doc": "doce-0.2", "ter": "vuelo-0.1"},
    [{"kind": "panel", "svg": fuentes, "t": "T.cam", "fin": "T.num-0.3"},
     {"kind": "panel", "svg": metar, "t": "T.num", "fin": "T.ter-0.3"},
     {"kind": "panel", "svg": oat, "t": "T.ter"}],
    [("ESTA SÍ CAMBIA", "red", "Cada día. <b>En tierra</b>, de estas fuentes:", "T.cam+0.3"),
     ("EN EL METAR", "amber", "Antes de la barra: <b>temperatura</b>. Después: <b>punto de rocío</b>.", "T.num+0.3"),
     ("EN VUELO", "cyan", "Lees el <b>termómetro de aire exterior</b> (OAT).", "T.ter+0.3")],
    steps=[("raw", ocultar("#r-a1", "#r-a2", "#r-a3", "#r-lt", "#r-ld")),
           ("show", "#r-a1", "T.ati"), ("show", "#r-a2", "T.met"), ("show", "#r-a3", "T.awo"),
           ("raw", 'tl.to("#r-t", { fill: "#ef4444", duration: 0.3 }, T.vei);'), ("show", "#r-lt", "T.vei"),
           ("raw", 'tl.to("#r-d", { fill: "#22d3ee", duration: 0.3 }, T.doc);'), ("show", "#r-ld", "T.doc"),
           ("raw", 'tl.fromTo("#r-ag", { rotation: -120 }, { rotation: 60, svgOrigin: "320 160", duration: 1.2, ease: "power2.out" }, T.ter+0.2);')],
))

# 4) Altitud de presión: altímetro en 29.92 (pág. 4-5 original) y leer la altitud
alti = svg(altimetro("p-al", 250, 210, r=160)
           + '<rect x="330" y="190" width="96" height="40" rx="6" fill="#0a0f14" stroke="var(--cyan)" stroke-width="3" />'
           + txt(378, 220, "29.92", "var(--cyan)", "middle")
           + txt(520, 120, "PON", "var(--cyan)", "middle") + txt(520, 160, "29.92", "var(--cyan)", "middle", size=40)
           + '<g id="p-lee">' + txt(530, 290, "LEE LA", "var(--amber)", "middle") + txt(530, 330, "ALTITUD", "var(--amber)", "middle") + "</g>")
escenas.append(carta(
    "presion", "p", "PÁG. 4-5 · ALTITUD DE PRESIÓN", "Un dato más",
    {"fal": "falta-0.2", "vei": "veintinueve-0.2", "lee": "lee-0.2"},
    [Toma("0", P45, ALT, zmax=2.4, marcas=[("T.vei", (321, 483, 561, 494), "cyan")])],
    notas=[("T.fal", "cyan", "ALTITUD DE PRESIÓN", "Altímetro en <b>29.92</b> → lee la <b>altitud</b>.")],
    fuente=F45,
    paneles=[("p-dib", alti, "T.vei+0.9", None)],
    extra_js=[ocultar("#p-dib", "#p-lee"), ver("#p-lee", "T.lee")],
))

# 5) Comparar: real > ISA → aire caliente, menos denso, rinde menos; +120 ft por °C (pág. 4-6 original)
comp = svg(termometro("x-is", 200, 9, "var(--cyan)", "ISA", base=340) + termometro("x-re", 440, 20, "var(--red)", "REAL", base=340, izq=True)
           + '<g id="x-di"><path d="M480 241 L540 241 L540 120 L480 120" fill="none" stroke="var(--amber)" stroke-width="4" />'
           + txt(556, 190, "+11", "var(--amber)", size=36) + "</g>"
           + txt(320, 408, "A 3,000 ft · EJEMPLO DEL EP 53", "var(--ink)", "middle"))
escenas.append(carta(
    "comparar", "x", "PÁG. 4-6 · COMPARA", "Compara",
    {"com": "compara-0.2", "enc": "encima-0.2", "rin": "rinde-0.2", "cad": "cada-0.2"},
    [Toma("0", P46, REGLA, zmax=2.4, marcas=[("T.cad", P46.caja("adding 120 feet for every degree Celsius above the ISA"), "amber")])],
    notas=[("T.enc", "red", "REAL MÁS ALTA QUE LA ISA", "Aire más <b>caliente</b> y menos denso → tu aeronave <b>rinde menos</b>."),
           ("T.cad", "amber", "ATAJO DEL MANUAL", "<b>+120 ft</b> de altitud de densidad por cada <b>°C de más</b>.")],
    fuente=F46,
    paneles=[("x-dib", comp, None, "T.cad-0.5")],
    extra_js=[ocultar("#x-di"), ver("#x-di", "T.enc"),
              'tl.from("#x-re-c", { scaleY: 0.45, svgOrigin: "440 340", duration: 0.9, ease: "power2.out" }, T.enc);'],
))

# 6) Repaso
rep = (f'<rect x="0" y="0" width="640" height="340" fill="{BG}" />'
       + '<g id="q-a">' + txt(40, 70, "ISA: NO TE LA DA NADIE", "var(--ink)") + txt(40, 122, "15 °C − 2 °C / 1,000 ft", "var(--amber)", size=40) + "</g>"
       + '<g id="q-b">' + txt(40, 210, "REAL: LA DE HOY", "var(--ink)") + txt(40, 262, "ATIS · METAR · OAT", "var(--red)", size=40) + "</g>")
escenas.append(contenido(
    "repaso", "q", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "rea": "real-0.2"},
    [{"kind": "panel", "svg": rep}],
    [("CON LAS DOS", "amber", "Calculas tu <b>altitud de densidad</b> (EP 53).", "T.rea+0.6")],
    steps=[("raw", ocultar("#q-b")), ("show", "#q-b", "T.rea")],
))

# 7) Cierre: cita de fuente + "repasa el ejemplo del EP 53" (el extra no tiene próximo episodio)
cid, chtml = cierre("53", "Altitud de densidad",
    f'        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--amber)" stroke-width="4" />\n'
    f'        {txt(320, 82, "ISA 9 °C · REAL 20 °C", "var(--amber)", "middle")}', "handbook+0.9")
chtml = (chtml.replace("PRÓXIMO · EP 53", "REPASA EL EJEMPLO · EP 53")
         .replace('"prox": "próximo-0.1"', '"prox": "handbook+0.5"').replace('"perfil": "próximo+0.4"', '"perfil": "handbook+0.9"'))
escenas.append((cid, chtml))

montar(EP, "EXTRA", "Aerodinámica", escenas)
# chips: "EXTRA" en el marco y en el gancho (sin número de episodio)
comp_dir = Path(EP) / "compositions"
for f, a, b in (("marco.html", ">EP EXTRA<", ">EXTRA<"), ("gancho.html", "CAP. 4 · EP EXTRA", "VIDEO EXTRA · CAP. 4")):
    p = comp_dir / f
    p.write_text(p.read_text(encoding="utf-8").replace(a, b), encoding="utf-8")
print("EXTRA-ISA escenas:", [e[0] for e in escenas])
