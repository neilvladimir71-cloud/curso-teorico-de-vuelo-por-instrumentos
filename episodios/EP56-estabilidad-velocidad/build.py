"""Genera las escenas del EP56 (estabilidad de velocidad: mando normal e inverso) con tools/escena.py y tools/carta.py.
Originales primero: pág. 4-8 (texto y Fig. 4-11) con resaltados; encima de la figura, una bolita ámbar que muestra qué hace
la velocidad en A (vuelve), C (se queda) y B (se escapa). Pantalla dividida (regla 4B) para la causa en la región inversa.
Ejecutar desde la raíz: python episodios/EP56-estabilidad-velocidad/build.py"""
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M, avion_lateral, cielo

EP = "episodios/EP56-estabilidad-velocidad"
PDF = "../curso-vuelo-instrumentos.pdf"
F48 = "FAA-H-8083-15B · pág. 4-8"
P48 = Pagina(EP, "pag4-8", PDF, 84)
BG = "#0b1a2a"
FIG = (30, 404, 282, 600)          # Fig. 4-11
NORM = (30, 340, 282, 412)         # final del texto de mando normal (compensación)
BTXT = (280, 190, 530, 276)        # por qué la región inversa es inestable
XM, YM, KI, KD = 130.0, 542.7, 0.005, 0.00745   # forma aproximada de la curva de la Fig. 4-11 (pt)
XA, XC, XB = 219.3, 136.0, 78.3


def curva_y(x):
    return YM - (KI if x < XM else KD) * (x - XM) ** 2


def svg(cuerpo, h=420):
    return f'<svg viewBox="0 0 640 {h}" width="640" height="{h}"><rect x="0" y="0" width="640" height="{h}" fill="{BG}" />{cuerpo}</svg>'


def txt(x, y, s, col="var(--ink)", anchor="start", id_="", size=28):
    i = f'id="{id_}" ' if id_ else ""
    return f'<text {i}x="{x}" y="{y}" text-anchor="{anchor}" {M} font-size="{size}" fill="{col}">{s}</text>'


def ver(sel, t, dur=0.35):
    return f'tl.fromTo("{sel}", {{ opacity: 0 }}, {{ opacity: 1, duration: {dur} }}, {t});'


def ocultar(*sels):
    return f'tl.set({list(sels)!r}, {{ opacity: 0 }}, 0);'.replace("'", '"')


def bolita(id_, x0):
    return f'<circle id="{id_}" cx="{x0}" cy="{curva_y(x0):.1f}" r="4.6" fill="#ffb020" stroke="#05080b" stroke-width="1" />'


def rodar(id_, x0, pasos):
    """pasos: [(t, x_destino, duración, ease)] → la bolita #id_ rueda por la curva de la Fig. 4-11 (determinista, por proxy)."""
    v = id_.replace("-", "_")
    js = [f'const {v} = {{ x: {x0} }}; const {v}_u = () => {{ const c = document.querySelector("#{id_}"); '
          f'const y = {YM} - ({v}.x < {XM} ? {KI} : {KD}) * ({v}.x - {XM}) ** 2; c.setAttribute("cx", {v}.x); c.setAttribute("cy", y); }};']
    for t, x, dur, ease in pasos:
        js.append(f'tl.to({v}, {{ x: {x}, duration: {dur}, ease: "{ease}", onUpdate: {v}_u }}, {t});')
    return js


escenas = []

# 0) Gancho: curva con los tres puntos A, C y B
pts = " ".join(f"{x},{300 - 0.0036 * (x - 300) ** 2:.1f}" for x in range(60, 581, 20))
g = (f'<polyline points="{pts}" fill="none" stroke="var(--red)" stroke-width="6" />'
     + "".join(f'<g id="g-{k}"><circle cx="{x}" cy="{300 - 0.0036 * (x - 300) ** 2:.1f}" r="14" fill="var(--amber)" stroke="#1b2a3a" stroke-width="3" />'
               + txt(x, 300 - 0.0036 * (x - 300) ** 2 - 26, k.upper(), "#1b2a3a", "middle", size=34) + "</g>"
               for k, x in (("b", 130), ("c", 300), ("a", 500)))
     + txt(320, 46, "¿Y SI PIERDES VELOCIDAD?", "#1b2a3a", "middle"))
