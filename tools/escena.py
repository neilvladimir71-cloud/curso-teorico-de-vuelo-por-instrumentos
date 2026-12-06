"""Generador de escenas con la maqueta común de la serie (EP06+).

Uso (desde un script de episodio):
    import sys; sys.path.insert(0, "tools"); from escena import *
    escribir(ep, contenido("radioayudas", pfx="n", chip="...", tit="...", ...))

Maqueta: chip (top 392), título .k-tit (top 440, 72 px, ≈ 18 caracteres por línea),
paneles 640×340 en top 568 (.k-paper = papel de carta, .k-panel = oscuro), tarjetas .k-card en top 928.
Los tiempos son anclas de palabra: ANCLAS se resuelve a T con tools/sincronizar.py.

Pasos (steps): tuplas con expresiones de tiempo JS ("T.cop", "T.cop+0.3"):
    ("show", "#sel", t)            aparece (opacidad 0 -> 1); el selector debe estar en `ocultos`
    ("hide", "#sel", t)            desaparece
    ("pulse", "#sel", t, "x y")    latido de escala con svgOrigin
    ("move", "#sel", t, "{x: 300}", dur)  desplazamiento (from 0)
    ("raw", "código js")
"""

from pathlib import Path
import json
import shutil

CARD_COLORS = {
    "cyan": "var(--cyan)", "magenta": "var(--magenta)", "green": "var(--green)",
    "amber": "var(--amber)", "red": "var(--red)", "tan": "var(--chart-tan)",
    "blue": "var(--chart-blue)", "violet": "var(--violet)", "coral": "var(--coral)",
    "dim": "var(--ink-dim)",
}


def _paneles(pfx, paneles):
    html, css = [], []
    for i, p in enumerate(paneles):
        pid = f"{pfx}-p{i + 1}"
        clase = "k-paper" if p.get("kind", "paper") == "paper" else "k-panel"
        css.append(f"#{pid} {{ top: {p.get('top', 568)}px; height: {p.get('h', 340)}px; }}")
        html.append(
            f'      <div id="{pid}" class="{clase}">\n'
            f'        <svg viewBox="0 0 640 {p.get("h", 340)}" width="640" height="{p.get("h", 340)}">\n'
            f'{p["svg"].rstrip()}\n        </svg>\n      </div>'
        )
    return "\n".join(html), "\n    ".join(css)


def contenido(id_, pfx, chip, tit, anclas, paneles, tarjetas, ocultos=(), steps=(), panel_t=None):
    """Escena de contenido. paneles: [{"svg":..., "kind":"paper|panel", "t": "T.x"(entrada), "fin": "T.y"(salida)}].
    tarjetas: [(clave, color, html, t_expr)] — cada una sustituye a la anterior."""
    ph, pcss = _paneles(pfx, paneles)
    cards_html, cards_css, js = [], [], []
    for i, (k, col, body, _t) in enumerate(tarjetas):
        cid = f"{pfx}-c{i + 1}"
        c = CARD_COLORS.get(col, col)
        cards_css.append(f"#{cid} {{ top: 928px; border-color: {c}; }} #{cid} .k-k {{ color: {c}; }}")
        cards_html.append(f'      <div id="{cid}" class="k-card"><span class="k-k">{k}</span>{body}</div>')
    js.append(f'tl.fromTo("#{pfx}-chip", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power2.out" }}, 0);')
    js.append(f'tl.fromTo("#{pfx}-tit", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 0.1);')
    for i, p in enumerate(paneles):
        pid = f"#{pfx}-p{i + 1}"
        t = p.get("t", "0.3")
        js.append(f'tl.fromTo("{pid}", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, {t});')
        if p.get("fin"):
            js.append(f'tl.to("{pid}", {{ opacity: 0, duration: 0.3 }}, {p["fin"]});')
    if ocultos:
        js.append(f"tl.fromTo({json.dumps(list(ocultos))}, {{ opacity: 0 }}, {{ opacity: 0, duration: 0.01 }}, 0);")
    for i, (_k, _c, _b, t) in enumerate(tarjetas):
        cid = f"#{pfx}-c{i + 1}"
        if i > 0:
            js.append(f'tl.to("#{pfx}-c{i}", {{ opacity: 0, duration: 0.25 }}, {t} - 0.3);')
        js.append(f'tl.fromTo("{cid}", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power2.out" }}, {t});')
    for s in steps:
        kind = s[0]
        if kind == "show":
            js.append(f'tl.to("{s[1]}", {{ opacity: 1, duration: 0.35 }}, {s[2]});')
        elif kind == "hide":
            js.append(f'tl.to("{s[1]}", {{ opacity: 0, duration: 0.3 }}, {s[2]});')
        elif kind == "pulse":
            js.append(f'tl.fromTo("{s[1]}", {{ scale: 1 }}, {{ scale: 1.12, svgOrigin: "{s[3]}", duration: 0.25, yoyo: true, repeat: 1 }}, {s[2]});')
        elif kind == "move":
            dur = s[4] if len(s) > 4 else 1.2
            js.append(f'tl.fromTo("{s[1]}", {{ x: 0, y: 0 }}, {{ ...{s[3]}, duration: {dur}, ease: "power1.inOut" }}, {s[2]});')
        elif kind == "raw":
            js.append(s[1])
    js.append(f'tl.to("#{pfx}-wrap", {{ opacity: 0, duration: 0.3, ease: "power2.in" }}, T.fin);')
    css = "\n    ".join([pcss] + cards_css)
    return id_, f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    #{pfx}-wrap {{ position: absolute; inset: 0; }}
    {css}
  </style>

  <div id="root" data-composition-id="{id_}" data-width="1080" data-height="1920">
    <div id="{pfx}-wrap">
      <div id="{pfx}-chip" class="k-chip">{chip}</div>
      <div id="{pfx}-tit" class="k-tit">{tit}</div>
{ph}
{chr(10).join(cards_html)}
    </div>
  </div>

  <script>
    const ANCLAS = {json.dumps(anclas, ensure_ascii=False)};
    const T = {{}};
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join('    ' + l for l in js).lstrip()}
    window.__timelines["{id_}"] = tl;
  </script>
