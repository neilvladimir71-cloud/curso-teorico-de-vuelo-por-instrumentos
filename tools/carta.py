"""Escena "carta original con zoom" (regla CLAUDE.md §4A, desde EP14–EP15).

La página PDF oficial de la FAA (dominio público) se renderiza en alta resolución y se muestra en un visor:
  1. carta completa → 2. acercamiento a la sección que nombra la voz → 3. alejamiento a la carta completa
  y acercamiento a la siguiente → 4. recuadros ámbar sobre las letras/cifras cuando la voz las menciona.

Uso (desde el build.py de un episodio):
    import sys; sys.path.insert(0, "tools"); from carta import Pagina, carta
    il7 = Pagina(EP, "il7", "referencias/cartas-2612/KORL-00305il7.pdf")
    caja = il7.caja("26190")                 # bbox en puntos PDF del texto (n-ésima aparición con n=)
    escena = carta("margen", "m", "MARGEN", "El margen", ANCLAS,
                   tomas=[Toma("0", il7),                                 # carta completa
                          Toma("T.ini", il7, (14, 26, 374, 60), marcas=[("T.num", il7.caja("AL-305"))]), ...],
                   notas=[("T.ini", "cyan", "MARGEN", "Identifica el <b>aeropuerto</b>…"), ...],
                   fuente="KORL · ILS or LOC RWY 7 · d-TPP 2612")
Las tomas siguientes con zoom en la misma página pasan solas por la carta completa (alejamiento → acercamiento).
"""
import json
from pathlib import Path

K = 6.0                          # píxeles de imagen por punto PDF (zoom nítido hasta ≈ 9 px/pt en pantalla)
VX, VY, VW, VH = 140, 528, 640, 420   # ventana de la carta (dentro de la zona segura)
NOTA_TOP = 958                   # franja de etiqueta bajo la ventana (hasta ≈ 1100, encima de los subtítulos)
COLORES = {"cyan": "var(--cyan)", "magenta": "var(--magenta)", "green": "var(--green)", "amber": "var(--amber)",
           "red": "var(--red)", "violet": "var(--violet)", "coral": "var(--coral)"}


class Pagina:
    def __init__(self, ep_dir, clave, pdf, pagina=0):
        import pymupdf
        self.clave, self.pdf, self.n = clave, pdf, pagina
        self.doc = pymupdf.open(pdf)
        self.page = self.doc[pagina]
        self.w, self.h = self.page.rect.width, self.page.rect.height
        self.src = f"assets/cartas/{clave}.png"
        out = Path(ep_dir) / self.src
        out.parent.mkdir(parents=True, exist_ok=True)
        if not out.exists() or out.stat().st_mtime < Path(pdf).stat().st_mtime:
            self.page.get_pixmap(matrix=pymupdf.Matrix(K, K)).save(out)

    def caja(self, texto, n=1, pad=1.6, clip=None):
        rs = self.page.search_for(texto, clip=clip)
        if len(rs) < n:
            raise ValueError(f"'{texto}' no está {n} vez/veces en {self.pdf}")
        r = rs[n - 1]
        return (r.x0 - pad, r.y0 - pad, r.x1 + pad, r.y1 + pad)

    def une(self, *cajas):
        return (min(c[0] for c in cajas), min(c[1] for c in cajas), max(c[2] for c in cajas), max(c[3] for c in cajas))


class Toma:
    """t: expresión JS de llegada. region: bbox en pt (None = carta completa). rot: 0 o 90 (carta girada).
    marcas: [(t, bbox, color?)] recuadros que se encienden en t y se apagan al empezar la toma siguiente."""
    def __init__(self, t, pag, region=None, rot=0, marcas=(), dur=1.0, margen=0.96, zmax=1.55, directo=False):
        # directo=True: paneo dentro de la misma sección (sin pasar por la carta completa)
        self.t, self.pag, self.region, self.rot, self.marcas, self.directo = t, pag, region, rot, list(marcas), directo
        self.dur, self.margen, self.zmax = dur, margen, zmax


def _vista(pag, region, rot, margen=0.9, zmax=1.55):
    """Transformación GSAP (origen 0 0: translate → rotate → scale) que centra region en la ventana."""
    x0, y0, x1, y1 = region if region else (0, 0, pag.w, pag.h)
    if not region:
        margen = 0.96
    rw, rh = (x1 - x0) * K, (y1 - y0) * K
    if rot in (90, -90):
        rw, rh = rh, rw
    s = min(VW * margen / rw, VH * margen / rh, zmax)
    cx, cy = (x0 + x1) / 2 * K * s, (y0 + y1) / 2 * K * s
    if rot == 90:
        cx, cy = -cy, cx
    elif rot == -90:
        cx, cy = cy, -cx
    return {"x": round(VW / 2 - cx, 2), "y": round(VH / 2 - cy, 2), "rotation": rot, "scale": round(s, 5)}


