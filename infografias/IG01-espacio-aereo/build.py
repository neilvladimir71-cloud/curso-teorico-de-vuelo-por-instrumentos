"""Infografía IG01 · Clases de espacio aéreo (FAA). Carrusel 4:5 (1080×1350), 3 láminas.
Datos verificados: FAA-H-8083-15B Cap. 1 págs. 1-1 a 1-3 (fig. 1-1) y AIM 3-2 (separación por clase), 2026-12-15.
Ejecutar desde la raíz:  python infografias/IG01-espacio-aereo/build.py
Imágenes: snapshot --at 0.5,1.5,2.5 dentro de la carpeta → copiar a infografias/IG01-espacio-aereo/IG01-N.png
"""
import math
from pathlib import Path

D = Path(__file__).parent
W, H = 1080, 1350

# ---------- proyección isométrica ----------
S, CX, CY, KZ = 0.75, 640, 965, 1.13       # escala planta, origen en pantalla, escala vertical
C30 = math.cos(math.radians(30))


def P(x, y, z=0):
    return CX + (x - y) * C30 * S, CY + (x + y) * 0.5 * S - z * KZ


def pts(*p):
    return " ".join(f"{a:.1f},{b:.1f}" for a, b in p)


def caja(x0, x1, y0, y1, z0, z1, col, op=0.18, borde=0.9, dash=""):
    """Prisma: caras superior, frontal (+y) y derecha (+x); aristas ocultas punteadas."""
    da = f' stroke-dasharray="{dash}"' if dash else ""
    sup = pts(P(x0, y0, z1), P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1))
    fr = pts(P(x0, y1, z0), P(x1, y1, z0), P(x1, y1, z1), P(x0, y1, z1))
    de = pts(P(x1, y0, z0), P(x1, y1, z0), P(x1, y1, z1), P(x1, y0, z1))
    a = P(x0, y0, z0)
    ocultas = (f'<path d="M{P(x0, y1, z0)[0]:.1f} {P(x0, y1, z0)[1]:.1f} L{a[0]:.1f} {a[1]:.1f} L{P(x1, y0, z0)[0]:.1f} {P(x1, y0, z0)[1]:.1f} '
               f'M{a[0]:.1f} {a[1]:.1f} L{P(x0, y0, z1)[0]:.1f} {P(x0, y0, z1)[1]:.1f}" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="6 8" opacity="0.6" />')
    return (ocultas
            + f'<polygon points="{fr}" fill="{col}" fill-opacity="{op * 0.8}" stroke="{col}" stroke-width="3" stroke-opacity="{borde}"{da} />'
            + f'<polygon points="{de}" fill="{col}" fill-opacity="{op * 0.55}" stroke="{col}" stroke-width="3" stroke-opacity="{borde}"{da} />'
            + f'<polygon points="{sup}" fill="{col}" fill-opacity="{op}" stroke="{col}" stroke-width="3" stroke-opacity="{borde}"{da} />')


def cilindro(cx, cy, r, z0, z1, col, op=0.28, dash=""):
    """Cilindro vertical: círculo de la planta = elipse rx 1.2247·r·S, ry 0.7071·r·S."""
    rx, ry = 1.2247 * r * S, 0.7071 * r * S
    bx, by = P(cx, cy, z0)
    tx, ty = P(cx, cy, z1)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    cuerpo = f"M{bx - rx:.1f} {by:.1f} L{tx - rx:.1f} {ty:.1f} A{rx:.1f} {ry:.1f} 0 0 0 {tx + rx:.1f} {ty:.1f} L{bx + rx:.1f} {by:.1f} A{rx:.1f} {ry:.1f} 0 0 1 {bx - rx:.1f} {by:.1f} Z"
    return (f'<path d="M{bx - rx:.1f} {by:.1f} A{rx:.1f} {ry:.1f} 0 0 1 {bx + rx:.1f} {by:.1f}" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="6 8" opacity="0.7" />'
            + f'<path d="{cuerpo}" fill="{col}" fill-opacity="{op}" stroke="{col}" stroke-width="3"{da} />'
            + f'<ellipse cx="{tx:.1f}" cy="{ty:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{col}" fill-opacity="{op * 1.3}" stroke="{col}" stroke-width="3"{da} />')


