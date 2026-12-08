"""Genera las escenas del EP41 con tools/escena.py, tools/carta.py y tools/instrumentos.py.
Ejecutar desde la raíz: python episodios/EP41-coriolis-espiral/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M, cielo, avion_atras, indicador, altimetro, vario

EP = "episodios/EP41-coriolis-espiral"
PDF = "../curso-vuelo-instrumentos.pdf"
OSCURO = '<rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />'

P36 = Pagina(EP, "pag3-6", PDF, 72)
CORIO = (32, 38, 280, 186)          # Coriolis Illusion (párrafo 1)
CABEZA = (32, 190, 280, 272)        # minimal head movement (párrafo 2)
FIG37 = (36, 425, 524, 712)         # Figure 3-7. Graveyard spiral


def cabeza_arriba(id_, cx, cy, r=56):
    """Cabeza del piloto vista desde arriba, nariz hacia adelante (arriba); #id_ gira sobre (cx, cy)."""
    return (f'<g id="{id_}"><ellipse cx="{cx - r}" cy="{cy}" rx="10" ry="18" fill="#1a2c3e" stroke="var(--ink)" stroke-width="3" />'
            f'<ellipse cx="{cx + r}" cy="{cy}" rx="10" ry="18" fill="#1a2c3e" stroke="var(--ink)" stroke-width="3" />'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#1a2c3e" stroke="var(--ink)" stroke-width="4" />'
            f'<path d="M{cx - 14} {cy - r + 4} L{cx} {cy - r - 22} L{cx + 14} {cy - r + 4} Z" fill="var(--ink)" /></g>')


def flecha_eli(id_, cx, cy, rx, ry, col, ancho=5):
    """Elipse discontinua con punta de flecha (dirección de giro)."""
    return (f'<g id="{id_}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="{ancho}" stroke-dasharray="16 10" />'
            f'<path d="M{cx + rx - 14} {cy - 4} L{cx + rx} {cy + 18} L{cx + rx + 14} {cy - 4} Z" fill="{col}" /></g>')


def dividido(p):
    """Panel 640×420 (regla 4B): arriba avión visto desde atrás; abajo actitud, altímetro y variómetro."""
    return f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#0b1a2a" />
          {cielo(640, 190, f"{p}-cielo")}
          <text x="14" y="32" {M} font-size="28" fill="var(--green)">REAL · DESDE ATRÁS</text>
          {avion_atras(f"{p}-av", 320, 118, s=0.55)}
          <g id="{p}-fan">{avion_atras(f"{p}-fx", 320, 118, col="var(--magenta)", s=0.55, linea=True)}</g>
          <g id="{p}-fant"><rect x="372" y="148" width="258" height="36" rx="6" fill="#0b1a2a" opacity="0.85" />
            <text x="382" y="176" {M} font-size="28" fill="var(--magenta)">LO QUE SIENTES</text></g>
          {indicador(f"{p}", 110, 290, 84)}
          {altimetro(f"{p}-a", 320, 290, 84)}
          {vario(f"{p}-v", 530, 290, 84)}
          <text x="110" y="412" text-anchor="middle" {M} font-size="28" fill="var(--ink-dim)">ACTITUD</text>
          <text x="320" y="412" text-anchor="middle" {M} font-size="28" fill="var(--ink-dim)">ALTÍMETRO</text>
          <text x="530" y="412" text-anchor="middle" {M} font-size="28" fill="var(--ink-dim)">VARIÓM.</text>
        </svg>"""


def alabeo(p, grados, t, dur=1.0, ease="power2.inOut"):
    """Avión y horizonte del indicador en sincronía (alabeo izquierdo = grados negativos)."""
    return [f'tl.to("#{p}-av", {{ rotation: {grados}, svgOrigin: "320 118", duration: {dur}, ease: "{ease}" }}, {t});',
            f'tl.to("#{p}-hz", {{ rotation: {-grados}, svgOrigin: "110 290", duration: {dur}, ease: "{ease}" }}, {t});']


escenas = []

# 0) Gancho: mover la cabeza en un viraje
escenas.append(gancho(
    "41", "Coriolis", "Y la espiral mortal",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          {flecha_eli("g-vir", 200, 180, 150, 46, "var(--cyan)")}
          {cabeza_arriba("g-cab", 200, 180, 44)}
          {flecha_eli("g-otro", 200, 180, 40, 130, "var(--magenta)")}
          {indicador("g", 500, 170, 110)}
          <text x="20" y="44" {M} font-size="28" fill="var(--amber)">¿GIRAS?</text>""",
    "Cap. 3 · Vestibular Illusions · pág. 3-6",
    {"ep": "episodio-0.05", "sub": "coriolis-0.1", "cab": "cabeza-0.1", "pel": "peligroso-0.1"},
    steps=[("raw", 'tl.set("#g-hz", { rotation: 25, svgOrigin: "500 170" }, 0);'),
           ("raw", 'tl.to("#g-cab", { rotation: -70, svgOrigin: "200 180", duration: 0.8, ease: "power2.inOut" }, T.cab);'),
           ("pulse", "#g-otro", "T.pel", "200 180")],
    cap=3,
))

