"""Tráilers verticales de introducción (general y por capítulo): escenas a pantalla completa, cierre y montaje.
Modelo aprobado por el usuario el 2026-12-10 (episodios/INTRO-general). Uso: ver episodios/INTRO-cap1/build.py.
Los clips nube.mp4 y cabina-lenta.mp4 deben estar en assets/clips/ del proyecto."""
import json
from pathlib import Path

from instrumentos import M

BASE = Path("episodios/EP50-tipos-resistencia")   # plantilla de index.html
COL = {k: f"var(--{k})" for k in ("cyan", "magenta", "green", "amber", "red", "violet", "coral", "class-e", "class-d")}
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



def portada(num, titulo, color, fondo, anclas, js=()):
    """Fotograma 0 = miniatura: CAPÍTULO N gigante + título del capítulo sobre un fondo propio."""
    return escena("portada", "o", anclas, [(fondo, None)],
        [(None, color, "CURSO IFR EN ESPAÑOL", f'<span id="o-cap">Capítulo <span id="o-num">{num}</span></span>')],
        extra=f'    <div id="o-tit">{titulo}</div>',
        css="#o-cap { font-size: 120px; line-height: 1; color: var(--ink); white-space: nowrap; } #o-num { font-size: 300px; line-height: 0.9; color: var(--%s); } "
            "#o-tit { position: absolute; left: 140px; top: 790px; width: 640px; padding: 14px 24px 20px; background: var(--%s); font-family: var(--font-display); font-weight: 700; font-size: 76px; line-height: 1.1; text-transform: uppercase; color: var(--ground); }" % (color, color),
        js=list(js))


def invitacion(EP, beats, anclas, anclas_cita, dur_v2=11.6):
    """Cierre: beats propios + síguenos en redes + dale like y comparte + cita FAA. El guion debe decir
    'Síguenos en nuestras distintas redes sociales … dale laik y comparte'."""
    d = json.loads((EP / "assets/audio/narracion.tiempos.json").read_text(encoding="utf-8"))
    total = round(d["duracion"] + 1.5, 2)
    ini = next(e["inicio"] for e in d["escenas"] if e["id"] == "invitacion")
    tsig = next(w["inicio"] for w in d["palabras"] if w["escena"] == "invitacion" and w["texto"].lower().startswith("síguenos")) - ini - 0.15
    v2 = f'<video id="z-v2" class="clip v" src="assets/clips/cabina-lenta.mp4" muted playsinline data-start="{tsig:.2f}" data-duration="{min(dur_v2, total - ini - tsig):.2f}" data-track-index="1"></video>'
    return escena("invitacion", "z", {"ofi": anclas_cita, **anclas, "sig": "síguenos-0.15", "red": "distintas-0.1", "like": "dale-0.15", "com": "comparte-0.15"},
        [(video("z-v", "nube.mp4", 8.93), None), (v2, "T.sig")],
        beats + [
         ("T.sig", "amber", "EN NUESTRAS REDES SOCIALES", '<span style="color: var(--amber)">Síguenos</span>'),
         ("T.like", "magenta", "¿TE GUSTA NUESTRO CONTENIDO?", 'Dale like<br /><span id="z-com">y comparte</span>')],
        extra="""    <div id="z-fin"><img src="assets/brand/logo.jpg" alt="FlyWithMe" /><div>flyhnd / FlyWithMe<br /><span>@flyhnd</span></div></div>
        <div id="z-ico"><svg id="z-cor" viewBox="0 0 100 100" width="96" height="96"><path d="M50 88 C10 58 6 40 8 30 C12 10 38 8 50 28 C62 8 88 10 92 30 C94 40 90 58 50 88 Z" fill="var(--red)" /></svg>
          <svg id="z-sha" viewBox="0 0 100 100" width="96" height="96"><path d="M56 14 L94 48 L56 82 L56 62 C32 60 18 68 6 88 C8 58 24 36 56 34 Z" fill="var(--cyan)" /></svg></div>
        <div id="z-red"><b>TikTok</b><b>YouTube</b><b>Instagram</b><b>Facebook</b></div>
        <div id="z-cita">Información basada en el manual Instrument Flying Handbook <span style="white-space: nowrap">(FAA-H-8083-15B)</span> de la FAA USA.</div>""",
        css=".n8 { color: var(--cyan); } #z-com { color: var(--cyan); } #z-ico svg { position: absolute; } #z-cor { left: 595px; top: 442px; } #z-sha { left: 704px; top: 566px; } #z-fin { position: absolute; left: 140px; top: 730px; width: 450px; display: flex; align-items: center; gap: 18px; opacity: 0; } #z-fin img { width: 160px; height: 160px; clip-path: circle(48.5% at 50% 50%); } #z-fin div { font-family: var(--font-display); font-weight: 700; font-size: 38px; line-height: 1.25; white-space: nowrap; color: var(--ink); text-shadow: 0 4px 16px rgba(5,8,11,0.95); } #z-fin span { color: var(--cyan); } #z-red { position: absolute; left: 140px; top: 920px; width: 640px; display: flex; flex-wrap: wrap; gap: 10px; } #z-red b { padding: 4px 14px; background: rgba(5,8,11,0.85); border: 3px solid var(--amber); border-radius: 10px; font-family: var(--font-mono); font-size: 28px; color: var(--ink); } #z-cita { position: absolute; left: 140px; top: 1060px; width: 640px; padding: 12px 18px; background: rgba(5,8,11,0.9); border-left: 6px solid var(--amber); font-family: var(--font-body); font-size: 30px; line-height: 1.3; color: var(--ink); opacity: 0; }",
        js=['tl.to("#z-cita", { opacity: 1, duration: 0.3 }, T.ofi);', 'tl.fromTo("#z-fin", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.5, ease: "back.out(1.4)" }, T.sig+0.3);',
            'tl.from("#z-red b", { opacity: 0, y: 30, duration: 0.35, stagger: 0.3, ease: "back.out(1.6)" }, T.red);',
            'tl.from("#z-com", { opacity: 0, duration: 0.3 }, T.com);',
            'tl.from("#z-cor", { opacity: 0, scale: 0, transformOrigin: "50% 50%", duration: 0.45, ease: "back.out(2)" }, T.like+0.1);',
            'tl.from("#z-sha", { opacity: 0, scale: 0, transformOrigin: "50% 50%", duration: 0.45, ease: "back.out(2)" }, T.com);',
            'tl.to("#z-cor", { scale: 1.2, transformOrigin: "50% 50%", duration: 0.3, yoyo: true, repeat: 3 }, T.com+0.5);'])


MARCO = """<template>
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
"""


def montar(EP, E):
    comp = EP / "compositions"
    for id_, h in E:
        (comp / f"{id_}.html").write_text(h, encoding="utf-8")
    (comp / "marco.html").write_text(MARCO, encoding="utf-8")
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
