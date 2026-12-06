"""Genera las escenas del EP27 con tools/escena.py. Ejecutar desde la raíz: python episodios/EP27-metodo-craft/build.py"""
import sys
sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar

EP = "episodios/EP27-metodo-craft"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'
F = 'font-family="Inter, sans-serif" font-weight="700"'
LETRAS = ["C", "R", "A", "F", "T"]


def libreta(p, valores, y0=22, paso=62):
    """Libreta de copia: letras C R A F T con su valor (id p-v0..p-v4)."""
    s = ['          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />',
         '          <rect x="20" y="10" width="600" height="320" rx="10" fill="var(--chart-paper)" />',
         '          <line x1="96" y1="10" x2="96" y2="330" stroke="var(--red)" stroke-width="3" />']
    for i, (l, v) in enumerate(zip(LETRAS, valores)):
        y = y0 + i * paso
        s.append(f'          <line x1="20" y1="{y + 52}" x2="620" y2="{y + 52}" stroke="var(--chart-grat)" stroke-width="2" />')
        s.append(f'          <text id="{p}-l{i}" x="58" y="{y + 42}" text-anchor="middle" {M} font-size="40" fill="var(--chart-blue)">{l}</text>')
        if v:
            s.append(f'          <text id="{p}-v{i}" x="116" y="{y + 42}" {M} font-size="36" fill="var(--chart-ink)">{v}</text>')
    return "\n".join(s)


escenas = []

# 0) Gancho
escenas.append(gancho(
    "27", "Método CRAFT", "Copia tu autorización",
    libreta("g", ["SAC", "SEATTLE2 V23", "70", "(DEP)", ""], y0=8, paso=64),
    "Cap. 2 · ATC Towers · Clearance copying · pág. 2-5 a 2-6",
    {"cop": "copias-0.1", "ep": "episodio-0.05", "sub": "craft-0.1"},
    steps=[("pulse", "#g-l0", "T.sub", "58 34")],
    cap=2,
))

# 1) Colación y "ready to copy"
escenas.append(contenido(
    "lectura", "r", "COLACIÓN", "Lee de vuelta",
    {"ini": "colacionar-0.1", "pal": "palabra@1-0.1", "for": "formato-0.1", "lis": "listo-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <g id="r-b1"><rect x="20" y="30" width="420" height="70" rx="35" fill="var(--cyan)" fill-opacity="0.18" stroke="var(--cyan)" stroke-width="4" />
            <text x="230" y="76" text-anchor="middle" {M} font-size="30" fill="var(--cyan)">“READY TO COPY”</text></g>
          <g id="r-b2"><rect x="200" y="130" width="420" height="70" rx="35" fill="var(--green)" fill-opacity="0.18" stroke="var(--green)" stroke-width="4" />
            <text x="410" y="176" text-anchor="middle" {M} font-size="30" fill="var(--green)">“N123 CLEARED TO…”</text></g>
          <g id="r-b3"><rect x="20" y="230" width="420" height="70" rx="35" fill="var(--amber)" fill-opacity="0.18" stroke="var(--amber)" stroke-width="4" />
            <text x="230" y="276" text-anchor="middle" {M} font-size="30" fill="var(--amber)">READBACK ✓</text></g>"""}],
    [("RECOMENDADO", "amber", "<b>Colaciona</b> la autorización IFR al controlador de entrega.", "T.ini"),
     ("FORMATO FIJO", "cyan", "Te prepara antes de decir <b>“ready to copy”</b>.", "T.for")],
    ocultos=["#r-b1", "#r-b2", "#r-b3"],
    steps=[("show", "#r-b3", "T.ini"), ("show", "#r-b2", "T.pal"), ("show", "#r-b1", "T.lis")],
))

# 2) El formato C-R-A-F-T
fila = lambda i, y, col, l, t: (f'<g id="f-r{i}"><rect x="20" y="{y}" width="600" height="56" rx="10" fill="{col}" fill-opacity="0.16" stroke="{col}" stroke-width="3" />'
                                f'<text x="52" y="{y + 41}" text-anchor="middle" {M} font-size="40" fill="{col}">{l}</text>'
                                f'<text x="96" y="{y + 38}" {F} font-size="30" fill="var(--ink)">{t}</text></g>')
escenas.append(contenido(
    "formato", "f", "FORMATO", "C-R-A-F-T",
    {"ini": "formato-0.1", "c": "límite-0.1", "r": "ruta-0.1", "a": "altitud-0.1", "f": "frecuencia-0.1", "t": "código@1-0.1",
     "cr": "craft-0.1", "sal": "salvo-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          {fila(0, 8, "var(--cyan)", "C", "Límite · destino")}
          {fila(1, 74, "var(--magenta)", "R", "Ruta · incluida la salida")}
          {fila(2, 140, "var(--green)", "A", "Altitud inicial")}
          {fila(3, 206, "var(--amber)", "F", "Frecuencia de salida")}
          {fila(4, 272, "var(--violet)", "T", "Transpondedor · código")}"""}],
    [("EL FORMATO", "cyan", "Siempre en el <b>mismo orden</b>.", "T.ini"),
     ("ANTES DE ARRANCAR", "green", "Salvo el <b>código</b>, ya conoces casi todo.", "T.sal")],
    ocultos=["#f-r0", "#f-r1", "#f-r2", "#f-r3", "#f-r4"],
    steps=[("show", "#f-r0", "T.c"), ("show", "#f-r1", "T.r"), ("show", "#f-r2", "T.a"), ("show", "#f-r3", "T.f"), ("show", "#f-r4", "T.t"),
           ("raw", 'tl.fromTo(["#f-r0", "#f-r1", "#f-r2", "#f-r3", "#f-r4"], { x: 0 }, { x: 14, duration: 0.15, yoyo: true, repeat: 1, stagger: 0.12 }, T.cr);'),
           ("raw", 'tl.to("#f-r4", { opacity: 0.35, duration: 0.3 }, T.sal);')],
))

