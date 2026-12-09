"""Genera las escenas del EP46 con tools/escena.py, tools/carta.py y tools/instrumentos.py.
Ejecutar desde la raíz: python episodios/EP46-ilusiones-opticas-pista/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M

EP = "episodios/EP46-ilusiones-opticas-pista"
PDF = "../curso-vuelo-instrumentos.pdf"
OSCURO = '<rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />'
F39 = "FAA-H-8083-15B · pág. 3-9"

P39 = Pagina(EP, "pag3-9", PDF, 75)
P310 = Pagina(EP, "pag3-10", PDF, 76)
OPT = (68, 228, 316, 380)
ANCHO = (68, 383, 316, 503)
PEND = (68, 509, 316, 590)
FEAT = (68, 596, 316, 694)
FIG = (36, 40, 520, 590)
FIGA = (370, 48, 520, 172)
FIGB = (370, 300, 520, 426)

# Senda de aproximación en la vista lateral (mitad inferior del panel): inicio → toma de contacto
SENDAS = {"n": ((40, 250), (500, 396)), "b": ((40, 300), (420, 396)), "a": ((40, 218), (600, 396))}


def pista(p, noche=False, agua=False):
    """Panel 640×420 (regla 4B): arriba LO QUE VES desde la cabina (pista #p-rw: scaleX = ancho, scaleY = pendiente);
    abajo DE PERFIL con la senda normal (verde) y la senda por la ilusión (#p-pb baja, #p-pa alta, magenta)."""
    cielo = "var(--ground)" if noche else "var(--sky-top)"
    suelo = "#050d16" if noche else "var(--earth)"
    if noche:
        rw = "".join(f'<circle cx="{320 + d * (100 - 80 * t)}" cy="{200 - 108 * t}" r="{5 - 3 * t:.1f}" fill="var(--amber)" />'
                     for d in (-1, 1) for t in (0, 0.2, 0.4, 0.6, 0.8, 1.0))
    else:
        rw = ('<path d="M220 200 L420 200 L340 92 L300 92 Z" fill="#3b4652" stroke="var(--ink)" stroke-width="3" />'
              '<path d="M320 196 L320 100" stroke="var(--ink)" stroke-width="3" stroke-dasharray="12 10" />')
    olas = ("".join(f'<path d="M{x} {y} q14 -6 28 0" fill="none" stroke="var(--class-a)" stroke-width="3" opacity="0.6" />'
                    for x, y in [(60, 392), (160, 404), (260, 394), (360, 406), (100, 412)]) if agua else "")
    sendas = "".join(
        f'<line id="{p}-p{k}" x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{"var(--green)" if k == "n" else "var(--magenta)"}" '
        f'stroke-width="4" stroke-dasharray="{"14 8" if k == "n" else "6 6"}" />' for k, (a, b) in SENDAS.items())
    return f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#0b1a2a" />
          <rect x="0" y="0" width="640" height="90" fill="{cielo}" />
          <rect x="0" y="90" width="640" height="112" fill="{suelo}" />
          <g id="{p}-rw">{rw}</g>
          <text x="14" y="34" {M} font-size="28" fill="var(--cyan)">LO QUE VES</text>
          <line x1="0" y1="206" x2="640" y2="206" stroke="var(--ink-dim)" stroke-width="2" />
          <text x="14" y="244" {M} font-size="28" fill="var(--ink-dim)">DE PERFIL</text>
          <line x1="0" y1="398" x2="640" y2="398" stroke="var(--earth)" stroke-width="6" />{olas}
          <g id="{p}-lrw"><rect x="480" y="392" width="140" height="10" fill="var(--ink)" /></g>
          {sendas}
          <circle id="{p}-dot" cx="0" cy="0" r="9" fill="var(--magenta)" />
          <text id="{p}-lab" x="626" y="244" text-anchor="end" {M} font-size="28" fill="var(--magenta)"></text>
        </svg>"""


def base(p):
    return [f'tl.set(["#{p}-pb", "#{p}-pa", "#{p}-dot"], {{ opacity: 0 }}, 0);']


def senda(p, k, t, lab, dur=2.0):
    """Muestra la senda k (b = baja, a = alta), oculta la otra y lleva el punto magenta por ella."""
    (x0, y0), (x1, y1) = SENDAS[k]
    otra = "a" if k == "b" else "b"
    return [f'tl.to("#{p}-p{otra}", {{ opacity: 0, duration: 0.2 }}, {t});',
            f'tl.to(["#{p}-p{k}", "#{p}-dot"], {{ opacity: 1, duration: 0.3 }}, {t});',
            f'tl.fromTo("#{p}-dot", {{ x: {x0}, y: {y0} }}, {{ x: {x1}, y: {y1}, duration: {dur}, ease: "none", immediateRender: false }}, {t});',
            f'tl.set("#{p}-lab", {{ textContent: "{lab}" }}, {t});']


def rw(p, t, sx=1, sy=1, dur=0.8):
    return [f'tl.to("#{p}-rw", {{ scaleX: {sx}, scaleY: {sy}, svgOrigin: "320 200", duration: {dur}, ease: "power2.inOut" }}, {t});']


escenas = []

# 0) Gancho
escenas.append(gancho(
    "46", "Ilusiones ópticas", "Pistas que engañan",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          <rect x="0" y="0" width="640" height="130" fill="var(--sky-top)" />
          <rect x="0" y="130" width="640" height="210" fill="var(--earth)" />
          <g id="g-rw"><path d="M270 340 L370 340 L330 136 L310 136 Z" fill="#3b4652" stroke="var(--ink)" stroke-width="3" />
            <path d="M320 334 L320 146" stroke="var(--ink)" stroke-width="3" stroke-dasharray="12 10" /></g>
          <text x="20" y="44" {M} font-size="28" fill="var(--amber)">¿ALTO O BAJO?</text>""",
    "Cap. 3 · Optical Illusions · págs. 3-9 y 3-10",
    {"ep": "episodio-0.05", "sub": "ilusiones-0.1", "alt": "altura-0.1"},
    steps=[("pulse", "#g-rw", "T.alt", "320 240")],
    cap=3,
))

