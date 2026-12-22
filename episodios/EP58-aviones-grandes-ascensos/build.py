"""Genera las escenas del EP58 (aviones grandes + ascensos + aceleración en crucero) con tools/escena.py y tools/carta.py.
Originales primero: pág. 4-10 (texto) y Fig. 4-11 (punto C, región de mando inverso) con zoom y resaltados. Dibujo propio solo donde
no hay figura: aproximación con potencia y velocidad, despegue, ángulo de ascenso y nivelada. Los dibujos no llevan cifras inventadas.
PRUEBA 1 «apertura en movimiento» (MOLDE 2026-12-20 §9): Fig. 4-11 desde el fotograma 0 y primer cambio de imagen antes de 1,5 s.
Sin momentos vacíos: las escenas cambian por corte, sin fundido a negro (sin_vacio).
Ejecutar desde la raíz: python episodios/EP58-aviones-grandes-ascensos/build.py"""
import json
import re
import sys

sys.path.insert(0, "tools")
from escena import contenido, cierre, montar
from carta import Pagina, Toma, carta, _vista
from instrumentos import M, cielo

EP = "episodios/EP58-aviones-grandes-ascensos"
PDF = "../curso-vuelo-instrumentos.pdf"
P48 = Pagina(EP, "pag4-8", PDF, 84)
P410 = Pagina(EP, "pag4-10", PDF, 86)
BG = "#0b1a2a"
Z = 2.4
FIG11 = (30, 408, 284, 578)
ZONA_C = (78, 490, 226, 584)       # punto C y parte plana de la Fig. 4-11
INVERSA = (40, 410, 222, 552)      # región de mando inverso
MC = (128, 526, 145, 549)          # letra y punto C
PLANA = (106, 534, 152, 549)       # tramo casi horizontal
IZQ, DER = (34, 278), (283, 527)   # columnas de la pág. 4-10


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
    """Región de lectura: ancho pt de una columna, centrada en las líneas y0–y1 (letra del manual ≈ 36 px en pantalla)."""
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
    return id_, h


def jet(id_, cx, cy, s=1.0, col="#e9f1f5", trazo="#0b2f63", tren=False):
    """Avión de transporte de perfil, nariz a la derecha (dibujo propio). Cabeceo: rotation negativa = nariz arriba."""
    vent = "".join(f'<rect x="{x}" y="-9" width="5" height="6" rx="2" fill="{trazo}" />' for x in range(-78, 84, 12))
    ruedas = (f'<g id="{id_}-tren"><path d="M-14 12 L-14 44 M104 12 L104 44" stroke="#8fa3b8" stroke-width="6" />'
              '<circle cx="-14" cy="46" r="8" fill="#1d1d1b" stroke="#8fa3b8" stroke-width="3" />'
              '<circle cx="104" cy="46" r="8" fill="#1d1d1b" stroke="#8fa3b8" stroke-width="3" /></g>') if tren else ""
    return (f'<g id="{id_}"><g transform="translate({cx} {cy}) scale({s})">{ruedas}'
            f'<path d="M-104 -12 L-146 -66 L-118 -66 L-70 -16 Z" fill="var(--cyan)" />'
            f'<path d="M-150 -10 Q-110 -18 -80 -18 L96 -18 Q134 -14 146 0 Q136 14 96 17 L-70 17 Q-120 10 -150 -10 Z" fill="{col}" />'
            f'{vent}<path d="M106 -13 L124 -10 L130 -4 L108 -4 Z" fill="{trazo}" />'
            f'<path d="M-134 -10 L-96 -10 L-118 2 L-148 2 Z" fill="#8fa3b8" />'
            f'<rect x="2" y="17" width="46" height="18" rx="8" fill="#5d6f82" />'
            f'<path d="M-34 6 L38 4 L-22 28 L-56 28 Z" fill="#8fa3b8" /></g></g>')


def flecha(id_, x0, y, largo, col, sentido=1, g=9):
    """Flecha horizontal desde x0; se estira con scaleX (svgOrigin en x0)."""
    x1 = x0 + sentido * largo
    return (f'<g id="{id_}"><line x1="{x0}" y1="{y}" x2="{x1 - sentido * 16}" y2="{y}" stroke="{col}" stroke-width="{g}" />'
            f'<path d="M{x1 - sentido * 22} {y - 15} L{x1} {y} L{x1 - sentido * 22} {y + 15} Z" fill="{col}" /></g>')


