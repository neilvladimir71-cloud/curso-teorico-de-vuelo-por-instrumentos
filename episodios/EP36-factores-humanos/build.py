"""Genera las escenas del EP36 con tools/escena.py y tools/carta.py.
Ejecutar desde la raíz: python episodios/EP36-factores-humanos/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP36-factores-humanos"
PDF = "../curso-vuelo-instrumentos.pdf"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'
FONDO = '<rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />'
NUBE = ("M60 70 Q140 10 240 50 Q330 0 420 50 Q520 20 590 90 Q650 170 580 240 Q600 320 480 310 "
        "Q380 340 280 310 Q160 340 90 290 Q0 250 30 170 Q10 110 60 70 Z")


def avion(id_, x, y, rot=0, col="var(--amber)", s=1.4):
    """Avión visto de frente (alas, fuselaje y deriva)."""
    return (f'<g id="{id_}"><g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<rect x="-44" y="-3" width="88" height="6" rx="3" fill="{col}" />'
            f'<circle cx="0" cy="0" r="9" fill="{col}" /><rect x="-2" y="-22" width="4" height="16" fill="{col}" />'
            f'<rect x="-16" y="-14" width="32" height="4" rx="2" fill="{col}" /></g></g>')


def helicoptero(id_, x, y, col="var(--cyan)", s=1.3):
    """Helicóptero de perfil."""
    return (f'<g id="{id_}"><g transform="translate({x} {y}) scale({s})">'
            f'<ellipse cx="0" cy="0" rx="22" ry="13" fill="{col}" />'
            f'<rect x="18" y="-4" width="40" height="5" fill="{col}" /><rect x="54" y="-14" width="4" height="16" fill="{col}" />'
            f'<rect x="-36" y="-22" width="72" height="3" fill="{col}" /><rect x="-2" y="-22" width="4" height="10" fill="{col}" />'
            f'<path d="M-18 13 L-18 20 M14 13 L14 20 M-26 20 L24 20" stroke="{col}" stroke-width="3" /></g></g>')


def fila(id_, y, col, n, txt):
    return (f'<g id="{id_}"><rect x="20" y="{y}" width="600" height="88" rx="12" fill="var(--ground)" stroke="{col}" stroke-width="3" />'
            f'<circle cx="66" cy="{y + 44}" r="26" fill="{col}" />'
            f'<text x="66" y="{y + 55}" text-anchor="middle" {M} font-size="30" fill="var(--ground)">{n}</text>'
            f'<text x="110" y="{y + 54}" {M} font-size="28" fill="var(--ink)">{txt}</text></g>')


escenas = []

# 0) Gancho: entrar en una nube y perder el horizonte
escenas.append(gancho(
    "36", "Factores humanos", "Los sentidos en IMC",
    f"""          <rect x="0" y="0" width="640" height="170" fill="var(--sky)" />
          <rect x="0" y="170" width="640" height="170" fill="var(--earth)" />
          <line id="g-hz" x1="0" y1="170" x2="640" y2="170" stroke="#ffffff" stroke-width="4" />
          <path id="g-nb" d="{NUBE}" fill="#c9d2dc" fill-opacity="0.92" transform="translate(300 0) scale(0.55 1)" />
          {avion("g-av", 120, 170, 0)}""",
    "Cap. 3 · Introduction · Sensory Systems · págs. 3-1 y 3-2",
    {"ep": "capítulo-0.05", "sub": "horizonte-0.1", "pun": "nube-0.3"},
    steps=[("move", "#g-av", "T.pun", "{x: 280}", 2.6), ("pulse", "#g-hz", "T.sub", "320 170")],
    cap=3,
))

# 1) Factores humanos: pág. 3-1 original, "over 80 percent"
P31 = Pagina(EP, "pag3-1", PDF, 67)
TXT = (318, 318, 562, 428)
escenas.append(carta(
    "factores", "f", "HUMAN FACTORS · PÁG. 3-1", "Más del 80 %",
    {"ini": "estudian-0.1", "avi": "aviones-0.1", "och": "ochenta-0.1"},
    [Toma("0", P31),
     Toma("T.ini+1.6", P31, TXT,
          marcas=[("T.ini+2.6", P31.caja("interaction"), "cyan"), ("T.avi", P31.caja("aircraft became more reliable"), "cyan"),
                  ("T.och", P31.caja("80 percent"), "red")])],
    notas=[("T.ini", "cyan", "HUMAN FACTORS", "Personas · máquinas · entorno: <b>más rendimiento, menos errores</b>."),
           ("T.avi", "amber", "AERONAVES MÁS CONFIABLES", "Crece la parte de los accidentes <b>ligados a las personas</b>."),
           ("T.och", "red", "MÁS DEL 80 %", "de todos los accidentes tiene <b>algún factor humano</b>.")],
    fuente="FAA-H-8083-15B · pág. 3-1",
))

# 2) IMC: los sentidos engañan + referencia al PHAK
escenas.append(contenido(
    "imc", "i", "IMC · SENSACIONES ENGAÑOSAS", "Sentidos en IMC",
    {"ini": "nubes-0.1", "eng": "engañan-0.1", "seg": "seguro-0.1", "rec": "recursos-0.1", "cap": "capítulo-0.1",
     "ilu": "ilusiones-0.1", "dem": "demás-0.1", "man": "manual-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="#8e9aa6" />
          <path d="{NUBE}" fill="#c9d2dc" />
          <g id="i-a">{avion("i-real", 320, 170, 0, "var(--green)")}
            <text x="250" y="250" {M} font-size="28" fill="#0b1a2a">REAL: NIVELADO</text></g>
          <g id="i-f">{avion("i-sie", 320, 170, -25, "var(--red)")}
            <text x="214" y="70" {M} font-size="28" fill="var(--red)">SIENTES: ALABEADO</text></g>
          <g id="i-c"><rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
            <rect x="40" y="40" width="250" height="110" rx="12" fill="var(--panel)" stroke="var(--cyan)" stroke-width="3" />
            <text x="165" y="108" text-anchor="middle" {M} font-size="30" fill="var(--cyan)">SENTIDOS</text>
            <rect x="350" y="40" width="250" height="110" rx="12" fill="var(--panel)" stroke="var(--amber)" stroke-width="3" />
            <text x="475" y="108" text-anchor="middle" {M} font-size="30" fill="var(--amber)">ILUSIONES</text>
            <g id="i-p"><rect x="40" y="190" width="560" height="120" rx="12" fill="var(--chart-paper)" stroke="var(--chart-frame)" stroke-width="2" />
              <text x="64" y="240" {M} font-size="30" fill="var(--chart-ink)">PHAK · FAA-H-8083-25C</text>
              <text x="64" y="284" {M} font-size="28" fill="var(--chart-ink)">ADM · CRM · fisiología</text></g></g>"""}],
    [("IMC", "red", "Volar en nubes produce <b>sensaciones engañosas</b>.", "T.ini"),
     ("PILOTO SEGURO", "green", "Las entiende, las <b>contrarresta</b> y usa <b>todos los recursos</b>.", "T.seg"),
     ("ESTE CAPÍTULO", "cyan", "Sentidos e ilusiones. El resto, en el <b>PHAK</b>.", "T.cap")],
    ocultos=["#i-f", "#i-c", "#i-p"],
    steps=[("show", "#i-f", "T.eng"), ("pulse", "#i-f", "T.eng+0.5", "320 140"), ("hide", "#i-f", "T.seg+0.3"),
           ("pulse", "#i-a", "T.seg+0.5", "320 200"), ("show", "#i-c", "T.cap"), ("hide", "#i-a", "T.cap+0.4"), ("show", "#i-p", "T.dem"),
           ("pulse", "#i-p", "T.man", "320 250")],
))

