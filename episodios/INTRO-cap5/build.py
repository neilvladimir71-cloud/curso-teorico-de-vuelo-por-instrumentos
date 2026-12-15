"""Introducción del Capítulo 5 (tráiler vertical). Ejecutar desde la raíz: python episodios/INTRO-cap5/build.py"""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, "tools")
from instrumentos import M, altimetro, avion_atras, avion_lateral, indicador, vario
from trailer import escena, grad, invitacion, montar, portada, svg, t

EP = Path("episodios/INTRO-cap5")
TIT = "Los instrumentos de vuelo"
rnd = random.Random(5)
E = []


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


# 0) Portada: rojo, los seis instrumentos iluminándose uno a uno
six, _ = sixpack("o", 250, 1230, 290, 290, 118)
fondo = svg(grad("o-g", "#5c0710", "#e0262f") + '<rect x="90" y="1070" width="900" height="610" rx="40" fill="#14070a" stroke="#ff8a8a" stroke-width="4" opacity="0.92" />' + six)
E.append(portada("5", TIT, "red", fondo, {"rel": "relojes-0.3"},
    js=['tl.to(".o-glow", { opacity: 0.9, duration: 0.25, stagger: 0.12 }, 0.1);',
        'tl.to("#o0-ag", { rotation: 150, svgOrigin: "250 1230", duration: 1.6, ease: "power2.out" }, 0.1);',
        'tl.to("#o1-hz", { rotation: -12, svgOrigin: "540 1230", duration: 1.2, ease: "sine.inOut", yoyo: true, repeat: 1 }, 0.2);',
        'tl.to("#o2-ag", { rotation: 120, svgOrigin: "830 1230", duration: 2.2, ease: "power1.inOut" }, 0.2);',
        'tl.to("#o4-card", { rotation: -40, svgOrigin: "540 1520", duration: 2.2, ease: "sine.inOut" }, 0.2);',
        'tl.to("#o5-ag", { rotation: 25, svgOrigin: "830 1520", duration: 1.0, ease: "sine.inOut" }, 0.4);',
        'tl.to(".o-i", { scale: 1.06, transformOrigin: "50% 50%", duration: 0.25, yoyo: true, repeat: 1, stagger: 0.08 }, T.rel);']))

# 1) Insecto en el tubo pitot: el velocímetro deja de decir la verdad
bicho = ('<g id="p-bug"><ellipse cx="0" cy="0" rx="26" ry="15" fill="#2b1a0a" /><circle cx="24" cy="-2" r="11" fill="#2b1a0a" />'
         '<ellipse id="p-al1" cx="-4" cy="-18" rx="22" ry="12" fill="#dff6ff" opacity="0.85" /><ellipse id="p-al2" cx="-10" cy="-14" rx="18" ry="10" fill="#bfe9ff" opacity="0.7" />'
         '<path d="M30 -10 L44 -26 M30 -6 L48 -16" stroke="#2b1a0a" stroke-width="3" /></g>')
aire = "".join(f'<line class="p-air" x1="{x}" y1="{y}" x2="{x + 90}" y2="{y}" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.6" />'
               for x, y in [(rnd.randint(200, 1000), rnd.randint(700, 1100)) for _ in range(14)])
pitot = svg(grad("p-g", "#0a5fb8", "#7fd3ff") + aire
            + '<path d="M-20 760 H720 Q780 760 790 800 Q780 840 720 840 H-20 Z" fill="#c9d3dc" stroke="#33475b" stroke-width="5" />'
            + '<path d="M560 840 L586 840 L586 925 L560 925 Z" fill="#8a96a3" stroke="#33475b" stroke-width="4" />'
            + '<path d="M470 910 H820 Q836 910 836 925 Q836 940 820 940 H470 Q458 940 458 925 Q458 910 470 910 Z" fill="#aab6c2" stroke="#33475b" stroke-width="4" />'
            + '<ellipse cx="832" cy="925" rx="8" ry="11" fill="#05080b" />'
            + t(640, 1010, "TUBO PITOT", "#ffffff", 34)
            + '<g id="p-asi">' + velocimetro("p", 540, 1380, 220) + '</g>'
            + t(540, 1300, "???", "#ff4d4d", 84, extra='id="p-q" opacity="0"') + bicho)
