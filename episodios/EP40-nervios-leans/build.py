"""Genera las escenas del EP40 con tools/escena.py y tools/carta.py.
Ejecutar desde la raíz: python episodios/EP40-nervios-leans/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP40-nervios-leans"
PDF = "../curso-vuelo-instrumentos.pdf"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'
OSCURO = '<rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />'

P35 = Pagina(EP, "pag3-5", PDF, 71)


def cielo(w, h, id_="cielo"):
    return (f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="var(--sky-top)" /><stop offset="1" stop-color="var(--sky-low)" /></linearGradient></defs>'
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="url(#{id_})" />')


def avion_atras(id_, cx, cy, col="var(--ink)", s=1.0, linea=False):
    """Avión visto desde atrás: alas, fuselaje, estabilizador y deriva. Se alabea rotando #id_ sobre (cx, cy)."""
    if linea:
        estilo = f'fill="none" stroke="{col}" stroke-width="4" stroke-dasharray="10 7"'
    else:
        estilo = f'fill="{col}"'
    return (f'<g id="{id_}"><g transform="translate({cx} {cy}) scale({s})">'
            f'<path d="M-230 -4 L-26 -10 L26 -10 L230 -4 L230 6 L26 10 L-26 10 L-230 6 Z" {estilo} />'
            f'<circle cx="0" cy="0" r="30" {estilo} />'
            f'<path d="M-70 -34 L70 -34 L70 -26 L-70 -26 Z" {estilo} />'
            f'<path d="M-5 -30 L-4 -92 L4 -92 L5 -30 Z" {estilo} /></g></g>')


def indicador(pfx, cx, cy, r=118):
    """Indicador de actitud: el grupo #pfx-hz (cielo/tierra) gira sobre (cx, cy); avioncito y escala fijos."""
    marcas = "".join(
        f'<line x1="{cx}" y1="{cy - r + 4}" x2="{cx}" y2="{cy - r + (22 if a % 30 == 0 else 14)}" stroke="var(--ink)" stroke-width="4" '
        f'transform="rotate({a} {cx} {cy})" />' for a in (-60, -30, -20, -10, 10, 20, 30, 60))
    return (f'<defs><clipPath id="{pfx}-clip"><circle cx="{cx}" cy="{cy}" r="{r}" /></clipPath></defs>'
            f'<g clip-path="url(#{pfx}-clip)"><g id="{pfx}-hz">'
            f'<rect x="{cx - 2 * r}" y="{cy - 2 * r}" width="{4 * r}" height="{2 * r}" fill="var(--sky)" />'
            f'<rect x="{cx - 2 * r}" y="{cy}" width="{4 * r}" height="{2 * r}" fill="var(--earth)" />'
            f'<line x1="{cx - 2 * r}" y1="{cy}" x2="{cx + 2 * r}" y2="{cy}" stroke="var(--ink)" stroke-width="4" />'
            f'</g></g>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#3b4652" stroke-width="10" />{marcas}'
            f'<path d="M{cx} {cy - r + 6} l-10 -2 l10 18 l10 -18 Z" fill="var(--amber)" />'
            f'<path d="M{cx - 70} {cy} L{cx - 22} {cy} L{cx} {cy + 18} L{cx + 22} {cy} L{cx + 70} {cy}" fill="none" stroke="var(--amber)" stroke-width="8" stroke-linejoin="round" />'
            f'<circle cx="{cx}" cy="{cy}" r="6" fill="var(--amber)" />')


def piloto(id_, cx, base, col="var(--ink)"):
    """Piloto de frente (cabeza y hombros); #id_ se inclina rotando sobre la base."""
    return (f'<g id="{id_}"><path d="M{cx - 70} {base} Q{cx - 66} {base - 60} {cx} {base - 66} Q{cx + 66} {base - 60} {cx + 70} {base} Z" fill="#1a2c3e" stroke="{col}" stroke-width="4" />'
            f'<circle cx="{cx}" cy="{base - 112}" r="40" fill="#1a2c3e" stroke="{col}" stroke-width="4" />'
            f'<line x1="{cx}" y1="{base - 190}" x2="{cx}" y2="{base}" stroke="var(--green)" stroke-width="2" stroke-dasharray="6 6" opacity="0.6" /></g>')


escenas = []