# 1) Ilusión de Coriolis: texto original + cabeza que gira en otro plano
CORI_SVG = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#0b1a2a" />
          <text x="20" y="40" {M} font-size="28" fill="var(--ink-dim)">VISTA DESDE ARRIBA</text>
          {flecha_eli("c-vir", 320, 240, 230, 70, "var(--cyan)")}
          <text x="24" y="356" {M} font-size="28" fill="var(--cyan)">VIRAJE LARGO</text>
          {cabeza_arriba("c-cab", 320, 240)}
          <g id="c-mira"><path d="M250 240 L120 200" stroke="var(--amber)" stroke-width="4" stroke-dasharray="10 8" />
            <rect x="40" y="160" width="90" height="60" rx="8" fill="none" stroke="var(--amber)" stroke-width="4" />
            <text x="24" y="146" {M} font-size="28" fill="var(--amber)">MIRAS</text></g>
          {flecha_eli("c-otro", 320, 240, 56, 160, "var(--magenta)", 6)}
          <g id="c-sie"><rect x="372" y="58" width="256" height="76" rx="8" fill="#0b1a2a" opacity="0.9" />
            <text x="384" y="90" {M} font-size="28" fill="var(--magenta)">SIENTES GIRO</text>
            <text x="384" y="124" {M} font-size="28" fill="var(--magenta)">EN OTRO EJE</text></g>
        </svg>"""
escenas.append(carta(
    "coriolis", "c", "PÁG. 3-6 · CORIOLIS", "Coriolis",
    {"ini": "aparece-0.1", "vir": "viraje-0.1", "mis": "misma-0.1", "mue": "mueves-0.1", "pla": "plano-0.1",
     "mir": "mirar-0.1", "vue": "vuelve-0.1", "eje": "eje-0.1"},
    [Toma("0", P36),
     Toma("T.vir+0.6", P36, CORIO, marcas=[("T.vir+1.2", P36.caja("has been in a turn")), ("T.mis", P36.caja("move at the same")),
                                       ("T.pla", P36.caja("movement of the head in a different"), "magenta"),
                                       ("T.vue", P36.caja("entirely different axis"), "magenta")])],
    notas=[("T.ini", "cyan", "VIRAJE LARGO", "El líquido ya va a la velocidad del canal: <b>no sientes el giro</b>."),
           ("T.mue", "amber", "MUEVES LA CABEZA", "En <b>otro plano</b>: miras otra parte de la cabina."),
           ("T.vue", "magenta", "ILUSIÓN DE CORIOLIS", "Sientes que giras o aceleras <b>en otro eje</b>.")],
    fuente="FAA-H-8083-15B · pág. 3-6",
    paneles=[("c-dib", CORI_SVG, "T.mue-0.3", None)],
    extra_js=['tl.set(["#c-mira", "#c-otro", "#c-sie"], { opacity: 0 }, 0);',
              'tl.to("#c-cab", { rotation: -72, svgOrigin: "320 240", duration: 0.9, ease: "power2.inOut" }, T.mir);',
              'tl.to("#c-mira", { opacity: 1, duration: 0.35 }, T.mir+0.6);',
              'tl.to("#c-otro", { opacity: 1, duration: 0.4 }, T.vue);',
              'tl.fromTo("#c-otro", { rotation: 0 }, { rotation: 8, svgOrigin: "320 240", duration: 0.5, yoyo: true, repeat: 5, ease: "sine.inOut" }, T.vue);',
              'tl.to("#c-sie", { opacity: 1, duration: 0.35 }, T.eje);'],
))

# 2) El peligro: maniobra que no existe y actitud peligrosa
PELIGRO = f"""          {cielo(640, 340, "p-cielo")}
          <text x="20" y="40" {M} font-size="28" fill="var(--green)">REAL</text>
          <text x="340" y="40" {M} font-size="28" fill="var(--magenta)">LO QUE SIENTES</text>
          <line x1="320" y1="0" x2="320" y2="340" stroke="var(--ink)" stroke-width="2" opacity="0.4" />
          {avion_atras("p-av", 160, 190, s=0.55)}
          {avion_atras("p-fx", 480, 190, col="var(--magenta)", s=0.55, linea=True)}
          <g id="p-pel"><rect x="14" y="272" width="292" height="50" rx="8" fill="#0b1a2a" opacity="0.9" />
            <text x="24" y="306" {M} font-size="28" fill="var(--red)">¡ACTITUD PELIGROSA!</text></g>"""
escenas.append(contenido(
    "peligro", "p", "CORIOLIS · EL PELIGRO", "Maniobra falsa",
    {"ini": "cuerpo-0.1", "man": "maniobra-0.1", "rea": "realidad-0.1", "cor": "corregir-0.1", "pel": "peligrosa-0.1"},
    [{"kind": "panel", "svg": PELIGRO}],
    [("TU CUERPO TE ENGAÑA", "magenta", "Sientes una maniobra <b>que el avión no hace</b>.", "T.ini"),
     ("SI LA CORRIGES", "red", "Llevas el avión a una <b>actitud peligrosa</b>.", "T.cor")],
    ocultos=["#p-pel"],
    steps=[("raw", 'tl.set("#p-av", { rotation: -20, svgOrigin: "160 190" }, 0);'),
           ("raw", 'tl.set("#p-fx", { rotation: -20, svgOrigin: "480 190" }, 0);'),
           ("raw", 'tl.to("#p-fx", { rotation: 25, y: -40, svgOrigin: "480 190", duration: 1.6, ease: "sine.inOut", yoyo: true, repeat: 1 }, T.man);'),
           ("raw", 'tl.to("#p-av", { rotation: 40, y: 30, svgOrigin: "160 190", duration: 1.8, ease: "power2.inOut" }, T.cor+0.3);'),
           ("show", "#p-pel", "T.pel")],
))

# 3) Mínimo movimiento de cabeza: texto original
escenas.append(carta(
    "cabeza", "h", "PÁG. 3-6 · LA CABEZA", "Cabeza quieta",
    {"ini": "eso-0.1", "bar": "barrido-0.1", "min": "mínimo-0.1", "cui": "cuidado-0.1", "car": "cartas-0.1", "cae": "cae-0.1",
     "rec": "recógelo-0.1", "ale": "alerta-0.1"},
    [Toma("0", P36),
     Toma("T.min-0.3", P36, CABEZA, marcas=[("T.min", P36.caja("instrument cross-check or scan"), "cyan"),
                                        ("T.min+0.6", P36.caja("minimal head movement", n=1)),
                                        ("T.car", P36.caja("retrieving charts")),
                                        ("T.rec", P36.caja("minimal head movement", n=3)),
                                        ("T.ale", P36.caja("be alert for"), "magenta")])],
    notas=[("T.bar", "cyan", "BARRIDO DE INSTRUMENTOS", "Con el <b>mínimo movimiento de cabeza</b>."),
           ("T.cui", "amber", "CARTAS Y OBJETOS", "Si algo se te cae, recógelo <b>moviendo poco la cabeza</b>."),
           ("T.ale", "magenta", "MANTENTE ALERTA", "A la <b>ilusión de Coriolis</b>.")],
    fuente="FAA-H-8083-15B · pág. 3-6",
))

# 4) Espiral mortal I: viraje largo → no giro → giro contrario → vuelves al viraje
escenas.append(carta(
    "espiral", "e", "PÁG. 3-6 · ESPIRAL MORTAL", "Espiral mortal",
    {"ini": "ahora-0.1", "vir": "viraje-0.1", "gir": "giras-0.1", "niv": "nivelar-0.1", "con": "contrario-0.1",
     "vol": "volver-0.1", "sin": "cuenta-0.1"},
    [Toma("0", P36, FIG37)],
    notas=[("T.ini", "amber", "ESPIRAL MORTAL", "Empieza como otras ilusiones: un <b>viraje largo</b>."),
           ("T.gir", "red", "VIRAJE CONSTANTE", "Sientes que <b>ya no giras</b>."),
           ("T.con", "magenta", "AL NIVELAR", "Sientes un <b>giro contrario</b>."),
           ("T.sin-0.6", "red", "VUELVES AL VIRAJE", "<b>Sin darte cuenta.</b>")],
    fuente="FAA-H-8083-15B · Fig. 3-7",
    paneles=[("e-dib", dividido("e"), None, None)],
    extra_js=['tl.set(["#e-fan", "#e-fant"], { opacity: 0 }, 0);',
              'tl.set("#e-av", { rotation: -25, svgOrigin: "320 118" }, 0);',
              'tl.set("#e-hz", { rotation: 25, svgOrigin: "110 290" }, 0);',
              'tl.set("#e-v-ag", { rotation: -10, svgOrigin: "530 290" }, 0);',
              'tl.fromTo("#e-a-ag", { rotation: 0 }, { rotation: -60, svgOrigin: "320 290", duration: T.fin, ease: "none" }, 0);',
              'tl.set("#e-fx", { rotation: -25, svgOrigin: "320 118" }, 0);',
              'tl.to(["#e-fan", "#e-fant"], { opacity: 1, duration: 0.4 }, T.gir);',
              'tl.to("#e-fx", { rotation: 0, svgOrigin: "320 118", duration: 1.2, ease: "power2.out" }, T.gir);',
              *alabeo("e", 0, "T.niv", 1.0),
              'tl.to("#e-v-ag", { rotation: 0, svgOrigin: "530 290", duration: 1.0 }, T.niv);',
              'tl.to("#e-fx", { rotation: 20, svgOrigin: "320 118", duration: 0.8, ease: "power2.out" }, T.con);',
              *alabeo("e", -25, "T.vol", 2.0, "sine.inOut"),
              'tl.to("#e-v-ag", { rotation: -10, svgOrigin: "530 290", duration: 2.0 }, T.vol);',
              'tl.to("#e-fx", { rotation: 0, svgOrigin: "320 118", duration: 2.0, ease: "sine.inOut" }, T.vol);'],
))

# 5) Espiral mortal II: pierdes altitud, tiras de los mandos → se aprieta (Fig. 3-7)
escenas.append(carta(
    "descenso", "d", "PÁG. 3-6 · ESPIRAL MORTAL", "Tiras y se aprieta",
    {"ini": "tiende-0.1", "baj": "bajando-0.1", "cre": "crees-0.1", "niv": "niveladas-0.1", "tir": "tiras-0.1",
     "apr": "aprieta-0.1", "aum": "aumenta-0.1", "esp": "mortal-0.6", "con": "control-0.1"},
    [Toma("0", P36, FIG37, marcas=[("T.esp+0.4", P36.caja("Graveyard spiral", n=1), "red"),
                                    ("T.esp+1.4", P36.caja("Correct path"), "green")])],
    notas=[("T.ini", "amber", "EN EL VIRAJE", "El avión pierde altitud si no compensas la <b>sustentación</b>."),
           ("T.cre", "magenta", "LO QUE CREES", "Un descenso con las <b>alas niveladas</b>."),
           ("T.tir", "red", "TIRAS DE LOS MANDOS", "<b>Aprietas la espiral</b> y pierdes más altitud."),
           ("T.esp", "red", "ESPIRAL MORTAL", "Puede terminar en la <b>pérdida de control</b>.")],
    fuente="FAA-H-8083-15B · Fig. 3-7",
    paneles=[("d-dib", dividido("d"), None, "T.esp-0.4")],
    extra_js=['tl.set(["#d-fan", "#d-fant"], { opacity: 0 }, 0);',
              'tl.set("#d-av", { rotation: -25, svgOrigin: "320 118" }, 0);',
              'tl.set("#d-hz", { rotation: 25, svgOrigin: "110 290" }, 0);',
              'tl.fromTo("#d-v-ag", { rotation: -10 }, { rotation: -35, svgOrigin: "530 290", duration: 2.0 }, T.ini);',
              'tl.fromTo("#d-a-ag", { rotation: -60 }, { rotation: -200, svgOrigin: "320 290", duration: T.tir, ease: "none" }, 0);',
              'tl.to(["#d-fan", "#d-fant"], { opacity: 1, duration: 0.4 }, T.cre);',
              *alabeo("d", -45, "T.tir+0.3", 2.5, "power1.inOut"),
              'tl.to("#d-v-ag", { rotation: -80, svgOrigin: "530 290", duration: 2.5 }, T.tir+0.3);',
              'tl.fromTo("#d-a-ag", { rotation: -200 }, { rotation: -560, svgOrigin: "320 290", duration: T.esp - T.tir, ease: "power1.in", immediateRender: false }, T.tir);'],
))

# 6) Repaso
escenas.append(contenido(
    "repaso", "k", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "cab": "cabeza-0.1", "alt": "altitud-0.1", "apr": "aprieta-0.1", "con": "confía-0.1"},
    [{"kind": "panel", "svg": f"""          {OSCURO}
          <g id="k-1"><rect x="20" y="20" width="600" height="86" rx="10" fill="var(--panel)" stroke="var(--amber)" stroke-width="3" />
            <text x="40" y="74" {M} font-size="28" fill="var(--amber)">1 · MUEVE POCO LA CABEZA</text></g>
          <g id="k-2"><rect x="20" y="126" width="600" height="86" rx="10" fill="var(--panel)" stroke="var(--red)" stroke-width="3" />
            <text x="40" y="180" {M} font-size="28" fill="var(--red)">2 · TIRAR APRIETA LA ESPIRAL</text></g>
          <g id="k-3"><rect x="20" y="232" width="600" height="86" rx="10" fill="var(--panel)" stroke="var(--green)" stroke-width="3" />
            <text x="40" y="286" {M} font-size="28" fill="var(--green)">3 · CONFÍA EN INSTRUMENTOS</text></g>"""}],
    [("EN LAS NUBES", "amber", "Tu oído se engaña: <b>los instrumentos mandan</b>.", "T.ini")],
    ocultos=["#k-1", "#k-2", "#k-3"],
    steps=[("show", "#k-1", "T.cab"), ("show", "#k-2", "T.apr-0.4"), ("show", "#k-3", "T.con")],
))

escenas.append(cierre("42", "Somatográvica, inversión y ascensor",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--cyan)" stroke-width="4" />
        <path d="M60 90 L170 90" stroke="var(--cyan)" stroke-width="6" /><path d="M168 78 L192 90 L168 102 Z" fill="var(--cyan)" />
        <path d="M60 90 L180 40" stroke="var(--magenta)" stroke-width="4" stroke-dasharray="10 7" />
        <text x="230" y="82" {M} font-size="28" fill="var(--cyan)">LOS OTOLITOS ENGAÑAN</text>""", "somatográvica-0.1"))

montar(EP, "41", "Factores humanos", escenas)
print("EP41 escenas:", [e[0] for e in escenas])
