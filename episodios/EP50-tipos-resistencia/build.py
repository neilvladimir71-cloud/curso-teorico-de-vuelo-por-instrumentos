"""Genera las escenas del EP50 con tools/escena.py, tools/carta.py y tools/instrumentos.py.
Ejecutar desde la raíz: python episodios/EP50-tipos-resistencia/build.py"""
import math
import sys

sys.path.insert(0, "tools")
from escena import gancho, contenido, cierre, montar
from carta import Pagina, Toma, carta
from instrumentos import M, avion_lateral

EP = "episodios/EP50-tipos-resistencia"
PDF = "../curso-vuelo-instrumentos.pdf"
F43, F44 = "FAA-H-8083-15B · pág. 4-3", "FAA-H-8083-15B · pág. 4-4"
P43 = Pagina(EP, "pag4-3", PDF, 79)
P44 = Pagina(EP, "pag4-4", PDF, 80)
BG = "#0b1a2a"


def svg(cuerpo, h=420):
    return f'<svg viewBox="0 0 640 {h}" width="640" height="{h}"><rect x="0" y="0" width="640" height="{h}" fill="{BG}" />{cuerpo}</svg>'


def txt(x, y, s, col="var(--ink)", anchor="start", id_=""):
    i = f'id="{id_}" ' if id_ else ""
    return f'<text {i}x="{x}" y="{y}" text-anchor="{anchor}" {M} font-size="28" fill="{col}">{s}</text>'


def flecha(id_, x1, y1, x2, y2, col, w=8):
    a = math.atan2(y2 - y1, x2 - x1)
    c, s = math.cos(a), math.sin(a)
    bx, by = x2 - 18 * c, y2 - 18 * s
    return (f'<g id="{id_}"><line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" stroke-width="{w}" />'
            f'<path d="M{x2} {y2} L{x2 - 22 * c + 12 * s:.1f} {y2 - 22 * s - 12 * c:.1f} L{x2 - 22 * c - 12 * s:.1f} {y2 - 22 * s + 12 * c:.1f} Z" fill="{col}" /></g>')


def flujo(id_, ds, col="var(--cyan)", op=0.75):
    """Líneas de aire discontinuas (grupo #id_); avanzan animando strokeDashoffset en negativo."""
    return (f'<g id="{id_}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" opacity="{op}">'
            + "".join(f'<path d="{d}" stroke-dasharray="30 20" />' for d in ds) + "</g>")


def corre(id_, t, dur, vel=150):
    return f'tl.fromTo("#{id_} path", {{ strokeDashoffset: 0 }}, {{ strokeDashoffset: {-round(vel * dur)}, duration: {dur}, ease: "none" }}, {t});'


def barra(id_, cx, base, h, col, lab, w=80, hueco=True):
    """Barra #id_ (escalar con scaleY, svgOrigin 'cx base')."""
    v = f'<rect x="{cx - w // 2}" y="{base - h}" width="{w}" height="{h}" rx="6" fill="none" stroke="#2c4358" stroke-width="3" />' if hueco else ""
    return (v + f'<rect id="{id_}" x="{cx - w // 2}" y="{base - h}" width="{w}" height="{h}" rx="6" fill="{col}" />'
            + txt(cx, base + 36, lab, col, "middle"))


def sube(id_, cx, base, a, t, dur=0.8):
    return f'tl.to("#{id_}", {{ scaleY: {a}, svgOrigin: "{cx} {base}", duration: {dur}, ease: "power2.inOut" }}, {t});'


def pon(id_, cx, base, a):
    return f'tl.set("#{id_}", {{ scaleY: {a}, svgOrigin: "{cx} {base}" }}, 0);'


def estira(sel, origen, a, t, eje="X", dur=0.8):
    return f'tl.to("{sel}", {{ scale{eje}: {a}, svgOrigin: "{origen}", duration: {dur}, ease: "power2.inOut" }}, {t});'


def ver(sel, t):
    return f'tl.fromTo("{sel}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.35 }}, {t});'


