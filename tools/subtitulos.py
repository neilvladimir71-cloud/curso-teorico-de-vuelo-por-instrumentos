"""Genera compositions/subtitulos.html (subtítulos quemados) a partir de narracion.tiempos.json.

Uso:  python tools/subtitulos.py episodios/EP01-introduccion [--sin cta]

- Agrupa palabras en frases de hasta 5 palabras (corta en pausas >= 0,15 s y entre escenas).
- Convierte la pronunciación fonética del guion a la forma escrita (i efe erre -> IFR, cincuenta -> 50).
- La palabra que se está diciendo se resalta en ámbar.
"""

import html
import json
import re
import sys
from pathlib import Path

# Secuencias fonéticas -> texto en pantalla (las más largas primero)
SUSTITUCIONES = [
    ("uve doscientos ochenta y siete cuatrocientos noventa y cinco quinientos", "V287-495-500"),
    ("asterisco tres mil cuatrocientos", "*3400"),
    ("letra uve", "letra V"),
    ("episodio cincuenta y nueve", "episodio 59"),
    ("a cien nudos", "A 100 nudos"),
    ("seis coma cinco grados por segundo", "6.5° por segundo"),
    ("unos mil quinientos pies", "unos 1,500 ft"),
    ("a doscientos nudos", "A 200 nudos"),
    ("tres coma dos grados por segundo", "3.2° por segundo"),
    ("unos seis mil quinientos pies", "unos 6,500 ft"),
    ("ciento cincuenta nudos", "150 nudos"),
    ("quince grados de inclinación", "15° de inclinación"),
    ("unos ocho mil pies", "unos 8,000 ft"),
    ("a unos dos mil", "a unos 2,000"),
    ("súmale siete", "súmale 7"),
    ("a noventa nudos", "A 90 nudos"),
    ("nueve más siete", "9 más 7"),
    ("dieciséis grados", "16°"),
    ("más siete", "más 7"),
    ("episodio cincuenta y ocho", "episodio 58"),
    ("episodio cincuenta y cuatro", "episodio 54"),
    ("episodio cincuenta y cinco", "episodio 55"),
    ("entre el ochenta y el ochenta y ocho por ciento", "entre el 80 y el 88 %"),
    ("ciento sesenta caballos", "160 hp"),
    ("ciento veintiocho caballos", "128 hp"),
    ("el punto uno", "el punto 1"),
    ("el punto dos", "el punto 2"),
    ("quince grados celsius", "15 °C"),
    ("veinte barra doce", "20/12"),
    ("quince menos seis", "15 − 6"),
    ("quince menos diez", "15 − 10"),
    ("dos grados por cada mil pies", "2 °C por cada 1,000 ft"),
    ("menos dos por cada mil pies", "menos 2 °C por cada 1,000 ft"),
    ("a cinco mil pies", "a 5,000 ft"),
    ("a tres mil pies", "a 3,000 ft"),
    ("cinco grados", "5 °C"),
    ("veinte grados de temperatura y doce", "20 °C de temperatura y 12 °C"),
    ("ciento veinte pies de altitud", "120 ft de altitud"),
    ("métar", "METAR"),
    ("dos grados de ángulo de ataque", "2° de ángulo de ataque"),
    ("once grados de ángulo de ataque", "11° de ángulo de ataque"),
    ("veinte grados de ángulo de ataque", "20° de ángulo de ataque"),
    ("uno coma cinco", "1.5"),
    ("episodio cincuenta y tres", "episodio 53"),
    ("cuatro mil trescientos veinte pies", "4,320 ft"),
    ("mil trescientos veinte pies", "1,320 ft"),
    ("ciento veinte pies por cada grado celsius", "120 ft por cada °C"),
    ("ciento veinte pies por cada grado", "120 ft por cada °C"),
    ("once por ciento veinte", "11 × 120"),
    ("tres mil pies de altitud", "3,000 ft de altitud"),
    ("a los tres mil", "a los 3,000"),
    ("quince grados", "15 °C"),
    ("nueve grados", "9 °C"),
    ("veinte grados", "20 °C"),
    ("once grados", "11 °C"),
    ("más de mil pies", "más de 1,000 ft"),
    ("carta de coc", "carta de Koch"),
    ("episodio cincuenta y dos", "episodio 52"),
    ("primeros dieciocho mil pies", "primeros 18,000 ft"),
    ("desde dieciocho mil pies", "desde 18,000 ft"),
    ("setenta y ocho por ciento", "78 %"),
    ("veintiuno por ciento", "21 %"),
    ("uno por ciento", "1 %"),
    ("catorce punto siete libras", "14.7 lb"),
    ("más de mil millas", "más de 1,000 millas"),
    ("sesenta mil pies", "60,000 ft"),
    ("dos grados cada mil pies", "2 °C cada 1,000 ft"),
    ("cada mil pies", "cada 1,000 ft"),
    ("un grado o menos", "1 °C o menos"),
    ("i ese a", "ISA"),
    ("veintinueve punto noventa y dos pulgadas de mercurio", '29.92 "Hg'),
    ("veintinueve punto noventa y dos", "29.92"),
    ("diecinueve punto noventa y dos pulgadas", '19.92 "Hg'),
    ("quince grados celsius", "15 °C"),
    ("quince grados", "15 °C"),
    ("menos cinco grados", "−5 °C"),
    ("baja dos grados", "baja 2 °C"),
    ("y dos grados menos", "y 2 °C menos"),
    ("dos mil libras", "2,000 lb"),
    ("trescientos caballos de fuerza", "300 hp"),
    ("ciento cincuenta", "150 hp"),
    ("episodio cincuenta y uno", "episodio 51"),
    ("cincuenta y uno", "51"),
    ("junto a la ce", "junto a la C"),
    ("junto a la erre", "junto a la R"),
    ("junto a la efe", "junto a la F"),
    ("y la te la", "y la T la"),
    ("uno ochocientos doble u equis brif", "1-800-WX-BRIEF"),
    ("chart supplement", "Chart Supplement"),
    ("charli", "Charlie"),
    ("náiner", "NINER"),
    ("episodio veinticinco", "episodio 25"),
    ("episodio veintiséis", "episodio 26"),
    ("episodio veintisiete", "episodio 27"),
    ("episodio veintiocho", "episodio 28"),
    ("episodio veintinueve", "episodio 29"),
    ("episodio treinta y cuatro", "episodio 34"),
    ("episodio treinta y cinco", "episodio 35"),
    ("episodio treinta y seis", "episodio 36"),
    ("episodio treinta y siete", "episodio 37"),
    ("episodio treinta y ocho", "episodio 38"),
    ("episodio treinta y nueve", "episodio 39"),
    ("episodio cuarenta y uno", "episodio 41"),
    ("episodio cuarenta y dos", "episodio 42"),
    ("episodio cuarenta y tres", "episodio 43"),
    ("episodio cuarenta y cuatro", "episodio 44"),
    ("episodio cuarenta y cinco", "episodio 45"),
    ("episodio cuarenta y seis", "episodio 46"),
    ("episodio cuarenta y siete", "episodio 47"),
    ("episodio cuarenta y ocho", "episodio 48"),
    ("episodio cuarenta y nueve", "episodio 49"),
    ("episodio cincuenta", "episodio 50"),
    ("episodio cuarenta", "episodio 40"),
    ("setenta y cinco pies", "75 ft"),
    ("cinco mil pies", "5,000 ft"),
    ("veinte minutos", "20 minutos"),
    ("pe erre eme", "PRM"),
    ("ene te zeta", "NTZ"),
    ("cuatro mil trescientos pies", "4,300 ft"),
    ("no menos de tres mil", "no menos de 3,000"),
    ("cada un segundo", "cada 1 segundo"),
    ("treinta millas", "30 millas"),
    ("quince a veinte segundos", "15 a 20 segundos"),
    ("quince mil pies", "15,000 ft"),
    ("ele de a", "LDA"),
    ("episodio treinta y tres", "episodio 33"),
    ("seis mil pies por minuto", "6,000 ft por minuto"),
    ("parte noventa y uno punto tres", "parte 91.3"),
    ("seis datos", "6 datos"),
    ("episodio treinta y dos", "episodio 32"),
    ("veintiséis bé zeta", "26 dBZ"),
    ("bé zeta", "dBZ"),
    ("de veintiséis a cuarenta", "de 26 a 40"),
    ("de más de cuarenta a cincuenta", "de más de 40 a 50"),
    ("por encima de cincuenta", "por encima de 50"),
    ("decía treinta", "decía 30"),
    ("usa veintiséis", "usa 26"),
    ("dos mil doce", "2012"),
    ("warp", "WARP"),
    ("nexrad", "NEXRAD"),
    ("seis minutos", "6 minutos"),
    ("veinte millas", "20 millas"),
    ("episodio treinta y uno", "episodio 31"),
    ("episodio treinta", "episodio 30"),
    ("uno dos seis punto cinco", "126.5"),
    ("doscientos pies por milla náutica", "200 ft por milla náutica"),
    ("cuatrocientos pies", "400 ft"),
    ("un veintiochoavo de pulgada", "1/28 de pulgada"),
    ("ciento veinticinco millas", "125 millas"),
    ("dos millas", "2 millas"),
    ("a erre te ce ce", "ARTCC"),
    ("a erre ese erre", "ARSR"),
    ("eram", "ERAM"),
    ("dos mil quince", "2015"),
    ("letras hache", "letras H"),
    ("eme ese a uve doble", "MSAW"),
    ("a erre te ese", "ARTS"),
    ("estars", "STARS"),
    ("a ese erre tres", "ASR-3"),
    ("a ese erre nueve", "ASR-9"),
    ("a ese erre", "ASR"),
    ("menos veinte y más cinco grados celsius", "−20 °C y +5 °C"),
    ("dos minutos", "2 minutos"),
    ("nivel tres", "nivel 3"),
    ("tracon", "TRACON"),
    ("clase de", "clase D"),
    ("dos mil quinientos pies", "2,500 ft"),
    ("los quinientos superiores", "los 500 ft superiores"),
    ("treinta millas náuticas", "30 NM"),
    ("diez mil pies", "10,000 ft"),
    ("uno dos cero punto cuatro", "120.4"),
    ("eme uve a", "MVA"),
    ("las diez y diez", "las 10:10"),
    ("clase ge", "clase G"),
    ("treinta minutos", "30 minutos"),
    ("diez minutos", "10 minutos"),
    ("dos horas", "2 horas"),
    ("ce erre a efe y te", "C, R, A, F y T"),
    ("ese a ce", "SAC"),
    ("seattle dos", "SEATTLE TWO"),
    ("siete mil pies", "7000 ft"),
    ("ocho mil pies", "8000 ft"),
    ("dos mil pies", "2000 ft"),
    ("seis millas", "6 millas"),
    ("a setenta", "A, 70"),
    ("craft", "CRAFT"),
    ("erre nav pista tal", "RNAV RWY XX"),
    ("tres o cuatro", "tres o cuatro"),
    ("erre nav ge pe ese pista diecisiete", "RNAV (GPS) RWY 17"),
    ("dos mil trescientos sesenta y cuatro pies", "2364 ft"),
    ("dos mil novecientos sesenta", "2960"),
    ("dos mil ochocientos ochenta", "2880"),
    ("ele nav barra ve nav", "LNAV/VNAV"),
    ("cincuenta y cinco pies", "55 ft"),
    ("entre treinta y cincuenta", "entre 30 y 50"),
    ("apenas doscientos pies", "apenas 200 ft"),
    ("media milla", "½ milla"),
    ("eme de a", "MDA"),
    ("dice de a", "dice DA"),
    ("la de a", "la DA"),
    ("te ce hache", "TCH"),
    ("ge ele ese", "GLS"),
    ("ge bas", "GBAS"),
    ("uaas", "WAAS"),
    ("ele nav", "LNAV"),
    ("episodio veintidós", "episodio 22"),
    ("capítulo dos", "capítulo 2"),
    ("ciento dieciocho y ciento treinta y seis coma nueve siete cinco megahercios", "118.000 y 136.975 MHz"),
    ("ciento treinta y cuatro coma cinco siete cinco", "134.575"),
    ("ciento veintidós coma uno", "122.1"),
    ("setenta y cinco megahercios", "75 MHz"),
    ("veinticinco kilohercios", "25 kHz"),
    ("com uno", "COM1"),
    ("com dos", "COM2"),
    ("método craft", "método CRAFT"),
    ("episodio veintitrés", "episodio 23"),
    ("uno de enero de dos mil veinte", "1 de enero de 2020"),
    ("a de ese be out", "ADS-B Out"),
    ("clases a be y ce", "clases A, B y C"),
    ("treinta millas", "30 millas"),
    ("clase be", "clase B"),
    ("a ele te", "ALT"),
    ("modo ce", "Modo C"),
    ("ident", "IDENT"),
    ("episodio veinticuatro", "episodio 24"),
    ("dos tres seis cero barra veinticuatro", "2360/24"),
    ("tres dos cero cero guion uno y un cuarto", "3200-1¼"),
    ("dos mil trescientos sesenta pies", "2360 ft"),
    ("dos mil cuatrocientos pies", "2400 ft"),
    ("tres mil doscientos pies", "3200 ft"),
    ("tres minutos y cuarenta y ocho segundos", "3 min 48 s"),
    ("cinco coma siete millas náuticas", "5.7 NM"),
    ("dos mil ciento sesenta y cuatro pies", "2164 ft"),
    ("dos mil ciento cuarenta y uno", "2141"),
    ("primeros tres mil pies", "primeros 3000 ft"),
    ("seiscientos pies de techo y dos millas", "600 ft de techo y 2 SM"),
    ("ochocientos y dos", "800-2"),
    ("mil doscientos pies", "1200 ft"),
    ("doscientos pies por encima", "200 ft por encima"),
    ("uno coma tres veces", "1,3 veces"),
    ("noventa y un nudos", "91 kt"),
    ("noventa nudos", "90 kt"),
    ("un cuarto de milla", "¼ de milla"),
    ("categoría uno", "categoría I"),
    ("cincuenta y seis pies", "56 ft"),
    ("cuatro mil pies", "4000 ft"),
    ("dos mil setecientos", "2700"),
    ("seis mil ochocientos", "6800"),
    ("tres grados", "3°"),
    ("con ene a", "con NA"),
    ("con una a", "con una A"),
    ("una ele blanca", "una L blanca"),
    ("uve de pe", "VDP"),
    ("el vasi", "el VASI"),
    ("el papi", "el PAPI"),
    ("capítulo cuatro", "capítulo 4"),
    ("uve de a", "VDA"),
    ("episodio diecinueve", "episodio 19"),
    ("episodio veintiuno", "episodio 21"),
    ("episodio veinte", "episodio 20"),
    ("cuarenta y cinco y ciento ochenta grados", "45°/180°"),
    ("doscientos nudos de velocidad indicada", "200 KIAS"),
    ("veinticinco millas náuticas", "25 NM"),
    ("cinco millas náuticas", "5 NM"),
    ("seis millas náuticas", "6 NM"),
    ("diez millas náuticas", "10 NM"),
    ("i guion a uve ele", "I-AVL"),
    ("uve invertida", "V invertida"),
    ("categoría a", "categoría A"),
    ("episodio dieciséis", "episodio 16"),
    ("episodio diecisiete", "episodio 17"),
    ("episodio dieciocho", "episodio 18"),
    ("no pe te", "NoPT"),
    ("te a a", "TAA"),
    ("eme ese a", "MSA"),
    ("i a efe", "IAF"),
    ("forma de te", "forma de T"),
    ("la te básica", "la T básica"),
    ("veintidós millas náuticas", "22 NM"),
    ("forma de de", "forma de D"),
    ("día trescientos de dos mil cinco", "día 300 de 2005"),
    ("cero cinco tres cero cero", "05300"),
    ("día ciento noventa de dos mil veintiséis", "día 190 de 2026"),
    ("dos seis uno nueve cero", "26190"),
    ("doscientos pies por milla náutica", "200 pies por NM"),
    ("cuatrocientos pies por milla náutica", "400 pies por NM"),
    ("treinta y cinco pies", "35 pies"),
    ("cuatrocientos pies", "400 pies"),
    ("catorce ce efe erre", "14 CFR"),
    ("veintiocho días", "28 días"),
    ("treinta grados", "30°"),
    ("vor barra de eme e", "VOR/DME"),
    ("vor o ge pe ese", "VOR o GPS"),
    ("i ele ese zeta", "ILS Z"),
    ("a erre te ce ce", "ARTCC"),
    ("hache de jaiwas", "H de HIWAS"),
    ("te de tiweb", "T de TWEB"),
    ("efe ese ese", "FSS"),
    ("erre ce o", "RCO"),
    ("ce o pe", "COP"),
    ("e efe be", "EFB"),
    ("te pe pe", "TPP"),
    ("o de pe", "ODP"),
    ("no star", "NO STAR"),
    ("palabra to", "palabra TO"),
    ("triángulo con te", "triángulo con T"),
    ("uno con a", "uno con A"),
    ("a ene a", "A NA"),
    ("como vor a", "como VOR-A"),
    ("a blanca", "A blanca"),
    ("episodio doce", "episodio 12"),
    ("episodio trece", "episodio 13"),
    ("episodio catorce", "episodio 14"),
    ("episodio quince", "episodio 15"),
    ("asos", "ASOS"),
    ("awos", "AWOS"),
    ("jaiwas", "HIWAS"),
    ("efe i ese be", "FIS-B"),
    ("efas", "EFAS"),
    ("unicom", "UNICOM"),
    ("ele o a", "LOA"),
    ("tiweb", "TWEB"),
    ("terps", "TERPS"),
    ("copter", "COPTER"),
    ("sid", "SID"),
    ("star", "STAR"),
    ("dos o tres", "2 o 3"),
    ("episodio once", "episodio 11"),
    ("ene de be", "NDB"),
    ("tacan", "TACAN"),
    ("eme erre a", "MRA"),
    ("eme ce a", "MCA"),
    ("eme a a", "MAA"),
    ("eme e a", "MEA"),
    ("de eme e", "DME"),
    ("moca", "MOCA"),
    ("te de lado", "T de lado"),
    ("dos mil pies", "2000 pies"),
    ("mil pies", "1000 pies"),
    ("cincuenta y seis días", "56 días"),
    ("espacio clase ce o de", "espacio clase C o D"),
    ("con ce o de", "con C o D"),
    ("episodio nueve", "episodio 9"),
    ("episodio diez", "episodio 10"),
    ("oroca", "OROCA"),
    ("atis", "ATIS"),
    ("nivel de vuelo cuatro cinco cero", "FL 450"),
    ("nivel de vuelo dos nueve cero", "FL 290"),
    ("nivel de vuelo seis cero cero", "FL 600"),
    ("nivel de vuelo uno ocho cero", "FL 180"),
    ("nivel de vuelo cuatrocientos cincuenta", "FL 450"),
    ("nivel de vuelo doscientos noventa", "FL 290"),
    ("cuatro millas náuticas", "4 NM"),
    ("uve veintitrés", "V23"),
    ("jota doce", "J12"),
    ("con uve", "con V"),
    ("cu en", "Q en"),
    ("te en baja", "T en baja"),
    ("episodio siete", "episodio 7"),
    ("episodio ocho", "episodio 8"),
    ("te e ce", "TEC"),
    ("ene erre pe", "NRP"),
    ("doscientas millas", "200 millas"),
    ("erre cinco siete cero uno", "R-5701"),
    ("pe ciento veintitrés", "P-123"),
    ("doble u", "W"),
    ("con pe", "con P"),
    ("doscientos cincuenta", "250"),
    ("mil quinientos", "1500"),
    ("cuatro dígitos", "4 dígitos"),
    ("te efe erre", "TFR"),
    ("ene ese a", "NSA"),
    ("eme o a", "MOA"),
    ("uve erre", "VR"),
    ("i erre", "IR"),
    ("notam", "NOTAM"),
    ("con erre", "con R"),
    ("nivel de vuelo seiscientos", "FL 600"),
    ("catorce mil quinientos", "14 500"),
    ("dos mil quinientos", "2500"),
    ("dieciocho mil", "18 000"),
    ("setecientos", "700"),
    ("diez mil", "10 000"),
    ("cuatro mil", "4000"),
    ("mil doscientos", "1200"),
    ("doscientas cincuenta", "250"),
    ("capítulo uno", "capítulo 1"),
    ("episodio uno", "episodio 1"),
    ("episodio dos", "episodio 2"),
    ("episodio tres", "episodio 3"),
    ("episodio cuatro", "episodio 4"),
    ("ene a ese", "NAS"),
    ("figura tres ocho", "figura 3-8"),
    ("figura tres nueve", "figura 3-9"),
    ("figura cuatro tres", "figura 4-3"),
    ("treinta o cuarenta grados", "30° o 40°"),
    ("cuarenta y cinco grados", "45°"),
    ("cincuenta grados", "50°"),
    ("uno coma cinco G", "1,5 G"),
    ("noventa grados", "90°"),
    ("menos de tres millas", "menos de 3 millas"),
    ("efe a a", "FAA"),
    ("a i eme", "AIM"),
    ("erre nav", "RNAV"),
    ("ele pe uve", "LPV"),
    ("i efe erre", "IFR"),
    ("uve efe erre", "VFR"),
    ("de eme e", "DME"),
    ("i ele ese", "ILS"),
    ("ge pe ese", "GPS"),
    ("i pe ce", "IPC"),
    ("oaci", "OACI"),
    ("vor", "VOR"),
    ("cincuenta", "50"),
    ("doce", "12"),
    ("diez", "10"),
    ("cinco", "5"),
    ("cuarenta", "40"),
    ("quince", "15"),
    ("seis", "6"),
    ("tres", "3"),
]
MAX_PALABRAS = 5
PAUSA_CORTE = 0.15