# 3) Ejemplo del manual: Seattle → Sacramento
escenas.append(contenido(
    "seattle", "s", "EJEMPLO DEL MANUAL", "SEA → SAC",
    {"ini": "imagina-0.1", "esc": "escuchando-0.1", "c": "escribes-0.1", "r": "veintitrés@2-0.3", "a": "setenta-0.1", "f": "carta-0.3",
     "t": "blanco-0.1", "pc": "computador-0.1"},
    [{"kind": "panel", "svg": libreta("s", ["SAC", "SEATTLE TWO – V23", "70", "(DEP · carta)", "_ _ _ _"])}],
    [("PLAN · EJEMPLO 2012", "cyan", "Seattle → Sacramento por <b>V23</b> a <b>7000 ft</b>.", "T.ini"),
     ("ESCUCHA ANTES", "green", "En entrega oyes qué <b>salida</b> asignan al sur.", "T.esc"),
     ("T EN BLANCO", "violet", "El <b>código</b> lo genera el computador.", "T.t")],
    ocultos=["#s-v0", "#s-v1", "#s-v2", "#s-v3", "#s-v4"],
    steps=[("show", "#s-v0", "T.c"), ("show", "#s-v1", "T.r"), ("show", "#s-v2", "T.a"), ("show", "#s-v3", "T.f"), ("show", "#s-v4", "T.t")],
))

# 4) Cambios: tachar y escribir
escenas.append(contenido(
    "cambios", "k", "AL ESCUCHAR", "Tacha y corrige",
    {"ini": "lea-0.1", "com": "compárala-0.1", "tac": "táchalo-0.1", "nue": "nuevo-0.1", "min": "mínimos-0.1", "taq": "taquigrafía-0.1"},
    [{"kind": "panel", "svg": libreta("k", ["SAC", "SEATTLE TWO – V23", "70", "(DEP · carta)", "4521"]) + f"""
          <line id="k-x" x1="110" y1="176" x2="170" y2="176" stroke="var(--red)" stroke-width="5" />
          <text id="k-n" x="190" y="188" {M} font-size="36" fill="var(--red)">50 (ej.)</text>"""}],
    [("COMPARA", "cyan", "Lo que oyes contra <b>lo que ya escribiste</b>.", "T.com"),
     ("SI CAMBIA", "red", "<b>Táchalo</b> y anota el dato nuevo.", "T.tac"),
     ("TAQUIGRAFÍA", "green", "Con la tuya <b>copias mucho menos</b>.", "T.taq")],
    ocultos=["#k-x", "#k-n", "#k-v4"],
    steps=[("show", "#k-v4", "T.ini"), ("show", "#k-x", "T.tac"), ("show", "#k-n", "T.nue")],
))

