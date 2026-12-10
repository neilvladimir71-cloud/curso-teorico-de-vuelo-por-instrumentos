"""Introducción del Capítulo 1 (tráiler vertical). Ejecutar desde la raíz: python episodios/INTRO-cap1/build.py"""
import sys
from pathlib import Path

sys.path.insert(0, "tools")
from instrumentos import avion_lateral
from trailer import COL, escena, flecha, grad, invitacion, montar, portada, svg, t, video

EP = Path("episodios/INTRO-cap1")
TIT = "El sistema nacional del espacio aéreo"
E = []

# 0) Portada: azul, video real con fronteras luminosas en el cielo
fronteras = "".join(f'<path class="fr" d="{d}" fill="{c}" fill-opacity="0.14" stroke="{c}" stroke-width="6" stroke-dasharray="26 16" />' for d, c in (
    ("M-20 1120 L-20 1030 L300 1030 L300 1300 L820 1300 L820 1030 L1100 1030 L1100 1120", "#22d3ee"),
    ("M60 1920 L60 1380 L1020 1380 L1020 1920", "#3b82f6"),
    ("M200 1920 L200 1560 L880 1560 L880 1920", "#d946ef"),
    ("M-20 240 L1100 240 L1100 -20 L-20 -20 Z", "#8b5cf6")))
E.append(portada("1", TIT, "cyan",
    '<video id="o-v" class="clip v" src="assets/clips/cabina-lenta.mp4" muted playsinline data-start="0" data-duration="4.39" data-track-index="0"></video>'
    + '<div class="capa" style="background: rgba(11,47,130,0.55)"></div>' + svg(f'<g id="o-fr">{fronteras}</g>').replace("<svg ", '<svg style="position: absolute; inset: 0" '),
    {"fro": "fronteras-0.2"},
    js=['tl.fromTo(".fr", { strokeDashoffset: 0 }, { strokeDashoffset: -420, duration: 4.4, ease: "none" }, 0);',
        'tl.fromTo("#o-fr", { opacity: 0.65 }, { opacity: 1, duration: 0.3, yoyo: true, repeat: 3 }, T.fro);']))

# 1) Clases de espacio aéreo
aire = svg(grad("c-cielo", "#0b2f63", "#5db4f0")
    + '<g id="c-a"><rect x="0" y="0" width="1080" height="735" fill="#8b5cf6" opacity="0.5" /><line x1="0" y1="735" x2="1080" y2="735" stroke="#8b5cf6" stroke-width="10" /></g>'
    + '<g id="c-b" stroke="#fff" stroke-width="4"><rect x="110" y="770" width="360" height="85" fill="#3b82f6" /><rect x="165" y="855" width="250" height="85" fill="#1e6fd9" /><rect x="215" y="940" width="150" height="100" fill="#0b4fb0" /></g>'
    + '<g id="c-c" stroke="#fff" stroke-width="4"><rect x="500" y="855" width="190" height="85" fill="#d946ef" /><rect x="540" y="940" width="110" height="100" fill="#a21caf" /></g>'
    + '<g id="c-d" stroke="#fff" stroke-width="4" stroke-dasharray="14 10"><rect x="725" y="950" width="120" height="90" fill="#60a5fa" /></g>'
    + '<path d="M0 1040 L1080 1040 L1080 1920 L0 1920 Z" fill="#2e8b45" /><path d="M0 1100 Q300 1040 560 1110 T1080 1080 L1080 1920 L0 1920 Z" fill="#8a5a2b" />'
    + t(970, 690, "A", size=72, extra='id="c-at"') + t(290, 1012, "B", size=64, extra='id="c-bt"') + t(595, 1010, "C", size=64, extra='id="c-ct"') + t(785, 1015, "D", size=56, extra='id="c-dt"')
    + f'<g id="c-av">{avion_lateral("c-avi", 0, 0, s=0.6)}</g>')
