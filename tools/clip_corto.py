"""Clips cortos de mediodía (prueba aprobada por el usuario el 2026-12-20).

Un clip = un momento de 15–30 s recortado de un episodio YA RENDERIZADO (sin voz nueva, sin créditos), con:
  - ENTRADA OBLIGATORIA (Neil, 2026-12-22): una pregunta que entienda cualquiera, sin siglas, escrita grande desde el fotograma 0
    y dicha por Hernando, con el tema, "CLIP NN" y el dibujo ya hecho debajo. Se define en media/clips-voz/clips.json
    (pregunta, ambar = palabras en ámbar, tema, cuadro = [segundo del episodio, y0, y1 del recuadro]) y la voz en media/clips-voz/CNN.mp3.
    Sin esa entrada (solo el C01 salió así) queda el "CLIP NN" ámbar de 0,5 s,
  - el tramo del episodio tal cual (escenas, subtítulos y marca de agua del episodio),
  - tarjeta final de 3,5 s: "EPISODIO COMPLETO · EP NN en el perfil", emblema y cita FAA, con música suave.
Salida: renders/clips-mediodia/CNN-EPxx-slug.mp4 + CNN-EPxx-portada.jpg

Uso:
  python tools/clip_corto.py candidatos 08            → lista tramos de 15–28 s que empiezan y terminan en frase
  python tools/clip_corto.py hacer 01 08 41.6 66.6    → clip C01 del EP08 desde la palabra en 41,6 s hasta 66,6 s
                                                        (tiempos de narracion.tiempos.json, columnas inicio/fin)
  python tools/clip_corto.py hacer 03 07 40.44 67.29 tramo.mp4 38   → igual, pero la imagen sale de un tramo renderizado aparte
                                                        (hyperframes render --start 48 …; 38 = 48 − 10 s de portada)
"""
import json, re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sin_portada import fuente, insignia, AMBAR, FONDO, TINTA  # misma letra y colores que el "EP NN"

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / 'renders' / 'clips-mediodia'
OFF = 0.15          # la voz del render empieza ≈ 0,15 s después que en narracion.tiempos.json
PRE, POST = 0.25, 0.35
TARJETA = 3.5
CIAN = (0, 214, 230)


def episodio(ep):
    ep = f'{int(ep):02d}'
    carpeta = next((RAIZ / 'episodios').glob(f'EP{ep}-*'))
    render = next((RAIZ / 'renders').glob(f'EP{ep}-*.mp4'))
    tiempos = json.loads((carpeta / 'assets' / 'audio' / 'narracion.tiempos.json').read_text(encoding='utf-8'))
    return ep, carpeta, render, tiempos


def frases(tiempos):
    """Frases completas (terminan en . ? ! :) con su escena, inicio y fin."""
    salida, actual = [], []
    for p in tiempos['palabras']:
        actual.append(p)
        if re.search(r'[.?!]["»”]?$', p['texto']):
            salida.append(actual); actual = []
    if actual: salida.append(actual)
    return [{'ini': f[0]['inicio'], 'fin': f[-1]['fin'], 'escenas': {p['escena'] for p in f},
             'texto': ' '.join(p['texto'] for p in f)} for f in salida]


def candidatos(ep):
    ep, _, _, t = episodio(ep)
    fr = [f for f in frases(t) if not f['escenas'] & {'gancho', 'cierre', 'cta'}]
    vistos = []
    for i in range(len(fr)):
        for j in range(i, len(fr)):
            d = fr[j]['fin'] - fr[i]['ini']
            if d > 28: break
            if d >= 15:
                texto = ' '.join(f['texto'] for f in fr[i:j + 1])
                escenas = set().union(*(f['escenas'] for f in fr[i:j + 1]))
                puntos = (2 if fr[i]['texto'].startswith('¿') else 0) + len(re.findall(r'\d|mil|cientos', texto)) * 0.2 \
                         + (1 if len(escenas) > 1 else 0) - abs(d - 22) * 0.05
                vistos.append((round(puntos, 1), fr[i]['ini'], fr[j]['fin'], round(d, 1), sorted(escenas), texto))
    for v in sorted(vistos, reverse=True)[:8]:
        print(f"[{v[0]}] {v[1]:.2f}–{v[2]:.2f} ({v[3]} s) {v[4]}\n    {v[5]}\n")