# --- Aproximación: avión arriba, potencia abajo, velocidad a la derecha (sin cifras: el manual dice "varios nudos") ---
YOBJ = 190                      # y de la velocidad objetivo en la escala


def aproximacion(p):
    marcas = "".join(f'<line x1="500" y1="{y}" x2="{530 if (y - 30) % 80 == 0 else 518}" y2="{y}" stroke="#8fa3b8" stroke-width="4" />' for y in range(30, 351, 20))
    return (f'<svg viewBox="0 0 640 420" width="640" height="420"><rect width="640" height="420" fill="{BG}" />'
            f'<svg x="0" y="0" width="460" height="262" viewBox="0 0 460 262">{cielo(460, 262, p + "-cielo")}'
            f'<path d="M0 236 Q120 214 240 232 T460 226 L460 262 L0 262 Z" fill="var(--chart-green)" />'
            f'<line x1="0" y1="70" x2="460" y2="196" stroke="var(--magenta)" stroke-width="4" stroke-dasharray="16 12" />'
            f'{jet(p + "-av", 200, 112, 0.95, tren=True)}</svg>'
            + txt(20, 310, "POTENCIA", "var(--ink)", size=32)
            + f'<rect x="20" y="334" width="420" height="50" rx="8" fill="#0a0f14" stroke="#3b4652" stroke-width="4" />'
            + f'<rect id="{p}-pot" x="24" y="338" width="412" height="42" rx="5" fill="var(--green)" />'
            + f'<line x1="271" y1="324" x2="271" y2="394" stroke="var(--cyan)" stroke-width="6" />'
            + f'<rect x="500" y="20" width="120" height="340" rx="8" fill="#0a0f14" stroke="#3b4652" stroke-width="4" />' + marcas
            + f'<line x1="500" y1="{YOBJ}" x2="620" y2="{YOBJ}" stroke="var(--cyan)" stroke-width="7" />'
            + f'<rect x="332" y="{YOBJ - 21}" width="168" height="42" rx="6" fill="#0a0f14" stroke="var(--cyan)" stroke-width="3" />'
            + txt(416, YOBJ + 10, "1.3 VSO", "var(--cyan)", "middle", size=30)
            + f'<g id="{p}-vel"><path d="M536 {YOBJ} L566 {YOBJ - 20} L618 {YOBJ - 20} L618 {YOBJ + 20} L566 {YOBJ + 20} Z" fill="var(--amber)" /></g>'
            + txt(560, 402, "VELOCIDAD", "var(--ink)", "middle", size=28) + '</svg>')


def pot(p, v, t, dur=0.5):
    return a(f"#{p}-pot", f'scaleX: {v}, svgOrigin: "24 359"', t, dur)


escenas = []

