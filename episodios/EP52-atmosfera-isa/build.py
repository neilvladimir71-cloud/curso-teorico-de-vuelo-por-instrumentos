"""Genera las escenas del EP52 con tools/escena.py, tools/carta.py y tools/instrumentos.py.
Ejecutar desde la raíz: python episodios/EP52-atmosfera-isa/build.py"""
import math
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M, altimetro

EP = "episodios/EP52-atmosfera-isa"
PDF = "../curso-vuelo-instrumentos.pdf"
F44, F45 = "FAA-H-8083-15B · pág. 4-4", "FAA-H-8083-15B · pág. 4-5"
P44 = Pagina(EP, "pag4-4", PDF, 80)
P45 = Pagina(EP, "pag4-5", PDF, 81)
BG = "#0b1a2a"


def svg(cuerpo, h=420):
    return f'<svg viewBox="0 0 640 {h}" width="640" height="{h}"><rect x="0" y="0" width="640" height="{h}" fill="{BG}" />{cuerpo}</svg>'


def txt(x, y, s, col="var(--ink)", anchor="start", id_="", size=28):
    i = f'id="{id_}" ' if id_ else ""
    return f'<text {i}x="{x}" y="{y}" text-anchor="{anchor}" {M} font-size="{size}" fill="{col}">{s}</text>'


def ver(sel, t, dur=0.35):
    return f'tl.fromTo("{sel}", {{ opacity: 0 }}, {{ opacity: 1, duration: {dur} }}, {t});'


def ocultar(*sels):
    return f'tl.set({list(sels)!r}, {{ opacity: 0 }}, 0);'.replace("'", '"')


escenas = []

# 0) Gancho: una columna de aire sobre una báscula
col = ('<defs><linearGradient id="g-aire" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22d3ee" stop-opacity="0.05" />'
       '<stop offset="1" stop-color="#22d3ee" stop-opacity="0.75" /></linearGradient></defs>'
       '<rect x="250" y="0" width="140" height="250" fill="url(#g-aire)" stroke="var(--cyan)" stroke-width="3" stroke-dasharray="10 8" />'
       '<rect x="200" y="252" width="240" height="40" rx="8" fill="#5b7894" />'
       '<rect id="g-disp" x="250" y="256" width="140" height="32" rx="4" fill="#05080b" />'
       + txt(320, 282, "14.7 lb", "var(--amber)", "middle")
       + txt(410, 60, "1 in²", "#1b2a3a") + txt(20, 330, "NIVEL DEL MAR", "#1b2a3a"))
escenas.append(gancho(
    "52", "La atmósfera", "ISA y altitud de presión", col,
    "Cap. 4 · Atmosphere · págs. 4-4 y 4-5",
    {"ep": "episodio-0.05", "sub": "estándar-0.2", "pes": "peso-0.2"},
    steps=[("pulse", "#g-disp", "T.pes", "320 272")], cap=4,
))

# 1) Composición del aire seco
gases = [("NITRÓGENO", 78, "var(--cyan)", "nit"), ("OXÍGENO", 21, "var(--green)", "oxi"), ("OTROS", 1, "var(--amber)", "otr")]
x, barras = 40, ""
for nom, pct, c, k in gases:
    w = max(10, round(560 * pct / 100))
    barras += (f'<g id="c-{k}"><rect x="{x}" y="120" width="{w}" height="110" fill="{c}" />'
               + (txt(x + w / 2, 186, f"{pct} %", "#05080b", "middle", size=34) if pct > 5 else "") + "</g>")
    x += w
leyenda = "".join(f'<g id="c-l{i}">' + f'<rect x="40" y="{270 + i * 44}" width="26" height="26" fill="{c}" />'
                  + txt(80, 292 + i * 44, f"{pct} % {nom}", c) + "</g>" for i, (nom, pct, c, _) in enumerate(gases))
