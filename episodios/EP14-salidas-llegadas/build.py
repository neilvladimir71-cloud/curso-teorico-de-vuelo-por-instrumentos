"""Genera las escenas del EP14 con tools/escena.py. Ejecutar desde la raíz: python episodios/EP14-salidas-llegadas/build.py"""
import sys
sys.path.insert(0, "tools")
from escena import contenido, gancho, cierre, montar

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

escenas.append(contenido(
    "tpp", "t", "TERMINAL PROCEDURES", "El cuadernillo TPP",
    {"ruta": "ruta-0.2", "pub": "publicación-0.1", "cuad": "cuadernillos-0.1", "apr": "aproximaciones-0.1",
     "lleg": "llegadas-0.1", "sal": "salida-0.1", "diag": "diagramas-0.1"},
    [{"svg": f"""          <rect x="44" y="24" width="250" height="296" fill="#1d4e6b" stroke="var(--chart-ink)" stroke-width="3" />
          <text x="169" y="76" text-anchor="middle" {F} font-weight="700" font-size="28" fill="#ffffff">U.S. TERMINAL</text>
          <text x="169" y="110" text-anchor="middle" {F} font-weight="700" font-size="28" fill="#ffffff">PROCEDURES</text>
          <rect x="84" y="140" width="170" height="60" fill="#ffffff" />
          <text x="169" y="182" text-anchor="middle" {M} font-size="34" {INK}>SC-3</text>
          <text x="169" y="250" text-anchor="middle" {F} font-size="28" fill="#ffffff">Volumen</text>
          <text x="169" y="284" text-anchor="middle" {F} font-size="28" fill="#ffffff">regional</text>
          <g id="t-a"><rect x="330" y="24" width="290" height="50" rx="8" fill="var(--green)" /><text x="346" y="58" {M} font-size="28" fill="#05080b">IAP · aproxim.</text></g>
          <g id="t-s"><rect x="330" y="86" width="290" height="50" rx="8" fill="var(--magenta)" /><text x="346" y="120" {M} font-size="28" fill="#ffffff">STAR · llegadas</text></g>
          <g id="t-d"><rect x="330" y="148" width="290" height="50" rx="8" fill="var(--cyan)" /><text x="346" y="182" {M} font-size="28" fill="#05080b">DP · salidas</text></g>
          <g id="t-g"><rect x="330" y="210" width="290" height="50" rx="8" fill="var(--amber)" /><text x="346" y="244" {M} font-size="28" fill="#05080b">APD · diagramas</text></g>
          <text x="626" y="312" text-anchor="end" {M} font-size="28" fill="#c2410c">ACTUALIZ.: FAA AIS</text>"""}],
    [("EN RUTA → TERMINAL", "cyan", "Cerca del aeropuerto te guía el <b>TPP</b>.", "T.ruta"),
     ("ACTUALIZACIÓN", "red", "Lo edita hoy la <b>FAA AIS</b> (antes AeroNav Products).", "T.pub"),
     ("TPP · CUADERNILLOS", "amber", "Uno por región, con <b>todos los procedimientos</b>.", "T.cuad")],
    ocultos=["#t-a", "#t-s", "#t-d", "#t-g"],
    steps=[("show", "#t-a", "T.apr"), ("show", "#t-s", "T.lleg"), ("show", "#t-d", "T.sal"), ("show", "#t-g", "T.diag")],
))