# 0) Gancho: el instrumento dice alas niveladas, el cuerpo dice inclinado
escenas.append(gancho(
    "40", "Las inclinaciones", "Nervios e ilusión vestibular",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          {indicador("g", 170, 170, 120)}
          <g transform="rotate(-14 470 300)">{piloto("g-pil", 470, 300)}</g>
          <text x="400" y="60" {M} font-size="28" fill="var(--amber)">¿INCLINADO?</text>""",
    "Cap. 3 · Nerves · Vestibular Illusions · pág. 3-5",
    {"ep": "episodio-0.05", "sub": "inclinación-0.1", "ins": "instrumentos-0.1"},
    steps=[("pulse", "#g-hz", "T.ins", "170 170")],
    cap=3,
))

# 1) Los nervios: tercer sistema de orientación
SENTADO = f"""          {OSCURO}
          <path d="M150 300 L150 160 Q150 130 180 130 L200 130 L200 260 L380 260 L380 300 Z" fill="#26384a" />
          <g id="n-cuerpo">
            <circle cx="250" cy="82" r="34" fill="#1a2c3e" stroke="var(--ink)" stroke-width="4" />
            <path d="M226 120 L276 120 L290 240 L226 240 Z" fill="#1a2c3e" stroke="var(--ink)" stroke-width="4" />
            <path d="M232 240 L380 240 L380 270 L232 270 Z" fill="#1a2c3e" stroke="var(--ink)" stroke-width="4" />
            <path d="M370 240 L370 320 L400 320 L400 240 Z" fill="#1a2c3e" stroke="var(--ink)" stroke-width="4" /></g>
          <g id="n-piel"><circle cx="214" cy="180" r="10" fill="var(--cyan)" /><text x="396" y="110" {M} font-size="28" fill="var(--cyan)">PIEL</text>
            <line x1="226" y1="180" x2="390" y2="104" stroke="var(--cyan)" stroke-width="2" /></g>
          <g id="n-mus"><circle cx="300" cy="256" r="10" fill="var(--magenta)" /><text x="396" y="170" {M} font-size="28" fill="var(--magenta)">MÚSCULOS</text>
            <line x1="310" y1="250" x2="390" y2="164" stroke="var(--magenta)" stroke-width="2" /></g>
          <g id="n-art"><circle cx="380" cy="256" r="10" fill="var(--green)" /><text x="396" y="230" {M} font-size="28" fill="var(--green)">ARTICULACIONES</text>
            <line x1="390" y1="252" x2="390" y2="226" stroke="var(--green)" stroke-width="2" /></g>
          <g id="n-acel"><path d="M60 60 L120 60" stroke="var(--amber)" stroke-width="8" /><path d="M120 46 L146 60 L120 74 Z" fill="var(--amber)" />
            <text x="30" y="40" {M} font-size="28" fill="var(--amber)">ACELERAS</text>
            <path d="M170 190 L110 190" stroke="var(--amber)" stroke-width="6" /><path d="M112 178 L90 190 L112 202 Z" fill="var(--amber)" /></g>"""
escenas.append(contenido(
    "nervios", "n", "NERVES · PÁG. 3-5", "Los nervios",
    {"ini": "además-0.1", "ter": "tercer-0.1", "pie": "piel-0.1", "mus": "músculos-0.1", "art": "articulaciones-0.1",
     "gra": "tiempo-0.3", "ace": "aceleras-0.1", "asi": "asiento-0.1"},
    [{"kind": "panel", "svg": SENTADO}],
    [("3.er SISTEMA DE ORIENTACIÓN", "cyan", "Nervios de la <b>piel</b>, los <b>músculos</b> y las <b>articulaciones</b>.", "T.ter"),
     ("SEÑALES CONSTANTES", "green", "Le dicen al cerebro tu posición <b>respecto a la gravedad</b>.", "T.gra"),
     ("AL ACELERAR", "amber", "Sientes que el <b>asiento te empuja</b> hacia atrás.", "T.ace")],
    ocultos=["#n-piel", "#n-mus", "#n-art", "#n-acel"],
    steps=[("show", "#n-piel", "T.pie"), ("show", "#n-mus", "T.mus"), ("show", "#n-art", "T.art"),
           ("show", "#n-acel", "T.ace"), ("raw", 'tl.fromTo("#n-cuerpo", { x: 0 }, { x: -14, duration: 0.5, yoyo: true, repeat: 1, ease: "power2.out" }, T.asi);')],
))


# 2) Cómo engañan: viraje, descoordinación (derrape/resbale), turbulencia, fatiga
def celda(id_, x, y, col, txt, dibujo):
    return (f'<g id="{id_}"><rect x="{x}" y="{y}" width="300" height="150" rx="12" fill="var(--ground)" stroke="{col}" stroke-width="3" />'
            f'{dibujo}<text x="{x + 150}" y="{y + 138}" text-anchor="middle" {M} font-size="28" fill="{col}">{txt}</text></g>')


VIRAJE = ('<g transform="translate(170 64) rotate(-25)"><rect x="-70" y="-3" width="140" height="6" fill="var(--ink)" />'
          '<circle cx="0" cy="0" r="10" fill="var(--ink)" /></g>'
          '<path d="M170 72 L170 112" stroke="var(--red)" stroke-width="5" /><path d="M162 104 L170 118 L178 104 Z" fill="var(--red)" />'
          '<path d="M170 72 L190 112" stroke="var(--amber)" stroke-width="5" stroke-dasharray="6 4" />')
BOLA = ('<path d="M400 60 Q480 96 560 60" fill="none" stroke="var(--ink)" stroke-width="22" stroke-linecap="round" opacity="0.35" />'
        '<line x1="462" y1="64" x2="462" y2="98" stroke="var(--ink)" stroke-width="3" /><line x1="498" y1="64" x2="498" y2="98" stroke="var(--ink)" stroke-width="3" />'
        '<circle id="e-bola" cx="534" cy="72" r="11" fill="var(--ink)" />')
TURB = '<path d="M50 254 Q80 214 110 254 T170 254 T230 254 T290 254" fill="none" stroke="var(--cyan)" stroke-width="5" />'
FATIGA = (f'<circle cx="480" cy="242" r="32" fill="#1a2c3e" stroke="var(--ink)" stroke-width="4" />'
          f'<path d="M462 240 L474 240 M486 240 L498 240" stroke="var(--ink)" stroke-width="4" />'
          f'<text x="520" y="226" {M} font-size="28" fill="var(--violet)">z z</text>')
ENGANO = f"""          {OSCURO}
          {celda("e-vir", 12, 14, "var(--amber)", "FUERZAS EN VIRAJE", VIRAJE)}
          {celda("e-des", 328, 14, "var(--magenta)", "DERRAPE · RESBALE", BOLA)}
          {celda("e-tur", 12, 178, "var(--cyan)", "TURBULENCIA", TURB)}
          {celda("e-fat", 328, 178, "var(--violet)", "FATIGA · ENFERMO", FATIGA)}"""
escenas.append(contenido(
    "engano", "e", "NERVES · FALSAS SEÑALES", "También engañan",
    {"ini": "engañan-0.1", "vir": "viraje-0.1", "arr": "arriba-0.1", "des": "descoordinados-0.1", "asc": "ascenso-0.1",
     "der": "derrape-0.1", "tur": "turbulencia-0.1", "can": "cansado-0.1", "sut": "sutil-0.1"},
    [{"kind": "panel", "svg": ENGANO}],
    [("FUERZAS DEL VIRAJE", "amber", "Idea falsa de <b>dónde está la gravedad</b> y cuál es el lado de arriba.", "T.vir"),
     ("VIRAJES DESCOORDINADOS", "magenta", "Sobre todo en ascenso: un <b>derrape o resbale</b> se siente como inclinación.", "T.des"),
     ("TURBULENCIA", "cyan", "Movimientos que <b>confunden al cerebro</b>.", "T.tur"),
     ("FATIGA O ENFERMEDAD", "violet", "Empeoran todo: <b>incapacidad sutil</b>.", "T.can")],
    ocultos=["#e-vir", "#e-des", "#e-tur", "#e-fat"],
    steps=[("show", "#e-vir", "T.vir"), ("show", "#e-des", "T.des"),
           ("raw", 'tl.fromTo("#e-bola", { x: 0 }, { x: -18, duration: 0.6, yoyo: true, repeat: 3, ease: "sine.inOut" }, T.der);'),
           ("show", "#e-tur", "T.tur"), ("show", "#e-fat", "T.can"), ("pulse", "#e-fat", "T.sut", "478 253")],
))

# 3) El sistema vestibular causa la mayoría de las ilusiones: texto original pág. 3-5
ILUS = (318, 482, 564, 558)
escenas.append(carta(
    "vestibular", "v", "PÁG. 3-5 · ILLUSIONS", "La mayoría",
    {"ini": "qué-0.1", "may": "mayoría-0.1", "ves": "vestibular-0.1", "oid": "oído-0.1", "vis": "visuales-0.1"},
    [Toma("0", P35),
     Toma("T.may-0.6", P35, ILUS, marcas=[("T.may", P35.caja("most of the illusions")),
                                          ("T.ves", P35.caja("vestibular system")),
                                          ("T.vis", P35.caja("Visual illusions can also"), "cyan")])],
    notas=[("T.ini", "amber", "DESORIENTACIÓN ESPACIAL", "¿Qué sistema causa <b>la mayoría</b> de las ilusiones?"),
           ("T.ves", "magenta", "EL SISTEMA VESTIBULAR", "Es decir, <b>tu oído interno</b>."),
           ("T.vis", "cyan", "ILUSIONES VISUALES", "También desorientan: <b>más adelante</b>.")],
    fuente="FAA-H-8083-15B · pág. 3-5",
))

# 4) Las inclinaciones (regla 4B): arriba el avión desde atrás, abajo el indicador de actitud y el piloto
ARRIBA = f"""          {cielo(640, 250, "l-cielo")}
          <text x="20" y="38" {M} font-size="28" fill="var(--green)">REAL · VISTA DESDE ATRÁS</text>
          {avion_atras("l-av", 320, 160, s=1.0)}
          <g id="l-fan">{avion_atras("l-fx", 320, 160, col="var(--magenta)", linea=True)}</g>
          <g id="l-fant"><rect x="12" y="206" width="262" height="40" rx="6" fill="#0b1a2a" opacity="0.85" /><text x="20" y="236" {M} font-size="28" fill="var(--magenta)">LO QUE SIENTES</text></g>"""
ABAJO = f"""          <rect x="0" y="0" width="640" height="290" fill="#0b1a2a" />
          {indicador("l", 150, 145, 120)}
          {piloto("l-pil", 470, 280)}
          <text id="l-s1" x="330" y="40" {M} font-size="28" fill="var(--green)">SIENTES: NADA</text>
          <text id="l-s2" x="330" y="40" {M} font-size="28" fill="var(--magenta)">SIENTES: → DERECHA</text>"""
escenas.append(contenido(
    "leans", "l", "ILUSIÓN VESTIBULAR · PÁG. 3-5", "Las inclinaciones",
    {"ini": "primera-0.1", "lin": "inclinaciones-0.1", "ima": "imagina-0.1", "izq": "izquierda-0.1", "des": "despacio-0.1",
     "nad": "nada-0.1", "gol": "golpe-0.1", "niv": "nivelas-0.1", "bru": "brusco-0.1", "der": "derecha-0.1"},
    [{"kind": "panel", "svg": ARRIBA, "top": 536, "h": 250},
     {"kind": "panel", "svg": ABAJO, "top": 800, "h": 290, "t": "0.4"}],
    [],
    ocultos=["#l-fan", "#l-fant", "#l-s1", "#l-s2"],
    steps=[("raw", 'tl.to("#l-av", { rotation: -20, svgOrigin: "320 160", duration: 4.5, ease: "sine.inOut" }, T.izq);'),
           ("raw", 'tl.to("#l-hz", { rotation: 20, svgOrigin: "150 145", duration: 4.5, ease: "sine.inOut" }, T.izq);'),
           ("show", "#l-s1", "T.nad"),
           ("raw", 'tl.to("#l-av", { rotation: 0, svgOrigin: "320 160", duration: 0.6, ease: "power3.out" }, T.gol);'),
           ("raw", 'tl.to("#l-hz", { rotation: 0, svgOrigin: "150 145", duration: 0.6, ease: "power3.out" }, T.gol);'),
           ("hide", "#l-s1", "T.der-0.3"), ("show", "#l-s2", "T.der"),
           ("raw", 'tl.set("#l-fan", { rotation: 0, svgOrigin: "320 160" }, 0);'),
           ("show", "#l-fan", "T.der"), ("show", "#l-fant", "T.der"),
           ("raw", 'tl.to("#l-fan", { rotation: 18, svgOrigin: "320 160", duration: 0.8, ease: "power2.out" }, T.der);')],
))

# 5) El error: volver a inclinar a la izquierda, o inclinar el cuerpo
ARRIBA2 = f"""          {cielo(640, 250, "r-cielo")}
          <text x="20" y="38" {M} font-size="28" fill="var(--green)">REAL · VISTA DESDE ATRÁS</text>
          {avion_atras("r-av", 320, 160, s=1.0)}
          <g id="r-fan"><g transform="rotate(18 320 160)">{avion_atras("r-fx", 320, 160, col="var(--magenta)", linea=True)}</g></g>
          <g id="r-fant"><rect x="12" y="206" width="262" height="40" rx="6" fill="#0b1a2a" opacity="0.85" /><text x="20" y="236" {M} font-size="28" fill="var(--magenta)">LO QUE SIENTES</text></g>"""
ABAJO2 = f"""          <rect x="0" y="0" width="640" height="290" fill="#0b1a2a" />
          {indicador("r", 150, 145, 120)}
          {piloto("r-pil", 470, 280)}
          <text id="r-s1" x="300" y="40" {M} font-size="28" fill="var(--red)">ERROR 1: ← OTRA VEZ</text>
          <text id="r-s2" x="300" y="40" {M} font-size="28" fill="var(--red)">ERROR 2: INCLINAS</text>
          <text id="r-s3" x="300" y="40" {M} font-size="28" fill="var(--green)">LA ILUSIÓN PASA</text>"""
escenas.append(contenido(
    "error", "r", "LAS INCLINACIONES · ERROR", "El peligro",
    {"ini": "peligro-0.1", "izq": "izquierda-0.1", "ant": "antes-0.1", "man": "mantienes-0.1", "cue": "cuerpo-0.1",
     "des": "desaparece-0.1"},
    [{"kind": "panel", "svg": ARRIBA2, "top": 536, "h": 250},
     {"kind": "panel", "svg": ABAJO2, "top": 800, "h": 290, "t": "0.4"}],
    [],
    ocultos=["#r-s1", "#r-s2", "#r-s3"],
    steps=[("show", "#r-s1", "T.izq-0.6"),
           ("raw", 'tl.to("#r-av", { rotation: -20, svgOrigin: "320 160", duration: 1.6, ease: "power2.inOut" }, T.izq);'),
           ("raw", 'tl.to("#r-hz", { rotation: 20, svgOrigin: "150 145", duration: 1.6, ease: "power2.inOut" }, T.izq);'),
           ("raw", 'tl.to("#r-av", { rotation: 0, svgOrigin: "320 160", duration: 1.0, ease: "power2.inOut" }, T.man-0.2);'),
           ("raw", 'tl.to("#r-hz", { rotation: 0, svgOrigin: "150 145", duration: 1.0, ease: "power2.inOut" }, T.man-0.2);'),
           ("hide", "#r-s1", "T.man-0.4"), ("show", "#r-s2", "T.cue-0.2"),
           ("raw", 'tl.to("#r-pil", { rotation: -16, svgOrigin: "470 280", duration: 1.2, ease: "power2.inOut" }, T.cue);'),
           ("hide", "#r-s2", "T.des-0.3"), ("show", "#r-s3", "T.des"),
           ("raw", 'tl.to("#r-pil", { rotation: 0, svgOrigin: "470 280", duration: 1.2, ease: "power2.inOut" }, T.des);'),
           ("raw", 'tl.to(["#r-fan", "#r-fant"], { opacity: 0, duration: 0.8 }, T.des);')],
))

# 6) Repaso
escenas.append(contenido(
    "repaso", "k", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "act": "actitud-0.1", "con": "confía-0.1"},
    [{"kind": "panel", "svg": f"""          {OSCURO}
          {indicador("k", 170, 170, 130)}
          <g id="k-ok"><text x="360" y="150" {M} font-size="30" fill="var(--green)">ALAS</text>
            <text x="360" y="190" {M} font-size="30" fill="var(--green)">NIVELADAS</text>
            <text x="360" y="250" {M} font-size="30" fill="var(--green)">✓ CONFÍA</text></g>"""}],
    [("¿TE SIENTES INCLINADO?", "amber", "Mira el <b>indicador de actitud</b> y confía en él, no en tu cuerpo.", "T.ini")],
    ocultos=["#k-ok"],
    steps=[("pulse", "#k-hz", "T.act", "170 170"), ("show", "#k-ok", "T.con")],
))

escenas.append(cierre("41", "Coriolis y la espiral mortal",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--red)" stroke-width="4" />
        <path d="M110 30 Q160 40 150 72 Q140 104 104 96 Q80 88 92 68 Q102 54 118 64" fill="none" stroke="var(--red)" stroke-width="6" />
        <text x="200" y="82" {M} font-size="28" fill="var(--red)">GRAVEYARD SPIRAL</text>""", "coriolis-0.1"))

montar(EP, "40", "Factores humanos", escenas)
print("EP40 escenas:", [e[0] for e in escenas])
