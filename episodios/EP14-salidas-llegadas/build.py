"""Genera las escenas del EP14 con tools/escena.py. Ejecutar desde la raíz: python episodios/EP14-salidas-llegadas/build.py"""
import sys
sys.path.insert(0, "tools")
from escena import contenido, gancho, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP14-salidas-llegadas"
INK = 'fill="var(--chart-ink)"'
F = 'font-family="Inter, sans-serif"'
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'
GRIS = 'fill="#5b5b57"'


def fix(x, y, nombre, dy=-18):
    return (f'<polygon points="{x},{y - 14} {x + 13},{y + 9} {x - 13},{y + 9}" {INK} />'
            f'<text x="{x}" y="{y + dy}" text-anchor="middle" {F} font-weight="700" font-size="28" {INK}>{nombre}</text>')


escenas = []

escenas.append(gancho(
    "14", "Salidas y llegadas", "TPP · ODP · SID · STAR",
    f"""          <rect x="0" y="0" width="640" height="340" fill="url(#gk-sky)" />
          <defs><linearGradient id="gk-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d2a44" /><stop offset="1" stop-color="#1d4e6b" /></linearGradient></defs>
          <rect x="0" y="292" width="640" height="48" fill="#3f5a2a" />
          <rect x="30" y="286" width="230" height="12" fill="#2a2f33" />
          <path d="M470 292 L486 150 L502 292 Z" fill="var(--red)" />
          <circle cx="486" cy="146" r="7" fill="var(--amber)" />
          <path id="g-ruta" d="M150 286 Q300 270 380 170 T620 40" stroke="var(--magenta)" stroke-width="6" fill="none" stroke-dasharray="14 8" />
          <text x="626" y="326" text-anchor="end" {M} font-size="28" fill="#e9eef2">Esquema</text>""",
    "Cap. 1 · DP y STAR · pág. 1-11 a 1-12",
    {"obs": "obstáculo-0.1", "ep": "episodio-0.05", "sub": "procedimientos-0.1"},
    steps=[("pulse", "#g-ruta", "T.obs", "380 170")],
))

RAIZ = "referencias/cartas-2612/"
IL7 = Pagina(EP, "il7", RAIZ + "KORL-00305il7.pdf")
NY = Pagina(EP, "nytes", RAIZ + "KORL-00305nytes.pdf")
MN = Pagina(EP, "minee", RAIZ + "KORL-00571minee.pdf")
MC = Pagina(EP, "minee2", RAIZ + "KORL-00571minee_c.pdf")
TO = Pagina(EP, "to", RAIZ + "KORL-se3to.pdf", pagina=27)
FTE = "KORL · d-TPP 2612"

# 1) TPP: el volumen regional (SE-3) y lo que trae
escenas.append(carta(
    "tpp", "t", "TERMINAL PROCEDURES", "El TPP",
    {"ruta": "ruta-0.2", "pub": "publicación-0.1", "cuad": "cuadernillos-0.1", "apr": "aproximaciones-0.1",
     "lleg": "llegadas-0.1", "sal": "salida-0.1", "diag": "diagramas-0.1"},
    [Toma("0", IL7),
     Toma("T.cuad", IL7, (3, 228, 15, 398), rot=-90, marcas=[("T.cuad+0.8", IL7.une(IL7.caja("SE-3"), IL7.caja("24 DEC 2026")))]),
     Toma("T.apr", IL7),
     Toma("T.lleg", MN),
     Toma("T.sal", NY),
     Toma("T.diag", IL7, (256, 357, 376, 492))],
    [("T.ruta", "cyan", "EN RUTA → TERMINAL", "Cerca del aeropuerto te guía el <b>TPP</b>."),
     ("T.pub", "red", "ACTUALIZACIÓN", "Lo edita hoy la <b>FAA AIS</b> (antes AeroNav Products)."),
     ("T.cuad", "amber", "UN CUADERNILLO POR REGIÓN", "<b>SE-3</b>: sureste, vigente 26 NOV – 24 DIC 2026."),
     ("T.apr", "green", "APROXIMACIONES (IAP)", "ILS or LOC RWY 7 · Orlando Executive."),
     ("T.lleg", "magenta", "LLEGADAS (STAR)", "<b>MINEE SIX</b> ARRIVAL."),
     ("T.sal", "cyan", "SALIDAS (DP)", "<b>NYTES TWO</b> DEPARTURE (RNAV)."),
     ("T.diag", "amber", "DIAGRAMAS DE AEROPUERTO", "Aquí, el croquis de la IAP; el TPP trae <b>uno completo</b>.")],
    fuente=FTE,
))

