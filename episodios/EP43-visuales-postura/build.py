"""Genera las escenas del EP43 con tools/escena.py, tools/carta.py y tools/instrumentos.py.
Ejecutar desde la raíz: python episodios/EP43-visuales-postura/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M, avion_atras, indicador, piloto

EP = "episodios/EP43-visuales-postura"
PDF = "../curso-vuelo-instrumentos.pdf"
OSCURO = '<rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />'

P37 = Pagina(EP, "pag3-7", PDF, 73)
VISUAL = (68, 88, 314, 146)
FALSO = (68, 164, 314, 262)
AUTO = (68, 266, 314, 340)
POST1 = (68, 342, 314, 412)
POST2 = (317, 40, 564, 132)
FUERZAS = (317, 98, 564, 146)
FIG38 = (68, 428, 564, 714)

ESTRELLAS = [(40, 30), (110, 64), (180, 22), (250, 50), (330, 18), (400, 58), (470, 28), (540, 70), (600, 36),
             (70, 104), (500, 112), (610, 120)]


def noche(id_, w=640, h=260):
    """Cielo nocturno con estrellas (tokens de la serie)."""
    est = "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="var(--ink)" opacity="0.85" />' for x, y in ESTRELLAS if y < h)
    return (f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="var(--ground)" /><stop offset="1" stop-color="var(--sky-top)" /></linearGradient></defs>'
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="url(#{id_})" />{est}')


def nube(id_, cy=176, ang=-12):
    """Capa de nubes inclinada (el falso horizonte) + luces del suelo alineadas con ella."""
    luces = "".join(f'<circle cx="{x}" cy="{cy + 40}" r="4" fill="var(--amber)" />' for x in range(40, 640, 48))
    return (f'<g id="{id_}" transform="rotate({ang} 320 {cy})">'
            f'<path d="M-80 {cy} Q40 {cy - 22} 160 {cy - 6} Q280 {cy - 26} 400 {cy - 8} Q520 {cy - 24} 720 {cy} L720 {cy + 24} L-80 {cy + 24} Z" '
            f'fill="var(--class-a)" opacity="0.55" />{luces}</g>')


escenas = []

# 0) Gancho: un horizonte que no existe
escenas.append(gancho(
    "43", "Falso horizonte", "Autocinesis y postura",
    f"""          {noche("g-noche", 640, 340)}
          {nube("g-nube", 200, -12)}
          <g id="g-real"><line x1="0" y1="250" x2="640" y2="250" stroke="var(--green)" stroke-width="4" stroke-dasharray="14 10" />
            <text x="440" y="290" {M} font-size="28" fill="var(--green)">REAL</text></g>
          <g transform="rotate(-12 320 120)">{avion_atras("g-av", 320, 120, s=0.42)}</g>
          <text x="20" y="44" {M} font-size="28" fill="var(--amber)">¿HORIZONTE?</text>""",
    "Cap. 3 · Visual Illusions · Postural Considerations · pág. 3-7",
    {"ep": "episodio-0.05", "sub": "visuales-0.1", "hor": "horizonte-0.1"},
    steps=[("pulse", "#g-real", "T.hor", "320 250")],
    cap=3,
))

# 1) Ilusiones visuales: dos que solo dependen de la vista
escenas.append(carta(
    "visuales", "v", "PÁG. 3-7 · VISUAL ILLUSIONS", "Ilusiones visuales",
    {"ini": "ilusiones-0.1", "ojo": "ojos-0.1", "dos": "dos-0.1", "fal": "falso-0.1", "aut": "autocinesis-0.1"},
    [Toma("0", P37, VISUAL, marcas=[("T.ini", P37.caja("Visual Illusions", n=1)), ("T.fal", P37.caja("false horizon", n=1)),
                                    ("T.aut", P37.caja("autokinesis", n=1), "magenta")])],
    notas=[("T.ini", "red", "MUY PELIGROSAS", "Porque confiamos en los <b>ojos</b>."),
           ("T.dos", "amber", "SOLO LA VISTA", "Dos ilusiones: <b>falso horizonte</b> y <b>autocinesis</b>.")],
    fuente="FAA-H-8083-15B · pág. 3-7",
))

# 2) Falso horizonte: el avión se alinea con la nube inclinada → alabeo real sin darte cuenta
fh = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#0b1a2a" />
          {noche("h-noche", 640, 260)}
          {nube("h-nube", 176, -12)}
          <g id="h-real"><line x1="0" y1="200" x2="640" y2="200" stroke="var(--green)" stroke-width="4" stroke-dasharray="14 10" />
            <rect x="372" y="210" width="258" height="36" rx="6" fill="#0b1a2a" opacity="0.85" />
            <text x="382" y="238" {M} font-size="28" fill="var(--green)">HORIZONTE REAL</text></g>
          <text x="14" y="32" {M} font-size="28" fill="var(--magenta)">NUBE INCLINADA</text>
          {avion_atras("h-av", 320, 110, s=0.42)}
          {indicador("h", 120, 340, 70)}
          <text x="230" y="330" {M} font-size="28" fill="var(--ink-dim)">ACTITUD REAL:</text>
          <text id="h-txt" x="230" y="372" {M} font-size="28" fill="var(--green)">ALAS NIVELADAS</text>
          <text id="h-txt2" x="230" y="372" {M} font-size="28" fill="var(--red)">ALABEO 12° SIN SABERLO</text>
        </svg>"""
