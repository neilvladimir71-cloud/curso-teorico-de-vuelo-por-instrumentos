"""Genera las escenas del EP37 con tools/escena.py y tools/carta.py.
Ejecutar desde la raíz: python episodios/EP37-los-ojos/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP37-los-ojos"
PDF = "../curso-vuelo-instrumentos.pdf"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'
FONDO = '<rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />'


def ojo(extra=""):
    """Ojo en corte: córnea a la izquierda, retina a la derecha, fóvea en el eje y nervio óptico abajo."""
    return (f'<circle cx="300" cy="170" r="130" fill="#13283a" stroke="var(--ink)" stroke-width="4" />'
            f'<path d="M170 120 Q140 170 170 220" fill="none" stroke="var(--cyan)" stroke-width="5" />'
            f'<ellipse cx="200" cy="170" rx="16" ry="40" fill="#5b7894" />'
            f'<path d="M340 48 A130 130 0 0 1 340 292" fill="none" stroke="var(--coral)" stroke-width="8" />'
            f'<path d="M390 230 L470 300 L490 280 L410 214 Z" fill="var(--ink-dim)" />{extra}')


def sol(x, y, col="var(--amber)"):
    rayos = "".join(f'<line x1="{x}" y1="{y - 34}" x2="{x}" y2="{y - 24}" stroke="{col}" stroke-width="4" transform="rotate({a} {x} {y})" />'
                    for a in range(0, 360, 45))
    return f'<circle cx="{x}" cy="{y}" r="16" fill="{col}" />{rayos}'


def luna(x, y):
    return f'<circle cx="{x}" cy="{y}" r="20" fill="var(--ink)" /><circle cx="{x + 10}" cy="{y - 6}" r="18" fill="#0b1a2a" />'


escenas = []

# 0) Gancho: de noche, lo que miras de frente desaparece
escenas.append(gancho(
    "37", "Los ojos", "De día y de noche",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#050d16" />
          {''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="var(--ink)" />' for x, y in [(60, 40), (180, 90), (420, 30), (560, 120), (300, 60), (500, 250), (90, 220)])}
          <g id="g-luz"><circle cx="400" cy="160" r="12" fill="var(--red)" /><circle cx="400" cy="160" r="26" fill="var(--red)" fill-opacity="0.25" /></g>
          <g id="g-ojo"><ellipse cx="120" cy="170" rx="40" ry="22" fill="none" stroke="var(--cyan)" stroke-width="4" />
            <circle cx="132" cy="170" r="10" fill="var(--cyan)" /></g>
          <line x1="160" y1="170" x2="380" y2="160" stroke="var(--cyan)" stroke-width="3" stroke-dasharray="10 8" />""",
    "Cap. 3 · Sensory Systems · Eyes · págs. 3-2 y 3-3",
    {"ep": "episodio-0.05", "sub": "noche-0.1", "pun": "frente-0.1"},
    steps=[("pulse", "#g-ojo", "T.sub", "120 170"), ("raw", 'tl.to("#g-luz", { opacity: 0.08, duration: 0.8 }, T.pun);')],
    cap=3,
))

