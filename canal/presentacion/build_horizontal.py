"""Tráiler del canal FlyWithMe — versión horizontal 16:9 (tráiler de YouTube, video de la Página de Facebook).
Misma voz, clips y portada que la vertical; maqueta en dos columnas (texto a la izquierda, imagen a la derecha).
Ejecutar desde la raíz del repo de básicos, DESPUÉS de build_vertical.py (reutiliza sus clips):
    python canal/presentacion/build_horizontal.py
Todo vive en un solo index.html (no usa sincronizar.py ni subtitulos.py: los tiempos se calculan aquí).
"""
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, "tools")
import subtitulos as SUB  # noqa: E402
SUB.MAX_PALABRAS = 9   # en 16:9 cabe una línea más larga: frases enteras, más tiempo en pantalla
import intro as IN  # noqa: E402

EP = Path("canal/presentacion-horizontal")
VER = Path("canal/presentacion-vertical")
VOZ = Path("canal/presentacion/assets/audio")
W, H, INTRO, COLA = 1920, 1080, IN.INTRO, 1.5

# --- proyecto -------------------------------------------------------------------------------
for d in ("assets/brand", "assets/audio", "assets/clips", "assets/img", "assets/intro"):
    (EP / d).mkdir(parents=True, exist_ok=True)
for f in ("hyperframes.json", "package.json", "AGENTS.md"):
    shutil.copy(VER / f, EP / f)
(EP / "meta.json").write_text(json.dumps({"id": "canal-presentacion-horizontal", "name": "canal-presentacion-horizontal"}), encoding="utf-8")
shutil.copy("assets/brand/logo.jpg", EP / "assets/brand/logo.jpg")
shutil.copy(VOZ / "narracion.mp3", EP / "assets/audio/narracion.mp3")
shutil.copy("media/fotos/flyhnd-panel-2-sin-boligrafo.jpg", EP / "assets/img/panel.jpg")
for f in ("q1.mp4", "q2.mp4", "q3.mp4", "como.mp4"):
    shutil.copy(VER / "assets/clips" / f, EP / "assets/clips" / f)
for f in IN.ARCHIVOS:
    shutil.copy(IN.MEDIA / f, EP / "assets/intro" / f)

# --- tiempos (absolutos en el video: la voz empieza tras la portada) --------------------------
TJ = json.loads((VOZ / "narracion.tiempos.json").read_text(encoding="utf-8"))
orden = ["gancho", "que", "como", "para", "cta"]
ini = {}
for w in TJ["palabras"]:
    ini.setdefault(w["escena"], w["inicio"])
ini["gancho"] = 0.0
TOTAL = round(INTRO + TJ["duracion"] + COLA, 2)
S = {k: round(INTRO + ini[k], 3) for k in orden}
FIN = {k: (S[orden[i + 1]] if i + 1 < len(orden) else TOTAL) for i, k in enumerate(orden)}


def t(escena, palabra, n=1, d=-0.1):
    hits = [w for w in TJ["palabras"] if w["escena"] == escena and palabra in w["texto"].lower()]
    return round(INTRO + hits[n - 1]["inicio"] + d, 3)


js = []


def entra(sel, t_, y=24, x=0):
    js.append(f'tl.fromTo("{sel}", {{ opacity: 0, y: {y}, x: {x} }}, {{ opacity: 1, y: 0, x: 0, duration: 0.45, ease: "power3.out" }}, {t_});')


def escena_on(k):
    js.append(f'tl.fromTo("#s-{k}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {S[k]});')
    if k != "cta":
        js.append(f'tl.to("#s-{k}", {{ opacity: 0, duration: 0.3, ease: "power2.in" }}, {FIN[k] - 0.32:.3f});')


# --- portada (misma secuencia que tools/intro.py, encuadrada a 16:9) ---------------------------
def video_intro(id_, clip):
    f, i0, dur, rec = clip
    return (f'<video id="{id_}" class="clip" src="assets/intro/{f}" muted playsinline data-start="{i0}" '
            f'data-duration="{dur:g}" data-media-start="{rec}" data-track-index="0"></video>')


