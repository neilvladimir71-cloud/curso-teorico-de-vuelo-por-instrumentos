"""Portada de entrada de la serie (10 s) con video real grabado desde la cabina por flyhnd:
  1. media/intro/nube.mp4   — dentro de la nube, que se abre sobre la costa (salida de las nubes),
  2. media/intro/cabina.mp4 — cabina del helicóptero ya por encima de la capa de nubes.
A medida que el avance saca la aeronave de la nube, el nombre "SERIE VUELO POR INSTRUMENTOS" se
acerca hasta verse en grande, queda ≈2 s y se disuelve "atravesándolo"; después llega la firma
"POR" + escudo FlyWithMe de la misma manera y cierra la portada.

Uso:  python tools/intro.py episodios/EPNN-slug
  - copia los clips a assets/intro/ y escribe compositions/intro.html,
  - inserta (o actualiza) el host <div id="intro"> antes de la primera escena.
Después: tools/sincronizar.py detecta el host y retrasa escenas, marco, subtítulos y voz INTRO s.
"""
import re
import shutil
import sys
from pathlib import Path

INTRO = 10.0
MEDIA = Path(__file__).resolve().parent.parent / "media" / "intro"
# (archivo, inicio en la portada, duración, recorte de entrada del clip)
NUBE = ("nube.mp4", 0.0, 5.4, 0.0)
CABINA = ("cabina.mp4", 4.8, INTRO - 4.8, 0.3)
# Sonido: (id, archivo, inicio, volumen). rotor.m4a = sonido real de los dos clips, encadenado y con
# fundido de salida antes de la voz; música del catálogo HeyGen elegida por el usuario (opción C);
# SFX de la librería Pixabay del skill media-use (sin atribución).
SONIDOS = [("i-a-rotor", "rotor.m4a", 0.0, 0.26),
           ("i-a-musica", "musica.m4a", 0.0, 0.35),        # catálogo HeyGen, opción C "inspiradora aérea" (desde 33,6 s de la pista, con fundidos)
           ("i-a-swell", "whoosh-cinematic.mp3", 2.5, 0.3),   # pico (2,5 s) = llegada del emblema, 5,0 s
           ("i-a-golpe", "impact-bass-1.mp3", 4.98, 0.35),     # el emblema "aterriza"
           ("i-a-paso", "whoosh.mp3", 7.25, 0.32),              # la aeronave lo atraviesa
           ("i-a-titulo", "impact-bass-2.mp3", 7.8, 0.3),     # entran las letras
           ("i-a-brillo", "sparkle.mp3", 8.75, 0.2)]           # línea ámbar
POR = "POR"  # firma antes del escudo ("BY" si se prefiere en inglés)
ARCHIVOS = [NUBE[0], CABINA[0]] + [x[1] for x in SONIDOS]


