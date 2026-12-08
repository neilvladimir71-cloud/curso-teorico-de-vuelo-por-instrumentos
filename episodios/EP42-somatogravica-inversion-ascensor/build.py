"""Genera las escenas del EP42 con tools/escena.py, tools/carta.py y tools/instrumentos.py.
Ejecutar desde la raíz: python episodios/EP42-somatogravica-inversion-ascensor/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M, avion_lateral, indicador, altimetro, vario

EP = "episodios/EP42-somatogravica-inversion-ascensor"
PDF = "../curso-vuelo-instrumentos.pdf"
OSCURO = '<rect x="0" y="0" width="640" height="340" fill="#0b1a2a" />'

P35 = Pagina(EP, "pag3-5", PDF, 71)
P36 = Pagina(EP, "pag3-6", PDF, 72)
FIG36 = (321, 203, 558, 461)
SOMATO = (281, 100, 529, 236)
INVER = (281, 240, 529, 326)
ELEV = (281, 332, 529, 406)

AV = "320 104"          # centro del avión de perfil en el panel lateral
AI = "110 290"          # centro del indicador de actitud


def lateral(p):
    """Panel 640×420 (regla 4B, vista lateral): arriba avión de perfil y silueta magenta; abajo actitud, altímetro
    y variómetro. Grupos: #p-av, #p-fan/#p-fx, #p-fant, #p-vel (líneas de velocidad), #p-up / #p-dn (corrientes)."""
    vel = "".join(f'<line x1="{x}" y1="{y}" x2="{x + 70}" y2="{y}" stroke="var(--ink)" stroke-width="3" opacity="0.6" />'
                  for x, y in ((40, 70), (90, 110), (30, 140), (110, 90)))
    up = "".join(f'<g transform="translate({x} 0)"><line x1="0" y1="176" x2="0" y2="120" stroke="var(--green)" stroke-width="5" />'
                 f'<path d="M-10 126 L0 108 L10 126 Z" fill="var(--green)" /></g>' for x in (120, 220, 420, 520))
    dn = "".join(f'<g transform="translate({x} 0)"><line x1="0" y1="20" x2="0" y2="76" stroke="var(--red)" stroke-width="5" />'
                 f'<path d="M-10 70 L0 88 L10 70 Z" fill="var(--red)" /></g>' for x in (120, 220, 420, 520))
    return f"""<svg viewBox="0 0 640 420" width="640" height="420">
          <defs><linearGradient id="{p}-cielo" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stop-color="var(--sky-top)" /><stop offset="1" stop-color="var(--sky-low)" /></linearGradient></defs>
          <rect x="0" y="0" width="640" height="420" fill="#0b1a2a" />
          <rect x="0" y="0" width="640" height="190" fill="url(#{p}-cielo)" />
          <g id="{p}-vel">{vel}</g><g id="{p}-up">{up}</g><g id="{p}-dn">{dn}</g>
          <text x="14" y="32" {M} font-size="28" fill="var(--green)">REAL · DE PERFIL</text>
          {avion_lateral(f"{p}-av", 320, 104, s=0.9)}
          <g id="{p}-fan">{avion_lateral(f"{p}-fx", 320, 104, col="var(--magenta)", s=0.9, linea=True)}</g>
          <g id="{p}-fant"><rect x="372" y="148" width="258" height="36" rx="6" fill="#0b1a2a" opacity="0.85" />
            <text x="382" y="176" {M} font-size="28" fill="var(--magenta)">LO QUE SIENTES</text></g>
          <g id="{p}-alerta"><rect x="10" y="148" width="250" height="36" rx="6" fill="#0b1a2a" opacity="0.9" />
            <text id="{p}-alt" x="20" y="176" {M} font-size="28" fill="var(--red)"></text></g>
          {indicador(p, 110, 290, 84)}
          {altimetro(f"{p}-a", 320, 290, 84)}
          {vario(f"{p}-v", 530, 290, 84)}
          <text x="110" y="412" text-anchor="middle" {M} font-size="28" fill="var(--ink-dim)">ACTITUD</text>
          <text x="320" y="412" text-anchor="middle" {M} font-size="28" fill="var(--ink-dim)">ALTÍMETRO</text>
          <text x="530" y="412" text-anchor="middle" {M} font-size="28" fill="var(--ink-dim)">VARIÓM.</text>
        </svg>"""


