"""Genera las escenas del EP54 (sustentación y relación cabeceo/potencia) con tools/escena.py y tools/carta.py.
Regla de recursos (2026-12-16): primero el original del manual (pág. 4-6, Fig. 4-8) con dibujos ENCIMA; dibujo propio solo
para lo que no tiene original (gancho, pantalla dividida del ejemplo, helicóptero).
Ejecutar desde la raíz: python episodios/EP54-sustentacion-cabeceo-potencia/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M, avion_lateral, avion_atras, indicador, altimetro, cielo

EP = "episodios/EP54-sustentacion-cabeceo-potencia"
PDF = "../curso-vuelo-instrumentos.pdf"
F46 = "FAA-H-8083-15B · pág. 4-6"
P46 = Pagina(EP, "pag4-6", PDF, 82)
BG = "#0b1a2a"
LIFT = (30, 452, 282, 552)        # sección "Lift" (pt)
MAGN = (30, 556, 282, 652)        # magnitud de la sustentación
FIG = (286, 34, 568, 252)         # Figura 4-8
PITCH = (280, 266, 530, 414)      # Pitch/Power Relationship (columna derecha)
POT = (280, 416, 530, 500)        # acelerador y método preciso
ACEL = (280, 505, 530, 626)       # acelerar / desacelerar


def svg(cuerpo, h=420):
    return f'<svg viewBox="0 0 640 {h}" width="640" height="{h}"><rect x="0" y="0" width="640" height="{h}" fill="{BG}" />{cuerpo}</svg>'


def txt(x, y, s, col="var(--ink)", anchor="start", id_="", size=28):
    i = f'id="{id_}" ' if id_ else ""
    return f'<text {i}x="{x}" y="{y}" text-anchor="{anchor}" {M} font-size="{size}" fill="{col}">{s}</text>'


def flecha(id_, x, y0, y1, col="var(--amber)", w=10):
    """Flecha vertical de (x, y0) hacia arriba hasta y1 (y1 < y0)."""
    return (f'<g id="{id_}"><line x1="{x}" y1="{y0}" x2="{x}" y2="{y1 + 18}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" />'
            f'<path d="M{x - 16} {y1 + 22} L{x} {y1} L{x + 16} {y1 + 22} Z" fill="{col}" /></g>')


def ver(sel, t, dur=0.35):
    return f'tl.fromTo("{sel}", {{ opacity: 0 }}, {{ opacity: 1, duration: {dur} }}, {t});'


def ocultar(*sels):
    return f'tl.set({list(sels)!r}, {{ opacity: 0 }}, 0);'.replace("'", '"')


escenas = []

# 0) Gancho: el avión se inclina y la sustentación se inclina con él (no siempre "arriba")
g = (f'<line x1="320" y1="20" x2="320" y2="320" stroke="var(--cyan)" stroke-width="3" stroke-dasharray="10 8" opacity="0.7" />'
     + txt(334, 46, "ARRIBA", "var(--cyan)")
     + '<g id="g-gr">' + flecha("g-li", 320, 220, 70) + avion_atras("g-av", 320, 236, "#1b2a3a", 0.8) + "</g>"
     + txt(624, 322, "SUSTENTACIÓN ⊥ ALA", "var(--amber)", "end", id_="g-lb"))
escenas.append(gancho(
    "54", "Sustentación", "Cabeceo y potencia", g,
    "Cap. 4 · Lift · Pitch/Power Relationship · pág. 4-6",
    {"ep": "episodio-0.05", "sub": "cabeceo-0.2", "sie": "siempre-0.1"},
    steps=[("raw", 'tl.to("#g-gr", { rotation: -32, svgOrigin: "320 236", duration: 1.1, ease: "power2.inOut" }, T.sie);')],
    cap=4,
))

# 1) Dirección: perpendicular al viento relativo y al eje lateral; referida al ala
banq = svg(cielo(640, 420, "d-cl")
           + f'<line x1="320" y1="30" x2="320" y2="400" stroke="var(--ink)" stroke-width="3" stroke-dasharray="10 8" opacity="0.6" />'
           + txt(334, 60, "SUELO: ARRIBA", "var(--ink)")
           + '<g id="d-gr">' + flecha("d-li", 320, 250, 90) + avion_atras("d-av", 320, 266, "#16222e", 0.85) + "</g>"
           + txt(320, 396, "LA SUSTENTACIÓN SE INCLINA", "var(--amber)", "middle"))
escenas.append(carta(
    "direccion", "d", "PÁG. 4-6 · LIFT", "Hacia dónde",
    {"per": "perpendicular-0.2", "lat": "lateral-0.2", "ref": "referida-0.2", "inc": "inclinas-0.2", "olv": "olvidar-0.2"},
    [Toma("0", P46, LIFT, zmax=2.4, marcas=[("T.per", (36, 475, 276, 499), "amber"),
                                                     ("T.ref", (36, 500, 275, 512), "cyan"),
                                                     ("T.olv", (36, 500, 275, 537), "red")])],
    notas=[("T.per", "amber", "SIEMPRE PERPENDICULAR", "Al <b>viento relativo</b> y al <b>eje lateral</b>."),
           ("T.ref", "cyan", "REFERIDA AL ALA", "No al suelo: <b>no siempre apunta hacia arriba</b>."),
           ("T.olv", "red", "ERROR FRECUENTE", "Olvidarlo causa <b>muchos errores</b> al aprender a volar.")],
    fuente=F46,
    paneles=[("d-dib", banq, "T.inc-0.3", "T.olv-0.4")],
    extra_js=[ocultar("#d-dib"), 'tl.to("#d-gr", { rotation: -30, svgOrigin: "320 266", duration: 1.0, ease: "power2.inOut" }, T.inc);'],
))

# 2) Magnitud: densidad, área del ala, velocidad, tipo de ala y AOA
escenas.append(carta(
    "magnitud", "m", "PÁG. 4-6 · LIFT", "Cuánta",
    {"dep": "depende-0.2", "den": "densidad-0.2", "tip": "también-0.2"},
    [Toma("0", P46, MAGN, zmax=2.4, marcas=[("T.den", (36, 575, 276, 587), "amber"),
                                             ("T.tip", (36, 588, 196, 599), "cyan")])],
    notas=[("T.den", "amber", "DEPENDE DE", "La <b>densidad</b> del aire, el <b>área del ala</b> y la <b>velocidad</b>."),
           ("T.tip", "cyan", "Y TAMBIÉN", "Del <b>tipo de ala</b> y del <b>AOA</b>.")],
    fuente=F46,
))

# 3) Figura 4-8 ORIGINAL: CL frente a AOA; encima, los puntos de 2°, 11° y 20° sobre la curva
X0, DX = 317.3, 7.77             # eje x: 0° y pt por grado
Y0, DY = 200.0, 77.1             # eje y: CL 0 y pt por unidad de CL
PTS = [("2", 2, 0.16), ("11", 11, 0.88), ("20", 20, 1.5)]
sobre = ""
for k, a, cl in PTS:
    x, y = X0 + a * DX, Y0 - cl * DY
    sobre += (f'<g id="f-p{k}"><line x1="{x:.1f}" y1="{Y0}" x2="{x:.1f}" y2="{y:.1f}" stroke="#ffb020" stroke-width="1.6" stroke-dasharray="3 2" />'
              f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" fill="#ffb020" stroke="#05080b" stroke-width="0.8" /></g>')
xm = X0 + 20 * DX
sobre += f'<line id="f-mx" x1="{X0}" y1="{Y0 - 1.5 * DY:.1f}" x2="{xm:.1f}" y2="{Y0 - 1.5 * DY:.1f}" stroke="#ef4444" stroke-width="1.8" stroke-dasharray="4 2" />'
escenas.append(carta(
    "grafica", "f", "FIG. 4-8 · CL FRENTE A AOA", "La gráfica",
    {"mir": "mira-0.2", "dos": "dos-0.2", "onc": "once-0.2", "vei": "veinte-0.2", "max": "máximo-0.2",
     "cae": "cae-0.2", "con": "controla-0.2"},
    [Toma("0", P46, FIG, zmax=2.4, marcas=[("T.dos", (300, 214, 320, 232), "cyan"),
                                            ("T.onc", (366, 212, 392, 232), "cyan"),
                                            ("T.vei", (438, 210, 464, 230), "amber"),
                                            ("T.max", (314, 76, 334, 92), "amber"),
                                            ("T.cae", (474, 68, 495, 84), "red")])],
    notas=[("T.dos", "cyan", "2° DE ÁNGULO DE ATAQUE", "Coeficiente de sustentación (CL) <b>pequeño</b>."),
           ("T.onc", "cyan", "11°", "El CL ya es <b>mucho mayor</b>."),
           ("T.vei", "amber", "≈ 20° · CL-MAX = 1.5", "Más ángulo → la sustentación <b>cae</b>: <b>pérdida</b> (stall)."),
           ("T.con", "green", "SE CONTROLA CON", "El <b>ángulo de ataque</b> y la <b>velocidad</b>.")],
    fuente=F46,
    sobre={"pag4-6": sobre},
    extra_js=[ocultar("#f-p2", "#f-p11", "#f-p20", "#f-mx"),
              ver("#f-p2", "T.dos"), ver("#f-p11", "T.onc"), ver("#f-p20", "T.vei"), ver("#f-mx", "T.max")],
))

# 4) Cabeceo: menos velocidad → más cabeceo; el elevador; el CG atrás
cab = svg(cielo(640, 420, "c-cl")
          + '<g id="c-av-g">' + avion_lateral("c-av", 330, 220, "#16222e", 1.25) + "</g>"
          + f'<g id="c-fl"><line x1="150" y1="200" x2="150" y2="292" stroke="var(--red)" stroke-width="8" stroke-linecap="round" />'
          f'<path d="M136 286 L150 310 L164 286 Z" fill="var(--red)" /></g>'
          + txt(120, 350, "COLA ABAJO", "var(--red)", "middle", id_="c-t1")
          + txt(500, 120, "NARIZ ARRIBA", "var(--green)", "middle", id_="c-t2")
          + txt(320, 400, "MÁS AOA → MÁS SUSTENTACIÓN", "var(--amber)", "middle", id_="c-t3"))
escenas.append(carta(
    "cabeceo", "c", "PÁG. 4-6 · PITCH/POWER", "El cabeceo",
    {"vel": "velocidad-0.2", "sub": "subir-0.2", "ele": "elevador-0.2", "hal": "halar-0.2", "nar": "nariz-0.2",
     "aum": "aumentan-0.2", "nor": "normalmente-0.2", "cen": "centro-0.2"},
    [Toma("0", P46, PITCH, zmax=2.4, marcas=[("T.sub", (285, 273, 525, 285), "amber"),
                                              ("T.ele", (285, 286, 525, 297), "cyan"),
                                              ("T.nor", (285, 323, 525, 347), "red"),
                                              ("T.cen", (285, 361, 525, 385), "green")])],
    notas=[("T.sub", "amber", "MENOS VELOCIDAD", "Para la misma sustentación, <b>sube el cabeceo</b>."),
           ("T.ele", "cyan", "EL ELEVADOR", "Controla el cabeceo y con él el <b>ángulo de ataque</b>."),
           ("T.nor", "red", "EL ELEVADOR EMPUJA LA COLA", "Hacia abajo, y eso <b>cuesta energía</b>."),
           ("T.cen", "green", "CG MÁS ATRÁS", "Menos fuerza en la cola → <b>más energía</b> para el rendimiento.")],
    fuente=F46,
    paneles=[("c-dib", cab, "T.hal-0.3", "T.nor-0.5")],
    extra_js=[ocultar("#c-dib", "#c-fl", "#c-t1", "#c-t2", "#c-t3"),
              'tl.to("#c-av", { rotation: -12, svgOrigin: "330 220", duration: 1.0, ease: "power2.inOut" }, T.hal);',
              ver("#c-fl", "T.hal+0.2"), ver("#c-t1", "T.hal+0.2"), ver("#c-t2", "T.nar"), ver("#c-t3", "T.aum")],
))

# 5) Potencia: acelerador = velocidad; cabeceo para la trayectoria + potencia para la velocidad
escenas.append(carta(
    "potencia", "p", "PÁG. 4-6 · PITCH/POWER", "La potencia",
    {"ace": "acelerador-0.2", "pre": "preciso-0.2", "tra": "trayectoria-0.2", "cam": "cambio@1-0.2"},
    [Toma("0", P46, POT, zmax=2.4, marcas=[("T.ace", (285, 423, 525, 435), "cyan"),
                                            ("T.pre", (285, 436, 525, 472), "amber"),
                                            ("T.cam", (285, 473, 524, 497), "green")])],
    notas=[("T.ace", "cyan", "ACELERADOR", "Controla la <b>velocidad</b>."),
           ("T.tra", "amber", "EL MÉTODO MÁS PRECISO", "<b>Cabeceo</b> → trayectoria · <b>potencia</b> → velocidad. A la vez."),
           ("T.cam", "green", "VAN JUNTOS", "Un cambio de cabeceo pide <b>un cambio de potencia</b>, y al revés.")],
    fuente=F46,
))

# 6) Ejemplo en pantalla dividida (regla 4B): avión de perfil arriba; velocidad, actitud y altitud abajo
CY = 336
asi = (f'<circle cx="110" cy="{CY}" r="76" fill="#0a0f14" /><circle cx="110" cy="{CY}" r="76" fill="none" stroke="#3b4652" stroke-width="7" />'
       + "".join(f'<line x1="110" y1="{CY - 72}" x2="110" y2="{CY - 60}" stroke="var(--ink)" stroke-width="3" transform="rotate({a} 110 {CY})" />'
                 for a in range(-120, 150, 30))
       + f'<path d="M-30 0 A76 76 0 0 1 30 0" transform="translate(110 {CY - 64})" fill="none" />'
       + f'<g id="e-asi"><path d="M106 {CY + 10} L110 {CY - 62} L114 {CY + 10} Z" fill="var(--ink)" /></g>'
       + f'<circle cx="110" cy="{CY}" r="6" fill="var(--ink)" />')
pot = (f'<rect x="24" y="40" width="34" height="150" rx="6" fill="#0a0f14" stroke="#3b4652" stroke-width="3" />'
       f'<rect id="e-pot" x="28" y="44" width="26" height="142" rx="4" fill="var(--green)" />' + txt(72, 66, "POT", "var(--green)"))
ej = svg(cielo(640, 236, "e-cl")
         + pot
         + '<g id="e-grp">' + flecha("e-li", 360, 108, 26) + avion_lateral("e-av", 360, 120, "#16222e", 0.9) + "</g>"
         + f'<rect x="0" y="236" width="640" height="184" fill="{BG}" />'
         + txt(110, 254, "VEL", "var(--cyan)", "middle") + txt(320, 254, "ACTITUD", "var(--cyan)", "middle") + txt(530, 254, "ALT", "var(--cyan)", "middle")
         + asi + indicador("e-ai", 320, CY, r=76) + altimetro("e-alt", 530, CY, r=76))
escenas.append(carta(
    "ejemplo", "e", "PÁG. 4-6 · EJEMPLO", "Ejemplo",
    {"eje": "ejemplo-0.2", "das": "das-0.1", "vel": "velocidad-0.1", "sus": "sustentación@1-0.1", "baj": "bajas-0.1",
     "des": "desacelerar-0.1", "red": "reduces-0.1", "su2": "sustentación@2-0.1", "sbe": "subes-0.1"},
    [Toma("0", P46, ACEL, zmax=2.4, marcas=[("T.eje", (285, 511, 525, 535), "amber")])],
    notas=[("T.eje", "amber", "ACELERAR A ALTITUD CONSTANTE", "+ potencia → + velocidad → + sustentación → <b>baja la nariz</b>."),
           ("T.des", "cyan", "DESACELERAR", "− potencia → − sustentación → <b>sube la nariz</b>. Altitud: <b>igual</b>.")],
    fuente=F46,
    paneles=[("e-dib", ej, "T.das-0.4", None)],
    extra_js=[
        ocultar("#e-dib"),
        'tl.set("#e-pot", { scaleY: 0.5, svgOrigin: "41 186" }, 0);',
        'tl.to("#e-pot", { scaleY: 0.9, svgOrigin: "41 186", duration: 0.6, ease: "power2.out" }, T.das);',
        f'tl.to("#e-asi", {{ rotation: 70, svgOrigin: "110 {CY}", duration: 1.4, ease: "power1.inOut" }}, T.vel);',
        'tl.to("#e-li", { scaleY: 1.35, svgOrigin: "360 108", duration: 0.7 }, T.sus);',
        'tl.to("#e-grp", { y: -16, duration: 0.7, ease: "power1.out" }, T.sus);',
        f'tl.to("#e-alt-ag", {{ rotation: 40, svgOrigin: "530 {CY}", duration: 0.7 }}, T.sus);',
        'tl.to("#e-av", { rotation: 5, svgOrigin: "360 120", duration: 0.7, ease: "power2.inOut" }, T.baj);',
        'tl.to("#e-ai-hz", { y: -10, duration: 0.7, ease: "power2.inOut" }, T.baj);',
        'tl.to("#e-li", { scaleY: 1, svgOrigin: "360 108", duration: 0.7 }, T.baj);',
        'tl.to("#e-grp", { y: 0, duration: 0.7 }, T.baj);',
        f'tl.to("#e-alt-ag", {{ rotation: 0, svgOrigin: "530 {CY}", duration: 0.7 }}, T.baj);',
        'tl.to("#e-av", { rotation: 0, svgOrigin: "360 120", duration: 0.6 }, T.des-0.2);',
        'tl.to("#e-ai-hz", { y: 0, duration: 0.6 }, T.des-0.2);',
        'tl.to("#e-pot", { scaleY: 0.3, svgOrigin: "41 186", duration: 0.6, ease: "power2.out" }, T.red);',
        f'tl.to("#e-asi", {{ rotation: -20, svgOrigin: "110 {CY}", duration: 1.4, ease: "power1.inOut" }}, T.red+0.2);',
        'tl.to("#e-li", { scaleY: 0.7, svgOrigin: "360 108", duration: 0.7 }, T.su2);',
        'tl.to("#e-grp", { y: 16, duration: 0.7, ease: "power1.out" }, T.su2);',
        f'tl.to("#e-alt-ag", {{ rotation: -40, svgOrigin: "530 {CY}", duration: 0.7 }}, T.su2);',
        'tl.to("#e-av", { rotation: -7, svgOrigin: "360 120", duration: 0.7, ease: "power2.inOut" }, T.sbe);',
        'tl.to("#e-ai-hz", { y: 14, duration: 0.7, ease: "power2.inOut" }, T.sbe);',
        'tl.to("#e-li", { scaleY: 1, svgOrigin: "360 108", duration: 0.7 }, T.sbe);',
        'tl.to("#e-grp", { y: 0, duration: 0.7 }, T.sbe);',
        f'tl.to("#e-alt-ag", {{ rotation: 0, svgOrigin: "530 {CY}", duration: 0.7 }}, T.sbe);',
    ],
))

# 7) Helicóptero: esta sección trata el avión; el helicóptero (cíclico y colectivo) en el Cap. 8
heli = ('<g transform="translate(330 170) scale(0.95)">'
        '<path d="M-40 -30 Q30 -50 70 -10 Q80 20 40 30 L-40 30 Q-60 0 -40 -30 Z" fill="var(--ink)" />'
        '<path d="M30 -30 Q62 -20 70 -6 L36 -6 Z" fill="#3b5a7a" />'
        '<path d="M-50 -10 L-190 -4 L-190 4 L-50 12 Z" fill="var(--ink)" /><path d="M-190 -4 L-200 -40 L-186 -40 L-180 0 Z" fill="var(--ink)" />'
        '<path d="M-4 -40 L-4 -58 L6 -58 L6 -40 Z" fill="var(--ink)" /><rect x="-170" y="-64" width="340" height="7" rx="3" fill="var(--ink)" />'
        '<path d="M-30 30 L-36 48 M30 30 L36 48 M-60 48 L70 48" stroke="var(--ink)" stroke-width="6" stroke-linecap="round" /></g>')
hp = (f'<rect x="0" y="0" width="640" height="340" fill="{BG}" />'
      + txt(320, 50, "ESTA SECCIÓN: AVIÓN", "var(--ink)", "middle") + heli
      + '<g id="h-b">' + txt(320, 282, "CÍCLICO Y COLECTIVO", "var(--amber)", "middle", size=36)
      + txt(320, 322, "LO VEREMOS EN EL CAP. 8", "var(--cyan)", "middle") + "</g>")
escenas.append(contenido(
    "helicoptero", "h", "ALA ROTATIVA", "Helicóptero",
    {"avi": "avión-0.2", "cic": "cíclico-0.3"},
    [{"kind": "panel", "svg": hp}],
    [("REGLA DE LA SERIE", "cyan", "El manual no los compara aquí: <b>no inventamos diferencias</b>.", "T.avi+0.3")],
    steps=[("raw", ocultar("#h-b")), ("show", "#h-b", "T.cic")],
))

# 8) Repaso
rep = (f'<rect x="0" y="0" width="640" height="340" fill="{BG}" />'
       + '<g id="q-a">' + txt(40, 70, "SUSTENTACIÓN", "var(--ink)") + txt(40, 116, "⊥ VIENTO RELATIVO", "var(--amber)", size=38) + "</g>"
       + '<g id="q-b">' + txt(40, 178, "CRECE CON EL AOA", "var(--ink)") + txt(40, 222, "HASTA LA PÉRDIDA", "var(--red)", size=38) + "</g>"
       + '<g id="q-c">' + txt(40, 280, "CABECEO → TRAYECTORIA", "var(--cyan)", size=32) + txt(40, 322, "POTENCIA → VELOCIDAD", "var(--green)", size=32) + "</g>")
escenas.append(contenido(
    "repaso", "q", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "cre": "crece-0.2", "vue": "vuela-0.2"},
    [{"kind": "panel", "svg": rep}],
    [("PITCH/POWER", "amber", "Los dos mandos <b>trabajan juntos</b>.", "T.vue+0.3")],
    steps=[("raw", ocultar("#q-b", "#q-c")), ("show", "#q-b", "T.cre"), ("show", "#q-c", "T.vue")],
))

escenas.append(cierre("55", "Curvas de resistencia",
    f'        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--amber)" stroke-width="4" />\n'
    f'        {txt(320, 82, "REGIONES DE MANDO", "var(--amber)", "middle")}', "curvas-0.1"))

montar(EP, "54", "Aerodinámica", escenas)
print("EP54 escenas:", [e[0] for e in escenas])