E.append(escena("clases", "c", {"cap": "capas-0.2", "reg": "cada-0.1", "ent": "dejarte-0.1"},
    [(aire, None)],
    [("0.1", "cyan", "CLASES A, B, C, D, E Y G", "Un cielo<br />por capas"), ("T.reg", "amber", "CADA UNA", "Con sus<br />reglas")],
    extra='    <div id="c-per">¿TE DEJAN ENTRAR?</div>',
    css="#c-per { position: absolute; left: 140px; top: 1040px; padding: 2px 16px; background: var(--amber); font-family: var(--font-mono); font-weight: 700; font-size: 36px; color: var(--ground); opacity: 0; }",
    js=['tl.from(["#c-a", "#c-at"], { y: -750, duration: 0.5, ease: "power3.out" }, 0.1);']
       + [f'tl.from(["#c-{k}", "#c-{k}t"], {{ y: 500, opacity: 0, duration: 0.5, ease: "back.out(1.4)" }}, {x});' for k, x in (("b", 0.5), ("c", 0.9), ("d", 1.3))]
       + ['tl.fromTo("#c-av", { x: 1180, y: 800, scaleX: -1 }, { x: 740, y: 800, duration: 2.2, ease: "power2.out" }, T.reg);',
          'tl.to("#c-per", { opacity: 1, duration: 0.2 }, T.ent);']))

# 2) Zonas prohibidas (planta)
zona = svg('<rect width="1080" height="1920" fill="#1f6b43" />'
    + '<path d="M0 300 Q300 420 420 900 T300 1920 L0 1920 Z" fill="#2e8b45" /><path d="M1080 200 Q800 700 900 1200 T700 1920 L1080 1920 Z" fill="#8a7a3b" opacity="0.7" /><path d="M-20 1500 Q400 1350 600 1500 T1100 1400" fill="none" stroke="#1e6fd9" stroke-width="46" />'
    + '<path d="M60 1060 L1060 800" stroke="#ff3df0" stroke-width="10" stroke-dasharray="30 18" />'
    + '<g id="p-z"><circle cx="600" cy="910" r="140" fill="#ff4d4d" fill-opacity="0.5" stroke="#ff4d4d" stroke-width="8" />'
    + "".join(f'<line x1="{600 + x}" y1="{910 - 128}" x2="{600 + x}" y2="{910 + 128}" stroke="#ff4d4d" stroke-width="5" />' for x in (-40, 0, 40)) + "</g>"
    + '<g id="p-av"><path d="M0 -46 L10 -14 L62 6 L62 18 L10 12 L7 40 L22 52 L22 60 L0 54 L-22 60 L-22 52 L-7 40 L-10 12 L-62 18 L-62 6 L-10 -14 Z" fill="#fff" stroke="#05080b" stroke-width="3" /></g>')
E.append(escena("prohibidas", "p", {"no": "no-0.15", "ruta": "ruta-0.25", "just": "justo-0.15"},
    [(zona, None)],
    [("0.1", "red", "ÁREA PROHIBIDA", "Aquí no<br />se vuela"), ("T.ruta", "magenta", "¿Y SI TU RUTA…", "Pasa justo<br />por ahí?")],
    extra='    <div id="p-pel">P-123 · EJEMPLO</div>',
    css="#p-pel { position: absolute; left: 470px; top: 1058px; padding: 2px 14px; background: var(--ground); border: 3px solid var(--red); font-family: var(--font-mono); font-weight: 700; font-size: 28px; color: var(--ink); }",
    js=['tl.from("#p-z", { scale: 0, svgOrigin: "600 910", duration: 0.5, ease: "back.out(1.6)" }, T.no-0.3);', 'tl.from("#p-pel", { opacity: 0, duration: 0.3 }, T.no);',
        'tl.fromTo("#p-av", { x: 40, y: 1065, rotation: 75, svgOrigin: "0 0" }, { x: 420, y: 966, duration: 4.4, ease: "none" }, 0);',
        'tl.to("#p-z", { opacity: 0.35, duration: 0.15, yoyo: true, repeat: 5 }, T.just);']))

# 3) Cartas: carta original de la FAA con símbolos que se encienden
anillo = lambda i, x, y, rx, ry: f'<ellipse class="an" id="{i}" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#ffb020" fill-opacity="0.18" stroke="#ff7a00" stroke-width="9" />'
carta = ('<div class="capa" style="background: #fff"><img src="assets/img/carta.jpg" width="1627" height="2495" style="position: absolute; left: -330px; top: -250px" />'
         + svg(anillo("k-a1", 252, 780, 100, 62) + anillo("k-a2", 150, 905, 150, 72) + anillo("k-a3", 548, 1000, 90, 130)).replace("<svg ", '<svg style="position: absolute; inset: 0" ')
         + '<div class="capa" style="background: linear-gradient(180deg, rgba(5,8,11,0.95) 0, rgba(5,8,11,0.88) 640px, rgba(5,8,11,0) 760px)"></div></div>')
