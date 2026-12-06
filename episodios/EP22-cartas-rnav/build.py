"""Genera las escenas del EP22 con tools/escena.py y tools/carta.py. Ejecutar desde la raíz: python episodios/EP22-cartas-rnav/build.py"""
import sys
sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP22-cartas-rnav"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'

escenas = []

# 0) Gancho: miniatura de la caja de mínimos
escenas.append(gancho(
    "22", "Cartas RNAV", "LPV · LNAV/VNAV · LNAV",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#ffffff" />
          <rect x="14" y="14" width="612" height="312" fill="none" stroke="var(--chart-ink)" stroke-width="3" />
          <line x1="14" y1="90" x2="626" y2="90" stroke="var(--chart-ink)" stroke-width="2" />
          <line x1="14" y1="166" x2="626" y2="166" stroke="var(--chart-ink)" stroke-width="2" />
          <line x1="14" y1="242" x2="626" y2="242" stroke="var(--chart-ink)" stroke-width="2" />
          <line x1="250" y1="14" x2="250" y2="326" stroke="var(--chart-ink)" stroke-width="2" />
          <g id="g-l1"><text x="30" y="64" {M} font-size="30" fill="var(--chart-ink)">LPV  DA</text>
            <text x="270" y="64" {M} font-size="30" fill="var(--chart-ink)">2364-½  200</text></g>
          <text x="30" y="140" {M} font-size="30" fill="var(--chart-ink)">LNAV/VNAV DA</text>
          <text x="270" y="140" {M} font-size="30" fill="var(--chart-ink)">2960-1¾  796</text>
          <text x="30" y="216" {M} font-size="30" fill="var(--chart-ink)">LNAV MDA</text>
          <text x="270" y="216" {M} font-size="30" fill="var(--chart-ink)">2880-½   716</text>
          <text x="30" y="292" {M} font-size="30" fill="var(--chart-ink)">CIRCLING</text>
          <text x="270" y="292" {M} font-size="30" fill="var(--chart-ink)">2880-1   716</text>
          <rect id="g-hl" x="20" y="22" width="600" height="62" fill="none" stroke="var(--amber)" stroke-width="5" />""",
    "Cap. 1 · RNAV Instrument Approach Charts · pág. 1-30 a 1-32",
    {"min": "mínimos-0.1", "ep": "episodio-0.05", "sub": "aproximación-0.1"},
    steps=[("pulse", "#g-hl", "T.min", "320 53")],
))

AV = Pagina(EP, "r17", "referencias/cartas-2612/KAVL-05061r17.pdf")
c = AV.caja
F_AV = "KAVL · RNAV (GPS) RWY 17 · d-TPP 2612"
CAB = (16, 38, 376, 92)        # encabezado: WAAS CH / título / notas (RNP APCH)
MIN = (16, 476, 258, 556)      # caja de mínimos
PER = (16, 392, 258, 476)      # vista de perfil

# 1) Una sola carta para varios sistemas
escenas.append(carta(
    "una-carta", "u", "UNA SOLA CARTA", "Una carta",
    {"ini": "multiplicar-0.1", "gps": "aumentación-0.4", "waas": "uaas-0.1", "loc": "local-0.1", "gbas": "bas-0.1",
     "tit": "tituladas-0.1", "rnp": "precisión-0.1"},
    [Toma("0", AV),
     Toma("T.gps-0.4", AV, CAB, marcas=[("T.waas", AV.une(c("WAAS"), c("W17A"))),
                                       ("T.tit", c("RNAV (GPS) RWY 17"), "magenta"),
                                       ("T.rnp", c("RNP APCH"), "cyan")])],
    [("T.ini", "cyan", "MÍNIMOS EN UNA CARTA", "GPS sin aumentación, <b>WAAS</b> y el sistema de área local."),
     ("T.loc", "red", "ACTUALIZACIÓN", "El <b>LAAS</b> del manual hoy se llama <b>GBAS</b> (mínimos GLS)."),
     ("T.rnp", "magenta", "“RNAV RWY XX”", "Para equipos que cumplen el <b>RNP</b> de cada segmento.")],
    fuente=F_AV,
))

# 2) Líneas de mínimos: comparativa de sendas (SVG)
X0, Y0, XT, YT = 270, 40, 600, 300          # FAF → umbral (senda común)
def senda(y):                               # punto de la senda a la altura y
    return round(X0 + (y - Y0) / (YT - Y0) * (XT - X0), 1)
leg = lambda i, y, col, txt: (f'<g id="l-r{i}"><rect x="14" y="{y - 30}" width="236" height="42" rx="8" fill="{col}" fill-opacity="0.18" stroke="{col}" stroke-width="3" />'
                              f'<text x="28" y="{y}" {M} font-size="28" fill="{col}">{txt}</text></g>')
escenas.append(contenido(
    "lineas", "l", "LÍNEAS DE MÍNIMOS", "Hasta 4 líneas",
    {"ini": "cuatro-0.1", "gls": "ge@1-0.1", "waas": "uaas-0.1", "lv": "barra@1-0.1", "ln": "nav@3-0.1", "cir": "circulación-0.1",
     "def": "barra@2-0.3", "int": "integridad-0.1"},
    [{"kind": "panel", "svg": f"""          <defs><linearGradient id="l-cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--sky-top)" /><stop offset="1" stop-color="var(--sky-low)" /></linearGradient></defs>
          <rect x="0" y="0" width="640" height="340" fill="url(#l-cielo)" />
          <rect x="0" y="300" width="640" height="40" fill="var(--earth)" />
          <rect x="560" y="294" width="80" height="10" fill="#ffffff" />
          <text x="600" y="330" text-anchor="middle" {M} font-size="28" fill="#ffffff">17</text>
          <circle cx="{X0}" cy="{Y0}" r="8" fill="#ffffff" />
          {leg(1, 50, "var(--violet)", "GLS")}
          {leg(2, 106, "var(--green)", "LPV")}
          {leg(3, 162, "var(--cyan)", "LNAV/VNAV")}
          {leg(4, 218, "var(--magenta)", "LNAV")}
          {leg(5, 274, "var(--amber)", "CIRCLING")}
          <g id="l-s1"><path d="M{X0} {Y0 - 4} L{senda(272)} 268" stroke="var(--violet)" stroke-width="4" stroke-dasharray="10 8" fill="none" /></g>
          <g id="l-s2"><path d="M{X0} {Y0} L{senda(278)} 278" stroke="var(--green)" stroke-width="6" fill="none" />
            <line x1="{senda(278) - 14}" y1="278" x2="{senda(278) + 14}" y2="278" stroke="var(--green)" stroke-width="6" /></g>
          <g id="l-s3"><path d="M{X0} {Y0} L{senda(212)} 212" stroke="var(--cyan)" stroke-width="6" fill="none" />
            <line x1="{senda(212) - 14}" y1="212" x2="{senda(212) + 14}" y2="212" stroke="var(--cyan)" stroke-width="6" /></g>
          <g id="l-s4"><path d="M{X0} {Y0} L{X0 + 90} 221 L{XT - 10} 221" stroke="var(--magenta)" stroke-width="5" stroke-dasharray="14 8" fill="none" /></g>
          <g id="l-s5"><ellipse cx="600" cy="258" rx="44" ry="26" fill="none" stroke="var(--amber)" stroke-width="5" stroke-dasharray="10 6" /></g>"""}],
    [("4 LÍNEAS + CIRCLING", "cyan", "GLS · WAAS (LPV) · <b>LNAV/VNAV</b> · LNAV · circulación.", "T.ini"),
     ("LNAV/VNAV", "cyan", "Guía <b>lateral y vertical</b>, integridad parecida a la <b>Baro-VNAV</b>.", "T.def")],
    ocultos=["#l-r1", "#l-r2", "#l-r3", "#l-r4", "#l-r5", "#l-s1", "#l-s2", "#l-s3", "#l-s4", "#l-s5"],
    steps=[("show", "#l-r1", "T.gls"), ("show", "#l-s1", "T.gls"), ("show", "#l-r2", "T.waas"), ("show", "#l-s2", "T.waas"),
           ("show", "#l-r3", "T.lv"), ("show", "#l-s3", "T.lv"), ("show", "#l-r4", "T.ln"), ("show", "#l-s4", "T.ln"),
           ("show", "#l-r5", "T.cir"), ("show", "#l-s5", "T.cir"), ("pulse", "#l-r3", "T.int", "132 147")],
))

# 3) Los mínimos reales de KAVL
escenas.append(carta(
    "asheville", "a", "KAVL · RNAV (GPS) RWY 17", "Los mínimos",
    {"ini": "asheville-0.1", "lpv": "uve@1-0.3", "da": "sesenta-0.1", "hat": "apenas-0.1", "vis": "media-0.1",
     "lv": "barra-0.3", "lvda": "sesenta@2-0.1", "ln": "nav@4-0.1", "mda": "ochenta-0.1"},
    [Toma("0", AV),
     Toma("T.ini+0.6", AV, MIN, marcas=[("T.lpv", c("LPV")), ("T.da", c("2364"), "green"), ("T.hat", c("200 (200"), "cyan"),
                                        ("T.lv", AV.une(c("LNAV/"), c("VNAV"))), ("T.lvda", c("2960"), "cyan"),
                                        ("T.ln", c("LNAV MDA"), "magenta"), ("T.mda", c("2880"), "magenta")])],
    [("T.ini", "green", "ASHEVILLE · NC", "Carta real del ciclo <b>2612</b> (ejemplo de estudio)."),
     ("T.lpv", "green", "LPV · DA 2364", "<b>200 ft</b> sobre la pista, visibilidad <b>½ milla</b>."),
     ("T.lv", "cyan", "LNAV/VNAV · DA 2960", "La altitud de decisión <b>sube</b> (HAT 796)."),
     ("T.ln", "magenta", "LNAV · MDA 2880", "Solo <b>guía lateral</b>: altitud mínima de descenso.")],
    fuente=F_AV,
))

# 4) DA vs MDA y la frustrada
escenas.append(carta(
    "terminos", "t", "DA FRENTE A MDA", "DA o MDA",
    {"ini": "título-0.1", "da": "dice@1-0.1", "mda": "dice@2-0.1", "deb": "debajo-0.1", "fru": "llegar-0.1", "umb": "umbral-0.1"},
    [Toma("0", AV),
     Toma("T.ini", AV, (16, 476, 140, 538), marcas=[("T.da", AV.une(c("DA", 1), c("DA", 2)), "green"), ("T.mda", c("MDA"), "red")]),
     Toma("T.fru", AV, PER, marcas=[("T.umb", AV.une(c("RW17", 2), c("2920")), "amber")])],
    [("T.da", "green", "DA · GUÍA VERTICAL", "Altitud de decisión sobre el <b>nivel del mar</b> (MSL)."),
     ("T.mda", "red", "MDA · SOLO LATERAL", "<b>No</b> se desciende por debajo de la MDA."),
     ("T.fru", "amber", "FRUSTRADA EN LA DA", "Sigue el <b>curso final</b> al menos hasta el umbral antes de virar.")],
    fuente=F_AV,
))

# 5) Senda, TCH y autorización
escenas.append(carta(
    "tch", "h", "PERFIL · TCH", "La senda",
    {"ini": "perfil-0.1", "gp": "grados-0.4", "tch": "hache-0.1", "val": "cincuenta@1-0.1", "tip": "típico-0.1", "aut": "autorización-0.1"},
    [Toma("0", AV),
     Toma("T.ini+0.3", AV, PER, marcas=[("T.gp", c("GP 3.00"), "cyan"), ("T.tch", c("TCH 55"))])],
    [("T.gp", "cyan", "GP 3.00°", "Senda de descenso publicada en el perfil."),
     ("T.tch", "amber", "TCH 55 ft", "Altura de cruce del umbral; lo típico es <b>30–50 ft</b>."),
     ("T.aut", "green", "AUTORIZACIÓN RNAV", "Usa <b>cualquier mínimo</b> para el que tu aeronave esté certificada.")],
    fuente=F_AV,
))

escenas.append(cierre("23", "Cap. 2 · El sistema ATC",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--cyan)" stroke-width="4" />
        <text x="60" y="62" {M} font-size="34" fill="var(--green)">COM 134.575</text>
        <text x="60" y="110" {M} font-size="30" fill="var(--cyan)">NAV 112.1 · XPDR 4521</text>""", "capítulo-0.1"))

montar(EP, "22", "CARTAS RNAV", escenas)
print("EP22 escenas:", [e[0] for e in escenas])
