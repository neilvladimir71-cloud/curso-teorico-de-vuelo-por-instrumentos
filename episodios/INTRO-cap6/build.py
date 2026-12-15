"""Introducción del Capítulo 6 (tráiler vertical). Ejecutar desde la raíz: python episodios/INTRO-cap6/build.py"""
import sys
from pathlib import Path

sys.path.insert(0, "tools")
from instrumentos import altimetro, indicador, vario
from tablero import sixpack, velocimetro
from trailer import escena, grad, invitacion, montar, portada, svg, t

EP = Path("episodios/INTRO-cap6")
TIT = "Vuelo por actitud en avión"
E = []
X0, DX, Y0, DY, R = 300, 240, 830, 250, 100       # six-pack dentro de la zona segura (x ≤ 880)
POS = [(X0 + c * DX, Y0 + f * DY) for f in range(2) for c in range(3)]   # 0 VEL 1 ACT 2 ALT 3 VIR 4 RUMBO 5 VARIO

# 0) Portada: vista desde la cabina. Arriba el parabrisas con el horizonte real, abajo el indicador de actitud;
#    en el banqueo a la izquierda los dos horizontes giran igual (el disco queda fijo con el mundo, el avión rota alrededor).
WX0, WX1, WY0, WY1 = 140, 940, 1062, 1262          # parabrisas
WC = (WY0 + WY1) // 2
ventana = (f'<defs><clipPath id="o-wclip"><rect x="{WX0}" y="{WY0}" width="{WX1 - WX0}" height="{WY1 - WY0}" rx="34" /></clipPath></defs>'
           f'<g clip-path="url(#o-wclip)"><g id="o-win">'
           f'<rect x="-200" y="{WC - 700}" width="1480" height="700" fill="var(--sky)" />'
           f'<rect x="-200" y="{WC}" width="1480" height="700" fill="var(--earth)" />'
           f'<path d="M-200 {WC} L120 {WC} Q220 {WC - 46} 330 {WC - 14} Q420 {WC - 58} 520 {WC} L760 {WC} Q850 {WC - 40} 960 {WC - 10} Q1060 {WC - 36} 1280 {WC} Z" fill="#3f6b4a" />'
           f'<line x1="-200" y1="{WC}" x2="1280" y2="{WC}" stroke="var(--ink)" stroke-width="5" />'
           + "".join(f'<rect x="{x - 4}" y="{WC + 6 - h * 0.35:.0f}" width="8" height="{h * 0.4:.0f}" fill="#5a3a1e" />'
                     f'<path d="M{x} {WC + 6 - h} L{x + h * 0.32:.0f} {WC + 6 - h * 0.3:.0f} L{x - h * 0.32:.0f} {WC + 6 - h * 0.3:.0f} Z" fill="#1f7a3a" />'
                     for x, h in ((215, 62), (262, 46), (610, 70), (668, 52), (850, 58), (895, 42)))
           + "".join(f'<g fill="#f3f7fa" opacity="0.9"><ellipse cx="{x}" cy="{y}" rx="46" ry="16" /><ellipse cx="{x + 24}" cy="{y - 12}" rx="28" ry="16" /></g>'
                     for x, y in ((300, WC - 78), (760, WC - 86)))
           + f'</g></g>'
           f'<rect x="{WX0}" y="{WY0}" width="{WX1 - WX0}" height="{WY1 - WY0}" rx="34" fill="none" stroke="#0a0f14" stroke-width="16" />'
           f'<rect x="533" y="{WY0}" width="14" height="{WY1 - WY0}" fill="#0a0f14" />'
           f'<path d="M{WX0 - 20} {WY1 + 4} Q540 {WY1 - 40} {WX1 + 20} {WY1 + 4} L{WX1 + 20} {WY1 + 60} L{WX0 - 20} {WY1 + 60} Z" fill="#0a0f14" />')
