"""Kit del canal FlyWithMe: genera index.html para cada pieza y la exporta como imagen con HyperFrames.

Uso (desde la raíz del repo de básicos):  python canal/kit/generar.py banner|facebook
Luego:  node <skills>/hyperframes/scripts/plugin-cli.mjs snapshot canal/kit --at 0.5 --no-end -o <salida>

Medidas:
- banner  : YouTube 2560×1440; todo el texto dentro del área segura central 1546×423 (x 507–2053, y 508–931).
- facebook: portada de Página 1702×630 (2× 851×315); texto en el centro ≈ 1120 px de ancho (el móvil recorta lados).
"""
import sys
from pathlib import Path

PIEZAS = {
    "banner": dict(w=2560, h=1440, safe=(507, 508, 1546, 423), logo=330, t1=150, t2=70, t3=40, t4=40, gap=48),
    "facebook": dict(w=1702, h=630, safe=(241, 70, 1220, 490), logo=270, t1=116, t2=48, t3=29, t4=30, gap=40),
}

p = PIEZAS[sys.argv[1]]
sx, sy, sw, sh = p["safe"]
html = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={p['w']}, height={p['h']}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
  :root {{ --ground: #05080b; --ink: #e9f1f5; --ink-dim: #7d929e; --cyan: #22d3ee; --amber: #ffb020; --green: #3ddc84;
    --font-display: "Oswald", sans-serif; --font-body: "Inter", sans-serif; --font-mono: "JetBrains Mono", monospace; }}
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  html, body {{ width: {p['w']}px; height: {p['h']}px; overflow: hidden; background: var(--ground); }}
  #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
  #bg {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 30%; }}
  #velo {{ position: absolute; inset: 0;
    background: linear-gradient(90deg, rgba(5,8,11,0.85) 0%, rgba(5,8,11,0.45) 30%, rgba(5,8,11,0.18) 60%, rgba(5,8,11,0.7) 100%),
                linear-gradient(180deg, rgba(5,8,11,0.35) 0%, rgba(5,8,11,0) 45%, rgba(5,8,11,0.55) 100%); }}
  #grid {{ position: absolute; inset: 0; background-image:
    linear-gradient(rgba(120,180,200,0.07) 1px, transparent 1px), linear-gradient(90deg, rgba(120,180,200,0.07) 1px, transparent 1px);
    background-size: 40px 40px; }}
  .esq {{ position: absolute; width: 60px; height: 60px; border-color: var(--cyan); border-style: solid; }}
  #e1 {{ left: {sx - 20}px; top: {sy - 20}px; border-width: 5px 0 0 5px; }}
  #e2 {{ left: {sx + sw - 40}px; top: {sy - 20}px; border-width: 5px 5px 0 0; }}
  #e3 {{ left: {sx - 20}px; top: {sy + sh - 40}px; border-width: 0 0 5px 5px; }}
  #e4 {{ left: {sx + sw - 40}px; top: {sy + sh - 40}px; border-width: 0 5px 5px 0; }}
  #fila {{ position: absolute; left: {sx}px; top: {sy}px; width: {sw}px; height: {sh}px; display: flex; align-items: center;
    justify-content: center; gap: {p['gap']}px; }}
  #logo {{ width: {p['logo']}px; height: {p['logo']}px; flex: none; border-radius: 50%; overflow: hidden;
    box-shadow: 0 0 0 5px rgba(34,211,238,0.85), 0 12px 40px rgba(0,0,0,0.6); }}
  #logo img {{ width: 100%; height: 100%; display: block; clip-path: circle(49.5% at 50% 50%); }}
  #txt {{ display: flex; flex-direction: column; gap: 10px; }}
  #t1 {{ font-family: var(--font-display); font-weight: 700; font-size: {p['t1']}px; line-height: 0.95; color: var(--ink);
    letter-spacing: 2px; text-shadow: 0 4px 24px rgba(0,0,0,0.7); }}
  #t1 span {{ color: var(--amber); }}
  #t2 {{ font-family: var(--font-display); font-weight: 700; font-size: {p['t2']}px; line-height: 1; color: var(--cyan);
    text-transform: uppercase; letter-spacing: 3px; }}
  #t3 {{ font-family: var(--font-body); font-weight: 600; font-size: {p['t3']}px; color: var(--ink); }}
  #t4 {{ font-family: var(--font-mono); font-weight: 700; font-size: {p['t4']}px; color: var(--amber); }}
  #t4 b {{ color: var(--green); }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-width="{p['w']}" data-height="{p['h']}" data-start="0" data-duration="1">
  <img id="bg" src="assets/img/nube5.jpg" alt="Salida de la nube sobre la costa, video de flyhnd" />
  <div id="velo"></div>
  <div id="grid"></div>
  <div id="e1" class="esq"></div><div id="e2" class="esq"></div><div id="e3" class="esq"></div><div id="e4" class="esq"></div>
  <div id="fila">
    <div id="logo"><img src="assets/brand/logo.jpg" alt="Emblema FlyWithMe" /></div>
    <div id="txt">
      <div id="t1">FLY<span>WITH</span>ME</div>
      <div id="t2">Vuelo por instrumentos · IFR</div>
      <div id="t3">Curso teórico en español · basado en el manual FAA</div>
      <div id="t4"><b>▶</b> Nuevo episodio cada día · @flyhnd</div>
    </div>
  </div>
</div>
<script>
  window.__timelines = window.__timelines || {{}};
  const tl = gsap.timeline({{ paused: true }});
  tl.set("#fila", {{ opacity: 1 }}, 0);
  window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
Path("canal/kit/index.html").write_text(html, encoding="utf-8")
print("OK", sys.argv[1], p["w"], "x", p["h"])
