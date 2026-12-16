"""Introducción del Capítulo 7 (tráiler vertical). Ejecutar desde la raíz: python episodios/INTRO-cap7/build.py"""
import sys
from pathlib import Path

sys.path.insert(0, "tools")
from instrumentos import avion_atras, indicador
from tablero import velocimetro
from trailer import escena, grad, invitacion, montar, portada, svg, t

EP = Path("episodios/INTRO-cap7")
TIT = "Maniobras básicas en avión"
E = []
nube = lambda x, y, s=1.0, op=0.9: (f'<g fill="#f3f7fa" opacity="{op}"><ellipse cx="{x}" cy="{y}" rx="{90 * s:.0f}" ry="{30 * s:.0f}" />'
                                    f'<ellipse cx="{x + 40 * s:.0f}" cy="{y - 24 * s:.0f}" rx="{56 * s:.0f}" ry="{32 * s:.0f}" />'
                                    f'<ellipse cx="{x - 44 * s:.0f}" cy="{y - 12 * s:.0f}" rx="{44 * s:.0f}" ry="{24 * s:.0f}" /></g>')

# 0) Portada: cielo de atardecer (coral, distinto de los capítulos anteriores), avión visto desde atrás virando entre nubes
fondo = svg(grad("o-g", "#2a0d02", "#e0622a")
            + f'<g id="o-nubes">{nube(260, 1120, 1.3, 0.75)}{nube(860, 1180, 1.1, 0.6)}{nube(640, 1560, 1.6, 0.85)}{nube(180, 1660, 1.2, 0.7)}</g>'
            + avion_atras("o-av", 540, 1380, "#0a0f14", 1.25))
E.append(portada("7", TIT, "coral", fondo, {"gir": "girar-0.2"},
    js=['tl.to("#o-av", { rotation: -25, svgOrigin: "540 1380", duration: 1.1, ease: "sine.inOut", yoyo: true, repeat: 3 }, 0.1);',
        'tl.to("#o-nubes", { x: 120, duration: 5.5, ease: "none" }, 0);']))

# 1) Viraje estándar: vista cenital, el avión da la vuelta completa mientras el reloj llega a 2:00 (3° por segundo)
CX, CY, RV = 540, 905, 190
avion_top = (f'<g id="v-av"><g transform="translate({CX} {CY - RV}) rotate(90)">'
             f'<path d="M0 -44 Q7 -40 7 -24 L7 -6 L46 6 L46 14 L7 10 L5 30 L18 38 L18 44 L-18 44 L-18 38 L-5 30 L-7 10 L-46 14 L-46 6 L-7 -6 L-7 -24 Q-7 -40 0 -44 Z" fill="var(--amber)" stroke="#05080b" stroke-width="3" /></g></g>')
viraje = svg(grad("v-g", "#061c33", "#0b4f6c")
             + f'<circle cx="{CX}" cy="{CY}" r="{RV}" fill="none" stroke="var(--cyan)" stroke-width="6" stroke-dasharray="18 14" opacity="0.7" />'
             + f'<circle id="v-traza" cx="{CX}" cy="{CY}" r="{RV}" fill="none" stroke="var(--cyan)" stroke-width="10" stroke-dasharray="{2 * 3.1416 * RV:.0f}" stroke-dashoffset="{2 * 3.1416 * RV:.0f}" transform="rotate(-90 {CX} {CY})" />'
             + avion_top
             + f'<text id="v-reloj" x="{CX}" y="{CY + 8}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-weight="700" font-size="78" fill="var(--ink)">0:00</text>'
             + f'<text id="v-rumbo" x="{CX}" y="{CY + 64}" text-anchor="middle" font-family="JetBrains Mono, monospace" font-weight="700" font-size="40" fill="var(--amber)">000°</text>')
E.append(escena("viraje", "v", {"tres": "tres-0.2", "vue": "vuelta-0.3", "dos": "dos-0.2"},
    [(viraje, None)],
    [("0.1", "cyan", "VIRAJE ESTÁNDAR", "3° por<br />segundo"), ("T.dos", "amber", "360° COMPLETOS", "En 2<br />minutos")],
    js=['const v = { s: 0 }; const rel = document.getElementById("v-reloj"); const rum = document.getElementById("v-rumbo");',
        'tl.to(v, { s: 120, duration: 4.4, ease: "none", onUpdate: () => { const s = Math.round(v.s); rel.textContent = Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0"); rum.textContent = String(Math.min(360, Math.round(v.s * 3))).padStart(3, "0") + "°"; } }, 0.4);',
        f'tl.to("#v-av", {{ rotation: 360, svgOrigin: "{CX} {CY}", duration: 4.4, ease: "none" }}, 0.4);',
        'tl.to("#v-traza", { strokeDashoffset: 0, duration: 4.4, ease: "none" }, 0.4);',
        'tl.to("#v-reloj", { fill: "#3ddc84", duration: 0.2 }, 4.8);']))

# 2) Actitud anormal con la nariz abajo: el instinto (tirar) se tacha; el manual: potencia, alas, nariz (pág. 7-28)
AX, AY, AR = 540, 800, 130
paso = lambda i, y, n, txt: (f'<g id="a-p{i}" opacity="0"><circle cx="230" cy="{y}" r="26" fill="#3ddc84" />'
                             + t(230, y + 11, n, "#05080b", 30) + t(272, y + 12, txt, "#e9f1f5", 34, "start") + '</g>')
