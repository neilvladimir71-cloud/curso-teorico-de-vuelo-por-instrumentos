"""Genera las escenas del EP47 con tools/escena.py, tools/carta.py y tools/instrumentos.py.
Ejecutar desde la raíz: python episodios/EP47-ilusiones-opticas-prevenir/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M

EP = "episodios/EP47-ilusiones-opticas-prevenir"
PDF = "../curso-vuelo-instrumentos.pdf"
OSCURO = '<rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />'
F39 = "FAA-H-8083-15B · pág. 3-9"
F310 = "FAA-H-8083-15B · pág. 3-10"

P39 = Pagina(EP, "pag3-9", PDF, 75)
P310 = Pagina(EP, "pag3-10", PDF, 76)
AGUA = (316, 38, 566, 98)
BRUMA = (316, 101, 566, 262)
NIEBLA = (316, 264, 566, 325)
LUCES = (316, 327, 566, 438)
PT1 = (316, 440, 566, 568)
PT23 = (316, 566, 566, 628)
PT4 = (316, 626, 566, 684)
PT5 = (40, 589, 280, 622)
PT67 = (40, 619, 280, 682)

# Senda de aproximación en la vista lateral (mitad inferior del panel): inicio → toma de contacto
SENDAS = {"n": ((40, 250), (500, 396)), "b": ((40, 300), (420, 396)), "a": ((40, 218), (600, 396))}


def vista(p, noche=False, capas=""):
    """Panel 640×420 (regla 4B): arriba LO QUE VES desde la cabina (#p-mundo = cielo, suelo y pista #p-rw, recortado
    a la ventana; `capas` = lluvia, bruma, niebla o luces encima); abajo DE PERFIL con la senda normal (verde) y la
    senda por la ilusión (#p-pb baja, #p-pa alta, magenta)."""
    cielo = "var(--ground)" if noche else "var(--sky-top)"
    suelo = "#050d16" if noche else "var(--earth)"
    if noche:
        rw = "".join(f'<circle cx="{320 + d * (100 - 80 * t)}" cy="{200 - 108 * t}" r="{5 - 3 * t:.1f}" fill="var(--amber)" />'
                     for d in (-1, 1) for t in (0, 0.2, 0.4, 0.6, 0.8, 1.0))
    else:
        rw = ('<path d="M220 200 L420 200 L340 92 L300 92 Z" fill="#3b4652" stroke="var(--ink)" stroke-width="3" />'
              '<path d="M320 196 L320 100" stroke="var(--ink)" stroke-width="3" stroke-dasharray="12 10" />')
    sendas = "".join(
        f'<line id="{p}-p{k}" x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{"var(--green)" if k == "n" else "var(--magenta)"}" '
        f'stroke-width="4" stroke-dasharray="{"14 8" if k == "n" else "6 6"}" />' for k, (a, b) in SENDAS.items())
    return f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <defs><clipPath id="{p}-clip"><rect x="0" y="0" width="640" height="204" /></clipPath></defs>
          <rect x="0" y="0" width="640" height="420" fill="#0b1a2a" />
          <g clip-path="url(#{p}-clip)">
            <g id="{p}-mundo"><rect x="0" y="-60" width="640" height="150" fill="{cielo}" />
              <rect x="0" y="90" width="640" height="180" fill="{suelo}" />
              <g id="{p}-rw">{rw}</g></g>
            {capas}
          </g>
          <text x="14" y="34" {M} font-size="28" fill="var(--cyan)">LO QUE VES</text>
          <line x1="0" y1="206" x2="640" y2="206" stroke="var(--ink-dim)" stroke-width="2" />
          <text x="14" y="244" {M} font-size="28" fill="var(--ink-dim)">DE PERFIL</text>
          <line x1="0" y1="398" x2="640" y2="398" stroke="var(--earth)" stroke-width="6" />
          <rect x="480" y="392" width="140" height="10" fill="var(--ink)" />
          {sendas}
          <circle id="{p}-dot" cx="0" cy="0" r="9" fill="var(--magenta)" />
          <text id="{p}-lab" x="626" y="244" text-anchor="end" {M} font-size="28" fill="var(--magenta)"></text>
        </svg>"""


def gotas(i):
    """Gotas de lluvia sobre el parabrisas (grupo #i)."""
    pts = [(70, 60), (150, 150), (210, 40), (290, 120), (380, 70), (450, 170), (520, 50), (590, 130), (120, 110), (480, 110)]
    return (f'<g id="{i}">' + "".join(
        f'<ellipse cx="{x}" cy="{y}" rx="9" ry="13" fill="var(--cyan)" opacity="0.55" />'
        f'<line x1="{x}" y1="{y + 13}" x2="{x - 3}" y2="{y + 34}" stroke="var(--cyan)" stroke-width="3" opacity="0.4" />'
        for x, y in pts) + "</g>")


def velo(i, color, op):
    """Velo de bruma o niebla sobre la ventana (grupo #i, opacidad op)."""
    return f'<rect id="{i}" x="0" y="0" width="640" height="204" fill="{color}" opacity="{op}" />'


def base(p, extra=()):
    sel = ", ".join(f'"{e}"' for e in [f"#{p}-pb", f"#{p}-pa", f"#{p}-dot", *extra])
    return [f'tl.set([{sel}], {{ opacity: 0 }}, 0);']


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


def mundo(p, t, y, dur=0.8):
    return [f'tl.to("#{p}-mundo", {{ y: {y}, duration: {dur}, ease: "power2.inOut" }}, {t});']


escenas = []

# 0) Gancho
escenas.append(gancho(
    "47", "Más ilusiones", "Y cómo prevenirlas",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          <rect x="0" y="0" width="640" height="130" fill="var(--sky-top)" />
          <rect x="0" y="130" width="640" height="210" fill="var(--earth)" />
          <g id="g-rw"><path d="M270 340 L370 340 L330 136 L310 136 Z" fill="#3b4652" stroke="var(--ink)" stroke-width="3" />
            <path d="M320 334 L320 146" stroke="var(--ink)" stroke-width="3" stroke-dasharray="12 10" /></g>
          {gotas("g-rain")}
          <text x="20" y="44" {M} font-size="28" fill="var(--amber)">¿UNA GOTA?</text>""",
    "Cap. 3 · Optical Illusions · págs. 3-9 y 3-10",
    {"ep": "episodio-0.05", "sub": "ilusiones-0.1", "pre": "prevenir-0.1"},
    steps=[("pulse", "#g-rw", "T.pre", "320 240")],
    cap=3,
))

# 1) Refracción del agua: lluvia en el parabrisas
escenas.append(carta(
    "lluvia", "w", "PÁG. 3-9 · WATER REFRACTION", "Lluvia",
    {"ini": "lluvia-0.1", "hor": "horizonte-0.1", "cre": "crees-0.1", "baj": "baja-0.3"},
    [Toma("0", P39, AGUA, marcas=[("T.ini", P39.caja("Rain on the windscreen")),
                                  ("T.hor", P39.caja("horizon appearing lower than it is"), "cyan")])],
    notas=[("T.hor", "magenta", "HORIZONTE MÁS BAJO", "Crees que estás <b>alto</b>: vuelas <b>bajo</b>.")],
    fuente=F39,
    paneles=[("w-dib", vista("w", capas=gotas("w-rain")), "T.hor+0.4", None)],
    extra_js=[*base("w"), *mundo("w", "T.hor+0.6", 28), *senda("w", "b", "T.baj", "SENDA BAJA")],
))

# 2) Bruma y aire muy claro
escenas.append(carta(
    "bruma", "z", "PÁG. 3-9 · HAZE", "Bruma",
    {"ini": "bruma-0.1", "lej": "lejos-0.1", "tie": "tiendes-0.1", "cla": "claro-0.1", "cer": "cerca-0.1",
     "apr": "aproximas-0.1", "pas": "pasarte-0.1", "dif": "difumina-0.1"},
    [Toma("0", P39, BRUMA, marcas=[("T.ini", P39.caja("Atmospheric haze")),
                                   ("T.lej", P39.caja("distance and height from the runway")),
                                   ("T.tie", P39.caja("low on the approach"), "red")])],
    notas=[("T.lej", "magenta", "BRUMA", "Te ves <b>lejos y alto</b>: quedas <b>bajo</b>."),
           ("T.cla", "cyan", "AIRE MUY CLARO", "Te ves <b>cerca</b>: vas <b>alto</b>, te pasas o vas al aire."),
           ("T.dif", "amber", "AGUA EN EL PARABRISAS", "Difumina la luz: <b>peor percepción de profundidad</b>.")],
    fuente=F39,
    paneles=[("z-dib", vista("z", capas=velo("z-haze", "var(--ink-dim)", 0.6) + gotas("z-rain")), "T.lej+0.5", None)],
    extra_js=[*base("z", ["#z-rain"]), *rw("z", "T.lej+0.5", 0.8, 0.8), *senda("z", "b", "T.tie", "SENDA BAJA"),
              'tl.to("#z-haze", { opacity: 0, duration: 0.6 }, T.cla);', *rw("z", "T.cer", 1.5, 1.5),
              *senda("z", "a", "T.apr", "SENDA ALTA"),
              'tl.to("#z-haze", { opacity: 0.5, duration: 0.6 }, T.dif);',
              'tl.to("#z-rain", { opacity: 1, duration: 0.6 }, T.dif);'],
))

# 3) Niebla
escenas.append(carta(
    "niebla", "n", "PÁG. 3-9 · FOG", "Niebla",
    {"ini": "niebla-0.1", "nar": "nariz-0.1", "emp": "empinas-0.1"},
    [Toma("0", P39, NIEBLA, marcas=[("T.ini", P39.caja("Flying into fog")),
                                    ("T.nar", P39.caja("illusion of pitching up")),
                                    ("T.emp", P39.caja("steepen the approach"), "red")])],
    notas=[("T.nar", "magenta", "SIENTES: NARIZ ARRIBA", "Si no lo reconoces, <b>empinas la aproximación</b> de golpe.")],
    fuente=F39,
    paneles=[("n-dib", vista("n", capas=velo("n-fog", "var(--ink-dim)", 0.0)) +
              "", "T.nar+0.6", None)],
    extra_js=[*base("n"),
              'tl.to("#n-fog", { opacity: 0.6, duration: 1.0 }, T.ini);',
              *mundo("n", "T.nar+0.8", 30),
              'tl.set("#n-lab", { textContent: "EMPINAS" }, T.emp);',
              'tl.to("#n-dot", { opacity: 1, duration: 0.3 }, T.emp);',
              'tl.fromTo("#n-dot", { x: 40, y: 250 }, { x: 260, y: 320, duration: 1.0, ease: "none", immediateRender: false }, T.emp);',
              'tl.to("#n-dot", { x: 330, y: 396, duration: 0.6, ease: "power2.in" }, T.emp+1.0);',
              'tl.to("#n-st", { strokeDashoffset: 0, duration: 1.6, ease: "none" }, T.emp);'],
))
# Trazo de la senda empinada (se dibuja detrás del punto)
escenas[-1] = (escenas[-1][0], escenas[-1][1].replace(
    '<circle id="n-dot"',
    '<path id="n-st" d="M40 250 L260 320 L330 396" fill="none" stroke="var(--magenta)" stroke-width="4" '
    'stroke-dasharray="335" stroke-dashoffset="335" />\n          <circle id="n-dot"'))

# 4) Ilusiones de las luces del suelo
CARRETERA = ('<g id="l-road">' + "".join(
    f'<circle cx="{60 + 34 * i}" cy="{196 - 15 * i}" r="{5 - 0.35 * i:.1f}" fill="var(--amber)" />' for i in range(9))
    + '<text x="30" y="80" font-family="var(--font-mono)" font-size="28" fill="var(--red)">¿PISTA?</text></g>')
escenas.append(carta(
    "luces", "l", "PÁG. 3-9 · GROUND LIGHTING", "Luces del suelo",
    {"ini": "luces-0.1", "car": "carretera-0.1", "tre": "tren-0.1", "par": "parecer-0.1", "ilu": "iluminada@2-0.1",
     "cer": "cercana-0.1", "alt": "alto-0.1"},
    [Toma("0", P39, LUCES, marcas=[("T.ini", P39.caja("Ground Lighting Illusions")),
                                   ("T.car", P39.caja("such as a road or lights on")),
                                   ("T.tre", P39.caja("moving trains")),
                                   ("T.par", P39.caja("can be mistaken for runway and approach"), "red")])],
    notas=[("T.car", "red", "CARRETERA O TREN", "Una fila de luces <b>parece la pista</b>."),
           ("T.ilu", "magenta", "PISTA MUY ILUMINADA", "Sin luces alrededor <b>parece más cerca</b>: vuelas <b>alto</b>.")],
    fuente=F39,
    paneles=[("l-dib", vista("l", noche=True, capas=CARRETERA), "T.par+0.4", None)],
    extra_js=[*base("l"), 'tl.from("#l-road", { opacity: 0, duration: 0.6 }, T.par+0.6);',
              'tl.to("#l-road", { opacity: 0, duration: 0.4 }, T.ilu);', *rw("l", "T.ilu", 1.5, 1.5),
              *senda("l", "a", "T.cer", "SENDA ALTA")],
))

# 5) Cómo prevenir: medidas 1 a 3
escenas.append(carta(
    "prevenir", "p", "PÁG. 3-9 · HOW TO PREVENT", "Prevenir",
    {"ini": "prevenir-0.1", "pri": "primera-0.1", "con": "conoces-0.1", "dia": "diagrama-0.1", "sup": "supplement-0.4",
     "pen": "pendiente-0.1", "seg": "segunda-0.1", "noc": "noche@2-0.1", "ter": "tercera-0.1", "air": "aire-0.1"},
    [Toma("0", P39, PT1, marcas=[("T.ini", P39.caja("How To Prevent Landing Errors Due to")),
                                 ("T.pri", P39.caja("Anticipate the possibility of visual illusions during")),
                                 ("T.con", P39.caja("unfamiliar airports, particularly at night")),
                                 ("T.dia", P39.caja("diagrams and the Airport/Facility Directory (A/FD)"), "cyan"),
                                 ("T.pen", P39.caja("for information on runway slope, terrain, and lighting."))]),
     Toma("T.seg-0.5", P39, PT23, zmax=2.4, marcas=[("T.seg", P39.caja("Make frequent reference to the altimeter, especially")),
                                                   ("T.ter", P39.caja("conduct aerial visual inspection of"), "green")])],
    notas=[("T.pri", "amber", "1 · ANTICÍPALAS", "Aeropuerto nuevo, de noche o con mal tiempo."),
           ("T.sup", "cyan", "ACTUALIZACIÓN", "El A/FD hoy se llama <b>Chart Supplement</b>."),
           ("T.seg", "green", "2 · ALTÍMETRO", "Míralo a menudo, <b>de día y de noche</b>."),
           ("T.ter", "green", "3 · DESDE EL AIRE", "Si puedes, <b>inspecciona el aeropuerto</b> antes.")],
    fuente=F39,
))

# 6) Medidas 4 y 5: VASI/PAPI y VDP
PAPI = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#0b1a2a" />
          <text x="20" y="44" {M} font-size="28" fill="var(--cyan)">PAPI · JUNTO A LA PISTA</text>
          <rect x="60" y="150" width="520" height="70" rx="10" fill="#050d16" stroke="var(--ink-dim)" stroke-width="2" />
          {''.join(f'<circle id="v-l{i}" cx="{150 + 113 * i}" cy="185" r="24" fill="var(--ink)" />' for i in range(4))}
          <text id="v-t1" x="320" y="290" text-anchor="middle" {M} font-size="30" fill="var(--ink)">4 BLANCAS = ALTO</text>
          <text id="v-t2" x="320" y="290" text-anchor="middle" {M} font-size="30" fill="var(--green)">2 BLANCAS + 2 ROJAS = EN SENDA</text>
          <text x="320" y="370" text-anchor="middle" {M} font-size="28" fill="var(--ink-dim)">O SENDA DE PLANEO ELECTRÓNICA</text>
        </svg>"""
VDP = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#0b1a2a" />
          <text x="20" y="44" {M} font-size="28" fill="var(--cyan)">APROXIMACIÓN DE NO PRECISIÓN</text>
          <line x1="20" y1="170" x2="620" y2="170" stroke="var(--cyan)" stroke-width="3" stroke-dasharray="10 8" />
          <text x="24" y="156" {M} font-size="28" fill="var(--cyan)">MDA</text>
          <line x1="0" y1="372" x2="640" y2="372" stroke="var(--earth)" stroke-width="6" />
          <rect x="470" y="366" width="150" height="10" fill="var(--ink)" />
          <path id="v-av" d="M40 150 L80 150 L72 160 L48 160 Z" fill="var(--magenta)" />
          <line id="v-dl" x1="300" y1="170" x2="500" y2="368" stroke="var(--green)" stroke-width="5" stroke-dasharray="290" stroke-dashoffset="290" />
          <g id="v-vdp"><circle cx="300" cy="170" r="12" fill="var(--amber)" />
            <text x="300" y="130" text-anchor="middle" {M} font-size="30" font-weight="700" fill="var(--amber)">VDP</text></g>
          <text id="v-dt" x="40" y="260" {M} font-size="28" fill="var(--green)">DESCIENDE AQUÍ</text>
        </svg>"""
escenas.append(carta(
    "vasi", "v", "PÁGS. 3-9 Y 3-10 · VASI · VDP", "VASI, PAPI, VDP",
    {"ini": "cuarta-0.1", "vas": "vasi-0.1", "pap": "papi-0.1", "ele": "electrónica-0.1", "qui": "quinta-0.1",
     "des": "descenso-0.1", "pre": "precisión-0.1"},
    [Toma("0", P39, PT4, zmax=2.4, marcas=[("T.vas", P39.caja("Use Visual Approach Slope Indicator (VASI) or")),
                                           ("T.pap", P39.caja("Precision Approach Path Indicator (PAPI) systems")),
                                           ("T.ele", P39.caja("for a visual reference or an electronic glideslope,"), "green")]),
     Toma("T.qui-0.5", P310, PT5, zmax=2.4, marcas=[("T.qui", P310.caja("Utilize the visual descent point (VDP) found on many")),
                                                   ("T.qui+1.0", P310.caja("nonprecision instrument approach procedure charts."), "cyan")])],
    notas=[("T.vas", "green", "4 · AYUDAS DE SENDA", "VASI, PAPI o <b>senda electrónica</b> si las hay."),
           ("T.qui", "amber", "5 · VDP", "El <b>punto de descenso visual</b> de las cartas de no precisión.")],
    fuente="FAA-H-8083-15B · págs. 3-9 y 3-10",
    paneles=[("v-papi", PAPI, "T.vas+0.5", "T.qui-0.6"), ("v-vdpp", VDP, "T.des+0.2", None)],
    extra_js=['tl.set("#v-papi", { opacity: 0 }, 0);', 'tl.set(["#v-t2", "#v-dt", "#v-vdp"], { opacity: 0 }, 0);',
              'tl.set("#v-t1", { opacity: 1 }, 0);',
              'tl.to(["#v-l2", "#v-l3"], { fill: "#ff4d4d", duration: 0.3 }, T.ele);',
              'tl.to("#v-t1", { opacity: 0, duration: 0.3 }, T.ele);', 'tl.to("#v-t2", { opacity: 1, duration: 0.3 }, T.ele+0.2);',
              'tl.fromTo("#v-av", { x: 0 }, { x: 240, duration: 1.4, ease: "none", immediateRender: false }, T.des+0.4);',
              'tl.to("#v-vdp", { opacity: 1, duration: 0.3 }, T.des+1.2);',
              'tl.to("#v-dl", { strokeDashoffset: 0, duration: 1.2, ease: "none" }, T.des+1.8);',
              'tl.to("#v-dt", { opacity: 1, duration: 0.3 }, T.des+1.8);'],
))

# 7) Medidas 6 y 7: distracciones y destreza
escenas.append(carta(
    "distraccion", "d", "PÁG. 3-10 · PREVENT", "Distracción",
    {"ini": "sexta-0.1", "rie": "riesgo-0.1", "dis": "distrae-0.1", "sep": "séptima-0.1", "des": "destreza-0.1"},
    [Toma("0", P310, PT67, zmax=2.4, marcas=[("T.rie", P310.caja("approach accident increase when some emergency or"), "red"),
                                             ("T.dis", P310.caja("other activity distracts from usual procedures.")),
                                             ("T.sep", P310.caja("Maintain optimum proficiency in landing procedures."), "green")])],
    notas=[("T.rie", "red", "6 · DISTRACCIONES", "Una emergencia u otra tarea <b>sube el riesgo</b>."),
           ("T.sep", "green", "7 · DESTREZA", "Mantén al máximo <b>tu práctica de aterrizajes</b>.")],
    fuente=F310,
))

# 8) Repaso: cierre del Cap. 3
filas = [("k-1", 14, "var(--magenta)", "LLUVIA · BRUMA → BAJO"), ("k-2", 94, "var(--magenta)", "AIRE CLARO · LUCES → ALTO"),
         ("k-3", 174, "var(--red)", "NIEBLA → EMPINAS"), ("k-4", 254, "var(--green)", "→ CONFÍA EN INSTRUMENTOS")]
escenas.append(contenido(
    "repaso", "k", "FIN DEL CAP. 3", "Recuerda",
    {"ini": "cerramos-0.1", "tre": "tres-0.1", "sen": "sentidos-0.1", "ins": "instrumentos-0.1"},
    [{"kind": "panel", "svg": OSCURO + "".join(
        f'<g id="{i}"><rect x="20" y="{y}" width="600" height="70" rx="10" fill="var(--panel)" stroke="{c}" stroke-width="3" />'
        f'<text x="40" y="{y + 46}" {M} font-size="28" fill="{c}">{t}</text></g>' for i, y, c, t in filas)}],
    [("CAPÍTULO 3 CERRADO", "amber", "Tus sentidos pueden engañarte; <b>tus instrumentos no</b>.", "T.ini")],
    ocultos=["#k-1", "#k-2", "#k-3", "#k-4"],
    steps=[("show", "#k-1", "T.ini"), ("show", "#k-2", "T.tre"), ("show", "#k-3", "T.sen"), ("show", "#k-4", "T.ins")],
))

escenas.append(cierre("48", "Cap. 4 · Factores aerodinámicos",
    f"""        <path d="M60 100 C120 40 300 40 420 80 C330 100 160 112 60 100 Z" fill="var(--panel)" stroke="var(--cyan)" stroke-width="4" />
        <line x1="220" y1="60" x2="220" y2="8" stroke="var(--green)" stroke-width="5" />
        <path d="M208 22 L220 4 L232 22 Z" fill="var(--green)" />
        <text x="244" y="30" {M} font-size="28" fill="var(--green)">SUSTENTACIÓN</text>""", "factores-0.1"))

montar(EP, "47", "Factores humanos", escenas)
print("EP47 escenas:", [e[0] for e in escenas])
