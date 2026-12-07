"""Tráiler del canal FlyWithMe — versión vertical 9:16 (video fijado en TikTok, Instagram y Shorts).
Ejecutar desde la raíz del repo de básicos:  python canal/presentacion/build_vertical.py
Después: python tools/sincronizar.py canal/presentacion-vertical --cola 1.5
         python tools/subtitulos.py canal/presentacion-vertical --sin cta
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, "tools")
from escena import montar

EP = Path("canal/presentacion-vertical")
SRC = Path("episodios/EP28-torre-tracon")        # esqueleto (index con tokens, marco, subtítulos)
VOZ = Path("canal/presentacion/assets/audio")

# --- esqueleto del proyecto ---------------------------------------------------------------
EP.mkdir(parents=True, exist_ok=True)
for f in ("index.html", "hyperframes.json", "package.json", "AGENTS.md"):
    shutil.copy(SRC / f, EP / f)
(EP / "meta.json").write_text(json.dumps({"id": "canal-presentacion-vertical", "name": "canal-presentacion-vertical"}), encoding="utf-8")
for d in ("assets/brand", "assets/audio", "assets/clips", "assets/img"):
    (EP / d).mkdir(parents=True, exist_ok=True)
shutil.copy("assets/brand/logo.jpg", EP / "assets/brand/logo.jpg")
for f in ("narracion.mp3", "narracion.tiempos.json"):
    shutil.copy(VOZ / f, EP / "assets/audio" / f)
shutil.copy("media/fotos/flyhnd-panel-2-sin-boligrafo.jpg", EP / "assets/img/panel.jpg")

# --- tiempos de palabra (locales a cada escena) ----------------------------------------------
TJ = json.loads((VOZ / "narracion.tiempos.json").read_text(encoding="utf-8"))
ESC = [e if isinstance(e, dict) else None for e in TJ["escenas"]]
orden = ["gancho", "que", "como", "para", "cta"]
ini = {}
for w in TJ["palabras"]:
    ini.setdefault(w["escena"], w["inicio"])
ini["gancho"] = 0.0
dur = {k: (ini[orden[i + 1]] if i + 1 < len(orden) else TJ["duracion"] + 1.5) - ini[k] for i, k in enumerate(orden)}


def t(escena, palabra, n=1):
    hits = [w for w in TJ["palabras"] if w["escena"] == escena and palabra in w["texto"].lower()]
    return round(hits[n - 1]["inicio"] - ini[escena], 3)


# --- fragmentos reales de episodios ya publicados (sin audio) -------------------------------
def corte(src, desde, seg, out, vf):
    if (EP / out).exists():
        return
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(desde), "-t", f"{seg:.3f}", "-i", src, "-an",
                    "-vf", vf + ",fps=30", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", str(EP / out)], check=True)


MINI = "scale=400:712"
corte("renders/EP04-clases-d-e-g.mp4", 40, dur["que"] + 0.5, "assets/clips/q1.mp4", MINI)
corte("renders/EP16-vista-planta.mp4", 45, dur["que"] + 0.5, "assets/clips/q2.mp4", MINI)
corte("renders/EP28-torre-tracon.mp4", 95, dur["que"] + 0.5, "assets/clips/q3.mp4", MINI)

# "como": un solo clip que cambia de fuente cuando la voz nombra cada recurso
CROP = "crop=680:425:110:520,scale=1280:800"
cg, cc, cb, ca = t("como", "gráficos"), t("como", "cartas"), t("como", "equipos"), t("como", "cambió")
segs = [("renders/EP04-clases-d-e-g.mp4", 48, cc), ("renders/EP16-vista-planta.mp4", 47, cb - cc),
        ("renders/EP28-torre-tracon.mp4", 133, ca - cb), ("renders/EP28-torre-tracon.mp4", 140.5, dur["como"] - ca + 0.3)]
if not (EP / "assets/clips/como.mp4").exists():
    partes = []
    for i, (src, desde, seg) in enumerate(segs):
        corte(src, desde, seg, f"assets/clips/c{i}.mp4", CROP)
        partes.append(f"file '{(EP / f'assets/clips/c{i}.mp4').resolve().as_posix()}'")
    lista = EP / "assets/clips/lista.txt"
    lista.write_text("\n".join(partes), encoding="utf-8")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy",
                    str(EP / "assets/clips/como.mp4")], check=True)
    for i in range(4):
        (EP / f"assets/clips/c{i}.mp4").unlink()
    lista.unlink()


def escena(id_, pfx, cuerpo, css, anclas, js):
    return id_, f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    #{pfx}-wrap {{ position: absolute; inset: 0; }}
    {css}
  </style>

  <div id="root" data-composition-id="{id_}" data-width="1080" data-height="1920">
    <div id="{pfx}-wrap">
{cuerpo}
    </div>
  </div>

  <script>
    const ANCLAS = {json.dumps(anclas, ensure_ascii=False)};
    const T = {{}};
    const tl = gsap.timeline({{ paused: true }});
    {js}
    tl.to("#{pfx}-wrap", {{ opacity: 0, duration: 0.3, ease: "power2.in" }}, T.fin);
    window.__timelines["{id_}"] = tl;
  </script>
</template>
"""