escenas.append(gancho(
    "56", "Estabilidad de velocidad", "Mando normal e inverso", g,
    "Cap. 4 · Speed Stability · pág. 4-8 · Fig. 4-11",
    {"ep": "episodio-0.05", "sub": "estabilidad-0.2", "dep": "depende-0.2"},
    steps=[("raw", 'tl.fromTo(["#g-a", "#g-c", "#g-b"], { opacity: 0.25 }, { opacity: 1, duration: 0.3, stagger: 0.35 }, T.dep);')],
    cap=4,
))

# 1) La figura: tres puntos (Fig. 4-11 original)
escenas.append(carta(
    "figura", "f", "FIG. 4-11 · ESTABILIDAD", "La gráfica",
    {"gra": "gráfica-0.2", "pun": "puntos-0.2", "nor": "normal-0.3", "pla": "plana-0.3", "inv": "inverso-0.3"},
    [Toma("0", P48), Toma("T.gra", P48, FIG, zmax=2.4, marcas=[("T.nor", (208, 466, 222, 485), "green"),
                                                                ("T.pla", (129, 523, 143, 541), "cyan"),
                                                                ("T.inv", (72, 530, 86, 548), "amber")])],
    notas=[("T.pun", "cyan", "TRES PUNTOS", "<b>A</b>: región normal · <b>C</b>: parte plana · <b>B</b>: región inversa.")],
    fuente=F48,
))

# 2) Punto A: estable (la bolita se aparta y vuelve sola)
escenas.append(carta(
    "puntoA", "a", "FIG. 4-11 · PUNTO A", "Punto A: estable",
    {"emp": "empecemos-0.2", "niv": "nivelado-0.2", "sub": "sube@1-0.1", "fal": "falta-0.2", "vue": "volver-0.2",
     "baj": "baja@1-0.1", "sob": "sobra-0.2", "rec": "recuperarla-0.4", "est": "estable-0.3"},
    [Toma("0", P48, FIG, zmax=2.4, marcas=[("T.fal", (242, 457, 269, 482), "red"), ("T.sob", (165, 484, 197, 509), "cyan")])],
    notas=[("T.niv", "cyan", "RECTO Y NIVELADO", "Sustentación = peso · potencia puesta = <b>potencia necesaria</b>."),
           ("T.sub", "red", "SI LA VELOCIDAD SUBE", "<b>Falta potencia</b> → vuelve a su velocidad."),
           ("T.baj", "cyan", "SI LA VELOCIDAD BAJA", "<b>Sobra potencia</b> → acelera y la recupera. <b>ESTABLE</b>.")],
    fuente=F48,
    sobre={"pag4-8": bolita("a-dot", XA)},
    extra_js=rodar("a-dot", XA, [("T.sub", XA + 20, 0.8, "power2.out"), ("T.vue", XA, 1.2, "power2.inOut"),
                                  ("T.baj", XA - 22, 0.8, "power2.out"), ("T.rec", XA, 1.2, "power2.inOut")]),
))

# 3) Compensado: la tendencia se refuerza (texto original)
escenas.append(carta(
    "compensado", "k", "PÁG. 4-8 · COMPENSADO", "Bien compensado",
    {"com": "compensado@1-0.3", "ref": "refuerza-0.3", "est": "estabilidad-0.2"},
    [Toma("0", P48, NORM, zmax=2.4, marcas=[("T.com", (36, 358, 276, 382), "green"), ("T.est", (36, 383, 276, 407), "cyan")])],
    notas=[("T.com", "green", "COMPENSACIÓN", "Mantenerlo <b>compensado</b> refuerza esa tendencia."),
           ("T.est", "cyan", "ESTABILIDAD DEL AVIÓN", "Lo regresa a la velocidad <b>en que lo compensaste</b>.")],
    fuente=F48,
))