escenas.append(carta(
    "horizonte", "h", "PÁG. 3-7 · FALSE HORIZON", "Falso horizonte",
    {"ini": "falso-0.1", "nub": "nubes-0.1", "ocu": "oculto-0.1", "aur": "aurora-0.1", "luc": "luces@1-0.1",
     "geo": "geométricos-0.1", "ref": "referencia-0.1", "ali": "alineas-0.1", "pel": "peligrosa-0.1", "cue": "cuenta-0.1"},
    [Toma("0", P37, FALSO, marcas=[("T.ini", P37.caja("False Horizon", n=2)), ("T.nub", P37.caja("sloping cloud")),
                                   ("T.ocu", P37.caja("obscured horizon")), ("T.aur", P37.caja("aurora")),
                                   ("T.luc", P37.caja("ground lights and stars")), ("T.geo", P37.caja("geometric patterns")),
                                   ("T.pel", P37.caja("dangerous attitude"), "red")])],
    notas=[("T.ini", "amber", "REFERENCIAS ENGAÑOSAS", "Nubes inclinadas, aurora, luces del suelo y estrellas."),
           ("T.ali", "red", "EL PELIGRO", "Te alineas con ella: <b>actitud peligrosa</b> sin darte cuenta.")],
    fuente="FAA-H-8083-15B · pág. 3-7",
    paneles=[("h-dib", fh, "T.ref-0.4", None)],
    extra_js=['tl.set(["#h-real", "#h-txt2"], { opacity: 0 }, 0);',
              'tl.to("#h-av", { rotation: -12, svgOrigin: "320 110", duration: 1.6, ease: "power2.inOut" }, T.ali);',
              'tl.to("#h-hz", { rotation: 12, svgOrigin: "120 340", duration: 1.6, ease: "power2.inOut" }, T.ali);',
              'tl.to("#h-txt", { opacity: 0, duration: 0.3 }, T.pel);', 'tl.to("#h-txt2", { opacity: 1, duration: 0.3 }, T.pel);',
              'tl.to("#h-real", { opacity: 1, duration: 0.4 }, T.pel);',
              'tl.fromTo("#h-real", { scale: 1 }, { scale: 1.04, svgOrigin: "320 200", duration: 0.25, yoyo: true, repeat: 1 }, T.cue);'],
))