def carta(id_, pfx, chip, tit, anclas, tomas, notas=(), fuente="", extra_js=(), paneles=(), sobre=None):
    """paneles: [(id, html, t_entra|None, t_sale|None)] paneles propios (p. ej. un diagrama SVG) sobre la carta.
    sobre: {clave_pagina: svg} dibujo encima de la carta original (regla 4D), en PUNTOS PDF de esa página;
    viaja con la cámara (zoom) y se anima con extra_js por ids."""
    paginas = []
    for tm in tomas:
        if tm.pag not in paginas:
            paginas.append(tm.pag)
    capas, css, js = [], [], []
    js.append(f'tl.fromTo("#{pfx}-chip", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power2.out" }}, 0);')
    js.append(f'tl.fromTo("#{pfx}-tit", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 0.1);')
    js.append(f'tl.fromTo("#{pfx}-visor", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, 0.2);')
    # estado inicial: cada página en vista completa, solo la primera visible
    for i, p in enumerate(paginas):
        v = _vista(p, None, 0)
        js.append(f'tl.set("#{pfx}-cam-{p.clave}", {{ transformOrigin: "0px 0px", ...{json.dumps(v)} }}, 0);')
        js.append(f'tl.set("#{pfx}-pg-{p.clave}", {{ opacity: {1 if i == 0 else 0} }}, 0);')
    marcas_html = {p.clave: [] for p in paginas}
    nm = 0
    prev = None
    for i, tm in enumerate(tomas):
        v = _vista(tm.pag, tm.region, tm.rot, tm.margen, tm.zmax)
        cam = f"#{pfx}-cam-{tm.pag.clave}"
        if prev is not None and prev.pag is not tm.pag:
            # cambio de página: aparece la nueva (ya en su vista de partida) sobre la anterior
            js.append(f'tl.to("#{pfx}-pg-{prev.pag.clave}", {{ opacity: 0, duration: 0.4 }}, {tm.t}-0.4);')
            js.append(f'tl.to("#{pfx}-pg-{tm.pag.clave}", {{ opacity: 1, duration: 0.4 }}, {tm.t}-0.4);')
            if tm.region:
                js.append(f'tl.to("{cam}", {{ ...{json.dumps(v)}, duration: {tm.dur}, ease: "power2.inOut" }}, {tm.t});')
        elif prev is not None and prev.region and tm.region and prev.pag is tm.pag and not tm.directo:
            # zoom → zoom: alejamiento a la carta completa y nuevo acercamiento
            vf = _vista(tm.pag, None, tm.rot)
            js.append(f'tl.to("{cam}", {{ ...{json.dumps(vf)}, duration: 0.75, ease: "power2.inOut" }}, {tm.t}-1.15);')
            js.append(f'tl.to("{cam}", {{ ...{json.dumps(v)}, duration: 0.95, ease: "power2.inOut" }}, {tm.t}-0.25);')
        elif prev is not None or tm.region:
            # nunca en tiempo negativo: GSAP correría toda la escena 0,2 s y el fotograma 0 saldría sin encuadrar
            js.append(f'tl.to("{cam}", {{ ...{json.dumps(v)}, duration: {tm.dur}, ease: "power2.inOut" }}, Math.max(0, {tm.t}-0.2));')
        # marcas de esta toma (grosor de borde constante en pantalla)
        nxt = tomas[i + 1].t if i + 1 < len(tomas) else "T.fin"
        sig = tomas[i + 1] if i + 1 < len(tomas) else None
        apaga = f"{nxt}-1.2" if sig and sig.region and tm.region and not sig.directo else f"{nxt}-0.3"
        for mk in tm.marcas:
            t_m, (x0, y0, x1, y1) = mk[0], mk[1]
            col = COLORES.get(mk[2] if len(mk) > 2 else "amber")
            nm += 1
            mid = f"{pfx}-mk{nm}"
            bw = 4 / v["scale"]
            marcas_html[tm.pag.clave].append(
                f'<div id="{mid}" class="cz-mk" style="left: {x0 * K:.1f}px; top: {y0 * K:.1f}px; width: {(x1 - x0) * K:.1f}px; '
                f'height: {(y1 - y0) * K:.1f}px; border: {bw:.2f}px solid {col}; border-radius: {bw * 1.5:.2f}px; '
                f'box-shadow: 0 0 {bw * 4:.1f}px {col};"></div>')
            js.append(f'tl.fromTo("#{mid}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, ease: "power2.out" }}, {t_m});')
            js.append(f'tl.to("#{mid}", {{ opacity: 0, duration: 0.25 }}, {apaga});')
        prev = tm
    for p in paginas:
        capas.append(
            f'      <div id="{pfx}-pg-{p.clave}" class="cz-pg"><div id="{pfx}-cam-{p.clave}" class="cz-cam">'
            f'<img src="{p.src}" width="{p.w * K:.0f}" height="{p.h * K:.0f}" alt="Carta FAA {p.clave}" />'
            + "".join(marcas_html[p.clave])
            + (f'<svg class="cz-sobre" viewBox="0 0 {p.w:g} {p.h:g}" width="{p.w * K:.0f}" height="{p.h * K:.0f}">'
               f'{(sobre or {})[p.clave]}</svg>' if (sobre or {}).get(p.clave) else "")
            + "</div></div>")
    notas_html = []
    for i, (t, col, clave, texto) in enumerate(notas):
        nid = f"{pfx}-n{i + 1}"
        c = COLORES.get(col, col)
        notas_html.append(f'      <div id="{nid}" class="cz-nota" style="border-color: {c};"><span class="k-k" style="color: {c};">{clave}</span>{texto}</div>')
        if i > 0:
            js.append(f'tl.to("#{pfx}-n{i}", {{ opacity: 0, duration: 0.2 }}, {t}-0.25);')
        js.append(f'tl.fromTo("#{nid}", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power2.out" }}, {t});')
    capas_html = []
    for cid, h, t_in, t_out in paneles:
        capas_html.append(f'        <div id="{cid}" class="cz-capa">{h}</div>')
        if t_in:
            js.append(f'tl.fromTo("#{cid}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {t_in});')
        if t_out:
            js.append(f'tl.to("#{cid}", {{ opacity: 0, duration: 0.5 }}, {t_out});')
    zooms = [t for t in tomas if t.region]
    if fuente and zooms:
        # el rótulo de la carta solo se ve con la carta completa (no tapa el detalle)
        js.append(f'tl.to("#{pfx}-fuente", {{ opacity: 0, duration: 0.3 }}, {zooms[0].t}-0.2);')
    js.extend(extra_js)
    js.append(f'tl.to("#{pfx}-wrap", {{ opacity: 0, duration: 0.3, ease: "power2.in" }}, T.fin);')
    return id_, f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    #{pfx}-wrap {{ position: absolute; inset: 0; }}
    #{pfx}-visor {{ position: absolute; left: {VX}px; top: {VY}px; width: {VW}px; height: {VH}px; overflow: hidden; border-radius: 8px;
      background: #ffffff; box-shadow: 0 0 0 3px var(--chart-frame), 0 18px 40px rgba(0, 0, 0, 0.55); }}
    .cz-pg {{ position: absolute; inset: 0; }}
    .cz-cam {{ position: absolute; left: 0; top: 0; }}
    .cz-cam img {{ position: absolute; left: 0; top: 0; display: block; }}
    .cz-capa {{ position: absolute; inset: 0; z-index: 2; background: #0b1218; }}
    .cz-sobre {{ position: absolute; left: 0; top: 0; overflow: visible; }}
    .cz-mk {{ position: absolute; opacity: 0; background: rgba(255, 176, 32, 0.16); }}
    #{pfx}-fuente {{ position: absolute; z-index: 3; right: 8px; top: 8px; padding: 2px 10px; border-radius: 6px; background: rgba(5, 8, 11, 0.82);
      font-family: var(--font-mono); font-size: 28px; color: var(--ink-dim); }}
    .cz-nota {{ position: absolute; left: {VX}px; top: {NOTA_TOP}px; width: {VW - 36 - 6}px; padding: 10px 18px; border-radius: 10px;
      background: rgba(11, 18, 24, 0.95); border: 3px solid var(--panel-edge); font-family: var(--font-body); font-size: 30px;
      line-height: 1.22; color: var(--ink); opacity: 0; }}
    .cz-nota b {{ font-weight: 700; color: var(--amber); }}
    .cz-nota .k-k {{ display: block; font-family: var(--font-mono); font-weight: 700; font-size: 28px; }}
  </style>

  <div id="root" data-composition-id="{id_}" data-width="1080" data-height="1920">
    <div id="{pfx}-wrap">
      <div id="{pfx}-chip" class="k-chip">{chip}</div>
      <div id="{pfx}-tit" class="k-tit">{tit}</div>
      <div id="{pfx}-visor">
{chr(10).join(capas)}
{chr(10).join(capas_html)}
        {f'<div id="{pfx}-fuente">{fuente}</div>' if fuente else ''}
      </div>
{chr(10).join(notas_html)}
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