</template>
"""


def gancho(ep_num, titulo, sub, svg, fuente, anclas, steps=(), cap=1):
    """Portada/gancho: fotograma 0 con título y diagrama ya visibles (miniatura)."""
    js = []
    for s in steps:
        if s[0] == "pulse":
            js.append(f'tl.fromTo("{s[1]}", {{ scale: 1 }}, {{ scale: 1.15, svgOrigin: "{s[3]}", duration: 0.25, yoyo: true, repeat: 1 }}, {s[2]});')
        elif s[0] == "raw":
            js.append(s[1])
    js.append('tl.fromTo("#g-chip", { scale: 1 }, { scale: 1.08, duration: 0.2, yoyo: true, repeat: 1, transformOrigin: "0% 50%" }, T.ep);')
    js.append('tl.fromTo("#g-sub", { color: "#22d3ee" }, { color: "#ffb020", duration: 0.3 }, T.sub);')
    js.append('tl.to("#g-wrap", { opacity: 0, duration: 0.3, ease: "power2.in" }, T.fin);')
    return "gancho", f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    #g-wrap {{ position: absolute; inset: 0; }}
    #g-chip {{ position: absolute; left: 140px; top: 392px; padding: 2px 14px; border: 3px solid var(--amber); font-family: var(--font-mono); font-size: 30px; font-weight: 700; color: var(--amber); }}
    #g-tit {{ position: absolute; left: 140px; top: 446px; width: 640px; font-family: var(--font-display); font-weight: 700; font-size: 76px; line-height: 1; text-transform: uppercase; color: var(--ink); }}
    #g-sub {{ position: absolute; left: 140px; top: 612px; width: 640px; font-family: var(--font-display); font-weight: 700; font-size: 44px; line-height: 1; text-transform: uppercase; color: var(--cyan); }}
    #g-carta {{ top: 680px; height: 340px; }}
    #g-fuente {{ position: absolute; left: 140px; top: 1040px; width: 640px; font-family: var(--font-mono); font-size: 28px; line-height: 1.3; color: var(--ink-dim); }}
  </style>

  <div id="root" data-composition-id="gancho" data-width="1080" data-height="1920">
    <div id="g-wrap">
      <div id="g-chip">CAP. {cap} · EP {ep_num}</div>
      <div id="g-tit">{titulo}</div>
      <div id="g-sub">{sub}</div>
      <div id="g-carta" class="k-paper">
        <svg viewBox="0 0 640 340" width="640" height="340">
{svg.rstrip()}
        </svg>
      </div>
      <div id="g-fuente">{fuente}</div>
    </div>
  </div>

  <script>
    const ANCLAS = {json.dumps(anclas, ensure_ascii=False)};
    const T = {{}};
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join('    ' + l for l in js).lstrip()}
    window.__timelines["gancho"] = tl;
  </script>
</template>
"""


