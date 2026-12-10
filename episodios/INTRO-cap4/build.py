"""Introducción del Capítulo 4 (tráiler vertical). Ejecutar desde la raíz: python episodios/INTRO-cap4/build.py"""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, "tools")
from instrumentos import avion_atras, avion_lateral
from trailer import escena, flecha, grad, invitacion, montar, portada, svg, t

EP = Path("episodios/INTRO-cap4")
TIT = "Los factores aerodinámicos"
ALA = "M0 0 C0 -70 120 -120 260 -112 C420 -102 560 -40 640 14 C500 20 300 34 160 44 C60 50 0 40 0 0 Z"
rnd = random.Random(4)
E = []


def flujo(cls, y0, y1, yala, col, paso=90, amp=150):
    """Líneas de corriente que se apartan al pasar por el ala (centrada en x 540, y yala)."""
    out = []
    for y in range(y0, y1, paso):
        d = y - yala
        if -105 < d < 75:
            continue
        b = amp * math.exp(-(abs(d) - 75) / 280) * (1 if d < 0 else -0.45)
        out.append(f'<path class="{cls}" d="M-150 {y} C150 {y} 230 {y - b:.0f} 430 {y - b:.0f} S800 {y + 0.15 * b:.0f} 1230 {y + 0.25 * b:.0f}" fill="none" stroke="{col}" stroke-width="9" stroke-linecap="round" stroke-dasharray="150 70" opacity="0.75" />')
    return "".join(out)


# 0) Portada: naranja, el aire pasando por un ala
fondo = svg(grad("o-g", "#b02a04", "#ff6a1a") + flujo("fl", 90, 1920, 1470, "#ffd9a0")
            + f'<path d="{ALA}" transform="translate(130 1480) scale(1.28)" fill="#2b0f05" stroke="#fff" stroke-width="6" />')
E.append(portada("4", TIT, "amber", fondo, {"cue": "cuesta-0.2"},
    js=['tl.fromTo(".fl", { strokeDashoffset: 0 }, { strokeDashoffset: -2200, duration: 6.1, ease: "none" }, 0);']))

# 1) Calor: el aire se adelgaza y al avión le cuesta subir
pts = [(rnd.randint(20, 1060), rnd.randint(690, 1640)) for _ in range(170)]
aire = "".join(f'<circle class="{"ai" if i % 4 else "aq"}" cx="{x}" cy="{y}" r="11" fill="#fff" opacity="0.9" />' for i, (x, y) in enumerate(pts))
calor = svg(grad("c-g", "#ff5a1f", "#ffd21f") + '<g id="c-sol"><circle cx="900" cy="800" r="130" fill="#fff6c2" /><circle cx="900" cy="800" r="210" fill="#fff6c2" opacity="0.35" /></g>'
            + '<path d="M0 1650 H1080 V1920 H0 Z" fill="#8a3b12" /><path d="M0 1600 L1080 1600 L1080 1680 L0 1680 Z" fill="#2b2b33" /><path d="M0 1640 H1080" stroke="#fff" stroke-width="10" stroke-dasharray="70 50" />'
            + f'<g id="c-ai">{aire}</g><g id="c-av">{avion_lateral("c-avi", 0, 0, col="#1b2430", s=1.5)}</g>')
E.append(escena("calor", "c", {"cal": "calor-0.2", "del": "delgado-0.4", "ala": "alas-0.1"},
    [(calor, None)],
    [("0.1", "red", "AL MEDIODÍA", "Mucho<br />calor"), ("T.del", "cyan", "EL AIRE SE ADELGAZA", "Y tus alas<br />lo sienten")],
    js=['tl.from("#c-sol", { scale: 0.4, svgOrigin: "900 800", duration: 1.2, ease: "back.out(1.5)" }, 0.1);',
        'tl.to(".ai", { opacity: 0, y: -120, duration: 0.8, stagger: { amount: 0.5 } }, T.del);', 'tl.to(".aq", { opacity: 1, duration: 0.3 }, T.del);',
        'tl.fromTo("#c-av", { x: -80, y: 1030 }, { x: 440, y: 920, duration: 2.0, ease: "power1.out" }, 0);', 'tl.to("#c-av", { x: 620, y: 1010, duration: 2.8, ease: "sine.inOut" }, 2.0);', 'tl.set("#c-avi", { rotation: -10, svgOrigin: "0 0" }, 0);',
        'tl.to("#c-avi", { rotation: -5, svgOrigin: "0 0", duration: 0.12, yoyo: true, repeat: 9 }, T.ala);']))