comp = svg(txt(40, 80, "AIRE SECO", "var(--ink)") + barras + leyenda)
escenas.append(carta(
    "composicion", "c", "PÁG. 4-4 · ATMOSPHERE", "Composición",
    {"env": "envuelve-0.2", "nit": "nitrógeno-0.5", "oxi": "oxígeno-0.5", "otr": "otros-0.2", "arg": "argón-0.2"},
    [Toma("0", P44, (285, 493, 525, 561), zmax=2.4, marcas=[("T.nit", P44.caja("78 percent"), "cyan"),
                                                             ("T.oxi", P44.caja("21 percent oxygen"), "green"),
                                                             ("T.otr", P44.caja("1 percent other gases"), "amber")])],
    notas=[("T.env", "cyan", "LA ATMÓSFERA", "La capa de aire que <b>envuelve la Tierra</b>."),
           ("T.otr+0.3", "amber", "OTROS GASES", "Argón, dióxido de carbono y más, en <b>menor</b> cantidad.")],
    fuente=F44,
    paneles=[("c-dib", comp, "T.nit-0.4", None)],
    extra_js=[ocultar("#c-oxi", "#c-otr", "#c-l1", "#c-l2"),
              'tl.from("#c-nit", { scaleX: 0, svgOrigin: "40 175", duration: 0.7, ease: "power2.out" }, T.nit);',
              ver("#c-oxi", "T.oxi"), ver("#c-l1", "T.oxi"), ver("#c-otr", "T.otr"), ver("#c-l2", "T.otr")],
))

# 2) El aire pesa: 14.7 lb por pulgada cuadrada; la mitad bajo 18,000 ft
H0, H1 = 380, 40      # nivel del mar y tope del dibujo
perfil = svg(
    f'<rect x="60" y="{H1}" width="160" height="{H0 - H1}" fill="#13283d" />'
    + f'<rect id="p-mit" x="60" y="250" width="160" height="{H0 - 250}" fill="var(--cyan)" opacity="0.8" />'
    + f'<line x1="40" y1="250" x2="600" y2="250" stroke="var(--amber)" stroke-width="4" stroke-dasharray="12 8" id="p-l18" />'
    + txt(240, 242, "18,000 ft", "var(--amber)", id_="p-t18") + txt(240, 300, "≈ MITAD DEL AIRE", "var(--cyan)", id_="p-tm")
    + txt(240, 110, "EL RESTO: MÁS DE", "var(--ink)", id_="p-tr1") + txt(240, 146, "1,000 MILLAS", "var(--ink)", id_="p-tr2")
    + f'<line x1="40" y1="{H0}" x2="600" y2="{H0}" stroke="var(--ink)" stroke-width="4" />' + txt(240, H0 + 32, "NIVEL DEL MAR", "var(--ink)")
    + f'<g id="p-col"><rect x="545" y="60" width="60" height="240" fill="var(--cyan)" opacity="0.35" stroke="var(--cyan)" stroke-width="3" />'
    + '<rect x="500" y="304" width="136" height="40" rx="8" fill="#1f3347" stroke="#5b7894" stroke-width="3" />' + txt(568, 333, "14.7 lb", "var(--amber)", "middle") + "</g>")
escenas.append(carta(
    "peso", "p", "PÁG. 4-5 · EL AIRE PESA", "El aire pesa",
    {"pes": "pesa-0.2", "cat": "catorce-0.2", "mit": "mitad-0.2", "die": "dieciocho-0.2", "res": "resto-0.2", "mil": "mil@2-0.2"},
    [Toma("0", P45, (72, 251, 312, 313), zmax=2.4, marcas=[("T.cat", P45.caja("14.7 pounds"), "amber")])],
    notas=[("T.cat", "amber", "AL NIVEL DEL MAR", "1 pulgada cuadrada de aire: <b>14.7 lb</b>."),
           ("T.mit", "cyan", "LA MITAD DEL AIRE", "En los primeros <b>18,000 ft</b>."),
           ("T.res", "green", "EL RESTO", "Repartido en <b>más de 1,000 millas</b>.")],
    fuente=F45,
    paneles=[("p-dib", perfil, "T.cat+1.4", None)],
    extra_js=[ocultar("#p-mit", "#p-l18", "#p-t18", "#p-tm", "#p-tr1", "#p-tr2"),
              'tl.from("#p-col", { opacity: 0, y: -40, duration: 0.5 }, T.cat+1.6);',
              ver("#p-l18", "T.die"), ver("#p-t18", "T.die"),
              f'tl.fromTo("#p-mit", {{ opacity: 0, scaleY: 0 }}, {{ opacity: 0.8, scaleY: 1, svgOrigin: "140 {H0}", duration: 0.7 }}, T.mit);',
              ver("#p-tm", "T.mit"), ver("#p-tr1", "T.res"), ver("#p-tr2", "T.res")],
))


