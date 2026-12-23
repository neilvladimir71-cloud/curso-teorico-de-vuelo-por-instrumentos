"""Genera las escenas del EP59 (virajes: fuerzas, régimen y radio) con tools/escena.py y tools/carta.py.
Originales primero: Fig. 4-14 (pág. 4-10) y Fig. 4-15 (pág. 4-11) con zoom, resaltados y flechas encima. Dibujo propio solo para el
movimiento que la figura no puede mostrar: los dos virajes a la vez (radios y regímenes a escala de la Fig. 4-15), el viraje de
2 minutos, la regla práctica y la anticipación al interceptar un curso.
PRUEBA 1 «apertura en movimiento» (MOLDE 2026-12-20 §9): Fig. 4-15 desde el fotograma 0 y primer cambio de imagen antes de 1,5 s.
Ejecutar desde la raíz: python episodios/EP59-virajes-fuerzas-regimen-radio/build.py"""
import json
import re
import sys

sys.path.insert(0, "tools")
from escena import contenido, cierre, montar
from carta import Pagina, Toma, carta, _vista
from instrumentos import M, cielo, avion_atras

EP = "episodios/EP59-virajes-fuerzas-regimen-radio"
PDF = "../curso-vuelo-instrumentos.pdf"
P410 = Pagina(EP, "pag4-10", PDF, 86)
P411 = Pagina(EP, "pag4-11", PDF, 87)
BG = "#0b1a2a"
Z = 2.4
# Fig. 4-15 (puntos PDF)
MITAD_I, MITAD_D = (72, 501, 304, 656), (326, 501, 560, 656)
C100, C200 = (72, 519, 166, 601), (222, 519, 316, 601)
C15, C45 = (318, 519, 412, 601), (468, 519, 562, 601)
K100, K200 = (80, 522, 111, 534.5), (232, 522, 263, 534.5)
R100, R200 = (80, 580, 139, 589.6), (233, 580, 292, 589.6)
D100, D200 = (80, 589, 139, 599), (233, 589, 292, 599)
D15, D45 = (328, 589, 388, 599), (484, 589, 545, 599)
A100, A15, A45 = (129, 539, 153, 556), (385, 542, 409, 556), (523, 536, 553, 557)
# Fig. 4-14
FIG14 = (36, 43, 275, 246)
IZQ, DER = (70, 314), (283, 527)      # columna izquierda de la 4-11 y derecha de la 4-10
DER11 = (319, 563)


def txt(x, y, s, col="var(--ink)", anchor="start", id_="", size=28):
    i = f'id="{id_}" ' if id_ else ""
    return f'<text {i}x="{x}" y="{y}" text-anchor="{anchor}" {M} font-size="{size}" fill="{col}">{s}</text>'


def ocultar(*sels):
    return f'tl.set({list(sels)!r}, {{ opacity: 0 }}, 0);'.replace("'", '"')


def ver(sel, t, dur=0.35):
    return f'tl.fromTo("{sel}", {{ opacity: 0 }}, {{ opacity: 1, duration: {dur} }}, {t});'


def a(sel, props, t, dur=0.6, ease="power2.inOut"):
    return f'tl.to("{sel}", {{ {props}, duration: {dur}, ease: "{ease}" }}, {t});'


def foco(col, y0, y1, x0=None, ancho=172):
    x0 = col[0] if x0 is None else x0
    h = ancho * 420 / 640
    c = (y0 + y1) / 2
    return (x0, c - h / 2, x0 + ancho, c + h / 2)


def sin_vacio(esc, pfx):
    """Quita los fundidos de entrada/salida del visor: la pantalla nunca se queda sin imagen entre escenas."""
    id_, h = esc
    h = re.sub(r'(tl\.fromTo\("#%s-(?:visor|p1)", )\{ opacity: 0, y: 20 \}, \{ opacity: 1, y: 0, (duration: 0\.45, ease: "power3\.out") \}, [\d.]+\);' % pfx,
               r'\1{ y: 14 }, { y: 0, \2 }, 0);', h)
    h = h.replace(f'tl.fromTo("#{pfx}-tit", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 0.1);',
                  f'tl.fromTo("#{pfx}-tit", {{ y: 14 }}, {{ y: 0, duration: 0.3, ease: "power3.out" }}, 0);')
    h = h.replace(f'tl.fromTo("#{pfx}-chip", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power2.out" }}, 0);', "")
    h, n = re.subn(r'tl\.to\("#%s-wrap", \{ opacity: 0, [^;]*T\.fin\);' % pfx, f'tl.set("#{pfx}-wrap", {{ opacity: 1 }}, T.fin);', h)
    assert n == 1, id_
    h = h.replace('  </style>', f'    #{pfx}-chip {{ top: 382px; }}  /* deja sitio a las tildes del título */\n  </style>', 1)
    return id_, h