# 0) Gancho en movimiento: Fig. 4-11 desde el fotograma 0
avion_c = f'<g id="g-avion">{jet("g-av", 178, 520, 0.12, "#1b2a3a", "#e9f1f5")}</g>'
g = carta(
    "gancho", "g", "CAP. 4 · EP 58", "Aviones grandes",
    {"gra": "grande-0.05", "vel": "velocidad-0.1", "apr": "aproximación+0.5", "ep": "episodio-0.05", "asc": "ascensos-0.1", "ace": "aceleración-0.05"},
    [Toma("0", P48, FIG11, zmax=Z, dur=0.2),
     Toma("T.gra", P48, ZONA_C, zmax=Z, dur=0.35, directo=True, marcas=[("T.gra+0.45", MC, "cyan"), ("T.vel", PLANA, "amber")]),
     Toma("T.apr", P48, FIG11, zmax=Z, dur=0.4, directo=True),
     Toma("T.ep", P410, foco(IZQ, 369, 433), zmax=Z, dur=0.6, directo=True, marcas=[("T.ep+0.7", (34, 367, 114, 384), "amber")]),
     Toma("T.asc", P410, foco(IZQ, 658, 701), zmax=Z, dur=0.55, directo=True, marcas=[("T.asc+0.3", (34, 657, 80, 675), "green")]),
     Toma("T.ace", P410, foco(DER, 392, 442), zmax=Z, dur=0.55, directo=True, marcas=[("T.ace+0.4", (283, 391, 423, 406), "cyan")])],
    notas=[("T.ep", "cyan", "CAP. 4 · PÁG. 4-10", "Aviones grandes, <b>ascensos</b> y <b>aceleración en crucero</b>.")],
    sobre={"pag4-8": avion_c},
    extra_js=[f'tl.fromTo("#g-avion", {{ opacity: 0, x: -26, y: -8 }}, {{ opacity: 1, x: 0, y: 0, duration: 1.1, ease: "power2.out" }}, T.gra+0.3);',
              'tl.fromTo("#g-chip", { scale: 1 }, { scale: 1.08, duration: 0.2, yoyo: true, repeat: 1, transformOrigin: "0% 50%" }, T.ep);'],
)
g = sin_vacio(g, "g")
completa, figura = (json.dumps(_vista(P48, r, 0, 0.96, Z)) for r in (None, FIG11))
ini = '#g-cam-pag4-8", { transformOrigin: "0px 0px", ...'
assert g[1].count(ini + completa) == 1   # solo la pág. 4-8: la 4-10 mide lo mismo
g = (g[0], g[1].replace(ini + completa, ini + figura).replace('tl.fromTo("#g-visor", { y: 14 }, { y: 0,', 'tl.fromTo("#g-visor", { y: 0 }, { y: 0,')
     .replace('tl.fromTo("#g-tit", { y: 14 }', 'tl.fromTo("#g-tit", { y: 0 }'))
escenas.append(g)

# 1) Aviones grandes: 1.3 VSO → punto C → precisión
escenas.append(sin_vacio(carta(
    "grandes", "a", "PÁG. 4-10 · LARGE AIRPLANES", "Cerca del límite",
    {"per": "pérdida-0.4", "uno": "uno-0.3", "pun": "punto-0.4", "con": "controlar-0.3"},
    [Toma("0", P410, foco(IZQ, 384, 408, 104), zmax=Z, dur=0.8, marcas=[("T.per", P410.caja("higher stall speeds"), "amber")]),
     Toma("T.uno", P410, foco(IZQ, 396, 421, 104), zmax=Z, dur=0.6, directo=True, marcas=[("T.uno+0.4", P410.caja("near 1.3"), "cyan")]),
     Toma("T.pun", P48, ZONA_C, zmax=Z, dur=0.6, directo=True, marcas=[("T.pun+0.6", MC, "cyan")]),
     Toma("T.con", P410, foco(IZQ, 434, 446), zmax=Z, dur=0.6, directo=True, marcas=[("T.con+0.4", P410.caja("precise speed control is necessary"), "green")])],
    notas=[("T.per", "amber", "AVIONES GRANDES", "Su velocidad de pérdida es <b>más alta</b>."),
           ("T.uno", "cyan", "EN LA APROXIMACIÓN", "≈ <b>1.3 VSO</b>: 1.3 veces su velocidad de pérdida."),
           ("T.pun", "cyan", "PUNTO C · FIG. 4-11", "Ahí vuela <b>toda la aproximación final</b>."),
           ("T.con", "green", "TODO EL TIEMPO", "Control <b>preciso</b> de la velocidad.")],
), "a"))

# 2) Ejemplo: baja un poco la potencia → varios nudos menos → recupera muy despacio
escenas.append(sin_vacio(carta(
    "ejemplo", "e", "PÁG. 4-10 · EJEMPLO", "Un poquito menos",
    {"red": "reduces-0.1", "nud": "queda-0.1", "sub": "subes-0.1", "ace": "acelera-0.1", "por": "porque-0.1", "pla": "plana-0.3"},
    [Toma("0", P48, FIG11, zmax=Z, dur=0.2),
     Toma("T.por+0.3", P48, ZONA_C, zmax=Z, dur=0.4, directo=True, marcas=[("T.pla", PLANA, "amber")])],
    notas=[("0.3", "cyan", "POTENCIA CONOCIDA", "Mantiene la <b>velocidad objetivo</b>."),
           ("T.red", "red", "UN POQUITO MENOS", "Y quedas <b>varios nudos</b> más lento."),
           ("T.sub", "amber", "UN POQUITO MÁS", "Pero acelera <b>muy despacio</b>."),
           ("T.por", "amber", "PARTE PLANA DE LA CURVA", "Casi no sobra potencia para acelerar.")],
    paneles=[("e-sim", aproximacion("e"), None, "T.por-0.1")],
    extra_js=[f'tl.set("#e-pot", {{ scaleX: 0.6, svgOrigin: "24 359" }}, 0);',
              pot("e", 0.5, "T.red"), a("#e-vel", "y: 110", "T.nud", 1.3),
              pot("e", 0.66, "T.sub+0.4"), a("#e-vel", "y: 84", "T.ace", 2.0, "none"),
              'tl.fromTo("#e-av", { y: -3 }, { y: 4, duration: 3, yoyo: true, repeat: 3, ease: "sine.inOut" }, 0);'],
), "e"))

