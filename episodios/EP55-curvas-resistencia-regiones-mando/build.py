"""Genera las escenas del EP55 (curvas de resistencia y regiones de mando) con tools/escena.py y tools/carta.py.
Originales primero: pág. 4-7 (Fig. 4-9 y 4-10 y su texto) y pág. 4-8, con resaltados y dibujos ENCIMA de las figuras.
Ejecutar desde la raíz: python episodios/EP55-curvas-resistencia-regiones-mando/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M, avion_lateral

EP = "episodios/EP55-curvas-resistencia-regiones-mando"
PDF = "../curso-vuelo-instrumentos.pdf"
F47, F48 = "FAA-H-8083-15B · pág. 4-7", "FAA-H-8083-15B · pág. 4-8"
P47 = Pagina(EP, "pag4-7", PDF, 83)
P48 = Pagina(EP, "pag4-8", PDF, 84)
BG = "#0b1a2a"
FA = (60, 40, 316, 236)            # Fig. 4-9 A (reactores)
FB = (316, 40, 566, 236)           # Fig. 4-9 B (hélice)
TXT1 = (66, 322, 316, 374)         # "power must equal drag…"
TXT2 = (66, 410, 316, 512)         # eficiencia de la hélice
F10 = (316, 344, 566, 556)         # Fig. 4-10
CTRL = (316, 574, 566, 708)        # Control Characteristics (pág. 4-7)
PELI = (30, 36, 282, 196)          # pág. 4-8: no implica peligro, amplifica errores
XM, YM, KP = 416.0, 492.7, 0.0073  # mínimo de la curva de la Fig. 4-10 (pt) y forma aproximada


def svg(cuerpo, h=420):
    return f'<svg viewBox="0 0 640 {h}" width="640" height="{h}"><rect x="0" y="0" width="640" height="{h}" fill="{BG}" />{cuerpo}</svg>'


def txt(x, y, s, col="var(--ink)", anchor="start", id_="", size=28):
    i = f'id="{id_}" ' if id_ else ""
    return f'<text {i}x="{x}" y="{y}" text-anchor="{anchor}" {M} font-size="{size}" fill="{col}">{s}</text>'


def ver(sel, t, dur=0.35):
    return f'tl.fromTo("{sel}", {{ opacity: 0 }}, {{ opacity: 1, duration: {dur} }}, {t});'


def ocultar(*sels):
    return f'tl.set({list(sels)!r}, {{ opacity: 0 }}, 0);'.replace("'", '"')


def curva_y(x):
    return YM - KP * (x - XM) ** 2


escenas = []

# 0) Gancho: curva en U; desde el mínimo, ir más lento pide MÁS potencia
pts = " ".join(f"{x},{300 - 0.0042 * (x - 300) ** 2:.1f}" for x in range(80, 541, 20))
g = (f'<line x1="30" y1="310" x2="620" y2="310" stroke="#1b2a3a" stroke-width="3" />'
     f'<line x1="30" y1="20" x2="30" y2="310" stroke="#1b2a3a" stroke-width="3" />'
     + txt(44, 40, "POTENCIA", "#1b2a3a") + txt(610, 300, "VELOCIDAD", "#1b2a3a", "end")
     + f'<polyline points="{pts}" fill="none" stroke="var(--red)" stroke-width="6" />'
     + f'<circle id="g-pt" cx="300" cy="300" r="14" fill="var(--amber)" stroke="#1b2a3a" stroke-width="3" />'
     + f'<g id="g-tx">{txt(300, 80, "MÁS LENTO", "#1b2a3a", "middle")}{txt(300, 116, "= MÁS POTENCIA", "var(--red)", "middle")}</g>')
escenas.append(gancho(
    "55", "Curvas de resistencia", "Regiones de mando", g,
    "Cap. 4 · Drag Curves · Regions of Command · págs. 4-6 a 4-8",
    {"ep": "episodio-0.05", "sub": "regiones-0.2", "des": "despacio-0.3", "mas": "más@2-0.1"},
    steps=[("raw", 'const gp = { x: 300 }; tl.to(gp, { x: 120, duration: 1.6, ease: "power1.inOut", onUpdate: () => { '
                   'const c = document.querySelector("#g-pt"); c.setAttribute("cx", gp.x); c.setAttribute("cy", 300 - 0.0042 * (gp.x - 300) ** 2); } }, T.des);'),
           ("raw", ver("#g-tx", "T.mas"))],
    cap=4,
))

# 1) La curva: inducida + parásita = total. A = empuje (reactores), B = potencia (hélice)
escenas.append(carta(
    "curva", "c", "FIG. 4-9 · CURVAS", "La curva",
    {"jun": "juntas-0.3", "ind": "inducida@1-0.2", "par": "parásita@1-0.2", "tot": "total-0.2", "baj": "baja-0.2",
     "rap": "rápido-0.3", "rea": "reacción-0.4", "pot": "potencia@1-0.5", "cap": "capítulo-0.3"},
    [Toma("0", P47, FA, zmax=2.4, marcas=[("T.ind", (219, 187, 261, 197), "green"),
                                               ("T.par", (266, 87, 294, 107), "cyan"),
                                               ("T.tot", (191, 90, 224, 102), "red"),
                                               ("T.rea", (194, 49, 242, 63), "amber")]),
     Toma("T.pot", P47, FB, zmax=2.4, marcas=[("T.pot+0.3", (392, 49, 497, 63), "amber"),
                                               ("T.pot+0.6", (407, 94, 445, 115), "red")])],
    notas=[("T.ind", "green", "INDUCIDA + PARÁSITA", "Juntas dan la <b>resistencia total</b>: la curva de resistencia."),
           ("T.baj", "cyan", "CADA UNA A SU VELOCIDAD", "Inducida: alta <b>a baja velocidad</b>. Parásita: crece <b>al ir rápido</b>."),
           ("T.rea", "amber", "GRÁFICA A", "<b>Empuje</b> requerido: aviones a <b>reacción</b>."),
           ("T.pot", "amber", "GRÁFICA B · LA DE ESTE CAPÍTULO", "<b>Potencia</b> requerida: aviones de <b>hélice</b>.")],
    fuente=F47,
))

# 2) Potencia = resistencia; curva de potencia requerida; mínimo = L/DMAX
escenas.append(carta(
    "minimo", "m", "PÁG. 4-7 · POTENCIA REQUERIDA", "El mínimo",
    {"con": "constante-0.3", "igu": "igual-0.2", "req": "requerida-0.3", "pun": "punto-0.3", "mej": "mejor-0.2"},
    [Toma("0", P47, TXT1, zmax=2.4, marcas=[("T.igu", (72, 332, 311, 344), "amber"),
                                             ("T.req", (72, 357, 311, 369), "cyan")]),
     Toma("T.pun-0.3", P47, FB, zmax=2.4, marcas=[("T.pun+0.2", (370, 142, 401, 170), "green"),
                                                   ("T.mej", (414, 133, 439, 146), "amber")])],
    notas=[("T.igu", "amber", "VELOCIDAD CONSTANTE", "<b>Potencia = resistencia</b>: por eso es la curva de <b>potencia requerida</b>."),
           ("T.pun", "green", "SU PUNTO MÁS BAJO", "Resistencia <b>mínima</b>: la mejor relación sustentación/resistencia (<b>L/DMAX</b>).")],
    fuente=F47,
))

# 3) La hélice: 80–88 % de eficiencia; 160 hp → ≈ 128 hp útiles
bar = svg(txt(320, 50, "MOTOR → HÉLICE", "var(--ink)", "middle")
          + '<rect x="60" y="110" width="520" height="70" rx="10" fill="#3b4652" />' + txt(320, 156, "160 hp DEL MOTOR", "var(--ink)", "middle")
          + '<rect id="h-b2" x="60" y="230" width="416" height="70" rx="10" fill="var(--green)" opacity="0.55" />' + txt(268, 276, "≈ 128 hp ÚTILES", "var(--ink)", "middle")
          + '<line x1="476" y1="214" x2="476" y2="316" stroke="var(--red)" stroke-width="4" stroke-dasharray="8 6" />'
          + txt(528, 276, "≈ 80 %", "var(--amber)", "middle") + txt(320, 380, "EL RESTO ES ENERGÍA PERDIDA", "var(--red)", "middle"))
escenas.append(carta(
    "helice", "h", "PÁG. 4-7 · LA HÉLICE", "La hélice",
    {"det": "detalle-0.2", "och": "ochenta@1-0.2", "mot": "motor@2-0.2", "vei": "veintiocho-0.2"},
    [Toma("0", P47, TXT2, zmax=2.4, marcas=[("T.och", (72, 420, 312, 431), "amber")])],
    notas=[("T.det", "cyan", "NO APROVECHA TODO", "La hélice no convierte toda la potencia del motor."),
           ("T.och", "amber", "SU MEJOR EFICIENCIA", "Entre el <b>80</b> y el <b>88 %</b>.")],
    fuente=F47,
    paneles=[("h-dib", bar, "T.mot-0.2", None)],
    extra_js=[ocultar("#h-dib"), 'tl.from("#h-b2", { scaleX: 0, svgOrigin: "60 265", duration: 0.9, ease: "power2.out" }, T.vei-0.4);'],
))

# 4) Regiones de mando: Fig. 4-10 ORIGINAL con las dos regiones coloreadas encima
reg = (f'<rect id="r-ri" x="336" y="372" width="{XM + 0.7 - 336:.1f}" height="142" fill="#ffb020" fill-opacity="0.28" />'
       f'<rect id="r-rn" x="{XM + 0.7:.1f}" y="372" width="{552 - XM:.1f}" height="142" fill="#22c55e" fill-opacity="0.22" />'
       f'<circle id="r-mn" cx="{XM}" cy="{YM}" r="3.6" fill="#ffb020" stroke="#05080b" stroke-width="0.8" />')
escenas.append(carta(
    "regiones", "r", "FIG. 4-10 · REGIONES DE MANDO", "Regiones de mando",
    {"aho": "regiones-0.3", "der": "derecha-0.2", "nor": "normal-0.2", "agr": "añades-0.2", "izq": "izquierda-0.2",
     "inv": "inverso-0.2", "des": "despacio-0.2", "ind": "inducida-0.3"},
    [Toma("0", P47, F10, zmax=2.4, marcas=[("T.nor", (419, 376, 460, 411), "green"),
                                            ("T.inv", (372, 369, 414, 404), "amber")])],
    notas=[("T.der", "green", "A LA DERECHA DEL MÍNIMO · NORMAL", "Para ir <b>más rápido</b>, añades <b>potencia</b>."),
           ("T.izq", "amber", "A LA IZQUIERDA · INVERSO", "Para ir <b>más despacio</b>, necesitas <b>más potencia</b> (resistencia inducida).")],
    fuente=F47,
    sobre={"pag4-7": reg},
    extra_js=[ocultar("#r-ri", "#r-rn", "#r-mn"), ver("#r-mn", "T.der-0.3"), ver("#r-rn", "T.der"), ver("#r-ri", "T.izq")],
))

# 5) Una misma potencia, dos velocidades: puntos 1 y 2 (encima de la figura original)
X1, X2 = 376.0, 456.7
dos = (f'<line id="d-ln" x1="340" y1="481" x2="494" y2="481" stroke="#ffb020" stroke-width="2.6" />'
       f'<circle id="d-p1" cx="{X1}" cy="{curva_y(X1):.1f}" r="5" fill="none" stroke="#ffb020" stroke-width="2" />'
       f'<circle id="d-p2" cx="{X2}" cy="{curva_y(X2):.1f}" r="5" fill="none" stroke="#22d3ee" stroke-width="2" />')
escenas.append(carta(
    "dos", "d", "FIG. 4-10 · PUNTOS 1 Y 2", "Dos velocidades",
    {"mir": "mira-0.2", "mis": "misma-0.2", "uno": "uno-0.2", "do2": "dos@2-0.2"},
    [Toma("0", P47, F10, zmax=2.4, marcas=[("T.uno", (371, 463, 380, 477), "amber"), ("T.do2", (452, 463, 461, 477), "cyan")])],
    notas=[("T.mis", "amber", "UNA MISMA POTENCIA", "<b>Dos velocidades</b> posibles."),
           ("T.uno", "amber", "1 · LENTO", "Mucha resistencia <b>inducida</b>."),
           ("T.do2", "cyan", "2 · RÁPIDO", "Mucha resistencia <b>parásita</b>.")],
    fuente=F47,
    sobre={"pag4-7": dos},
    extra_js=[ocultar("#d-ln", "#d-p1", "#d-p2"), ver("#d-ln", "T.mis"), ver("#d-p1", "T.uno"), ver("#d-p2", "T.do2"),
              'tl.fromTo("#d-p1", { scale: 1 }, { scale: 1.8, svgOrigin: "%s %s", duration: 0.3, yoyo: true, repeat: 3 }, T.uno);' % (X1, f"{curva_y(X1):.1f}"),
              'tl.fromTo("#d-p2", { scale: 1 }, { scale: 1.8, svgOrigin: "%s %s", duration: 0.3, yoyo: true, repeat: 3 }, T.do2);' % (X2, f"{curva_y(X2):.1f}")],
))

# 6) Características de control (texto original de la pág. 4-7)
escenas.append(carta(
    "control", "k", "PÁG. 4-7 · CONTROL", "En la práctica",
    {"cas": "casi@1-0.2", "tie": "tiende@1-0.2", "inv": "inversa-0.2", "peq": "pequeños-0.3", "ahi": "ahí-0.2", "pre": "precisión-0.3"},
    [Toma("0", P47, CTRL, zmax=2.4, marcas=[("T.cas", (321, 580, 560, 592), "green"),
                                             ("T.tie", (321, 680, 561, 704), "green"),
                                             ("T.inv", (321, 605, 560, 629), "amber"),
                                             ("T.peq", (321, 630, 561, 654), "amber")])],
    notas=[("T.cas", "green", "REGIÓN NORMAL", "Crucero, ascenso y maniobras: el avión <b>tiende a mantener</b> su velocidad."),
           ("T.inv", "amber", "REGIÓN INVERSA", "Fases <b>lentas</b> del despegue y del aterrizaje."),
           ("T.ahi", "red", "AHÍ, OJO", "Casi no mantiene su velocidad: <b>contrólala con precisión</b>.")],
    fuente=F47,
))

# 7) No es peligroso, pero amplifica los errores (pág. 4-8 original)
escenas.append(carta(
    "peligro", "p", "PÁG. 4-8 · OJO", "Amplifica errores",
    {"pel": "peligroso-0.2", "amp": "amplifica-0.2", "hel": "manual-0.3"},
    [Toma("0", P48, PELI, zmax=2.4, marcas=[("T.pel", (36, 130, 276, 154), "cyan"), ("T.amp", (36, 155, 276, 179), "red")])],
    notas=[("T.pel", "cyan", "NO ES PELIGROSA POR SÍ MISMA", "Pero <b>amplifica</b> cualquier error de técnica."),
           ("T.hel", "amber", "AVIÓN Y HELICÓPTERO", "El manual <b>no los compara</b> en esta sección.")],
    fuente=F48,
))

# 8) Repaso: la U con sus dos lados
pts2 = " ".join(f"{x},{322 - 0.0022 * (x - 320) ** 2:.1f}" for x in range(60, 601, 20))
rep = (f'<rect x="0" y="0" width="640" height="340" fill="{BG}" />'
       f'<rect id="q-i" x="40" y="20" width="280" height="300" fill="#ffb020" fill-opacity="0.16" />'
       f'<rect id="q-n" x="320" y="20" width="280" height="300" fill="#22c55e" fill-opacity="0.16" />'
       f'<polyline points="{pts2}" fill="none" stroke="var(--red)" stroke-width="6" />'
       + txt(180, 60, "INVERSO", "var(--amber)", "middle") + txt(180, 96, "lento → +POT", "var(--ink)", "middle")
       + txt(460, 60, "NORMAL", "var(--green)", "middle") + txt(460, 96, "+POT → rápido", "var(--ink)", "middle"))
escenas.append(contenido(
    "repaso", "q", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "izq": "izquierda-0.2", "vig": "izquierda+0.8"},
    [{"kind": "panel", "svg": rep}],
    [("EN LA REGIÓN INVERSA", "amber", "La velocidad se <b>vigila con precisión</b>.", "T.vig")],
    steps=[("raw", ocultar("#q-i")), ("show", "#q-i", "T.izq")],
))

escenas.append(cierre("56", "Estabilidad de velocidad",
    f'        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--amber)" stroke-width="4" />\n'
    f'        {txt(320, 82, "MANDO NORMAL E INVERSO", "var(--amber)", "middle")}', "estabilidad-0.1"))

montar(EP, "55", "Aerodinámica", escenas)
print("EP55 escenas:", [e[0] for e in escenas])
