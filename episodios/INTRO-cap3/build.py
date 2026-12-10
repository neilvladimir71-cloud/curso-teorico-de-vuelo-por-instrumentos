"""Introducción del Capítulo 3 (tráiler vertical). Ejecutar desde la raíz: python episodios/INTRO-cap3/build.py"""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, "tools")
from instrumentos import avion_atras, indicador
from trailer import escena, grad, invitacion, montar, portada, svg

EP = Path("episodios/INTRO-cap3")
TIT = "Los factores humanos"
PLANO = "M0 -46 L10 -14 L62 6 L62 18 L10 12 L7 40 L22 52 L22 60 L0 54 L-22 60 L-22 52 L-7 40 L-10 12 L-62 18 L-62 6 L-10 -14 Z"
rnd = random.Random(3)
E = []


def brazo(cx, cy, giro, ancho, rmax, vueltas=2.6):
    """Brazo de espiral relleno: se ensancha hacia afuera."""
    pol = lambda a, r: f"{cx + r * math.cos(a):.0f} {cy + r * math.sin(a):.0f}"
    n, ext, inte = 90, [], []
    for i in range(n + 1):
        th = 2 * math.pi * vueltas * i / n
        r = rmax * (i / n) ** 1.35
        ext.append(pol(th + giro, r)); inte.append(pol(th + giro + ancho, r))
    return "M" + " L".join(ext) + " L" + " L".join(reversed(inte)) + " Z"


# 0) Portada: violeta, espiral girando
OX, OY = 560, 1080
espi = "".join(f'<path d="{brazo(OX, OY, g * math.pi / 2, 0.75, 1500)}" fill="{"#6d28d9" if g % 2 else "#4c1d95"}" />' for g in range(4))
E.append(portada("3", TIT, "class-e", svg(f'<rect width="1080" height="1920" fill="#1b0640" /><g id="o-esp">{espi}</g>'), {"cer": "cerebro-0.2"},
    js=[f'tl.fromTo("#o-esp", {{ rotation: 0, svgOrigin: "{OX} {OY}" }}, {{ rotation: -300, svgOrigin: "{OX} {OY}", duration: 6, ease: "none" }}, 0);',
        'tl.fromTo("#o-tit", { scale: 1 }, { scale: 1.06, duration: 0.25, yoyo: true, repeat: 3, immediateRender: false }, T.cer);']))

# 1) Las inclinaciones: el instrumento dice nivelado, el cuerpo siente inclinado
mundo = svg('<g id="n-mun"><rect x="-900" y="-900" width="2900" height="1760" fill="#1fa2ff" /><rect x="-900" y="-900" width="2900" height="1300" fill="#0b63d6" opacity="0.6" />'
            '<rect x="-900" y="860" width="2900" height="2200" fill="#f08a24" /><rect x="-900" y="1150" width="2900" height="1900" fill="#b4571a" /><rect x="-900" y="852" width="2900" height="12" fill="#fff" /></g>')
E.append(escena("inclinado", "n", {"niv": "nivelado-0.2", "jur": "jurar-0.1"},
    [(mundo, None)],
    [("0.1", "green", "TU INSTRUMENTO DICE", "Alas<br />niveladas"), ("T.jur", "magenta", "TU CUERPO JURA…", "¡Vas<br />inclinado!")],
    extra='    <svg id="n-ins" viewBox="-190 -190 380 380" width="380" height="380">' + indicador("n-ia", 0, 0, 170) + "</svg>",
    css="#n-ins { position: absolute; left: 270px; top: 672px; }",
    js=['tl.from("#n-ins", { opacity: 0, scale: 0.5, duration: 0.4, ease: "back.out(1.5)" }, 0.2);',
        'tl.fromTo("#n-mun", { rotation: 0, svgOrigin: "540 860" }, { rotation: 24, svgOrigin: "540 860", duration: 0.9, ease: "back.out(1.3)" }, T.jur);']))

