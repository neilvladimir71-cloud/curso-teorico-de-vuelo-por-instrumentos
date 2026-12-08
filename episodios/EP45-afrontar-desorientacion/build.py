"""Genera las escenas del EP45 con tools/escena.py, tools/carta.py y tools/instrumentos.py.
Ejecutar desde la raíz: python episodios/EP45-afrontar-desorientacion/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M, indicador, altimetro, vario, piloto

EP = "episodios/EP45-afrontar-desorientacion"
PDF = "../curso-vuelo-instrumentos.pdf"
OSCURO = '<rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />'
F38 = "FAA-H-8083-15B · pág. 3-8"
F39 = "FAA-H-8083-15B · pág. 3-9"

P38 = Pagina(EP, "pag3-8", PDF, 74)
P39 = Pagina(EP, "pag3-9", PDF, 75)
PT1 = (281, 288, 528, 420)
PT2 = (281, 418, 528, 450)
PT3 = (281, 447, 528, 516)
PT4 = (281, 514, 528, 584)
PT56 = (281, 581, 528, 643)
PT7 = (281, 640, 528, 698)
PT7B = (68, 38, 316, 72)
PT8 = (68, 68, 316, 112)
NORMAL = (68, 118, 316, 226)


def svg(cuerpo):
    return f'<svg viewBox="0 0 640 420" width="640" height="420"><rect x="0" y="0" width="640" height="420" fill="#0b1a2a" />{cuerpo}</svg>'


escenas = []

# 0) Gancho: sentidos (magenta) frente a instrumentos (verde)
escenas.append(gancho(
    "45", "Afrontar", "La desorientación espacial",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          <g id="g-sen"><text x="30" y="80" {M} font-size="28" fill="var(--magenta)">¿SUBES?</text>
            <text x="30" y="150" {M} font-size="28" fill="var(--magenta)">¿GIRAS?</text>
            <text x="30" y="220" {M} font-size="28" fill="var(--magenta)">¿CAES?</text></g>
          {indicador("g", 430, 170, 120)}
          <text x="350" y="330" {M} font-size="28" fill="var(--green)">LA VERDAD</text>""",
    "Cap. 3 · Coping with Spatial Disorientation · págs. 3-8 y 3-9",
    {"ep": "episodio-0.05", "sub": "afrontar-0.1", "tra": "trampa-0.1"},
    steps=[("pulse", "#g-sen", "T.tra", "100 150")],
    cap=3,
))

# 1) Punto 1: entender + silla de Bárany
barany = svg(f"""
          <ellipse cx="320" cy="330" rx="180" ry="34" fill="none" stroke="var(--cyan)" stroke-width="3" opacity="0.5" />
          <line x1="320" y1="330" x2="320" y2="390" stroke="var(--ink-dim)" stroke-width="10" />
          <rect x="230" y="386" width="180" height="16" rx="6" fill="var(--ink-dim)" />
          <g id="b-silla"><rect x="250" y="300" width="140" height="30" rx="8" fill="var(--panel)" stroke="var(--ink)" stroke-width="3" />
            <rect x="370" y="160" width="20" height="150" rx="6" fill="var(--panel)" stroke="var(--ink)" stroke-width="3" />
            {piloto("b-pil", 320, 300)}</g>
          <g id="b-fl"><path d="M150 330 A170 34 0 0 0 490 330" fill="none" stroke="var(--magenta)" stroke-width="5" />
            <path d="M478 318 L500 332 L476 344 Z" fill="var(--magenta)" /></g>
          <text x="14" y="40" {M} font-size="28" fill="var(--cyan)">SILLA DE BÁRANY</text>
          <text x="14" y="80" {M} font-size="28" fill="var(--ink-dim)">EN TIERRA, SEGURO</text>""")