# 1) Ilusiones ópticas: la vista y el paso a referencias visuales
escenas.append(carta(
    "opticas", "o", "PÁG. 3-9 · OPTICAL ILLUSIONS", "Ilusiones ópticas",
    {"ini": "vista-0.1", "ras": "rasgos-0.1", "ate": "aterrizaje-0.1", "pas": "pasar-0.1", "apa": "aparecen-0.1"},
    [Toma("0", P39, OPT, marcas=[("T.ini", P39.caja("vision is the most important")), ("T.ras", P39.caja("various terrain features")),
                                 ("T.ate", P39.caja("primarily associated with landing"), "red"),
                                 ("T.pas", P39.caja("transition from reliance on instruments"), "cyan")])],
    notas=[("T.ini", "green", "LA VISTA", "El sentido <b>más importante</b> para volar seguro."),
           ("T.ate", "red", "SOBRE TODO AL ATERRIZAR", "Justo cuando pasas de los instrumentos <b>a las referencias de afuera</b>.")],
    fuente=F39,
))

# 2) Ancho de la pista
escenas.append(carta(
    "ancho", "a", "PÁG. 3-9 · RUNWAY WIDTH", "Ancho de pista",
    {"ini": "ancho-0.1", "ang": "angosta-0.1", "alt": "alto-0.1", "baj": "baja-0.1", "cho": "chocar-0.1", "ant": "antes-0.1",
     "anc": "ancha-0.1", "baj2": "bajo-0.1", "niv": "nivelas-0.1", "dur": "duro-0.1"},
    [Toma("0", P39, ANCHO, marcas=[("T.ini", P39.caja("Runway Width Illusion")), ("T.ang", P39.caja("narrower-than-usual runway")),
                                   ("T.cho", P39.caja("striking objects"), "red"), ("T.anc", P39.caja("wider-than-usual")),
                                   ("T.dur", P39.caja("landing hard"), "red")])],
    notas=[("T.ang", "magenta", "PISTA ANGOSTA", "Crees que estás <b>alto</b>: vuelas <b>bajo</b> y aterrizas antes."),
           ("T.anc", "magenta", "PISTA ANCHA", "Crees que estás <b>bajo</b>: nivelas alto, <b>aterrizas duro</b> o te pasas.")],
    fuente=F39,
    paneles=[("a-dib", pista("a"), "T.ang+0.4", None)],
    extra_js=[*base("a"), *rw("a", "T.alt", 0.5), *senda("a", "b", "T.baj", "SENDA BAJA"),
              *rw("a", "T.anc", 1.7), *senda("a", "a", "T.niv-0.4", "SENDA ALTA")],
))