escenas.append(contenido(
    "dp", "p", "PROCEDIMIENTOS DE SALIDA", "ODP o SID",
    {"tipos": "tipos-0.1", "odp": "obstáculos@1-0.1", "sid": "sid@1-0.1", "prot": "protegen-0.1", "texto": "texto-0.1",
     "graf": "gráfica-0.1", "noche": "noche-0.3", "odpsin": "un@1-0.1", "sidreq": "pero-0.1"},
    [{"kind": "panel", "fin": "T.texto-0.3", "svg": f"""          <g id="p-odp"><rect x="30" y="40" width="270" height="200" rx="14" fill="#0b1218" stroke="var(--cyan)" stroke-width="4" />
            <text x="165" y="110" text-anchor="middle" {M} font-size="44" fill="var(--cyan)">ODP</text>
            <text x="165" y="160" text-anchor="middle" {F} font-size="28" fill="#e9eef2">salida por</text>
            <text x="165" y="196" text-anchor="middle" {F} font-size="28" fill="#e9eef2">obstáculos</text></g>
          <g id="p-sid"><rect x="340" y="40" width="270" height="200" rx="14" fill="#0b1218" stroke="var(--magenta)" stroke-width="4" />
            <text x="475" y="110" text-anchor="middle" {M} font-size="44" fill="var(--magenta)">SID</text>
            <text x="475" y="160" text-anchor="middle" {F} font-size="28" fill="#e9eef2">salida</text>
            <text x="475" y="196" text-anchor="middle" {F} font-size="28" fill="#e9eef2">normalizada</text></g>
          <g id="p-pro"><rect x="140" y="262" width="360" height="56" rx="10" fill="var(--green)" />
            <text x="320" y="300" text-anchor="middle" {M} font-size="28" fill="#05080b">IMC · obstáculos</text></g>"""},
     {"t": "T.texto", "svg": f"""          <text x="24" y="32" {M} font-size="28" {INK}>ADA, OK</text>
          <text x="24" y="62" {M} font-size="28" {INK}>ADA MUNI (ADH)</text>
          <text x="24" y="92" {F} font-size="28" {GRIS}>AMDT 3  09127 (FAA)</text>
          <g id="p-tom"><text x="24" y="126" {F} font-weight="700" font-size="28" {INK}>TAKE-OFF MINIMUMS: Rwy 13,</text>
            <text x="24" y="156" {F} font-size="28" {INK}>300-1¼ or std. w/ min. climb of</text>
            <text x="24" y="186" {F} font-size="28" {INK}>307' per NM to 1300.</text></g>
          <g id="p-dep"><text x="24" y="220" {F} font-weight="700" font-size="28" {INK}>DEPARTURE PROCEDURE: Rwy 17,</text>
            <text x="24" y="250" {F} font-size="28" {INK}>climb heading 174° to 1600 before</text>
            <text x="24" y="280" {F} font-size="28" {INK}>proceeding on course.</text></g>
          <text x="626" y="330" text-anchor="end" {M} font-size="28" fill="#c2410c">Fig. 1-8 · no vigente</text>"""}],
    [("DOS TIPOS", "cyan", "<b>ODP</b>: por obstáculos. <b>SID</b>: salida normalizada.", "T.tipos"),
     ("LOS DOS", "green", "Te protegen de obstáculos en IMC y <b>reducen comunicaciones y demoras</b>.", "T.prot"),
     ("ODP REAL EN TEXTO", "amber", "Ejemplo del manual: mínimos de despegue y <b>procedimiento de salida</b>.", "T.texto"),
     ("RECOMENDADO", "magenta", "De noche o con mal tiempo: <b>solicita y vuela uno</b>.", "T.noche"),
     ("ODP", "cyan", "Sin autorización si <b>no te asignan SID ni vectores</b>.", "T.odpsin"),
     ("SID", "red", "<b>Siempre</b> requiere autorización del control.", "T.sidreq")],
    ocultos=["#p-pro"],
    steps=[("pulse", "#p-odp", "T.odp", "165 140"), ("pulse", "#p-sid", "T.sid", "475 140"), ("show", "#p-pro", "T.prot"),
           ("pulse", "#p-tom", "T.texto+1.4", "200 156"), ("pulse", "#p-dep", "T.graf+1.5", "220 250")],
))