def tarjeta(ep, ruta):
    im = Image.new('RGB', (1080, 1920), FONDO); d = ImageDraw.Draw(im)
    def centrado(txt, y, f, color):
        x0, y0, x1, _ = d.textbbox((0, 0), txt, font=f); d.text((540 - (x1 - x0) // 2 - x0, y - y0), txt, font=f, fill=color)
        return y
    # esquinas cian del marco HUD, como en los episodios
    for (x, y, dx, dy) in ((120, 330, 1, 1), (960, 330, -1, 1), (120, 1230, 1, -1), (960, 1230, -1, -1)):
        d.line((x, y, x + 60 * dx, y), fill=CIAN, width=5); d.line((x, y, x, y + 60 * dy), fill=CIAN, width=5)
    centrado('EPISODIO COMPLETO', 420, fuente(64, b'SemiBold'), TINTA)
    f = fuente(220); txt = f'EP {ep}'; x0, y0, x1, y1 = d.textbbox((0, 0), txt, font=f)
    w, h = x1 - x0, y1 - y0; top = 530
    d.rounded_rectangle((540 - w // 2 - 46, top, 540 + w // 2 + 46, top + h + 70), 20, outline=AMBAR, width=9)
    d.text((540 - w // 2 - x0, top + 35 - y0), txt, font=f, fill=AMBAR)
    centrado('EN EL PERFIL', top + h + 110, fuente(64, b'SemiBold'), TINTA)
    logo = Image.open(RAIZ / 'assets' / 'brand' / 'logo.jpg').convert('RGB').resize((150, 150))
    mascara = Image.new('L', (150, 150), 0); ImageDraw.Draw(mascara).ellipse((0, 0, 149, 149), fill=255)
    im.paste(logo, (220, 1000), mascara)
    d.text((395, 1018), 'flyhnd / FlyWithMe', font=fuente(48, b'SemiBold'), fill=TINTA)
    d.text((395, 1078), '@flyhnd', font=fuente(40), fill=CIAN)
    fc = fuente(30, b'Regular')
    for k, linea in enumerate(('Información basada en el manual Instrument Flying', 'Handbook (FAA-H-8083-15B) de la FAA USA.')):
        centrado(linea, 1170 + k * 40, fc, (170, 182, 190))
    im.save(ruta)


def corte(tiempos, ini, fin):
    """Inicio y fin del corte sin asomar a la escena ni al subtítulo vecinos (el subtítulo siguiente sale 0,08 s antes de su palabra)."""
    ini, fin = float(ini), float(fin)
    a, b = ini + OFF - PRE, fin + OFF + POST
    antes = [p for p in tiempos['palabras'] if p['inicio'] <= ini + 0.2]
    sigue = [p for p in tiempos['palabras'] if p['inicio'] >= fin - 0.3 and p['fin'] > fin + 0.1]
    if antes:
        esc = next(e for e in tiempos['escenas'] if e['id'] == antes[-1]['escena'])
        a = max(a, esc['inicio'] + 0.04)
    if sigue:
        b = min(b, sigue[0]['inicio'] - 0.12)
    return a, b


def lamina(n, x, ruta):
    """Lámina de la entrada: chip, pregunta grande y tema. Devuelve la caja (x, y, ancho, alto) donde va el dibujo en movimiento."""
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((130, 378, 950, 1234), fill=FONDO + (255,))
    fc = fuente(36, b'SemiBold'); chip = f'CLIP {n} · CURSO IFR'
    d.rectangle((140, 388, 140 + d.textlength(chip, font=fc) + 28, 440), fill=AMBAR + (255,)); d.text((154, 387), chip, font=fc, fill=FONDO + (255,))
    pal, clave = x['pregunta'].upper().split(), x['ambar'].upper().split()
    k = next(i for i in range(len(pal)) if [w.strip('¿?,') for w in pal[i:i + len(clave)]] == clave)
    for maximo, tam in [(3, z) for z in range(100, 73, -2)] + [(4, z) for z in range(84, 59, -2)]:
        f = fuente(tam); lineas, act = [], []
        for i, w in enumerate(pal):
            if act and d.textlength(' '.join(pal[j] for j in act + [i]), font=f) > 735: lineas.append(act); act = []
            act.append(i)
        lineas.append(act)
        if len(lineas) <= maximo: break
    y = 452
    for l in lineas:
        cx = 140
        for i in l:
            col, w = (AMBAR if k <= i < k + len(clave) else TINTA) + (255,), pal[i]
            if w[0] == '¿':   # la Oswald del proyecto no trae '¿': se dibuja girando el '?'
                x0, y0_, x1, y1_ = f.getbbox('?'); g = Image.new('L', (x1 - x0, y1_ - y0_), 0)
                ImageDraw.Draw(g).text((-x0, -y0_), '?', font=f, fill=255); g = g.rotate(180)
                im.paste(Image.new('RGBA', g.size, col), (int(cx), y + y0_), g); cx += g.width + tam * 0.05; w = w[1:]
            d.text((cx, y), w, font=f, fill=col); cx += d.textlength(w + ' ', font=f)
        y += int(tam * 1.16)
    y += 34
    _, y0, y1 = x['cuadro']; alto = min(1150 - y, y1 - y0); ancho = min(640, round(640 * alto / (y1 - y0))); alto = round(ancho * (y1 - y0) / 640)
    ancho -= ancho % 2; alto -= alto % 2
    d.rectangle((137, y - 3, 140 + ancho + 2, y + alto + 2), outline=CIAN + (255,), width=3)
    d.text((140, y + alto + 14), x['tema'], font=fuente(44, b'SemiBold'), fill=CIAN + (255,))
    im.save(ruta)
    return 140, y, ancho, alto


def hacer(n, ep, ini, fin, fuente_video=None, desde=0):
    ep, carpeta, render, tiempos = episodio(ep)
    render, desde = (Path(fuente_video), float(desde)) if fuente_video else (render, 0.0)
    n = f'{int(n):02d}'
    SALIDA.mkdir(parents=True, exist_ok=True)
    slug = carpeta.name.split('-', 1)[1]
    dst = SALIDA / f'C{n}-EP{ep}-{slug}.mp4'
    tmpdir = RAIZ / '.hyperframes'; tmpdir.mkdir(exist_ok=True)
    ins, tar = tmpdir / f'clip_ins_{n}.png', tmpdir / f'clip_tar_{n}.png'
    insignia(f'CLIP {n}', ins, f'DEL EP {ep} · CURSO IFR'); tarjeta(ep, tar)
    a, b = (x - desde for x in corte(tiempos, ini, fin))
    dur = b - a
    voces = RAIZ / 'media' / 'clips-voz'
    x = json.loads((voces / 'clips.json').read_text(encoding='utf-8')).get(n)
    if x:   # entrada con pregunta: escrita, hablada y con el dibujo ya hecho en movimiento
        voz, lam = voces / f'C{n}.mp3', tmpdir / f'clip_lam_{n}.png'
        px, py, pw, ph = lamina(n, x, lam)
        dv = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(voz)],
                                  capture_output=True, text=True, check=True).stdout) - 0.15 + 0.1
        t0, y0, y1 = x['cuadro'][0] - desde, x['cuadro'][1], x['cuadro'][2]
        cabeza = (f"[0:v]trim={t0}:{t0 + dv + 0.45},setpts=PTS-STARTPTS,fps=30,split[e0][e1];[e1]crop=640:{y1 - y0}:140:{y0},scale={pw}:{ph}[e2];"
                  f"[e0][1:v]overlay=0:0[e3];[e3][e2]overlay={px}:{py}:shortest=1,format=yuv420p,setsar=1,split[i1][i2];[i1]trim=0:{dv},setpts=PTS-STARTPTS[iv];"
                  f"[i2]trim={dv}:{dv + 0.45},setpts=PTS-STARTPTS,format=yuva420p,fade=t=out:st=0.22:d=0.2:alpha=1[cola];"
                  f"[4:a]atrim=0.15,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{dv}[ia];"
                  f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30[cv];[cv][cola]overlay=0:0:eof_action=pass,format=yuv420p,setsar=1[cv2];")
        entrada, extra, union = lam, ['-i', str(voz)], "[iv][ia][cv2][ca][tv][ta]concat=n=3:v=1:a=1[v][a]"
    else:
        cabeza = (f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30[cv];[1:v]format=rgba,fade=t=out:st=0.35:d=0.2:alpha=1[ins];"
                  f"[cv][ins]overlay=0:0:enable='lt(t,0.55)',setsar=1[cv2];")
        entrada, extra, union = ins, [], "[cv2][ca][tv][ta]concat=n=2:v=1:a=1[v][a]"
    fc = (cabeza
          + f"[2:v]fps=30,format=yuv420p,setsar=1,fade=t=in:st=0:d=0.25[tv];"
          f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=out:st={dur - 0.1}:d=0.1[ca];"
          f"[3:a]atrim=0:{TARJETA},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume=0.45,afade=t=in:st=0:d=0.3,afade=t=out:st={TARJETA - 0.8}:d=0.8[ta];"
          + union)
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', str(render), '-loop', '1', '-t', '8', '-i', str(entrada),
                    '-loop', '1', '-t', str(TARJETA), '-i', str(tar), '-i', str(RAIZ / 'media' / 'intro' / 'musica.m4a'), *extra,
                    '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-r', '30', '-c:v', 'libx264', '-crf', '18',
                    '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
                    '-movflags', '+faststart', str(dst)], check=True)
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', '0.2', '-i', str(dst), '-frames:v', '1', '-q:v', '2',
                    str(SALIDA / f'C{n}-EP{ep}-portada.jpg')], check=True)
    real = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(dst)],
                                capture_output=True, text=True).stdout)
    print('LISTO', dst.name, round(real, 2), 's')


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'candidatos':
        candidatos(sys.argv[2])
    elif len(sys.argv) in (6, 8) and sys.argv[1] == 'hacer':
        hacer(*sys.argv[2:])
    else:
        print(__doc__)
