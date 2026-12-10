"""Introducción general del curso (tráiler vertical): clips a pantalla completa, sin portada de 10 s.
Ejecutar desde la raíz: python episodios/INTRO-general/build.py  (después sincronizar.py y subtitulos.py)"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, "tools")
from instrumentos import M, avion_atras, avion_lateral, indicador

EP = Path("episodios/INTRO-general")
BASE = Path("episodios/EP50-tipos-resistencia")
COL = {k: f"var(--{k})" for k in ("cyan", "magenta", "green", "amber", "red", "violet", "coral")}
CX, CY = 505, 860


def svg(c):
    return f'<svg viewBox="0 0 1080 1920" width="1080" height="1920">{c}</svg>'


def grad(i, a, b):
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}" /><stop offset="1" stop-color="{b}" />'
            f'</linearGradient></defs><rect width="1080" height="1920" fill="url(#{i})" />')


def t(x, y, s, col="var(--ink)", size=40, anchor="middle", extra=""):
    return f'<text {extra} x="{x}" y="{y}" text-anchor="{anchor}" {M} font-size="{size}" fill="{col}">{s}</text>'


def video(i, f, dur):
    return f'<video id="{i}" class="clip v" src="assets/clips/{f}" muted playsinline data-start="0" data-duration="{dur}" data-track-index="0"></video>'


def flecha(i, x1, y1, x2, y2, col):
    dx, dy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1)
    return (f'<g id="{i}"><line x1="{x1}" y1="{y1}" x2="{x2 - 30 * dx}" y2="{y2 - 30 * dy}" stroke="{col}" stroke-width="20" />'
            f'<path d="M{x2} {y2} L{x2 - 46 * dx + 30 * dy} {y2 - 46 * dy + 30 * dx} L{x2 - 46 * dx - 30 * dy} {y2 - 46 * dy - 30 * dx} Z" fill="{col}" /></g>')


def escena(id_, p, anclas, capas, beats, extra="", css="", js=()):
    """capas: [(html, t|None)] a pantalla completa, None = visible desde el inicio.
    beats: [(t|None, color, etiqueta, título)]: None = visible desde el fotograma 0."""
    out, code = [], []
    for i, (h, ti) in enumerate(capas):
        cid = f"{p}-l{i}"
        out.append(f'    <div id="{cid}" class="capa" data-layout-ignore data-layout-allow-overflow><div id="{cid}-in" class="capa">{h}</div></div>')
        if ti is None:
            code.append(f'tl.fromTo("#{cid}-in", {{ scale: 1.12 }}, {{ scale: 1, duration: 1.2, ease: "power3.out" }}, 0);')
        else:
            code.append(f'tl.fromTo("#{cid}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {ti});')
            code.append(f'tl.fromTo("#{cid}-in", {{ scale: 1.25 }}, {{ scale: 1, duration: 0.9, ease: "power3.out", immediateRender: false }}, {ti});')
    out.append('    <div class="velo" data-layout-ignore></div>')
    for i, (ti, col, et, tit) in enumerate(beats):
        bid = f"{p}-b{i}"
        out.append(f'    <div id="{bid}" class="beat"><div class="et" style="background: {COL[col]}">{et}</div><div class="tit">{tit}</div></div>')
        if ti is not None:
            code.append(f'tl.fromTo("#{bid}", {{ opacity: 0, x: -60 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, {ti});')
        if i + 1 < len(beats):
            code.append(f'tl.to("#{bid}", {{ opacity: 0, x: 60, duration: 0.2, ease: "power2.in" }}, {beats[i + 1][0]}-0.22);')
    code += js
    html = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; background: var(--ground); }}
    .capa {{ position: absolute; inset: 0; overflow: hidden; }}
    .v {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}
    .velo {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(5,8,11,0.2) 0, rgba(5,8,11,0.5) 300px, rgba(5,8,11,0.45) 600px, rgba(5,8,11,0) 800px, rgba(5,8,11,0) 1920px); }}
    .beat {{ position: absolute; left: 140px; top: 385px; width: 730px; }}
    .et {{ display: inline-block; padding: 2px 16px; font-family: var(--font-mono); font-weight: 700; font-size: 32px; color: var(--ground); }}
    .tit {{ margin-top: 12px; font-family: var(--font-display); font-weight: 700; font-size: 104px; line-height: 1.04; text-transform: uppercase; color: var(--ink); text-shadow: 0 6px 24px rgba(5,8,11,0.9); }}
    {css}
  </style>
  <div id="root" data-composition-id="{id_}" data-width="1080" data-height="1920">
{chr(10).join(out)}
{extra}
  </div>
  <script>
    const ANCLAS = {json.dumps(anclas, ensure_ascii=False)};
    const T = {{}};
    const tl = gsap.timeline({{ paused: true }});
    {(chr(10) + '    ').join(code)}
    window.__timelines["{id_}"] = tl;
  </script>
</template>
"""
    return id_, html


