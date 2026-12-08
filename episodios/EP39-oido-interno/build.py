"""Genera las escenas del EP39 con tools/escena.py y tools/carta.py.
Ejecutar desde la raíz: python episodios/EP39-oido-interno/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP39-oido-interno"
PDF = "../curso-vuelo-instrumentos.pdf"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'

P34 = Pagina(EP, "pag3-4", PDF, 70)
P35 = Pagina(EP, "pag3-5", PDF, 71)

# Regiones en puntos PDF
FIG33 = (37, 265, 522, 510)
OIDO = (290, 268, 522, 420)          # oído interno con canales, utrículo, sáculo
CANAL = (45, 372, 325, 508)          # corte del canal: endolinfa, cúpula, vellosidades, nervio
OTO = (330, 392, 500, 508)           # órgano otolito
FIG34 = (37, 533, 522, 700)
AVION = (37, 536, 300, 700)          # avión con los 3 ejes de la Fig. 3-4
FIG35 = (70, 40, 558, 178)
P_NO, P_INI, P_CTE, P_FIN = (82, 40, 182, 165), (182, 40, 300, 165), (298, 40, 410, 165), (400, 40, 540, 175)
FIG36 = (321, 203, 558, 461)
CABEZA, ACELERA = (321, 278, 558, 372), (321, 368, 558, 461)
PARRAFO_15 = (34, 217, 277, 258)


def cabeza(extra=""):
    """Perfil de cabeza mirando a la derecha, ojos cerrados y oído interno marcado."""
    return (f'<path d="M210 300 L210 240 Q150 220 160 150 Q170 60 270 55 Q360 55 375 135 L395 175 L372 182 '
            f'Q380 225 345 232 L330 300 Z" fill="#1a2c3e" stroke="var(--ink)" stroke-width="4" />'
            f'<path d="M335 125 Q350 120 362 126" fill="none" stroke="var(--ink)" stroke-width="5" />'
            f'<g id="g-oi"><path d="M250 150 q-22 -30 4 -44 q30 -12 34 20 q0 30 -28 26" fill="none" stroke="var(--magenta)" stroke-width="6" />'
            f'<circle cx="262" cy="160" r="10" fill="var(--magenta)" /></g>{extra}')


escenas = []

# 0) Gancho: ojos cerrados y aun así sientes el giro
escenas.append(gancho(
    "39", "El oído interno", "Canales y otolitos",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          {cabeza()}
          <g id="g-gir"><path d="M440 90 A150 60 0 1 1 110 120" fill="none" stroke="var(--cyan)" stroke-width="5" stroke-dasharray="14 8" />
            <path d="M110 120 l4 -26 l18 20 Z" fill="var(--cyan)" /></g>
          <text x="430" y="300" {M} font-size="28" fill="var(--amber)">¿GIRAS?</text>""",
    "Cap. 3 · Sensory Systems · Ears · págs. 3-4 y 3-5",
    {"ep": "episodio-0.05", "sub": "oído@2-0.1", "res": "respuesta-0.1"},
    steps=[("pulse", "#g-oi", "T.res", "262 140")],
    cap=3,
))

# 1) Dos partes: Fig. 3-3 original
escenas.append(carta(
    "partes", "p", "FIG. 3-3 · EARS", "Dos partes",
    {"ini": "tiene-0.1", "can": "canales-0.1", "ang": "angular-0.1", "oto": "otolitos-0.1", "lin": "lineal-0.1",
     "gra": "gravedad-0.1"},
    [Toma("0", P34),
     Toma("T.can", P34, OIDO, marcas=[("T.can", P34.caja("Semicircular canals", clip=(270, 265, 522, 290)), "cyan")]),
     Toma("T.oto", P34, OTO, marcas=[("T.oto", P34.caja("Otolith organ"), "green")])],
    notas=[("T.ini", "amber", "EL OÍDO INTERNO", "Dos partes que te <b>orientan</b>."),
           ("T.can", "cyan", "CANALES SEMICIRCULARES", "Aceleración <b>angular</b>: los giros."),
           ("T.oto", "green", "ÓRGANOS OTOLITOS", "Aceleración <b>lineal</b> y <b>gravedad</b>.")],
    fuente="FAA-H-8083-15B · Fig. 3-3",
))