# 4) Punto C: estabilidad neutra (la bolita se queda donde la dejas)
escenas.append(carta(
    "puntoC", "c", "FIG. 4-11 · PUNTO C", "Punto C: neutro",
    {"pla": "plana-0.2", "cam": "cambias-0.1", "cas": "casi@2-0.2", "que": "queda-0.2", "neu": "neutra-0.3"},
    [Toma("0", P48, FIG, zmax=2.4, marcas=[("T.cas", (174, 530, 264, 556), "cyan")])],
    notas=[("T.pla", "cyan", "PARTE PLANA DE LA CURVA", "Un pequeño cambio casi <b>no crea exceso ni déficit</b>."),
           ("T.que", "green", "ESTABILIDAD NEUTRA", "El avión <b>se queda</b> en la nueva velocidad.")],
    fuente=F48,
    sobre={"pag4-8": bolita("c-dot", XC)},
    extra_js=rodar("c-dot", XC, [("T.cam", XC + 14, 0.9, "power2.out")]),
))

# 5) Punto B: inestable (la bolita se escapa cada vez más)
escenas.append(carta(
    "puntoB", "b", "FIG. 4-11 · PUNTO B", "Punto B: inestable",
    {"inv": "inversa-0.2", "ace": "aceleras-0.1", "sob": "sobra-0.2", "pie": "pierdes-0.1", "fal": "falta-0.2",
     "fre": "frenando-0.2", "agr": "agranda-0.3"},
    [Toma("0", P48, FIG, zmax=2.4, marcas=[("T.sob", (96, 516, 127, 541), "cyan"), ("T.fal", (51, 491, 79, 515), "red")])],
    notas=[("T.ace", "cyan", "SI ACELERAS UN POCO", "<b>Sobra potencia</b> → acelera <b>todavía más</b>."),
           ("T.pie", "red", "SI PIERDES UN POCO", "<b>Falta potencia</b> → sigue frenando <b>cada vez más</b>.")],
    fuente=F48,
    sobre={"pag4-8": bolita("b-dot", XB)},
    extra_js=rodar("b-dot", XB, [("T.ace", 122, 1.8, "power2.in"), ("T.pie-0.3", XB, 0.3, "power1.out"),
                                  ("T.fre", 64, 1.6, "power2.in")]),
))

# 6) Por qué: AOA alto → más resistencia inducida (pantalla dividida) + texto original
CY = 336
asi = (f'<circle cx="320" cy="{CY}" r="74" fill="#0a0f14" /><circle cx="320" cy="{CY}" r="74" fill="none" stroke="#3b4652" stroke-width="7" />'
       + "".join(f'<line x1="320" y1="{CY - 70}" x2="320" y2="{CY - 58}" stroke="var(--ink)" stroke-width="3" transform="rotate({a} 320 {CY})" />'
                 for a in range(-120, 150, 30))
       + f'<g id="p-asi"><path d="M316 {CY + 10} L320 {CY - 60} L324 {CY + 10} Z" fill="var(--ink)" /></g><circle cx="320" cy="{CY}" r="6" fill="var(--ink)" />'
       + txt(120, CY + 10, "VEL", "var(--cyan)", "middle") + txt(520, CY + 10, "↓ cada vez", "var(--red)", "middle") + txt(520, CY + 46, "más rápido", "var(--red)", "middle"))