# 2) ODP (texto, mínimos de despegue) y SID (gráfica)
ODP = (20, 158, 160, 212)
escenas.append(carta(
    "dp", "p", "PROCEDIMIENTOS DE SALIDA", "ODP o SID",
    {"tipos": "tipos-0.1", "odp": "obstáculos@1-0.1", "sid": "sid@1-0.1", "prot": "protegen-0.1", "texto": "texto-0.1",
     "graf": "gráfica-0.1", "noche": "noche-0.3", "odpsin": "un@1-0.1", "sidreq": "pero-0.1"},
    [Toma("0", TO),
     Toma("T.odp-0.3", TO, ODP, marcas=[("T.odp+0.4", TO.une(TO.caja("ORLANDO EXEC (ORL)"), TO.caja("TAKEOFF MINIMUMS AND (OBSTACLE)"))),
                                       ("T.odp+1.8", TO.une(TO.caja("DEPARTURE PROCEDURE:"), TO.caja("climb heading 317")), "cyan")]),
     Toma("T.sid", NY, marcas=[("T.sid+0.5", NY.caja("NYTES TWO DEPARTURE"), "magenta")]),
     Toma("T.graf", NY, (60, 130, 320, 270), marcas=[("T.graf+0.6", (110, 160, 262, 262), "magenta")]),
     Toma("T.sidreq", NY, (14, 28, 200, 50), marcas=[("T.sidreq+0.4", NY.caja("NYTES TWO DEPARTURE"), "red")])],
    [("T.tipos", "cyan", "DOS TIPOS", "<b>ODP</b>: por obstáculos. <b>SID</b>: salida normalizada."),
     ("T.odp", "amber", "ODP EN TEXTO · KORL", "<b>Rwy 25</b>: rumbo 253° a 700; <b>Rwy 31</b>: 317° a 600."),
     ("T.sid", "magenta", "SID · NYTES TWO", "Salida normalizada <b>en forma gráfica</b>."),
     ("T.prot", "green", "LOS DOS", "Te protegen en IMC y <b>reducen comunicaciones y demoras</b>."),
     ("T.texto", "amber", "TEXTO, GRÁFICA O AMBAS", "Todos te sacan con seguridad <b>a la ruta</b>."),
     ("T.graf", "magenta", "SID GRÁFICA · NYTES TWO", "073° a 620 y directo a <b>NYTES</b> a 1500 o menos."),
     ("T.noche", "magenta", "RECOMENDADO", "De noche o con mal tiempo: <b>solicita y vuela uno</b>."),
     ("T.odpsin", "cyan", "ODP", "Sin autorización si <b>no te asignan SID ni vectores</b>."),
     ("T.sidreq", "red", "SID", "<b>Siempre</b> requiere autorización del control.")],
    fuente=FTE,
))

# 3) Tres condiciones (diagrama) → gradiente mayor publicado (SID real) → dónde están los ODP (TPP real)
DIAG = """<svg viewBox="0 0 640 340" width="640" height="420" preserveAspectRatio="xMidYMid meet">          <defs><linearGradient id="m-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d2a44" /><stop offset="1" stop-color="#173b55" /></linearGradient></defs>
          <rect x="0" y="0" width="640" height="340" fill="url(#m-sky)" />
          <rect x="0" y="290" width="640" height="50" fill="#3f5a2a" />
          <rect x="20" y="284" width="190" height="12" fill="#2a2f33" />
          <text x="115" y="328" text-anchor="middle" font-family="Inter, sans-serif" font-size="28" fill="#e9eef2">pista</text>
          <path id="m-ruta" d="M90 286 L210 266 L600 40" stroke="var(--magenta)" stroke-width="6" fill="none" />
          <g id="m-35"><line x1="210" y1="266" x2="210" y2="290" stroke="var(--amber)" stroke-width="4" />
            <text x="222" y="256" font-family="JetBrains Mono, monospace" font-weight="700" font-size="28" fill="var(--amber)">35 ft</text></g>
          <g id="m-400"><line x1="0" y1="170" x2="640" y2="170" stroke="var(--cyan)" stroke-width="3" stroke-dasharray="10 8" />
            <text x="20" y="160" font-family="JetBrains Mono, monospace" font-weight="700" font-size="28" fill="var(--cyan)">400 ft</text>
            <path d="M376 170 Q410 120 470 130" stroke="var(--green)" stroke-width="5" fill="none" />
            <polygon points="470,116 492,132 466,144" fill="var(--green)" /></g>
          <g id="m-200"><path d="M420 200 H540 V130" stroke="var(--amber)" stroke-width="3" fill="none" />
            <text x="548" y="226" text-anchor="middle" font-family="JetBrains Mono, monospace" font-weight="700" font-size="28" fill="var(--amber)">200 ft/NM</text></g>
          <g id="m-vec"><rect x="20" y="20" width="270" height="52" rx="10" fill="var(--red)" />
            <text x="155" y="56" text-anchor="middle" font-family="JetBrains Mono, monospace" font-weight="700" font-size="28" fill="#ffffff">VECTORES ATC</text></g></svg>"""
