"""Introducción del Capítulo 2 (tráiler vertical). Ejecutar desde la raíz: python episodios/INTRO-cap2/build.py"""
import math
import sys
from pathlib import Path

sys.path.insert(0, "tools")
from instrumentos import avion_lateral
from trailer import escena, grad, invitacion, montar, portada, svg, t

EP = Path("episodios/INTRO-cap2")
TIT = "El sistema de control de tránsito aéreo"
PLANO = "M0 -46 L10 -14 L62 6 L62 18 L10 12 L7 40 L22 52 L22 60 L0 54 L-22 60 L-22 52 L-7 40 L-10 12 L-62 18 L-62 6 L-10 -14 Z"
planta = lambda i, col="#fff": f'<g id="{i}"><path d="{PLANO}" transform="scale(1.2)" fill="{col}" stroke="#05080b" stroke-width="3" /></g>'
E = []

# 0) Portada: verde radar, con el barrido girando
RX, RY = 560, 1060
barrido = "".join(
    f'<path d="M{RX} {RY} L{RX + 1150 * math.sin(math.radians(-a)):.0f} {RY - 1150 * math.cos(math.radians(-a)):.0f} '
    f'L{RX + 1150 * math.sin(math.radians(-a - 3.2)):.0f} {RY - 1150 * math.cos(math.radians(-a - 3.2)):.0f} Z" fill="#3ddc84" opacity="{0.5 * (1 - a / 72):.2f}" />'
    for a in range(0, 72, 3))
ecos = "".join(f'<g class="eco"><rect x="{x - 13}" y="{y - 13}" width="26" height="26" fill="#b6ffd5" /><line x1="{x}" y1="{y}" x2="{x + 55}" y2="{y - 45}" stroke="#b6ffd5" stroke-width="4" /></g>'
               for x, y in ((930, 620), (860, 1480), (250, 1560), (960, 980), (190, 180), (560, 1730)))
radar = svg('<rect width="1080" height="1920" fill="#04301b" /><circle cx="560" cy="1060" r="620" fill="#0a5a33" opacity="0.6" />'
            + "".join(f'<circle cx="{RX}" cy="{RY}" r="{r}" fill="none" stroke="#3ddc84" stroke-width="5" opacity="0.55" />' for r in (190, 400, 620, 850, 1080))
            + f'<path d="M{RX} 0 V1920 M0 {RY} H1080" stroke="#3ddc84" stroke-width="4" opacity="0.45" />'
            + f'<g id="o-bar">{barrido}<line x1="{RX}" y1="{RY}" x2="{RX}" y2="{RY - 1150}" stroke="#b6ffd5" stroke-width="8" /></g>' + ecos)
E.append(portada("2", TIT, "green", radar, {"nad": "nada-0.2"},
    js=[f'tl.fromTo("#o-bar", {{ rotation: 62, svgOrigin: "{RX} {RY}" }}, {{ rotation: 422, svgOrigin: "{RX} {RY}", duration: 5.2, ease: "none" }}, 0);',
        'tl.fromTo(".eco", { opacity: 1 }, { opacity: 0.3, duration: 0.65, yoyo: true, repeat: 7, stagger: 0.12 }, 0);']))

# 1) Autorización: libreta C-R-A-F-T con huecos (ejemplo del propio manual: Seattle → Sacramento)
filas = (("C", "Sacramento"), ("R", "Seattle Two · V23"), ("A", "7,000 ft"), ("F", "?"), ("T", "?"))
lib = "".join(f'<div class="fila{" hue" if v == "?" else ""}" id="a-f{i}"><b>{k}</b><span>{v}</span></div>' for i, (k, v) in enumerate(filas))
foto = '<img src="assets/img/radios.jpg" class="v" /><div class="capa" style="background: rgba(8,52,130,0.45)"></div>'
E.append(escena("autorizacion", "a", {"dic": "dicta-0.1", "tod": "toda-0.1", "sab": "sabrías-0.2", "per": "perder-0.2"},
    [(foto, None)],
    [("0.1", "cyan", "TE DICTAN TU AUTORIZACIÓN", "A toda<br />velocidad"), ("T.sab", "amber", "SIN PERDER UN DATO", "¿Podrías<br />copiarla?")],
    extra=f'    <div id="a-lib">{lib}</div>',
    css="#a-lib { position: absolute; left: 140px; top: 690px; width: 640px; padding: 12px 24px; background: var(--chart-paper); border-left: 14px solid var(--cyan); box-shadow: 0 16px 50px rgba(5,8,11,0.6); } .fila { display: flex; align-items: center; gap: 26px; height: 74px; border-bottom: 3px solid var(--chart-frame); font-family: var(--font-mono); font-weight: 700; font-size: 42px; color: var(--chart-ink); } .fila:last-child { border-bottom: 0; } .fila b { width: 62px; text-align: center; font-family: var(--font-display); font-size: 54px; color: var(--chart-blue); } .hue span { padding: 0 22px; background: var(--amber); }",
    js=[f'tl.from("#a-f{i}", {{ opacity: 0, x: -80, duration: 0.22, ease: "power3.out" }}, T.dic+{0.32 * i:.2f});' for i in range(5)]
       + ['tl.to(".hue span", { scale: 1.25, duration: 0.25, yoyo: true, repeat: 5 }, T.per);']))