# 3) Orientación y desorientación espacial
escenas.append(contenido(
    "orientacion", "o", "SENSORY SYSTEMS · PÁG. 3-2", "Orientación",
    {"ini": "orientación-0.1", "aer": "aeronave-0.1", "tu": "tú-0.1", "ref": "referencia-0.1", "des": "desorientación-0.1",
     "esp": "espacio-0.1", "obj": "objetos-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <rect x="0" y="250" width="640" height="90" fill="var(--earth)" />
          <g id="o-rf"><rect x="470" y="262" width="150" height="16" fill="#3b4652" />
            <text x="400" y="320" {M} font-size="28" fill="var(--cyan)">REFERENCIA</text></g>
          <g id="o-ln"><line x1="160" y1="150" x2="540" y2="268" stroke="var(--cyan)" stroke-width="3" stroke-dasharray="10 8" />
            <text x="40" y="60" {M} font-size="30" fill="var(--green)">✓ SÉ DÓNDE ESTOY</text></g>
          {avion("o-av", 160, 150, 0, "var(--green)")}
          <g id="o-d"><rect x="0" y="0" width="640" height="340" fill="#0b1a2a" fill-opacity="0.85" />
            {avion("o-av2", 320, 160, 35, "var(--red)")}
            <text x="200" y="110" {M} font-size="60" fill="var(--red)">?</text>
            <text x="410" y="230" {M} font-size="60" fill="var(--red)">?</text>
            <text x="40" y="60" {M} font-size="30" fill="var(--red)">✗ DESORIENTACIÓN ESPACIAL</text></g>"""}],
    [("ORIENTACIÓN", "green", "Saber dónde está la aeronave <b>y dónde estás tú</b>, respecto a una referencia.", "T.ini"),
     ("DESORIENTACIÓN ESPACIAL", "red", "Perder la noción de tu <b>posición en el espacio</b>.", "T.des")],
    ocultos=["#o-rf", "#o-ln", "#o-d"],
    steps=[("pulse", "#o-av", "T.aer", "160 150"), ("show", "#o-rf", "T.ref-0.4"), ("show", "#o-ln", "T.ref"),
           ("show", "#o-d", "T.des"), ("hide", "#o-ln", "T.des+0.4"), ("pulse", "#o-av2", "T.esp", "320 160")],
))

# 4) Los 3 sistemas de orientación
escenas.append(contenido(
    "sistemas", "s", "VISUAL · VESTIBULAR · POSTURAL", "3 sistemas",
    {"ini": "tres-0.1", "vis": "visual-0.1", "ves": "vestibular-0.1", "pos": "postural-0.1", "tie": "tierra-0.1",
     "fue": "fuerzas-0.1", "fal": "falsa@1-0.1", "des": "desorienta-0.1", "avi": "avión-0.1", "hel": "helicóptero-0.1"},
    [{"kind": "panel", "svg": f"""          {FONDO}
          <g id="s-cu"><circle cx="150" cy="90" r="56" fill="#2b3a48" />
            <path d="M60 330 Q60 170 150 160 Q240 170 240 330 Z" fill="#2b3a48" />
            <g id="s-ojo"><ellipse cx="180" cy="84" rx="16" ry="10" fill="var(--cyan)" />
              <text x="270" y="70" {M} font-size="28" fill="var(--cyan)">VISUAL · OJOS</text></g>
            <g id="s-oi"><path d="M104 98 q-10 -14 2 -22 q14 -6 16 10 q0 14 -14 12" fill="none" stroke="var(--magenta)" stroke-width="5" />
              <text x="270" y="150" {M} font-size="28" fill="var(--magenta)">VESTIBULAR · OÍDO</text></g>
            <g id="s-ps"><circle cx="90" cy="230" r="9" fill="var(--green)" /><circle cx="210" cy="230" r="9" fill="var(--green)" />
              <circle cx="150" cy="300" r="9" fill="var(--green)" /><circle cx="110" cy="190" r="9" fill="var(--green)" />
              <text x="270" y="230" {M} font-size="28" fill="var(--green)">POSTURAL · PIEL,</text>
              <text x="270" y="266" {M} font-size="28" fill="var(--green)">ARTICULACIONES</text></g>
            <g id="s-fz"><path d="M636 30 L590 66 M636 170 L590 170 M636 310 L590 274" stroke="var(--red)" stroke-width="6" />
              <text x="300" y="320" {M} font-size="30" fill="var(--red)">INFO FALSA</text></g></g>
          <g id="s-ah"><rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />
            <path d="{NUBE}" fill="#c9d2dc" fill-opacity="0.35" />
            {avion("s-av", 190, 160, 0, "var(--amber)")}
            {helicoptero("s-he", 440, 165)}
            <text x="320" y="290" text-anchor="middle" {M} font-size="30" fill="var(--ink)">= LE PASA A CUALQUIER PILOTO</text></g>"""}],
    [("3 SISTEMAS", "cyan", "Visual, <b>vestibular</b> y postural.", "T.ini"),
     ("FUERZAS DEL VUELO", "red", "Dan <b>información falsa</b>: eso desorienta al piloto.", "T.fue"),
     ("AVIÓN Y HELICÓPTERO", "amber", "El manual <b>no distingue</b> entre ambos aquí.", "T.avi")],
    ocultos=["#s-ojo", "#s-oi", "#s-ps", "#s-fz", "#s-ah", "#s-he"],
    steps=[("show", "#s-ojo", "T.vis"), ("show", "#s-oi", "T.ves"), ("show", "#s-ps", "T.pos"),
           ("pulse", "#s-cu", "T.tie", "150 200"), ("show", "#s-fz", "T.fue"), ("pulse", "#s-fz", "T.des", "612 170"),
           ("show", "#s-ah", "T.avi"), ("hide", "#s-cu", "T.avi+0.4"), ("show", "#s-he", "T.hel")],
))

# 5) Tres temas avanzados del capítulo 3 (episodio inicial de capítulo)
escenas.append(contenido(
    "avanzado", "a", "PROGRAMA COMPLETO", "3 temas avanzados",
    {"ini": "programa-0.1", "t1": "paso-0.1", "t2": "ilusiones-0.1", "t3": "entrada-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          {fila("a-f1", 20, "var(--cyan)", "1", "IMC → visual: DA/MDA y VDP")}
          {fila("a-f2", 126, "var(--amber)", "2", "Ilusión nocturna: VASI/PAPI")}
          {fila("a-f3", 232, "var(--red)", "3", "Entrada inadvertida en IMC")}"""}],
    [("VUELO POR INSTRUMENTOS AVANZADOS", "amber", "Tres temas del <b>capítulo 3</b> a fondo.", "T.ini")],
    ocultos=["#a-f1", "#a-f2", "#a-f3"],
    steps=[("show", "#a-f1", "T.t1"), ("show", "#a-f2", "T.t2"), ("show", "#a-f3", "T.t3")],
))

escenas.append(cierre("37", "Los ojos",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--cyan)" stroke-width="4" />
        <ellipse cx="120" cy="70" rx="60" ry="34" fill="none" stroke="var(--cyan)" stroke-width="5" />
        <circle cx="120" cy="70" r="20" fill="var(--cyan)" />
        <text x="220" y="82" {M} font-size="30" fill="var(--cyan)">CONOS · BASTONES</text>""", "ojos-0.1"))

montar(EP, "36", "Factores humanos", escenas)
print("EP36 escenas:", [e[0] for e in escenas])