E = []
# 0) Portada: el fotograma 0 es la miniatura de la cuadrícula
E.append(escena("portada", "o", {"saber": "saber-0.15"},
    [(video("o-v", "nube.mp4", 6.8), None)],
    [(None, "amber", "CURSO EN ESPAÑOL", '<span class="gr">Vuelo por<br />instrumentos</span>'),
     ("T.saber", "amber", "Y AUN ASÍ…", "¿Dónde<br />estás?")],
    css=".gr { font-size: 116px; line-height: 1.04; color: var(--amber); } #o-logo { position: absolute; left: 140px; top: 730px; width: 190px; height: 190px; clip-path: circle(48.5% at 50% 50%); } #o-basico { position: absolute; left: 140px; top: 960px; padding: 4px 26px 8px; background: var(--amber); font-family: var(--font-display); font-weight: 700; font-size: 76px; line-height: 1.15; color: var(--ground); }",
    extra='    <div id="o-basico">CURSO BÁSICO</div>\n    <img id="o-logo" src="assets/brand/logo.jpg" alt="FlyWithMe" />',
    js=['tl.to(["#o-basico", "#o-logo"], { opacity: 0, duration: 0.2 }, T.saber-0.22);']))

# 1) Promesa
E.append(escena("promesa", "m", {"paso": "paso-0.15", "min": "videos-0.15"},
    [(video("m-v", "cabina.mp4", 8.72), None)],
    [("0.15", "cyan", "ESO ES", "Volar por<br />instrumentos"), ("T.paso", "green", "DESDE CERO", "Paso<br />a paso"),
      ("T.min", "coral", "A TU RITMO", "Pocos<br />minutos")]))

# 2) Espacio aéreo, cartas, ATC
aire = svg(grad("e-cielo", "#0b2f63", "#5db4f0")
    + '<g id="e-a"><rect x="0" y="0" width="1080" height="640" fill="#8b5cf6" opacity="0.45" /><line x1="0" y1="640" x2="1080" y2="640" stroke="#8b5cf6" stroke-width="10" /></g>' + t(190, 720, "CLASE A", size=36, extra='id="e-at"')
    + '<g id="e-b" stroke="#ffffff" stroke-width="4"><rect x="110" y="750" width="400" height="90" fill="#3b82f6" /><rect x="170" y="840" width="280" height="90" fill="#1e6fd9" /><rect x="230" y="930" width="160" height="110" fill="#0b4fb0" /></g>' + t(310, 1005, "B", size=72, extra='id="e-bt"')
    + '<g id="e-c" stroke="#ffffff" stroke-width="4"><rect x="560" y="860" width="260" height="80" fill="#d946ef" /><rect x="620" y="940" width="140" height="100" fill="#a21caf" /></g>' + t(690, 1015, "C", size=72, extra='id="e-ct"')
    + '<path d="M0 1040 L1080 1040 L1080 1920 L0 1920 Z" fill="#2e8b45" /><path d="M0 1100 Q300 1040 560 1110 T1080 1080 L1080 1920 L0 1920 Z" fill="#8a5a2b" />')