escenas.append(carta(
    "entender", "e", "PÁG. 3-8 · COPING", "Entender",
    {"ini": "ocho-0.1", "ent": "entender-0.1", "ale": "alerta-0.1", "tie": "tierra-0.1", "bar": "Bárany-0.1", "vir": "virtual-0.1"},
    [Toma("0", P38, PT1, marcas=[("T.ini", P38.caja("Coping with Spatial Disorientation")),
                                 ("T.ent", P38.caja("Understand the causes")), ("T.ale", P38.caja("constantly alert")),
                                 ("T.bar", P38.caja("Barany chair"), "cyan"), ("T.vir", P38.caja("Virtual Reality"), "cyan")])],
    notas=[("T.ini", "amber", "8 MEDIDAS · 1 · ENTIENDE", "Conoce las causas y <b>mantente alerta</b>."),
           ("T.tie", "cyan", "VÍVELAS EN TIERRA", "Silla de Bárany o <b>simulador de realidad virtual</b>.")],
    fuente=F38,
    paneles=[("e-dib", barany, "T.bar-0.3", None)],
    extra_js=['tl.fromTo("#b-pil", { scaleX: 1 }, { scaleX: -1, svgOrigin: "320 300", duration: 0.6, yoyo: true, repeat: 7, ease: "sine.inOut", immediateRender: false }, T.bar);',
              'tl.fromTo("#b-fl", { opacity: 0.3 }, { opacity: 1, duration: 0.6, yoyo: true, repeat: 7, immediateRender: false }, T.bar);'],
))

# 2) Puntos 2 y 3: meteorología y visibilidad marginal
mar = svg(f"""
          <defs><linearGradient id="c-mar" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stop-color="var(--ground)" /><stop offset="1" stop-color="var(--sky-top)" /></linearGradient></defs>
          <rect x="0" y="0" width="640" height="420" fill="url(#c-mar)" />
          {''.join(f'<path d="M{x} {y} q20 -8 40 0" fill="none" stroke="var(--class-a)" stroke-width="3" opacity="0.5" />' for x, y in [(60, 300), (200, 340), (380, 310), (500, 360), (120, 380), (300, 390)])}
          <text x="14" y="40" {M} font-size="28" fill="var(--ink-dim)">AGUA DE NOCHE</text>
          <text x="180" y="200" {M} font-size="28" fill="var(--red)">¿HORIZONTE?</text>
          <rect x="360" y="16" width="266" height="44" rx="8" fill="var(--panel)" stroke="var(--amber)" stroke-width="3" />
          <text x="376" y="48" {M} font-size="28" fill="var(--amber)">VIS &lt; 3 SM</text>""")
escenas.append(carta(
    "clima", "c", "PÁG. 3-8 · PUNTOS 2 Y 3", "Antes de volar",
    {"seg": "segunda-0.1", "inf": "informe-0.1", "ter": "tercera-0.1", "mar": "marginal-0.1", "tre": "tres-0.1",
     "hor": "horizonte-0.1", "agu": "agua-0.1", "ent": "entrénate-0.1"},
    [Toma("0", P38, PT2, marcas=[("T.inf", P38.caja("preflight weather"))]),
     Toma("T.ter-0.6", P38, PT3, marcas=[("T.mar", P38.caja("marginal visibility")), ("T.tre", P38.caja("less than 3 miles"), "red"),
                                         ("T.agu", P38.caja("open water")), ("T.ent", P38.caja("obtain training"), "green")])],
    notas=[("T.seg", "amber", "2 · METEOROLOGÍA", "Obtén y entiende <b>siempre</b> el informe antes del vuelo."),
           ("T.ter", "red", "3 · VISIBILIDAD MARGINAL", "Menos de <b>3 millas</b> o sin horizonte: <b>entrénate por instrumentos</b>.")],
    fuente=F38,
    paneles=[("c-dib", mar, "T.agu-0.2", None)],
))

# 3) Punto 4: mal tiempo, atardecer y noche
escenas.append(carta(
    "noche", "n", "PÁG. 3-8 · PUNTO 4", "Mal tiempo y noche",
    {"cua": "cuarta-0.1", "mal": "mal-0.1", "ate": "atardecer-0.1", "dom": "dominas-0.1", "noc": "noche-0.1", "vig": "vigencia-0.1"},
    [Toma("0", P38, PT4, marcas=[("T.mal", P38.caja("adverse weather")), ("T.ate", P38.caja("dusk or darkness")),
                                 ("T.dom", P38.caja("unless proficient"), "red"), ("T.vig", P38.caja("night-flight currency"), "green")])],
    notas=[("T.cua", "red", "4 · NO SIGAS", "Hacia mal tiempo u oscuridad <b>sin dominar instrumentos</b>."),
           ("T.noc", "green", "SI VUELAS DE NOCHE", "Mantén tu <b>vigencia y práctica nocturna</b>.")],
    fuente=F38,
))