# 1) Conos (día) y bastones (noche)
escenas.append(contenido(
    "vision", "v", "EYES · PÁG. 3-2", "Conos y bastones",
    {"ini": "vista-0.1", "dia": "día@1-0.1", "poc": "poca-0.1", "con": "conos@1-0.1", "bas": "bastones@1-0.1",
     "cad": "cada-0.1", "nc": "conos@2-0.1", "nb": "bastones@2-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <g transform="translate(40 0)">{ojo()}</g>
          <g id="v-sd">{sol(70, 60)}<text x="20" y="130" {M} font-size="28" fill="var(--amber)">DÍA</text></g>
          <g id="v-ln">{luna(580, 60)}<text x="530" y="130" {M} font-size="28" fill="var(--ink)">NOCHE</text></g>
          <g id="v-co">{''.join(f'<path d="M{492 - abs(i) * 4} {170 + i * 14} l16 -6 l0 12 Z" fill="var(--cyan)" />' for i in range(-3, 4))}
            <text x="520" y="214" {M} font-size="28" fill="var(--cyan)">CONOS</text></g>
          <g id="v-ba">{''.join(f'<rect x="{480 - abs(i) * 7}" y="{170 + i * 18}" width="20" height="5" fill="var(--violet)" />' for i in (-6, -5, -4, 4, 5, 6))}
            <text x="480" y="330" {M} font-size="28" fill="var(--violet)">BASTONES</text></g>
          <g id="v-x1"><text x="14" y="196" {M} font-size="28" fill="var(--red)">✗ CONOS</text><text x="14" y="228" {M} font-size="28" fill="var(--red)">DE NOCHE</text></g>
          <g id="v-x2"><text x="14" y="276" {M} font-size="28" fill="var(--red)">✗ BASTONES</text><text x="14" y="308" {M} font-size="28" fill="var(--red)">DE DÍA</text></g>"""}],
    [("LA VISTA", "amber", "El sentido <b>más importante</b> para volar seguro.", "T.ini"),
     ("DÍA = CONOS · NOCHE = BASTONES", "cyan", "Cada uno sirve <b>solo para su luz</b>.", "T.con")],
    ocultos=["#v-sd", "#v-ln", "#v-co", "#v-ba", "#v-x1", "#v-x2"],
    steps=[("show", "#v-sd", "T.dia"), ("show", "#v-ln", "T.poc"), ("show", "#v-co", "T.con"), ("show", "#v-ba", "T.bas"),
           ("show", "#v-x1", "T.nc"), ("show", "#v-x2", "T.nb")],
))

# 2) Bastones: rodopsina, destellos e hipoxia nocturna
escenas.append(contenido(
    "bastones", "b", "RODOPSINA · PÚRPURA VISUAL", "Visión nocturna",
    {"ini": "rodopsina-0.1", "fue": "fuerte-0.1", "des": "desaparecer-0.1", "rec": "recuperan-0.1", "tab": "tabaco-0.1",
     "alc": "alcohol-0.1", "oxi": "oxígeno@1-0.1", "eda": "edad-0.1", "sub": "subes-0.1", "red": "reduce-0.1",
     "baj": "bajar-0.1", "rap": "rápido-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <g id="b-a">
            <g id="b-rod">{''.join(f'<rect x="{60 + i * 46}" y="70" width="26" height="150" rx="6" fill="var(--violet)" />' for i in range(6))}</g>
            <text x="60" y="50" {M} font-size="28" fill="var(--violet)">BASTONES CON RODOPSINA</text>
            <rect id="b-fl" x="0" y="0" width="640" height="340" fill="#ffffff" opacity="0" />
            <g id="b-ch"><rect x="20" y="250" width="130" height="50" rx="8" fill="var(--panel)" stroke="var(--red)" stroke-width="3" />
              <text x="85" y="285" text-anchor="middle" {M} font-size="28" fill="var(--red)">TABACO</text></g>
            <g id="b-al"><rect x="160" y="250" width="140" height="50" rx="8" fill="var(--panel)" stroke="var(--red)" stroke-width="3" />
              <text x="230" y="285" text-anchor="middle" {M} font-size="28" fill="var(--red)">ALCOHOL</text></g>
            <g id="b-ox"><rect x="310" y="250" width="160" height="50" rx="8" fill="var(--panel)" stroke="var(--red)" stroke-width="3" />
              <text x="390" y="285" text-anchor="middle" {M} font-size="28" fill="var(--red)">HIPOXIA</text></g>
            <g id="b-ed"><rect x="480" y="250" width="140" height="50" rx="8" fill="var(--panel)" stroke="var(--red)" stroke-width="3" />
              <text x="550" y="285" text-anchor="middle" {M} font-size="28" fill="var(--red)">EDAD</text></g></g>
          <g id="b-b"><rect x="0" y="0" width="640" height="340" fill="#050d16" />
            <text x="20" y="44" {M} font-size="28" fill="var(--ink)">ALTITUD</text>
            <path id="b-alt" d="M40 300 L200 300 L300 90 L400 90 L500 300 L620 300" fill="none" stroke="var(--amber)" stroke-width="5" />
            <text x="20" y="150" {M} font-size="28" fill="var(--cyan)">VISIÓN</text>
            <path id="b-vis" d="M40 190 L200 190 L300 250 L400 270 L500 250 L620 225" fill="none" stroke="var(--cyan)" stroke-width="5" stroke-dasharray="12 6" />
            <g id="b-no"><text x="420" y="200" {M} font-size="28" fill="var(--red)">NO VUELVE</text>
              <text x="420" y="234" {M} font-size="28" fill="var(--red)">IGUAL DE RÁPIDO</text></g></g>"""}],
    [("RODOPSINA", "violet", "Muy sensible: <b>una luz fuerte la borra</b>.", "T.ini"),
     ("AFECTAN LA VISTA", "red", "Tabaco · alcohol · falta de oxígeno · <b>edad</b>.", "T.tab"),
     ("DE NOCHE, EN ALTURA", "amber", "La hipoxia <b>reduce mucho</b> la visión; al bajar no vuelve igual de rápido.", "T.sub")],
    ocultos=["#b-ch", "#b-al", "#b-ox", "#b-ed", "#b-b", "#b-no"],
    steps=[("raw", 'tl.to("#b-fl", { opacity: 0.9, duration: 0.15 }, T.fue);'),
           ("raw", 'tl.to("#b-fl", { opacity: 0, duration: 0.6 }, T.fue+0.3);'),
           ("raw", 'tl.to("#b-rod", { opacity: 0.15, duration: 0.5 }, T.fue+0.3);'),
           ("raw", 'tl.to("#b-rod", { opacity: 1, duration: 2.5 }, T.rec);'),
           ("show", "#b-ch", "T.tab"), ("show", "#b-al", "T.alc"), ("show", "#b-ox", "T.oxi"), ("show", "#b-ed", "T.eda"),
           ("show", "#b-b", "T.sub"), ("hide", "#b-a", "T.sub+0.4"), ("pulse", "#b-vis", "T.red", "300 250"),
           ("show", "#b-no", "T.baj")],
))