def remolino(id_, cx, cy, r, col="var(--coral)"):
    return (f'<g id="{id_}"><path d="M{cx + r} {cy} A{r} {r} 0 1 1 {cx} {cy - r} M{cx + r * .5} {cy} A{r * .5} {r * .5} 0 1 1 {cx} {cy - r * .5}" '
            f'fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round" /></g>')


def gira(id_, cx, cy, t, dur, sentido=1):
    return f'tl.fromTo("#{id_}", {{ rotation: 0 }}, {{ rotation: {sentido * round(300 * dur)}, svgOrigin: "{cx} {cy}", duration: {dur}, ease: "none" }}, {t});'


L43, R43 = (66, 0, 318, 0), (315, 0, 567, 0)
zona = lambda col, y0, y1: (col[0], y0, col[2], y1)
escenas = []

# 0) Gancho
aire = [f"M640 {y} L0 {y}" for y in (45, 95, 245, 295)]
escenas.append(gancho(
    "50", "Tipos de resistencia", "Inducida y parásita",
    svg(flujo("g-f", aire) + avion_lateral("g-av", 340, 170, s=1.25) + flecha("g-d", 170, 170, 40, 170, "var(--amber)", 12), 340)
    .replace('<svg viewBox="0 0 640 340" width="640" height="340">', "").replace("</svg>", ""),
    "Cap. 4 · Drag · págs. 4-3 y 4-4",
    {"ep": "episodio-0.05", "sub": "tipos-0.1", "fre": "frena-0.1"},
    steps=[("raw", corre("g-f", "0", 7.5)), ("pulse", "#g-d", "T.fre", "170 170")],
    cap=4,
))

# 1) Inducida
AX, AY = 235, 225
ind = svg(
    txt(20, 44, "VIENTO RELATIVO", "var(--cyan)")
    + flujo("i-f", [f"M470 {y} L10 {y}" for y in (90, 150, 300, 350)], op=0.45)
    + f'<g id="i-ala"><path transform="translate({AX} {AY})" d="M130 0 C125 -42 40 -48 -130 0 C-40 14 110 26 130 0 Z" fill="var(--ink)" /></g>'
    + flecha("i-L", AX + 30, AY - 20, AX + 30, 75, "var(--green)", 10) + txt(AX + 50, 130, "SUSTENTACIÓN", "var(--green)", id_="i-Lt")
    + flecha("i-D", 100, AY, 20, AY, "var(--amber)", 10)
    + barra("i-b", 550, 350, 290, "var(--cyan)", "INDUCIDA"))
escenas.append(carta(
    "inducida", "i", "PÁG. 4-3 · INDUCED DRAG", "Inducida",
    {"ini": "primera-0.1", "sus": "sustentación-0.1", "cre": "crece-0.1", "ata": "ataque-0.2", "dis": "disminuye-0.1",
     "vel": "velocidad-0.2", "no": "produce-0.3", "cer": "cero-0.2"},
    [Toma("0", P43, zona(L43, 534, 594), zmax=2.4, marcas=[("T.ini", P43.caja("Induced drag is caused from the creation of lift")),
                                                            ("T.sus", P43.caja("creation of lift"), "green")])],
    notas=[("T.sus", "cyan", "EL PRECIO DE SUSTENTAR", "Nace al <b>producir sustentación</b>."),
           ("T.cre", "amber", "MÁS ÁNGULO DE ATAQUE (AOA)", "<b>Más</b> resistencia inducida."),
           ("T.dis", "green", "MÁS VELOCIDAD", "<b>Menos</b> resistencia inducida."),
           ("T.no", "cyan", "SIN SUSTENTACIÓN", "Resistencia inducida = <b>cero</b>.")],
    fuente=F43,
    paneles=[("i-dib", ind, "T.cre-0.5", None)],
    extra_js=[corre("i-f", "T.cre-0.5", 11, 130), pon("i-b", 550, 350, 0.35),
              f'tl.set("#i-D", {{ scaleX: 0.5, svgOrigin: "100 {AY}" }}, 0);',
              f'tl.to("#i-ala", {{ rotation: -14, svgOrigin: "{AX} {AY}", duration: 1.2 }}, T.ata-0.6);',
              sube("i-b", 550, 350, 0.95, "T.ata-0.4", 1.2), estira("#i-D", f"100 {AY}", 1, "T.ata-0.4", dur=1.2),
              f'tl.to("#i-ala", {{ rotation: -3, svgOrigin: "{AX} {AY}", duration: 1.2 }}, T.vel-0.6);',
              sube("i-b", 550, 350, 0.25, "T.vel-0.4", 1.2), estira("#i-D", f"100 {AY}", 0.4, "T.vel-0.4", dur=1.2),
              'tl.to("#i-f", { opacity: 0.95, duration: 0.6 }, T.vel-0.4);',
              f'tl.to("#i-ala", {{ rotation: 5, svgOrigin: "{AX} {AY}", duration: 0.8 }}, T.no);',
              'tl.to(["#i-L", "#i-Lt"], { opacity: 0, duration: 0.6 }, T.no);',
              sube("i-b", 550, 350, 0, "T.cer-0.3", 0.6), 'tl.to("#i-D", { opacity: 0, duration: 0.5 }, T.cer-0.3);'],
))