sonidos = "\n    ".join(f'<audio id="{i}" class="clip" src="assets/intro/{f}" data-start="{t0}" data-volume="{v}" data-track-index="{n}"></audio>'
                        for n, (i, f, t0, v) in enumerate(IN.SONIDOS, start=1))
letras = "".join(f'<span class="i-l i-lp">{c}</span>' for c in IN.POR)
js += [
    'tl.fromTo("#i-titulo", { opacity: 0, scale: 0.12 }, { opacity: 1, scale: 1, duration: 1.6, ease: "power2.out" }, 3.4);',
    'tl.fromTo("#i-velo", { opacity: 0 }, { opacity: 1, duration: 1.0 }, 3.8);',
    'tl.fromTo("#i-linea", { scaleX: 0 }, { scaleX: 1, duration: 0.4, ease: "power2.out" }, 4.9);',
    'tl.fromTo("#i-w2", { opacity: 0 }, { opacity: 1, duration: 0.6, ease: "power1.inOut" }, 4.8);',
    'tl.to("#i-titulo", { scale: 1.05, duration: 2.0, ease: "none" }, 5.0);',
    'tl.to("#i-titulo", { scale: 2.2, opacity: 0, duration: 0.8, ease: "power2.in" }, 7.0);',
    'tl.fromTo(".i-lp", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.3, stagger: 0.07, ease: "power2.out" }, 7.6);',
    'tl.fromTo("#i-logo", { opacity: 0, scale: 0.12 }, { opacity: 1, scale: 1, duration: 0.9, ease: "back.out(1.4)" }, 7.75);',
    'tl.to("#i-logo", { scale: 1.04, duration: 1.0, ease: "none" }, 8.65);',
    f'tl.to("#intro", {{ opacity: 0, duration: 0.35, ease: "power2.in" }}, {INTRO - 0.37:.2f});',
    f'tl.fromTo("#marco", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {INTRO});',
]

# --- escenas ----------------------------------------------------------------------------------
# 1) gancho: panel real de radios con acercamiento lento
escena_on("gancho")
entra("#g-chip", S["gancho"] + 0.05); entra("#g-tit", S["gancho"] + 0.15); entra("#g-foto", S["gancho"] + 0.25, 0, 40)
js.append(f'tl.fromTo("#g-img", {{ scale: 1 }}, {{ scale: 1.3, duration: {FIN["gancho"] - S["gancho"]:.2f}, ease: "none", transformOrigin: "55% 70%" }}, {S["gancho"]});')
js.append(f'tl.fromTo("#g-tit", {{ color: "#e9f1f5" }}, {{ color: "#ffb020", duration: 0.3 }}, {t("gancho", "horizonte")});')
entra("#g-card", t("gancho", "vuelas"))

# 2) qué es: tres episodios reales en miniatura
escena_on("que")
entra("#q-chip", S["que"] + 0.05); entra("#q-tit", S["que"] + 0.15)
for i in (1, 2, 3):
    entra(f"#q-m{i}", S["que"] + 0.1 + 0.15 * i, 40)
entra("#q-card", t("que", "español"))
js.append(f'tl.fromTo("#q-m2", {{ scale: 1 }}, {{ scale: 1.06, duration: 0.3, yoyo: true, repeat: 1 }}, {t("que", "manual")});')

# 3) cómo: gráficos → cartas → equipos reales de cabina → actualización
escena_on("como")
entra("#c-chip", S["como"] + 0.05); entra("#c-tit", S["como"] + 0.15); entra("#c-vid", S["como"] + 0.25, 0, 40)
js.append(f'tl.set("#c-vid", {{ scale: 1 }}, {S["como"]});')
ETQ = [("GRÁFICOS ANIMADOS", "cyan", "gráficos"), ("CARTAS FAA", "magenta", "cartas"),
       ("EQUIPOS REALES", "green", "equipos"), ("ACTUALIZACIÓN", "amber", "cambió")]
for i, (_, _, p) in enumerate(ETQ):
    js.append(f'tl.fromTo("#c-t{i}", {{ opacity: 0, scale: 0.85 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, {t("como", p)});')
    js.append(f'tl.to("#c-vid", {{ scale: 1.025, duration: 0.2, yoyo: true, repeat: 1 }}, {t("como", p)});')