def cenital(x, y, s=1.0, col="var(--ink)", giro=0):
    """Avión visto desde arriba, nariz hacia arriba (dibujo propio)."""
    return (f'<g transform="translate({x} {y}) rotate({giro}) scale({s})" stroke="#05080b" stroke-width="2" stroke-linejoin="round">'
            f'<path d="M0 -34 Q7 -26 7 -12 L40 -4 L40 6 L7 6 L4 26 L16 31 L16 37 L-16 37 L-16 31 L-4 26 L-7 6 L-40 6 L-40 -4 L-7 -12 Q-7 -26 0 -34 Z" fill="{col}" /></g>')


def vuelta(id_, x0, y0, r, col, s=1.0):
    """Viraje a la derecha desde (x0, y0) con rumbo arriba; #id_ gira sobre su centro; #id_-r = estela."""
    cx = x0 + r
    d = f"M{x0} {y0} A{r} {r} 0 0 1 {cx + r} {y0} A{r} {r} 0 0 1 {x0} {y0}"
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="5 9" opacity="0.45" />'
            f'<path id="{id_}-r" d="{d}" pathLength="360" fill="none" stroke="{col}" stroke-width="8" stroke-dasharray="360 360" stroke-dashoffset="360" />'
            f'<g id="{id_}">{cenital(x0, y0, s, col)}</g>')


def girar(id_, x0, y0, r, grados, t, dur, ease="none"):
    cx = x0 + r
    return [a(f"#{id_}", f'rotation: {grados}, svgOrigin: "{cx} {y0}"', t, dur, ease),
            a(f"#{id_}-r", f'strokeDashoffset: {max(0, 360 - grados)}', t, dur * min(1, 360 / grados), ease)]


def panel(cuerpo, fondo=BG):
    return f'<svg viewBox="0 0 640 420" width="640" height="420"><rect width="640" height="420" fill="{fondo}" />{cuerpo}</svg>'


escenas = []

# 0) Gancho en movimiento: Fig. 4-15 desde el fotograma 0
g = carta(
    "gancho", "g", "CAP. 4 · EP 59", "Los virajes",
    {"con": "con-0.05", "inc": "inclinación-0.1", "rap": "avión-0.15", "tar": "tarda-0.1", "ep": "episodio-0.05", "fue": "fuerzas-0.25", "reg": "régimen-0.1"},
    [Toma("0", P411, MITAD_I, zmax=Z, dur=0.2),
     Toma("T.con", P411, C100, zmax=Z, dur=0.4, directo=True, marcas=[("T.inc", A100, "red")]),
     Toma("T.rap", P411, C200, zmax=Z, dur=0.5, directo=True, marcas=[("T.rap+0.4", K200, "amber"), ("T.tar", R200, "amber")]),
     Toma("T.ep+0.2", P410, foco(DER, 515, 575), zmax=Z, dur=0.6, directo=True, marcas=[("T.ep+0.9", (283, 505, 321, 523), "amber")]),
     Toma("T.fue", P410, FIG14, zmax=Z, dur=0.5, directo=True),
     Toma("T.reg", P411, foco(IZQ, 118, 180), zmax=Z, dur=0.4, directo=True, marcas=[("T.reg+0.3", (70, 116, 136, 131), "cyan")])],
    notas=[("T.inc", "amber", "MISMA INCLINACIÓN: 30°", "¿Por qué el <b>más rápido</b> tarda más?"),
           ("T.ep", "cyan", "CAP. 4 · PÁG. 4-10 Y 4-11", "<b>Fuerzas</b>, <b>régimen</b> y <b>radio</b> del viraje.")],
    extra_js=['tl.fromTo("#g-chip", { scale: 1 }, { scale: 1.08, duration: 0.2, yoyo: true, repeat: 1, transformOrigin: "0% 50%" }, T.ep);'],
)
g = sin_vacio(g, "g")
completa, figura = (json.dumps(_vista(P411, r, 0, 0.96, Z)) for r in (None, MITAD_I))
ini = '#g-cam-pag4-11", { transformOrigin: "0px 0px", ...'
assert g[1].count(ini + completa) == 1
g = (g[0], g[1].replace(ini + completa, ini + figura).replace('tl.fromTo("#g-visor", { y: 14 }', 'tl.fromTo("#g-visor", { y: 0 }')
     .replace('tl.fromTo("#g-tit", { y: 14 }', 'tl.fromTo("#g-tit", { y: 0 }'))