def cabeceo(p, grados, t, dur=1.2, ease="power2.inOut", vs=None):
    """Avión real e indicador de actitud en sincronía. grados > 0 = nariz arriba. vs: ángulo de la aguja del variómetro."""
    js = [f'tl.to("#{p}-av", {{ rotation: {-grados}, svgOrigin: "{AV}", duration: {dur}, ease: "{ease}" }}, {t});',
          f'tl.to("#{p}-hz", {{ y: {grados * 2}, duration: {dur}, ease: "{ease}" }}, {t});']
    if vs is not None:
        js.append(f'tl.to("#{p}-v-ag", {{ rotation: {vs}, svgOrigin: "530 290", duration: {dur}, ease: "{ease}" }}, {t});')
    return js


def siente(p, grados, t, dur=0.8, ease="power2.out"):
    """Silueta magenta (lo que sientes). grados > 0 = nariz arriba."""
    return [f'tl.to("#{p}-fx", {{ rotation: {-grados}, svgOrigin: "{AV}", duration: {dur}, ease: "{ease}" }}, {t});']


def alerta(p, texto, t):
    return [f'tl.set("#{p}-alt", {{ textContent: "{texto}" }}, {t});',
            f'tl.to("#{p}-alerta", {{ opacity: 1, duration: 0.3 }}, {t});']


def base(p, t_panel, alt_desde, alt_hasta):
    """Estado inicial del panel lateral: ocultos silueta, corrientes, alerta; altímetro girando durante la escena."""
    return [f'tl.set(["#{p}-fan", "#{p}-fant", "#{p}-up", "#{p}-dn", "#{p}-alerta", "#{p}-vel"], {{ opacity: 0 }}, 0);',
            f'tl.fromTo("#{p}-a-ag", {{ rotation: {alt_desde} }}, {{ rotation: {alt_hasta}, svgOrigin: "320 290", duration: T.fin - ({t_panel}), ease: "none", immediateRender: false }}, {t_panel});',
            f'tl.set("#{p}-a-ag", {{ rotation: {alt_desde}, svgOrigin: "320 290" }}, 0);',
            f'tl.to(["#{p}-fan", "#{p}-fant"], {{ opacity: 1, duration: 0.4 }}, 9999);']


def mostrar_siente(p, t):
    return [f'tl.to(["#{p}-fan", "#{p}-fant"], {{ opacity: 1, duration: 0.4 }}, {t});']


escenas = []

# 0) Gancho: despegue que se siente más empinado
escenas.append(gancho(
    "42", "Somatográvica", "Inversión y ascensor",
    f"""          <defs><linearGradient id="g-cielo" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stop-color="var(--sky-top)" /><stop offset="1" stop-color="var(--sky-low)" /></linearGradient></defs>
          <rect x="0" y="0" width="640" height="340" fill="url(#g-cielo)" />
          <rect x="0" y="270" width="640" height="70" fill="var(--earth)" />
          <g transform="rotate(-10 300 200)">{avion_lateral("g-av", 300, 200, s=0.9)}</g>
          <g id="g-fan"><g transform="rotate(-32 300 200)">{avion_lateral("g-fx", 300, 200, col="var(--magenta)", s=0.9, linea=True)}</g></g>
          <text x="20" y="44" {M} font-size="28" fill="var(--amber)">¿TAN EMPINADO?</text>
          <text x="400" y="320" {M} font-size="28" fill="var(--ink)">DESPEGUE</text>""",
    "Cap. 3 · Vestibular Illusions · págs. 3-6 y 3-7",
    {"ep": "episodio-0.05", "sub": "somatográvica-0.1", "emp": "empinado-0.1"},
    steps=[("pulse", "#g-fan", "T.emp", "300 200")],
    cap=3,
))

