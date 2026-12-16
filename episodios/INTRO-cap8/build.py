"""Introducción del Capítulo 8 (tráiler vertical). Ejecutar desde la raíz: python episodios/INTRO-cap8/build.py"""
import sys
from pathlib import Path

sys.path.insert(0, "tools")
from instrumentos import indicador
from tablero import arco, bisel
from trailer import escena, grad, invitacion, montar, portada, svg, t

EP = Path("episodios/INTRO-cap8")
TIT = "Vuelo por actitud en helicóptero"
E = []
OSC = "#0a0f14"
nube = lambda x, y, s=1.0, op=0.9: (f'<g fill="#e6e9f2" opacity="{op}"><ellipse cx="{x}" cy="{y}" rx="{90 * s:.0f}" ry="{30 * s:.0f}" />'
                                    f'<ellipse cx="{x + 40 * s:.0f}" cy="{y - 24 * s:.0f}" rx="{56 * s:.0f}" ry="{32 * s:.0f}" />'
                                    f'<ellipse cx="{x - 44 * s:.0f}" cy="{y - 12 * s:.0f}" rx="{44 * s:.0f}" ry="{24 * s:.0f}" /></g>')


def heli_frente(i, cx, cy, s=1.0):
    """Helicóptero visto de frente: cabina, patines, mástil y las palas (#i-pala gira en escala X)."""
    return (f'<g id="{i}"><g transform="translate({cx} {cy}) scale({s})">'
            f'<ellipse cx="0" cy="0" rx="70" ry="62" fill="{OSC}" /><ellipse cx="0" cy="-8" rx="52" ry="40" fill="#3b5a7a" opacity="0.85" />'
            f'<path d="M-4 -62 L-4 -92 L4 -92 L4 -62 Z" fill="{OSC}" />'
            f'<g id="{i}-pala"><rect x="-300" y="-98" width="600" height="9" rx="4" fill="{OSC}" /></g>'
            f'<path d="M-40 56 L-62 92 M40 56 L62 92" stroke="{OSC}" stroke-width="9" />'
            f'<path d="M-96 92 L-30 92 M30 92 L96 92" stroke="{OSC}" stroke-width="10" stroke-linecap="round" /></g></g>')


def heli_lado(i, cx, cy, s=1.0, col="#e9f1f5"):
    """Helicóptero de perfil, nariz a la derecha."""
    return (f'<g id="{i}"><g transform="translate({cx} {cy}) scale({s})">'
            f'<path d="M-40 -30 Q30 -50 70 -10 Q80 20 40 30 L-40 30 Q-60 0 -40 -30 Z" fill="{col}" />'
            f'<path d="M30 -30 Q62 -20 70 -6 L36 -6 Z" fill="#3b5a7a" />'
            f'<path d="M-50 -10 L-190 -4 L-190 4 L-50 12 Z" fill="{col}" /><path d="M-190 -4 L-200 -40 L-186 -40 L-180 0 Z" fill="{col}" />'
            f'<path d="M-4 -40 L-4 -58 L6 -58 L6 -40 Z" fill="{col}" /><rect x="-170" y="-64" width="340" height="7" rx="3" fill="{col}" />'
            f'<path d="M-30 30 L-36 48 M30 30 L36 48 M-60 48 L70 48" stroke="{col}" stroke-width="6" stroke-linecap="round" /></g></g>')


def ciclico(i, x, base, col="#c9d3dc"):
    """Palanca del cíclico (vertical, gira sobre su base)."""
    return (f'<g id="{i}"><rect x="{x - 9}" y="{base - 190}" width="18" height="190" rx="8" fill="{col}" />'
            f'<rect x="{x - 22}" y="{base - 250}" width="44" height="74" rx="20" fill="{col}" />'
            f'<circle cx="{x + 4}" cy="{base - 232}" r="8" fill="#ff4d4d" /></g>'
            f'<ellipse cx="{x}" cy="{base}" rx="60" ry="16" fill="#1b2430" />')


def colectivo(i, x0, y0, largo=230, col="#c9d3dc"):
    """Palanca del colectivo: pivote atrás a la izquierda, sube hacia la derecha (rotation negativa = arriba)."""
    return (f'<circle cx="{x0}" cy="{y0}" r="18" fill="#1b2430" />'
            f'<g id="{i}"><rect x="{x0}" y="{y0 - 9}" width="{largo}" height="18" rx="8" fill="{col}" />'
            f'<rect x="{x0 + largo - 70}" y="{y0 - 20}" width="80" height="40" rx="14" fill="{col}" />'
            f'<rect x="{x0 + largo - 60}" y="{y0 - 22}" width="10" height="44" fill="#ffb020" /></g>')