# 2) Parásita
par = svg(
    flujo("p-f", [f"M640 {y} L0 {y}" for y in (30, 80, 200, 250)], op=0.4)
    + f'<rect x="375" y="50" width="265" height="370" fill="{BG}" />'
    + avion_lateral("p-av", 190, 140, s=1.0)
    + barra("p-v", 430, 350, 280, "var(--green)", "VEL.") + barra("p-b", 555, 350, 280, "var(--magenta)", "PARÁSITA")
    + txt(24, 320, "1 FRICCIÓN", "var(--amber)", id_="p-t1") + txt(24, 358, "2 INTERFERENCIA", "var(--coral)", id_="p-t2")
    + txt(24, 396, "3 FORMA", "var(--magenta)", id_="p-t3"))
escenas.append(carta(
    "parasita", "p", "PÁG. 4-3 · PARASITE DRAG", "Parásita",
    {"ini": "parásita-0.1", "no": "toda-0.1", "obj": "objeto-0.1", "lo": "esta-0.2", "aum": "aumenta-0.1", "tre": "tres-0.1",
     "fri": "fricción-0.1", "int": "interferencia-0.1", "for": "forma-0.1"},
    [Toma("0", P43, zona(L43, 598, 718), zmax=2.4, marcas=[("T.no", P43.caja("Parasite drag is all drag not caused from the production of")),
                                                            ("T.obj", P43.caja("movement of an object through an"), "cyan")])],
    notas=[("T.no", "magenta", "TODA LA DEMÁS", "No viene de la sustentación, sino de <b>moverse en el aire</b>."),
           ("T.aum-0.2", "green", "MÁS VELOCIDAD", "<b>Más</b> resistencia parásita."),
           ("T.tre", "amber", "TRES TIPOS", "<b>Fricción</b>, <b>interferencia</b> y <b>forma</b>.")],
    fuente=F43,
    paneles=[("p-dib", par, "T.lo-0.2", None)],
    extra_js=[corre("p-f", "T.lo-0.2", 10, 220), pon("p-v", 430, 350, 0.25), pon("p-b", 555, 350, 0.12),
              sube("p-v", 430, 350, 0.95, "T.aum", 1.6), sube("p-b", 555, 350, 0.95, "T.aum", 1.6),
              'tl.to("#p-f", { opacity: 0.9, duration: 1 }, T.aum);',
              ver("#p-t1", "T.fri"), ver("#p-t2", "T.int"), ver("#p-t3", "T.for")],
))