tags = "\n".join(f'      <div id="c-t{i}" class="c-tag" style="left: {192 + (i % 2) * 340}px; top: {560 + (i // 2) * 90}px; '
                 f'border-color: var(--{c}); color: var(--{c});">{k}</div>' for i, (k, c, _) in enumerate(ETQ))

# 4) para quién: tarjetas a la derecha, una por público
escena_on("para")
entra("#p-chip", S["para"] + 0.05); entra("#p-tit", S["para"] + 0.15)
QUIEN = [("ESTUDIANTES", "cyan", "Privado, comercial e instrumentos.", "estudiantes"),
         ("PILOTOS", "green", "Para repasar y mantenerse al día.", "pilotos"),
         ("SIMULADOR", "magenta", "Maniobras reales en PC o consola.", "simuladores"),
         ("ESCUELAS", "amber", "Material de apoyo para sus clases.", "escuelas")]
for i, (*_, p) in enumerate(QUIEN):
    entra(f"#p-f{i}", t("para", p), 0, 40)
filas = "\n".join(f'      <div id="p-f{i}" class="card" style="left: 940px; width: 788px; top: {236 + i * 138}px; border-color: var(--{c});">'
                  f'<span class="kk" style="color: var(--{c});">{k}</span>{b}</div>' for i, (k, c, b, _) in enumerate(QUIEN))

# 5) cierre: emblema + llamado + cita FAA (sin subtítulos)
escena_on("cta")
js += [f'tl.fromTo("#t-badge", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power2.out" }}, {S["cta"]});',
       f'tl.fromTo("#t-ref", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {S["cta"] + 0.2});',
       f'tl.fromTo("#t-sigue", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, {t("cta", "episodio")});',
       f'tl.fromTo("#t-curso", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }}, {t("cta", "empieza")});',
       f'tl.fromTo("#t-ep", {{ color: "#e9f1f5" }}, {{ color: "#22d3ee", duration: 0.3 }}, {t("cta", "uno", d=-0.05)});',
       f'tl.fromTo("#t-logo", {{ opacity: 0, scale: 0.7, rotation: -20 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.7, ease: "back.out(1.6)" }}, {S["cta"] + 0.1});',
       f'tl.fromTo("#t-marca", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power2.out" }}, {t("cta", "vuela") - 0.6:.3f});']

# --- subtítulos (palabra actual en ámbar), fuera del cierre -----------------------------------
grupos = SUB.agrupar(SUB.aplicar_sustituciones([w for w in TJ["palabras"] if w["escena"] != "cta"]))
subs = []
for gi, g in enumerate(grupos):
    a = round(INTRO + max(0.1, g[0]["inicio"] - 0.08), 3)
    sig = grupos[gi + 1][0]["inicio"] - 0.08 if gi + 1 < len(grupos) else g[-1]["fin"] + 0.4
    b = round(INTRO + min(sig, g[-1]["fin"] + 0.6), 3)
    spans = " ".join(f'<span id="w{gi}-{wi}">{w["texto"]}</span>' for wi, w in enumerate(g))
    subs.append(f'    <div id="sub{gi}" class="clip sub" data-start="{a}" data-duration="{b - a:.3f}" data-track-index="9">{spans}</div>')
    for wi, w in enumerate(g):
        js.append(f'tl.set("#w{gi}-{wi}", {{ color: "#ffb020" }}, {INTRO + w["inicio"]:.3f});')
        js.append(f'tl.set("#w{gi}-{wi}", {{ color: "#e9f1f5" }}, {INTRO + w["fin"]:.3f});')

html = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
  :root {{ --ground: #05080b; --panel: #0b1218; --panel-edge: #1b2731; --grid: rgba(120, 180, 200, 0.07);
    --ink: #e9f1f5; --ink-dim: #8a9ea9; --cyan: #22d3ee; --magenta: #ff3df0; --green: #3ddc84; --amber: #ffb020;
    --font-display: "Oswald", sans-serif; --font-body: "Inter", sans-serif; --font-mono: "JetBrains Mono", monospace; }}
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: var(--ground); }}
  #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: var(--ground); }}
  #grid {{ position: absolute; inset: 0; background-image: linear-gradient(var(--grid) 1px, transparent 1px),
    linear-gradient(90deg, var(--grid) 1px, transparent 1px); background-size: 48px 48px; }}
  .esc {{ position: absolute; inset: 0; opacity: 0; }}
  /* portada */
  #intro {{ position: absolute; inset: 0; z-index: 20; background: var(--ground); }}
  .i-vw {{ position: absolute; inset: 0; }}
  .i-vw video {{ position: absolute; inset: 0; width: {W}px; height: {H}px; object-fit: cover; object-position: 50% 45%; }}
  #i-w2 {{ opacity: 0; }}
  #i-velo {{ position: absolute; inset: 0; opacity: 0; background: radial-gradient(ellipse 45% 55% at 50% 50%, rgba(5,8,11,0.6), rgba(5,8,11,0) 75%); }}
  #i-titulo {{ position: absolute; left: 460px; top: 300px; width: 1000px; text-align: center; }}
  #i-serie {{ font-family: var(--font-mono); font-weight: 700; font-size: 44px; letter-spacing: 0.32em; color: var(--cyan); text-shadow: 0 2px 10px rgba(5,8,11,0.8); }}
  #i-nombre {{ margin-top: 12px; font-family: var(--font-display); font-weight: 700; font-size: 128px; line-height: 1.0;
    text-transform: uppercase; color: var(--ink); text-shadow: 0 4px 22px rgba(5,8,11,0.85); }}
  #i-linea {{ width: 380px; height: 9px; margin: 24px auto 0; background: var(--amber); }}
  #i-por {{ position: absolute; left: 660px; top: 150px; width: 600px; text-align: center; font-family: var(--font-mono); font-weight: 700;
    font-size: 52px; letter-spacing: 0.3em; color: var(--cyan); text-shadow: 0 2px 12px rgba(5,8,11,0.85); }}
  .i-l {{ display: inline-block; }}
  #i-logo {{ position: absolute; left: 750px; top: 250px; width: 420px; height: 420px; clip-path: circle(48.5% at 50% 50%); opacity: 0; }}
  /* marco HUD */
  #marco {{ position: absolute; inset: 0; z-index: 10; opacity: 0; pointer-events: none; }}
  .esq {{ position: absolute; width: 44px; height: 44px; border: 0 solid var(--cyan); }}
  #m-e1 {{ left: 152px; top: 84px; border-width: 4px 0 0 4px; }} #m-e2 {{ left: 1724px; top: 84px; border-width: 4px 4px 0 0; }}
  #m-e3 {{ left: 152px; top: 952px; border-width: 0 0 4px 4px; }} #m-e4 {{ left: 1724px; top: 952px; border-width: 0 4px 4px 0; }}
  #m-logo {{ position: absolute; left: 192px; top: 116px; width: 56px; height: 56px; clip-path: circle(48.5% at 50% 50%); }}
  #m-lab {{ position: absolute; left: 262px; top: 126px; font-family: var(--font-mono); font-size: 28px; font-weight: 700; letter-spacing: 0.08em; color: var(--cyan); }}
  #m-chip {{ position: absolute; right: 192px; top: 120px; padding: 2px 14px; border: 3px solid var(--amber); font-family: var(--font-mono);
    font-size: 28px; font-weight: 700; color: var(--amber); }}
  /* maqueta de escenas: texto a la izquierda (x 192–860), imagen a la derecha (x 940–1728) */
  .chip {{ position: absolute; left: 192px; top: 240px; padding: 2px 14px; background: var(--amber); font-family: var(--font-mono);
    font-size: 30px; font-weight: 700; color: var(--ground); }}
  .tit {{ position: absolute; left: 192px; top: 296px; width: 680px; font-family: var(--font-display); font-weight: 700; font-size: 104px;
    line-height: 1; text-transform: uppercase; color: var(--ink); }}
  .card {{ position: absolute; left: 192px; width: 668px; padding: 16px 22px; border-radius: 12px; background: rgba(11,18,24,0.94);
    border: 3px solid var(--panel-edge); font-family: var(--font-body); font-size: 36px; line-height: 1.25; color: var(--ink); }}
  .card b {{ font-weight: 700; color: var(--amber); }}
  .kk {{ display: block; margin-bottom: 6px; font-family: var(--font-mono); font-size: 30px; font-weight: 700; letter-spacing: 0.04em; }}
  .media {{ position: absolute; left: 940px; top: 240px; width: 788px; height: 492px; border-radius: 12px; overflow: hidden;
    border: 3px solid var(--cyan); box-shadow: 0 18px 44px rgba(0,0,0,0.6); }}
  .media img, .media video {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
  #g-img {{ object-position: 50% 62%; }}
  .q-mov {{ position: absolute; top: 240px; width: 250px; height: 445px; border-radius: 14px; overflow: hidden;
    border: 3px solid var(--panel-edge); box-shadow: 0 10px 30px rgba(0,0,0,0.6); }}
  .q-mov video {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
  #q-m1 {{ left: 940px; }} #q-m2 {{ left: 1209px; border-color: var(--cyan); }} #q-m3 {{ left: 1478px; }}
  .c-tag {{ position: absolute; width: 320px; height: 70px; display: flex; align-items: center; justify-content: center;
    border: 3px solid; border-radius: 10px; background: rgba(11,18,24,0.94); font-family: var(--font-mono); font-size: 28px; font-weight: 700; opacity: 0; }}
  /* cierre */
  #t-logo {{ position: absolute; left: 192px; top: 250px; width: 400px; height: 400px; clip-path: circle(48.5% at 50% 50%); }}
  #t-badge {{ position: absolute; left: 680px; top: 250px; padding: 2px 14px; border: 3px solid var(--cyan); font-family: var(--font-mono);
    font-size: 32px; font-weight: 700; color: var(--cyan); }}
  #t-sigue {{ position: absolute; left: 680px; top: 316px; width: 1048px; font-family: var(--font-display); font-weight: 700; font-size: 84px;
    line-height: 1; white-space: nowrap; text-transform: uppercase; color: var(--amber); }}
  #t-curso {{ position: absolute; left: 680px; top: 436px; padding: 12px 24px; border-left: 9px solid var(--cyan); background: rgba(34,211,238,0.08);
    font-family: var(--font-display); font-weight: 700; font-size: 64px; line-height: 1.05; text-transform: uppercase; color: var(--ink); }}
  #t-marca {{ position: absolute; left: 680px; top: 580px; width: 1048px; }}
  #t-mar1 {{ font-family: var(--font-display); font-weight: 700; font-size: 52px; line-height: 1.1; color: var(--ink); }}
  #t-mar2 {{ font-family: var(--font-mono); font-weight: 700; font-size: 38px; color: var(--cyan); }}
  #t-ref {{ position: absolute; left: 192px; top: 760px; width: 1536px; padding: 14px 22px; border-top: 3px solid var(--panel-edge);
    background: rgba(11,18,24,0.85); font-family: var(--font-body); font-size: 32px; line-height: 1.3; color: var(--ink-dim); }}
  #t-ref b {{ color: var(--ink); font-weight: 700; }}
  /* subtítulos */
  .sub {{ position: absolute; z-index: 12; left: 260px; top: 850px; width: 1400px; text-align: center; font-family: var(--font-body);
    font-weight: 700; font-size: 48px; line-height: 1.2; color: var(--ink); text-shadow: 0 3px 14px rgba(5,8,11,0.95), 0 0 4px rgba(5,8,11,0.9); }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-width="{W}" data-height="{H}" data-start="0" data-duration="{TOTAL}">
  <div id="grid"></div>

  <!-- 1) gancho -->
  <div id="s-gancho" class="esc">
    <div id="g-chip" class="chip">FLYWITHME</div>
    <div id="g-tit" class="tit">¿Sin horizonte?</div>
    <div id="g-card" class="card" style="top: 560px; border-color: var(--amber);"><span class="kk" style="color: var(--amber);">VUELAS POR INSTRUMENTOS</span>y aquí te enseñamos <b>cómo</b>.</div>
    <div id="g-foto" class="media"><img id="g-img" src="assets/img/panel.jpg" alt="Panel de radios real, foto de flyhnd" /></div>
  </div>

  <!-- 2) qué es -->
  <div id="s-que" class="esc">
    <div id="q-chip" class="chip">EL CURSO</div>
    <div id="q-tit" class="tit">Curso IFR</div>
    <div id="q-card" class="card" style="top: 450px; border-color: var(--cyan);"><span class="kk" style="color: var(--cyan);">EN ESPAÑOL · PASO A PASO</span>En el orden del manual <b style="white-space: nowrap">FAA-H-8083-15B</b>.</div>