def aeropuerto(x, y, ang=0, largo=70, torre=True):
    """Pista (rectángulo en planta) + torre de control."""
    a = math.radians(ang)
    dx, dy = math.cos(a) * largo / 2, math.sin(a) * largo / 2
    nx, ny = -math.sin(a) * 7, math.cos(a) * 7
    pista = pts(P(x - dx + nx, y - dy + ny), P(x + dx + nx, y + dy + ny), P(x + dx - nx, y + dy - ny), P(x - dx - nx, y - dy - ny))
    s = f'<polygon points="{pista}" fill="#2b3138" stroke="#e9f1f5" stroke-width="1.5" />'
    c1, c2 = P(x - dx * 0.8, y - dy * 0.8), P(x + dx * 0.8, y + dy * 0.8)
    s += f'<line x1="{c1[0]:.1f}" y1="{c1[1]:.1f}" x2="{c2[0]:.1f}" y2="{c2[1]:.1f}" stroke="#e9f1f5" stroke-width="1.5" stroke-dasharray="5 5" />'
    if torre:
        b = P(x + nx * 3, y + ny * 3)
        s += (f'<rect x="{b[0] - 3:.1f}" y="{b[1] - 26:.1f}" width="6" height="26" fill="#cfd8dd" />'
              f'<rect x="{b[0] - 8:.1f}" y="{b[1] - 36:.1f}" width="16" height="11" rx="2" fill="#22d3ee" stroke="#cfd8dd" stroke-width="2" />')
    return s


def avion(x, y, ang, esc=1.0, col="#e9f1f5"):
    return (f'<g transform="translate({x} {y}) rotate({ang}) scale({esc})" fill="{col}">'
            '<path d="M-22 0 L18 -3 L26 0 L18 3 Z" /><path d="M-2 -1 L-10 -20 L-4 -20 L8 -1 Z" /><path d="M-2 1 L-10 20 L-4 20 L8 1 Z" />'
            '<path d="M-20 -1 L-26 -9 L-22 -9 L-15 -1 Z" /><path d="M-20 1 L-26 9 L-22 9 L-15 1 Z" /></g>')


def etiqueta(x, y, clase, sub, col, ancla="start", tam=40):
    return (f'<text x="{x}" y="{y}" text-anchor="{ancla}" font-family="Oswald" font-weight="700" font-size="{tam}" fill="{col}" '
            f'paint-order="stroke" stroke="#05080b" stroke-width="7">{clase}</text>'
            + "".join(f'<text x="{x}" y="{y + 30 + 27 * i}" text-anchor="{ancla}" font-family="Inter" font-weight="600" font-size="23" fill="#e9f1f5" '
                      f'paint-order="stroke" stroke="#05080b" stroke-width="6">{linea}</text>' for i, linea in enumerate(sub.split("|"))))


# ---------- niveles (no a escala) ----------
Z = {"sup": 0, "700": 30, "1200": 60, "2500": 120, "4000": 180, "10000": 268, "18000": 335, "FL600": 405}
L = 300                          # semilado de la planta

# ---------- lámina 1: el 3D ----------
terreno = (f'<polygon points="{pts(P(-L, -L), P(L, -L), P(L, L), P(-L, L))}" fill="url(#tierra)" />'
           f'<polygon points="{pts(P(-L, L), P(L, L), P(L, L, -18), P(-L, L, -18))}" fill="#5d3f1f" />'
           f'<polygon points="{pts(P(L, -L), P(L, L), P(L, L, -18), P(L, -L, -18))}" fill="#4a3218" />'
           # río y colinas
           + "".join(f'<ellipse cx="{P(a, b)[0]:.0f}" cy="{P(a, b)[1]:.0f}" rx="{r}" ry="{r * 0.45:.0f}" fill="#2f7d45" opacity="0.85" />'
                     for a, b, r in ((-240, 200, 34), (-200, 250, 26), (230, -230, 30), (250, 40, 24), (-40, 260, 22), (150, 240, 28))))
B = (0, -120)       # aeropuerto con clase B (al fondo)
Cc = (190, 120)     # aeropuerto con clase C (derecha)
Dd = (-170, 110)    # aeropuerto con clase D (izquierda)
NT = (60, 230)      # aeropuerto sin torre (clase G en superficie)