# 3) La solución y el riesgo
curva = f'<g id="s-punto"><circle cx="136" cy="542" r="5" fill="var(--amber)" stroke="#1d1d1b" stroke-width="1.4" /></g>'
escenas.append(sin_vacio(carta(
    "truco", "s", "PÁG. 4-10 · LA SOLUCIÓN", "Más de lo normal",
    {"mas": "más-0.1", "ace": "dejar-0.1", "vol": "volver+0.2", "fre": "si-0.05", "reg": "región-0.4", "hun": "empezar-0.3"},
    [Toma("0", P48, FIG11, zmax=Z, dur=0.2),
     Toma("T.fre+0.2", P48, INVERSA, zmax=Z, dur=0.6, directo=True, marcas=[("T.reg", (84, 417, 126, 449), "red")]),
     Toma("T.hun", P410, foco(IZQ, 283, 320, None, 200), zmax=Z, dur=0.6, directo=True, marcas=[("T.hun+0.5", P410.caja("could develop an unsafe sink rate"), "red")])],
    notas=[("T.mas", "green", "1 · MÁS POTENCIA", "Por un momento, <b>más de la normal</b>."),
           ("T.ace", "amber", "2 · DEJA QUE ACELERE", "Hasta la <b>velocidad objetivo</b>."),
           ("T.vol", "cyan", "3 · VUELVE", "A la potencia que <b>mantiene</b> la velocidad."),
           ("T.reg", "red", "REGIÓN DE MANDO INVERSO", "Más lento exige <b>más potencia</b>."),
           ("T.hun", "red", "SI NO CORRIGES YA", "Se <b>hunde</b> y sigue <b>perdiendo velocidad</b>.")],
    sobre={"pag4-8": curva},
    paneles=[("s-sim", aproximacion("s"), None, "T.fre-0.1")],
    extra_js=['tl.set("#s-pot", { scaleX: 0.66, svgOrigin: "24 359" }, 0);', 'tl.set("#s-vel", { y: 84 }, 0);',
              pot("s", 0.95, "T.mas"), a("#s-vel", "y: 0", "T.ace", 2.0), pot("s", 0.6, "T.vol"),
              'tl.fromTo("#s-av", { y: -3 }, { y: 4, duration: 3, yoyo: true, repeat: 2, ease: "sine.inOut" }, 0);',
              'tl.to("#s-punto", { keyframes: [{ x: -16, y: 1.4 }, { x: -31, y: 0 }, { x: -44, y: -5 }, { x: -58, y: -12 }], duration: 2.4, ease: "none" }, T.fre+0.8);'],
), "s"))

# 4) Ascensos: exceso de potencia
escenas.append(sin_vacio(carta(
    "ascensos", "u", "PÁG. 4-10 · CLIMBS", "¿Por qué sube?",
    {"asc": "asciende-0.2", "exc": "exceso-0.3", "sob": "sobra-0.4", "niv": "nivelado-0.5"},
    [Toma("0", P410, foco(IZQ, 664, 700), zmax=Z, dur=0.8, marcas=[("T.asc", P410.caja("ability for an aircraft to climb"), "cyan")]),
     Toma("T.exc", P410, foco(IZQ, 664, 700, 104), zmax=Z, dur=0.5, directo=True, marcas=[("T.exc+0.3", P410.caja("an excess", clip=(200, 675, 280, 690)), "amber")]),
     Toma("T.sob", P410, foco(DER, 43, 67), zmax=Z, dur=0.7, directo=True, marcas=[("T.sob+0.5", P410.caja("Excess power is the available power"), "amber"),
                                                                                     ("T.niv", P410.caja("required to maintain horizontal flight"), "green")])],
    notas=[("T.asc", "amber", "EXCESO DE POTENCIA", "Es lo que hace <b>ascender</b> al avión."),
           ("T.sob", "green", "LA QUE SOBRA", "Por encima de la necesaria para <b>volar nivelado</b>.")],
), "u"))