# 2) Espiral mortal: el suelo gira, el avión cierra el círculo y la altitud cae
CX, CY = 460, 865
campos = "".join(f'<rect x="{x}" y="{y}" width="196" height="196" fill="{rnd.choice(["#3f9b3f", "#7cb342", "#c0a13a", "#2e7d32", "#a5c94a", "#8d6e3a"])}" />' for x in range(-1200, 2100, 200) for y in range(-900, 2800, 200))
ptsE = [(CX + r * math.cos(a), CY + r * math.sin(a)) for a, r in ((2 * math.pi * 2.25 * i / 140 + 2.6, 200 - 145 * i / 140) for i in range(141))]
ruta = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in ptsE)
suelo = svg(f'<g id="m-sue">{campos}<path d="M-1200 {CY + 60} C-300 {CY - 200} 800 {CY + 300} 2100 {CY - 100}" fill="none" stroke="#4aa8ff" stroke-width="60" /></g>'
            + '<rect width="1080" height="1920" fill="#7f1020" opacity="0.28" />'
            + f'<path id="m-rut" d="{ruta}" fill="none" stroke="#ff4d4d" stroke-width="14" stroke-linecap="round" />'
            + f'<g id="m-av"><path d="{PLANO}" fill="#fff" stroke="#05080b" stroke-width="3" /></g>')
E.append(escena("espiral", "m", {"mor": "mortal-0.3", "sin": "sin-0.1"},
    [(suelo, None)],
    [("0.1", "red", "PELIGRO", "Espiral<br />mortal"), ("T.sin", "amber", "CAES Y GIRAS…", "Sin sentir<br />nada")],
    extra='    <div id="m-alt">ALT 6,000 ft</div>',
    css="#m-alt { position: absolute; left: 140px; top: 1065px; padding: 4px 18px; background: var(--ground); border: 4px solid var(--red); font-family: var(--font-mono); font-weight: 700; font-size: 44px; color: var(--ink); white-space: nowrap; }",
    js=['const mp = document.querySelector("#m-rut"); const ml = mp.getTotalLength();',
        'tl.fromTo("#m-rut", { strokeDasharray: ml, strokeDashoffset: ml }, { strokeDashoffset: 0, duration: 4.6, ease: "power1.in" }, 0);',
        'const ms = { p: 0, a: 6000 }; tl.to(ms, { p: 1, a: 1200, duration: 4.6, ease: "power1.in", onUpdate: () => { const q = Math.min(ms.p, 0.995), a = mp.getPointAtLength(ml * q), b = mp.getPointAtLength(ml * q + 3); document.querySelector("#m-av").setAttribute("transform", `translate(${a.x} ${a.y}) rotate(${Math.atan2(b.y - a.y, b.x - a.x) * 180 / Math.PI + 90}) scale(${1.05 - 0.4 * ms.p})`); document.querySelector("#m-alt").textContent = "ALT " + (Math.round(ms.a / 100) * 100).toLocaleString("en-US") + " ft"; } }, 0);',
        f'tl.fromTo("#m-sue", {{ scale: 1, rotation: 0, svgOrigin: "{CX} {CY}" }}, {{ scale: 1.9, rotation: 35, svgOrigin: "{CX} {CY}", duration: 4.8, ease: "power1.in" }}, 0);']))

# 3) Visión nocturna: ciudad y estrellas, destello y todo se borra
estrellas = "".join(f'<circle cx="{rnd.randint(0, 1080)}" cy="{rnd.randint(0, 960)}" r="{rnd.choice([2, 3, 3, 5])}" fill="#fff" />' for _ in range(120))
ciudad = "".join(f'<circle cx="{rnd.randint(0, 1080)}" cy="{rnd.randint(1010, 1900)}" r="{rnd.choice([4, 5, 7, 9])}" fill="{rnd.choice(["#ffd21f", "#ffb020", "#22d3ee", "#ff7a45", "#fff"])}" />' for _ in range(190))
noche = svg(grad("l-c", "#02103a", "#0a2f8f") + f'<g id="l-ve">{estrellas}<path d="M0 1000 Q260 900 520 985 T1080 930 V1920 H0 Z" fill="#030b22" />{ciudad}</g>'
            '<rect id="l-ng" width="1080" height="1920" fill="#02040a" opacity="0" /><g id="l-im" opacity="0"><circle cx="460" cy="900" r="170" fill="#8cff5a" opacity="0.35" /><circle cx="460" cy="900" r="110" fill="#ff3df0" opacity="0.4" /></g>'
            '<g id="l-sol"><circle cx="460" cy="900" r="60" fill="#fffbe0" /><circle cx="460" cy="900" r="120" fill="#fff3a0" opacity="0.5" /></g><rect id="l-fl" width="1080" height="1920" fill="#fff" opacity="0" />')