escenas.append(g)

# 1) La fuerza sale de las alas
alas = panel(
    cielo(640, 420, "f-cielo")
    + f'<g id="f-gir">{avion_atras("f-av", 320, 232, "#e9f1f5", 0.92)}'
      '<rect id="f-tim" x="312" y="146" width="16" height="58" rx="4" fill="var(--red)" />'
      '<g id="f-sus"><line x1="320" y1="200" x2="320" y2="84" stroke="var(--amber)" stroke-width="12" /><path d="M298 92 L320 54 L342 92 Z" fill="var(--amber)" /></g></g>'
      '<g id="f-lado"><line x1="440" y1="232" x2="560" y2="232" stroke="var(--cyan)" stroke-width="12" /><path d="M552 210 L592 232 L552 254 Z" fill="var(--cyan)" /></g>'
      '<rect x="0" y="350" width="640" height="70" fill="#0b1a2a" />'
    + txt(320, 396, "NO SALE DEL TIMÓN", "var(--red)", "middle", "f-t1", 36) + txt(320, 396, "SALE DE LAS ALAS", "var(--amber)", "middle", "f-t2", 36))
escenas.append(sin_vacio(carta(
    "fuerza", "f", "PÁG. 4-10 · TURNS", "Hacia un lado",
    {"nec": "necesita-0.2", "esa": "esa-0.1", "tim": "no-0.1", "alas": "alas-0.3", "inc": "inclinas-0.4"},
    [Toma("0", P410, foco(DER, 526, 562, 355), zmax=Z, dur=0.4, marcas=[("T.nec", P410.caja("requires a sideward force"), "amber")])],
    notas=[("T.nec", "amber", "PARA VIRAR", "Una fuerza <b>hacia un lado</b>."),
           ("T.alas", "cyan", "INCLINA LAS ALAS", "Y la sustentación también apunta <b>hacia el lado</b>.")],
    paneles=[("f-dib", alas, "T.esa", None)],
    extra_js=[ocultar("#f-dib", "#f-t1", "#f-t2", "#f-tim", "#f-sus", "#f-lado"),
              ver("#f-t1", "T.tim", 0.25), ver("#f-tim", "T.tim", 0.25),
              'tl.to(["#f-t1", "#f-tim"], { opacity: 0, duration: 0.2 }, T.alas-0.1);', ver("#f-t2", "T.alas+0.1", 0.25), ver("#f-sus", "T.alas", 0.3),
              a("#f-gir", 'rotation: 30, svgOrigin: "320 232"', "T.inc", 0.8), ver("#f-lado", "T.inc+0.5", 0.3)],
), "f"))


# 2) Fig. 4-14: componentes de la sustentación
def vec(id_, x1, y1, x2, y2, col, raya=""):
    import math
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    L = math.hypot(x2 - x1, y2 - y1)
    d = f' stroke-dasharray="{raya}"' if raya else ""
    return (f'<g id="{id_}"><g transform="translate({x1} {y1}) rotate({ang:.1f})"><line x1="0" y1="0" x2="{L - 11:.1f}" y2="0" stroke="{col}" stroke-width="4.5"{d} />'
            f'<path d="M{L - 13:.1f} -7 L{L:.1f} 0 L{L - 13:.1f} 7 Z" fill="{col}" /></g></g>')


def rot(id_, x, y, s, col, w):
    return (f'<g id="{id_}"><rect x="{x}" y="{y}" width="{w}" height="19" rx="3" fill="#05080b" stroke="{col}" stroke-width="1.4" />'
            f'<text x="{x + w / 2}" y="{y + 14.4}" text-anchor="middle" {M} font-size="14.5" fill="{col}">{s}</text></g>')


CX, CY = 179.5, 157.5
encima = (vec("c-res", CX, CY, 91, 57, "#c77700") + vec("c-ver", CX, CY, CX, 50, "#0a7d33") + vec("c-hor", CX, CY, 79, CY, "#0a5fb5")
          + vec("c-pes", CX, CY, CX, 238, "#1d1d1b") + vec("c-cen", CX, CY, 268, CY, "#c4161c", "9 6")
          + rot("c-l1", 191, 82, "ARRIBA", "var(--green)", 62) + rot("c-l2", 54, 178, "AL LADO", "var(--cyan)", 70)
          + rot("c-l3", 194, 171, "APARENTE", "var(--red)", 76) + rot("c-l4", 190, 204, "PESO", "var(--ink)", 44))