# 5) Potencia no es empuje
escenas.append(sin_vacio(carta(
    "potencia", "p", "PÁG. 4-10 · POWER / THRUST", "No son lo mismo",
    {"emp": "empuje@2-0.2", "fue": "fuerza-0.3", "pot": "potencia@2-0.2", "rap": "rápido-0.4"},
    [Toma("0", P410, foco(DER, 68, 104), zmax=Z, dur=0.8, marcas=[("0.9", P410.caja("power and thrust"), "amber")]),
     Toma("T.emp", P410, foco(DER, 155, 179), zmax=Z, dur=0.6, directo=True, marcas=[("T.fue", P410.caja("the force which imparts a change"), "cyan")]),
     Toma("T.pot", P410, foco(DER, 130, 142, 312), zmax=Z, dur=0.5, directo=True, marcas=[("T.pot+0.4", P410.caja("Power implies work rate"), "green")])],
    notas=[("T.emp", "cyan", "EMPUJE (THRUST)", "La <b>fuerza</b> que cambia la velocidad."),
           ("T.pot", "green", "POTENCIA (POWER)", "Qué tan <b>rápido</b> se hace un trabajo.")],
), "p"))

# 6) Despegue cerca de la velocidad de pérdida
desp = (f'<svg viewBox="0 0 640 420" width="640" height="420">{cielo(640, 420, "d-cielo")}'
        '<rect x="0" y="352" width="640" height="68" fill="var(--chart-green)" /><path d="M0 366 L560 366 L560 392 L0 392 Z" fill="#3b4652" />'
        '<line x1="14" y1="379" x2="550" y2="379" stroke="var(--ink)" stroke-width="5" stroke-dasharray="34 22" />'
        f'<g id="d-mov"><g id="d-gir">{jet("d-av", 180, 314, 1.15, tren=True)}<g id="d-emp">{flecha("d-fl", 352, 316, 110, "var(--green)")}</g></g></g>'
        + f'<g id="d-t1">{txt(24, 56, "EXCESO DE POTENCIA", "var(--green)", size=34)}</g>'
        + f'<g id="d-t2">{txt(24, 104, "= NO ENTRA EN PÉRDIDA", "var(--ink)", size=30)}</g></svg>')
escenas.append(sin_vacio(carta(
    "despegue", "d", "PÁG. 4-10 · DESPEGUE", "En el despegue",
    {"exc": "exceso-0.1", "des": "despegue-0.4", "no": "no-0.1", "fal": "falla-0.3", "com": "compensar-0.3"},
    [Toma("0", P410, foco(DER, 193, 254), zmax=Z, dur=0.3),
     Toma("T.fal+0.2", P410, foco(DER, 230, 254, 355), zmax=Z, dur=0.6, directo=True, marcas=[("T.fal+0.6", P410.caja("if an engine fails"), "red")]),
     Toma("T.com", P410, foco(DER, 243, 267, 355), zmax=Z, dur=0.5, directo=True, marcas=[("T.com+0.4", P410.caja("the loss of thrust with pitch"), "amber")])],
    notas=[("T.des", "green", "CERCA DE LA PÉRDIDA", "Sube lento, pero con <b>potencia de sobra</b>."),
           ("T.fal", "red", "SI FALLA UN MOTOR", "Se pierde <b>empuje</b>."),
           ("T.com", "amber", "COMPENSA CON", "<b>Cabeceo</b> y <b>velocidad</b>.")],
    paneles=[("d-dib", desp, None, "T.fal-0.1")],
    extra_js=[ocultar("#d-t1", "#d-t2"), ver("#d-t1", "T.exc"), ver("#d-t2", "T.no"),
              a("#d-mov", "x: 120", "0.1", 1.8, "power1.in"), a("#d-gir", 'rotation: -13, svgOrigin: "164 372"', "T.des", 0.9),
              a("#d-mov", "x: 145, y: -105", "T.des+0.45", 4.2, "power1.out"),
              'tl.to("#d-av-tren", { opacity: 0, duration: 0.6 }, T.des+2.2);'],
), "d"))