""" + "\n".join(f'    <div id="q-m{i}" class="q-mov"><video id="q-v{i}" class="clip" src="assets/clips/q{i}.mp4" muted playsinline '
                f'data-start="{S["que"]}" data-duration="{FIN["que"] - S["que"]:.2f}" data-track-index="0"></video></div>' for i in (1, 2, 3)) + f"""
  </div>

  <!-- 3) cómo -->
  <div id="s-como" class="esc">
    <div id="c-chip" class="chip">CÓMO APRENDES</div>
    <div id="c-tit" class="tit">Así se enseña</div>
    <div id="c-vid" class="media"><video id="c-v" class="clip" src="assets/clips/como.mp4" muted playsinline data-start="{S['como']}" data-duration="{FIN['como'] - S['como']:.2f}" data-track-index="0"></video></div>
{tags}
  </div>

  <!-- 4) para quién -->
  <div id="s-para" class="esc">
    <div id="p-chip" class="chip">PARA QUIÉN</div>
    <div id="p-tit" class="tit">Para ti</div>
{filas}
  </div>

  <!-- 5) cierre -->
  <div id="s-cta" class="esc">
    <img id="t-logo" src="assets/brand/logo.jpg" alt="Emblema flyhnd / FlyWithMe" />
    <div id="t-badge">SUSCRÍBETE · SÍGUENOS</div>
    <div id="t-sigue">Un episodio nuevo cada día</div>
    <div id="t-curso">Empieza por el <span id="t-ep">EP 01</span></div>
    <div id="t-marca"><div id="t-mar1">flyhnd / FlyWithMe</div><div id="t-mar2">@flyhnd</div></div>
    <div id="t-ref">Información basada en el manual <b>Instrument Flying Handbook (FAA-H-8083-15B)</b> de la FAA USA.</div>
  </div>

  <!-- marco HUD -->
  <div id="marco">
    <div id="m-e1" class="esq"></div><div id="m-e2" class="esq"></div><div id="m-e3" class="esq"></div><div id="m-e4" class="esq"></div>
    <img id="m-logo" src="assets/brand/logo.jpg" alt="Emblema FlyWithMe" />
    <div id="m-lab">CURSO IFR · PRESENTACIÓN</div>
    <div id="m-chip">@flyhnd</div>
  </div>

  <!-- subtítulos -->
{chr(10).join(subs)}

  <!-- portada (video real de flyhnd: salida de la nube → cabina sobre la capa) -->
  <div id="intro">
    <div id="i-w1" class="i-vw">{video_intro("i-v1", IN.NUBE)}</div>
    <div id="i-w2" class="i-vw">{video_intro("i-v2", IN.CABINA)}</div>
    <div id="i-velo"></div>
    <div id="i-titulo"><div id="i-serie">SERIE</div><div id="i-nombre">Vuelo por<br />Instrumentos</div><div id="i-linea"></div></div>
    <div id="i-por">{letras}</div>
    <img id="i-logo" src="assets/brand/logo.jpg" alt="Emblema flyhnd / FlyWithMe" />
  </div>
  {sonidos}

  <!-- voz en off (edge-tts es-US-AlonsoNeural +2% / -2Hz, una sola toma) -->
  <audio id="narracion" class="clip" src="assets/audio/narracion.mp3" data-start="{INTRO}" data-duration="{TJ['duracion']:.3f}" data-track-index="8"></audio>
</div>
<script>
  window.__timelines = window.__timelines || {{}};
  const tl = gsap.timeline({{ paused: true }});
  {chr(10).join("  " + j for j in js).lstrip()}
  window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
(EP / "index.html").write_text(html, encoding="utf-8")
(EP / ".gitignore").write_text(".hyperframes/\n", encoding="utf-8")
print("horizontal listo:", TOTAL, "s ·", {k: S[k] for k in orden})