# 3) Fricción
filas = [(285, 110), (245, 220), (205, 340), (165, 460)]
capa = svg(
    "".join(flecha(f"f-l{i}", 600, y, 40, y, "var(--cyan)", 6) for i, y in enumerate((80, 122)))
    + txt(20, 44, "CORRIENTE LIBRE", "var(--cyan)", id_="f-cl")
    + "".join(flecha(f"f-a{i}", 600, y, 600 - n, y, "var(--amber)", 6) for i, (y, n) in enumerate(filas))
    + '<g id="f-mo">' + "".join(f'<circle cx="{x}" cy="324" r="9" fill="var(--coral)" />' for x in range(240, 620, 36)) + "</g>"
    + '<rect x="0" y="338" width="640" height="82" fill="#5b7894" />' + txt(320, 390, "PIEL DEL AVIÓN", "var(--ground)", "middle")
    + '<path id="f-br" d="M612 160 L624 160 L624 334 L612 334" fill="none" stroke="var(--ink)" stroke-width="4" />'
    + txt(20, 300, "CAPA LÍMITE", "var(--ink)", id_="f-ct") + txt(20, 250, "≈ 1 NAIPE", "var(--amber)", id_="f-na"))
tam = svg(avion_lateral("f-pe", 160, 120, s=0.5) + avion_lateral("f-gr", 450, 110, s=1.25)
          + barra("f-b1", 160, 350, 35, "var(--green)", "PEQUEÑO", 110, False)
          + barra("f-b2", 450, 350, 160, "var(--red)", "TRANSPORTE", 110, False))
escenas.append(carta(
    "friccion", "f", "PÁG. 4-3 · SKIN FRICTION", "Fricción",
    {"cap": "capa-0.1", "pel": "película-0.1", "mol": "moléculas-0.1", "no": "mueven-0.2", "mas": "rápido-0.8", "lib": "libre-0.4",
     "sub": "subsónica-0.1", "nai": "naipe-0.3", "des": "deslizarse-0.1", "vis": "viscosidad-0.1", "peq": "pequeño-0.5", "gra": "grande-0.2"},
    [Toma("0", P43, zona(R43, 312, 396), zmax=2.4, marcas=[("T.cap", P43.caja("layer of air called a boundary layer.")),
                                                            ("T.pel", P43.caja("is a thin", n=1), "cyan")])],
    notas=[("T.cap", "cyan", "CAPA LÍMITE", "Película <b>delgada</b> de aire sobre toda la superficie."),
           ("T.mol", "coral", "PEGADAS A LA PIEL", "Velocidad <b>cero</b> respecto al avión."),
           ("T.mas", "amber", "CADA CAPA, MÁS RÁPIDA", "Hasta llegar a la <b>corriente libre</b>."),
           ("T.sub", "amber", "VELOCIDAD SUBSÓNICA", "Grosor de <b>un naipe</b>, más o menos."),
           ("T.des", "red", "LA VISCOSIDAD FRENA", "Las capas se <b>deslizan</b> unas sobre otras."),
           ("T.peq", "green", "AVIÓN PEQUEÑO: POCA", "Transporte grande: <b>considerable</b>.")],
    fuente=F43,
    paneles=[("f-dib", capa, "T.mol-0.3", None), ("f-tam", tam, "T.peq-0.3", None)],
    extra_js=['tl.to("#f-dib svg", { opacity: 0, duration: 0.3 }, T.peq);', ver("#f-mo", "T.mol"), ver("#f-ct", "T.no+0.8"), ver("#f-br", "T.no+0.8"), ver("#f-na", "T.nai"),
              'tl.from(["#f-a0", "#f-a1", "#f-a2", "#f-a3"], { scaleX: 0, svgOrigin: "600 0", opacity: 0, duration: 0.6, stagger: 0.4 }, T.mas-1.2);',
              'tl.from(["#f-l0", "#f-l1"], { scaleX: 0, svgOrigin: "600 0", opacity: 0, duration: 0.6 }, T.lib);', ver("#f-cl", "T.lib"),
              'tl.fromTo(["#f-a0", "#f-a1", "#f-a2", "#f-a3"], { x: 0 }, { x: -24, duration: 0.5, stagger: 0.12, yoyo: true, repeat: 3, immediateRender: false }, T.des);',
              'tl.from("#f-b1", { scaleY: 0, svgOrigin: "160 350", duration: 0.6 }, T.peq);',
              'tl.from("#f-b2", { scaleY: 0, svgOrigin: "450 350", duration: 0.9 }, T.gra);',
              'tl.set("#f-gr", { opacity: 0.35 }, 0);', 'tl.to("#f-gr", { opacity: 1, duration: 0.4 }, T.gra);'],
))