# 1) Las tres nacen en los otolitos: Fig. 3-6 original
escenas.append(carta(
    "otolitos", "o", "FIG. 3-6 · OTOLITOS", "Los otolitos",
    {"ini": "tres-0.1", "oto": "otolitos-0.1", "lin": "lineal-0.1", "gra": "gravedad-0.1"},
    [Toma("0", P35, FIG36, marcas=[("T.lin", P35.caja("Accelerating")), ("T.gra", P35.caja("Head tilted back"), "magenta")])],
    notas=[("T.ini", "green", "LAS TRES ILUSIONES", "Nacen en los <b>otolitos</b>: aceleración lineal y gravedad.")],
    fuente="FAA-H-8083-15B · Fig. 3-6",
))

# 2) Somatográvica: acelerar en el despegue → nariz arriba → empujas → picada
escenas.append(carta(
    "somato", "s", "PÁG. 3-6 · SOMATOGRAVIC", "Somatográvica",
    {"ini": "aparece-0.1", "ace": "aceleración-0.1", "des": "despegue-0.1", "cab": "cabeza-0.1", "arr": "arriba-0.1",
     "ref": "referencias-0.1", "emp": "empujar-0.1", "aba": "abajo-0.1", "pic": "picada-0.1"},
    [Toma("0", P36, SOMATO, marcas=[("T.ini", P36.caja("Somatogravic Illusion", n=1)), ("T.ace", P36.caja("rapid acceleration")),
                                     ("T.des+0.3", P36.caja("tilting the"), "magenta")])],
    notas=[("T.ini", "amber", "ACELERACIÓN RÁPIDA", "Como en el <b>despegue</b>."),
           ("T.cab", "magenta", "LO QUE SIENTES", "La <b>nariz muy arriba</b>, sobre todo sin referencias visuales."),
           ("T.emp", "red", "EL ERROR", "Empujas: <b>nariz abajo</b> o incluso <b>en picada</b>.")],
    fuente="FAA-H-8083-15B · pág. 3-6",
    paneles=[("s-dib", lateral("s"), "T.cab-0.4", None)],
    extra_js=[*base("s", "T.cab-0.4", 0, -40)[:3],
              'tl.to("#s-vel", { opacity: 1, duration: 0.4 }, T.cab-0.4);',
              'tl.fromTo("#s-vel", { x: 0 }, { x: -60, duration: 0.5, repeat: 9, ease: "none" }, T.cab-0.4);',
              'tl.set("#s-av", { rotation: -8, svgOrigin: "320 104" }, 0);', 'tl.set("#s-hz", { y: 16 }, 0);',
              'tl.set("#s-fx", { rotation: -8, svgOrigin: "320 104" }, 0);',
              'tl.set("#s-v-ag", { rotation: 25, svgOrigin: "530 290" }, 0);',
              *mostrar_siente("s", "T.arr-0.3"), *siente("s", 30, "T.arr-0.3"),
              *cabeceo("s", -10, "T.emp", 1.4, vs=-30), *alerta("s", "NARIZ ABAJO", "T.aba"),
              *cabeceo("s", -30, "T.pic-0.3", 1.0, vs=-70), *alerta("s", "¡PICADA!", "T.pic")],
))

# 3) Al revés: reducir potencia → nariz abajo → tiras → pérdida
escenas.append(carta(
    "frenar", "f", "PÁG. 3-6 · AL REVÉS", "Al frenar",
    {"ini": "revés-0.1", "pot": "potencia-0.1", "dec": "desaceleración-0.1", "baj": "bajas-0.1", "tir": "tirar-0.1",
     "arr": "arriba-0.1", "per": "pérdida-0.1"},
    [Toma("0", P36, SOMATO, marcas=[("T.pot", P36.caja("rapid deceleration")), ("T.dec", P36.caja("nose-up or stall"), "red")])],
    notas=[("T.ini", "amber", "DESACELERACIÓN BRUSCA", "Reduces la <b>potencia de golpe</b>."),
           ("T.baj", "magenta", "LO QUE SIENTES", "Que <b>bajas la nariz</b>."),
           ("T.tir", "red", "EL ERROR", "Tiras: <b>nariz arriba</b> o incluso <b>pérdida</b>.")],
    fuente="FAA-H-8083-15B · pág. 3-6",
    paneles=[("f-dib", lateral("f"), "T.dec-0.2", None)],
    extra_js=[*base("f", "T.dec-0.2", 0, 30)[:3],
              *mostrar_siente("f", "T.baj-0.3"), *siente("f", -22, "T.baj-0.3"),
              *cabeceo("f", 14, "T.tir", 1.4, vs=35), *alerta("f", "NARIZ ARRIBA", "T.arr"),
              *cabeceo("f", 28, "T.per-0.4", 1.0, vs=20), *alerta("f", "¡PÉRDIDA!", "T.per")],
))