# 4) Puntos 5 y 6: referencias fijas y cabeza quieta
cab = svg(f"""
          {piloto("r-pil", 320, 380)}
          <g id="r-no"><rect x="180" y="40" width="280" height="50" rx="8" fill="var(--panel)" stroke="var(--red)" stroke-width="3" />
            <text x="320" y="76" text-anchor="middle" {M} font-size="28" fill="var(--red)">¡SIN BRUSQUEDAD!</text></g>
          <text x="20" y="160" {M} font-size="28" fill="var(--ink-dim)">DESPEGUE</text>
          <text x="470" y="160" {M} font-size="28" fill="var(--ink-dim)">VIRAJES</text>
          <text x="200" y="130" {M} font-size="28" fill="var(--ink-dim)">APROXIMACIÓN</text>""")
escenas.append(carta(
    "referencias", "r", "PÁG. 3-8 · PUNTOS 5 Y 6", "Fijas y sin sacudir",
    {"qui": "quinta-0.1", "fij": "fijos-0.1", "sex": "sexta-0.1", "cab": "cabeza-0.1", "des": "despegue-0.1"},
    [Toma("0", P38, PT56, marcas=[("T.qui", P38.caja("outside visual references")), ("T.fij", P38.caja("reliable, fixed points"), "green"),
                                  ("T.sex", P38.caja("Avoid sudden head movement"), "red")])],
    notas=[("T.qui", "green", "5 · REFERENCIAS", "Solo <b>puntos fijos y confiables</b> en la superficie."),
           ("T.sex", "red", "6 · CABEZA", "Sin movimientos bruscos en <b>despegue, virajes y aproximaciones</b>.")],
    fuente=F38,
    paneles=[("r-dib", cab, "T.cab-0.2", None)],
    extra_js=['tl.set("#r-no", { opacity: 0 }, 0);',
              'tl.to("#r-pil", { rotation: 28, svgOrigin: "320 380", duration: 0.25 }, T.cab);',
              'tl.to("#r-pil", { rotation: -28, svgOrigin: "320 380", duration: 0.3 }, T.cab+0.25);',
              'tl.to("#r-pil", { rotation: 0, svgOrigin: "320 380", duration: 0.6, ease: "power2.out" }, T.cab+0.55);',
              'tl.to("#r-no", { opacity: 1, duration: 0.3 }, T.cab+0.3);'],
))

# 5) Punto 7: prepara tu cuerpo
escenas.append(carta(
    "cuerpo", "p", "PÁGS. 3-8 Y 3-9 · PUNTO 7", "Prepara tu cuerpo",
    {"sep": "séptima-0.1", "des": "descansa-0.1", "ojo": "ojos-0.1", "enf": "enfermedad-0.1", "alc": "alcohol-0.1",
     "hip": "hipoxia-0.1", "vul": "vulnerable-0.1"},
    [Toma("0", P38, PT7, marcas=[("T.sep", P38.caja("physically tuned")), ("T.des", P38.caja("proper rest")),
                                 ("T.ojo", P38.caja("night adaptation")), ("T.enf", P38.caja("illness, medication, alcohol"), "red")]),
     Toma("T.hip-0.6", P39, PT7B, marcas=[("T.hip", P39.caja("mild hypoxia"), "red"), ("T.vul", P39.caja("increase susceptibility"), "red")])],
    notas=[("T.sep", "amber", "7 · PREPARA TU CUERPO", "Descanso, buena dieta y <b>adaptación nocturna</b>."),
           ("T.enf", "red", "MÁS VULNERABLE", "Enfermedad, medicamentos, alcohol, fatiga, sueño, <b>hipoxia</b>.")],
    fuente="FAA-H-8083-15B · págs. 3-8 y 3-9",
))

# 6) Punto 8: la clave
ins = svg(f"""
          <g id="k8-sen"><text x="20" y="44" {M} font-size="28" fill="var(--magenta)">TU CUERPO: ¡GIRAS!</text>
            <line x1="14" y1="34" x2="340" y2="34" stroke="var(--red)" stroke-width="5" /></g>
          <text id="k8-ok" x="20" y="100" {M} font-size="28" fill="var(--green)">INSTRUMENTOS: NIVELADO</text>
          {indicador("k8", 110, 280, 90)}
          {altimetro("k8a", 320, 280, 90)}
          {vario("k8v", 530, 280, 90)}
          <rect id="k8-mar" x="10" y="176" width="620" height="210" rx="14" fill="none" stroke="var(--green)" stroke-width="5" />""")
