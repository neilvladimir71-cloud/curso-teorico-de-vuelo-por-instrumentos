"""Dibujos SVG reutilizables de aeronave e instrumentos (regla 4B, desde EP40).

Uso (desde el build.py de un episodio):
    import sys; sys.path.insert(0, "tools"); from instrumentos import *
Cada pieza expone un grupo con id para animarlo con GSAP usando svgOrigin = su centro:
    avion_lateral(id, cx, cy) cabeceo: rotation negativa = nariz arriba (svgOrigin: "cx cy")
    avion_atras(id, cx, cy)   alabeo: tl.to("#id", {rotation: -20, svgOrigin: "cx cy"})  (negativo = ala izquierda abajo)
    indicador(pfx, cx, cy)    horizonte "#pfx-hz": rotation = −alabeo del avión; y = +2 px por grado de nariz arriba
    altimetro(pfx, cx, cy)    aguja "#pfx-ag": rotation negativa = pierde altitud
    vario(pfx, cx, cy)        aguja "#pfx-ag": 0 = nivel; negativa = desciende, positiva = asciende
    piloto(id, cx, base)      cabeza y hombros de frente; se inclina rotando sobre (cx, base)
"""

import math

M = 'font-family="JetBrains Mono, monospace" font-weight="700"'


def cielo(w, h, id_="cielo", y=0):
    return (f'<defs><linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="var(--sky-top)" /><stop offset="1" stop-color="var(--sky-low)" /></linearGradient></defs>'
            f'<rect x="0" y="{y}" width="{w}" height="{h}" fill="url(#{id_})" />')


def avion_atras(id_, cx, cy, col="var(--ink)", s=1.0, linea=False):
    """Avión visto desde atrás: alas, fuselaje, estabilizador y deriva."""
    estilo = f'fill="none" stroke="{col}" stroke-width="4" stroke-dasharray="10 7"' if linea else f'fill="{col}"'
    return (f'<g id="{id_}"><g transform="translate({cx} {cy}) scale({s})">'
            f'<path d="M-230 -4 L-26 -10 L26 -10 L230 -4 L230 6 L26 10 L-26 10 L-230 6 Z" {estilo} />'
            f'<circle cx="0" cy="0" r="30" {estilo} />'
            f'<path d="M-70 -34 L70 -34 L70 -26 L-70 -26 Z" {estilo} />'
            f'<path d="M-5 -30 L-4 -92 L4 -92 L5 -30 Z" {estilo} /></g></g>')


def avion_lateral(id_, cx, cy, col="var(--ink)", s=1.0, linea=False):
    """Avión de perfil con la nariz a la derecha. Cabeceo: rotation negativa = nariz arriba (svgOrigin = cx cy)."""
    estilo = f'fill="none" stroke="{col}" stroke-width="4" stroke-dasharray="10 7"' if linea else f'fill="{col}"'
    ala = 'fill="none"' if linea else 'fill="#5b7894"'
    return (f'<g id="{id_}"><g transform="translate({cx} {cy}) scale({s})">'
            f'<path d="M-120 -6 L60 -12 Q112 -10 122 0 Q112 10 60 10 L-120 6 Z" {estilo} />'
            f'<path d="M-118 -6 L-130 -50 L-106 -50 L-84 -8 Z" {estilo} />'
            f'<path d="M-128 -3 L-88 -3 L-88 3 L-128 3 Z" {estilo} />'
            f'<path d="M-22 -2 L42 -2 L46 5 L-26 5 Z" {ala} stroke="{col}" stroke-width="2" />'
            f'<path d="M70 -8 L96 -8 L104 -2 L70 -2 Z" fill="#0b2f63" opacity="{0 if linea else 0.8}" /></g></g>')


def _bisel(cx, cy, r):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#3b4652" stroke-width="{max(6, r // 12)}" />'