# 4) Inversión: de ascenso a nivelado de golpe → voltereta hacia atrás → empujas → más fuerte
escenas.append(carta(
    "inversion", "i", "PÁG. 3-6 · INVERSION", "Inversión",
    {"ini": "ocurre-0.1", "asc": "ascenso-0.1", "niv": "nivelado-0.1", "est": "estimulan-0.1", "atr": "atrás-0.1",
     "vol": "voltereta-0.1", "emp": "empujas-0.1", "fue": "fuerte-0.1"},
    [Toma("0", P36, INVER, marcas=[("T.ini", P36.caja("Inversion Illusion", n=1)),
                                    ("T.asc-0.6", P36.caja("climb to straight-and-level"))])],
    notas=[("T.ini", "amber", "NIVELAS DE GOLPE", "De <b>ascenso</b> a vuelo recto y nivelado."),
           ("T.atr", "magenta", "LO QUE SIENTES", "Que <b>caes hacia atrás</b>, como una voltereta."),
           ("T.emp", "red", "EL ERROR", "Si empujas de golpe, la ilusión <b>se hace más fuerte</b>.")],
    fuente="FAA-H-8083-15B · pág. 3-6",
    paneles=[("i-dib", lateral("i"), "T.asc-0.2", None)],
    extra_js=[*base("i", "T.asc-0.2", 0, 25)[:3],
              'tl.set("#i-av", { rotation: -15, svgOrigin: "320 104" }, 0);', 'tl.set("#i-hz", { y: 30 }, 0);',
              'tl.set("#i-fx", { rotation: -15, svgOrigin: "320 104" }, 0);',
              'tl.set("#i-v-ag", { rotation: 40, svgOrigin: "530 290" }, 0);',
              *cabeceo("i", 0, "T.niv-0.2", 0.5, "power3.out", vs=0),
              *mostrar_siente("i", "T.atr-0.4"), *siente("i", 70, "T.atr-0.4", 1.4, "power1.inOut"),
              *cabeceo("i", -18, "T.emp", 0.8, "power3.out", vs=-45), *alerta("i", "NARIZ ABAJO", "T.emp+0.3"),
              *siente("i", 140, "T.emp", 1.6, "power1.inOut"),
              'tl.fromTo("#i-fan", { scale: 1 }, { scale: 1.1, svgOrigin: "320 104", duration: 0.3, yoyo: true, repeat: 1 }, T.fue);'],
))