# 7) Ángulo de ascenso = empuje − resistencia
ang = (f'<svg viewBox="0 0 640 420" width="640" height="420">{cielo(640, 420, "n-cielo")}'
       '<line x1="20" y1="210" x2="620" y2="210" stroke="var(--ink)" stroke-width="3" stroke-dasharray="12 12" opacity="0.55" />'
       f'<g id="n-gir">{jet("n-av", 320, 210, 1.05)}{flecha("n-emp", 482, 210, 90, "var(--green)", 1, 12)}{flecha("n-res", 158, 210, 90, "var(--red)", -1, 12)}</g>'
       + txt(616, 56, "EMPUJE", "var(--green)", "end", size=34) + txt(24, 56, "RESISTENCIA", "var(--red)", size=34)
       + '<rect x="0" y="336" width="640" height="84" fill="#0b1a2a" />'
       + f'<g id="n-a">{txt(320, 384, "IGUALES → NIVELADO", "var(--cyan)", "middle", size=36)}</g>'
       + f'<g id="n-b">{txt(320, 384, "MÁS EMPUJE → SUBES", "var(--green)", "middle", size=36)}</g>'
       + f'<g id="n-c">{txt(320, 384, "MENOS EMPUJE → BAJAS", "var(--red)", "middle", size=36)}</g></svg>')
ORIG = 'svgOrigin: "320 210"'
escenas.append(sin_vacio(carta(
    "angulo", "n", "PÁG. 4-10 · ANGLE OF CLIMB", "Ángulo de ascenso",
    {"emp": "empuje-0.3", "si": "si-0.1", "may": "mayor-0.3", "men": "menor-0.3", "si2": "si@2-0.1", "si3": "si@3-0.1"},
    [Toma("0", P410, foco(DER, 280, 317, 355), zmax=Z, dur=0.8, marcas=[("T.emp", P410.caja("between thrust and drag"), "amber")])],
    notas=[("T.emp", "amber", "DEPENDE DE", "Empuje <b>menos</b> resistencia.")],
    paneles=[("n-dib", ang, "T.si-0.3", None)],
    extra_js=[ocultar("#n-dib", "#n-a", "#n-b", "#n-c"), ver("#n-a", "T.si+0.3"),
              'tl.to("#n-a", { opacity: 0, duration: 0.15 }, T.si2);', ver("#n-b", "T.si2+0.15", 0.25),
              'tl.to("#n-b", { opacity: 0, duration: 0.15 }, T.si3);', ver("#n-c", "T.si3+0.15", 0.25),
              a("#n-emp", 'scaleX: 1.4, svgOrigin: "482 210"', "T.si2", 0.5), a("#n-gir", f"rotation: -14, {ORIG}", "T.may", 0.7),
              a("#n-emp", 'scaleX: 0.5, svgOrigin: "482 210"', "T.si3", 0.4), a("#n-gir", f"rotation: 10, {ORIG}", "T.men-0.1", 0.7)],
), "n"))

# 8) Nivelar y acelerar
niv = (f'<svg viewBox="0 0 640 420" width="640" height="420">{cielo(640, 420, "r-cielo")}'
       '<line x1="0" y1="130" x2="640" y2="130" stroke="var(--magenta)" stroke-width="4" stroke-dasharray="16 12" />'
       + txt(24, 60, "TU ALTITUD", "var(--magenta)", size=32)
       + f'<g id="r-mov"><g id="r-gir">{jet("r-av", 0, 0, 0.95)}</g></g>'
       + '<rect x="0" y="296" width="640" height="124" fill="#0b1a2a" />' + txt(24, 338, "VELOCIDAD", "var(--ink)", size=32)
       + '<rect x="24" y="356" width="592" height="44" rx="8" fill="#0a0f14" stroke="#3b4652" stroke-width="4" />'
       + '<rect id="r-vel" x="28" y="360" width="584" height="36" rx="5" fill="var(--amber)" />' + txt(616, 338, "CRUCERO", "var(--cyan)", "end", size=32)
       + '</svg>')
