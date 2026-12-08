"""Genera las escenas del EP38 con tools/escena.py y tools/carta.py.
Ejecutar desde la raíz: python episodios/EP38-vision-luz/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP38-vision-luz"
PDF = "../curso-vuelo-instrumentos.pdf"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'
NOCHE = '<rect x="0" y="0" width="640" height="340" fill="#050d16" />'


def carta_mini(x, y, roja=False):
    """Mini carta en ruta: con luz roja todo se vuelve rojo y se pierden los colores."""
    papel = "#3a0d10" if roja else "var(--chart-paper)"
    c1, c2, c3 = ("var(--red)",) * 3 if roja else ("var(--chart-blue)", "var(--chart-green)", "var(--magenta)")
    return (f'<rect x="{x}" y="{y}" width="260" height="170" rx="6" fill="{papel}" />'
            f'<path d="M{x + 20} {y + 140} L{x + 240} {y + 30}" stroke="{c1}" stroke-width="5" />'
            f'<path d="M{x + 20} {y + 40} L{x + 240} {y + 150}" stroke="{c3}" stroke-width="5" />'
            f'<circle cx="{x + 130}" cy="{y + 85}" r="22" fill="none" stroke="{c2}" stroke-width="5" />'
            f'<rect x="{x + 170}" y="{y + 110}" width="60" height="28" fill="{c2}" fill-opacity="0.6" />')


def cara(id_, cerrado=False):
    ojo_izq = ('<line x1="230" y1="150" x2="280" y2="150" stroke="var(--ink)" stroke-width="6" />' if cerrado else
               '<ellipse cx="255" cy="150" rx="24" ry="14" fill="none" stroke="var(--ink)" stroke-width="4" />'
               '<circle cx="255" cy="150" r="7" fill="var(--violet)" />')
    return f'<g id="{id_}">{ojo_izq}</g>'


escenas = []

# 0) Gancho: una luz fuerte borra la visión nocturna
escenas.append(gancho(
    "38", "Poca y mucha luz", "Visión nocturna",
    f"""          {NOCHE}
          <rect x="60" y="190" width="520" height="130" rx="10" fill="#0f1c28" />
          {''.join(f'<circle cx="{120 + i * 100}" cy="255" r="34" fill="none" stroke="var(--ink-dim)" stroke-width="4" />' for i in range(5))}
          <rect id="g-fl" x="0" y="0" width="640" height="340" fill="#ffffff" opacity="0" />
          <g id="g-sol"><circle cx="560" cy="70" r="22" fill="#ffffff" /><circle cx="560" cy="70" r="46" fill="#ffffff" fill-opacity="0.3" /></g>""",
    "Cap. 3 · Vision Under Dim and Bright Illumination · pág. 3-3",
    {"ep": "episodio-0.05", "sub": "nocturna-0.1", "pun": "fuerte-0.1"},
    steps=[("raw", 'tl.to("#g-fl", { opacity: 0.85, duration: 0.2 }, T.pun);'),
           ("raw", 'tl.to("#g-fl", { opacity: 0, duration: 1.2 }, T.pun+0.6);'),
           ("pulse", "#g-sol", "T.sub", "560 70")],
    cap=3,
))

# 1) Poca luz y adaptación a la oscuridad: pág. 3-3 original
P33 = Pagina(EP, "pag3-3", PDF, 69)
IZQ = (70, 226, 314, 346)
escenas.append(carta(
    "poca", "p", "VISION UNDER DIM ILLUMINATION", "Adaptación",
    {"ini": "ilegibles-0.1", "ada": "adaptación@1-0.1", "tre": "treinta-0.1", "roj": "roja-0.1", "vei": "veinte-0.1"},
    [Toma("0", P33),
     Toma("T.ini", P33, IZQ, marcas=[("T.ada", P33.caja("dark adaptation"), "cyan"), ("T.tre", P33.caja("30 minutes")),
                                     ("T.roj", P33.caja("dim red"), "red"), ("T.vei", P33.caja("20 minutes"))])],
    notas=[("T.ini", "cyan", "POCA LUZ", "Cartas e instrumentos <b>ilegibles</b> sin buena iluminación."),
           ("T.tre", "amber", "30 MIN", "Adaptación <b>completa</b>: oscuridad total."),
           ("T.vei", "red", "20 MIN CON LUZ ROJA", "Adaptación <b>moderada</b> con luz roja tenue.")],
    fuente="FAA-H-8083-15B · pág. 3-3",
))

# 2) Luz roja frente a luz blanca tenue
escenas.append(contenido(
    "roja", "r", "LUZ ROJA · LUZ BLANCA TENUE", "Roja o blanca",
    {"ini": "costo-0.1", "dis": "distorsiona-0.1", "enf": "enfocar-0.1", "uso": "úsala-0.1", "afu": "afuera-0.1",
     "lee": "leer-0.1", "nub": "nubes-0.1", "bla": "blanca-0.1"},
    [{"kind": "panel", "svg": f"""          {NOCHE}
          <g id="r-a">{carta_mini(20, 70, roja=True)}
            <text x="20" y="44" {M} font-size="28" fill="var(--red)">LUZ ROJA</text>
            <g id="r-x"><text x="20" y="280" {M} font-size="28" fill="var(--red)">✗ COLORES</text>
              <text x="20" y="316" {M} font-size="28" fill="var(--red)">✗ ENFOQUE</text></g></g>
          <g id="r-af"><text x="170" y="44" {M} font-size="28" fill="var(--green)">✓ AFUERA</text></g>
          <g id="r-b">{carta_mini(360, 70)}
            <text x="360" y="44" {M} font-size="28" fill="var(--ink)">BLANCA TENUE</text>
            <text x="360" y="280" {M} font-size="28" fill="var(--green)">✓ LEER</text></g>"""}],
    [("LUZ ROJA", "red", "Distorsiona los colores y <b>cuesta enfocar</b> dentro.", "T.ini"),
     ("SOLO PARA MIRAR AFUERA", "amber", "Cuando necesitas la <b>mejor visión nocturna</b> exterior.", "T.uso"),
     ("LUZ BLANCA TENUE", "green", "Para leer cartas e instrumentos, <b>sobre todo en IMC</b>.", "T.lee")],
    ocultos=["#r-x", "#r-af", "#r-b"],
    steps=[("show", "#r-x", "T.dis"), ("pulse", "#r-x", "T.enf", "90 298"), ("show", "#r-af", "T.afu"), ("show", "#r-b", "T.lee")],
))

# 3) Destellos: cerrar un ojo y subir las luces con relámpagos
escenas.append(contenido(
    "destello", "d", "BRIGHT LIGHT · LIGHTNING", "Destellos de luz",
    {"ini": "basta-0.1", "bri": "brillante-0.1", "per": "perder-0.1", "lin": "linterna-0.1", "cie": "cierra-0.1",
     "con": "conservar-0.1", "rel": "relámpagos-0.1", "sub": "sube-0.1", "des": "destellos-0.1"},
    [{"kind": "panel", "svg": f"""          {NOCHE}
          <g id="d-a"><circle cx="300" cy="170" r="120" fill="#1b2a38" />
            {cara("d-oa")}{cara("d-oc", cerrado=True)}
            <ellipse cx="345" cy="150" rx="24" ry="14" fill="none" stroke="var(--ink)" stroke-width="4" />
            <circle cx="345" cy="150" r="7" fill="var(--violet)" />
            <g id="d-li"><path d="M560 230 L470 190 L470 210 L560 250 Z" fill="var(--ink-dim)" />
              <path d="M470 180 L380 150 L380 250 L470 220 Z" fill="#ffffff" fill-opacity="0.35" />
              <text x="470" y="300" {M} font-size="28" fill="var(--amber)">LINTERNA</text></g>
            <g id="d-ok"><text x="20" y="320" {M} font-size="28" fill="var(--green)">✓ CIERRA UN OJO</text></g></g>
          <g id="d-b"><rect x="0" y="0" width="640" height="340" fill="#050d16" />
            <path id="d-ra" d="M400 10 L350 120 L400 120 L330 250 L460 100 L410 100 L460 10 Z" fill="var(--amber)" />
            <rect x="40" y="190" width="300" height="130" rx="10" fill="#0f1c28" />
            <g id="d-lu"><rect x="40" y="190" width="300" height="130" rx="10" fill="#ffffff" fill-opacity="0.35" />
              {''.join(f'<circle cx="{90 + i * 100}" cy="255" r="30" fill="#ffffff" fill-opacity="0.5" />' for i in range(3))}
              <text x="40" y="170" {M} font-size="28" fill="var(--green)">✓ LUCES ARRIBA</text></g></g>"""}],
    [("LUZ BRILLANTE", "red", "Unos segundos bastan para <b>perder la adaptación</b>.", "T.ini"),
     ("LINTERNA", "amber", "<b>Cierra un ojo</b> para conservar parte de tu visión nocturna.", "T.lin"),
     ("RELÁMPAGOS", "green", "<b>Sube las luces</b> de la cabina.", "T.rel")],
    ocultos=["#d-oc", "#d-li", "#d-ok", "#d-b", "#d-lu"],
    steps=[("show", "#d-li", "T.lin"), ("hide", "#d-oa", "T.cie"), ("show", "#d-oc", "T.cie"), ("show", "#d-ok", "T.con"),
           ("show", "#d-b", "T.rel"), ("hide", "#d-a", "T.rel+0.4"), ("pulse", "#d-ra", "T.rel+0.2", "400 130"),
           ("show", "#d-lu", "T.sub"), ("pulse", "#d-ra", "T.des", "400 130")],
))

# 4) Lo que empeora la adaptación: pág. 3-3 original
DER = (318, 90, 562, 208)
escenas.append(carta(
    "factores", "f", "DARK ADAPTATION · PÁG. 3-3", "Qué la empeora",
    {"ini": "empeora-0.1", "cin": "cinco-0.1", "mon": "monóxido-0.1", "vit": "vitamina-0.1", "sol": "sol-0.1"},
    [Toma("0", P33),
     Toma("T.ini+0.6", P33, DER, marcas=[("T.cin", P33.caja("5,000 feet"), "red"), ("T.mon", P33.une(P33.caja("carbon"), P33.caja("monoxide")), "red"),
                                         ("T.vit", P33.caja("Vitamin"), "red"), ("T.sol", P33.caja("bright sunlight"), "red")])],
    notas=[("T.ini", "red", "EMPEORAN LA ADAPTACIÓN", "Altitud de cabina <b>&gt; 5,000 ft</b> · <b>CO</b> del tabaco."),
           ("T.vit", "red", "TAMBIÉN", "Falta de <b>vitamina A</b> · <b>sol fuerte</b> prolongado.")],
    fuente="FAA-H-8083-15B · pág. 3-3",
))

# 5) VMC frente a IMC: los 4 pasos
FILAS = [("i-s1", "var(--amber)", "1", "RECONOCE EL PROBLEMA"), ("i-s2", "var(--red)", "2", "IGNORA LAS SENSACIONES"),
         ("i-s3", "var(--green)", "3", "CONFÍA EN INSTRUMENTOS"), ("i-s4", "var(--cyan)", "4", "OJOS → ACTITUD")]
filas = "".join(
    f'<g id="{i}"><rect x="20" y="{12 + k * 82}" width="600" height="70" rx="10" fill="var(--ground)" stroke="{c}" stroke-width="3" />'
    f'<circle cx="60" cy="{47 + k * 82}" r="22" fill="{c}" />'
    f'<text x="60" y="{57 + k * 82}" text-anchor="middle" {M} font-size="28" fill="var(--ground)">{n}</text>'
    f'<text x="100" y="{57 + k * 82}" {M} font-size="28" fill="var(--ink)">{t}</text></g>'
    for k, (i, c, n, t) in enumerate(FILAS))
escenas.append(contenido(
    "imc", "i", "VMC · IMC", "4 pasos en IMC",
    {"ini": "condiciones-0.1", "gan": "ganan-0.1", "nub": "nubes-0.1", "des": "desorientar-0.1", "sol": "solución-0.1",
     "rec": "reconoce-0.1", "ign": "ignora-0.1", "con": "confía-0.1", "usa": "usa-0.1"},
    [{"kind": "panel", "svg": f"""          <g id="i-v"><rect x="0" y="0" width="640" height="170" fill="var(--sky)" />
          <rect x="0" y="170" width="640" height="170" fill="var(--earth)" />
          <line x1="0" y1="170" x2="640" y2="170" stroke="#ffffff" stroke-width="4" />
          <text x="20" y="50" {M} font-size="30" fill="#ffffff">VMC: LOS OJOS GANAN ✓</text></g>
          <g id="i-n"><rect x="0" y="0" width="640" height="340" fill="#8e9aa6" />
            <text x="20" y="50" {M} font-size="30" fill="var(--red)">IMC: SIN REFERENCIAS</text>
            <text x="250" y="210" {M} font-size="80" fill="var(--red)">?</text></g>
          <g id="i-l"><rect x="0" y="0" width="640" height="340" fill="var(--panel)" />{filas}</g>"""}],
    [("VMC", "green", "Los ojos <b>ganan</b> a las sensaciones falsas.", "T.ini"),
     ("IMC", "red", "Sin referencias te <b>desorientas muy rápido</b>.", "T.nub"),
     ("LA SOLUCIÓN", "cyan", "Reconoce · ignora · <b>instrumentos</b> · ojos en la actitud.", "T.sol")],
    ocultos=["#i-n", "#i-l", "#i-s1", "#i-s2", "#i-s3", "#i-s4"],
    steps=[("show", "#i-n", "T.nub"), ("hide", "#i-v", "T.nub+0.4"), ("show", "#i-l", "T.sol"), ("hide", "#i-n", "T.sol+0.4"), ("show", "#i-s1", "T.rec"), ("show", "#i-s2", "T.ign"),
           ("show", "#i-s3", "T.con"), ("show", "#i-s4", "T.usa")],
))

# 6) Repaso
escenas.append(contenido(
    "repaso", "k", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "roj": "roja-0.1", "bla": "blanca-0.1", "nub": "nubes-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <g id="k-1"><rect x="20" y="20" width="600" height="88" rx="12" fill="var(--ground)" stroke="var(--red)" stroke-width="3" />
            <text x="44" y="74" {M} font-size="30" fill="var(--red)">ROJA → MIRAR AFUERA</text></g>
          <g id="k-2"><rect x="20" y="126" width="600" height="88" rx="12" fill="var(--ground)" stroke="var(--ink)" stroke-width="3" />
            <text x="44" y="180" {M} font-size="30" fill="var(--ink)">BLANCA TENUE → LEER</text></g>
          <g id="k-3"><rect x="20" y="232" width="600" height="88" rx="12" fill="var(--ground)" stroke="var(--green)" stroke-width="3" />
            <text x="44" y="286" {M} font-size="30" fill="var(--green)">IMC → INSTRUMENTOS</text></g>"""}],
    [("LUZ Y VISIÓN", "amber", "Roja afuera · blanca tenue para leer · <b>instrumentos en IMC</b>.", "T.ini")],
    ocultos=["#k-1", "#k-2", "#k-3"],
    steps=[("show", "#k-1", "T.roj"), ("show", "#k-2", "T.bla"), ("show", "#k-3", "T.nub")],
))

escenas.append(cierre("39", "El oído interno",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--magenta)" stroke-width="4" />
        <path d="M90 70 q-26 -36 4 -52 q36 -14 40 24 q0 34 -34 30" fill="none" stroke="var(--magenta)" stroke-width="6" />
        <text x="200" y="82" {M} font-size="28" fill="var(--magenta)">CANALES · OTOLITOS</text>""", "oído-0.1"))

montar(EP, "38", "Factores humanos", escenas)
print("EP38 escenas:", [e[0] for e in escenas])