# 4) Interferencia
inter = svg(
    flujo("n-fa", [f"M640 {y} L0 {y}" for y in (55, 105, 155, 205)])
    + flujo("n-ff", ["M640 285 L0 285"], "var(--green)") + flujo("n-fb", ["M640 408 L0 408"], "var(--green)")
    + '<path d="M290 305 L410 305 L375 20 L315 20 Z" fill="#5b7894" stroke="var(--ink)" stroke-width="3" />'
    + '<path d="M20 345 Q60 305 160 302 L540 302 Q610 310 630 345 Q610 385 540 390 L160 390 Q60 385 20 345 Z" fill="var(--ink)" />'
    + txt(345, 130, "ALA", "var(--ink)", "middle") + txt(340, 357, "FUSELAJE", "var(--ground)", "middle")
    + '<circle id="n-ra" cx="300" cy="290" r="46" fill="none" stroke="var(--amber)" stroke-width="5" />'
    + '<g id="n-re">' + remolino("n-r1", 250, 270, 24) + remolino("n-r2", 190, 245, 18) + remolino("n-r3", 140, 272, 14) + "</g>")
suma = svg('<g id="n-s1"><rect x="120" y="200" width="120" height="75" fill="var(--cyan)" /><rect x="120" y="275" width="120" height="75" fill="var(--green)" />'
           + txt(180, 246, "ALA", "var(--ground)", "middle") + txt(180, 322, "FUSEL.", "var(--ground)", "middle") + "</g>"
           + txt(180, 386, "POR SEPARADO", "var(--ink)", "middle") + txt(340, 240, "&lt;", "var(--amber)", "middle")
           + barra("n-s2", 470, 350, 260, "var(--coral)", "JUNTAS", 120, False))
escenas.append(carta(
    "interferencia", "n", "PÁG. 4-3 · INTERFERENCE", "Interferencia",
    {"cho": "chocan-0.1", "ala": "ala-0.2", "fus": "fuselaje-0.2", "rai": "raíz-0.2", "rem": "remolinos-0.3", "may": "mayor-0.2",
     "sum": "mayor-0.6", "ext": "pasa-0.1"},
    [Toma("0", P43, zona(R43, 552, 686), zmax=2.4, marcas=[("T.cho", P43.caja("collision of airstreams")),
                                                            ("T.ext", P43.caja("items are placed on an aircraft."), "cyan")])],
    notas=[("T.cho", "cyan", "CHOQUE DE CORRIENTES", "Ala y fuselaje se encuentran en la <b>raíz del ala</b>."),
           ("T.rem", "coral", "REMOLINOS", "El flujo deja de ser <b>suave</b>."),
           ("T.sum", "amber", "JUNTAS FRENAN MÁS", "El total es <b>mayor que la suma</b> por separado."),
           ("T.ext", "cyan", "EQUIPOS EXTERNOS", "Ocurre <b>lo mismo</b>.")],
    fuente=F43,
    paneles=[("n-dib", inter, "T.ala-0.5", None), ("n-sum", suma, "T.sum", None)],
    extra_js=['tl.to("#n-dib svg", { opacity: 0, duration: 0.3 }, T.sum+0.3);', corre("n-fa", "T.ala-0.5", 8), corre("n-ff", "T.ala-0.5", 8), corre("n-fb", "T.ala-0.5", 8),
              ver("#n-ra", "T.rai"), ver("#n-re", "T.rem"), gira("n-r1", 250, 270, "T.rem", 4, -1), gira("n-r2", 190, 245, "T.rem", 4, -1),
              gira("n-r3", 140, 272, "T.rem", 4, -1),
              'tl.from("#n-s2", { scaleY: 0, svgOrigin: "470 350", duration: 0.8 }, T.may+0.2);'],
))


# 5) Forma
def simetrico(cy, f):
    return [f(cy, -1), f(cy, 1)]