def entra(sel, t_, y=20):
    return f'tl.fromTo("{sel}", {{ opacity: 0, y: {y} }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, {t_});'


escenas = []

# 1) Gancho: el panel real de radios con acercamiento lento
escenas.append(escena("gancho", "g", """      <div id="g-chip" class="k-chip">FLYWITHME</div>
      <div id="g-tit" class="k-tit">¿Sin horizonte?</div>
      <div id="g-foto" class="k-panel"><img id="g-img" src="assets/img/panel.jpg" alt="Panel de radios real, foto de flyhnd" /></div>
      <div id="g-card" class="k-card"><span class="k-k" style="color: var(--amber);">VUELAS POR INSTRUMENTOS</span>y aquí te enseñamos <b>cómo</b>.</div>""",
    """#g-foto { top: 568px; height: 340px; border-color: var(--cyan); }
    #g-img { position: absolute; left: 0; top: 0; width: 640px; height: 340px; object-fit: cover; object-position: 50% 62%; }
    #g-card { top: 928px; border-color: var(--amber); }""",
    {"hor": "horizonte-0.1", "vue": "vuelas-0.1"},
    "\n    ".join([entra("#g-chip", 0), entra("#g-tit", 0.1), entra("#g-foto", 0.2),
                   'tl.fromTo("#g-img", { scale: 1 }, { scale: 1.35, duration: 8, ease: "none", transformOrigin: "55% 70%" }, 0);',
                   'tl.fromTo("#g-tit", { color: "#e9f1f5" }, { color: "#ffb020", duration: 0.3 }, T.hor);',
                   entra("#g-card", "T.vue")])))

# 2) Qué es: tres episodios reales en miniatura
mini = "\n".join(
    f'      <div id="q-m{i}" class="q-mov"><video id="q-v{i}" class="clip" src="assets/clips/q{i}.mp4" muted playsinline '
    f'data-start="0" data-duration="{dur["que"]:.2f}" data-track-index="0"></video></div>' for i in (1, 2, 3))
escenas.append(escena("que", "q", f"""      <div id="q-chip" class="k-chip">EL CURSO</div>
      <div id="q-tit" class="k-tit">Curso IFR</div>
{mini}
      <div id="q-card" class="k-card"><span class="k-k" style="color: var(--cyan);">EN ESPAÑOL · PASO A PASO</span>En el orden del manual <b style="white-space: nowrap">FAA-H-8083-15B</b>.</div>""",
    """.q-mov { position: absolute; top: 568px; width: 200px; height: 356px; border-radius: 14px; overflow: hidden;
      border: 3px solid var(--panel-edge); box-shadow: 0 10px 30px rgba(0,0,0,0.6); }
    .q-mov video { width: 100%; height: 100%; object-fit: cover; display: block; }
    #q-m1 { left: 140px; } #q-m2 { left: 360px; border-color: var(--cyan); } #q-m3 { left: 580px; }
    #q-card { top: 948px; border-color: var(--cyan); }""",
    {"fly": "flywithme-0.1", "esp": "español-0.1", "man": "manual-0.1"},
    "\n    ".join([entra("#q-chip", 0), entra("#q-tit", 0.1), entra("#q-m1", 0.2, 40), entra("#q-m2", 0.35, 40), entra("#q-m3", 0.5, 40),
                   entra("#q-card", "T.esp"),
                   'tl.fromTo("#q-m2", { scale: 1 }, { scale: 1.06, duration: 0.3, yoyo: true, repeat: 1 }, T.man);'])))