escenas.append(sin_vacio(carta(
    "componentes", "c", "FIG. 4-14 · FUERZAS", "Se reparte en dos",
    {"sus": "sustentación-0.2", "una": "una-0.1", "arr": "arriba-0.3", "pes": "peso-0.4", "otra": "otra-0.2", "lado": "lado-0.4", "cen": "centrípeta-0.7",
     "fuga": "centrífuga-0.2", "afu": "empujarte-0.1", "apa": "aparente-0.2"},
    [Toma("0", P410, FIG14, zmax=Z, dur=0.2),
     Toma("T.una", P410, (128, 44, 275, 140), zmax=Z, dur=0.6, directo=True, marcas=[("T.una+0.4", P410.une(P410.caja("Vertical", clip=(190, 50, 270, 80)), P410.caja("component of lift", clip=(190, 50, 270, 80))), "green")]),
     Toma("T.pes", P410, FIG14, zmax=Z, dur=0.5, directo=True),
     Toma("T.otra", P410, (44, 105, 198, 206), zmax=Z, dur=0.6, directo=True, marcas=[("T.otra+0.4", P410.une(P410.caja("Horizontal", clip=(50, 120, 130, 150)), P410.caja("component of lift", clip=(50, 120, 130, 150))), "cyan")]),
     Toma("T.fuga", P410, FIG14, zmax=Z, dur=0.6, directo=True)],
    notas=[("T.sus", "amber", "SUSTENTACIÓN", "Al inclinarte se reparte en <b>dos partes</b>."),
           ("T.una", "green", "PARTE VERTICAL", "Sigue hacia arriba y <b>sostiene el peso</b>."),
           ("T.otra", "cyan", "PARTE HORIZONTAL", "Es la que hace <b>virar</b>: fuerza <b>centrípeta</b>."),
           ("T.fuga", "red", "CENTRÍFUGA", "Solo una fuerza <b>aparente</b>, por la inercia.")],
    sobre={"pag4-10": encima},
    extra_js=[ocultar("#c-res", "#c-ver", "#c-hor", "#c-pes", "#c-cen", "#c-l1", "#c-l2", "#c-l3", "#c-l4"),
              ver("#c-res", "T.sus"), ver("#c-ver", "T.una+0.2"), ver("#c-l1", "T.arr"), ver("#c-pes", "T.pes"), ver("#c-l4", "T.pes+0.2"),
              ver("#c-hor", "T.otra+0.2"), ver("#c-l2", "T.lado"), 'tl.to("#c-l4", { opacity: 0, duration: 0.2 }, T.otra-0.1);', 'tl.to("#c-l4", { opacity: 1, duration: 0.2 }, T.fuga+0.3);', ver("#c-cen", "T.afu"), ver("#c-l3", "T.apa")],
), "c"))

# 3) Régimen de viraje: rosa de rumbos girando
rosa = "".join(f'<line x1="250" y1="30" x2="250" y2="{58 if k % 30 == 0 else 46}" stroke="var(--ink)" stroke-width="4" transform="rotate({k} 250 210)" />' for k in range(0, 360, 10))
rosa += "".join(f'<text x="250" y="90" text-anchor="middle" {M} font-size="32" fill="{"var(--amber)" if n in "NESO" else "var(--ink)"}" transform="rotate({k} 250 210)">{n}</text>'
                for k, n in ((0, "N"), (30, "3"), (60, "6"), (90, "E"), (120, "12"), (150, "15"), (180, "S"), (210, "21"), (240, "24"), (270, "O"), (300, "30"), (330, "33")))
brujula = panel(f'<circle cx="250" cy="210" r="184" fill="#0a0f14" stroke="#3b4652" stroke-width="8" /><g id="r-rosa">{rosa}</g>'
                f'<path d="M250 34 L236 8 L264 8 Z" fill="var(--magenta)" />{cenital(250, 210, 1.7, "var(--cyan)")}'
                + txt(536, 190, "TU", "var(--magenta)", "middle", size=40) + txt(536, 240, "RUMBO", "var(--magenta)", "middle", size=40))