escenas.append(contenido(
    "margen", "m", "FRANQUEAMIENTO", "Tres condiciones",
    {"ini": "garantizan-0.3", "cruz": "cruzas-0.1", "subes": "subes-0.1", "asc": "asciendes-0.1", "grad": "gradiente@1-0.1",
     "si": "si@2-0.1", "vect": "vectores-0.1", "los": "los-0.1", "sid": "sid-0.1"},
    [{"kind": "panel", "fin": "T.los-0.3", "svg": f"""          <defs><linearGradient id="m-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d2a44" /><stop offset="1" stop-color="#173b55" /></linearGradient></defs>
          <rect x="0" y="0" width="640" height="340" fill="url(#m-sky)" />
          <rect x="0" y="290" width="640" height="50" fill="#3f5a2a" />
          <rect x="20" y="284" width="190" height="12" fill="#2a2f33" />
          <text x="115" y="328" text-anchor="middle" {F} font-size="28" fill="#e9eef2">pista</text>
          <path id="m-ruta" d="M90 286 L210 266 L600 40" stroke="var(--magenta)" stroke-width="6" fill="none" />
          <g id="m-35"><line x1="210" y1="266" x2="210" y2="290" stroke="var(--amber)" stroke-width="4" />
            <text x="222" y="256" {M} font-size="28" fill="var(--amber)">35 ft</text></g>
          <g id="m-400"><line x1="0" y1="170" x2="640" y2="170" stroke="var(--cyan)" stroke-width="3" stroke-dasharray="10 8" />
            <text x="20" y="160" {M} font-size="28" fill="var(--cyan)">400 ft</text>
            <path d="M376 170 Q410 120 470 130" stroke="var(--green)" stroke-width="5" fill="none" />
            <polygon points="470,116 492,132 466,144" fill="var(--green)" /></g>
          <g id="m-200"><path d="M420 200 H540 V130" stroke="var(--amber)" stroke-width="3" fill="none" />
            <text x="548" y="226" text-anchor="middle" {M} font-size="28" fill="var(--amber)">200 ft/NM</text></g>
          <g id="m-vec"><rect x="20" y="20" width="270" height="52" rx="10" fill="var(--red)" />
            <text x="155" y="56" text-anchor="middle" {M} font-size="28" fill="#ffffff">VECTORES ATC</text></g>"""},
     {"t": "T.los", "svg": f"""          <rect x="30" y="24" width="580" height="60" fill="#1d4e6b" />
          <text x="320" y="64" text-anchor="middle" {F} font-weight="700" font-size="28" fill="#ffffff">TPP · SECCIONES</text>
          <g id="m-sec1"><rect x="30" y="104" width="580" height="90" fill="#ffffff" stroke="var(--chart-ink)" stroke-width="3" />
            <text x="48" y="142" {F} font-weight="700" font-size="28" {INK}>TAKE-OFF MINIMUMS &amp; (O) DP</text>
            <text x="48" y="178" {F} font-size="28" fill="var(--cyan)">→ ODP en texto</text></g>
          <g id="m-sec2"><rect x="30" y="212" width="580" height="90" fill="#ffffff" stroke="var(--chart-ink)" stroke-width="3" />
            <text x="48" y="250" {F} font-weight="700" font-size="28" {INK}>Aeropuerto: IAP… y luego</text>
            <text x="48" y="286" {F} font-size="28" fill="var(--magenta)">→ las SID</text></g>"""}],
    [("TRES CONDICIONES", "cyan", "Si las cumples, tienes <b>franqueamiento de obstáculos</b>.", "T.ini"),
     ("1 · FIN DE PISTA", "amber", "La cruzas a <b>35 ft AGL</b> como mínimo.", "T.cruz"),
     ("2 · ANTES DE VIRAR", "amber", "Subes hasta <b>400 ft</b> sobre la elevación del aeropuerto.", "T.subes"),
     ("3 · GRADIENTE", "amber", "Mínimo <b>200 ft/NM</b> hasta la altitud asignada, salvo que se exija más.", "T.asc"),
     ("CON VECTORES", "red", "Ese gradiente <b>se sigue exigiendo</b>.", "T.si"),
     ("DÓNDE ESTÁN", "green", "ODP: en <b>mínimos de despegue</b>. SID: tras las aproximaciones.", "T.los")],
    ocultos=["#m-ruta", "#m-35", "#m-400", "#m-200", "#m-vec", "#m-sec2"],
    steps=[("show", "#m-ruta", "T.ini"), ("show", "#m-35", "T.cruz"), ("pulse", "#m-35", "T.cruz+1.6", "240 256"),
           ("show", "#m-400", "T.subes"), ("show", "#m-200", "T.asc"), ("pulse", "#m-200", "T.asc+1.0", "500 200"),
           ("show", "#m-vec", "T.vect"), ("show", "#m-sec2", "T.sid")],
))