anormal = svg(grad("a-g", "#2a0a0a", "#6b1d1d") + indicador("a1", AX, AY, AR)
              + f'<g id="a-ins" opacity="0"><rect x="300" y="985" width="480" height="76" rx="38" fill="#ff4d4d" />'
              + t(540, 1036, "INSTINTO: TIRAR ↑", "#05080b", 40)
              + '<line x1="310" y1="1023" x2="770" y2="1023" stroke="#05080b" stroke-width="8" id="a-tacha" opacity="0" /></g>'
              + paso(1, 975, "1", "REDUCE POTENCIA") + paso(2, 1040, "2", "NIVELA LAS ALAS") + paso(3, 1105, "3", "SUBE LA NARIZ"))
E.append(escena("anormal", "a", {"anor": "anormal-0.2", "tir": "tirar-0.2", "man": "manual-0.2"},
    [(anormal, None)],
    [("0.1", "red", "ACTITUD ANORMAL", "Nariz<br />abajo"), ("T.man", "green", "EL MANUAL DICE", "En este<br />orden")],
    js=[f'tl.set("#a1-hz", {{ rotation: 32, y: -70, svgOrigin: "{AX} {AY}" }}, 0);',
        f'tl.to("#a1-hz", {{ rotation: 38, y: -80, svgOrigin: "{AX} {AY}", duration: 1.6, ease: "sine.inOut" }}, 0.2);',
        'tl.fromTo("#a-ins", { opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, T.tir);',
        'tl.to("#a-tacha", { opacity: 1, duration: 0.15 }, T.man);', 'tl.to("#a-ins", { opacity: 0, duration: 0.25 }, T.man+0.3);',
        'tl.to("#a-p1", { opacity: 1, duration: 0.25 }, T.man+0.4);',
        'tl.to("#a-p2", { opacity: 1, duration: 0.25 }, T.man+0.8);',
        f'tl.to("#a1-hz", {{ rotation: 0, svgOrigin: "{AX} {AY}", duration: 0.4, ease: "power2.inOut" }}, T.man+0.8);',
        'tl.to("#a-p3", { opacity: 1, duration: 0.25 }, T.man+1.2);',
        f'tl.to("#a1-hz", {{ y: 0, svgOrigin: "{AX} {AY}", duration: 0.5, ease: "power2.inOut" }}, T.man+1.2);']))

# 3) Despegue por instrumentos: pista vista desde la cabina, el velocímetro sube y el avión entra a la nube
WX0, WX1, WY0, WY1, HY = 140, 940, 690, 960, 800
pista = (f'<defs><clipPath id="d-wclip"><rect x="{WX0}" y="{WY0}" width="{WX1 - WX0}" height="{WY1 - WY0}" rx="30" /></clipPath></defs>'
         f'<g clip-path="url(#d-wclip)"><g id="d-mundo">'
         f'<rect x="0" y="{HY - 500}" width="1080" height="500" fill="#8fb4d6" />'
         f'<rect x="0" y="{HY}" width="1080" height="500" fill="#3f6b4a" />'
         f'<path d="M505 {HY} L575 {HY} L860 {WY1 + 120} L220 {WY1 + 120} Z" fill="#3a3f45" />'
         f'<g id="d-raya">' + "".join(f'<rect x="{540 - 2 - k * 1.2:.0f}" y="{HY + 8 + k * 34}" width="{4 + k * 2.4:.0f}" height="{10 + k * 6}" fill="#f3f7fa" />' for k in range(7)) + '</g>'
         f'</g><rect id="d-niebla" x="{WX0}" y="{WY0}" width="{WX1 - WX0}" height="{WY1 - WY0}" fill="#dfe6ec" opacity="0" /></g>'
         f'<rect x="{WX0}" y="{WY0}" width="{WX1 - WX0}" height="{WY1 - WY0}" rx="30" fill="none" stroke="#0a0f14" stroke-width="14" />'
         f'<rect x="533" y="{WY0}" width="14" height="{WY1 - WY0}" fill="#0a0f14" />')
despegue = svg(grad("d-g", "#081a2b", "#12466b") + pista + velocimetro("d0", 400, 1060, 78) + indicador("d1", 680, 1060, 78))
E.append(escena("despegue", "d", {"pis": "pista-0.2", "nub": "nubes-0.3"},
    [(despegue, None)],
    [("0.1", "cyan", "DESPEGUE IFR", "Solo<br />instrumentos")],
    js=['tl.fromTo("#d-raya", { y: 0 }, { y: 34, duration: 0.25, ease: "none", repeat: 9 }, 0.1);',
        'tl.fromTo("#d0-ag", { rotation: 0 }, { rotation: 150, svgOrigin: "400 1060", duration: 2.6, ease: "power1.in" }, 0.1);',
        'tl.to("#d-mundo", { y: 110, duration: 1.0, ease: "power2.inOut" }, T.nub-0.6);',
        'tl.to("#d1-hz", { y: 16, svgOrigin: "680 1060", duration: 1.0, ease: "power2.inOut" }, T.nub-0.6);',
        'tl.to("#d-niebla", { opacity: 0.92, duration: 0.8 }, T.nub);']))

E.append(invitacion(EP, [("0.1", "coral", "CAPÍTULO 7", "¿Listo para<br />maniobrar?"),
                         ("T.man", "coral", "CAPÍTULO 7", '<span style="font-size: 90px; line-height: 1.1; display: block; white-space: nowrap">Maniobras básicas<br />en avión</span>')],
                    {"man": "maniobras-0.4"}, "avión+0.2"))
montar(EP, E)
print("INTRO-cap7:", [i for i, _ in E])