# 3) Densidad: inversa a la temperatura, directa a la presión
def caja_puntos(pfx, x0, n, sep):
    pts = "".join(f'<circle cx="{x0 + 30 + (i % 5) * sep}" cy="{150 + (i // 5) * sep}" r="9" fill="var(--cyan)" />' for i in range(n))
    return f'<rect x="{x0}" y="110" width="270" height="200" rx="12" fill="none" stroke="#2c4358" stroke-width="3" /><g id="{pfx}">{pts}</g>'


dens = svg(
    txt(165, 60, "TEMPERATURA ↑", "var(--red)", "middle", id_="d-t1") + txt(475, 60, "PRESIÓN ↑", "var(--amber)", "middle", id_="d-t2")
    + caja_puntos("d-a", 30, 15, 46) + caja_puntos("d-b", 340, 15, 46)
    + txt(165, 360, "DENSIDAD ↓", "var(--red)", "middle", id_="d-r1") + txt(475, 360, "DENSIDAD ↑", "var(--green)", "middle", id_="d-r2"))
escenas.append(carta(
    "densidad", "d", "PÁG. 4-5 · DENSIDAD", "Densidad",
    {"ini": "densidad-0.2", "tem": "temperatura@2-0.3", "baj": "baja-0.2", "pre": "presión@2-0.3", "sub": "sube@3-0.2", "ins": "instrumentos-0.3"},
    [Toma("0", P45, (72, 326, 312, 413), zmax=2.4, marcas=[("T.tem", P45.caja("inversely related to temperature"), "red"),
                                                            ("T.pre", P45.caja("directly related to pressure"), "amber")])],
    notas=[("T.ini", "cyan", "DEPENDE DE DOS COSAS", "La <b>temperatura</b> y la <b>presión</b>."),
           ("T.tem", "red", "MÁS TEMPERATURA", "<b>Menos</b> densidad."),
           ("T.pre", "amber", "MÁS PRESIÓN", "<b>Más</b> densidad."),
           ("T.ins", "green", "POR ESO IMPORTA", "Explica tus <b>instrumentos</b> y el <b>rendimiento</b>.")],
    fuente=F45,
    paneles=[("d-dib", dens, "T.tem-0.4", None)],
    extra_js=[ocultar("#d-r1", "#d-r2", "#d-t2"),
              'tl.to("#d-a", { scale: 1.35, svgOrigin: "165 210", opacity: 0.8, duration: 1.0, ease: "power2.out" }, T.baj);', ver("#d-r1", "T.baj"),
              ver("#d-t2", "T.pre"), 'tl.to("#d-b", { scale: 0.6, svgOrigin: "475 210", duration: 1.0, ease: "power2.out" }, T.sub);', ver("#d-r2", "T.sub")],
))

# 4) Capas: troposfera (≈ 60,000 ft en el ecuador), tropopausa y estratosfera
capas = svg(
    '<rect x="0" y="250" width="640" height="170" fill="#1f4f86" /><rect x="0" y="120" width="640" height="130" fill="#1a2f63" />'
    '<rect x="0" y="0" width="640" height="120" fill="#12163d" />'
    + '<line id="k-tp" x1="0" y1="250" x2="640" y2="250" stroke="var(--amber)" stroke-width="6" />'
    + txt(20, 400, "TROPOSFERA", "var(--ink)", id_="k-t1") + txt(20, 236, "TROPOPAUSA", "var(--amber)", id_="k-t2")
    + txt(20, 190, "ESTRATOSFERA", "var(--ink)", id_="k-t3") + txt(20, 60, "… HASTA LA EXOSFERA", "var(--ink)", id_="k-t4")
    + '<path id="k-temp" d="M600 410 L480 250 L480 130" fill="none" stroke="var(--red)" stroke-width="6" />'
    + txt(210, 400, "≈ 2 °C / 1,000 ft", "var(--red)", id_="k-g1") + txt(600, 236, "≤ 1 °C", "var(--amber)", "end", id_="k-g2")
    + txt(20, 300, "≈ 60,000 ft", "var(--cyan)", id_="k-60") + txt(20, 334, "(ECUADOR)", "var(--cyan)", id_="k-ec"))