E.append(escena("insecto", "p", {"ins": "insecto-0.3", "vel": "velocidad-0.3"},
    [(pitot, None)],
    [("0.1", "amber", "TUBO PITOT", "Un simple<br />insecto"), ("T.vel", "red", "VELOCIDAD", "¿A cuánto<br />vuelas?")],
    js=['tl.fromTo(".p-air", { x: 0 }, { x: -500, duration: 4.4, ease: "none" }, 0);',
        'tl.set("#p-ag", { rotation: 150, svgOrigin: "540 1380" }, 0);', 'tl.to("#p-ag", { rotation: 156, svgOrigin: "540 1380", duration: 0.2, yoyo: true, repeat: 5 }, 0);',
        'tl.to("#p-al1, #p-al2", { scaleY: 0.3, transformOrigin: "50% 100%", duration: 0.06, yoyo: true, repeat: 41 }, 0);',
        'tl.fromTo("#p-bug", { x: 1180, y: 720 }, { x: 880, y: 925, duration: 1.0, ease: "power1.inOut" }, Math.max(0, T.ins-0.3));',
        'tl.to("#p-bug", { x: 800, scale: 0.4, opacity: 0, transformOrigin: "50% 50%", duration: 0.35, ease: "power2.in" }, Math.max(0, T.ins-0.3)+1.0);',
        'tl.to("#p-ag", { rotation: 8, svgOrigin: "540 1380", duration: 0.9, ease: "power2.in" }, T.ins+1.15);',
        'tl.to("#p-q", { opacity: 1, duration: 0.2 }, T.ins+1.6);', 'tl.to("#p-q", { scale: 1.15, transformOrigin: "50% 50%", duration: 0.25, yoyo: true, repeat: 3 }, T.ins+1.8);']))

# 2) Frío: el altímetro marca más alto de lo que realmente vuelas
copos = "".join(f'<circle class="f-ni" cx="{rnd.randint(0, 1080)}" cy="{rnd.randint(-600, 1900)}" r="{rnd.choice([4, 6, 9])}" fill="#fff" opacity="0.85" />' for _ in range(120))
frio = svg(grad("f-g", "#041d4d", "#2f7fc0")
           + '<g transform="translate(0 260)"><path d="M-20 1920 L-20 1420 L180 1250 L330 1380 L520 1170 L700 1360 L860 1230 L1100 1450 L1100 1920 Z" fill="#e8f6ff" />'
           + '<path d="M520 1170 L460 1240 L500 1230 L520 1270 L560 1225 L585 1245 Z M180 1250 L140 1290 L185 1285 L210 1310 Z" fill="#b5d9f2" />'
           + '<path d="M-20 1920 L-20 1600 L240 1480 L460 1560 L700 1470 L1100 1600 L1100 1920 Z" fill="#7fb6dc" /></g>'
           + avion_lateral("f-fan", 470, 790, col="#22d3ee", s=1.4, linea=True)
           + t(470, 720, "LO QUE MARCA", "#22d3ee", 36, extra='id="f-t1"')
           + f'<g id="f-av">{avion_lateral("f-avi", 470, 790, col="#1b2430", s=1.4)}</g>'
           + t(470, 1040, "DONDE ESTÁS", "#ff4d4d", 36, extra='id="f-t2" opacity="0"')
           + '<line id="f-gap" x1="680" y1="800" x2="680" y2="960" stroke="#ff4d4d" stroke-width="8" stroke-dasharray="14 10" opacity="0" />'
           + f'<g id="f-ni">{copos}</g>')
E.append(escena("frio", "f", {"fri": "frío-0.2", "baj": "bajo-0.3"},
    [(frio, None)],
    [("0.1", "cyan", "AIRE MUY FRÍO", "Altímetro<br />engañado"), ("T.baj", "red", "¡CUIDADO!", "Vuelas más<br />bajo")],
    js=['tl.to("#f-ni", { y: 700, x: -100, duration: 4.6, ease: "none" }, 0);',
        'tl.fromTo("#f-av", { y: 0 }, { y: 170, duration: 1.2, ease: "power2.inOut" }, T.fri+0.3);',
        'tl.to("#f-gap", { opacity: 1, duration: 0.3 }, T.fri+1.2);', 'tl.to("#f-t2", { opacity: 1, duration: 0.3 }, T.fri+1.4);',
        'tl.to("#f-av", { y: 182, duration: 0.15, yoyo: true, repeat: 5 }, Math.max(T.baj, T.fri+1.55));']))