fondo = svg(grad("o-g", "#03361f", "#16a34a") + ventana + indicador("o", 540, 1520, 210))
gira = lambda sel, oy: f'tl.to("{sel}", {{ rotation: 15, svgOrigin: "540 {oy}", duration: 1.2, ease: "sine.inOut", yoyo: true, repeat: 1 }}, 0.1);'
E.append(portada("6", TIT, "green", fondo, {"ins": "instrumentos-0.3"}, js=[gira("#o-win", WC), gira("#o-hz", 1520)]))

# 1) Método: primero la actitud (indicador), después el resultado (velocidad, altitud, vario)
paso = lambda i, x, y, n, txt, col: (f'<g id="m-{i}" opacity="0"><circle cx="{x}" cy="{y}" r="30" fill="{col}" />'
                                     + t(x, y + 12, n, "#05080b", 34) + t(x + 48, y + 12, txt, "#e9f1f5", 34, "start") + '</g>')
res = [(300, velocimetro("m0", 300, 1050, 80)), (540, altimetro("m2", 540, 1050, 80)), (780, vario("m5", 780, 1050, 80))]
chk = "".join(f'<g class="m-ok" opacity="0"><circle cx="{x + 62}" cy="990" r="24" fill="#3ddc84" /><path d="M{x + 50} 990 l9 10 l16 -20" fill="none" stroke="#05080b" stroke-width="7" stroke-linecap="round" /></g>' for x, _ in res)
metodo = svg(grad("m-g", "#052e1a", "#0f6b3d") + paso("p1", 150, 720, "1", "ACTITUD", "#ffb020")
             + indicador("m1", 540, 815, 100)
             + paso("p2", 150, 945, "2", "RESULTADO", "#22d3ee")
             + f'<g id="m-res" opacity="0.25">{"".join(h for _, h in res)}</g>' + chk)
E.append(escena("metodo", "m", {"pon": "pones", "act": "actitud-0.3", "res": "resultado-0.3"},
    [(metodo, None)],
    [("0.1", "green", "EL SECRETO", "Primero<br />la actitud"), ("T.res", "cyan", "DESPUÉS", "Revisa el<br />resultado")],
    js=['tl.to("#m-p1", { opacity: 1, duration: 0.3 }, 0.2);',
        'tl.set("#m1-hz", { rotation: -22, y: 30, svgOrigin: "540 815" }, 0);',
        'tl.to("#m1-hz", { rotation: 0, y: 0, svgOrigin: "540 815", duration: 1.3, ease: "sine.inOut" }, T.pon);',
        'tl.to("#m-p2", { opacity: 1, duration: 0.3 }, T.res-0.2);', 'tl.to("#m-res", { opacity: 1, duration: 0.3 }, T.res-0.2);',
        'tl.to(".m-ok", { opacity: 1, scale: 1.2, transformOrigin: "50% 50%", duration: 0.25, stagger: 0.3, ease: "back.out(2)" }, T.res+0.3);']))

# 2) Barrido: el foco salta del horizonte a cada instrumento y vuelve (rayos de una rueda)
six, _ = sixpack("s", X0, Y0, DX, DY, R)
foco = f'<circle id="s-foco" cx="0" cy="0" r="{R + 18}" fill="none" stroke="#ffb020" stroke-width="12" />'
barrido = svg(grad("s-g", "#06243a", "#0b4f6c") + six + foco)
orden = [1, 0, 1, 2, 1, 5, 1, 4, 1, 3, 1]
js = [f'tl.set("#s-foco", {{ x: {POS[1][0]}, y: {POS[1][1]} }}, 0);']
for k, i in enumerate(orden[1:], 1):
    js.append(f'tl.to("#s-foco", {{ x: {POS[i][0]}, y: {POS[i][1]}, duration: 0.22, ease: "power2.inOut" }}, {0.3 + 0.42 * k:.2f});')