escenas.append(carta(
    "capas", "k", "PÁG. 4-5 · LAYERS", "Las capas",
    {"tro": "troposfera-0.2", "ses": "sesenta-0.2", "est": "estratosfera-0.2", "exo": "exosfera-0.3", "pau": "tropopausa-0.2",
     "dos": "dos-0.2", "gra": "grado-0.3"},
    [Toma("0", P45, (72, 438, 312, 563), zmax=2.4, marcas=[("T.tro", P45.caja("troposphere being closest"), "cyan"),
                                                            ("T.ses", P45.caja("60,000 feet at the equator"), "cyan"),
                                                            ("T.pau", P45.caja("The tropopause"), "amber"),
                                                            ("T.dos", P45.caja("generally accepted at"), "red"),
                                                            ("T.gra", P45.caja("usually down to"), "amber")])],
    notas=[("T.tro", "cyan", "TROPOSFERA", "La más cercana: <b>≈ 60,000 ft</b> sobre el ecuador."),
           ("T.est", "violet", "MÁS ARRIBA", "Estratosfera y otras capas hasta la <b>exosfera</b>."),
           ("T.pau", "amber", "TROPOPAUSA", "El descenso de <b>≈ 2 °C cada 1,000 ft</b> cae a <b>1 °C o menos</b>.")],
    fuente=F45,
    paneles=[("k-dib", capas, "T.tro", None)],
    extra_js=[ocultar("#k-t2", "#k-t3", "#k-t4", "#k-tp", "#k-temp", "#k-g1", "#k-g2", "#k-60", "#k-ec"),
              ver("#k-60", "T.ses"), ver("#k-ec", "T.ses"), ver("#k-t3", "T.est"), ver("#k-t4", "T.exo"),
              ver("#k-tp", "T.pau"), ver("#k-t2", "T.pau"),
              'tl.fromTo("#k-temp", { opacity: 1, strokeDasharray: 400, strokeDashoffset: 400 }, { strokeDashoffset: 0, duration: 1.6, ease: "none" }, T.dos);',
              ver("#k-g1", "T.dos"), ver("#k-g2", "T.gra")],
))


# 5) ISA y 6) ejemplo: escalera de 0 a 10,000 ft
def escalera(pfx):
    filas = ""
    for i, alt in enumerate(range(0, 11000, 2000)):
        y = 405 - i * 63
        filas += (f'<g id="{pfx}-f{i}"><line x1="40" y1="{y}" x2="600" y2="{y}" stroke="#2c4358" stroke-width="2" />'
                  + txt(40, y - 10, f"{alt:,} ft", "var(--ink)")
                  + txt(400, y - 10, f'{29.92 - alt / 1000:.2f} "Hg', "var(--amber)", "end")
                  + txt(600, y - 10, f"{15 - 2 * alt // 1000} °C", "var(--cyan)", "end") + "</g>")
    return filas


isa = svg(txt(40, 34, "ALTITUD", "var(--ink)") + txt(400, 34, "PRESIÓN", "var(--amber)", "end")
          + txt(600, 34, "TEMP.", "var(--cyan)", "end") + escalera("s"))
escenas.append(carta(
    "isa", "s", "PÁG. 4-5 · ISA", "Atmósfera ISA",
    {"oac": "oaci-0.2", "ise": "ese@1-0.4", "nmar": "mar-0.2", "vei": "veintinueve-0.2", "qui": "quince-0.2", "sub": "subes-0.2",
     "pul": "pulgada-0.3", "tem": "temperatura@2-0.2"},
    [Toma("0", P45, (72, 576, 312, 701), zmax=2.4, marcas=[("T.oac", P45.caja("established the ICAO Standard Atmosphere"), "cyan")]),
     Toma("T.nmar-0.4", P45, (321, 43, 561, 140), zmax=2.4, marcas=[("T.vei", P45.caja("29.92 inches"), "amber"),
                                                                     ("T.qui", P45.caja("temperature is 15"), "cyan"),
                                                                     ("T.pul", P45.caja("decrease per 1,000 feet increase in altitude"), "amber"),
                                                                     ("T.tem", P45.caja("lapse rate for temperature is a 2"), "cyan")])],
    notas=[("T.oac", "cyan", "REFERENCIA COMÚN", "La <b>OACI</b> creó la atmósfera estándar (ISA)."),
           ("T.vei", "amber", "NIVEL DEL MAR · ISA", '<b>29.92 "Hg</b> y <b>15 °C</b> (59 °F).'),
           ("T.sub", "green", "CADA 1,000 FT (TROPOSFERA)", '<b>−1 "Hg</b> de presión y <b>−2 °C</b> de temperatura.')],
    fuente=F45,
    paneles=[("s-dib", isa, "T.sub-0.2", None)],
    extra_js=[ocultar(*[f"#s-f{i}" for i in range(1, 6)]),
              'tl.to(["#s-f1", "#s-f2", "#s-f3", "#s-f4", "#s-f5"], { opacity: 1, duration: 0.3, stagger: 0.45 }, T.sub+0.2);'],
))