def medidor(i, cx, cy, r, rot, etiqueta, verde=(60, 220)):
    """Medidor de arco con aguja #i-ag (rotation desde las 12) y franja verde."""
    w = max(8, r // 9)
    return (bisel(cx, cy, r) + arco(cx, cy, r - w, verde[0], verde[1], "#3ddc84", w)
            + f'<g id="{i}-ag"><path d="M{cx - 5} {cy + 10} L{cx} {cy - r * 0.8:.0f} L{cx + 5} {cy + 10} Z" fill="#e9f1f5" /></g>'
            + f'<circle cx="{cx}" cy="{cy}" r="7" fill="#e9f1f5" />' + t(cx, cy + r + 34, etiqueta, "#e9f1f5", 26))


# 0) Portada: helicóptero de frente dentro de la nube (violeta, distinto de los capítulos anteriores), palas girando
fondo = svg(grad("o-g", "#1a0b3d", "#7c5cc4")
            + f'<g id="o-niebla">{nube(200, 1150, 1.5, 0.45)}{nube(880, 1220, 1.3, 0.4)}{nube(560, 1640, 2.0, 0.55)}{nube(120, 1560, 1.4, 0.5)}</g>'
            + heli_frente("o-h", 540, 1400, 1.25)
            + f'<g id="o-niebla2">{nube(820, 1480, 1.6, 0.35)}{nube(330, 1700, 1.8, 0.4)}</g>')
E.append(portada("8", TIT, "violet", fondo, {"hel": "helicóptero-0.2"},
    js=['tl.fromTo("#o-h-pala", { scaleX: 1 }, { scaleX: 0.15, transformOrigin: "50% 50%", duration: 0.12, ease: "sine.inOut", yoyo: true, repeat: 31 }, 0);',
        'tl.to("#o-h", { y: -14, duration: 1.0, ease: "sine.inOut", yoyo: true, repeat: 3 }, 0);',
        'tl.to("#o-niebla", { x: -90, duration: 4.0, ease: "none" }, 0);', 'tl.to("#o-niebla2", { x: 110, duration: 4.0, ease: "none" }, 0);']))

# 1) Mandos: el cíclico mueve la actitud, el colectivo la potencia; regla de 100 ft / 10 kt (pág. 8-3)
mandos = svg(grad("m-g", "#160b33", "#3b2a7a")
             + indicador("m1", 320, 760, 76) + ciclico("m-cic", 320, 1100) + t(320, 1138, "CÍCLICO", "#e9f1f5", 26) + t(730, 1138, "COLECTIVO", "#e9f1f5", 26)
             + medidor("m-pot", 760, 760, 76, 30, "POTENCIA") + colectivo("m-col", 600, 1060, 250)
             + f'<rect id="m-r1" x="230" y="672" width="180" height="440" rx="24" fill="none" stroke="#ffb020" stroke-width="8" opacity="0" />'
             + f'<rect id="m-r2" x="580" y="672" width="300" height="440" rx="24" fill="none" stroke="#22d3ee" stroke-width="8" opacity="0" />')
E.append(escena("mandos", "m", {"cic": "cíclico-0.2", "col": "colectivo-0.2", "cua": "cuándo-0.3"},
    [(mandos, None)],
    [("T.cic", "amber", "CÍCLICO", "La<br />actitud"), ("T.col", "cyan", "COLECTIVO", "La<br />potencia"),
     ("T.cua", "violet", "ERROR > 100 FT O > 10 KT", "Colectivo")],
    js=['tl.set("#m-pot-ag", { rotation: 30, svgOrigin: "760 760" }, 0);', 'tl.to("#m-r1", { opacity: 1, duration: 0.2 }, T.cic);',
        'tl.to("#m-cic", { rotation: -12, svgOrigin: "320 1100", duration: 0.6, ease: "sine.inOut", yoyo: true, repeat: 1 }, T.cic+0.1);',
        'tl.to("#m1-hz", { y: 22, svgOrigin: "320 760", duration: 0.6, ease: "sine.inOut", yoyo: true, repeat: 1 }, T.cic+0.1);',
        'tl.to("#m-r1", { opacity: 0, duration: 0.2 }, T.col-0.2);', 'tl.to("#m-r2", { opacity: 1, duration: 0.2 }, T.col);',
        'tl.to("#m-col", { rotation: -14, svgOrigin: "600 1060", duration: 0.7, ease: "power2.inOut" }, T.col+0.1);',
        'tl.to("#m-pot-ag", { rotation: 150, svgOrigin: "760 760", duration: 0.7, ease: "power2.inOut" }, T.col+0.1);']))

# 2) Viraje estándar a 60 nudos ≈ 9°: vista de cabina, parabrisas e indicador giran igual (banqueo a la izquierda)
WX0, WX1, WY0, WY1 = 140, 940, 690, 880
WC = (WY0 + WY1) // 2
ventana = (f'<defs><clipPath id="v-wclip"><rect x="{WX0}" y="{WY0}" width="{WX1 - WX0}" height="{WY1 - WY0}" rx="30" /></clipPath></defs>'
           f'<g clip-path="url(#v-wclip)"><g id="v-win">'
           f'<rect x="-200" y="{WC - 700}" width="1480" height="700" fill="var(--sky)" />'
           f'<rect x="-200" y="{WC}" width="1480" height="700" fill="var(--earth)" />'
           f'<path d="M-200 {WC} L120 {WC} Q220 {WC - 40} 330 {WC - 12} Q420 {WC - 50} 520 {WC} L760 {WC} Q850 {WC - 36} 960 {WC - 10} Q1060 {WC - 30} 1280 {WC} Z" fill="#3f6b4a" />'
           f'<line x1="-200" y1="{WC}" x2="1280" y2="{WC}" stroke="var(--ink)" stroke-width="5" />'
           + "".join(f'<rect x="{x - 4}" y="{WC + 6 - h * 0.35:.0f}" width="8" height="{h * 0.4:.0f}" fill="#5a3a1e" />'
                     f'<path d="M{x} {WC + 6 - h} L{x + h * 0.32:.0f} {WC + 6 - h * 0.3:.0f} L{x - h * 0.32:.0f} {WC + 6 - h * 0.3:.0f} Z" fill="#1f7a3a" />'
                     for x, h in ((215, 56), (262, 42), (610, 62), (668, 46), (850, 52), (895, 38)))
           + f'</g></g>'
           f'<rect x="{WX0}" y="{WY0}" width="{WX1 - WX0}" height="{WY1 - WY0}" rx="30" fill="none" stroke="{OSC}" stroke-width="14" />'
           f'<rect x="533" y="{WY0}" width="14" height="{WY1 - WY0}" fill="{OSC}" />')
viraje = svg(grad("v-g", "#061c33", "#0b4f6c") + ventana + indicador("v1", 540, 1010, 100))
gira = lambda sel, oy: f'tl.to("{sel}", {{ rotation: 9, svgOrigin: "540 {oy}", duration: 1.0, ease: "sine.inOut" }}, T.ses);'
E.append(escena("viraje", "v", {"ses": "sesenta-0.2", "nue": "nueve-0.2"},
    [(viraje, None)],
    [("0.1", "cyan", "VIRAJE ESTÁNDAR", "A 60<br />nudos"), ("T.nue", "amber", "60 ÷ 10 = 6 · 6 + 3", "9° de<br />alabeo")],
    js=[gira("#v-win", WC), gira("#v1-hz", 1010)]))

# 3) Autorrotación: colectivo abajo, RPM del rotor en verde, el helicóptero desciende (pág. 8-17)
auto = svg(grad("a-g", "#2a0a0a", "#5b1a3a")
           + heli_lado("a-h", 640, 745, 1.0)
           + colectivo("a-col", 200, 1000, 230) + t(320, 1058, "COLECTIVO", "#e9f1f5", 26) + medidor("a-rpm", 740, 975, 74, 200, "RPM ROTOR", (120, 200))
           + f'<g id="a-off" opacity="0"><rect x="300" y="845" width="480" height="62" rx="31" fill="#ff4d4d" />' + t(540, 887, "MOTOR APAGADO", "#05080b", 36) + '</g>')
E.append(escena("autorrotacion", "a", {"apa": "apaga-0.2", "aut": "autorrotación-0.2"},
    [(auto, None)],
    [("0.1", "red", "FALLA DE MOTOR", "¿Y<br />ahora?"), ("T.aut", "green", "AUTORROTACIÓN", "Colectivo<br />abajo")],
    js=['tl.set("#a-rpm-ag", { rotation: 170, svgOrigin: "740 975" }, 0);', 'tl.set("#a-col", { rotation: -14, svgOrigin: "200 1000" }, 0);',
        'tl.to("#a-off", { opacity: 1, duration: 0.2 }, T.apa);',
        'tl.to("#a-rpm-ag", { rotation: 110, svgOrigin: "740 975", duration: 0.6, ease: "power2.in" }, T.apa+0.1);',
        'tl.to("#a-off", { opacity: 0, duration: 0.2 }, T.aut-0.2);',
        'tl.to("#a-col", { rotation: 4, svgOrigin: "200 1000", duration: 0.5, ease: "power2.out" }, T.aut);',
        'tl.to("#a-rpm-ag", { rotation: 160, svgOrigin: "740 975", duration: 0.7, ease: "power2.out" }, T.aut+0.2);',
        'tl.to("#a-h", { y: 50, duration: 2.2, ease: "none" }, T.aut);']))

E.append(invitacion(EP, [("0.1", "violet", "CAPÍTULO 8", "El último<br />de la serie"),
                         ("T.act", "violet", "CAPÍTULO 8", '<span style="font-size: 90px; line-height: 1.1; display: block; white-space: nowrap">Vuelo por actitud<br />en helicóptero</span>')],
                    {"act": "actitud-0.4"}, "helicóptero+0.2"))
montar(EP, E)
print("INTRO-cap8:", [i for i, _ in E])