escenas.append(sin_vacio(carta(
    "crucero", "r", "PÁG. 4-10 · CRUISE FLIGHT", "Deja que acelere",
    {"exc": "exceso-0.2", "lle": "llegar-0.2", "baj": "bajas-0.1", "ace": "acelera@2-0.1", "per": "pero-0.1", "red": "reduces-0.3", "tar": "tardará-0.3"},
    [Toma("0", P410, foco(DER, 456, 492), zmax=Z, dur=0.3),
     Toma("T.per+0.2", P410, foco(DER, 468, 492, 355), zmax=Z, dur=0.6, directo=True, marcas=[("T.red+0.2", P410.caja("reducing power too soon"), "red")]),
     Toma("T.tar", P410, foco(DER, 475, 492), zmax=Z, dur=0.5, directo=True, marcas=[("T.tar+0.4", P410.caja("results in a longer period of time"), "amber")])],
    notas=[("T.exc", "green", "EL MISMO EXCESO", "Primero te <b>sube</b>; después te <b>acelera</b>."),
           ("T.baj", "cyan", "AL LLEGAR", "Bajas el <b>cabeceo</b> y el avión acelera solo."),
           ("T.red", "red", "REDUCIR MUY PRONTO", "Tarda <b>más</b> en llegar a crucero.")],
    paneles=[("r-dib", niv, None, "T.per-0.1")],
    extra_js=['tl.set("#r-mov", { x: 130, y: 250 }, 0);', 'tl.set("#r-gir", { rotation: -14, svgOrigin: "0 0" }, 0);',
              'tl.set("#r-vel", { scaleX: 0.45, svgOrigin: "28 378" }, 0);',
              a("#r-mov", "x: 330, y: 130", "0.1", 4.6, "none"), a("#r-gir", 'rotation: 0, svgOrigin: "0 0"', "T.baj", 0.8),
              a("#r-mov", "x: 480", "T.baj+0.4", 2.6, "power1.in"), a("#r-vel", 'scaleX: 0.98, svgOrigin: "28 378"', "T.ace-0.4", 1.8, "power1.inOut")],
), "r"))

# 9) Repaso
rep = (f'<rect width="640" height="400" fill="{BG}" />'
       '<rect x="16" y="16" width="608" height="176" rx="14" fill="#10263a" stroke="var(--amber)" stroke-width="5" />'
       '<path d="M44 70 Q96 142 150 142 Q196 142 236 56" fill="none" stroke="var(--coral)" stroke-width="8" /><circle cx="152" cy="142" r="13" fill="var(--amber)" />'
       + txt(270, 84, "PARTE PLANA", "var(--amber)", size=38) + txt(270, 142, "Corrige con decisión", "var(--ink)", size=28)
       + '<g id="q-b"><rect x="16" y="208" width="608" height="176" rx="14" fill="#10263a" stroke="var(--cyan)" stroke-width="5" />'
       + '<line x1="36" y1="262" x2="246" y2="262" stroke="var(--magenta)" stroke-width="4" stroke-dasharray="12 9" />' + jet("q-av", 140, 300, 0.6)
       + txt(270, 276, "AL NIVELAR", "var(--cyan)", size=38) + txt(270, 326, "Deja que acelere", "var(--ink)", size=28)
       + txt(270, 362, "antes de reducir", "var(--ink)", size=28) + '</g>')
escenas.append(sin_vacio(contenido(
    "repaso", "q", "REPASO", "Recuerda",
    {"niv": "nivelar-0.3"},
    [{"kind": "panel", "svg": rep, "top": 540, "h": 400}],
    [],
    steps=[("raw", ocultar("#q-b")), ("show", "#q-b", "T.niv")],
), "q"))

escenas.append(cierre("59", "Los virajes",
    f'        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--amber)" stroke-width="4" />\n'
    f'        {txt(320, 82, "FUERZAS · RÉGIMEN · RADIO", "var(--amber)", "middle", size=32)}', "virajes-0.1"))

montar(EP, "58", "Aerodinámica", escenas)
print("EP58 escenas:", [e[0] for e in escenas])