D, G = 108, 312
disco = (simetrico(D, lambda c, s: f"M640 {c + s * 72} C520 {c + s * 72} 440 {c + s * 88} 380 {c + s * 90} C280 {c + s * 92} 150 {c + s * 80} 0 {c + s * 78}")
         + simetrico(D, lambda c, s: f"M640 {c + s * 34} C500 {c + s * 34} 430 {c + s * 40} 385 {c + s * 72} C350 {c + s * 74} 320 {c + s * 66} 300 {c + s * 56}"))
gota = (simetrico(G, lambda c, s: f"M640 {c + s * 72} C520 {c + s * 72} 460 {c + s * 84} 390 {c + s * 84} C300 {c + s * 82} 180 {c + s * 34} 0 {c + s * 30}")
        + simetrico(G, lambda c, s: f"M640 {c + s * 34} C520 {c + s * 34} 460 {c + s * 60} 390 {c + s * 62} C310 {c + s * 60} 200 {c + s * 12} 0 {c + s * 10}"))
forma = svg(
    f'<g id="o-d">' + flujo("o-fd", disco) + f'<ellipse cx="380" cy="{D}" rx="11" ry="60" fill="var(--ink)" />' + txt(625, D + 10, "DISCO", "var(--ink)", "end") + "</g>"
    + '<g id="o-re">' + remolino("o-r1", 310, D - 26, 24) + remolino("o-r2", 310, D + 30, 24) + remolino("o-r3", 256, D + 2, 17) + "</g>"
    + txt(16, D + 10, "BAJA PRESIÓN", "var(--red)", id_="o-bp")
    + f'<g id="o-g">' + flujo("o-fg", gota, "var(--green)")
    + f'<path d="M430 {G} C430 {G - 55} 330 {G - 50} 190 {G} C330 {G + 50} 430 {G + 55} 430 {G} Z" fill="var(--ink)" />'
    + txt(625, G + 10, "GOTA", "var(--ink)", "end") + txt(16, 398, "FLUJO SUAVE", "var(--green)") + "</g>")
escenas.append(carta(
    "forma", "o", "PÁG. 4-4 · FORM DRAG", "Forma",
    {"ini": "forma-0.1", "sil": "silueta-0.3", "dis": "disco-0.3", "rom": "rompe-0.2", "pre": "presión-0.4", "car": "carenados-0.2", "got": "gota-0.5"},
    [Toma("0", P44, (30, 52, 282, 186), zmax=2.4, marcas=[("T.ini", P44.caja("Form drag is the drag created because of the shape of a"))])],
    notas=[("T.ini", "cyan", "DEPENDE DE LA SILUETA", "La forma de cada <b>componente</b>."),
           ("T.rom", "red", "EL FLUJO SE ROMPE", "Turbulencia y <b>menos presión</b> detrás: frena."),
           ("T.car", "green", "CARENADOS EN GOTA", "<b>Menos</b> turbulencia y menos resistencia.")],
    fuente=F44,
    paneles=[("o-dib", forma, "T.dis-0.5", None)],
    extra_js=[corre("o-fd", "T.dis-0.5", 11), corre("o-fg", "T.dis-0.5", 11), ver("#o-re", "T.rom"), ver("#o-bp", "T.pre"),
              gira("o-r1", 310, D - 26, "T.rom", 8, -1), gira("o-r2", 310, D + 30, "T.rom", 8, 1), gira("o-r3", 256, D + 2, "T.rom", 8, -1),
              ver("#o-g", "T.car-0.3"), 'tl.to(["#o-d", "#o-re", "#o-bp"], { opacity: 0.45, duration: 0.5 }, T.got);'],
))