# 2) Terreno: la proyección de dos minutos choca con el cerro (MSAW)
cerro = svg(grad("t-c", "#ff5f45", "#ffd08a")
    + '<path d="M-20 1120 L120 1030 L260 1090 L420 1010 L560 1080 L760 840 L900 660 L1010 790 L1100 720 L1100 1920 L-20 1920 Z" fill="#5b2333" />'
    + '<path id="t-cer" d="M560 1080 L760 840 L900 660 L1010 790 L1100 720 L1100 1920 L480 1920 Z" fill="#ff4d4d" opacity="0" />'
    + '<path d="M-20 1180 Q300 1090 620 1170 T1100 1120 L1100 1920 L-20 1920 Z" fill="#3a1526" /><path d="M-20 1400 Q300 1300 620 1390 T1100 1330 L1100 1920 L-20 1920 Z" fill="#240b18" />'
    + '<line id="t-pro" x1="260" y1="800" x2="742" y2="862" stroke="#ffffff" stroke-width="9" stroke-dasharray="28 16" />'
    + f'<g id="t-av">{avion_lateral("t-avi", 0, 0, s=0.75)}</g>')
E.append(escena("terreno", "t", {"cal": "calcula-0.2", "dos": "dos-0.2", "avi": "avisa-0.2", "dir": "directo-0.2"},
    [(cerro, None)],
    [("0.1", "cyan", "RADAR + COMPUTADOR", "Mira 2 min<br />adelante"), ("T.avi", "red", "¡ALERTA DE ALTITUD!", "Directo<br />al cerro")],
    extra='    <div id="t-min">2 MIN</div>',
    css="#t-min { position: absolute; left: 420px; top: 720px; padding: 2px 18px; background: var(--ground); font-family: var(--font-mono); font-weight: 700; font-size: 40px; color: var(--ink); }",
    js=['tl.set("#t-avi", { rotation: 7, svgOrigin: "0 0" }, 0);',
        'tl.fromTo("#t-av", { x: -60, y: 760 }, { x: 250, y: 799, duration: 2.0, ease: "none" }, 0);', 'tl.to("#t-av", { x: 400, y: 818, duration: 4.4, ease: "none" }, 2.0);',
        'tl.from("#t-pro", { scaleX: 0, svgOrigin: "260 800", duration: 0.7, ease: "power2.out" }, T.cal+0.5);', 'tl.from("#t-min", { opacity: 0, scale: 0.4, duration: 0.35, ease: "back.out(1.8)" }, T.dos);',
        'tl.to("#t-pro", { attr: { stroke: "#ff4d4d" }, duration: 0.2 }, T.avi);', 'tl.to("#t-cer", { opacity: 0.75, duration: 0.28, yoyo: true, repeat: 7 }, T.avi+0.1);']))

# 3) Tormenta en la pantalla del radar: la ruta se desvía
celda = lambda cx, cy, r, c: f'<path d="M{cx - r} {cy} Q{cx - r} {cy - 0.8 * r:.0f} {cx - 0.3 * r:.0f} {cy - 0.9 * r:.0f} Q{cx + 0.5 * r:.0f} {cy - 1.2 * r:.0f} {cx + 0.9 * r:.0f} {cy - 0.4 * r:.0f} Q{cx + 1.2 * r:.0f} {cy + 0.5 * r:.0f} {cx + 0.4 * r:.0f} {cy + 0.9 * r:.0f} Q{cx - 0.7 * r:.0f} {cy + 1.1 * r:.0f} {cx - r} {cy} Z" fill="{c}" />'
RUTA = "M-40 1090 C160 1080 230 1105 360 1120 S620 1190 760 1050 S960 900 1140 880"
torm = svg(grad("r-c", "#1a0b3d", "#3b1d7a")
    + "".join(f'<path d="M0 {y} H1080" stroke="#8b5cf6" stroke-width="3" opacity="0.3" />' for y in range(100, 1920, 180)) + "".join(f'<path d="M{x} 0 V1920" stroke="#8b5cf6" stroke-width="3" opacity="0.3" />' for x in range(60, 1080, 180))
    + '<g id="r-tor">' + celda(560, 890, 190, "#3ddc84") + celda(560, 890, 135, "#ffd21f") + celda(560, 890, 80, "#ff4d4d") + celda(230, 1520, 190, "#3ddc84") + celda(230, 1520, 110, "#ffd21f") + celda(930, 1560, 150, "#3ddc84") + "</g>"
    + '<line id="r-rec" x1="-40" y1="1030" x2="430" y2="930" stroke="#ff4d4d" stroke-width="9" stroke-dasharray="26 16" />'
    + f'<path id="r-ruta" d="{RUTA}" fill="none" stroke="#ff3df0" stroke-width="11" />' + planta("r-av")
    + '<path id="r-ray" d="M600 700 L520 850 L575 850 L500 1010 L680 815 L610 815 L680 700 Z" fill="#fff6c2" opacity="0" /><rect id="r-fl" width="1080" height="1920" fill="#fff" opacity="0" />')