# 2) Mando inverso: la curva de potencia
curva = "M175 735 C225 900 300 1005 400 1005 C540 1005 660 930 745 770"
panel = svg('<rect width="1080" height="1920" fill="#037a76" /><path d="M0 1330 Q300 1240 640 1330 T1100 1290 V1920 H0 Z" fill="#0a5f6b" /><path d="M0 1560 Q400 1460 1080 1580 V1920 H0 Z" fill="#12364f" />'
            '<rect x="120" y="690" width="668" height="430" rx="18" fill="#05131c" /><path d="M165 715 V1060 H765" fill="none" stroke="#e9f1f5" stroke-width="6" />'
            + t(185, 1102, "LENTO", "#ff4d4d", 34, "start") + t(760, 1102, "RÁPIDO", "#22d3ee", 34, "end")
            + t(470, 750, "POTENCIA NECESARIA", "#ffb020", 32)
            + f'<path id="s-cur" d="{curva}" fill="none" stroke="#22d3ee" stroke-width="12" stroke-linecap="round" /><path id="s-roj" d="M175 735 C225 900 300 1005 400 1005" fill="none" stroke="#ff4d4d" stroke-width="16" stroke-linecap="round" opacity="0" />'
            + f'<g id="s-av">{avion_lateral("s-avi", 0, 0, s=0.6)}</g>')
E.append(escena("lento", "s", {"pun": "punto-0.1", "len": "lento-0.2", "pot": "más@2-0.1"},
    [(panel, None)],
    [("0.1", "green", "Y NO ES TODO…", "Vuela más<br />lento"), ("T.pot", "red", "¡AL REVÉS!", "Más<br />potencia")],
    js=['const sp = document.querySelector("#s-cur"); const sl = sp.getTotalLength();',
        'tl.fromTo("#s-cur", { strokeDasharray: sl, strokeDashoffset: sl }, { strokeDashoffset: 0, duration: 1, ease: "power2.out" }, 0.2);',
        'const ss = { p: 0.97 }; const pon = () => { const a = sp.getPointAtLength(sl * ss.p); document.querySelector("#s-av").setAttribute("transform", `translate(${a.x} ${a.y - 34}) rotate(${-14 * (1 - ss.p)})`); };',
        'tl.to(ss, { p: 0.45, duration: 2.2, ease: "power1.inOut", onUpdate: pon }, 0.3);', 'tl.to(ss, { p: 0.15, duration: 2.6, ease: "power1.in", onUpdate: pon }, T.len-0.5);', 'tl.to("#s-roj", { opacity: 1, duration: 0.3 }, T.len);']))

# 3) Viraje a 60°: factor de carga 2
vir = svg('<g id="v-mun"><rect x="-1200" y="-1400" width="3500" height="2280" fill="#5b21b6" /><rect x="-1200" y="300" width="3500" height="580" fill="#e0407f" /><rect x="-1200" y="600" width="3500" height="280" fill="#ff8a5c" /><rect x="-1200" y="880" width="3500" height="2300" fill="#1e1b4b" /></g>'
          + f'<g id="v-av">{avion_atras("v-avi", 460, 880, s=0.85)}</g>')