eje = svg(txt(40, 34, "ALTITUD", "var(--ink)") + txt(400, 34, "PRESIÓN", "var(--amber)", "end")
          + txt(600, 34, "TEMP.", "var(--cyan)", "end") + escalera("x")
          + '<rect id="x-sel" x="28" y="50" width="584" height="46" rx="8" fill="none" stroke="var(--amber)" stroke-width="5" />')
escenas.append(carta(
    "ejemplo", "x", "PÁG. 4-5 · EJEMPLO ISA", "A 10,000 ft",
    {"die": "diez-0.2", "dnu": "diecinueve-0.2", "cin": "cinco-0.3", "dis": "distinto-0.2", "cor": "corregir-0.2"},
    [Toma("0", P45, (321, 160, 561, 267), zmax=2.4, marcas=[("T.die", P45.caja("at 10,000 ISA predicts"), "amber"),
                                                             ("T.dnu", P45.caja("19.92", n=1), "amber"),
                                                             ("T.cin", P45.caja("–5 °C"), "cyan")])],
    notas=[("T.die", "amber", "A 10,000 FT · ISA", '<b>19.92 "Hg</b> (29.92 − 10) y <b>−5 °C</b> (15 − 20).'),
           ("T.dis", "red", "SI EL AIRE REAL ES DISTINTO", "Corrige el <b>rendimiento</b> y las <b>indicaciones</b>.")],
    fuente=F45,
    paneles=[("x-dib", eje, "T.die", "T.dis-0.3")],
    extra_js=[ocultar("#x-sel", "#x-dib"), ver("#x-sel", "T.dnu"),
              'tl.fromTo("#x-sel", { scale: 1 }, { scale: 1.03, transformOrigin: "50% 50%", duration: 0.25, yoyo: true, repeat: 3 }, T.cin);'],
))

# 7) Altitud de presión: altímetro con 29.92 en la ventanilla; plano de referencia estándar (SDP)
alt = svg(
    altimetro("a", 170, 210, 140)
    + '<rect x="206" y="194" width="108" height="38" rx="4" fill="#05080b" stroke="var(--ink)" stroke-width="2" />'
    + txt(260, 223, "29.92", "var(--amber)", "middle", id_="a-win")
    + '<line x1="360" y1="300" x2="630" y2="300" stroke="var(--ink)" stroke-width="4" />' + txt(630, 336, "NIVEL DEL MAR", "var(--ink)", "end")
    + '<g id="a-sdp"><line x1="360" y1="300" x2="630" y2="300" stroke="var(--amber)" stroke-width="5" stroke-dasharray="14 8" />'
    + txt(630, 286, 'SDP · 29.92 "Hg', "var(--amber)", "end") + "</g>"
    + txt(345, 110, "NIVELES DE VUELO", "var(--cyan)", id_="a-fl") + txt(345, 146, "DESDE 18,000 FT", "var(--cyan)", id_="a-fl2"))