# 3) Los dos puntos ciegos y el barrido nocturno
escenas.append(contenido(
    "puntos", "p", "BLIND SPOTS · PÁG. 3-2", "Dos puntos ciegos",
    {"ini": "dos-0.1", "dia": "día-0.1", "ner": "nervio-0.1", "rec": "receptores-0.1", "noc": "noche@1-0.1",
     "fov": "fóvea-0.1", "con": "conos-0.1", "eso": "eso-0.1", "des": "desaparece-0.1", "sol": "solución-0.1",
     "lad": "lado-0.1", "bar": "barrer-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <g id="p-a">{ojo()}
            <g id="p-d"><circle cx="420" cy="232" r="22" fill="none" stroke="var(--red)" stroke-width="5" />
              <text x="20" y="300" {M} font-size="28" fill="var(--amber)">DÍA · NERVIO</text></g>
            <g id="p-n"><circle cx="430" cy="170" r="22" fill="none" stroke="var(--red)" stroke-width="5" />
              <text x="470" y="110" {M} font-size="28" fill="var(--violet)">NOCHE</text>
              <text x="470" y="144" {M} font-size="28" fill="var(--violet)">FÓVEA</text></g></g>
          <g id="p-b"><rect x="0" y="0" width="640" height="340" fill="#050d16" />
            <g id="p-obj"><circle cx="460" cy="170" r="14" fill="var(--green)" /><circle cx="460" cy="170" r="30" fill="var(--green)" fill-opacity="0.25" /></g>
            <ellipse cx="110" cy="170" rx="40" ry="22" fill="none" stroke="var(--cyan)" stroke-width="4" />
            <circle cx="122" cy="170" r="10" fill="var(--cyan)" />
            <line id="p-g1" x1="150" y1="170" x2="440" y2="170" stroke="var(--cyan)" stroke-width="3" stroke-dasharray="10 8" />
            <g id="p-g2"><line x1="150" y1="166" x2="440" y2="110" stroke="var(--green)" stroke-width="3" stroke-dasharray="10 8" />
              <text x="330" y="300" {M} font-size="28" fill="var(--green)">✓ MIRA DE LADO</text></g>
            <g id="p-sc"><path d="M440 90 Q520 70 560 130 Q590 200 520 250 Q460 280 420 240" fill="none" stroke="var(--green)" stroke-width="3" />
              <text x="20" y="300" {M} font-size="28" fill="var(--green)">BARRE</text></g></g>"""}],
    [("PUNTO CIEGO DE DÍA", "amber", "Donde sale el <b>nervio óptico</b>: no hay receptores.", "T.dia"),
     ("PUNTO CIEGO DE NOCHE", "violet", "Alrededor de la <b>fóvea</b>: solo conos, sin bastones.", "T.noc"),
     ("DE NOCHE", "green", "<b>Mira un poco de lado</b> y barre con la vista.", "T.sol")],
    ocultos=["#p-d", "#p-n", "#p-b", "#p-g2", "#p-sc"],
    steps=[("show", "#p-d", "T.ner"), ("pulse", "#p-d", "T.rec", "420 232"), ("show", "#p-n", "T.fov"),
           ("pulse", "#p-n", "T.con", "430 170"), ("show", "#p-b", "T.eso"), ("hide", "#p-a", "T.eso+0.4"),
           ("raw", 'tl.to("#p-obj", { opacity: 0.1, duration: 0.6 }, T.des);'),
           ("hide", "#p-g1", "T.lad-0.2"), ("show", "#p-g2", "T.lad"),
           ("raw", 'tl.to("#p-obj", { opacity: 1, duration: 0.5 }, T.lad);'), ("show", "#p-sc", "T.bar")],
))

# 4) Color según el entorno: Fig. 3-1 original
P32 = Pagina(EP, "pag3-2", PDF, 68)
FIG31 = (163, 355, 523, 693)
NARANJA, MARRON, SUELTO = (296, 545, 333, 579), (333, 424, 370, 447), (311, 653, 353, 690)
escenas.append(carta(
    "color", "c", "FIG. 3-1 · COLOR", "El mismo color",
    {"ini": "cerebro-0.1", "ent": "entorno-0.1", "cub": "cubo-0.1", "nar": "naranja-0.1", "mar": "marrón@1-0.1",
     "ais": "aíslas-0.1", "es": "marrón@2-0.1"},
    [Toma("0", P32),
     Toma("T.ent", P32, FIG31, marcas=[("T.nar", NARANJA), ("T.mar", MARRON)]),
     Toma("T.ais", P32, (270, 600, 400, 693), directo=True, marcas=[("T.es", SUELTO, "green")])],
    notas=[("T.ini", "cyan", "EL CEREBRO INTERPRETA", "El color depende de <b>lo que lo rodea</b>."),
           ("T.nar", "amber", "NARANJA = MARRÓN", "El cuadro en sombra y el de arriba son <b>del mismo color</b>."),
           ("T.ais", "green", "AISLADO", "Sin su entorno, <b>se ve marrón</b>.")],
    fuente="FAA-H-8083-15B · Fig. 3-1",
))

# 5) Tamaño: Fig. 3-2 original + pistas
P33 = Pagina(EP, "pag3-3", PDF, 69)
FIG32 = (99, 415, 531, 693)
PISTAS = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#0b1a2a" />
          <rect x="0" y="230" width="320" height="190" fill="var(--earth)" />
          <path d="M320 260 Q380 210 440 250 Q500 300 560 230 L640 250 L640 420 L320 420 Z" fill="var(--earth)" />
          <path d="M120 400 L150 250 L170 250 L200 400 Z" fill="#3b4652" />
          <path d="M400 400 L460 250 L520 250 L600 400 Z" fill="#3b4652" />
          <text x="40" y="60" {M} font-size="30" fill="var(--cyan)">75 ft · LLANO</text>
          <text x="340" y="60" {M} font-size="30" fill="var(--amber)">MÁS ANCHA</text>
          <text x="340" y="100" {M} font-size="28" fill="var(--amber)">TERRENO IRREGULAR</text>
          <text x="40" y="160" {M} font-size="28" fill="var(--ink)">PISTA HABITUAL</text>
        </svg>"""
BRUMA = f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <rect x="0" y="0" width="640" height="420" fill="#8e9aa6" />
          <rect x="0" y="300" width="640" height="120" fill="var(--earth)" opacity="0.5" />
          <rect x="360" y="300" width="160" height="14" fill="#3b4652" opacity="0.45" />
          <g opacity="0.45"><rect x="120" y="140" width="90" height="6" rx="3" fill="var(--amber)" /><circle cx="165" cy="143" r="8" fill="var(--amber)" /></g>
          <text x="40" y="70" {M} font-size="30" fill="#0b1a2a">BRUMA: MÁS VIGILANCIA</text>
        </svg>"""
escenas.append(carta(
    "tamano", "t", "FIG. 3-2 · TAMAÑO", "Mismo largo",
    {"ini": "tamaño-0.1", "mes": "mesas-0.1", "mid": "miden-0.1", "pis": "pista@1-0.1", "anc": "ancha-0.1",
     "vig": "vigilancia-0.1", "bru": "bruma-0.1"},
    [Toma("0", P33),
     Toma("T.ini", P33, FIG32, marcas=[("T.mes", (127, 418, 266, 618), "cyan"), ("T.mes+0.5", (302, 466, 521, 584), "cyan"),
                                        ("T.mid", (99, 415, 531, 693))])],
    notas=[("T.mes", "cyan", "LAS DOS MESAS", "Miden <b>exactamente lo mismo</b>."),
           ("T.pis", "amber", "PISTAS", "La costumbre cambia cómo ves <b>el ancho y el largo</b>."),
           ("T.vig", "green", "VIGILANCIA", "Aeropuertos y aviones <b>en la bruma</b> cuestan más de ver.")],
    fuente="FAA-H-8083-15B · Fig. 3-2",
    paneles=[("t-pis", PISTAS, "T.pis-0.2", "T.vig-0.4"), ("t-bru", BRUMA, "T.vig-0.2", None)],
    extra_js=['tl.set("#t-pis", { opacity: 0 }, 0);', 'tl.set("#t-bru", { opacity: 0 }, 0);'],
))

# 6) Repaso
escenas.append(contenido(
    "repaso", "k", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "lad": "lado-0.1", "bar": "barre-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#050d16" />
          <circle id="k-obj" cx="460" cy="170" r="14" fill="var(--green)" />
          <ellipse cx="110" cy="170" rx="40" ry="22" fill="none" stroke="var(--cyan)" stroke-width="4" />
          <circle cx="122" cy="170" r="10" fill="var(--cyan)" />
          <line x1="150" y1="166" x2="440" y2="110" stroke="var(--green)" stroke-width="3" stroke-dasharray="10 8" />
          <g id="k-sc"><path d="M440 90 Q520 70 560 130 Q590 200 520 250 Q460 280 420 240" fill="none" stroke="var(--green)" stroke-width="3" /></g>"""}],
    [("DE NOCHE", "green", "<b>Mira de lado</b> y barre con la vista.", "T.ini")],
    ocultos=["#k-sc"],
    steps=[("pulse", "#k-obj", "T.lad", "460 170"), ("show", "#k-sc", "T.bar")],
))

escenas.append(cierre("38", "Visión con poca y mucha luz",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--coral)" stroke-width="4" />
        <text x="44" y="82" {M} font-size="28" fill="var(--coral)">LUZ ROJA · 30 MIN</text>""", "visión-0.1"))

montar(EP, "37", "Factores humanos", escenas)
print("EP37 escenas:", [e[0] for e in escenas])