escenas.append(carta(
    "clave", "k", "PÁG. 3-9 · PUNTO 8", "La clave",
    {"oct": "octava-0.1", "imp": "importante-0.1", "dom": "domina-0.1", "con": "confía-0.1", "sen": "sentidos-0.1"},
    [Toma("0", P39, PT8, marcas=[("T.imp", P39.caja("Most importantly"), "green"), ("T.con", P39.caja("Trust the"), "green"),
                                 ("T.sen", P39.caja("disregard your sensory perceptions"), "red")])],
    notas=[("T.oct", "green", "8 · LA MÁS IMPORTANTE", "Domina los instrumentos y <b>confía en ellos</b>.")],
    fuente=F39,
    paneles=[("k-dib", ins, "T.con-0.2", None)],
    extra_js=['tl.set(["#k8-sen", "#k8-ok", "#k8-mar"], { opacity: 0 }, 0);',
              'tl.to("#k8-sen", { opacity: 1, duration: 0.3 }, T.sen-0.3);',
              'tl.to(["#k8-ok", "#k8-mar"], { opacity: 1, duration: 0.4 }, T.sen+0.6);'],
))

# 7) Párrafo final: sensaciones normales
escenas.append(carta(
    "normal", "o", "PÁG. 3-9 · ENTRENAMIENTO", "Es normal",
    {"ini": "sensaciones-0.1", "nor": "normales-0.1", "evi": "evitar-0.1", "ent": "entrenamiento-0.1", "ign": "ignorarlas-0.1",
     "dom": "dominas-0.1", "afe": "afectan-0.1"},
    [Toma("0", P39, NORMAL, marcas=[("T.nor", P39.caja("normal perceptions")), ("T.evi", P39.caja("cannot be completely")),
                                    ("T.ent", P39.caja("training and awareness"), "cyan"), ("T.ign", P39.caja("absolute reliance"), "green"),
                                    ("T.afe", P39.caja("less susceptible"), "green")])],
    notas=[("T.ini", "amber", "LE PASA A CUALQUIER PILOTO", "No se pueden <b>evitar del todo</b>."),
           ("T.ent", "green", "ENTRENAMIENTO Y ATENCIÓN", "Más dominio de instrumentos, <b>menos efecto</b>.")],
    fuente=F39,
))

# 8) Repaso
filas = [("k-1", 14, "var(--cyan)", "ENTIENDE LAS ILUSIONES"), ("k-2", 94, "var(--amber)", "PREPÁRATE: CLIMA Y CUERPO"),
         ("k-3", 174, "var(--magenta)", "SENTIDOS: NO LES CREAS"), ("k-4", 254, "var(--green)", "→ MIRA TUS INSTRUMENTOS")]
escenas.append(contenido(
    "repaso", "q", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "ent": "entiende-0.1", "pre": "prepárate-0.1", "dud": "duda-0.1", "ins": "instrumentos-0.1"},
    [{"kind": "panel", "svg": OSCURO + "".join(
        f'<g id="{i}"><rect x="20" y="{y}" width="600" height="70" rx="10" fill="var(--panel)" stroke="{c}" stroke-width="3" />'
        f'<text x="40" y="{y + 46}" {M} font-size="28" fill="{c}">{t}</text></g>' for i, y, c, t in filas)}],
    [("8 MEDIDAS", "amber", "La más importante: <b>confía en los instrumentos</b>.", "T.ini")],
    ocultos=["#k-1", "#k-2", "#k-3", "#k-4"],
    steps=[("show", "#k-1", "T.ent"), ("show", "#k-2", "T.pre"), ("show", "#k-3", "T.dud"), ("show", "#k-4", "T.ins")],
))

escenas.append(cierre("46", "Ilusiones ópticas",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="#050d16" stroke="var(--violet)" stroke-width="4" />
        <path d="M60 120 L140 30 L180 30 L260 120 Z" fill="none" stroke="var(--ink)" stroke-width="4" />
        <line x1="160" y1="40" x2="160" y2="110" stroke="var(--ink)" stroke-width="3" stroke-dasharray="10 8" />
        <text x="300" y="82" {M} font-size="28" fill="var(--violet)">AL ATERRIZAR</text>""", "ilusiones-0.1"))

montar(EP, "45", "Factores humanos", escenas)
print("EP45 escenas:", [e[0] for e in escenas])