# 3) Autocinesis: la luz fija parece moverse
fa = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          {noche("a-noche", 640, 420)}
          <circle id="a-luz" cx="320" cy="140" r="9" fill="var(--amber)" />
          <circle cx="320" cy="140" r="22" fill="var(--amber)" opacity="0.25" />
          <text x="14" y="32" {M} font-size="28" fill="var(--amber)">LUZ FIJA</text>
          <g id="a-fan"><circle cx="320" cy="140" r="12" fill="none" stroke="var(--magenta)" stroke-width="4" stroke-dasharray="6 5" /></g>
          <g id="a-ft"><rect x="372" y="12" width="258" height="36" rx="6" fill="#0b1a2a" opacity="0.85" />
            <text x="382" y="40" {M} font-size="28" fill="var(--magenta)">LO QUE VES</text></g>
          {avion_atras("a-av", 320, 320, s=0.42)}
          <g id="a-alerta"><rect x="10" y="368" width="370" height="40" rx="6" fill="#0b1a2a" opacity="0.9" />
            <text x="20" y="398" {M} font-size="28" fill="var(--red)">¡PIERDES EL CONTROL!</text></g>
        </svg>"""
ruta = [(-60, -30), (40, 20), (90, -40), (-20, 40), (-90, 0), (50, -20)]
mov = []
for i, (x, y) in enumerate(ruta):
    mov.append(f'tl.to("#a-fan", {{ x: {x}, y: {y}, duration: 0.9, ease: "sine.inOut" }}, T.seg + {i * 0.9:.1f});')
escenas.append(carta(
    "autocinesis", "a", "PÁG. 3-7 · AUTOKINESIS", "Autocinesis",
    {"ini": "autocinesis-0.1", "osc": "oscuridad-0.1", "luz": "luz-0.1", "seg": "segundos-0.1", "mue": "mueve-0.1",
     "ali": "alinear-0.1", "fal": "falsos-0.1", "con": "control-0.1"},
    [Toma("0", P37, AUTO, marcas=[("T.ini", P37.caja("Autokinesis", n=2)), ("T.luz", P37.caja("stationary light")),
                                  ("T.seg", P37.caja("many seconds")), ("T.con", P37.caja("lose"), "red")])],
    notas=[("T.ini", "amber", "EN LA OSCURIDAD", "Miras fijo una <b>luz quieta</b> muchos segundos…"),
           ("T.mue", "magenta", "LO QUE VES", "…y parece que <b>se mueve</b>."),
           ("T.ali", "red", "EL PELIGRO", "Si te alineas con ella, <b>pierdes el control</b>.")],
    fuente="FAA-H-8083-15B · pág. 3-7",
    paneles=[("a-dib", fa, "T.luz-0.4", None)],
    extra_js=['tl.set(["#a-fan", "#a-ft", "#a-alerta"], { opacity: 0 }, 0);',
              'tl.to(["#a-fan", "#a-ft"], { opacity: 1, duration: 0.4 }, T.seg);', *mov,
              'tl.to("#a-av", { rotation: -20, svgOrigin: "320 320", duration: 0.9, ease: "sine.inOut" }, T.ali);',
              'tl.to("#a-av", { rotation: 18, svgOrigin: "320 320", duration: 0.9, ease: "sine.inOut" }, T.ali + 0.9);',
              'tl.to("#a-av", { rotation: -28, svgOrigin: "320 320", duration: 0.9, ease: "sine.inOut" }, T.ali + 1.8);',
              'tl.to("#a-alerta", { opacity: 1, duration: 0.3 }, T.con);'],
))

# 4) Sistema postural: piel, articulaciones y músculos → cerebro
filas = [("p-pie", 92, "PIEL", "mus-0.3"), ("p-art", 152, "ARTICULACIONES", "mus-0.1"), ("p-mus", 212, "MÚSCULOS", "mus+0.1")]
fp = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#0b1a2a" />
          {piloto("p-pil", 150, 360)}
          <g id="p-cer"><circle cx="150" cy="248" r="18" fill="none" stroke="var(--cyan)" stroke-width="4" />
            <text x="290" y="306" {M} font-size="28" fill="var(--cyan)">→ CEREBRO</text>
            <path d="M282 296 L176 252" stroke="var(--cyan)" stroke-width="3" /></g>
          {''.join(f'<g id="{i}"><rect x="280" y="{y - 30}" width="340" height="44" rx="8" fill="var(--panel)" stroke="var(--green)" stroke-width="3" />'
                   f'<text x="296" y="{y + 2}" {M} font-size="28" fill="var(--green)">{t}</text></g>' for i, y, t, _ in filas)}
          <g id="p-gra"><line x1="560" y1="330" x2="560" y2="400" stroke="var(--amber)" stroke-width="5" />
            <path d="M548 390 L560 412 L572 390 Z" fill="var(--amber)" />
            <text x="390" y="390" {M} font-size="28" fill="var(--amber)">GRAVEDAD</text></g>
          <text x="14" y="40" {M} font-size="28" fill="var(--ink-dim)">SISTEMA POSTURAL</text>
        </svg>"""
escenas.append(carta(
    "postural", "p", "PÁG. 3-7 · POSTURAL", "Sistema postural",
    {"ini": "postural-0.1", "pie": "piel-0.1", "art": "articulaciones-0.1", "mus": "músculos-0.1", "cer": "cerebro-0.1",
     "gra": "gravedad-0.1", "vol": "sensaciones-0.1", "vis": "vista-0.1", "fia": "fiables-0.1"},
    [Toma("0", P37, POST1, marcas=[("T.ini", P37.caja("Postural Considerations")), ("T.pie", P37.caja("skin, joints")),
                                   ("T.gra", P37.caja("gravitational pull"), "amber")]),
     Toma("T.vol-0.6", P37, POST2, marcas=[("T.vol", P37.caja("Seat of the pants")), ("T.fia", P37.caja("fairly reliable"), "green")])],
    notas=[("T.ini", "green", "SEÑALES DEL CUERPO", "Piel, articulaciones y músculos, frente a la <b>gravedad</b>."),
           ("T.vol", "amber", "“SEAT OF THE PANTS”", "Volar por las sensaciones del asiento: con vista y oído interno, <b>bastante fiable</b>.")],
    fuente="FAA-H-8083-15B · pág. 3-7",
    paneles=[("p-dib", fp, "T.mus-0.4", "T.vol-0.9")],
    extra_js=['tl.set("#p-dib", { opacity: 0 }, 0);', 'tl.set(["#p-pie", "#p-art", "#p-mus", "#p-cer", "#p-gra"], { opacity: 0 }, 0);',
              *[f'tl.to("#{i}", {{ opacity: 1, duration: 0.3 }}, T.{a});' for i, _, _, a in filas],
              'tl.to("#p-cer", { opacity: 1, duration: 0.3 }, T.cer);', 'tl.to("#p-gra", { opacity: 1, duration: 0.3 }, T.gra);'],
))