# 3) Pendiente de la pista y del terreno
escenas.append(carta(
    "pendiente", "s", "PÁG. 3-9 · SLOPES", "Pendiente",
    {"ini": "pendiente-0.1", "sub": "suben-0.1", "alt": "alto-0.1", "baj": "baja-0.1", "bjn": "bajan-0.1", "con": "contrario-0.1",
     "apr": "aproximas-0.1"},
    [Toma("0", P39, PEND, marcas=[("T.ini", P39.caja("Runway and Terrain Slopes Illusion")), ("T.sub", P39.caja("upsloping runway")),
                                  ("T.baj", P39.caja("lower approach", n=2), "red"), ("T.bjn", P39.caja("Downsloping runways"))])],
    notas=[("T.sub", "magenta", "SUBE HACIA ADELANTE", "Crees que estás <b>alto</b>: vuelas <b>bajo</b>."),
           ("T.bjn", "magenta", "BAJA HACIA ADELANTE", "Crees que estás <b>bajo</b>: te aproximas <b>alto</b>.")],
    fuente=F39,
    paneles=[("s-dib", pista("s"), "T.sub-0.2", None)],
    extra_js=[*base("s"),
              'tl.to("#s-rw", { scaleY: 0.8, svgOrigin: "320 200", duration: 0.8 }, T.sub);',
              'tl.to("#s-lrw", { rotation: -8, svgOrigin: "480 398", duration: 0.8 }, T.sub);',
              'tl.to("#s-rw", { scaleY: 1.3, svgOrigin: "320 200", duration: 0.8 }, T.sub+0.9);',
              *senda("s", "b", "T.baj", "SENDA BAJA"),
              'tl.to("#s-lrw", { rotation: 8, svgOrigin: "480 398", duration: 0.8 }, T.bjn);',
              'tl.to("#s-rw", { scaleY: 0.6, svgOrigin: "320 200", duration: 0.8 }, T.bjn);',
              *senda("s", "a", "T.apr-0.6", "SENDA ALTA")],
))

# 4) Fig. 3-9 original
escenas.append(carta(
    "figura", "f", "FIG. 3-9 · PÁG. 3-10", "Figura 3-9",
    {"ini": "figura-0.1", "ang": "angosta-0.1", "aba": "abajo-0.1", "anc": "ancha-0.1", "arr": "arriba-0.1"},
    [Toma("0", P310, FIG, marcas=[("T.ini", P310.caja("Figure 3-9. Runway width and slope illusions."))]),
     Toma("T.ang-0.5", P310, FIGA, zmax=3, dur=0.6, marcas=[("T.ang", P310.caja("A narrower-than-usual runway"))]),
     Toma("T.ang+0.8", P310, FIGB, zmax=3, dur=0.5, directo=True, marcas=[("T.ang+1.1", P310.caja("An upsloping runway"))]),
     Toma("T.anc-0.4", P310, FIGA, zmax=3, dur=0.5, directo=True,
          marcas=[("T.anc", P310.caja("A wider-than-usual runway"), "green")]),
     Toma("T.anc+0.8", P310, FIGB, zmax=3, dur=0.5, directo=True,
          marcas=[("T.anc+1.1", P310.caja("A downsloping runway"), "green")])],
    notas=[("T.ang", "magenta", "TE LLEVAN ABAJO", "Pista <b>angosta</b> y pista que <b>sube</b>."),
           ("T.anc", "green", "TE LLEVAN ARRIBA", "Pista <b>ancha</b> y pista que <b>baja</b>.")],
    fuente="FAA-H-8083-15B · Fig. 3-9",
))