carta = '<div class="capa" style="background: #fff"><img id="e-img" src="assets/img/carta.jpg" width="1500" height="2299" style="position: absolute; left: -210px; top: 0" /><div id="e-os"></div></div>'
radar = svg(grad("e-rad", "#03140c", "#062a1a") + "".join(f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="none" stroke="#3ddc84" stroke-width="4" opacity="0.55" />' for r in (130, 270, 410, 560, 720))
    + f'<line x1="{CX}" y1="0" x2="{CX}" y2="1920" stroke="#3ddc84" opacity="0.3" stroke-width="3" /><line x1="0" y1="{CY}" x2="1080" y2="{CY}" stroke="#3ddc84" opacity="0.3" stroke-width="3" />'
    + f'<g id="e-barrido"><path d="M{CX} {CY} L{CX} {CY - 1100} A1100 1100 0 0 0 {CX - 550} {CY - 952.6:.0f} Z" fill="#3ddc84" opacity="0.35" /><line x1="{CX}" y1="{CY}" x2="{CX}" y2="{CY - 1100}" stroke="#3ddc84" stroke-width="8" /></g>'
    + "".join(f'<g><circle cx="{x}" cy="{y}" r="16" fill="{c}" /><line x1="{x}" y1="{y}" x2="{x + 36}" y2="{y - 36}" stroke="{c}" stroke-width="4" />{t(x + 44, y - 36, n, c, 32, "start")}</g>'
              for x, y, n, c in ((330, 760, "N123", "#ffb020"), (620, 720, "N456", "#22d3ee"), (520, 980, "N789", "#ff3df0"))))
E.append(escena("espacio", "e", {"cartas": "leer-0.1", "control": "control-0.25"},
    [(aire, None), (carta, "T.cartas"), (radar, "T.control")],
    [("0.1", "cyan", "CAPÍTULO 1", "El espacio<br />aéreo"), ("T.cartas", "magenta", "CAPÍTULO 1", "Lee sus<br />cartas"),
     ("T.control", "green", "CAPÍTULO 2", "Habla con<br />el control")],
    extra='    <div id="e-fte">KORL · ILS or LOC RWY 7 · ejemplo</div>',
    css="#e-os { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(5,8,11,0.9) 0, rgba(5,8,11,0.85) 620px, rgba(5,8,11,0) 800px); } #e-fte { position: absolute; left: 140px; top: 1050px; padding: 4px 14px; background: rgba(5,8,11,0.9); font-family: var(--font-mono); font-size: 28px; color: var(--ink); opacity: 0; }",
    js=['tl.from(["#e-b", "#e-bt"], { y: 500, opacity: 0, duration: 0.6, ease: "back.out(1.4)" }, 0.6);', 'tl.from(["#e-c", "#e-ct"], { y: 500, opacity: 0, duration: 0.6, ease: "back.out(1.4)" }, 1.0);',
        'tl.from(["#e-a", "#e-at"], { y: -700, duration: 0.6, ease: "power3.out" }, 0.3);',
        'tl.fromTo("#e-img", { y: 0 }, { y: -200, duration: 3, ease: "power1.inOut" }, T.cartas);',
        'tl.to("#e-fte", { opacity: 1, duration: 0.2 }, T.cartas+0.1);', 'tl.to("#e-fte", { opacity: 0, duration: 0.2 }, T.control-0.2);',
        f'tl.fromTo("#e-barrido", {{ rotation: 0 }}, {{ rotation: 540, svgOrigin: "{CX} {CY}", duration: 5, ease: "none" }}, T.control);']))

# 3) Cuerpo y fuerzas
hor = svg(grad("u-g", "#3b0764", "#0b1a2a") + indicador("u", CX, CY, 175))
fue = svg(grad("u-c", "#0b2f63", "#5db4f0") + avion_lateral("u-av", CX, 850, s=2.2)
    + flecha("u-L", CX + 20, 830, CX + 20, 650, COL["green"]) + flecha("u-W", CX - 20, 880, CX - 20, 1060, COL["red"])
    + flecha("u-T", 780, 850, 930, 850, COL["cyan"]) + flecha("u-D", 215, 850, 70, 850, COL["amber"]))
E.append(escena("cuerpo", "u", {"eng": "engañarte-0.2", "fue": "fuerzas-0.5"},
    [(hor, None), (fue, "T.fue")],
    [("0.1", "magenta", "CAPÍTULO 3", "Tu cuerpo<br />te engaña"), ("T.fue", "amber", "CAPÍTULO 4", "Las cuatro<br />fuerzas")],
    extra='    <div id="u-no">TÚ SIENTES: NIVELADO</div>',
    css="#u-no { position: absolute; left: 140px; top: 1046px; padding: 2px 16px; background: var(--magenta); font-family: var(--font-mono); font-weight: 700; font-size: 36px; color: var(--ground); opacity: 0; }",
    js=[f'tl.to("#u-hz", {{ rotation: 35, svgOrigin: "{CX} {CY}", duration: 2.4, ease: "power1.inOut" }}, 0.4);',
        f'tl.to("#u-hz", {{ rotation: -20, svgOrigin: "{CX} {CY}", duration: 1.4, ease: "power1.inOut" }}, T.eng+0.6);',
        'tl.to("#u-no", { opacity: 1, duration: 0.25 }, T.eng);', 'tl.to("#u-no", { opacity: 0, duration: 0.2 }, T.fue-0.2);']
       + [f'tl.from("#{i}", {{ opacity: 0, scale: 0.2, svgOrigin: "{CX} 850", duration: 0.45, ease: "back.out(1.6)" }}, T.fue+{d});' for i, d in (("u-L", 0.3), ("u-W", 0.6), ("u-T", 0.9), ("u-D", 1.2))]))

# 4) Cabina
panel = '<div class="capa"><img id="q-img" src="assets/img/panel.jpg" width="2340" height="2345" style="position: absolute; left: -960px; top: -415px" /></div>'
act = svg(grad("q-g", "#0b2f63", "#134e6f") + indicador("q", CX, CY, 175))
avi = svg(grad("q-c", "#1e6fd9", "#ffb48a") + avion_atras("q-av", CX, 850, s=1.45))
E.append(escena("cabina", "q", {"ins": "cabina-0.15", "act": "actitud-0.25", "avi": "avión-0.3", "hel": "helicóptero-0.3"},
    [(video("q-v", "cabina.mp4", 7.32), None), (panel, "0.02"), (act, "T.act"), (avi, "T.avi")],
    [("T.ins", "green", "CAPÍTULO 5", "Los<br />instrumentos"), ("T.act", "cyan", "CAPÍTULOS 6 Y 7", "Actitud y<br />maniobras"),
     ("T.avi", "amber", "CAPÍTULOS 6, 7 Y 8", "Avión y<br />helicóptero")],
    js=['tl.fromTo("#q-img", { scale: 1 }, { scale: 1.12, duration: 4, ease: "none" }, 0);',
        f'tl.fromTo("#q-hz", {{ y: 0, rotation: 0 }}, {{ y: 50, rotation: -22, svgOrigin: "{CX} {CY}", duration: 1.4, ease: "power1.inOut" }}, T.act);',
        f'tl.fromTo("#q-av", {{ rotation: 0 }}, {{ rotation: -22, svgOrigin: "{CX} 850", duration: 0.9, ease: "power1.inOut" }}, T.avi);',
        # el helicóptero es el video real de la cabina: se apagan las capas de encima
        'tl.to(["#q-l1", "#q-l2", "#q-l3"], { opacity: 0, duration: 0.25 }, T.hel);']))

# 5) Invitación (sin subtítulos: el texto ya está en pantalla)
d = json.loads((EP / "assets/audio/narracion.tiempos.json").read_text(encoding="utf-8"))
total = round(d["duracion"] + 1.5, 2)
ini = next(e["inicio"] for e in d["escenas"] if e["id"] == "invitacion")
tsig = next(w["inicio"] for w in d["palabras"] if w["escena"] == "invitacion" and w["texto"].lower().startswith("síguenos")) - ini - 0.15
v2 = f'<video id="z-v2" class="clip v" src="assets/clips/cabina-lenta.mp4" muted playsinline data-start="{tsig:.2f}" data-duration="{min(11.6, total - ini - tsig):.2f}" data-track-index="1"></video>'
E.append(escena("invitacion", "z", {"ofi": "manual-0.15", "esp": "español-0.3", "ent": "entusiastas-0.2", "sim": "simuladores-0.4", "est": "estudiantes-0.2", "pil": "pilotos-0.2", "tri": "tripulaciones-0.2", "per": "personal-0.2", "esc": "escuelas-0.2", "sig": "síguenos-0.15", "red": "distintas-0.1", "like": "dale-0.15", "com": "comparte-0.15"},
    [(video("z-v", "nube-lenta.mp4", round(tsig + 0.4, 2)), None), (v2, "T.sig")],
    [("0.1", "cyan", "EL CURSO COMPLETO", '<span class="n8">8</span> capítulos'), ("T.esp", "green", "MANUAL DE LA FAA", "En<br />español"),
     ("T.ent", "amber", "DISEÑADO PARA", '<span id="z-ent"><span style="color: var(--amber)">Entusiastas</span><br />de la aviación</span>'),
     ("T.sig", "amber", "EN NUESTRAS REDES SOCIALES", '<span style="color: var(--amber)">Síguenos</span>'),
     ("T.like", "magenta", "¿TE GUSTA NUESTRO CONTENIDO?", 'Dale like<br /><span id="z-com">y comparte</span>')],
    extra="""    <div id="z-fin"><img src="assets/brand/logo.jpg" alt="FlyWithMe" /><div>flyhnd / FlyWithMe<br /><span>@flyhnd</span></div></div>
    <div id="z-ico"><svg id="z-cor" viewBox="0 0 100 100" width="96" height="96"><path d="M50 88 C10 58 6 40 8 30 C12 10 38 8 50 28 C62 8 88 10 92 30 C94 40 90 58 50 88 Z" fill="var(--red)" /></svg>
      <svg id="z-sha" viewBox="0 0 100 100" width="96" height="96"><path d="M56 14 L94 48 L56 82 L56 62 C32 60 18 68 6 88 C8 58 24 36 56 34 Z" fill="var(--cyan)" /></svg></div>
    <div id="z-red"><b>TikTok</b><b>YouTube</b><b>Instagram</b><b>Facebook</b></div>
    <div id="z-pub"><b id="z-sim" style="background: var(--cyan)">Simuladores</b><b id="z-est" style="background: var(--green)">Estudiantes</b><b id="z-pil" style="background: var(--magenta)">Pilotos</b><b id="z-tri" style="background: var(--amber)">Tripulaciones</b><b id="z-per" style="background: var(--class-d)">Personal aeronáutico</b><b id="z-esc" style="background: var(--coral)">Escuelas</b></div>
    <div id="z-cita">Información basada en el manual Instrument Flying Handbook <span style="white-space: nowrap">(FAA-H-8083-15B)</span> de la FAA USA.</div>""",
    css="#z-ent { font-size: 104px; line-height: 1.1; white-space: nowrap; } #z-pub { position: absolute; left: 140px; top: 735px; width: 640px; display: flex; flex-wrap: wrap; gap: 12px; } #z-pub b { padding: 4px 20px 8px; border-radius: 12px; font-family: var(--font-display); font-weight: 700; font-size: 46px; line-height: 1.2; text-transform: uppercase; color: var(--ground); } .n8 { color: var(--cyan); } #z-com { color: var(--cyan); } #z-ico svg { position: absolute; } #z-cor { left: 595px; top: 442px; } #z-sha { left: 704px; top: 566px; } #z-fin { position: absolute; left: 140px; top: 730px; width: 450px; display: flex; align-items: center; gap: 18px; opacity: 0; } #z-fin img { width: 160px; height: 160px; clip-path: circle(48.5% at 50% 50%); } #z-fin div { font-family: var(--font-display); font-weight: 700; font-size: 38px; line-height: 1.25; white-space: nowrap; color: var(--ink); text-shadow: 0 4px 16px rgba(5,8,11,0.95); } #z-fin span { color: var(--cyan); } #z-red { position: absolute; left: 140px; top: 920px; width: 640px; display: flex; flex-wrap: wrap; gap: 10px; } #z-red b { padding: 4px 14px; background: rgba(5,8,11,0.85); border: 3px solid var(--amber); border-radius: 10px; font-family: var(--font-mono); font-size: 28px; color: var(--ink); } #z-cita { position: absolute; left: 140px; top: 1060px; width: 640px; padding: 12px 18px; background: rgba(5,8,11,0.9); border-left: 6px solid var(--amber); font-family: var(--font-body); font-size: 30px; line-height: 1.3; color: var(--ink); opacity: 0; }",
    js=[f'tl.from("#z-{k}", {{ opacity: 0, scale: 0.4, duration: 0.35, ease: "back.out(1.8)" }}, T.{k});' for k in ("sim", "est", "pil", "tri", "per", "esc")] + ['tl.to("#z-pub", { opacity: 0, duration: 0.25 }, T.sig-0.1);', 'tl.to("#z-cita", { opacity: 1, duration: 0.3 }, T.ofi);', 'tl.fromTo("#z-fin", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.5, ease: "back.out(1.4)" }, T.sig+0.3);',
        'tl.from("#z-red b", { opacity: 0, y: 30, duration: 0.35, stagger: 0.3, ease: "back.out(1.6)" }, T.red);',
        'tl.from("#z-com", { opacity: 0, duration: 0.3 }, T.com);',
        'tl.from("#z-cor", { opacity: 0, scale: 0, transformOrigin: "50% 50%", duration: 0.45, ease: "back.out(2)" }, T.like+0.1);',
        'tl.from("#z-sha", { opacity: 0, scale: 0, transformOrigin: "50% 50%", duration: 0.45, ease: "back.out(2)" }, T.com);',
        'tl.to("#z-cor", { scale: 1.2, transformOrigin: "50% 50%", duration: 0.3, yoyo: true, repeat: 3 }, T.com+0.5);']))

comp = EP / "compositions"
for id_, h in E:
    (comp / f"{id_}.html").write_text(h, encoding="utf-8")
(comp / "marco.html").write_text("""<template>
  <style>
    #root { position: absolute; inset: 0; pointer-events: none; }
    #mc-logo { position: absolute; left: 140px; top: 299px; width: 48px; height: 48px; clip-path: circle(48.5% at 50% 50%); }
    #mc-serie { position: absolute; left: 200px; top: 306px; font-family: var(--font-mono); font-weight: 700; font-size: 28px; color: var(--ink); text-shadow: 0 2px 10px rgba(5,8,11,0.9); }
    #mc-track { position: absolute; left: 120px; top: 1262px; width: 768px; height: 6px; background: rgba(5,8,11,0.6); }
    #mc-prog { width: 768px; height: 6px; background: var(--amber); transform-origin: 0 50%; }
  </style>
  <div id="root" data-composition-id="marco" data-width="1080" data-height="1920">
    <img id="mc-logo" src="assets/brand/logo.jpg" alt="flyhnd / FlyWithMe" /><div id="mc-serie">FlyWithMe · @flyhnd</div>
    <div id="mc-track" data-layout-ignore><div id="mc-prog"></div></div>
  </div>
  <script>
    const TOTAL = 1;
    const tl = gsap.timeline({ paused: true });
    tl.fromTo("#mc-prog", { scaleX: 0 }, { scaleX: 1, duration: TOTAL, ease: "none" }, 0);
    window.__timelines["marco"] = tl;
  </script>
</template>
""", encoding="utf-8")

# index.html a partir de la base de la serie: sin portada, con música y golpes en cada cambio de escena
s = (BASE / "index.html").read_text(encoding="utf-8")
a, b = s.index("      <!-- Portada de la serie"), s.index("      <!-- Marco HUD")
host = "".join(f'      <div id="{i}" class="escena" data-composition-id="{i}" data-composition-src="compositions/{i}.html"\n'
               f'        data-start="0" data-duration="1" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920"></div>\n' for i, _ in E)
s = s[:a] + host + "\n" + s[b:]
d = json.loads((EP / "assets/audio/narracion.tiempos.json").read_text(encoding="utf-8"))
total = round(d["duracion"] + 1.5, 2)
extra = f'\n      <audio id="musica" class="clip" src="assets/audio/musica.m4a" data-start="0" data-duration="{total}" data-track-index="4" data-volume="0.24"></audio>\n'
extra += '      <audio id="fx-ini" class="clip" src="assets/sfx/impact-bass-1.mp3" data-start="0" data-duration="2.1" data-track-index="5" data-volume="0.3"></audio>\n'
for n, e in enumerate(d["escenas"][1:], 1):
    extra += f'      <audio id="fx-{n}" class="clip" src="assets/sfx/whoosh.mp3" data-start="{max(0, e["inicio"] - 0.25):.2f}" data-duration="0.57" data-track-index="5" data-volume="0.35"></audio>\n'
k = s.index("</audio>") + len("</audio>")
s = s[:k] + extra + s[k:].lstrip("\n")
(EP / "index.html").write_text(s, encoding="utf-8")
print("INTRO-general:", [i for i, _ in E])