# 3) Brújula: se adelanta y se atrasa justo al virar
bru = svg(grad("b-g", "#3b0a6b", "#c2185b") + f'<g id="b-av">{avion_atras("b-avi", 540, 820, col="#e9f1f5", s=0.75)}</g>'
          + rumbo("b", 540, 1500, 270) + t(540, 1030, "ERROR AL VIRAR", "#ffb020", 40, extra='id="b-err" opacity="0"'))
E.append(escena("brujula", "b", {"vir": "viras-0.5"},
    [(bru, None)],
    [("0.1", "magenta", "LA BRÚJULA", "Se equivoca<br />al virar")],
    js=['tl.to("#b-avi", { rotation: -25, svgOrigin: "540 820", duration: 0.7, ease: "power2.inOut" }, 0.3);',
        'tl.to("#b-card", { rotation: 35, svgOrigin: "540 1500", duration: 0.7, ease: "power2.out" }, 0.5);',
        'tl.to("#b-card", { rotation: -30, svgOrigin: "540 1500", duration: 0.6, ease: "power2.inOut" }, 1.2);',
        'tl.to("#b-card", { rotation: 20, svgOrigin: "540 1500", duration: 0.5, ease: "power2.inOut" }, 1.8);',
        'tl.to("#b-card", { rotation: -12, svgOrigin: "540 1500", duration: 0.5, ease: "power2.inOut" }, 2.3);',
        'tl.to("#b-err", { opacity: 1, duration: 0.2 }, T.vir);', 'tl.to("#b-err", { scale: 1.15, transformOrigin: "50% 50%", duration: 0.2, yoyo: true, repeat: 3 }, T.vir+0.2);']))

# 4) Giróscopo: la rueda que gira devuelve el horizonte dentro de la nube
nubes = "".join(f'<circle class="g-nu" cx="{rnd.randint(-100, 1180)}" cy="{rnd.randint(650, 1850)}" r="{rnd.randint(120, 260)}" fill="#c7d0da" opacity="0.35" />' for _ in range(16))
radios = "".join(f'<line x1="540" y1="1220" x2="{540 + 190 * math.sin(math.radians(a)):.0f}" y2="{1220 - 190 * math.cos(math.radians(a)):.0f}" stroke="#e9f1f5" stroke-width="10" />' for a in range(0, 360, 45))
giro = svg(grad("g-g", "#3a4654", "#9aa7b5") + f'<g id="g-nub">{nubes}</g>'
           + '<g id="g-rot"><ellipse cx="540" cy="1220" rx="300" ry="300" fill="none" stroke="#ffb020" stroke-width="10" /><ellipse cx="540" cy="1220" rx="300" ry="90" fill="none" stroke="#22d3ee" stroke-width="8" />'
           + f'<g id="g-rue"><circle cx="540" cy="1220" r="200" fill="#5b21b6" stroke="#e9f1f5" stroke-width="10" />{radios}<circle cx="540" cy="1220" r="44" fill="#e9f1f5" /></g></g>'
           + f'<g id="g-ai" opacity="0">{indicador("g", 540, 1220, 260)}</g>')
E.append(escena("giro", "g", {"rue": "rueda-0.3", "hor": "horizonte-0.4"},
    [(giro, None)],
    [("0.1", "violet", "EL GIRÓSCOPO", "Una rueda<br />que gira"), ("T.hor", "green", "EN LA NUBE", "Tu horizonte<br />de vuelta")],
    js=['tl.to("#g-rue", { rotation: 2880, svgOrigin: "540 1220", duration: 5.6, ease: "power1.in" }, 0);',
        'tl.to(".g-nu", { x: -260, duration: 5.6, ease: "none", stagger: 0.02 }, 0);',
        'tl.to("#g-rot", { opacity: 0, scale: 0.7, svgOrigin: "540 1220", duration: 0.5, ease: "power2.in" }, T.hor-0.5);',
        'tl.set("#g-hz", { rotation: -35, y: 40, svgOrigin: "540 1220" }, 0);',
        'tl.to("#g-ai", { opacity: 1, duration: 0.4 }, T.hor-0.2);',
        'tl.to("#g-hz", { rotation: 0, y: 0, svgOrigin: "540 1220", duration: 1.4, ease: "power2.out" }, T.hor+0.2);',
        'tl.to("#g-nub", { opacity: 0.35, duration: 1.2 }, T.hor);']))

