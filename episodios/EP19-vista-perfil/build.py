"""Genera las escenas del EP19 con tools/escena.py y tools/carta.py. Ejecutar desde la raíz: python episodios/EP19-vista-perfil/build.py"""
import sys
sys.path.insert(0, "tools")
from escena import gancho, cierre, montar
from carta import Pagina, Toma, carta

EP = "episodios/EP19-vista-perfil"
M = 'font-family="JetBrains Mono, monospace" font-weight="700"'

escenas = []

escenas.append(gancho(
    "19", "Vista de perfil", "Senda · FAF · Altitudes · VDA",
    f"""          <rect x="0" y="0" width="640" height="340" fill="#ffffff" />
          <path d="M40 80 L200 80 L560 260 L620 260" stroke="var(--chart-ink)" stroke-width="6" fill="none" />
          <path d="M200 80 l-8 -14 l16 0 Z M188 92 l24 -24 M188 68 l24 24" stroke="var(--chart-ink)" stroke-width="4" />
          <polygon points="420,180 560,255 560,265 400,200" fill="#9aa4ad" opacity="0.6" />
          <text x="60" y="64" {M} font-size="34" fill="var(--chart-ink)">4000</text>
          <line x1="60" y1="72" x2="140" y2="72" stroke="var(--chart-ink)" stroke-width="3" />
          <text x="420" y="320" {M} font-size="30" fill="#5b5b57">GS 3.00°</text>
          <path d="M600 258 q20 -40 10 -90" stroke="var(--chart-ink)" stroke-width="3" stroke-dasharray="4 6" fill="none" />""",
    "Cap. 1 · The Profile View · pág. 1-21 a 1-23",
    {"carta": "altitud-0.1", "ep": "episodio-0.05", "sub": "vista-0.1"},
))

AV = Pagina(EP, "il35", "referencias/cartas-2612/KAVL-05061il35.pdf")
LEG = Pagina(EP, "leyenda", "referencias/cartas-2612/TPP-frntmatter.pdf", 12)
c, l = AV.caja, LEG.caja
F_AV = "KAVL · d-TPP 2612"
F_LEG = "Leyenda TPP · 2612"
PERF = (128, 398, 372, 490)          # vista de perfil KAVL
GS = (196, 400, 370, 490)
MISS = (128, 398, 224, 436)          # iconos de frustrada
NV = (18, 364, 242, 448)             # leyenda: no precisión con MDA
RN = (150, 290, 350, 356)            # leyenda: RNAV con VDP
ALT = (230, 440, 370, 484)           # leyenda: altitudes
VDA = (22, 382, 142, 428)

# 1) Qué muestra el perfil
escenas.append(carta(
    "perfil", "p", "VISTA DE PERFIL", "El perfil",
    {"ini": "perfil@1-0.1", "lado": "lado-0.1", "alt": "altitudes-0.1", "rum": "rumbos-0.1", "dis": "distancias-0.1",
     "fij": "fijos-0.1", "pt": "mínima-0.1", "fru": "frustrada-0.1", "esc": "escala-0.1"},
    [Toma("0", AV),
     Toma("T.lado", AV, PERF, marcas=[("T.alt", AV.une(c("4000", clip=PERF), c("4000", clip=(255, 455, 280, 470)))),
                                         ("T.rum", AV.une(c("167", clip=PERF), c("347", clip=(298, 444, 316, 455))), "cyan"),
                                         ("T.dis", AV.une(c("2.5 NM"), c("4.2 NM")), "cyan"),
                                         ("T.fij", AV.une(c("UMUXE", clip=PERF), c("NURUE", clip=PERF)), "magenta"),
                                         ("T.pt", AV.une(c("One Minute"), c("6600", clip=PERF), c("5100", clip=PERF))),
                                         ("T.fru", (130, 440, 168, 480), "red")])],
    [("T.ini", "cyan", "PROFILE VIEW · KAVL ILS 35", "El procedimiento <b>visto de lado</b>."),
     ("T.alt", "amber", "LO QUE MUESTRA", "Altitudes, rumbos, distancias y <b>fijos</b>."),
     ("T.pt", "green", "PT O ESPERA", "Aquí: espera de <b>1 minuto</b> en lugar de PT."),
     ("T.esc", "red", "OJO", "El perfil <b>no está a escala</b>.")],
    fuente=F_AV,
))