# 2) Tres tubos, uno por eje (Fig. 3-4) y el canal por dentro (Fig. 3-3)
escenas.append(carta(
    "canales", "c", "FIG. 3-4 · 3 EJES", "Tres tubos",
    {"ini": "tres-0.1", "alb": "alabeo-0.1", "cab": "cabeceo-0.1", "gui": "guiñada-0.1", "end": "endolinfa-0.1",
     "cup": "cúpula-0.1", "pel": "vellosidades@1-0.1", "ner": "nervio-0.1", "mue": "mueven-0.1"},
    [Toma("0", P34, AVION, marcas=[("T.alb", P34.caja("ROLL", clip=FIG34)), ("T.cab", P34.caja("PITCH", clip=FIG34)),
                                    ("T.gui", P34.caja("YAW", clip=FIG34))]),
     Toma("T.end-0.3", P34, CANAL, marcas=[("T.end", P34.caja("Endolymph fluid")),
                                           ("T.cup", P34.caja("Cupola", clip=CANAL)),
                                           ("T.pel", P34.caja("Hair cells", clip=CANAL)),
                                           ("T.ner", P34.caja("Vestibular nerve", clip=CANAL)),
                                           ("T.mue", P34.caja("Filaments of hair cells"), "green")])],
    notas=[("T.ini", "cyan", "3 TUBOS EN ÁNGULO RECTO", "<b>Alabeo</b> · <b>cabeceo</b> · <b>guiñada</b>."),
           ("T.end", "amber", "DENTRO DEL TUBO", "Endolinfa, <b>cúpula</b> y vellosidades sensoriales sobre el nervio vestibular."),
           ("T.mue", "green", "SENSACIÓN DE MOVIMIENTO", "La dan los <b>vellos que se doblan</b> en el líquido.")],
    fuente="FAA-H-8083-15B · Fig. 3-3 y 3-4",
))

# 3) El viraje: Fig. 3-5 viñeta por viñeta + 15–20 s (texto de la pág. 3-4)
escenas.append(carta(
    "viraje", "v", "FIG. 3-5 · VIRAJE", "En un viraje",
    {"ini": "mira-0.1", "rec": "recto-0.1", "ent": "entrar-0.1", "atr": "atrás-0.1", "cor": "correctamente-0.1",
     "fri": "fricción-0.1", "qui": "quince-0.1", "con": "constante-0.1", "cre": "cree-0.1"},
    [Toma("0", P35, FIG35),
     Toma("T.rec", P35, P_NO, marcas=[("T.rec", P35.caja("No turning"), "red")]),
     Toma("T.ent", P35, P_INI, directo=True, marcas=[("T.atr", P35.caja("Start of turn"), "green")]),
     Toma("T.fri", P34, PARRAFO_15, marcas=[("T.qui", P34.caja("15–20 seconds"))]),
     Toma("T.con", P35, P_CTE, marcas=[("T.cre", P35.caja("Constant rate turn"))])],
    notas=[("T.rec", "red", "RECTO Y NIVELADO", "Vellos derechos: <b>no sientes giro</b>."),
           ("T.ent", "green", "INICIO DEL VIRAJE", "El líquido se queda atrás: <b>sientes el giro</b>."),
           ("T.fri", "amber", "FRICCIÓN", "El líquido tarda <b>15–20 s</b> en alcanzar al tubo."),
           ("T.con", "red", "VIRAJE CONSTANTE", "Vellos derechos otra vez: <b>sensación falsa de «no giro»</b>.")],
    fuente="FAA-H-8083-15B · Fig. 3-5 · pág. 3-4",
))