# 3) Cómo: gráficos → cartas → equipos reales de cabina → actualización
etiquetas = [("GRÁFICOS ANIMADOS", "cyan", "T.gra"), ("CARTAS FAA", "magenta", "T.car"),
             ("EQUIPOS REALES", "green", "T.cab"), ("ACTUALIZACIÓN", "amber", "T.act")]
cards = "\n".join(f'      <div id="c-c{i}" class="c-tag" style="left: {140 + (i % 2) * 330}px; top: {962 + (i // 2) * 72}px; '
                  f'border-color: var(--{c}); color: var(--{c});">{k}</div>' for i, (k, c, _) in enumerate(etiquetas))
js_c = [entra("#c-chip", 0), entra("#c-tit", 0.1), entra("#c-vid", 0.2), 'tl.set("#c-vid", { scale: 1 }, 0);']
for i, (_, _, tt) in enumerate(etiquetas):
    js_c.append(f'tl.fromTo("#c-c{i}", {{ opacity: 0, scale: 0.85 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, {tt});')
    js_c.append(f'tl.to("#c-vid", {{ scale: 1.03, duration: 0.2, yoyo: true, repeat: 1 }}, {tt});')
escenas.append(escena("como", "c", f"""      <div id="c-chip" class="k-chip">CÓMO APRENDES</div>
      <div id="c-tit" class="k-tit">Así se enseña</div>
      <div id="c-vid" class="k-panel"><video id="c-v" class="clip" src="assets/clips/como.mp4" muted playsinline data-start="0" data-duration="{dur['como']:.2f}" data-track-index="0"></video></div>
{cards}""",
    """#c-vid { top: 568px; height: 376px; border-color: var(--cyan); }
    #c-vid video { width: 640px; height: 376px; object-fit: cover; display: block; }
    .c-tag { position: absolute; width: 310px; height: 60px; display: flex; align-items: center; justify-content: center;
      border: 3px solid; border-radius: 10px; background: rgba(11, 18, 24, 0.94); font-family: var(--font-mono);
      font-size: 28px; font-weight: 700; opacity: 0; }""",
    {"gra": "gráficos-0.1", "car": "cartas-0.1", "cab": "equipos-0.1", "act": "cambió-0.1"},
    "\n    ".join(js_c)))

# 4) Para quién
quien = [("ESTUDIANTES", "cyan", "Privado, comercial e instrumentos.", "T.est"),
         ("PILOTOS", "green", "Para repasar y mantenerse al día.", "T.pil"),
         ("SIMULADOR", "magenta", "Maniobras reales en PC o consola.", "T.sim"),
         ("ESCUELAS", "amber", "Material de apoyo para sus clases.", "T.esc")]
filas = "\n".join(f'      <div id="p-f{i}" class="k-card" style="top: {568 + i * 118}px; border-color: var(--{c});"><span class="k-k" style="color: var(--{c});">{k}</span>{b}</div>'
                  for i, (k, c, b, _) in enumerate(quien))
escenas.append(escena("para", "p", f"""      <div id="p-chip" class="k-chip">PARA QUIÉN</div>
      <div id="p-tit" class="k-tit">Para ti</div>
{filas}""", "", {"est": "estudiantes-0.1", "pil": "pilotos-0.1", "sim": "simuladores-0.1", "esc": "escuelas-0.1"},
    "\n    ".join([entra("#p-chip", 0), entra("#p-tit", 0.1)] + [f'tl.fromTo("#p-f{i}", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, {tt});'
                                                            for i, (_, _, _, tt) in enumerate(quien)])))

montar(EP, "X", "PRESENTACIÓN", escenas, plantilla=str(SRC))
m = (EP / "compositions/marco.html").read_text(encoding="utf-8").replace(">EP 28<", ">@flyhnd<").replace("CURSO IFR · TORRE Y TRACON", "CURSO IFR · PRESENTACIÓN")
(EP / "compositions/marco.html").write_text(m, encoding="utf-8")