def limpiar(t: str) -> str:
    return re.sub(r"[^\wáéíóúüñÁÉÍÓÚÜÑ]", "", t).lower()


def aplicar_sustituciones(palabras: list[dict]) -> list[dict]:
    out, i = [], 0
    while i < len(palabras):
        hecho = False
        for fon, esc in SUSTITUCIONES:
            n = len(fon.split())
            trozo = palabras[i : i + n]
            if len(trozo) == n and [limpiar(p["texto"]) for p in trozo] == fon.split() and len({p["escena"] for p in trozo}) == 1:
                cola = re.search(r"[^\wáéíóúüñÁÉÍÓÚÜÑ]+$", trozo[-1]["texto"])
                if cola and not esc.endswith(cola.group()):
                    esc = esc + cola.group()   # conserva la puntuación final (p. ej. "uno:" → "51:")
                out.append({"texto": esc, "inicio": trozo[0]["inicio"], "fin": trozo[-1]["fin"], "escena": trozo[0]["escena"]})
                i += n
                hecho = True
                break
        if not hecho:
            out.append(dict(palabras[i]))
            i += 1
    return out


def agrupar(palabras: list[dict]) -> list[list[dict]]:
    # 1) frases: cortes en pausas y cambios de escena
    frases, actual = [], []
    for p in palabras:
        if actual and (p["escena"] != actual[-1]["escena"] or p["inicio"] - actual[-1]["fin"] >= PAUSA_CORTE):
            frases.append(actual)
            actual = []
        actual.append(p)
    if actual:
        frases.append(actual)
    # 2) cada frase se reparte en trozos equilibrados de <= MAX_PALABRAS (sin palabras huérfanas)
    grupos = []
    for f in frases:
        n = -(-len(f) // MAX_PALABRAS)
        base, resto = divmod(len(f), n)
        i = 0
        for k in range(n):
            tam = base + (1 if k < resto else 0)
            grupos.append(f[i : i + tam])
            i += tam
    return grupos


def main() -> None:
    import argparse
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("episodio", type=Path)
    ap.add_argument("--sin", nargs="*", default=[], help="escenas sin subtítulos (su texto ya está en pantalla)")
    a = ap.parse_args()
    ep = a.episodio
    datos = json.loads((ep / "assets/audio/narracion.tiempos.json").read_text(encoding="utf-8"))
    palabras = [w for w in datos["palabras"] if w["escena"] not in a.sin]
    grupos = agrupar(aplicar_sustituciones(palabras))

    marcado, js = [], []
    for gi, g in enumerate(grupos):
        ini = max(0.1, g[0]["inicio"] - 0.08)
        sig = grupos[gi + 1][0]["inicio"] - 0.08 if gi + 1 < len(grupos) else g[-1]["fin"] + 0.6
        fin = min(g[-1]["fin"] + 0.5, sig)
        spans = " ".join(
            f'<span id="sb-w{gi}-{wi}" class="sb-w">{html.escape(w["texto"].rstrip("."))}</span>' for wi, w in enumerate(g)
        )
        marcado.append(f'    <div id="sb-g{gi}" class="sb-g"><span class="sb-t">{spans}</span></div>')
        js.append(f'    tl.set("#sb-g{gi}", {{ opacity: 1, visibility: "visible" }}, {ini:.3f});')
        for wi, w in enumerate(g):
            js.append(f'    tl.set("#sb-w{gi}-{wi}", {{ color: "#ffb020" }}, {w["inicio"]:.3f});')
            js.append(f'    tl.set("#sb-w{gi}-{wi}", {{ color: "#e9f1f5" }}, {max(w["fin"], w["inicio"] + 0.12):.3f});')
        js.append(f'    tl.to("#sb-g{gi}", {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, {fin - 0.1:.3f});')
        js.append(f'    tl.set("#sb-g{gi}", {{ opacity: 0, visibility: "hidden" }}, {fin:.3f});')

    salida = ep / "compositions" / "subtitulos.html"
    salida.write_text(
        f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    /* Franja de subtítulos: borde inferior en y=1240 (zona segura 9:16), x 140–780 */
    .sb-g {{
      position: absolute; left: 140px; width: 640px; bottom: 680px;
      text-align: center; opacity: 0; visibility: hidden; overflow: visible;
    }}
    .sb-t {{
      display: inline; padding: 6px 14px; line-height: 1.42;
      background: rgba(5, 8, 11, 0.72); box-decoration-break: clone; -webkit-box-decoration-break: clone;
      font-family: var(--font-body); font-weight: 700; font-size: 44px; color: var(--ink);
    }}
  </style>
  <div id="root" data-composition-id="subtitulos" data-width="1080" data-height="1920">
{chr(10).join(marcado)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
    window.__timelines["subtitulos"] = tl;
  </script>
</template>
""",
        encoding="utf-8",
    )
    print(f"OK {salida} ({len(grupos)} grupos)")
    for g in grupos:
        print(f"  {g[0]['inicio']:6.2f}  " + " ".join(w["texto"] for w in g))


if __name__ == "__main__":
    main()