escenas.append(contenido(
    "star", "s", "LLEGADAS NORMALIZADAS", "La STAR",
    {"star": "star@1-0.1", "fijo": "fijo-0.1", "si": "si@1-0.1", "esc": "escribe-0.1", "aun": "aun-0.1",
     "ocu": "ocupado-0.3", "cop": "copies-0.1", "alf": "aparecen-0.3"},
    [{"svg": f"""          <path id="s-r1" d="M90 60 L330 190" stroke="var(--chart-ink)" stroke-width="4" fill="none" />
          <path id="s-r2" d="M90 280 L330 190" stroke="var(--chart-ink)" stroke-width="4" fill="none" />
          <path id="s-r3" d="M330 190 L560 190" stroke="var(--magenta)" stroke-width="6" fill="none" />
          {fix(90, 60, "BAKER", -22)}
          {fix(90, 280, "DELTA", 42)}
          {fix(330, 190, "MARIO", 44)}
          <g id="s-iaf"><circle cx="560" cy="190" r="20" fill="none" stroke="var(--magenta)" stroke-width="5" />
            <text x="560" y="150" text-anchor="middle" {M} font-size="28" {INK}>IAF</text></g>
          <text x="160" y="160" {F} font-size="28" {INK}>070°</text>
          <text x="160" y="240" {F} font-size="28" {INK}>120°</text>
          <text x="400" y="230" {F} font-weight="700" font-size="28" {INK}>090°</text>
          <g id="s-fp"><rect x="300" y="250" width="330" height="80" fill="#ffffff" stroke="var(--chart-ink)" stroke-width="3" />
            <text x="314" y="282" {F} font-size="28" {GRIS}>Remarks:</text>
            <text x="314" y="318" {M} font-size="30" fill="#c2410c">NO STAR</text></g>
          <text x="626" y="36" text-anchor="end" {M} font-size="28" fill="#5b5b57">Esquema</text>"""}],
    [("STAR", "magenta", "De la <b>estructura en ruta</b> a un fijo del área terminal.", "T.star"),
     ("SIN LA CARTA", "red", "Escribe <b>NO STAR</b> en el plan de vuelo.", "T.esc"),
     ("AUN ASÍ", "amber", "El ATC puede darte esa ruta y pedirte <b>copiar todo el texto</b>.", "T.ocu"),
     ("EN EL TPP", "cyan", "En <b>orden alfabético</b>, al principio de cada cuadernillo.", "T.alf")],
    ocultos=["#s-iaf", "#s-fp"],
    steps=[("pulse", "#s-r3", "T.star+0.6", "445 190"), ("show", "#s-iaf", "T.fijo"), ("pulse", "#s-iaf", "T.fijo+0.8", "560 190"),
           ("show", "#s-fp", "T.esc"), ("pulse", "#s-fp", "T.esc+0.8", "465 290")],
))

escenas.append(cierre("15", "La carta de aproximación",
    f"""        <rect x="20" y="10" width="240" height="120" fill="#f4efe1" stroke="var(--cyan)" stroke-width="4" />
        <path d="M40 40 H240 M40 70 H200" stroke="#5b5b57" stroke-width="4" />
        <path d="M40 112 L150 112 L230 82" stroke="var(--magenta)" stroke-width="4" fill="none" />
        <rect x="300" y="10" width="260" height="120" rx="14" fill="#0b1218" stroke="var(--amber)" stroke-width="4" />
        <text x="430" y="82" text-anchor="middle" {M} font-size="34" fill="var(--amber)">IAP</text>""", "carta-0.1"))

montar(EP, "14", "DP Y STAR", escenas, intro=False)  # entregado antes de la portada
print("EP14 escenas:", [e[0] for e in escenas])