# 5) Terreno sin rasgos: agujero negro
escenas.append(carta(
    "agujero", "h", "PÁG. 3-9 · FEATURELESS", "Agujero negro",
    {"ini": "tercera-0.1", "nad": "nada-0.1", "agu": "agua-0.1", "osc": "oscuras-0.1", "nie": "nieve-0.1", "alt": "alto-0.1",
     "neg": "negro-0.1", "baj": "bajo-0.1"},
    [Toma("0", P39, FEAT, marcas=[("T.ini", P39.caja("Featureless Terrain Illusion")), ("T.agu", P39.caja("overwater approach")),
                                  ("T.osc", P39.caja("darkened areas")), ("T.nie", P39.caja("featureless by snow")),
                                  ("T.neg", P39.caja("black hole approach"), "red")])],
    notas=[("T.ini", "amber", "SIN NADA ALREDEDOR", "Agua, zonas oscuras o nieve: crees que estás <b>alto</b>."),
           ("T.neg", "red", "“BLACK HOLE APPROACH”", "La aproximación de agujero negro: <b>vuelas más bajo</b>.")],
    fuente=F39,
    paneles=[("h-dib", pista("h", noche=True, agua=True), "T.alt-0.4", None)],
    extra_js=[*base("h"), *senda("h", "b", "T.neg", "SENDA BAJA", 2.4)],
))

# 6) Repaso
filas = [("k-1", 14, "var(--magenta)", "ANGOSTA O SUBE → BAJO"), ("k-2", 94, "var(--magenta)", "ANCHA O BAJA → ALTO"),
         ("k-3", 174, "var(--red)", "AGUJERO NEGRO → BAJO"), ("k-4", 254, "var(--green)", "→ COMPARA CON INSTRUMENTOS")]
escenas.append(contenido(
    "repaso", "k", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "ate": "aterrizaje-0.1", "eng": "engañarte-0.1", "com": "compara-0.1"},
    [{"kind": "panel", "svg": OSCURO + "".join(
        f'<g id="{i}"><rect x="20" y="{y}" width="600" height="70" rx="10" fill="var(--panel)" stroke="{c}" stroke-width="3" />'
        f'<text x="40" y="{y + 46}" {M} font-size="28" fill="{c}">{t}</text></g>' for i, y, c, t in filas)}],
    [("LO QUE VES ENGAÑA", "amber", "En el aterrizaje, <b>compara con tus instrumentos</b>.", "T.ini")],
    ocultos=["#k-1", "#k-2", "#k-3", "#k-4"],
    steps=[("show", "#k-1", "T.ate"), ("show", "#k-2", "T.ate+0.4"), ("show", "#k-3", "T.eng"), ("show", "#k-4", "T.com")],
))

escenas.append(cierre("47", "Más ilusiones ópticas",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="#050d16" stroke="var(--violet)" stroke-width="4" />
        {''.join(f'<line x1="{x}" y1="30" x2="{x - 14}" y2="60" stroke="var(--cyan)" stroke-width="3" />' for x in range(60, 240, 30))}
        <path d="M60 120 L140 70 L180 70 L260 120 Z" fill="none" stroke="var(--ink)" stroke-width="4" />
        <text x="290" y="82" {M} font-size="28" fill="var(--violet)">LLUVIA · NIEBLA</text>""", "ilusiones-0.1"))

montar(EP, "46", "Factores humanos", escenas)
print("EP46 escenas:", [e[0] for e in escenas])