volumenes = (
    # G y E: capas de fondo (solo aristas suaves)
    caja(-L, L, -L, L, Z["1200"], Z["18000"], "#c084fc", op=0.07, borde=0.55)
    + aeropuerto(*NT, ang=20, largo=50, torre=False)
    + aeropuerto(*B, ang=35, largo=110) + aeropuerto(B[0] + 30, B[1] - 10, ang=-10, largo=90, torre=False)
    # B: pastel de bodas invertido
    + cilindro(*B, 62, Z["sup"], Z["2500"], "#3b82f6", op=0.26)
    + cilindro(*B, 115, Z["2500"], Z["4000"], "#3b82f6", op=0.22)
    + cilindro(*B, 175, Z["4000"], Z["10000"], "#3b82f6", op=0.18)
    + aeropuerto(*Dd, ang=-30, largo=60)
    + cilindro(*Dd, 46, Z["sup"], Z["2500"], "#60a5fa", op=0.22, dash="12 8")
    + aeropuerto(*Cc, ang=60, largo=70)
    + cilindro(*Cc, 46, Z["sup"], Z["1200"], "#d946ef", op=0.28)
    + cilindro(*Cc, 92, Z["1200"], Z["4000"], "#d946ef", op=0.2)
    # A: losa superior
    + caja(-L, L, -L, L, Z["18000"], Z["FL600"], "#9aa7b0", op=0.16)
)

# Escala de altitud a la izquierda, sobre la arista trasera izquierda (x=-L, y=+L)
esc = ""
x_eje, y_eje = P(-L, L)[0], 0
for k, t1, t2 in (("FL600", "FL 600", ""), ("18000", "18,000 ft", "MSL"), ("10000", "10,000 ft", "MSL"),
                  ("4000", "4,000 ft", "sobre el aeropuerto"), ("2500", "2,500 ft", "sobre el aeropuerto"),
                  ("1200", "1,200 ft", "AGL"), ("sup", "SUPERFICIE", "")):
    yy = P(-L, L, Z[k])[1]
    esc += (f'<line x1="{x_eje - 14:.0f}" y1="{yy:.0f}" x2="{x_eje:.0f}" y2="{yy:.0f}" stroke="#ffb020" stroke-width="3" />'
            f'<text x="{x_eje - 20:.0f}" y="{yy + 8:.0f}" text-anchor="end" font-family="JetBrains Mono" font-weight="700" font-size="25" fill="#ffb020">{t1}</text>'
            + (f'<text x="{x_eje - 20:.0f}" y="{yy + 32:.0f}" text-anchor="end" font-family="JetBrains Mono" font-size="17" fill="#8a9ea9">{t2}</text>' if t2 else ""))
esc += f'<line x1="{x_eje:.0f}" y1="{P(-L, L, Z["FL600"])[1]:.0f}" x2="{x_eje:.0f}" y2="{P(-L, L)[1]:.0f}" stroke="#ffb020" stroke-width="2" opacity="0.6" />'

ax, ay = P(-120, 60, Z["18000"] + 40)
bx, by = P(*B, Z["10000"])
cx_, cy_ = P(*Cc, Z["4000"])
dx_, dy_ = P(*Dd, Z["2500"])
ex, ey = P(L, -L, Z["1200"] + 120)
gx, gy = P(*NT)
rotulos = (
    avion(ax - 40, ay + 6, -24, 1.1) + avion(P(160, -40, Z["10000"] + 30)[0], P(160, -40, Z["10000"] + 30)[1], 150, 0.9, "#cfe6ff")
    + etiqueta(640, int(P(0, 0, Z["FL600"])[1]) - 120, "CLASE A", "18,000 ft MSL → FL 600 · solo IFR", "#cfd8dd", "middle")
    + etiqueta(300, int(by) + 70, "CLASE B", "superficie → 10,000 ft MSL", "#6aa5ff", "start")
    + f'<line x1="446" y1="{by + 62:.0f}" x2="{bx - 160:.0f}" y2="{by + 36:.0f}" stroke="#6aa5ff" stroke-width="3" />'
    + etiqueta(1020, int(cy_) + 150, "CLASE C", "superficie → 4,000 ft", "#ee7bff", "end")
    + f'<line x1="{cx_ + 70:.0f}" y1="{cy_ + 40:.0f}" x2="{1020 - 150:.0f}" y2="{cy_ + 110:.0f}" stroke="#ee7bff" stroke-width="3" />'
    + etiqueta(300, int(P(*Dd)[1]) + 62, "CLASE D", "superficie → 2,500 ft", "#9cc8ff", "start")
    + f'<line x1="{P(*Dd)[0] - 20:.0f}" y1="{P(*Dd)[1] + 12:.0f}" x2="380" y2="{P(*Dd)[1] + 26:.0f}" stroke="#9cc8ff" stroke-width="3" />'
    + etiqueta(1020, 860, "CLASE E", "700 o 1,200 ft AGL|→ 18,000 ft MSL", "#d9b6ff", "end")
    + etiqueta(300, int(gy) + 58, "CLASE G", "no controlado · bajo la clase E", "#b8c2c9", "start")
    + f'<line x1="{gx - 8:.0f}" y1="{gy + 2:.0f}" x2="{450:.0f}" y2="{gy + 30:.0f}" stroke="#b8c2c9" stroke-width="3" />'
)
defs = ('<defs><linearGradient id="tierra" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8fae5a" /><stop offset="0.55" stop-color="#b59a5c" />'
        '<stop offset="1" stop-color="#8a6a3a" /></linearGradient></defs>')