# 2) Senda de planeo: intercepción (zigzag), FAF, GS y TCH
escenas.append(carta(
    "senda", "s", "APROXIMACIÓN DE PRECISIÓN", "La senda",
    {"ini": "precisión-0.1", "zig": "zigzag-0.1", "min": "mínima@1-0.1", "cru": "cruzar-0.1", "ash": "asheville-0.1",
     "cua": "cuatro-0.1", "gra": "grados-0.1", "umb": "umbral-0.1"},
    [Toma("0", AV),
     Toma("T.ini+0.8", AV, GS, marcas=[("T.zig", (245, 446, 280, 468)),
                                       ("T.cru", (236, 438, 250, 456), "magenta"),
                                       ("T.cua", c("4000", clip=(255, 455, 280, 470))),
                                       ("T.gra", c("GS 3.00"), "green"),
                                       ("T.umb", c("TCH 56"), "green")])],
    [("T.ini", "green", "INTERCEPCIÓN DE LA SENDA", "Número + <b>línea en zigzag</b>."),
     ("T.min", "amber", "ALTITUD MÍNIMA", "Para interceptar la GS tras el viraje."),
     ("T.cru", "magenta", "SIN SENDA", "También mínima para <b>cruzar el FAF</b> si la GS no funciona o no se usa."),
     ("T.ash", "green", "KAVL ILS 35", "<b>4000</b> ft · GS <b>3.00°</b> · TCH <b>56</b> ft.")],
    fuente=F_AV,
))

# 3) No precisión: FAF (cruz de malta), fijos de escalón y VDP (leyenda TPP)
escenas.append(carta(
    "faf", "f", "APROXIMACIÓN DE NO PRECISIÓN", "FAF y escalones",
    {"ini": "precisión-0.1", "mal": "malta-0.1", "esc": "escalón-0.1", "obs": "obstáculo-0.1", "ide": "identificarlo-0.1",
     "vdp": "descenso@2-0.6", "tri": "triángulo-0.1"},
    [Toma("0", LEG),
     Toma("T.ini+0.6", LEG, NV, marcas=[("T.mal", (163, 395, 179, 410), "magenta"),
                                        ("T.esc", (114, 393, 131, 434)),
                                        ("T.ide", l("2400", clip=NV), "red")]),
     Toma("T.vdp", LEG, RN, marcas=[("T.vdp+0.8", l("Visual Descent Point (VDP)", clip=RN), "green"),
                                    ("T.tri", (262, 326, 288, 346), "red")])],
    [("T.ini", "magenta", "FAF · CRUZ DE MALTA", "Ahí empieza el <b>segmento final</b>."),
     ("T.esc", "amber", "FIJO DE ESCALÓN", "Línea discontinua: <b>bajas más</b> tras el obstáculo."),
     ("T.ide", "red", "SI NO LO IDENTIFICAS", "Su altitud pasa a ser tu <b>MDA</b>."),
     ("T.vdp", "green", "VDP · DESCENSO VISUAL", "Descenso normal a la pista <b>con referencias visuales</b>."),
     ("T.tri", "red", "ACTUALIZACIÓN", "Hoy el VDP es un <b>triángulo negro</b> (el manual dice “V”).")],
    fuente=F_LEG,
))