causa = svg(cielo(640, 236, "p-cl")
            + avion_lateral("p-av", 360, 130, "#16222e", 0.95)
            + f'<g id="p-dr"><line x1="200" y1="130" x2="80" y2="130" stroke="var(--red)" stroke-width="9" stroke-linecap="round" />'
              f'<path d="M92 114 L66 130 L92 146 Z" fill="var(--red)" /></g>'
            + txt(196, 186, "RESISTENCIA INDUCIDA", "var(--red)", "middle", size=28)
            + txt(500, 50, "AOA ALTO", "var(--amber)", "middle")
            + f'<rect x="0" y="236" width="640" height="184" fill="{BG}" />' + asi)
escenas.append(carta(
    "porque", "p", "PÁG. 4-8 · LA CAUSA", "¿Por qué?",
    {"baj": "baja-0.2", "alt": "alto-0.3", "ind": "inducida-0.2", "cre": "crece-0.2", "gan": "inestabilidad-0.2", "man": "manual-0.3"},
    [Toma("0", P48, BTXT, zmax=2.4, marcas=[("T.cre+0.9", (285, 245, 525, 269), "red"), ("T.gan", (285, 220, 525, 257), "amber")])],
    notas=[("T.alt", "red", "A BAJA VELOCIDAD", "Ángulo de ataque <b>alto</b> → la resistencia <b>inducida</b> crece."),
           ("T.gan", "amber", "LE GANA", "Esa inestabilidad le gana a la <b>estabilidad natural</b> del avión."),
           ("T.man", "cyan", "AVIÓN Y HELICÓPTERO", "El manual <b>no los compara</b> en esta sección.")],
    fuente=F48,
    paneles=[("p-dib", causa, "T.baj-0.3", "T.cre+0.6")],
    extra_js=[ocultar("#p-dib"),
              'tl.to("#p-av", { rotation: -14, svgOrigin: "360 130", duration: 0.8, ease: "power2.inOut" }, T.baj);',
              'tl.from("#p-dr", { scaleX: 0.3, svgOrigin: "200 130", duration: 1.0, ease: "power2.out" }, T.ind);',
              f'tl.fromTo("#p-asi", {{ rotation: 30 }}, {{ rotation: -80, svgOrigin: "320 {CY}", duration: 2.2, ease: "power2.in" }}, T.alt);'],
))

# 7) Repaso: A vuelve, C se queda, B se escapa
pr = " ".join(f"{x},{300 - 0.0034 * (x - 300) ** 2:.1f}" for x in range(60, 581, 20))
rep = (f'<rect x="0" y="0" width="640" height="340" fill="{BG}" />'
       f'<polyline points="{pr}" fill="none" stroke="var(--red)" stroke-width="6" />'
       + "".join(f'<g id="q-{k}"><circle cx="{x}" cy="{300 - 0.0034 * (x - 300) ** 2:.1f}" r="12" fill="var(--amber)" />'
                 + txt(x - 60 if k == "a" else x, ty, lab, col, "middle") + "</g>"
                 for k, x, ty, lab, col in (("a", 500, 60, "A: VUELVE", "var(--green)"), ("c", 300, 250, "C: SE QUEDA", "var(--cyan)"),
                                            ("b", 190, 60, "B: SE ESCAPA", "var(--red)"))))
escenas.append(contenido(
    "repaso", "q", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "c": "queda-0.2", "b": "pierdes-0.2", "des": "descuida-0.3"},
    [{"kind": "panel", "svg": rep}],
    [("EN LA REGIÓN INVERSA", "red", "La velocidad <b>no se descuida</b>.", "T.b+0.4")],
    steps=[("raw", ocultar("#q-c", "#q-b")), ("show", "#q-c", "T.c"), ("show", "#q-b", "T.b")],
))

escenas.append(cierre("57", "Compensación y baja velocidad",
    f'        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--amber)" stroke-width="4" />\n'
    f'        {txt(320, 82, "TRIM · FLAPS · VÓRTICES", "var(--amber)", "middle")}', "compensación-0.1"))

montar(EP, "56", "Aerodinámica", escenas)
print("EP56 escenas:", [e[0] for e in escenas])