svg1 = f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs}{terreno}{volumenes}{esc}{rotulos}</svg>'

# ---------- lámina 2: requisitos y separación ----------
FILAS = [
    ("A", "#9aa7b0", "Solo IFR", "Autorización ATC", "Entre todas las aeronaves"),
    ("B", "#3b82f6", "IFR y VFR", "Autorización ATC", "Entre todas las aeronaves"),
    ("C", "#d946ef", "IFR y VFR", "Radio en dos vías antes de entrar", "IFR con IFR · IFR con VFR"),
    ("D", "#60a5fa", "IFR y VFR", "Radio en dos vías antes de entrar", "IFR con IFR · VFR: sin separación"),
    ("E", "#c084fc", "IFR y VFR", "IFR: autorización ATC · VFR: ninguno", "IFR con IFR · VFR: sin separación"),
    ("G", "#6b7280", "IFR y VFR", "Ninguno (no controlado)", "Ninguna"),
]
filas = "".join(
    f'<div class="fila"><div class="cl" style="background:{c}">{k}</div><div class="v">{v}</div>'
    f'<div class="r">{r}</div><div class="s">{s}</div></div>' for k, c, v, r, s in FILAS)
tabla = (f'<div class="cab"><span></span><span>VUELOS</span><span>PARA ENTRAR</span><span>SEPARACIÓN QUE DA EL ATC</span></div>{filas}'
         '<div class="nota">En espacio controlado (A, B, C, D y E), <b>todo vuelo IFR</b> necesita autorización ATC.</div>')

# ---------- lámina 3: cifras clave ----------
CIFRAS = [
    ("A", "#9aa7b0", "18,000 ft MSL → FL 600", "Sobre los 48 estados contiguos y Alaska, y hasta 12 NM de su costa."),
    ("B", "#3b82f6", "Superficie → 10,000 ft MSL", "Varias capas: un pastel de bodas al revés, hecho a la medida."),
    ("C", "#d946ef", "Superficie → 4,000 ft sobre el aeropuerto", "Núcleo de 5 NM desde la superficie y anillo de 10 NM desde 1,200 ft sobre el aeropuerto."),
    ("D", "#60a5fa", "Superficie → 2,500 ft sobre el aeropuerto", "Aeropuertos con torre de control en servicio."),
    ("E", "#c084fc", "Superficie, 700 o 1,200 ft AGL → 18,000 ft", "Hasta 18,000 ft MSL sin incluirlo. Si no se indica más bajo, empieza en 14,500 ft MSL. También sobre FL 600."),
    ("G", "#6b7280", "Superficie → base de la clase E", "Lo que no es A, B, C, D ni E."),
]
cifras = "".join(f'<div class="cif"><div class="cl" style="background:{c}">{k}</div><div><div class="cn">{n}</div><div class="cd">{d}</div></div></div>'
                 for k, c, n, d in CIFRAS)

PIE = ('<div class="pie"><img src="assets/brand/logo.jpg" alt="FlyWithMe" /><div class="firma">flyhnd / FlyWithMe · @flyhnd</div>'
       '<div class="pag">{n}/3</div></div>'
       '<div class="fuente">{f}</div>')
FUENTE = "Información basada en el manual Instrument Flying Handbook (FAA-H-8083-15B) de la FAA USA."


def lamina(i, chip, titulo, sub, cuerpo, fuente=FUENTE):
    return (f'<div id="l{i}" class="clip lam" data-start="{i - 1}" data-duration="1" data-track-index="0">'
            f'<div class="chip">{chip}</div><div class="tit">{titulo}</div><div class="sub">{sub}</div>{cuerpo}'
            + PIE.format(n=i, f=fuente) + '</div>')