# 5) Ascensor: corriente ascendente → "subes" → empujas; descendente → "bajas" → tiras
escenas.append(carta(
    "ascensor", "a", "PÁG. 3-6 · ELEVATOR", "Ascensor",
    {"ini": "aparece-0.1", "ver": "vertical-0.1", "cor": "corriente@1-0.1", "sub": "subiendo-0.1", "emp": "empujar-0.1",
     "des": "descendente-0.1", "baj": "bajas-0.1", "tir": "tiras-0.1", "arr": "arriba@2-0.1"},
    [Toma("0", P36, ELEV, marcas=[("T.ini", P36.caja("Elevator Illusion", n=1)), ("T.ver", P36.caja("updraft"), "green")])],
    notas=[("T.ini", "green", "CORRIENTE ASCENDENTE", "Aceleración <b>vertical brusca</b> hacia arriba."),
           ("T.sub", "magenta", "SIENTES QUE SUBES", "Y empujas la <b>nariz hacia abajo</b>."),
           ("T.des", "red", "CORRIENTE DESCENDENTE", "Sientes que bajas y <b>tiras: nariz arriba</b>.")],
    fuente="FAA-H-8083-15B · págs. 3-6 y 3-7",
    paneles=[("a-dib", lateral("a"), "T.cor-0.4", None)],
    extra_js=[*base("a", "T.cor-0.4", 0, 0)[:1],
              'tl.to("#a-up", { opacity: 1, duration: 0.4 }, T.cor-0.2);',
              'tl.fromTo("#a-up", { y: 20 }, { y: -10, duration: 0.6, repeat: 4, ease: "none" }, T.cor-0.2);',
              'tl.fromTo("#a-av", { y: 0 }, { y: -26, duration: 1.4, ease: "power2.out" }, T.cor);',
              'tl.to("#a-a-ag", { rotation: 40, svgOrigin: "320 290", duration: 1.4, ease: "power2.out" }, T.cor);',
              'tl.to("#a-v-ag", { rotation: 50, svgOrigin: "530 290", duration: 1.0 }, T.cor);',
              *mostrar_siente("a", "T.sub-0.3"), *siente("a", 20, "T.sub-0.3"),
              'tl.to("#a-fan", { y: -26, duration: 0.01 }, T.sub-0.3);',
              *cabeceo("a", -15, "T.emp", 1.2, vs=-20), *alerta("a", "NARIZ ABAJO", "T.emp+0.4"),
              'tl.to("#a-up", { opacity: 0, duration: 0.3 }, T.des-0.4);', 'tl.to("#a-alerta", { opacity: 0, duration: 0.3 }, T.des-0.4);',
              'tl.to("#a-dn", { opacity: 1, duration: 0.4 }, T.des-0.2);',
              'tl.fromTo("#a-dn", { y: -20 }, { y: 10, duration: 0.6, repeat: 4, ease: "none" }, T.des-0.2);',
              *cabeceo("a", 0, "T.des-0.2", 0.8),
              'tl.to(["#a-av", "#a-fan"], { y: 22, duration: 1.4, ease: "power2.out" }, T.des);',
              'tl.to("#a-a-ag", { rotation: -30, svgOrigin: "320 290", duration: 1.4, ease: "power2.out" }, T.des);',
              'tl.to("#a-v-ag", { rotation: -50, svgOrigin: "530 290", duration: 1.0 }, T.des);',
              *siente("a", -20, "T.baj-0.3"),
              *cabeceo("a", 16, "T.tir", 1.2, vs=30), *alerta("a", "NARIZ ARRIBA", "T.arr")],
))

# 6) Repaso
filas = [("k-1", 14, "var(--amber)", "ACELERAR O FRENAR"), ("k-2", 94, "var(--magenta)", "NIVELAR DE GOLPE"),
         ("k-3", 174, "var(--cyan)", "CORRIENTES DE AIRE"), ("k-4", 254, "var(--green)", "→ MIRA LA ACTITUD")]
escenas.append(contenido(
    "repaso", "k", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "ace": "acelerar-0.1", "niv": "nivelar-0.1", "cor": "corriente-0.1", "com": "comprueba-0.1"},
    [{"kind": "panel", "svg": OSCURO + "".join(
        f'<g id="{i}"><rect x="20" y="{y}" width="600" height="70" rx="10" fill="var(--panel)" stroke="{c}" stroke-width="3" />'
        f'<text x="40" y="{y + 46}" {M} font-size="28" fill="{c}">{t}</text></g>' for i, y, c, t in filas)}],
    [("ENGAÑAN A LOS OTOLITOS", "amber", "Antes de mover los mandos, <b>comprueba la actitud</b>.", "T.ini")],
    ocultos=["#k-1", "#k-2", "#k-3", "#k-4"],
    steps=[("show", "#k-1", "T.ace"), ("show", "#k-2", "T.niv"), ("show", "#k-3", "T.cor"), ("show", "#k-4", "T.com")],
))

escenas.append(cierre("43", "Ilusiones visuales y postura",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="#050d16" stroke="var(--violet)" stroke-width="4" />
        <path d="M40 96 L250 56" stroke="var(--magenta)" stroke-width="4" stroke-dasharray="10 7" />
        {''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="var(--ink)" />' for x, y in [(60, 40), (120, 70), (200, 34), (240, 100)])}
        <text x="290" y="82" {M} font-size="28" fill="var(--violet)">FALSO HORIZONTE</text>""", "visuales-0.1"))

montar(EP, "42", "Factores humanos", escenas)
print("EP42 escenas:", [e[0] for e in escenas])