E.append(escena("tormenta", "r", {"ayu": "ayuda-0.1", "rod": "rodear-0.2", "sab": "sabes-0.25"},
    [(torm, None)],
    [("0.1", "violet", "TORMENTA AL FRENTE", "Una voz<br />te guía"), ("T.sab", "amber", "¿SABES CÓMO…", "Pedir<br />ayuda?")],
    js=['const rp = document.querySelector("#r-ruta"); const rl = rp.getTotalLength();',
        'tl.fromTo("#r-ruta", { strokeDasharray: rl, strokeDashoffset: rl }, { strokeDashoffset: 0, duration: 1.1, ease: "power1.inOut" }, T.rod);', 'tl.to("#r-rec", { opacity: 0, duration: 0.3 }, T.rod);',
        'const rs = { p: 0 }; tl.to(rs, { p: 0.62, duration: 5.7, ease: "none", onUpdate: () => { const a = rp.getPointAtLength(rl * rs.p), b = rp.getPointAtLength(rl * rs.p + 4); document.querySelector("#r-av").setAttribute("transform", `translate(${a.x} ${a.y}) rotate(${Math.atan2(b.y - a.y, b.x - a.x) * 180 / Math.PI + 90})`); } }, 0);']
       + [f'tl.fromTo("#r-ray", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.06, yoyo: true, repeat: 3, immediateRender: false }}, {x}); tl.fromTo("#r-fl", {{ opacity: 0 }}, {{ opacity: 0.35, duration: 0.06, yoyo: true, repeat: 1, immediateRender: false }}, {x});' for x in (0.5, 3.2)]))

# 4) Pistas paralelas: dos aviones a la vez, con la nube en medio
pista = lambda x: (f'<path d="M{x - 60} 740 L{x + 60} 740 L{x + 95} 1120 L{x - 95} 1120 Z" fill="#22262e" stroke="#fff" stroke-width="5" /><path d="M{x} 760 V1060" stroke="#fff" stroke-width="10" stroke-dasharray="44 30" />'
                   + "".join(f'<rect x="{x + dx - 8}" y="1070" width="16" height="38" fill="#fff" />' for dx in (-66, -40, 40, 66)))
par = svg('<rect width="1080" height="1920" fill="#0e8f86" /><path d="M0 0 H1080 V700 Q600 640 0 720 Z" fill="#0a6d78" /><path d="M0 1500 Q400 1380 1080 1520 V1920 H0 Z" fill="#12a06b" />'
    + pista(255) + pista(665)
    + '<path d="M255 1120 V1920 M665 1120 V1920" stroke="#ffb020" stroke-width="8" stroke-dasharray="30 22" opacity="0.8" />'
    + '<defs><filter id="q-bl" x="-60%" y="-20%" width="220%" height="140%"><feGaussianBlur stdDeviation="26" /></filter></defs><g id="q-nub" filter="url(#q-bl)" fill="#eafffb" opacity="0.96">' + "".join(f'<ellipse cx="460" cy="{y}" rx="{r}" ry="78" />' for y, r in ((660, 105), (740, 120), (830, 108), (915, 122), (1000, 110), (1085, 124), (1170, 110), (1260, 126), (1350, 112), (1440, 128), (1530, 112), (1620, 126), (1710, 114), (1800, 124), (1890, 116))) + "</g>"
    + planta("q-a", "#ffd21f") + planta("q-b", "#ff7a45"))
E.append(escena("paralelas", "q", {"mis": "mismo-0.2", "sin": "sin-0.2"},
    [(par, None)],
    [("0.1", "cyan", "PISTAS PARALELAS", "Dos aviones<br />a la vez"), ("T.sin", "coral", "ENTRE LA NUBE", "Sin verse")],
    js=['tl.fromTo("#q-a", { x: 255, y: 1640 }, { x: 255, y: 930, duration: 6.2, ease: "none" }, 0);',
        'tl.fromTo("#q-b", { x: 665, y: 1660 }, { x: 665, y: 950, duration: 6.2, ease: "none" }, 0);',
        'tl.fromTo("#q-nub", { opacity: 0, scaleX: 0.3, svgOrigin: "460 1000" }, { opacity: 0.96, scaleX: 1, duration: 0.8, ease: "power2.out" }, T.sin-0.5);']))

E.append(invitacion(EP, [("0.1", "green", "CAPÍTULO 2", "No vuelas<br />solo"), ("T.sis", "green", "CAPÍTULO 2", f'<span style="font-size: 72px; line-height: 1.1; display: block; white-space: nowrap">El sistema de control<br />de tránsito aéreo</span>')],
                    {"sis": "sistema-0.3"}, "sistema+0.2", dur_v2=12.8))
montar(EP, E)
print("INTRO-cap2:", [i for i, _ in E])