E.append(escena("barrido", "s", {"ojo": "ojos-0.2"},
    [(barrido, None)],
    [("0.1", "amber", "EL BARRIDO", "Ojos en<br />movimiento")],
    js=js + ['tl.to("#s1-hz", { rotation: 8, svgOrigin: "540 830", duration: 2.4, ease: "sine.inOut", yoyo: true, repeat: 1 }, 0);']))

# 3) Las tres trampas: fijación, omisión y énfasis
six3, _ = sixpack("e", X0, Y0, DX, DY, R)
x2, y2 = POS[2]
trampas = svg(grad("e-g", "#2a0a0a", "#7a1414") + six3
              + f'<circle id="e-fij" cx="{POS[1][0]}" cy="{POS[1][1]}" r="{R + 18}" fill="none" stroke="#ffb020" stroke-width="12" opacity="0" />'
              + f'<g id="e-x" opacity="0"><circle cx="{x2}" cy="{y2}" r="{R + 6}" fill="#05080b" opacity="0.8" /><path d="M{x2 - 60} {y2 - 60} L{x2 + 60} {y2 + 60} M{x2 + 60} {y2 - 60} L{x2 - 60} {y2 + 60}" stroke="#ff4d4d" stroke-width="16" stroke-linecap="round" /></g>')
E.append(escena("trampas", "e", {"mir": "mirando-0.3", "olv": "olvidarte-0.3", "cre": "creerle-0.3"},
    [(trampas, None)],
    [("0.1", "red", "TRES TRAMPAS", "¡Cuidado!"), ("T.mir", "amber", "1 · FIJACIÓN", "Mirar<br />uno solo"),
     ("T.olv", "red", "2 · OMISIÓN", "Olvidar<br />uno"), ("T.cre", "magenta", "3 · ÉNFASIS", "Creerle<br />demasiado")],
    js=['tl.to("#e-fij", { opacity: 1, duration: 0.2 }, T.mir);', 'tl.to("#e-i0, #e-i2, #e-i3, #e-i4, #e-i5", { opacity: 0.2, duration: 0.3 }, T.mir);',
        'tl.to("#e-fij", { scale: 1.08, transformOrigin: "50% 50%", duration: 0.25, yoyo: true, repeat: 3 }, T.mir+0.3);',
        'tl.to("#e-fij", { opacity: 0, duration: 0.2 }, T.olv-0.2);', 'tl.to("#e-i0, #e-i3, #e-i4, #e-i5", { opacity: 1, duration: 0.2 }, T.olv-0.2);',
        'tl.to("#e-x", { opacity: 1, duration: 0.25 }, T.olv);',
        'tl.to("#e-x", { opacity: 0, duration: 0.2 }, T.cre-0.2);', 'tl.to("#e-i2", { opacity: 1, duration: 0.2 }, T.cre-0.2);',
        'tl.to("#e-i0, #e-i1, #e-i2, #e-i3, #e-i4", { opacity: 0.2, duration: 0.3 }, T.cre);',
        f'tl.to("#e-i5", {{ scale: 1.45, svgOrigin: "{POS[5][0]} {POS[5][1]}", duration: 0.5, ease: "back.out(1.6)" }}, T.cre);',
        f'tl.to("#e5-ag", {{ rotation: 60, svgOrigin: "{POS[5][0]} {POS[5][1]}", duration: 0.6, ease: "power2.out" }}, T.cre+0.3);']))

E.append(invitacion(EP, [("0.1", "green", "CAPÍTULO 6", "¿Listo para<br />volar así?"),
                         ("T.act", "green", "CAPÍTULO 6", '<span style="font-size: 90px; line-height: 1.1; display: block; white-space: nowrap">Vuelo por actitud<br />en avión</span>')],
                    {"act": "actitud-0.4"}, "avión+0.2"))
montar(EP, E)
print("INTRO-cap6:", [i for i, _ in E])