escenas.append(sin_vacio(carta(
    "regimen", "r", "PÁG. 4-11 · RATE OF TURN", "El régimen",
    {"mide": "mide-0.3", "gra": "grados-0.2", "dep": "depende-0.1", "vel": "velocidad-0.3", "inc": "inclinación-0.3"},
    [Toma("0", P411, foco(IZQ, 132, 156, 142), zmax=Z, dur=0.3, marcas=[("T.gra", P411.caja("measured in degrees per second"), "amber")]),
     Toma("T.dep", P411, foco(IZQ, 142, 154, 108), zmax=Z, dur=0.5, directo=True, marcas=[("T.vel", P411.caja("at a set speed"), "cyan"), ("T.inc", P411.caja("set bank angle", clip=(70, 138, 314, 156)), "green")])],
    notas=[("0.6", "magenta", "RÉGIMEN DE VIRAJE", "Qué tan rápido <b>cambia tu rumbo</b>."),
           ("T.mide", "amber", "SE MIDE EN", "<b>Grados por segundo</b> (°/s)."),
           ("T.dep", "cyan", "DEPENDE DE DOS COSAS", "Tu <b>velocidad</b> y tu <b>inclinación</b>.")],
    paneles=[("r-dib", brujula, None, "T.mide-0.2")],
    extra_js=[a("#r-rosa", 'rotation: -110, svgOrigin: "250 210"', "0", 3.6, "none")],
), "r"))

# 4) Misma inclinación, distinta velocidad. Radios 1,500 : 6,500 y regímenes 6.5 : 3.2, a escala de la Fig. 4-15 (cámara ×20)
X0, Y0 = 56, 210
rp, rg = 42, 182
dos = panel(vuelta("v-200", X0, Y0, rg, "var(--amber)", 0.95) + vuelta("v-100", X0, Y0, rp, "var(--cyan)", 0.7)
            + txt(622, 74, "100 NUDOS", "var(--cyan)", "end", size=30) + txt(622, 114, "1,500 ft", "var(--cyan)", "end", size=34)
            + txt(622, 204, "200 NUDOS", "var(--amber)", "end", size=30) + txt(622, 244, "6,500 ft", "var(--amber)", "end", size=34)
            + txt(622, 396, "CÁMARA ×20", "var(--ink-dim)", "end", size=28))
escenas.append(sin_vacio(carta(
    "velocidad", "v", "FIG. 4-15 · 30° FIJOS", "Más velocidad",
    {"tre": "treinta-0.2", "cien": "cien-0.3", "seis": "seis-0.1", "rad": "radio-0.1", "dosc": "doscientos-0.3", "tres": "tres-0.1", "crece": "radio@2-0.3", "mas": "más-0.1"},
    [Toma("0", P411, MITAD_I, zmax=Z, dur=0.2, marcas=[("T.tre", (72, 501, 188, 518), "amber")]),
     Toma("T.cien", P411, C100, zmax=Z, dur=0.6, directo=True, marcas=[("T.cien+0.4", K100, "cyan"), ("T.seis", R100, "amber"), ("T.rad", D100, "green")]),
     Toma("T.dosc", P411, C200, zmax=Z, dur=0.7, directo=True, marcas=[("T.dosc+0.5", K200, "cyan"), ("T.tres", R200, "amber")])],
    notas=[("T.cien", "cyan", "A 100 NUDOS", "<b>6.5° por segundo</b> · radio ≈ <b>1,500 ft</b>"),
           ("T.dosc", "amber", "A 200 NUDOS", "<b>3.2° por segundo</b> · radio ≈ <b>6,500 ft</b>"),
           ("T.mas", "amber", "MÁS RÁPIDO", "Viraje <b>más lento</b> y <b>más amplio</b>.")],
    paneles=[("v-dib", dos, "T.crece", None)],
    extra_js=[ocultar("#v-dib"), *girar("v-100", X0, Y0, rp, 728, "T.crece+0.2", 5.6), *girar("v-200", X0, Y0, rg, 358, "T.crece+0.2", 5.6)],
), "v"))

# 5) Misma velocidad, distinta inclinación. Radios 8,000 : 2,000 y regímenes 1.8 : 7.2 (cámara ×25)
rq = 46
incl = panel(vuelta("i-15", X0, Y0, rg, "var(--violet)", 0.95) + vuelta("i-45", X0, Y0, rq, "var(--green)", 0.7)
             + txt(622, 74, "45°", "var(--green)", "end", size=44) + txt(622, 114, "2,000 ft", "var(--green)", "end", size=34)
             + txt(622, 204, "15°", "var(--violet)", "end", size=44) + txt(622, 244, "8,000 ft", "var(--violet)", "end", size=34)
             + txt(622, 396, "CÁMARA ×25", "var(--ink-dim)", "end", size=28))
