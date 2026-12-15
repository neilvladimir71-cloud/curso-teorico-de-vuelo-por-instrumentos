"""Plantilla común de las infografías (carrusel 4:5): láminas, pie con marca, cita FAA y estilos base.
Uso: sys.path.insert(0, "tools"); from infografia import lamina, pagina, FUENTE
"""
W, H = 1080, 1350
FUENTE = "Información basada en el manual Instrument Flying Handbook (FAA-H-8083-15B) de la FAA USA."
PIE = ('<div class="pie"><img src="assets/brand/logo.jpg" alt="FlyWithMe" /><div class="firma">flyhnd / FlyWithMe · @flyhnd</div>'
       '<div class="pag">{n}/{t}</div></div>'
       '<div class="fuente">{f}</div>')
CSS = """      :root { --ground: #05080b; --ink: #e9f1f5; --ink-dim: #8a9ea9; --amber: #ffb020; --cyan: #22d3ee; --panel-edge: #1b2731;
        --font-display: "Oswald", sans-serif; --font-body: "Inter", sans-serif; --font-mono: "JetBrains Mono", monospace; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: WWpx; height: HHpx; overflow: hidden; background: var(--ground); }
      #root { position: absolute; inset: 0; font-family: var(--font-body); color: var(--ink); }
      .lam { position: absolute; inset: 0; overflow: hidden;
        background: radial-gradient(ellipse at 50% 55%, #0f2a44 0%, #07131f 55%, #05080b 100%); }
      .lam::before { content: ""; position: absolute; inset: 0; opacity: 0.6;
        background-image: linear-gradient(rgba(120,180,200,0.07) 1px, transparent 1px), linear-gradient(90deg, rgba(120,180,200,0.07) 1px, transparent 1px);
        background-size: 54px 54px; }
      .lam > * { position: absolute; }
      .lam svg { left: 0; top: 0; }
      .chip { left: 64px; top: 54px; padding: 4px 14px; background: var(--amber); color: var(--ground); font-family: var(--font-mono); font-weight: 700; font-size: 26px; }
      .tit { left: 64px; top: 104px; width: 960px; font-family: var(--font-display); font-weight: 700; font-size: 84px; line-height: 1; text-transform: uppercase; }
      .sub { left: 66px; top: 200px; width: 950px; font-size: 30px; color: var(--cyan); font-weight: 600; }
      .pie { left: 64px; right: 64px; bottom: 74px; display: flex; align-items: center; gap: 16px; }
      .pie img { width: 58px; height: 58px; object-fit: cover; clip-path: circle(50%); }
      .firma { font-family: var(--font-display); font-size: 30px; font-weight: 600; flex: 1; }
      .pag { font-family: var(--font-mono); font-size: 26px; color: var(--amber); }
      .fuente { left: 64px; right: 64px; bottom: 30px; font-size: 19px; color: var(--ink-dim); }
      .escala { right: 64px; top: 252px; font-family: var(--font-mono); font-size: 20px; color: var(--ink-dim); }
      .tabla { left: 64px; right: 64px; top: 280px; }
      .cab, .fila { display: grid; grid-template-columns: 92px 170px 1fr 1fr; gap: 14px; align-items: center; }
      .cab { font-family: var(--font-mono); font-weight: 700; font-size: 20px; color: var(--amber); padding: 0 0 12px; }
      .fila { min-height: 118px; margin-bottom: 12px; padding: 10px 14px 10px 10px; border-radius: 14px; background: rgba(11, 18, 24, 0.9); border: 2px solid var(--panel-edge); font-size: 27px; line-height: 1.22; }
      .cl { width: 76px; height: 76px; border-radius: 12px; display: flex; align-items: center; justify-content: center; font-family: var(--font-display); font-weight: 700; font-size: 52px; color: #05080b; }
      .v { font-family: var(--font-mono); font-weight: 700; font-size: 25px; }
      .s { color: #9be7b4; }
      .nota { margin-top: 8px; padding: 14px 18px; border-left: 6px solid var(--amber); background: rgba(255,176,32,0.1); font-size: 27px; }
      .cifras { left: 64px; right: 64px; top: 272px; }
      .cif { display: grid; grid-template-columns: 92px 1fr; gap: 16px; align-items: center; min-height: 122px; margin-bottom: 12px; padding: 12px 16px 12px 10px;
        border-radius: 14px; background: rgba(11, 18, 24, 0.9); border: 2px solid var(--panel-edge); }
      .cn { font-family: var(--font-mono); font-weight: 700; font-size: 29px; color: var(--amber); line-height: 1.2; }
      .cd { font-size: 25px; line-height: 1.25; margin-top: 4px; }
"""


def lamina(i, total, chip, titulo, sub, cuerpo, fuente=FUENTE):
    return (f'<div id="l{i}" class="clip lam" data-start="{i - 1}" data-duration="1" data-track-index="0">'
            f'<div class="chip">{chip}</div><div class="tit">{titulo}</div><div class="sub">{sub}</div>{cuerpo}'
            + PIE.format(n=i, t=total, f=fuente) + '</div>')


def pagina(laminas, css_extra=""):
    """Documento raíz: una lámina por segundo (snapshot en 0.5, 1.5, 2.5…)."""
    n = len(laminas)
    cuerpo = "\n      ".join(laminas)
    return f"""<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
{CSS.replace("WWpx", f"{W}px").replace("HHpx", f"{H}px")}{css_extra}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{n}" data-width="{W}" data-height="{H}">
      {cuerpo}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
