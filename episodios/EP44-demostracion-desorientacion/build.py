"""Genera las escenas del EP44 con tools/escena.py, tools/carta.py y tools/instrumentos.py.
Ejecutar desde la raíz: python episodios/EP44-demostracion-desorientacion/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M, avion_atras, avion_lateral, indicador, piloto

EP = "episodios/EP44-demostracion-desorientacion"
PDF = "../curso-vuelo-instrumentos.pdf"
OSCURO = '<rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />'
FUENTE = "FAA-H-8083-15B · pág. 3-8"

P37 = Pagina(EP, "pag3-7", PDF, 73)
P38 = Pagina(EP, "pag3-8", PDF, 74)
DEMO = (317, 148, 564, 272)
OBJ = (326, 272, 564, 416)
SEG = (32, 40, 280, 82)
ACEL = (32, 88, 280, 170)
VIRA = (32, 176, 280, 308)
PICA = (32, 314, 280, 396)
DERR = (32, 402, 280, 497)
INV = (32, 502, 280, 610)
VERT = (32, 615, 280, 710)
ALUM = (281, 126, 528, 282)

RA = "158 150"     # centro de la aeronave real (columna izquierda)
RI = "158 320"     # centro del indicador de actitud
SA = "482 150"     # centro de la silueta "lo que sientes" (columna derecha)


def dos(p, real="atras", siente="atras", extra=""):
    """Panel 640×420 en dos columnas (regla 4B): LO QUE PASA (aeronave real + indicador de actitud) frente a
    LO QUE SIENTES (silueta magenta con ojos cerrados). Textos: #p-s1/#p-s2 (sensación), #p-ok (lo que ves al abrir)."""
    av = avion_lateral(f"{p}-av", 158, 150, s=0.55) if real == "lat" else avion_atras(f"{p}-av", 158, 150, s=0.5)
    if siente == "lat":
        sx = avion_lateral(f"{p}-fx", 482, 150, col="var(--magenta)", s=0.55, linea=True)
    elif siente == "piloto":
        sx = piloto(f"{p}-fx", 482, 250, col="var(--magenta)")
    else:
        sx = avion_atras(f"{p}-fx", 482, 150, col="var(--magenta)", s=0.5, linea=True)
    return f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <defs><linearGradient id="{p}-cielo" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stop-color="var(--sky-top)" /><stop offset="1" stop-color="var(--sky-low)" /></linearGradient></defs>
          <rect x="0" y="0" width="640" height="420" fill="#0b1a2a" />
          <rect x="0" y="0" width="318" height="250" fill="url(#{p}-cielo)" />
          <rect x="322" y="0" width="318" height="420" fill="#050d16" />
          <line x1="320" y1="0" x2="320" y2="420" stroke="var(--ink-dim)" stroke-width="2" />
          <text x="14" y="34" {M} font-size="28" fill="var(--green)">LO QUE PASA</text>
          <text x="336" y="34" {M} font-size="28" fill="var(--magenta)">LO QUE SIENTES</text>
          {extra}
          {av}
          {indicador(p, 158, 320, 80)}
          <g id="{p}-fan">{sx}</g>
          <text id="{p}-s1" x="481" y="320" text-anchor="middle" {M} font-size="28" fill="var(--magenta)"></text>
          <text id="{p}-s2" x="481" y="358" text-anchor="middle" {M} font-size="28" fill="var(--magenta)"></text>
          <text id="{p}-ok" x="481" y="404" text-anchor="middle" {M} font-size="28" fill="var(--green)"></text>
        </svg>"""


def roll(p, grados, t, dur=1.4, ease="power2.inOut"):
    """Alabeo real (> 0 = ala derecha abajo) y el indicador de actitud en el mismo fotograma."""
    return [f'tl.to("#{p}-av", {{ rotation: {grados}, svgOrigin: "{RA}", duration: {dur}, ease: "{ease}" }}, {t});',
            f'tl.to("#{p}-hz", {{ rotation: {-grados}, svgOrigin: "{RI}", duration: {dur}, ease: "{ease}" }}, {t});']


def siente(p, grados, t, dur=0.9, ease="power2.out", centro=SA):
    """Silueta magenta: en vista lateral, grados > 0 = nariz arriba; en vista trasera, > 0 = inclinado a la derecha."""
    return [f'tl.to("#{p}-fx", {{ rotation: {grados}, svgOrigin: "{centro}", duration: {dur}, ease: "{ease}" }}, {t});']


def texto(p, t, s1, s2="", ok=None):
    js = [f'tl.set("#{p}-s1", {{ textContent: "{s1}" }}, {t});', f'tl.set("#{p}-s2", {{ textContent: "{s2}" }}, {t});',
          f'tl.fromTo(["#{p}-s1", "#{p}-s2"], {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, immediateRender: false }}, {t});']
    return js


def ok(p, t, txt):
    return [f'tl.set("#{p}-ok", {{ textContent: "{txt}" }}, {t});']


def base(p, ocultos=()):
    return [f'tl.set(["#{p}-fan", {", ".join(f"{chr(34)}{o}{chr(34)}" for o in ocultos)}], {{ opacity: 0 }}, 0);'.replace(", ]", "]")]


def mostrar(p, t):
    return [f'tl.to("#{p}-fan", {{ opacity: 1, duration: 0.4 }}, {t});']


escenas = []

# 0) Gancho: volar con los ojos cerrados
escenas.append(gancho(
    "44", "Demostración", "Desorientación espacial",
    f"""          <defs><linearGradient id="g-cielo" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stop-color="var(--sky-top)" /><stop offset="1" stop-color="var(--sky-low)" /></linearGradient></defs>
          <rect x="0" y="0" width="640" height="340" fill="url(#g-cielo)" />
          <rect x="0" y="250" width="640" height="90" fill="var(--earth)" />
          <g transform="rotate(30 320 170)">{avion_atras("g-av", 320, 170, s=0.5)}</g>
          <g id="g-fan">{avion_atras("g-fx", 320, 170, col="var(--magenta)", s=0.5, linea=True)}</g>
          <path d="M30 70 Q70 96 110 70" fill="none" stroke="var(--ink)" stroke-width="5" />
          <path d="M130 70 Q170 96 210 70" fill="none" stroke="var(--ink)" stroke-width="5" />
          <text x="240" y="82" {M} font-size="28" fill="var(--amber)">OJOS CERRADOS</text>
          <text x="20" y="312" {M} font-size="28" fill="var(--magenta)">¿NIVELADO?</text>""",
    "Cap. 3 · Demonstration of Spatial Disorientation · págs. 3-7 y 3-8",
    {"ep": "episodio-0.05", "sub": "demostración-0.1", "cer": "cerrados-0.1", "eng": "engaña-0.1"},
    steps=[("pulse", "#g-fan", "T.eng", "320 170")],
    cap=3,
))

# 1) Objetivos: maniobras controladas, 4 objetivos, la ausencia de sensación también enseña
escenas.append(carta(
    "objetivos", "o", "PÁG. 3-7 · DEMONSTRATION", "Para qué sirve",
    {"ini": "maniobras-0.1", "cua": "cuatro-0.1", "vul": "vulnerable-0.1", "fal": "falsas-0.1", "red": "reducir-0.1",
     "con": "confianza-0.1", "nad": "nada-0.1", "ala": "alabeo-0.1"},
    [Toma("0", P37, DEMO, marcas=[("T.ini", P37.caja("Demonstration of Spatial Disorientation")),
                                  ("T.ini+0.8", P37.caja("controlled aircraft maneuvers"))]),
     Toma("T.cua-0.6", P37, OBJ, marcas=[("T.vul", P37.caja("susceptibility")), ("T.fal", P37.caja("frequently false"), "red"),
                                          ("T.red", P37.caja("lessen the occurrence")),
                                          ("T.con", P37.caja("greater confidence"), "green")]),
     Toma("T.nad-0.6", P37, DEMO, marcas=[("T.nad", P37.caja("absence of sensation")),
                                          ("T.ala", P37.caja("inability to detect bank"), "red")])],
    notas=[("T.ini", "cyan", "MANIOBRAS CONTROLADAS", "Con un instructor, para <b>vivir</b> la desorientación."),
           ("T.cua", "amber", "4 OBJETIVOS", "Entender, comprobar, reducir y <b>confiar en los instrumentos</b>."),
           ("T.nad", "green", "SI NO SIENTES NADA", "También sirve: <b>no detectas el alabeo</b>.")],
    fuente="FAA-H-8083-15B · pág. 3-7",
))

# 2) Seguridad
escenas.append(carta(
    "seguridad", "s", "PÁG. 3-8 · SEGURIDAD", "Nunca así",
    {"ini": "nunca-0.1", "baj": "baja-0.1", "ins": "instructor-0.1", "seg": "seguridad-0.1"},
    [Toma("0", P38, SEG, zmax=2.4, marcas=[("T.baj", P38.caja("low altitudes"), "red"), ("T.ins", P38.caja("instructor pilot", n=1), "red"),
                                 ("T.seg", P38.caja("safety pilot", n=1), "red")])],
    notas=[("T.ini", "red", "NUNCA", "A <b>baja altitud</b> ni sin <b>instructor</b> o piloto de seguridad.")],
    fuente=FUENTE,
))

# 3) Ascenso al acelerar
vel = "".join(f'<line x1="{x}" y1="{y}" x2="{x + 60}" y2="{y}" stroke="var(--ink)" stroke-width="3" opacity="0.6" />'
              for x, y in ((20, 90), (60, 200), (10, 230), (90, 70)))
escenas.append(carta(
    "acelerar", "a", "PÁG. 3-8 · MANIOBRA 1", "Acelerar",
    {"ini": "primera-0.1", "ojo": "cerrados-0.1", "ace": "acelera-0.1", "sie": "sientes-0.1", "asc": "ascendiendo-0.1"},
    [Toma("0", P38, ACEL, marcas=[("T.ini", P38.caja("Climbing While Accelerating")), ("T.ojo", P38.caja("eyes closed", n=1)),
                                  ("T.ace", P38.caja("then accelerates"))])],
    notas=[("T.ini", "amber", "1 · ACELERAR", "Ojos cerrados, recto y nivelado, <b>más velocidad</b>."),
           ("T.sie", "magenta", "LO QUE SIENTES", "Que <b>estás ascendiendo</b>.")],
    fuente=FUENTE,
    paneles=[("a-dib", dos("a", "lat", "lat", f'<g id="a-vel">{vel}</g>'), "T.ace-0.3", None)],
    extra_js=[*base("a", ["#a-vel"]),
              'tl.to("#a-vel", { opacity: 1, duration: 0.3 }, T.ace);',
              'tl.fromTo("#a-vel", { x: 0 }, { x: -50, duration: 0.4, repeat: 8, ease: "none", immediateRender: false }, T.ace);',
              *mostrar("a", "T.ace+0.3"), *siente("a", -14, "T.sie-0.2"), *texto("a", "T.sie", "ASCIENDES")],
))

# 4) Viraje: ascenso al virar y picada al salir del viraje
escenas.append(carta(
    "viraje", "v", "PÁG. 3-8 · MANIOBRAS 2 Y 3", "Virar",
    {"ini": "segunda-0.1", "vir": "viraje@1-0.1", "cin": "cincuenta-0.1", "gir": "giro-0.1", "asc": "asciendes-0.1",
     "abr": "abres-0.1", "igu": "igual-0.1", "ter": "tercera-0.1", "mit": "mitad-0.1", "sal": "salida-0.1", "pic": "picada-0.1"},
    [Toma("0", P38, VIRA, marcas=[("T.ini", P38.caja("Climbing While Turning")), ("T.vir", P38.caja("well-coordinated turn")),
                                  ("T.cin", P38.caja("approximately 50")), ("T.asc", P38.caja("usual illusion produced"), "magenta"),
                                  ("T.igu", P38.caja("same feeling as a climb"), "green")]),
     Toma("T.ter-0.5", P38, PICA, marcas=[("T.ter", P38.caja("Diving While Turning")), ("T.mit", P38.caja("one-half completed")),
                                          ("T.pic", P38.caja("aircraft is diving"), "magenta")])],
    notas=[("T.ini", "amber", "2 · VIRAJE COORDINADO", "Entrada lenta, <b>≈ 50°</b> de alabeo (≈ 1,5 G), 90° de giro."),
           ("T.abr", "green", "AL ABRIR LOS OJOS", "Un viraje suave <b>se siente como un ascenso</b>."),
           ("T.ter", "amber", "3 · SALIDA DEL VIRAJE", "Ojos cerrados hasta la mitad: sientes <b>picada</b>.")],
    fuente=FUENTE,
    paneles=[("v-dib", dos("v", "atras", "lat"), "T.cin-0.4", "T.ter-0.8"),
             ("w-dib", dos("w", "atras", "lat"), "T.mit-0.4", None)],
    extra_js=['tl.set("#v-dib", { opacity: 0 }, 0);', *base("v"), *base("w"),
              *roll("v", 50, "T.cin-0.2", 2.2, "power1.inOut"),
              *mostrar("v", "T.asc-0.4"), *siente("v", -14, "T.asc-0.3"), *texto("v", "T.asc", "ASCIENDES"),
              *ok("v", "T.abr", "ERA UN VIRAJE"),
              'tl.set("#w-av", { rotation: 50, svgOrigin: "158 150" }, 0);',
              'tl.set("#w-hz", { rotation: -50, svgOrigin: "158 320" }, 0);',
              *roll("w", 25, "T.sal-0.3", 1.6), *mostrar("w", "T.pic-0.5"), *siente("w", 16, "T.pic-0.4"),
              *texto("w", "T.pic", "VAS EN PICADA")],
))

# 5) Derrape con alas niveladas
flecha = ('<g id="d-fl"><line x1="250" y1="236" x2="70" y2="236" stroke="var(--amber)" stroke-width="5" />'
          '<path d="M80 224 L56 236 L80 248 Z" fill="var(--amber)" /></g>')
escenas.append(carta(
    "derrape", "d", "PÁG. 3-8 · MANIOBRA 4", "Derrape",
    {"ini": "cuarta-0.1", "niv": "niveladas-0.1", "der": "derrape-0.1", "izq": "izquierda-0.1", "dch": "derecha-0.1",
     "rev": "revés-0.1"},
    [Toma("0", P38, DERR, marcas=[("T.ini", P38.caja("Tilting to Right or Left")), ("T.der", P38.caja("skid to the left")),
                                  ("T.dch", P38.caja("tilted to the right"), "magenta")])],
    notas=[("T.ini", "amber", "4 · DERRAPE", "Alas <b>niveladas</b>, derrape hacia la izquierda."),
           ("T.dch", "magenta", "LO QUE SIENTES", "Te <b>inclinas a la derecha</b>, y al revés.")],
    fuente=FUENTE,
    paneles=[("d-dib", dos("d", "atras", "atras", flecha), "T.niv-0.3", None)],
    extra_js=[*base("d", ["#d-fl"]),
              'tl.to("#d-fl", { opacity: 1, duration: 0.3 }, T.izq-0.2);',
              'tl.to("#d-av", { x: -30, duration: 1.0, ease: "power2.out" }, T.izq-0.2);',
              *mostrar("d", "T.izq"), *siente("d", 18, "T.dch-0.4"), *texto("d", "T.dch", "INCLINADO A LA", "DERECHA"),
              'tl.to("#d-fl", { rotation: 180, svgOrigin: "153 236", duration: 0.4 }, T.rev-0.2);',
              'tl.to("#d-av", { x: 30, duration: 0.9, ease: "power2.inOut" }, T.rev-0.2);',
              *siente("d", -18, "T.rev"), *texto("d", "T.rev+0.2", "INCLINADO A LA", "IZQUIERDA")],
))

# 6) Inversión del movimiento
giro = ('<g id="i-gi"><path d="M410 90 A80 80 0 0 0 554 90" fill="none" stroke="var(--magenta)" stroke-width="5" />'
        '<path d="M398 80 L408 104 L424 84 Z" fill="var(--magenta)" /></g>')
escenas.append(carta(
    "inversion", "i", "PÁG. 3-8 · MANIOBRA 5", "Inversión",
    {"ini": "quinta-0.1", "ala": "alabea-0.1", "cua": "cuarenta-0.1", "gir": "giro-0.1", "con": "contrario-0.1",
     "abr": "abrir-0.1", "inc": "inclinado-0.1"},
    [Toma("0", P38, INV, marcas=[("T.ini", P38.caja("Reversal of Motion")), ("T.cua", P38.caja("45° bank")),
                                 ("T.gir", P38.caja("opposite direction"), "magenta"), ("T.inc", P38.caja("banked attitude", n=1), "green")])],
    notas=[("T.ini", "amber", "5 · INVERSIÓN", "Alabeo firme hasta <b>≈ 45°</b>."),
           ("T.gir", "magenta", "LO QUE SIENTES", "Un giro fuerte <b>hacia el lado contrario</b>.")],
    fuente=FUENTE,
    paneles=[("i-dib", dos("i", "atras", "atras", giro), "T.ala-0.3", None)],
    extra_js=[*base("i", ["#i-gi"]), *roll("i", 45, "T.ala", 1.2, "power2.out"),
              *mostrar("i", "T.gir-0.4"), 'tl.to("#i-gi", { opacity: 1, duration: 0.3 }, T.gir-0.2);',
              *siente("i", -35, "T.gir-0.3", 1.2), *texto("i", "T.gir", "GIRAS AL LADO", "CONTRARIO"),
              *ok("i", "T.inc", "INCLINADO 45°")],
))

# 7) Más allá del plano vertical: la más intensa
caida = ('<g id="x-ca"><path d="M560 120 Q600 200 560 270" fill="none" stroke="var(--magenta)" stroke-width="5" />'
         '<path d="M546 262 L560 286 L574 260 Z" fill="var(--magenta)" /></g>')
escenas.append(carta(
    "vertical", "x", "PÁG. 3-8 · MANIOBRA 6", "La más intensa",
    {"ini": "sexta-0.1", "int": "intensa-0.1", "ala": "alabea-0.1", "cab": "cabeza-0.1", "mir": "miras-0.1",
     "end": "enderezar-0.1", "det": "detiene-0.1", "sie": "sientes-0.1", "cae": "caes-0.1"},
    [Toma("0", P38, VERT, marcas=[("T.ini", P38.caja("Diving or Rolling Beyond the Vertical Plane")),
                                  ("T.int", P38.caja("extreme disorientation"), "red"),
                                  ("T.ala", P38.caja("30° or 40°"))])],
    notas=[("T.ini", "red", "6 · LA MÁS INTENSA", "Alabeo hacia <b>30–40°</b> mientras mueves la cabeza."),
           ("T.sie", "magenta", "LO QUE SIENTES", "Que <b>caes hacia el lado del alabeo</b>.")],
    fuente="FAA-H-8083-15B · pág. 3-8",
    paneles=[("x-dib", dos("x", "atras", "piloto", caida), "T.ala-0.2", None)],
    extra_js=[*base("x", ["#x-ca"]), *mostrar("x", "T.ala"),
              *roll("x", 35, "T.ala+0.2", 4.0, "power1.inOut"),
              'tl.to("#x-fx", { y: 18, duration: 0.5 }, T.cab);',
              'tl.to("#x-fx", { rotation: 22, svgOrigin: "482 250", duration: 0.5 }, T.mir);',
              'tl.to("#x-fx", { y: 0, rotation: 0, svgOrigin: "482 250", duration: 0.5 }, T.end);',
              *texto("x", "T.cab", "CABEZA ADELANTE", "Y A UN LADO"),
              'tl.to("#x-ca", { opacity: 1, duration: 0.3 }, T.cae-0.2);',
              'tl.to("#x-fx", { rotation: 40, y: 24, svgOrigin: "482 250", duration: 0.8, ease: "power2.in" }, T.cae-0.2);',
              *texto("x", "T.cae", "CAES HACIA", "EL ALABEO")],
))

# 8) Con el alumno a los mandos
escenas.append(carta(
    "alumno", "u", "PÁG. 3-8 · TÚ A LOS MANDOS", "Tú a los mandos",
    {"ini": "volar-0.1", "ojo": "cerrados-0.1", "cab": "inclinada-0.1", "ord": "órdenes-0.1", "des": "desorientas-0.1",
     "mir": "mires-0.1"},
    [Toma("0", P38, ALUM, marcas=[("T.ini", P38.caja("having the pilot do the flying")),
                                  ("T.cab", P38.caja("tilt their head")),
                                  ("T.ord", P38.caja("tells the pilot what control inputs")),
                                  ("T.des", P38.caja("will become"), "red"),
                                  ("T.mir", P38.caja("look up and recover"), "green")])],
    notas=[("T.ini", "cyan", "TÚ A LOS MANDOS", "Ojos cerrados y <b>cabeza inclinada</b>."),
           ("T.des", "red", "TE DESORIENTAS", "El instructor te dice: <b>mira y recupera</b>.")],
    fuente=FUENTE,
))

# 9) Repaso
filas = [("k-1", 14, "var(--amber)", "6 MANIOBRAS CONTROLADAS"), ("k-2", 94, "var(--magenta)", "SIENTES ≠ LO QUE PASA"),
         ("k-3", 174, "var(--cyan)", "NO ES PARA ASUSTARTE"), ("k-4", 254, "var(--green)", "→ CONFÍA EN LOS INSTRUMENTOS")]
escenas.append(contenido(
    "repaso", "k", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "man": "maniobras-0.1", "asu": "asustarte-0.1", "con": "confíes-0.1"},
    [{"kind": "panel", "svg": OSCURO + "".join(
        f'<g id="{i}"><rect x="20" y="{y}" width="600" height="70" rx="10" fill="var(--panel)" stroke="{c}" stroke-width="3" />'
        f'<text x="40" y="{y + 46}" {M} font-size="28" fill="{c}">{t}</text></g>' for i, y, c, t in filas)}],
    [("TU CUERPO ENGAÑA", "amber", "Los instrumentos <b>no</b>.", "T.ini")],
    ocultos=["#k-1", "#k-2", "#k-3", "#k-4"],
    steps=[("show", "#k-1", "T.man"), ("show", "#k-2", "T.man+0.4"), ("show", "#k-3", "T.asu"), ("show", "#k-4", "T.con")],
))

escenas.append(cierre("45", "Enfrentar la desorientación",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="#050d16" stroke="var(--violet)" stroke-width="4" />
        {indicador("c", 90, 70, 50)}
        <text x="170" y="82" {M} font-size="28" fill="var(--violet)">CÓMO PREVENIRLA</text>""", "enfrentar-0.1"))

montar(EP, "44", "Factores humanos", escenas)
print("EP44 escenas:", [e[0] for e in escenas])