# 4) La salida del viraje: giro contrario y riesgo de volver a entrar
VUELTA = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#0b1a2a" />
          <text x="24" y="44" {M} font-size="28" fill="var(--ink-dim)">VISTA DESDE ARRIBA</text>
          <path d="M80 330 Q80 150 260 150 L400 150" fill="none" stroke="var(--green)" stroke-width="6" />
          <text x="300" y="130" {M} font-size="28" fill="var(--green)">VAS RECTO</text>
          <path id="s-sen" d="M400 150 Q520 150 540 60" fill="none" stroke="var(--magenta)" stroke-width="5" stroke-dasharray="12 8" />
          <text x="430" y="44" {M} font-size="28" fill="var(--magenta)">SIENTES</text>
          <g id="s-ree"><path d="M400 150 Q560 150 560 270 Q560 380 420 370 Q300 360 320 260" fill="none" stroke="var(--red)" stroke-width="6" />
            <text x="40" y="400" {M} font-size="28" fill="var(--red)">CORRIGES → REENTRAS</text></g>
          <path d="M392 138 l24 12 l-24 12 Z" fill="var(--ink)" />
        </svg>"""
escenas.append(carta(
    "salida", "s", "FIG. 3-5 · SALIDA", "Al salir",
    {"ini": "volver-0.1", "otr": "otro-0.1", "con": "contrario-0.1", "cor": "corregir-0.1", "per": "perder-0.1"},
    [Toma("0", P35, P_FIN, marcas=[("T.otr", P35.caja("Turn stopped"), "cyan")])],
    notas=[("T.ini", "cyan", "FIN DEL VIRAJE", "El líquido se mueve <b>hacia el otro lado</b>."),
           ("T.con", "magenta", "SENSACIÓN FALSA", "Sientes un <b>giro contrario</b> aunque vas recto."),
           ("T.cor", "red", "NO LA CORRIJAS", "Volverías al viraje y podrías <b>perder el control</b>.")],
    fuente="FAA-H-8083-15B · Fig. 3-5",
    paneles=[("s-vue", VUELTA, "T.cor-0.2", None)],
    extra_js=['tl.set("#s-vue", { opacity: 0 }, 0);', 'tl.set("#s-ree", { opacity: 0 }, 0);',
              'tl.to("#s-ree", { opacity: 1, duration: 0.4 }, T.cor+0.6);'],
))

# 5) Otolitos: Fig. 3-3 (órgano) y Fig. 3-6 (aceleración lineal) + despegue
DESPEGUE = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="300" fill="var(--sky-top)" />
          <rect x="0" y="300" width="640" height="120" fill="var(--earth)" />
          <rect x="0" y="296" width="640" height="10" fill="#3b4652" />
          <path d="M60 296 L560 150" stroke="var(--green)" stroke-width="6" />
          <text x="380" y="250" {M} font-size="28" fill="var(--green)">REAL</text>
          <path id="o-fal" d="M60 296 L470 40" stroke="var(--magenta)" stroke-width="5" stroke-dasharray="12 8" />
          <text x="200" y="90" {M} font-size="28" fill="var(--magenta)">LO QUE SIENTES</text>
          <g transform="translate(300 226) rotate(-16)"><path d="M-40 0 L30 0 L44 -6 L30 -10 L-30 -10 L-44 -28 L-50 -28 L-46 -8 Z" fill="var(--ink)" /></g>
          <g id="o-nar"><path d="M330 330 L330 390" stroke="var(--red)" stroke-width="6" /><path d="M316 380 L330 404 L344 380 Z" fill="var(--red)" />
            <text x="360" y="380" {M} font-size="28" fill="var(--red)">BAJAR NARIZ</text></g>
        </svg>"""