# 5) Procedimiento de salida
escenas.append(contenido(
    "salida", "d", "PROCEDIMIENTO DE SALIDA", "La salida (DP)",
    {"ini": "texto-0.1", "rev": "revisarlo-0.1", "alt": "altitud-0.1", "rep": "repiten-0.1"},
    [{"kind": "panel", "svg": f"""          <rect x="0" y="0" width="640" height="340" fill="var(--panel)" />
          <rect x="30" y="20" width="250" height="300" rx="8" fill="var(--chart-paper)" stroke="var(--cyan)" stroke-width="4" />
          <text x="155" y="70" text-anchor="middle" {M} font-size="30" fill="var(--chart-ink)">DP</text>
          <line x1="60" y1="100" x2="250" y2="100" stroke="var(--chart-ink)" stroke-width="3" />
          <path d="M80 290 L150 200 L230 130" stroke="var(--chart-ink)" stroke-width="4" fill="none" />
          <g id="d-alt"><rect x="320" y="60" width="290" height="70" rx="10" fill="var(--green)" fill-opacity="0.18" stroke="var(--green)" stroke-width="4" />
            <text x="465" y="106" text-anchor="middle" {M} font-size="30" fill="var(--green)">ALTITUD ✓</text></g>
          <g id="d-frq"><rect x="320" y="150" width="290" height="70" rx="10" fill="var(--amber)" fill-opacity="0.18" stroke="var(--amber)" stroke-width="4" />
            <text x="465" y="196" text-anchor="middle" {M} font-size="30" fill="var(--amber)">FRECUENCIA ✓</text></g>
          <g id="d-no"><text x="465" y="280" text-anchor="middle" {M} font-size="28" fill="var(--red)">NO SE REPITEN</text></g>"""}],
    [("OBLIGATORIO", "cyan", "Ten el <b>texto o el gráfico</b> del DP y revísalo antes de aceptar.", "T.ini"),
     ("YA EN EL DP", "amber", "Altitud y frecuencia del DP <b>no van en la autorización</b>.", "T.alt")],
    ocultos=["#d-alt", "#d-frq", "#d-no"],
    steps=[("show", "#d-alt", "T.alt"), ("show", "#d-frq", "T.alt+0.6"), ("show", "#d-no", "T.rep")],
))

# 6) La última autorización prevalece
escenas.append(contenido(
    "ultima", "u", "LA ÚLTIMA MANDA", "La última vale",
    {"ini": "última-0.1", "dp": "dos@1-0.1", "esp": "seis-0.1", "nue": "ocho-0.1", "can": "cancelada-0.1"},
    [{"kind": "panel", "svg": f"""          <defs><linearGradient id="u-cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--sky-top)" /><stop offset="1" stop-color="var(--sky-low)" /></linearGradient></defs>
          <rect x="0" y="0" width="640" height="340" fill="url(#u-cielo)" />
          <rect x="0" y="310" width="640" height="30" fill="var(--earth)" />
          <g id="u-2k"><path d="M30 310 L200 230 L600 230" stroke="var(--amber)" stroke-width="5" stroke-dasharray="14 8" fill="none" />
            <text x="420" y="220" text-anchor="middle" {M} font-size="30" fill="var(--amber)">2000 ft · DP</text></g>
          <g id="u-x"><line x1="330" y1="200" x2="510" y2="240" stroke="var(--red)" stroke-width="6" /></g>
          <g id="u-8k"><path d="M200 230 L360 60 L600 60" stroke="var(--green)" stroke-width="6" fill="none" />
            <text x="480" y="46" text-anchor="middle" {M} font-size="30" fill="#ffffff">8000 ft · ATC</text></g>"""}],
    [("REGLA", "green", "La última autorización <b>reemplaza</b> a todas las anteriores.", "T.ini"),
     ("EJEMPLO DEL MANUAL", "red", "“Climb and maintain 8000” cancela la restricción de <b>2000 ft</b>.", "T.nue")],
    ocultos=["#u-2k", "#u-x", "#u-8k"],
    steps=[("show", "#u-2k", "T.dp"), ("show", "#u-8k", "T.nue"), ("show", "#u-x", "T.can")],
))

escenas.append(cierre("28", "Torre y aproximación radar",
    f"""        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--green)" stroke-width="4" />
        <text x="320" y="62" text-anchor="middle" {M} font-size="32" fill="var(--green)">TOWER · TRACON</text>
        <text x="320" y="110" text-anchor="middle" {M} font-size="30" fill="var(--amber)">MVA · RELEASE</text>""", "torre-0.1"))

montar(EP, "27", "MÉTODO CRAFT", escenas)
print("EP27 escenas:", [e[0] for e in escenas])