escenas.append(carta(
    "presion", "a", "PÁG. 4-5 · PRESSURE ALTITUDE", "Altitud de presión",
    {"ini": "altitud-0.1", "pla": "plano-0.2", "teo": "teórico-0.2", "bar": "barómetro-0.3", "ven": "ventanilla-0.3",
     "ren": "rendimiento-0.2", "niv": "niveles-0.2"},
    [Toma("0", P45, (321, 280, 561, 369), zmax=2.4, marcas=[("T.ini", P45.caja("Pressure altitude is the height above the"), "amber"),
                                                             ("T.bar", P45.caja("sensitive barometer", n=1), "cyan"),
                                                             ("T.ven", P45.caja("29.92 \"Hg SDP"), "amber")]),
     Toma("T.ren-0.4", P45, (321, 383, 561, 470), zmax=2.4, marcas=[("T.ren", P45.caja("basis for determining aircraft performance"), "green"),
                                                                     ("T.niv", P45.caja("flight levels"), "cyan")])],
    notas=[("T.pla", "amber", "PLANO DE REFERENCIA ESTÁNDAR", 'Nivel teórico con <b>29.92 "Hg</b> (SDP).'),
           ("T.bar", "cyan", "TU ALTÍMETRO", "Un <b>barómetro sensible</b>."),
           ("T.ven", "amber", 'CON 29.92 "Hg', "Lo que marca es la <b>altitud de presión</b>."),
           ("T.ren", "green", "SIRVE PARA", "El <b>rendimiento</b> y los <b>niveles de vuelo</b> desde 18,000 ft.")],
    fuente=F45,
    paneles=[("a-dib", alt, "T.bar-0.3", None)],
    extra_js=[ocultar("#a-fl", "#a-fl2"),
              'tl.fromTo("#a-win", { opacity: 0.2 }, { opacity: 1, duration: 0.3, yoyo: true, repeat: 3 }, T.ven);',
              'tl.to("#a-ag", { rotation: 216, svgOrigin: "170 210", duration: 1.2, ease: "power2.inOut" }, T.ven+0.3);',
              'tl.fromTo("#a-sdp", { y: 0 }, { y: -40, duration: 1.0, ease: "sine.inOut", yoyo: true, repeat: 1 }, T.bar);',
              ver("#a-fl", "T.niv"), ver("#a-fl2", "T.niv")],
))

# 8) Dos métodos
escenas.append(carta(
    "metodos", "m", "PÁG. 4-5 · DOS MÉTODOS", "Dos métodos",
    {"ini": "dos-0.2", "pon": "poniendo-0.2", "cor": "corrigiendo-0.2", "reg": "reglaje-0.2"},
    [Toma("0", P45, (321, 470, 561, 519), zmax=2.4, marcas=[("T.pon", P45.caja("(1) by setting the barometric scale"), "amber"),
                                                             ("T.cor", P45.caja("(2) by applying a correction factor"), "cyan"),
                                                             ("T.reg", P45.caja("reported altimeter setting"), "cyan")])],
    notas=[("T.pon", "amber", "MÉTODO 1", 'Pon <b>29.92 "Hg</b> y lee el altímetro.'),
           ("T.cor", "cyan", "MÉTODO 2", "Corrige la altitud indicada con el <b>reglaje reportado</b>.")],
    fuente=F45,
))

# 9) Repaso
rep = (f'<rect x="0" y="0" width="640" height="340" fill="{BG}" />'
       + '<g id="r-a">' + txt(40, 80, "NIVEL DEL MAR · ISA", "var(--ink)") + txt(40, 130, '29.92 "Hg · 15 °C', "var(--amber)", size=40) + "</g>"
       + '<g id="r-b">' + txt(40, 220, "CADA 1,000 FT", "var(--ink)") + txt(40, 270, '−1 "Hg · −2 °C', "var(--cyan)", size=40) + "</g>")
escenas.append(contenido(
    "repaso", "r", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "mar": "mar-0.3", "cad": "cada-0.3"},
    [{"kind": "panel", "svg": rep}],
    [("ATMÓSFERA ESTÁNDAR", "amber", 'La referencia de tus <b>instrumentos</b>.', "T.mar")],
    steps=[("raw", ocultar("#r-b")), ("show", "#r-b", "T.cad")],
))

escenas.append(cierre("53", "La altitud de densidad",
    f'        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--amber)" stroke-width="4" />\n'
    f'        {txt(320, 82, "DENSIDAD · RENDIMIENTO", "var(--amber)", "middle")}', "densidad-0.1"))

montar(EP, "52", "Aerodinámica", escenas)
print("EP52 escenas:", [e[0] for e in escenas])