def html(ep=None):
    """ep: número de episodio ('03'…) que se ve desde el fotograma 0 (portada de la cuadrícula de TikTok/Reels)."""
    def letras(txt, cls):
        return "".join(f'<span class="{cls}">{ch if ch != " " else "&nbsp;"}</span>' for ch in txt)

    def video(id_, clip):
        f, ini, dur, rec = clip
        return (f'<video id="{id_}" class="clip" src="assets/intro/{f}" muted playsinline '
                f'data-start="{ini}" data-duration="{dur:g}" data-media-start="{rec}" data-track-index="0"></video>')

    audio = "\n    ".join(f'<audio id="{i}" class="clip" src="assets/intro/{f}" data-start="{t}" data-volume="{v}" data-track-index="{n}"></audio>'
                           for n, (i, f, t, v) in enumerate(SONIDOS, start=1))
    epdiv = (f'<div id="i-ep"><div id="i-ep-n">EP {ep}</div><div id="i-ep-s">CURSO IFR</div></div>' if ep else "")
    # visible desde el fotograma 0 (miniatura del perfil); se disuelve antes de que llegue el nombre de la serie
    epjs = ('    tl.to("#i-ep", { opacity: 0, scale: 1.25, duration: 0.8, ease: "power2.in" }, 2.2);\n' if ep else "")
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; background: var(--ground); }}
    .i-vw {{ position: absolute; inset: 0; }}
    .i-vw video {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}
    #i-w2 {{ opacity: 0; }}
    #i-logo {{ position: absolute; z-index: 2; left: 284px; top: 480px; width: 440px; height: 440px; clip-path: circle(48.5% at 50% 50%); }}
    #i-por {{ position: absolute; z-index: 2; left: 174px; top: 396px; width: 660px; text-align: center;
      font-family: var(--font-mono); font-weight: 700; font-size: 48px; letter-spacing: 0.3em; color: var(--cyan);
      text-shadow: 0 2px 12px rgba(5, 8, 11, 0.85); }}
    #i-velo {{ position: absolute; z-index: 1; left: 0; top: 360px; width: 1080px; height: 620px;
      background: radial-gradient(ellipse 60% 50% at 47% 50%, rgba(5, 8, 11, 0.55), rgba(5, 8, 11, 0) 70%); opacity: 0; }}
    #i-titulo {{ position: absolute; z-index: 2; left: 174px; top: 500px; width: 660px; text-align: center; }}
    #i-serie {{ font-family: var(--font-mono); font-weight: 700; font-size: 40px; letter-spacing: 0.32em; color: var(--cyan);
      text-shadow: 0 2px 10px rgba(5, 8, 11, 0.8); }}
    #i-nombre {{ margin-top: 14px; font-family: var(--font-display); font-weight: 700; font-size: 96px; line-height: 1.02;
      text-transform: uppercase; color: var(--ink); text-shadow: 0 4px 20px rgba(5, 8, 11, 0.85); }}
    .i-l {{ display: inline-block; }}
    #i-linea {{ width: 320px; height: 8px; margin: 22px auto 0; background: var(--amber); }}
    #i-ep {{ position: absolute; z-index: 3; left: 190px; top: 700px; width: 700px; text-align: center; }}
    #i-ep-n {{ display: inline-block; padding: 6px 40px 2px; border: 8px solid var(--amber); border-radius: 18px;
      background: rgba(5, 8, 11, 0.72); font-family: var(--font-display); font-weight: 700; font-size: 220px; line-height: 1;
      color: var(--amber); letter-spacing: 0.02em; }}
    #i-ep-s {{ margin-top: 18px; font-family: var(--font-mono); font-weight: 700; font-size: 44px; letter-spacing: 0.18em; color: var(--ink);
      text-shadow: 0 2px 12px rgba(5, 8, 11, 0.9); }}
  </style>

  <div id="root" data-composition-id="intro" data-width="1080" data-height="1920">
    <div id="i-w1" class="i-vw">{video("i-v1", NUBE)}</div>
    <div id="i-w2" class="i-vw">{video("i-v2", CABINA)}</div>
    <div id="i-velo"></div>
    <div id="i-por">{letras(POR, "i-l i-lp")}</div>
    <img id="i-logo" src="assets/brand/logo.jpg" alt="Emblema flyhnd / FlyWithMe" />
    <div id="i-titulo">
      <div id="i-serie">SERIE</div>
      <div id="i-nombre">Vuelo por<br />Instrumentos</div>
      <div id="i-linea"></div>
    </div>
    {epdiv}
    {audio}
  </div>

  <script>
    const tl = gsap.timeline({{ paused: true }});
{epjs}    // 0–5.4 s: dentro de la nube, que se abre sobre la costa (video real)
    // 3.4–5.0 s: a medida que sale, el nombre de la serie se acerca desde el fondo hasta verse en grande
    tl.fromTo("#i-titulo", {{ opacity: 0, scale: 0.12 }}, {{ opacity: 1, scale: 1, duration: 1.6, ease: "power2.out" }}, 3.4);
    tl.fromTo("#i-velo", {{ opacity: 0 }}, {{ opacity: 1, duration: 1.0 }}, 3.8);
    tl.fromTo("#i-linea", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.4, ease: "power2.out" }}, 4.9);
    // 4.8–5.4 s: fundido a la cabina sobre las nubes
    tl.fromTo("#i-w2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6, ease: "power1.inOut" }}, 4.8);
    // 5.0–7.0 s: el nombre queda ≈2 s con un acercamiento lento
    tl.to("#i-titulo", {{ scale: 1.05, duration: 2.0, ease: "none" }}, 5.0);
    // 7.0–7.8 s: transición: la aeronave lo atraviesa y se disuelve
    tl.to("#i-titulo", {{ scale: 2.2, opacity: 0, duration: 0.8, ease: "power2.in" }}, 7.0);
    // 7.6 s: firma "por" + escudo FlyWithMe, que llega de la misma manera, desde la distancia
    tl.fromTo(".i-lp", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.3, stagger: 0.07, ease: "power2.out" }}, 7.6);
    tl.fromTo("#i-logo", {{ opacity: 0, scale: 0.12 }}, {{ opacity: 1, scale: 1, duration: 0.9, ease: "back.out(1.4)" }}, 7.75);
    tl.to("#i-logo", {{ scale: 1.04, duration: 1.0, ease: "none" }}, 8.65);
    // salida hacia la primera escena
    tl.to("#root", {{ opacity: 0, duration: 0.35, ease: "power2.in" }}, {INTRO - 0.37:.2f});
    window.__timelines["intro"] = tl;
  </script>
</template>
"""


def instalar(ep_dir):
    ep = Path(ep_dir)
    (ep / "assets" / "intro").mkdir(parents=True, exist_ok=True)
    for f in ARCHIVOS:
        shutil.copy(MEDIA / f, ep / "assets" / "intro" / f)
    num = re.match(r"EP(\d+)", ep.name)
    # EP01 y EP02 ya se publicaron sin número; desde EP03 el número se ve en el fotograma 0
    n = num.group(1) if num and int(num.group(1)) >= 3 else None
    (ep / "compositions" / "intro.html").write_text(html(n), encoding="utf-8")
    idx = ep / "index.html"
    s = idx.read_text(encoding="utf-8")
    if 'id="intro"' not in s:
        host = ('      <!-- Portada de la serie (tools/intro.py) -->\n'
                '      <div id="intro" class="escena" data-composition-id="intro" data-composition-src="compositions/intro.html"\n'
                '        data-start="0" data-duration="1" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920"></div>\n')
        i = s.index('      <div id="gancho"')
        s = s[:i] + host + s[i:]
    s = re.sub(r'(<div id="intro"[^>]*?data-duration=")[^"]*"', rf'\g<1>{INTRO:g}"', s, count=1, flags=re.S)
    idx.write_text(s, encoding="utf-8")


if __name__ == "__main__":
    instalar(sys.argv[1])
    print("intro instalada en", sys.argv[1])