escenas.append(sin_vacio(carta(
    "inclinacion", "i", "FIG. 4-15 · 150 NUDOS", "Más inclinación",
    {"fija": "velocidad-0.2", "qui": "quince-0.3", "och": "ocho-0.3", "cua": "cuarenta-0.3", "dos": "dos-0.4", "mas": "más-0.2"},
    [Toma("0", P411, MITAD_D, zmax=Z, dur=0.2, marcas=[("T.fija", (330, 501, 450, 518), "amber")]),
     Toma("T.qui", P411, C15, zmax=Z, dur=0.6, directo=True, marcas=[("T.qui+0.4", A15, "red"), ("T.och", D15, "amber")]),
     Toma("T.cua", P411, C45, zmax=Z, dur=0.7, directo=True, marcas=[("T.cua+0.5", A45, "red"), ("T.dos", D45, "amber")])],
    notas=[("T.qui", "violet", "CON 15° DE INCLINACIÓN", "Radio ≈ <b>8,000 ft</b>"),
           ("T.cua", "green", "CON 45° DE INCLINACIÓN", "Radio ≈ <b>2,000 ft</b>"),
           ("T.mas", "green", "MÁS INCLINACIÓN", "Viraje <b>más rápido</b> y <b>más cerrado</b>.")],
    paneles=[("i-dib", incl, "T.mas", None)],
    extra_js=[ocultar("#i-dib"), *girar("i-45", X0, Y0, rq, 612, "T.mas", 3.4), *girar("i-15", X0, Y0, rg, 153, "T.mas", 3.4)],
), "i"))

# 6) Viraje estándar: vuelta completa en 2 minutos
XE, RE = 110, 145
est = panel(vuelta("e-av", XE, 210, RE, "var(--green)", 0.95)
            + txt(XE + RE, 200, "3°", "var(--amber)", "middle", size=64) + txt(XE + RE, 240, "POR SEGUNDO", "var(--ink)", "middle", size=28)
            + txt(XE + RE, 112, "0:30", "var(--cyan)", "middle", "e-q1", 30) + txt(XE + 2 * RE + 34, 220, "1:00", "var(--cyan)", "start", "e-q2", 30)
            + txt(XE + RE, 328, "1:30", "var(--cyan)", "middle", "e-q3", 30)
            + f'<g id="e-q4">{txt(622, 338, "360°", "var(--green)", "end", size=44)}{txt(622, 390, "2 MINUTOS", "var(--green)", "end", size=36)}</g>')
G = "T.tres+0.2"
escenas.append(sin_vacio(carta(
    "estandar", "e", "PÁG. 4-11 · STANDARD RATE", "Viraje estándar",
    {"ref": "referencia-0.3", "tres": "tres-0.3", "asi": "así-0.1", "min": "minutos-0.3"},
    [Toma("0", P411, foco(IZQ, 281, 305), zmax=Z, dur=0.3, marcas=[("T.ref", P411.caja("The standard rate of turn, 3° per second"), "amber")])],
    notas=[("T.ref", "amber", "LA REFERENCIA EN IFR", "<b>3° por segundo</b>."),
           ("T.asi", "green", "VUELTA COMPLETA", "360° en <b>2 minutos</b>.")],
    paneles=[("e-dib", est, "T.tres", None)],
    extra_js=[ocultar("#e-dib", "#e-q1", "#e-q2", "#e-q3", "#e-q4"), *girar("e-av", XE, 210, RE, 360, G, 3.6),
              ver("#e-q1", G + "+0.9", 0.2), ver("#e-q2", G + "+1.8", 0.2), ver("#e-q3", G + "+2.7", 0.2), ver("#e-q4", G + "+3.4", 0.2)],
), "e"))

# 7) Regla práctica
regla = panel(
    cielo(640, 210, "k-cielo")
    + '<line x1="60" y1="110" x2="580" y2="110" stroke="var(--ink)" stroke-width="3" stroke-dasharray="12 12" opacity="0.6" />'
    + avion_atras("k-av", 320, 110, "#e9f1f5", 0.95)
    + txt(80, 312, "90", "var(--cyan)", "middle", "k-a", 60) + txt(80, 368, "NUDOS", "var(--ink)", "middle", "k-a2", 28)
    + txt(205, 312, "÷ 10", "var(--ink)", "middle", "k-b", 48) + txt(330, 312, "= 9", "var(--cyan)", "middle", "k-c", 48)
    + txt(438, 312, "+ 7", "var(--amber)", "middle", "k-d", 48)
    + '<g id="k-e"><rect x="500" y="252" width="126" height="84" rx="10" fill="var(--green)" />' + txt(563, 312, "16°", "#05080b", "middle", size=54) + '</g>')