escenas.append(carta(
    "margen", "m", "FRANQUEAMIENTO", "Tres condiciones",
    {"ini": "garantizan-0.3", "cruz": "cruzas-0.1", "subes": "subes-0.1", "asc": "asciendes-0.1", "grad": "gradiente@1-0.1",
     "si": "si@2-0.1", "vect": "vectores-0.1", "los": "los-0.1", "sid": "sid-0.1"},
    [Toma("0", NY),
     Toma("T.grad-0.4", NY, (40, 396, 260, 424), marcas=[("T.grad+0.5", NY.une(NY.caja("Rwy 7: Standard"), NY.caja("620.")))]),
     Toma("T.los", TO, (20, 14, 270, 40), marcas=[("T.los+0.6", TO.caja("TAKEOFF MINS"))]),
     Toma("T.sid", TO, ODP, directo=False, marcas=[("T.sid+0.3", TO.caja("TAKEOFF MINIMUMS AND (OBSTACLE)"))])],
    [("T.ini", "cyan", "TRES CONDICIONES", "Si las cumples, tienes <b>franqueamiento de obstáculos</b>."),
     ("T.cruz", "amber", "1 · FIN DE PISTA", "La cruzas a <b>35 ft AGL</b> como mínimo."),
     ("T.subes", "amber", "2 · ANTES DE VIRAR", "Subes a <b>400 ft</b> sobre el aeropuerto."),
     ("T.asc", "amber", "3 · GRADIENTE", "Mínimo <b>200 ft/NM</b> hasta la altitud asignada."),
     ("T.grad", "red", "GRADIENTE MAYOR · NYTES TWO", "Rwy 7: <b>500 ft/NM</b> hasta 620 ft."),
     ("T.si", "red", "CON VECTORES", "Ese gradiente <b>se sigue exigiendo</b>."),
     ("T.los", "green", "ODP EN TEXTO", "En la sección <b>TAKEOFF MINS</b> del TPP."),
     ("T.sid", "magenta", "SID", "Después de las <b>aproximaciones</b> de cada aeropuerto.")],
    fuente="",
    paneles=[("m-diag", DIAG, None, "T.grad-0.6")],
    extra_js=[
        'tl.fromTo(["#m-ruta", "#m-35", "#m-400", "#m-200", "#m-vec"], { opacity: 0 }, { opacity: 0, duration: 0.01 }, 0);',
        'tl.to("#m-ruta", { opacity: 1, duration: 0.35 }, T.ini);',
        'tl.to("#m-35", { opacity: 1, duration: 0.35 }, T.cruz);',
        'tl.to("#m-400", { opacity: 1, duration: 0.35 }, T.subes);',
        'tl.to("#m-200", { opacity: 1, duration: 0.35 }, T.asc);',
    ],
))

# 4) STAR real: MINEE SIX (se gira como el piloto) y su descripción en texto
escenas.append(carta(
    "star", "s", "LLEGADAS NORMALIZADAS", "La STAR",
    {"star": "star@1-0.1", "fijo": "fijo-0.1", "si": "si@1-0.1", "esc": "escribe-0.1", "aun": "aun-0.1",
     "ocu": "ocupado-0.3", "cop": "copies-0.1", "alf": "aparecen-0.3"},
    [Toma("0", MN, marcas=[("0.6", MN.caja("MINEE SIX ARRIVAL"), "magenta")]),
     Toma("T.star", MN, (14, 46, 372, 548), rot=90),
     Toma("T.fijo", MN, (36, 100, 186, 196), rot=90, marcas=[("T.fijo+0.6", MN.caja("UNITY"), "magenta"),
                                                          ("T.fijo+1.2", MN.une(MN.caja("ORLANDO", n=3), MN.caja("112.2"), MN.caja("Chan 59")))]),
     Toma("T.esc", MN, None, rot=90),
     Toma("T.cop", MC, (30, 66, 372, 212), marcas=[("T.cop+0.6", MC.une(MC.caja("BOXKR TRANSITION"), MC.caja("ORL VORTAC.")))])],
    [("T.star", "magenta", "STAR · MINEE SIX", "De la <b>estructura en ruta</b> a un fijo del área terminal."),
     ("T.fijo", "magenta", "FIN DE LA STAR", "UNITY → <b>ORL VORTAC</b>: desde aquí, la aproximación."),
     ("T.esc", "red", "SIN LA CARTA", "Escribe <b>NO STAR</b> en el plan de vuelo."),
     ("T.ocu", "amber", "AUN ASÍ", "El ATC puede darte la ruta y pedirte <b>copiar el texto</b>."),
     ("T.alf", "cyan", "EN EL TPP", "En <b>orden alfabético</b>, al principio de cada cuadernillo.")],
    fuente=FTE,
))

escenas.append(cierre("15", "La carta de aproximación",
    f"""        <rect x="20" y="10" width="240" height="120" fill="#f4efe1" stroke="var(--cyan)" stroke-width="4" />
        <path d="M40 40 H240 M40 70 H200" stroke="#5b5b57" stroke-width="4" />
        <path d="M40 112 L150 112 L230 82" stroke="var(--magenta)" stroke-width="4" fill="none" />
        <rect x="300" y="10" width="260" height="120" rx="14" fill="#0b1218" stroke="var(--amber)" stroke-width="4" />
        <text x="430" y="82" text-anchor="middle" {M} font-size="34" fill="var(--amber)">IAP</text>""", "carta-0.1"))

montar(EP, "14", "DP Y STAR", escenas)
print("EP14 escenas:", [e[0] for e in escenas])