html = f"""<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root {{ --ground: #05080b; --ink: #e9f1f5; --ink-dim: #8a9ea9; --amber: #ffb020; --cyan: #22d3ee; --panel-edge: #1b2731;
        --font-display: "Oswald", sans-serif; --font-body: "Inter", sans-serif; --font-mono: "JetBrains Mono", monospace; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: var(--ground); }}
      #root {{ position: absolute; inset: 0; font-family: var(--font-body); color: var(--ink); }}
      .lam {{ position: absolute; inset: 0; overflow: hidden;
        background: radial-gradient(ellipse at 50% 55%, #0f2a44 0%, #07131f 55%, #05080b 100%); }}
      .lam::before {{ content: ""; position: absolute; inset: 0; opacity: 0.6;
        background-image: linear-gradient(rgba(120,180,200,0.07) 1px, transparent 1px), linear-gradient(90deg, rgba(120,180,200,0.07) 1px, transparent 1px);
        background-size: 54px 54px; }}
      .lam > * {{ position: absolute; }}
      .lam svg {{ left: 0; top: 0; }}
      .chip {{ left: 64px; top: 54px; padding: 4px 14px; background: var(--amber); color: var(--ground); font-family: var(--font-mono); font-weight: 700; font-size: 26px; }}
      .tit {{ left: 64px; top: 104px; width: 960px; font-family: var(--font-display); font-weight: 700; font-size: 84px; line-height: 1; text-transform: uppercase; }}
      .sub {{ left: 66px; top: 200px; width: 950px; font-size: 30px; color: var(--cyan); font-weight: 600; }}
      .pie {{ left: 64px; right: 64px; bottom: 74px; display: flex; align-items: center; gap: 16px; }}
      .pie img {{ width: 58px; height: 58px; object-fit: cover; clip-path: circle(50%); }}
      .firma {{ font-family: var(--font-display); font-size: 30px; font-weight: 600; flex: 1; }}
      .pag {{ font-family: var(--font-mono); font-size: 26px; color: var(--amber); }}
      .fuente {{ left: 64px; right: 64px; bottom: 30px; font-size: 19px; color: var(--ink-dim); }}
      .escala {{ right: 64px; top: 252px; font-family: var(--font-mono); font-size: 20px; color: var(--ink-dim); }}
      .tabla {{ left: 64px; right: 64px; top: 280px; }}
      .cab, .fila {{ display: grid; grid-template-columns: 92px 170px 1fr 1fr; gap: 14px; align-items: center; }}
      .cab {{ font-family: var(--font-mono); font-weight: 700; font-size: 20px; color: var(--amber); padding: 0 0 12px; }}
      .fila {{ min-height: 118px; margin-bottom: 12px; padding: 10px 14px 10px 10px; border-radius: 14px; background: rgba(11, 18, 24, 0.9); border: 2px solid var(--panel-edge); font-size: 27px; line-height: 1.22; }}
      .cl {{ width: 76px; height: 76px; border-radius: 12px; display: flex; align-items: center; justify-content: center; font-family: var(--font-display); font-weight: 700; font-size: 52px; color: #05080b; }}
      .v {{ font-family: var(--font-mono); font-weight: 700; font-size: 25px; }}
      .s {{ color: #9be7b4; }}
      .nota {{ margin-top: 8px; padding: 14px 18px; border-left: 6px solid var(--amber); background: rgba(255,176,32,0.1); font-size: 27px; }}
      .cifras {{ left: 64px; right: 64px; top: 272px; }}
      .cif {{ display: grid; grid-template-columns: 92px 1fr; gap: 16px; align-items: center; min-height: 122px; margin-bottom: 12px; padding: 12px 16px 12px 10px;
        border-radius: 14px; background: rgba(11, 18, 24, 0.9); border: 2px solid var(--panel-edge); }}
      .cn {{ font-family: var(--font-mono); font-weight: 700; font-size: 29px; color: var(--amber); line-height: 1.2; }}
      .cd {{ font-size: 25px; line-height: 1.25; margin-top: 4px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="3" data-width="{W}" data-height="{H}">
      {lamina(1, "CURSO IFR · CAP. 1", "Clases de espacio aéreo", "Así se ordena el cielo en EE. UU. · FAA", svg1 + '<div class="escala">No está a escala</div>')}
      {lamina(2, "CURSO IFR · CAP. 1", "¿Quién entra y cómo?", "Requisito para entrar y separación entre aeronaves", '<div class="tabla">' + tabla + '</div>',
              FUENTE + " Separación: AIM 3-2.")}
      {lamina(3, "CURSO IFR · CAP. 1", "Las cifras clave", "Dimensiones típicas · cada área se diseña a la medida", '<div class="cifras">' + cifras + '</div>')}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
(D / "index.html").write_text(html, encoding="utf-8")
print("IG01 ok")