E.append(escena("viraje", "v", {"inc": "inclinado-0.2", "ses": "sesenta-0.2", "sen": "sentirás-0.2"},
    [(vir, None)],
    [("0.1", "amber", "SIN PERDER ALTURA", "Viraje<br />a 60°"), ("T.sen", "magenta", "SENTIRÁS QUE…", "Pesas<br />el doble")],
    extra='    <div id="v-g"><span id="v-n">1.0</span> G</div>',
    css="#v-g { position: absolute; left: 140px; top: 1030px; width: 190px; text-align: center; padding: 4px 0; background: var(--ground); border: 5px solid var(--amber); font-family: var(--font-mono); font-weight: 700; font-size: 56px; color: var(--ink); white-space: nowrap; }",
    js=['tl.fromTo("#v-av", { rotation: 0, svgOrigin: "460 880" }, { rotation: 60, svgOrigin: "460 880", duration: 1.7, ease: "power2.inOut" }, T.inc);',
        'const vs = { b: 0 }; tl.to(vs, { b: 60, duration: 1.7, ease: "power2.inOut", onUpdate: () => { document.querySelector("#v-n").textContent = (1 / Math.cos(vs.b * Math.PI / 180)).toFixed(1); } }, T.inc);',
        'tl.to("#v-g", { scale: 1.25, duration: 0.3, yoyo: true, repeat: 3 }, T.sen);', 'tl.to("#v-mun", { x: -160, duration: 5.8, ease: "none" }, 0);']))

# 4) Hielo en el ala: la sustentación se encoge
nieve = "".join(f'<circle class="ni" cx="{rnd.randint(0, 1080)}" cy="{rnd.randint(-900, 1900)}" r="{rnd.choice([5, 7, 10])}" fill="#fff" opacity="0.85" />' for _ in range(110))
hielo = svg(grad("i-g", "#0b3fa8", "#9fe8ff") + flujo("if", 700, 1500, 1010, "#e8fbff", 80, 90)
            + f'<g id="i-fl">{flecha("i-fle", 400, 930, 400, 690, "#3ddc84")}</g>'
            + f'<path d="{ALA}" transform="translate(140 1015)" fill="#33475b" stroke="#fff" stroke-width="5" />'
            + '<g id="i-hi"><path d="M140 1060 C70 1050 60 1000 80 985 C62 960 100 925 130 938 C150 890 210 880 250 890 C330 868 420 880 470 900 C420 905 330 905 270 915 C200 925 165 960 158 1010 C158 1040 170 1055 190 1062 Z" fill="#e8fbff" stroke="#7fd6ff" stroke-width="5" /></g>' + f'<g id="i-ni">{nieve}</g>')
E.append(escena("hielo", "i", {"hie": "hielo-0.4", "rob": "robarle-0.2"},
    [(hielo, None)],
    [("0.1", "cyan", "HIELO EN EL ALA", "Una capa<br />delgada"), ("T.rob", "red", "¡CUIDADO!", "Te roba<br />la fuerza")],
    js=['tl.fromTo(".if", { strokeDashoffset: 0 }, { strokeDashoffset: -1500, duration: 5, ease: "none" }, 0);', 'tl.to("#i-ni", { y: 900, x: -120, duration: 5, ease: "none" }, 0);',
        'tl.from("#i-hi", { opacity: 0, scale: 0.6, svgOrigin: "200 1000", duration: 1.0, ease: "power2.out" }, 0.4);',
        'tl.to("#i-fl", { scaleY: 0.35, svgOrigin: "400 930", duration: 0.8, ease: "power2.in" }, T.rob);']))

E.append(invitacion(EP, [("0.1", "coral", "CAPÍTULO 4", "¿Qué te<br />sostiene?"), ("T.fac", "coral", "CAPÍTULO 4", '<span style="font-size: 90px; line-height: 1.1; display: block; white-space: nowrap">Los factores<br />aerodinámicos</span>')],
                    {"fac": "factores-0.4"}, "factores+0.2", dur_v2=15.5))
montar(EP, E)
print("INTRO-cap4:", [i for i, _ in E])
