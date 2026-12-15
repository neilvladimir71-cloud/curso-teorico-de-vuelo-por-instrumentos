"""Instrumentos SVG del tablero (velocímetro, rosa de rumbos, coordinador, six-pack) para tráilers y episodios.
Uso: sys.path.insert(0, "tools"); from tablero import sixpack, velocimetro, rumbo, coordinador, arco, pol, bisel
"""
import math

from instrumentos import M, altimetro, indicador, vario
from trailer import t


def pol(cx, cy, r, a):
    """Punto a radio r y ángulo a (grados desde las 12, sentido horario)."""
    return cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a))


def arco(cx, cy, r, a0, a1, col, w):
    x0, y0 = pol(cx, cy, r, a0)
    x1, y1 = pol(cx, cy, r, a1)
    return f'<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 {int(a1 - a0 > 180)} 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" />'


def bisel(cx, cy, r):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0a0f14" /><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#3b4652" stroke-width="{max(6, r // 12)}" />'


def velocimetro(pfx, cx, cy, r):
    """Indicador de velocidad: arcos blanco/verde/amarillo, línea roja y aguja #pfx-ag (rotation = grados desde las 12)."""
    w = max(8, r // 9)
    ticks = "".join(f'<line x1="{cx}" y1="{cy - r + 6}" x2="{cx}" y2="{cy - r + 6 + r // 8}" stroke="#e9f1f5" stroke-width="3" transform="rotate({a} {cx} {cy})" />' for a in range(0, 360, 30))
    return (bisel(cx, cy, r) + ticks + arco(cx, cy, r - w, 30, 110, "#e9f1f5", w) + arco(cx, cy, r - 2 * w, 60, 220, "#3ddc84", w)
            + arco(cx, cy, r - 2 * w, 220, 270, "#ffb020", w)
            + f'<line x1="{cx}" y1="{cy - r + 4}" x2="{cx}" y2="{cy - r + 4 + 3 * w}" stroke="#ff4d4d" stroke-width="{w * 0.7:.0f}" transform="rotate(272 {cx} {cy})" />'
            + f'<g id="{pfx}-ag"><path d="M{cx - r * 0.05:.0f} {cy + r * 0.12:.0f} L{cx} {cy - r * 0.82:.0f} L{cx + r * 0.05:.0f} {cy + r * 0.12:.0f} Z" fill="#e9f1f5" /></g>'
            + f'<circle cx="{cx}" cy="{cy}" r="{r * 0.07:.0f}" fill="#e9f1f5" />'
            + t(cx, cy + r * 0.45, "KNOTS", "#e9f1f5", max(16, r // 7)))


def rumbo(pfx, cx, cy, r, letras=True):
    """Rosa de rumbos (#pfx-card gira sobre cx cy) con índice ámbar fijo arriba."""
    card = ""
    for a in range(0, 360, 10):
        largo = r // 6 if a % 30 == 0 else r // 12
        card += f'<line x1="{cx}" y1="{cy - r + 8}" x2="{cx}" y2="{cy - r + 8 + largo}" stroke="#e9f1f5" stroke-width="3" transform="rotate({a} {cx} {cy})" />'
    if letras:
        for a, s in ((0, "N"), (90, "E"), (180, "S"), (270, "W"), (30, "3"), (60, "6"), (120, "12"), (150, "15"), (210, "21"), (240, "24"), (300, "30"), (330, "33")):
            big = s in "NESW"
            col = "#ffb020" if s == "N" else "#e9f1f5"
            size = r // 4 if big else r // 7
            card += f'<text x="{cx}" y="{cy - r + 8 + r // 6 + size}" text-anchor="middle" {M} font-size="{size}" fill="{col}" transform="rotate({a} {cx} {cy})">{s}</text>'
    return (bisel(cx, cy, r) + f'<g id="{pfx}-card">{card}</g>'
            + f'<path d="M{cx} {cy - r + 4} l-{r // 10} -{r // 12} h{r // 5} Z" fill="#ffb020" transform="rotate(180 {cx} {cy - r + 4})" />'
            + f'<path d="M{cx} {cy - r * 0.35:.0f} V{cy + r * 0.3:.0f} M{cx - r * 0.32:.0f} {cy - r * 0.05:.0f} H{cx + r * 0.32:.0f} M{cx - r * 0.14:.0f} {cy + r * 0.25:.0f} H{cx + r * 0.14:.0f}" stroke="#ffb020" stroke-width="{max(4, r // 18)}" stroke-linecap="round" />')


def coordinador(pfx, cx, cy, r):
    """Coordinador de viraje simplificado: avioncito y bola."""
    return (bisel(cx, cy, r) + f'<path d="M{cx - r * 0.6:.0f} {cy - 6} H{cx + r * 0.6:.0f}" stroke="#e9f1f5" stroke-width="{r // 12}" stroke-linecap="round" /><circle cx="{cx}" cy="{cy - 6}" r="{r // 8}" fill="#e9f1f5" />'
            + f'<rect x="{cx - r * 0.45:.0f}" y="{cy + r * 0.35:.0f}" width="{r * 0.9:.0f}" height="{r * 0.2:.0f}" rx="{r * 0.1:.0f}" fill="#1b2430" stroke="#e9f1f5" stroke-width="2" />'
            + f'<circle cx="{cx}" cy="{cy + r * 0.45:.0f}" r="{r * 0.08:.0f}" fill="#111" stroke="#e9f1f5" stroke-width="2" />')


def sixpack(pfx, x0, y0, dx, dy, r):
    """Seis instrumentos clásicos: VEL, ACTITUD, ALT / VIRAJE, RUMBO, VARIO. Cada uno en <g class="pfx-i">."""
    pos = [(x0 + c * dx, y0 + f * dy) for f in range(2) for c in range(3)]
    piezas = [velocimetro(f"{pfx}0", *pos[0], r), indicador(f"{pfx}1", *pos[1], r), altimetro(f"{pfx}2", *pos[2], r),
              coordinador(f"{pfx}3", *pos[3], r), rumbo(f"{pfx}4", *pos[4], r, letras=r > 100), vario(f"{pfx}5", *pos[5], r)]
    out = ""
    for i, ((cx, cy), p) in enumerate(zip(pos, piezas)):
        out += f'<g id="{pfx}-i{i}" class="{pfx}-i"><circle class="{pfx}-glow" cx="{cx}" cy="{cy}" r="{r + 16}" fill="none" stroke="#ffd06b" stroke-width="10" opacity="0" />{p}</g>'
    return out, pos