escenas.append(carta(
    "otolitos", "o", "FIG. 3-6 · OTOLITOS", "Los otolitos",
    {"ini": "otolitos-0.1", "mem": "membrana-0.1", "cri": "cristales@1-0.1", "pel": "vellosidades-0.1", "inc": "inclinas-0.1",
     "ver": "vertical-0.1", "ace": "acelerar@1-0.1", "ade": "adelante-0.1", "atr": "atrás-0.1", "des": "despegue-0.1",
     "emp": "empinado-0.1", "nar": "nariz-0.1"},
    [Toma("0", P34, OTO, marcas=[("T.mem", P34.caja("Otolith organ")), ("T.pel", P34.caja("Sensory hairs"))]),
     Toma("T.inc", P35, FIG36, marcas=[("T.inc", P35.caja("Normal", clip=FIG36), "cyan")]),
     Toma("T.ade", P35, ACELERA, marcas=[("T.ade", P35.caja("Accelerating"))]),
     Toma("T.atr", P35, CABEZA, directo=True, marcas=[("T.atr", P35.caja("Head tilted back"), "magenta")])],
    notas=[("T.ini", "green", "EN LUGAR DE LÍQUIDO", "Membrana con <b>cristales como de tiza</b> sobre las vellosidades."),
           ("T.inc", "cyan", "INCLINAS LA CABEZA", "Los cristales pesan: el cerebro ubica <b>la nueva vertical</b>."),
           ("T.ade", "magenta", "ACELERAS", "Sientes la <b>cabeza hacia atrás</b>."),
           ("T.des", "red", "EN EL DESPEGUE", "Crees que <b>subes muy empinado</b> y tiendes a bajar la nariz.")],
    fuente="FAA-H-8083-15B · Fig. 3-3 y 3-6",
    paneles=[("o-dsp", DESPEGUE, "T.des-0.2", None)],
    extra_js=['tl.set("#o-dsp", { opacity: 0 }, 0);', 'tl.set("#o-nar", { opacity: 0 }, 0);',
              'tl.to("#o-nar", { opacity: 1, duration: 0.35 }, T.nar);'],
))

# 6) Repaso
escenas.append(contenido(
    "repaso", "k", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "der": "derecho-0.1", "rev": "revés-0.1", "nub": "nubes-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
          <g id="k-1"><rect x="20" y="20" width="600" height="86" rx="10" fill="var(--panel)" stroke="var(--red)" stroke-width="3" />
            <text x="40" y="74" {M} font-size="28" fill="var(--red)">VIRAJE LARGO → «VOY DERECHO»</text></g>
          <g id="k-2"><rect x="20" y="126" width="600" height="86" rx="10" fill="var(--panel)" stroke="var(--magenta)" stroke-width="3" />
            <text x="40" y="180" {M} font-size="28" fill="var(--magenta)">AL SALIR → «GIRO AL REVÉS»</text></g>
          <g id="k-3"><rect x="20" y="232" width="600" height="86" rx="10" fill="var(--panel)" stroke="var(--green)" stroke-width="3" />
            <text x="40" y="286" {M} font-size="28" fill="var(--green)">EN NUBES → INSTRUMENTOS</text></g>"""}],
    [("TU OÍDO SE ENGAÑA", "amber", "En las nubes, <b>los instrumentos mandan</b>.", "T.ini")],
    ocultos=["#k-1", "#k-2", "#k-3"],
    steps=[("show", "#k-1", "T.der-0.6"), ("show", "#k-2", "T.rev-0.6"), ("show", "#k-3", "T.nub")],
))

escenas.append(cierre("40", "Nervios y la ilusión de inclinación",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--amber)" stroke-width="4" />
        <g transform="translate(110 72) rotate(-18)"><path d="M-60 0 L60 0 M0 0 L0 -22" stroke="var(--amber)" stroke-width="6" /></g>
        <text x="220" y="82" {M} font-size="28" fill="var(--amber)">LAS INCLINACIONES</text>""", "nervios-0.1"))

montar(EP, "39", "Factores humanos", escenas)
print("EP39 escenas:", [e[0] for e in escenas])