# 5) Fig. 3-8: las fuerzas de aceleración superan a la gravedad
escenas.append(carta(
    "figura", "f", "FIG. 3-8 · FUERZA CENTRÍFUGA", "Sensaciones falsas",
    {"ini": "situaciones-0.1", "sup": "superan-0.1", "fal": "falsas-0.1", "fig": "figura-0.1", "der": "derrape-0.1",
     "res": "resbale-0.1", "vir": "descoordinado-0.1", "lad": "lado-0.1", "asc": "ascenso-0.1", "tur": "turbulencia-0.1"},
    [Toma("0", P37, FUERZAS, marcas=[("T.sup", P37.caja("overpowering gravity"), "red")]),
     Toma("T.fig-0.6", P37, FIG38, marcas=[("T.fig", P37.caja("Level", n=1, clip=(140, 512, 200, 538)), "green")]),
     Toma("T.der-0.5", P37, (72, 556, 236, 662), dur=0.6, marcas=[("T.der", P37.caja("Level skid"))]),
     Toma("T.res-0.3", P37, (232, 556, 400, 662), dur=0.5, directo=True, marcas=[("T.res", P37.caja("Forward slip"))]),
     Toma("T.vir-0.3", P37, (396, 556, 562, 662), dur=0.5, directo=True,
          marcas=[("T.vir", P37.caja("Uncoordinated turn", clip=(410, 640, 520, 662)))]),
     Toma("T.lad-0.6", P37, (176, 652, 456, 694), dur=0.6, directo=True, marcas=[("T.lad", P37.caja("forced sideways"), "red")]),
     Toma("T.asc-0.6", P37, FUERZAS, marcas=[("T.asc", P37.caja("climbing turns")), ("T.tur", P37.caja("turbulence"))])],
    notas=[("T.ini", "red", "ACELERACIÓN > GRAVEDAD", "Aparecen <b>sensaciones falsas</b>."),
           ("T.der", "amber", "SE SIENTEN IGUAL", "Derrape, resbale o descoordinado: <b>te empujan de lado</b>."),
           ("T.asc", "magenta", "TAMBIÉN", "Virajes en <b>ascenso</b> y <b>turbulencia</b>.")],
    fuente="FAA-H-8083-15B · pág. 3-7",
))

# 6) Repaso
filas_r = [("k-1", 14, "var(--magenta)", "OJOS: FALSO HORIZONTE"), ("k-2", 94, "var(--magenta)", "OJOS: AUTOCINESIS"),
           ("k-3", 174, "var(--amber)", "ASIENTO: FUERZAS FALSAS"), ("k-4", 254, "var(--green)", "→ MIRA LOS INSTRUMENTOS")]
escenas.append(contenido(
    "repaso", "k", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "ojo": "ojos-0.1", "asi": "asiento-0.1", "ins": "instrumentos-0.1"},
    [{"kind": "panel", "svg": OSCURO + "".join(
        f'<g id="{i}"><rect x="20" y="{y}" width="600" height="70" rx="10" fill="var(--panel)" stroke="{c}" stroke-width="3" />'
        f'<text x="40" y="{y + 46}" {M} font-size="28" fill="{c}">{t}</text></g>' for i, y, c, t in filas_r)}],
    [("DE NOCHE O SIN HORIZONTE", "amber", "Tu referencia son <b>los instrumentos</b>.", "T.ini")],
    ocultos=["#k-1", "#k-2", "#k-3", "#k-4"],
    steps=[("show", "#k-1", "T.ojo"), ("show", "#k-2", "T.ojo+0.3"), ("show", "#k-3", "T.asi"), ("show", "#k-4", "T.ins")],
))

escenas.append(cierre("44", "Demostrar la desorientación",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="#050d16" stroke="var(--violet)" stroke-width="4" />
        <path d="M60 70 Q110 100 160 70" fill="none" stroke="var(--ink)" stroke-width="5" />
        <path d="M180 70 Q230 100 280 70" fill="none" stroke="var(--ink)" stroke-width="5" />
        <text x="320" y="82" {M} font-size="28" fill="var(--violet)">OJOS CERRADOS</text>""", "demuestra-0.1"))

montar(EP, "43", "Factores humanos", escenas)
print("EP43 escenas:", [e[0] for e in escenas])