# 4) Rayas de las altitudes
escenas.append(carta(
    "alturas", "a", "ALTITUDES DEL PERFIL", "Las rayas",
    {"ini": "rayas-0.1", "sub": "subrayada-0.1", "arr": "arriba-0.1", "dos": "dos-0.1", "blo": "bloque-0.1", "rec": "recomendada-0.1"},
    [Toma("0", LEG),
     Toma("T.ini+0.5", LEG, ALT, marcas=[("T.sub", LEG.une(l("2500"), l("Minimum Altitude"))),
                                         ("T.arr", LEG.une(l("4300"), l("Maximum Altitude")), "cyan"),
                                         ("T.dos", LEG.une(l("5500"), l("Mandatory Altitude")), "red"),
                                         ("T.blo", LEG.une(l("5000"), l("3000", clip=(300, 468, 318, 476)), l("Mandatory Block")), "magenta"),
                                         ("T.rec", LEG.une(l("3000", clip=(300, 451, 318, 459)), l("Recommended")), "green")])],
    [("T.sub", "amber", "SUBRAYADA", "<b>Mínima</b>: a esa altitud o más arriba."),
     ("T.arr", "cyan", "RAYA ARRIBA", "<b>Máxima</b>: a esa altitud o más abajo."),
     ("T.dos", "red", "LAS DOS RAYAS", "<b>Obligatoria</b>: exactamente esa altitud."),
     ("T.blo", "magenta", "BLOQUE OBLIGATORIO", "Entre los <b>dos números</b>."),
     ("T.rec", "green", "SIN RAYAS", "Solo <b>recomendada</b>.")],
    fuente=F_LEG,
))

# 5) VDA
escenas.append(carta(
    "vda", "v", "ÁNGULO VERTICAL DE DESCENSO", "El VDA",
    {"ini": "precisión-0.1", "ang": "ángulo-0.1", "est": "estabilizado-0.1", "umb": "umbral-0.1"},
    [Toma("0", LEG),
     Toma("T.ini+0.5", LEG, VDA, marcas=[("T.ang", LEG.une(l("Vertical Descent", clip=VDA), l("2.93"))),
                                         ("T.umb", (98, 410, 120, 418), "cyan")])],
    [("T.ini", "amber", "VDA · NO PRECISIÓN", "Descenso <b>estabilizado</b> del FAF o escalón al <b>TCH</b>."),
     ("T.umb", "cyan", "EJEMPLO DE LA LEYENDA", "VDA <b>2.93°</b> · TCH <b>50</b>.")],
    fuente=F_LEG,
))

# 6) Iconos de la frustrada en KAVL
escenas.append(carta(
    "frustrada", "m", "APROXIMACIÓN FRUSTRADA", "La frustrada",
    {"ini": "iconos-0.1", "ash": "asheville-0.1", "dos": "dos-0.1", "vir": "viras-0.1", "seis": "seis-0.1", "esp": "espera-0.1"},
    [Toma("0", AV),
     Toma("T.ini+0.5", AV, MISS, marcas=[("T.dos", c("2700", clip=MISS)),
                                         ("T.vir", AV.une(c("hdg"), c("020", clip=MISS)), "cyan"),
                                         ("T.seis", c("6800", clip=MISS)),
                                         ("T.esp", AV.une(c("JUNOE", clip=MISS), c("R-313", clip=MISS)), "magenta")])],
    [("T.ini", "red", "ICONOS EN EL PERFIL", "Qué hacer en el <b>MAP</b>."),
     ("T.dos", "amber", "KAVL ILS 35", "Sube a <b>2700</b>, viraje ascendente a la derecha a <b>6800</b>, rumbo 020°."),
     ("T.esp", "magenta", "HACIA LA ESPERA", "SUG <b>R-313</b> hasta <b>JUNOE</b>.")],
    fuente=F_AV,
))

escenas.append(cierre("20", "Mínimos de aterrizaje",
    f"""        <rect x="20" y="10" width="600" height="120" fill="#ffffff" stroke="var(--green)" stroke-width="4" />
        <text x="320" y="62" text-anchor="middle" {M} font-size="34" fill="var(--chart-ink)">S-ILS 35</text>
        <text x="320" y="110" text-anchor="middle" {M} font-size="34" fill="var(--chart-ink)">2360/24</text>""", "mínimos-0.1"))

montar(EP, "19", "VISTA DE PERFIL", escenas)
print("EP19 escenas:", [e[0] for e in escenas])