# 5) Cierre propio (sustituye al "cta" de la serie): episodio diario + EP01 + marca + cita FAA
(EP / "compositions/cta.html").write_text("""<template>
  <style>
    #root { position: absolute; inset: 0; overflow: hidden; }
    #t-badge { position: absolute; left: 140px; top: 392px; padding: 2px 14px; border: 3px solid var(--cyan);
      font-family: var(--font-mono); font-size: 30px; font-weight: 700; color: var(--cyan); }
    #t-sigue { position: absolute; left: 140px; top: 452px; width: 640px; font-family: var(--font-display); font-weight: 700;
      font-size: 72px; line-height: 1; text-transform: uppercase; color: var(--amber); }
    #t-curso { position: absolute; left: 140px; top: 616px; width: 640px; padding: 14px 20px; border-left: 8px solid var(--cyan);
      background: rgba(34, 211, 238, 0.08); font-family: var(--font-display); font-weight: 700; font-size: 52px; line-height: 1.06;
      text-transform: uppercase; color: var(--ink); }
    #t-marca { position: absolute; left: 140px; top: 760px; width: 640px; height: 180px; }
    #t-logo { position: absolute; left: 0; top: 0; width: 180px; height: 180px; clip-path: circle(48.5% at 50% 50%); }
    #t-mar1 { position: absolute; left: 204px; top: 44px; font-family: var(--font-display); font-weight: 700; font-size: 44px; line-height: 1; color: var(--ink); }
    #t-mar2 { position: absolute; left: 204px; top: 102px; font-family: var(--font-mono); font-weight: 700; font-size: 34px; line-height: 1; color: var(--cyan); }
    #t-ref { position: absolute; left: 140px; top: 990px; width: 640px; padding: 12px 18px; border-top: 3px solid var(--panel-edge);
      background: rgba(11, 18, 24, 0.85); font-family: var(--font-body); font-size: 28px; line-height: 1.3; color: var(--ink-dim); }
    #t-ref b { color: var(--ink); font-weight: 700; }
  </style>

  <div id="root" data-composition-id="cta" data-width="1080" data-height="1920">
    <div id="t-badge">SUSCRÍBETE · SÍGUENOS</div>
    <div id="t-sigue">Un episodio nuevo cada día</div>
    <div id="t-curso">Empieza por el <span id="t-ep">EP 01</span></div>
    <div id="t-marca">
      <img id="t-logo" src="assets/brand/logo.jpg" alt="Emblema flyhnd / FlyWithMe" />
      <div id="t-mar1">flyhnd / FlyWithMe</div>
      <div id="t-mar2">@flyhnd</div>
    </div>
    <div id="t-ref">Información basada en el manual <b>Instrument Flying Handbook (FAA-H-8083-15B)</b> de la FAA USA.</div>
  </div>

  <script>
    const ANCLAS = {"sig": "episodio-0.1", "emp": "empieza-0.1", "uno": "uno-0.05", "vue": "vuela-0.1"};
    const T = {};
    const tl = gsap.timeline({ paused: true });
    tl.fromTo("#t-badge", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.3, ease: "power2.out" }, 0);
    tl.fromTo("#t-ref", { opacity: 0 }, { opacity: 1, duration: 0.4 }, 0.2);
    tl.fromTo("#t-sigue", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, T.sig);
    tl.fromTo("#t-curso", { opacity: 0, x: -30 }, { opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }, T.emp);
    tl.fromTo("#t-ep", { color: "#e9f1f5" }, { color: "#22d3ee", duration: 0.3 }, T.uno);
    tl.fromTo("#t-marca", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.4, ease: "power2.out" }, T.vue - 0.6);
    tl.fromTo("#t-logo", { scale: 0.8, rotation: -20 }, { scale: 1, rotation: 0, duration: 0.6, ease: "back.out(1.6)" }, T.vue - 0.6);
    window.__timelines["cta"] = tl;
  </script>
</template>
""", encoding="utf-8")
print("vertical listo:", {k: round(v, 2) for k, v in dur.items()})