escenas.append(sin_vacio(carta(
    "regla", "k", "PÁG. 4-11 · RULE OF THUMB", "Entre 10, más 7",
    {"cua": "cuánto-0.1", "reg": "regla-0.3", "div": "divide-0.2", "sum": "súmale-0.2", "nov": "noventa-0.3", "nue": "nueve-0.2", "sie": "más-0.1", "die": "dieciséis-0.2"},
    [Toma("0", P411, foco(IZQ, 366, 390, 142), zmax=Z, dur=0.4, marcas=[("T.reg", P411.caja("A rule of thumb"), "amber")]),
     Toma("T.div", P411, foco(IZQ, 379, 402, 142), zmax=Z, dur=0.4, directo=True, marcas=[("T.div+0.2", P411.caja("divide the airspeed by ten"), "cyan")]),
     Toma("T.sum", P411, foco(IZQ, 379, 402), zmax=Z, dur=0.4, directo=True, marcas=[("T.sum+0.3", P411.caja("add 7"), "amber")])],
    notas=[("0.5", "cyan", "¿CUÁNTO INCLINARTE?", "Para virar a <b>3° por segundo</b>."),
           ("T.div", "amber", "REGLA PRÁCTICA", "Velocidad <b>÷ 10</b>, <b>+ 7</b>."),
           ("T.nov", "green", "EJEMPLO DEL MANUAL", "A 90 nudos: <b>16°</b> de inclinación.")],
    paneles=[("k-dib", regla, "T.nov", None)],
    extra_js=[ocultar("#k-dib", "#k-b", "#k-c", "#k-d", "#k-e"), ver("#k-b", "T.nue-0.3", 0.2), ver("#k-c", "T.nue", 0.2), ver("#k-d", "T.sie", 0.2),
              ver("#k-e", "T.die", 0.25), a("#k-av", 'rotation: 16, svgOrigin: "320 110"', "T.die", 0.9)],
), "k"))

# 8) Anticipar el viraje al interceptar un curso
XC, YB = 500, 330


def intercepta(id_, r, col, s):
    xi = XC - r
    d = f"M40 {YB} L{xi} {YB} A{r} {r} 0 0 0 {XC} {YB - r} L{XC} 40"
    return (f'<path id="{id_}-r" d="{d}" pathLength="100" fill="none" stroke="{col}" stroke-width="7" stroke-dasharray="100 100" stroke-dashoffset="100" />'
            f'<circle id="{id_}-p" cx="{xi}" cy="{YB}" r="13" fill="{col}" stroke="#05080b" stroke-width="3" />'
            f'<g id="{id_}-m"><g id="{id_}-g">{cenital(0, 0, s, col, 90)}</g></g>')


def vuela(id_, r, t, dur):
    """Recta + arco + recta a velocidad constante (la estela y el avión comparten el reparto del tiempo)."""
    import math
    xi = XC - r
    largos = [xi - 40, r * math.pi / 2, YB - r - 40]
    tot = sum(largos)
    d1, d2, d3 = (dur * x / tot for x in largos)
    n = 12
    pts = [f'{{ x: {xi + r * math.sin(math.radians(90 * k / n)):.1f}, y: {YB - r + r * math.cos(math.radians(90 * k / n)):.1f}, duration: {d2 / n:.4f}, ease: "none" }}' for k in range(1, n + 1)]
    return [f'tl.set("#{id_}-m", {{ x: 40, y: {YB} }}, 0);',
            f'tl.to("#{id_}-m", {{ keyframes: [{{ x: {xi}, y: {YB}, duration: {d1:.4f}, ease: "none" }}, {", ".join(pts)}, {{ x: {XC}, y: 40, duration: {d3:.4f}, ease: "none" }}] }}, {t});',
            f'tl.to("#{id_}-g", {{ rotation: -90, svgOrigin: "0 0", duration: {d2:.4f}, ease: "none" }}, {t}+{d1:.4f});',
            a(f"#{id_}-r", "strokeDashoffset: 0", t, dur, "none"), ver(f"#{id_}-p", f"{t}+{d1 - 0.1:.4f}", 0.2)]