E.append(escena("cartas", "k", {"sim": "símbolos-0.2", "idi": "idioma-0.3", "apr": "aprendes-0.2"},
    [(carta, None)],
    [("0.1", "coral", "CARTAS DE VUELO", "¿Idioma<br />secreto?"), ("T.apr", "green", "CAPÍTULO 1", "Aprende<br />a leerlas")],
    extra='    <div id="k-fte">KAVL · ILS or LOC RWY 35 · ejemplo</div>',
    css="#k-fte { position: absolute; left: 140px; top: 1050px; padding: 2px 12px; background: rgba(5,8,11,0.92); font-family: var(--font-mono); font-size: 28px; color: var(--ink); }",
    js=['tl.from(".an", { opacity: 0, scale: 0.3, transformOrigin: "50% 50%", duration: 0.4, stagger: 0.4, ease: "back.out(1.8)" }, T.sim);',
        'tl.to(".an", { attr: { stroke: "#3ddc84" }, fill: "#3ddc84", duration: 0.3 }, T.apr);']))

# 4) Mínimos: baja, no ve la pista y se va al aire
mini = svg(grad("w-c", "#3b0764", "#ff9a5a")
    + '<path d="M0 1090 L1080 1090 L1080 1920 L0 1920 Z" fill="#3a2a55" /><path d="M620 1090 L760 1090 L980 1920 L400 1920 Z" fill="#1d1d28" /><path d="M690 1130 L690 1900" stroke="#fff" stroke-width="10" stroke-dasharray="50 40" />'
    + '<g id="w-nb" fill="#efe6f4">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.36:.0f}" />' for x, y, r in ((120, 1120, 260), (480, 1090, 300), (820, 1100, 280), (1020, 1180, 240), (300, 1250, 330), (700, 1260, 360), (960, 1400, 320), (180, 1430, 340), (560, 1480, 380), (900, 1640, 360), (260, 1680, 380))) + '<rect x="0" y="1120" width="1080" height="800" /></g>'
    + '<line id="w-ln" x1="0" y1="1010" x2="1080" y2="1010" stroke="#ffb020" stroke-width="8" stroke-dasharray="30 16" />'
    + f'<g id="w-m"><g id="w-r">{avion_lateral("w-av", 0, 0, s=0.75)}</g></g>')
E.append(escena("minimos", "w", {"alt": "altitud-0.2", "ves": "todavía-0.2", "irte": "irte-0.25"},
    [(mini, None)],
    [("0.1", "amber", "LOS MÍNIMOS", "Altitud<br />exacta"), ("T.ves", "coral", "SI LLEGAS Y NO VES…", "¿Y la<br />pista?"), ("T.irte", "green", "¡NO SIGAS!", "Vete<br />al aire")],
    extra='    <div id="w-lab">ALTITUD MÍNIMA</div>',
    css="#w-lab { position: absolute; left: 140px; top: 1022px; padding: 2px 14px; background: var(--amber); font-family: var(--font-mono); font-weight: 700; font-size: 32px; color: var(--ground); }",
    js=['tl.from("#w-ln", { scaleX: 0, svgOrigin: "0 1010", duration: 0.5 }, T.alt);', 'tl.from("#w-lab", { opacity: 0, duration: 0.3 }, T.alt);',
        'tl.fromTo("#w-m", { x: -80, y: 760 }, { x: 560, y: 965, duration: 4.35, ease: "none" }, 0);', 'tl.set("#w-r", { rotation: 14, svgOrigin: "0 0" }, 0);',
        'tl.to("#w-r", { rotation: -20, svgOrigin: "0 0", duration: 0.4, ease: "power2.out" }, T.irte);',
        'tl.to("#w-m", { x: 900, y: 760, duration: 1.7, ease: "power1.in" }, T.irte+0.1);']))

E.append(invitacion(EP, [("0.1", "cyan", "CAPÍTULO 1", "Empieza<br />aquí"), ("T.sis", "cyan", "CAPÍTULO 1", f'<span style="font-size: 78px; line-height: 1.1; display: block">{TIT}</span>')],
                    {"sis": "sistema-0.3"}, "sistema+0.2", dur_v2=12.8))
montar(EP, E)
print("INTRO-cap1:", [i for i, _ in E])
