"""Infografía IG02 · El six-pack (los seis instrumentos básicos). Carrusel 4:5 (1080×1350), 3 láminas.
Datos verificados en FAA-H-8083-15B Cap. 5 (2026-12-15): ASI = presión dinámica (pitot − estática), casi siempre en nudos (5-8);
VSI con retraso de unos segundos, útil para la tendencia (5-8); giróscopos con fuentes eléctricas o neumáticas separadas para que
una sola falla no deje sin instrumentos (5-17); indicador de rumbo: deriva aparente 15°/h, compararlo con la brújula al menos cada
15 minutos (5-19); actitud: marcas de alabeo 10°, 20°, 30°, 45° y 60° (5-18); coordinador: siente alabeo y guiñada, "2 MIN TURN" (5-20).
Ejecutar desde la raíz:  python infografias/IG02-six-pack/build.py
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, "tools")
from infografia import lamina, pagina
from instrumentos import indicador
from tablero import arco, bisel, pol, rumbo

D = Path(__file__).parent
CIAN, CORAL = "#22d3ee", "#ff7a45"          # pitot-estáticos / giroscópicos (tokens --cyan y --coral)


def txt(x, y, s, col="#e9f1f5", tam=20, peso=700, fam="JetBrains Mono", ancla="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{ancla}" font-family="{fam}" font-weight="{peso}" font-size="{tam}" fill="{col}">{s}</text>'


def aguja(cx, cy, r, ang, larga=0.8):
    x, y = pol(cx, cy, r * larga, ang)
    return (f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#e9f1f5" stroke-width="{max(4, r / 22):.1f}" stroke-linecap="round" />'
            f'<circle cx="{cx}" cy="{cy}" r="{max(5, r / 14):.1f}" fill="#e9f1f5" />')


def asi(cx, cy, r):
    """Velocímetro con cifras (ejemplo): 40–160 nudos entre 30° y 270°."""
    w = max(7, r // 10)
    k = lambda kt: 30 + (kt - 40) * 2.0
    s = bisel(cx, cy, r)
    s += arco(cx, cy, r - w * 0.6, k(45), k(90), "#e9f1f5", w) + arco(cx, cy, r - w * 1.6, k(55), k(130), "#3ddc84", w) + arco(cx, cy, r - w * 1.6, k(130), k(160), "#ffb020", w)
    x0, y0 = pol(cx, cy, r - 4, k(160)); x1, y1 = pol(cx, cy, r - 4 - 3 * w, k(160))
    s += f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#ff4d4d" stroke-width="{w * 0.8:.0f}" />'
    for kt in range(40, 161, 20 if r > 70 else 40):
        x, y = pol(cx, cy, r * 0.62, k(kt))
        s += txt(x, y + r * 0.07, kt, tam=max(14, r // 7))
    for kt in range(40, 161, 10):
        a, b = pol(cx, cy, r - 6, k(kt)), pol(cx, cy, r - 6 - (r // 9 if kt % 20 == 0 else r // 16), k(kt))
        s += f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#e9f1f5" stroke-width="2.5" />'
    return s + (txt(cx, cy + r * 0.38, "KNOTS", tam=max(12, r // 10)) if r > 70 else "") + aguja(cx, cy, r, k(95))


def vsi(cx, cy, r):
    """Variómetro (cientos de ft/min): 0 a las 9; arriba UP, abajo DOWN."""
    s = bisel(cx, cy, r)
    for v, a in ((0, 270), (5, 305), (10, 340), (15, 15), (20, 50)) if r > 70 else ((0, 270), (10, 340), (20, 50)):
        for sig, ang in ((1, a), (-1, 540 - a)) if v else ((1, a),):
            x, y = pol(cx, cy, r * 0.64, ang % 360)
            s += txt(x, y + r * 0.07, v, tam=max(14, r // 7))
            p, q = pol(cx, cy, r - 6, ang % 360), pol(cx, cy, r - 6 - r // 9, ang % 360)
            s += f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="#e9f1f5" stroke-width="2.5" />'
    if r > 70:
        s += txt(cx + r * 0.2, cy - r * 0.24, "UP", "#3ddc84", max(12, r // 9)) + txt(cx + r * 0.2, cy + r * 0.34, "DOWN", "#ff4d4d", max(12, r // 9))
        s += txt(cx + r * 0.42, cy + r * 0.06, "×100", "#8a9ea9", max(10, r // 10)) + txt(cx + r * 0.42, cy + r * 0.17, "FPM", "#8a9ea9", max(10, r // 10))
    return s + aguja(cx, cy, r, 288, 0.78)


def coord(cx, cy, r):
    """Coordinador de viraje: avioncito, marcas L/R de viraje estándar, bola en su tubo."""
    s = bisel(cx, cy, r)
    for a in (-90, 90, -112, 112):
        p, q = pol(cx, cy, r - 6, a), pol(cx, cy, r - 6 - r // 7, a)
        s += f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="#e9f1f5" stroke-width="{max(3, r // 25)}" />'
    lx, ly = pol(cx, cy, r * 0.78, -112); rx_, ry_ = pol(cx, cy, r * 0.78, 112)
    s += txt(lx, ly + r * 0.2, "L", tam=max(14, r // 7)) + txt(rx_, ry_ + r * 0.2, "R", tam=max(14, r // 7))
    s += txt(cx, cy - r * 0.45, "2 MIN", tam=max(10, r // 8))
    s += (f'<g transform="rotate(-8 {cx} {cy})"><path d="M{cx - r * 0.62:.0f} {cy} H{cx + r * 0.62:.0f}" stroke="#e9f1f5" stroke-width="{max(5, r // 12)}" stroke-linecap="round" />'
          f'<circle cx="{cx}" cy="{cy}" r="{r // 9}" fill="#e9f1f5" /><path d="M{cx} {cy - r * 0.22:.0f} V{cy}" stroke="#e9f1f5" stroke-width="{max(4, r // 18)}" /></g>')
    tw, th = r * 0.92, r * 0.2
    s += (f'<rect x="{cx - tw / 2:.0f}" y="{cy + r * 0.4:.0f}" width="{tw:.0f}" height="{th:.0f}" rx="{th / 2:.0f}" fill="#d9e3ea" opacity="0.18" stroke="#e9f1f5" stroke-width="2" />'
          f'<line x1="{cx - th * 0.75:.0f}" y1="{cy + r * 0.4:.0f}" x2="{cx - th * 0.75:.0f}" y2="{cy + r * 0.4 + th:.0f}" stroke="#e9f1f5" stroke-width="2" />'
          f'<line x1="{cx + th * 0.75:.0f}" y1="{cy + r * 0.4:.0f}" x2="{cx + th * 0.75:.0f}" y2="{cy + r * 0.4 + th:.0f}" stroke="#e9f1f5" stroke-width="2" />'
          f'<circle cx="{cx}" cy="{cy + r * 0.5:.0f}" r="{th * 0.42:.0f}" fill="#05080b" stroke="#e9f1f5" stroke-width="2" />')
    return s + (txt(cx, cy + r * 0.8, "NO PITCH INFORMATION", "#8a9ea9", max(8, r // 15)) if r > 70 else "")


def alt(cx, cy, r):
    """Altímetro de dos agujas (ejemplo: 3,000 ft): cifras 0–9, aguja larga = cientos, corta = miles."""
    s = bisel(cx, cy, r)
    for n in range(10):
        x, y = pol(cx, cy, r * 0.68, n * 36)
        s += txt(x, y + r * 0.08, n, tam=max(11, r // 5))
        for m in range(5):
            a, b = pol(cx, cy, r - 6, n * 36 + m * 7.2), pol(cx, cy, r - 6 - (r // 8 if m == 0 else r // 16), n * 36 + m * 7.2)
            s += f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#e9f1f5" stroke-width="{2.5 if m == 0 else 1.5}" />'
    if r > 70:
        s += f'<rect x="{cx + r * 0.22:.0f}" y="{cy - r * 0.1:.0f}" width="{r * 0.5:.0f}" height="{r * 0.2:.0f}" rx="3" fill="#05080b" stroke="#55606c" />' + txt(cx + r * 0.47, cy + r * 0.06, "29.92", tam=max(10, r // 10))
    x, y = pol(cx, cy, r * 0.42, 108)
    s += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#e9f1f5" stroke-width="{max(5, r / 12):.1f}" stroke-linecap="round" />'
    return s + aguja(cx, cy, r, 0, 0.82)


def ai(cx, cy, r):
    return indicador(f"i{cx}{cy}", cx, cy, r)


def hi(cx, cy, r):
    return rumbo(f"h{cx}{cy}", cx, cy, r, letras=True)


INSTR = [("VELOCÍMETRO", asi, CIAN), ("INDICADOR DE ACTITUD", ai, CORAL), ("ALTÍMETRO", alt, CIAN),
         ("COORDINADOR DE VIRAJE", coord, CORAL), ("INDICADOR DE RUMBO", hi, CORAL), ("VARIÓMETRO", vsi, CIAN)]


def anillo(cx, cy, r, col):
    return f'<circle cx="{cx}" cy="{cy}" r="{r + 12}" fill="none" stroke="{col}" stroke-width="6" opacity="0.95" />'


# ---------- lámina 1: el panel en 3D ----------
PW, PH, R1 = 900, 660, 112
panel = f'<svg width="{PW}" height="{PH}" viewBox="0 0 {PW} {PH}">'
panel += ('<defs><linearGradient id="metal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a3440" /><stop offset="1" stop-color="#141b23" /></linearGradient></defs>'
          f'<rect x="0" y="0" width="{PW}" height="{PH}" rx="36" fill="url(#metal)" stroke="#3b4652" stroke-width="4" />')
for i, (nom, f, col) in enumerate(INSTR):
    cx, cy = 170 + (i % 3) * 280, 150 + (i // 3) * 300
    panel += anillo(cx, cy, R1, col) + f(cx, cy, R1)
    panel += (f'<rect x="{cx - 118}" y="{cy + R1 + 20}" width="236" height="34" rx="6" fill="#0b1218" stroke="{col}" stroke-width="2" />'
              + txt(cx, cy + R1 + 44, nom, col, 17 if len(nom) > 16 else 20))
for x, y in ((26, 26), (PW - 26, 26), (26, PH - 26), (PW - 26, PH - 26)):
    panel += f'<circle cx="{x}" cy="{y}" r="9" fill="#55606c" /><line x1="{x - 6}" y1="{y}" x2="{x + 6}" y2="{y}" stroke="#2a3440" stroke-width="3" />'
panel += "</svg>"
lam1 = (f'<div class="esc3d"><div class="panel3d">{panel}</div></div>'
        '<div class="leyenda"><div><i style="background:#22d3ee"></i><b>PITOT-ESTÁTICOS</b> velocímetro · altímetro · variómetro</div>'
        '<div><i style="background:#ff7a45"></i><b>GIROSCÓPICOS</b> actitud · coordinador · rumbo</div></div>')

# ---------- lámina 2: de dónde sale cada lectura ----------
def mini(f, cx, cy, r, col):
    return anillo(cx, cy, r - 4, col) + f(cx, cy, r)


s2a = '<svg width="952" height="420" viewBox="0 0 952 420">'
s2a += f'<rect x="0" y="0" width="952" height="420" rx="20" fill="rgba(11,18,24,0.92)" stroke="{CIAN}" stroke-width="3" />'
s2a += txt(28, 50, "PITOT-ESTÁTICOS", CIAN, 30, ancla="start", fam="Oswald")
s2a += txt(28, 84, "miden presión de aire", "#e9f1f5", 22, 500, "Inter", "start")
# tubo pitot y toma estática
s2a += ('<g transform="translate(46 150)"><path d="M0 -9 H150 A9 9 0 0 1 150 9 H0 Z" fill="#cfd8dd" /><ellipse cx="0" cy="0" rx="4" ry="9" fill="#05080b" />'
        '<path d="M108 9 L120 52 H146 L150 9 Z" fill="#9aa7b0" /><rect x="96" y="52" width="74" height="8" rx="3" fill="#55606c" /></g>'
        '<path d="M14 120 H38" stroke="#ffb020" stroke-width="4" /><path d="M38 120 l-10 -6 v12 Z" fill="#ffb020" />')
s2a += txt(14, 112, "aire", "#ffb020", 16, 600, "Inter", "start")
s2a += txt(120, 236, "TUBO PITOT", "#ffb020", 18) + txt(120, 258, "presión total", "#e9f1f5", 17, 500, "Inter")
s2a += f'<circle cx="110" cy="310" r="20" fill="#0b1218" stroke="#cfd8dd" stroke-width="5" /><circle cx="110" cy="310" r="6" fill="#cfd8dd" />'
s2a += txt(110, 356, "TOMA ESTÁTICA", CIAN, 18) + txt(110, 378, "presión del aire quieto", "#e9f1f5", 17, 500, "Inter")
G2 = [(asi, 470, "VELOCÍMETRO", "total − estática"), (alt, 650, "ALTÍMETRO", "estática"), (vsi, 830, "VARIÓMETRO", "cambio de estática")]
s2a += f'<path d="M205 150 H{G2[0][1]} V170" fill="none" stroke="#ffb020" stroke-width="6" />'
s2a += f'<path d="M130 310 H{G2[2][1]} M{G2[0][1]} 310 V292 M{G2[1][1]} 310 V292 M{G2[2][1]} 310 V292" fill="none" stroke="{CIAN}" stroke-width="6" />'
for f, x, n, d in G2:
    s2a += mini(f, x, 232, 58, CIAN) + txt(x, 346, n, "#e9f1f5", 18) + txt(x, 372, d, "#ffb020" if "total" in d else CIAN, 18, 600, "Inter")
s2a += "</svg>"

s2b = '<svg width="952" height="400" viewBox="0 0 952 400">'
s2b += f'<rect x="0" y="0" width="952" height="400" rx="20" fill="rgba(11,18,24,0.92)" stroke="{CORAL}" stroke-width="3" />'
s2b += txt(28, 50, "GIROSCÓPICOS", CORAL, 30, ancla="start", fam="Oswald")
s2b += txt(28, 84, "un trompo que gira muy rápido y mantiene su posición", "#e9f1f5", 22, 500, "Inter", "start")
# giróscopo
s2b += ('<g transform="translate(110 210)"><ellipse cx="0" cy="0" rx="62" ry="62" fill="none" stroke="#cfd8dd" stroke-width="4" />'
        '<ellipse cx="0" cy="0" rx="62" ry="20" fill="none" stroke="#cfd8dd" stroke-width="4" />'
        f'<ellipse cx="0" cy="0" rx="40" ry="40" fill="{CORAL}" opacity="0.85" /><ellipse cx="0" cy="0" rx="40" ry="12" fill="#05080b" opacity="0.35" />'
        '<line x1="0" y1="-78" x2="0" y2="78" stroke="#cfd8dd" stroke-width="5" />'
        '<path d="M-52 -46 A70 70 0 0 1 52 -46" fill="none" stroke="#ffb020" stroke-width="4" /><path d="M52 -46 l-14 -2 l8 -11 Z" fill="#ffb020" /></g>')
G3 = [(ai, 470, "ACTITUD"), (coord, 650, "COORDINADOR"), (hi, 830, "RUMBO")]
for f, x, n in G3:
    s2b += mini(f, x, 200, 58, CORAL) + txt(x, 300, n, "#e9f1f5", 18)
s2b += f'<path d="M190 200 H{G3[0][1] - 70} M{G3[0][1] + 70} 200 H{G3[1][1] - 70} M{G3[1][1] + 70} 200 H{G3[2][1] - 70}" stroke="{CORAL}" stroke-width="5" stroke-dasharray="10 8" />'
s2b += txt(476, 346, "Fuentes separadas, eléctricas o neumáticas (vacío):", "#e9f1f5", 22, 600, "Inter")
s2b += txt(476, 376, "una sola falla no te deja sin instrumentos.", "#ffb020", 22, 700, "Inter")
s2b += "</svg>"
lam2 = f'<div class="bloque" style="top:268px">{s2a}</div><div class="bloque" style="top:708px">{s2b}</div>'

# ---------- lámina 3: qué te dice cada uno ----------
DICE = [
    ("Velocidad respecto al aire, casi siempre en nudos.", "Mide la presión dinámica: pitot menos estática."),
    ("Cabeceo y alabeo frente al horizonte.", "Marcas de alabeo: 10°, 20°, 30°, 45° y 60°."),
    ("Altitud, a partir de la presión estática.", "Ajusta siempre el reglaje altimétrico."),
    ("Régimen de alabeo y de viraje; la bola, la coordinación.", "Marca de viraje estándar: 2&nbsp;MIN&nbsp;=&nbsp;360°."),
    ("Rumbo, con giróscopo (sin los errores de la brújula).", "Compáralo con la brújula al menos cada 15 min."),
    ("Ascenso o descenso en pies por minuto.", "Muestra la tendencia, con unos segundos de retraso."),
]
tarj = ""
for (nom, f, col), (a, b) in zip(INSTR, DICE):
    g = f'<svg width="124" height="124" viewBox="0 0 124 124">{anillo(62, 62, 50, col)}{f(62, 62, 50)}</svg>'
    tarj += (f'<div class="tj" style="border-color:{col}">{g}<div><div class="tn" style="color:{col}">{nom}</div>'
             f'<div class="ta">{a}</div><div class="tb">{b}</div></div></div>')
lam3 = f'<div class="tarjetas">{tarj}</div>'

CSS = """
      :root { --sky: #1e6fd9; --earth: #8a5a2b; --green: #3ddc84; --red: #ff4d4d; }
      .esc3d { left: 0; right: 0; top: 270px; height: 760px; perspective: 1500px; display: flex; justify-content: center; align-items: center; }
      .panel3d { width: 900px; height: 660px; transform: rotateX(20deg) rotateY(-16deg) rotateZ(1deg); transform-style: preserve-3d;
        filter: drop-shadow(0 40px 40px rgba(0,0,0,0.7)) drop-shadow(-14px 14px 0 #0b1016) drop-shadow(-6px 6px 0 #1b232c); }
      .leyenda { left: 64px; right: 64px; top: 1040px; display: grid; gap: 12px; font-size: 27px; }
      .leyenda div { display: flex; align-items: center; gap: 14px; padding: 12px 18px; border-radius: 12px; background: rgba(11,18,24,0.9); border: 2px solid var(--panel-edge); }
      .leyenda i { width: 26px; height: 26px; border-radius: 50%; flex: none; }
      .leyenda b { font-family: var(--font-mono); font-size: 24px; margin-right: 6px; }
      .bloque { left: 64px; }
      .tarjetas { left: 64px; right: 64px; top: 268px; display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
      .tj { display: grid; grid-template-columns: 124px 1fr; gap: 12px; align-items: center; min-height: 290px; padding: 14px; border-radius: 16px;
        background: rgba(11,18,24,0.92); border: 3px solid; }
      .tn { font-family: var(--font-display); font-weight: 700; font-size: 27px; line-height: 1.05; text-transform: uppercase; margin-bottom: 8px; }
      .ta { font-size: 24px; line-height: 1.25; }
      .tb { margin-top: 8px; font-size: 22px; line-height: 1.25; color: #ffb020; font-weight: 600; }
"""
L = [
    lamina(1, 3, "CURSO IFR · CAP. 5", "El six-pack", "Los seis instrumentos básicos de vuelo · FAA", lam1),
    lamina(2, 3, "CURSO IFR · CAP. 5", "Dos familias", "¿De dónde sale cada lectura?", lam2),
    lamina(3, 3, "CURSO IFR · CAP. 5", "Qué te dice cada uno", "La lectura clave y el detalle que no debes olvidar", lam3),
]
(D / "index.html").write_text(pagina(L, CSS), encoding="utf-8")
print("IG02 ok")