# 5) Cabina de cristal: los seis relojes se funden en una sola pantalla
six2, pos2 = sixpack("c", 260, 830, 280, 250, 100)
cinta = "".join(t(205, 1000 + 70 * k, str(120 - 10 * k), "#e9f1f5", 28) for k in range(-2, 3))
alt = "".join(t(712, 1000 + 70 * k, f"{5 - k},{'0'}00".replace(",000", ",000"), "#e9f1f5", 26) for k in range(-2, 3))
pfd = ('<g id="c-pfd" opacity="0"><defs><clipPath id="c-clip"><rect x="140" y="740" width="640" height="520" rx="22" /></clipPath></defs>'
       '<g clip-path="url(#c-clip)"><rect x="140" y="740" width="640" height="260" fill="#1f7ae0" /><rect x="140" y="1000" width="640" height="260" fill="#8a4b1d" />'
       '<line x1="140" y1="1000" x2="780" y2="1000" stroke="#fff" stroke-width="5" />'
       + "".join(f'<line x1="{440 if k % 2 else 410}" y1="{1000 + 35 * k}" x2="{480 if k % 2 else 510}" y2="{1000 + 35 * k}" stroke="#fff" stroke-width="4" />' for k in (-4, -3, -2, -1, 1, 2, 3, 4))
       + '<rect x="140" y="740" width="130" height="520" fill="#05080b" opacity="0.72" /><rect x="650" y="740" width="130" height="520" fill="#05080b" opacity="0.72" />'
       + cinta + alt
       + '<rect x="146" y="976" width="118" height="48" fill="#05080b" stroke="#3ddc84" stroke-width="4" />' + t(205, 1010, "120", "#3ddc84", 32)
       + '<rect x="654" y="976" width="122" height="48" fill="#05080b" stroke="#3ddc84" stroke-width="4" />' + t(715, 1010, "5,000", "#3ddc84", 28)
       + '<path d="M380 1000 H440 L460 1018 L480 1000 H540" fill="none" stroke="#ffb020" stroke-width="9" stroke-linejoin="round" />'
       + '<rect x="330" y="1196" width="260" height="56" rx="10" fill="#05080b" opacity="0.85" />' + t(460, 1234, "HDG 360", "#e9f1f5", 30)
       + '</g><rect x="140" y="740" width="640" height="520" rx="22" fill="none" stroke="#e9f1f5" stroke-width="10" /></g>')
cristal = svg(grad("c-g", "#03283b", "#0e7490") + f'<g id="c-six">{six2}</g>' + pfd)
E.append(escena("cristal", "c", {"pan": "caben-0.2"},
    [(cristal, None)],
    [("0.1", "cyan", "Y HOY…", "Seis relojes"), ("T.pan", "green", "CABINA DE CRISTAL", "Una sola<br />pantalla")],
    js=['tl.from(".c-i", { opacity: 0, scale: 0.6, transformOrigin: "50% 50%", duration: 0.35, stagger: 0.08, ease: "back.out(1.6)" }, 0.1);',
        'tl.to(".c-i", { x: (i) => [200, 0, -200, 200, 0, -200][i], y: (i) => [90, 90, 90, -110, -110, -110][i], scale: 0.3, opacity: 0, transformOrigin: "50% 50%", duration: 0.7, ease: "power3.in" }, T.pan-0.6);',
        'tl.fromTo("#c-pfd", { opacity: 0, scale: 0.6, svgOrigin: "460 800" }, { opacity: 1, scale: 0.8, svgOrigin: "460 800", duration: 0.6, ease: "back.out(1.5)" }, T.pan);']))

E.append(invitacion(EP, [("0.1", "red", "CAPÍTULO 5", "¿Sabes leer<br />tu cabina?"), ("T.ins", "red", "CAPÍTULO 5", '<span style="font-size: 90px; line-height: 1.1; display: block; white-space: nowrap">Los instrumentos<br />de vuelo</span>')],
                    {"ins": "instrumentos-0.4"}, "instrumentos+0.2"))
montar(EP, E)
print("INTRO-cap5:", [i for i, _ in E])