ant = panel(f'<line x1="{XC}" y1="10" x2="{XC}" y2="410" stroke="var(--magenta)" stroke-width="6" stroke-dasharray="18 12" />'
            + txt(XC + 18, 398, "CURSO", "var(--magenta)", size=32)
            + f'<g id="n-1">{intercepta("n-r", 230, "var(--amber)", 0.95)}</g><g id="n-2">{intercepta("n-l", 60, "var(--cyan)", 0.8)}</g>'
            + f'<g id="n-t1">{txt(24, 56, "RÁPIDO", "var(--amber)", size=38)}{txt(24, 98, "Vira antes", "var(--ink)", size=30)}</g>'
            + f'<g id="n-t2">{txt(24, 158, "LENTO", "var(--cyan)", size=38)}{txt(24, 200, "Vira después", "var(--ink)", size=30)}</g>')
escenas.append(sin_vacio(carta(
    "anticipo", "n", "PÁG. 4-11 · INTERCEPTAR", "Empieza a tiempo",
    {"int": "interceptar-0.2", "si": "si-0.2", "esp": "espacio-0.3", "ant": "antes-0.4", "ya": "si@2-0.1", "tar": "tarde-0.5"},
    [Toma("0", P411, foco(DER11, 50, 86, 391), zmax=Z, dur=0.3, marcas=[("T.int", P411.caja("intercepting a course at a higher speed", clip=(319, 40, 565, 120)), "magenta")])],
    notas=[("T.int", "magenta", "INTERCEPTAR UN CURSO", "¿<b>Cuándo</b> empezar el viraje?"),
           ("T.si", "amber", "SI VAS RÁPIDO", "Más espacio: empieza <b>antes</b>."),
           ("T.ya", "cyan", "SI YA REDUJISTE", "Puedes empezar <b>más tarde</b>.")],
    paneles=[("n-dib", ant, "T.si", None)],
    extra_js=[ocultar("#n-dib", "#n-2", "#n-t1", "#n-t2", "#n-r-p", "#n-l-p"), ver("#n-t1", "T.si+0.2"), *vuela("n-r", 230, "T.si+0.9", 3.0),
              'tl.to("#n-1", { opacity: 0.45, duration: 0.3 }, T.ya);', ver("#n-2", "T.ya", 0.3), ver("#n-t2", "T.ya+0.1"), *vuela("n-l", 60, "T.ya+0.2", 4.3)],
), "n"))

# 9) Repaso
rep = (f'<rect width="640" height="400" fill="{BG}" />'
       '<rect x="16" y="10" width="608" height="118" rx="14" fill="#10263a" stroke="var(--amber)" stroke-width="5" />'
       + txt(40, 58, "MÁS VELOCIDAD", "var(--amber)", size=38) + txt(40, 104, "Viraje más amplio", "var(--ink)", size=30)
       + '<path d="M500 108 A44 44 0 1 1 586 92" fill="none" stroke="var(--amber)" stroke-width="7" /><path d="M574 96 L588 114 L600 90 Z" fill="var(--amber)" />'
       + '<g id="q-b"><rect x="16" y="141" width="608" height="118" rx="14" fill="#10263a" stroke="var(--green)" stroke-width="5" />'
       + txt(40, 189, "MÁS INCLINACIÓN", "var(--green)", size=38) + txt(40, 235, "Viraje más cerrado", "var(--ink)", size=30)
       + '<path d="M526 216 A20 20 0 1 1 562 206" fill="none" stroke="var(--green)" stroke-width="7" /><path d="M550 208 L562 224 L574 202 Z" fill="var(--green)" /></g>'
       + '<g id="q-c"><rect x="16" y="272" width="608" height="118" rx="14" fill="#10263a" stroke="var(--cyan)" stroke-width="5" />'
       + txt(40, 320, "VIRAJE ESTÁNDAR", "var(--cyan)", size=38) + txt(40, 366, "Velocidad ÷ 10, + 7", "var(--ink)", size=30) + '</g>')
escenas.append(sin_vacio(contenido(
    "repaso", "q", "REPASO", "Recuerda",
    {"b": "más@3-0.1", "c": "estándar-0.5"},
    [{"kind": "panel", "svg": rep, "top": 540, "h": 400}],
    [],
    steps=[("raw", ocultar("#q-b", "#q-c")), ("show", "#q-b", "T.b"), ("show", "#q-c", "T.c")],
), "q"))

escenas.append(cierre("60", "Timón, alerones y factor de carga",
    f'        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--amber)" stroke-width="4" />\n'
    f'        {txt(320, 82, "COORDINACIÓN · FACTOR G", "var(--amber)", "middle", size=32)}', "coordinación-0.1"))

montar(EP, "59", "Aerodinámica", escenas)
print("EP59 escenas:", [e[0] for e in escenas])