# 6) Balance
bal = svg(
    avion_lateral("b-av", 320, 210, s=1.1)
    + '<g id="b-gL">' + flecha("b-L", 345, 200, 345, 40, "var(--green)") + txt(368, 72, "SUSTENTACIÓN", "var(--green)") + "</g>"
    + '<g id="b-gW">' + flecha("b-W", 312, 222, 312, 335, "var(--red)") + txt(332, 320, "PESO REAL", "var(--red)") + "</g>"
    + '<g id="b-gC">' + flecha("b-C", 200, 216, 200, 335, "var(--coral)") + txt(200, 380, "FUERZA DE COLA", "var(--coral)", "middle") + "</g>"
    + '<g id="b-gT">' + flecha("b-T", 460, 210, 620, 210, "var(--cyan)") + txt(550, 180, "EMPUJE", "var(--cyan)", "middle") + "</g>"
    + '<g id="b-gD">' + flecha("b-D", 172, 210, 30, 210, "var(--amber)") + txt(16, 140, "RESISTENCIA", "var(--amber)") + "</g>")
escenas.append(carta(
    "balance", "b", "PÁG. 4-4 · LIFT, WEIGHT", "Balance",
    {"ini": "ahora-0.1", "sus": "sustentación-0.1", "pes": "peso-0.1", "rea": "real-0.2", "col": "cola-0.2", "emp": "empuje-0.1",
     "res": "resistencia-0.1", "vel": "velocidad-0.1", "ins": "entender-0.1"},
    [Toma("0", P44, (30, 190, 282, 286), zmax=2.4, marcas=[("T.sus", P44.caja("Total lift must overcome the total weight"), "green")])],
    notas=[("T.sus", "green", "SUSTENTACIÓN TOTAL", "Vence al <b>peso total</b>: peso real + fuerza de la cola."),
           ("T.emp", "cyan", "EMPUJE", "Vence a <b>toda la resistencia</b> y te da velocidad."),
           ("T.ins", "amber", "PARA QUÉ SIRVE", "Interpretar bien tus <b>instrumentos</b>.")],
    fuente=F44,
    paneles=[("b-dib", bal, "T.rea-0.6", None)],
    extra_js=[ver("#b-gL", "T.rea-0.6"), ver("#b-gW", "T.rea"), ver("#b-gC", "T.col"), ver("#b-gT", "T.emp"), ver("#b-gD", "T.res"),
              'tl.fromTo(["#b-T"], { x: 0 }, { x: 12, duration: 0.35, yoyo: true, repeat: 3, immediateRender: false }, T.vel);'],
))

# 7) Repaso
rep = (f'<rect x="0" y="0" width="640" height="340" fill="{BG}" />' + txt(24, 140, "VELOCIDAD", "var(--green)")
       + flecha("k-v", 24, 175, 190, 175, "var(--green)", 10)
       + barra("k-i", 340, 280, 230, "var(--cyan)", "INDUCIDA", 100) + barra("k-p", 530, 280, 230, "var(--magenta)", "PARÁSITA", 100))
escenas.append(contenido(
    "repaso", "k", "REPASO", "Recuerda",
    {"ini": "recuerda-0.1", "vel": "velocidad-0.3", "ind": "inducida-0.4", "pas": "parásita-0.4"},
    [{"kind": "panel", "svg": rep}],
    [("MÁS VELOCIDAD", "green", "<b>Menos</b> inducida y <b>más</b> parásita.", "T.vel")],
    steps=[("raw", pon("k-i", 340, 280, 0.95)), ("raw", pon("k-p", 530, 280, 0.2)),
           ("raw", 'tl.set("#k-v", { scaleX: 0.4, svgOrigin: "24 175" }, 0);'), ("raw", estira("#k-v", "24 175", 1, "T.vel")),
           ("raw", sube("k-i", 340, 280, 0.2, "T.ind")), ("raw", sube("k-p", 530, 280, 0.95, "T.pas"))],
))

escenas.append(cierre("51", "Las leyes de Newton",
    f'        <rect x="20" y="10" width="600" height="120" rx="12" fill="var(--panel)" stroke="var(--amber)" stroke-width="4" />\n'
    f'        {flecha("c-f", 60, 70, 230, 70, "var(--amber)", 10)}\n        {txt(300, 80, "F = m · a", "var(--amber)")}', "leyes-0.1"))

montar(EP, "50", "Aerodinámica", escenas)
print("EP50 escenas:", [e[0] for e in escenas])