def indicador(pfx, cx, cy, r=118):
    """Indicador de actitud: #pfx-hz (cielo/tierra) gira sobre (cx, cy); avioncito y escala de alabeo fijos."""
    marcas = "".join(
        f'<line x1="{cx}" y1="{cy - r + 4}" x2="{cx}" y2="{cy - r + (r // 5 if a % 30 == 0 else r // 8)}" stroke="var(--ink)" stroke-width="4" '
        f'transform="rotate({a} {cx} {cy})" />' for a in (-60, -30, -20, -10, 10, 20, 30, 60))
    w = round(r * 0.6)
    return (f'<defs><clipPath id="{pfx}-clip"><circle cx="{cx}" cy="{cy}" r="{r}" /></clipPath></defs>'
            f'<g clip-path="url(#{pfx}-clip)"><g id="{pfx}-hz">'
            f'<rect x="{cx - 2 * r}" y="{cy - 2 * r}" width="{4 * r}" height="{2 * r}" fill="var(--sky)" />'
            f'<rect x="{cx - 2 * r}" y="{cy}" width="{4 * r}" height="{2 * r}" fill="var(--earth)" />'
            f'<line x1="{cx - 2 * r}" y1="{cy}" x2="{cx + 2 * r}" y2="{cy}" stroke="var(--ink)" stroke-width="4" />'
            f'</g></g>{_bisel(cx, cy, r)}{marcas}'
            f'<path d="M{cx} {cy - r + 6} l-10 -2 l10 18 l10 -18 Z" fill="var(--amber)" />'
            f'<path d="M{cx - w} {cy} L{cx - 20} {cy} L{cx} {cy + 16} L{cx + 20} {cy} L{cx + w} {cy}" fill="none" stroke="var(--amber)" stroke-width="7" stroke-linejoin="round" />'
            f'<circle cx="{cx}" cy="{cy}" r="5" fill="var(--amber)" />')


def altimetro(pfx, cx, cy, r=90):
    """Altímetro simplificado: esfera con 0, 2, 4, 6, 8 y aguja larga #pfx-ag (una vuelta = 1,000 ft)."""
    nums = "".join(
        f'<text x="{cx + (r - 30) * math.sin(math.radians(n * 36)):.1f}" '
        f'y="{cy - (r - 30) * math.cos(math.radians(n * 36)) + 9:.1f}" text-anchor="middle" {M} font-size="28" fill="var(--ink)">{n}</text>'
        for n in range(0, 10, 2))
    ticks = "".join(f'<line x1="{cx}" y1="{cy - r + 4}" x2="{cx}" y2="{cy - r + 12}" stroke="var(--ink)" stroke-width="3" transform="rotate({a} {cx} {cy})" />'
                    for a in range(0, 360, 36))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0a0f14" />{_bisel(cx, cy, r)}{ticks}{nums}'
            f'<g id="{pfx}-ag"><path d="M{cx - 4} {cy + 10} L{cx} {cy - r + 16} L{cx + 4} {cy + 10} Z" fill="var(--ink)" /></g>'
            f'<circle cx="{cx}" cy="{cy}" r="6" fill="var(--ink)" />')


def vario(pfx, cx, cy, r=90):
    """Variómetro: 0 a las 9 en punto; arriba = asciende, abajo = desciende. Aguja #pfx-ag."""
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0a0f14" />{_bisel(cx, cy, r)}'
            f'<text x="{cx - r + 30}" y="{cy + 9}" {M} font-size="28" fill="var(--ink)">0</text>'
            f'<text x="{cx - 8}" y="{cy - r + 40}" {M} font-size="28" fill="var(--green)">↑</text>'
            f'<text x="{cx - 8}" y="{cy + r - 22}" {M} font-size="28" fill="var(--red)">↓</text>'
            f'<g id="{pfx}-ag"><path d="M{cx + 10} {cy - 4} L{cx - r + 18} {cy} L{cx + 10} {cy + 4} Z" fill="var(--ink)" /></g>'
            f'<circle cx="{cx}" cy="{cy}" r="6" fill="var(--ink)" />')


def piloto(id_, cx, base, col="var(--ink)"):
    """Piloto de frente (cabeza y hombros); #id_ se inclina rotando sobre la base."""
    return (f'<g id="{id_}"><path d="M{cx - 70} {base} Q{cx - 66} {base - 60} {cx} {base - 66} Q{cx + 66} {base - 60} {cx + 70} {base} Z" fill="#1a2c3e" stroke="{col}" stroke-width="4" />'
            f'<circle cx="{cx}" cy="{base - 112}" r="40" fill="#1a2c3e" stroke="{col}" stroke-width="4" />'
            f'<line x1="{cx}" y1="{base - 190}" x2="{cx}" y2="{base}" stroke="var(--green)" stroke-width="2" stroke-dasharray="6 6" opacity="0.6" /></g>')