def cierre(ep_next, titulo_next, svg, anclas_tit):
    """Cita de fuente única + próximo episodio (2 líneas máx. a 44 px) + avance SVG 640×140."""
    return "cierre", f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    #c-wrap {{ position: absolute; inset: 0; }}
    #c-chip {{ position: absolute; left: 140px; top: 392px; padding: 2px 12px; background: var(--amber); font-family: var(--font-mono); font-size: 28px; font-weight: 700; color: var(--ground); }}
    #c-nota {{ position: absolute; left: 140px; top: 446px; width: 640px; padding: 16px 20px; border: 3px solid var(--amber); border-radius: 10px; background: rgba(255, 176, 32, 0.08); font-family: var(--font-body); font-size: 32px; line-height: 1.3; color: var(--ink); }}
    #c-nota b {{ font-weight: 700; color: var(--amber); }}
    #c-prox {{ position: absolute; left: 140px; top: 676px; padding: 2px 12px; border: 3px solid var(--cyan); font-family: var(--font-mono); font-size: 30px; font-weight: 700; color: var(--cyan); }}
    #c-tit {{ position: absolute; left: 140px; top: 734px; width: 640px; font-family: var(--font-display); font-weight: 700; font-size: 44px; line-height: 1.05; text-transform: uppercase; color: var(--ink); }}
    #c-perfil {{ position: absolute; left: 140px; top: 850px; width: 640px; height: 140px; }}
  </style>

  <div id="root" data-composition-id="cierre" data-width="1080" data-height="1920">
    <div id="c-wrap">
      <div id="c-chip">FUENTE</div>
      <div id="c-nota">Información basada en el manual <b id="c-faa">Instrument Flying Handbook <span style="white-space: nowrap">(FAA-H-8083-15B)</span></b> de la FAA USA.</div>
      <div id="c-prox">PRÓXIMO · EP {ep_next}</div>
      <div id="c-tit">{titulo_next}</div>
      <svg id="c-perfil" viewBox="0 0 640 140">
{svg.rstrip()}
      </svg>
    </div>
  </div>

  <script>
    const ANCLAS = {{"faa": "handbook-0.4", "prox": "próximo-0.1", "tit": "{anclas_tit}", "perfil": "próximo+0.4"}};
    const T = {{}};
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#c-chip", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power2.out" }}, 0);
    tl.fromTo("#c-nota", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, 0);
    tl.fromTo("#c-faa", {{ color: "#e9f1f5" }}, {{ color: "#ffb020", duration: 0.25 }}, T.faa);
    tl.fromTo("#c-prox", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power2.out" }}, T.prox);
    tl.fromTo("#c-tit", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, T.tit);
    tl.fromTo("#c-perfil", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power2.out" }}, T.perfil);
    tl.to("#c-wrap", {{ opacity: 0, duration: 0.3, ease: "power2.in" }}, T.fin);
    window.__timelines["cierre"] = tl;
  </script>
</template>
"""


def montar(ep_dir, ep_num, serie, escenas, plantilla="episodios/EP11-radioayudas-intersecciones", intro=True):
    """Prepara index.html (hosts de escena), marco y cta a partir del episodio plantilla, y escribe las escenas.
    intro=True (regla desde EP16) añade la portada de la serie con tools/intro.py."""
    ep, base = Path(ep_dir), Path(plantilla)
    comp = ep / "compositions"
    comp.mkdir(exist_ok=True)
    for f in comp.glob("*.html"):
        f.unlink()
    for f in ("marco.html", "cta.html"):
        shutil.copy(base / "compositions" / f, comp / f)
    m = (comp / "marco.html").read_text(encoding="utf-8")
    m = m.replace("CURSO IFR · RADIOAYUDAS", f"CURSO IFR · {serie}").replace(">EP 11<", f">EP {ep_num}<")
    (comp / "marco.html").write_text(m, encoding="utf-8")
    shutil.copy(base / "compositions" / "subtitulos.html", comp / "subtitulos.html")
    s = (base / "index.html").read_text(encoding="utf-8")
    a, b = s.index('      <div id="gancho"'), s.index("      <!-- Marco HUD")
    ids = [i for i, _ in escenas] + ["cta"]
    hosts = "".join(
        f'      <div id="{i}" class="escena" data-composition-id="{i}" data-composition-src="compositions/{i}.html"\n'
        f'        data-start="0" data-duration="1" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920"></div>\n'
        for i in ids
    )
    (ep / "index.html").write_text(s[:a] + hosts + "\n" + s[b:], encoding="utf-8")
    for id_, html in escenas:
        (comp / f"{id_}.html").write_text(html, encoding="utf-8")
    for f in ("portada.html",):
        if (comp / f).exists():
            (comp / f).unlink()
    if intro:
        import intro as _intro
        _intro.instalar(ep)