E.append(escena("luz", "l", {"fue": "fuerte-0.1", "bor": "borrar-0.1"},
    [(noche, None)],
    [("0.1", "cyan", "VUELO NOCTURNO", "Una sola<br />luz"), ("T.bor", "coral", "TU VISIÓN NOCTURNA", "¡Borrada!")],
    js=['tl.fromTo("#l-sol", { scale: 0, svgOrigin: "460 900" }, { scale: 1.2, svgOrigin: "460 900", duration: 0.45, ease: "power2.out" }, 0.1);',
        'tl.to("#l-sol", { scale: 6, svgOrigin: "460 900", duration: 0.3, ease: "power2.in" }, T.fue);', 'tl.to("#l-fl", { opacity: 1, duration: 0.12 }, T.fue+0.2);',
        'tl.set("#l-sol", { opacity: 0 }, T.bor);', 'tl.set("#l-ng", { opacity: 0.96 }, T.bor);', 'tl.set("#l-im", { opacity: 1 }, T.bor);', 'tl.to("#l-fl", { opacity: 0, duration: 0.5 }, T.bor);',
        'tl.to("#l-im", { opacity: 0.45, scale: 1.25, svgOrigin: "460 900", duration: 1.8 }, T.bor+0.3);']))

# 4) Pista angosta: crees que vienes alto
pista = ('<g id="h-pi"><path d="M470 800 L610 800 L980 1920 L100 1920 Z" fill="#20242c" stroke="#fff" stroke-width="10" /><path d="M540 830 V1900" stroke="#fff" stroke-width="16" stroke-dasharray="70 55" />'
         + "".join(f'<path d="M{540 + s * d} 1780 L{540 + s * (d - 8)} 1640 L{540 + s * (d + 22)} 1640 L{540 + s * (d + 40)} 1780 Z" fill="#fff" />' for d in (90, 180, 270) for s in (-1, 1)) + "</g>")
atard = svg(grad("h-c", "#0aa5a0", "#ffd98a") + '<path d="M0 800 Q200 720 420 790 T1080 760 V1000 H0 Z" fill="#157a52" /><rect y="800" width="1080" height="1120" fill="#3fae4a" />'
            + "".join(f'<path d="M{x} {y} l-34 70 h68 Z" fill="#0f5a33" />' for x, y in ((90, 830), (190, 900), (60, 1020), (960, 840), (1010, 940), (880, 900), (70, 1500), (1020, 1400))) + pista)
E.append(escena("pista", "h", {"eng": "engañarte-0.2", "cre": "creer-0.1", "alt": "alto-0.2", "est": "estás-0.2"},
    [(atard, None)],
    [("0.1", "coral", "AL ATERRIZAR", "Una pista"), ("T.eng", "magenta", "ILUSIÓN ÓPTICA", "Te puede<br />engañar"), ("T.alt", "red", "CREES QUE VIENES ALTO…", "¡Y vas<br />bajo!")],
    extra='    <div id="h-ang">PISTA MÁS ANGOSTA</div>',
    css="#h-ang { position: absolute; left: 140px; top: 1055px; padding: 4px 18px; background: var(--magenta); font-family: var(--font-mono); font-weight: 700; font-size: 38px; color: var(--ground); opacity: 0; }",
    js=['tl.fromTo("#h-pi", { scaleX: 1, svgOrigin: "540 800" }, { scaleX: 0.42, svgOrigin: "540 800", duration: 0.9, ease: "power2.inOut" }, T.eng);', 'tl.to("#h-ang", { opacity: 1, duration: 0.3 }, T.eng+0.5);']))

E.append(invitacion(EP, [("0.1", "class-e", "CAPÍTULO 3", "Tus sentidos<br />engañan"), ("T.fac", "class-e", "CAPÍTULO 3", "Los factores<br />humanos")],
                    {"fac": "factores-0.4"}, "factores+0.2", dur_v2=15.5))
montar(EP, E)
print("INTRO-cap3:", [i for i, _ in E])
