"""Quita la portada de 10 s del inicio de un episodio ya renderizado y la pasa al final (pedido del usuario, 2026-12-14).

- El video arranca directo con el tema (la voz empieza en el segundo 0,1).
- "EP NN" en ámbar encima de la primera escena el mínimo tiempo: ~0,5 s (identificación en la cuadrícula del perfil;
  patrón viral aprobado por Neil el 2026-12-20; antes duraba ~1,5 s).
- Además guarda la portada aparte renders/EPNN-portada.jpg (fotograma 0,2 s, con el EP) para subirla en cada red.
- Al final, después de "Síguenos para más…", la marca: "VUELO POR INSTRUMENTOS" + escudo FlyWithMe con su música (3,2 s).
El original con portada se guarda en respaldo-portada/ (fuera de git).

Uso:  python tools/sin_portada.py renders/EP03-clases-a-b-c.mp4 [salida.mp4] [--nuevo]
      --nuevo: el archivo de entrada es un render recién hecho (con portada): reemplaza el respaldo.
"""
import re, shutil, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
INTRO = 10.0                 # duración de la portada
EP_FUNDE, EP_FUNDIDO, EP_FIN = 0.35, 0.2, 0.55   # el EP se ve entero hasta 0,35 s y desaparece a 0,55 s (antes 1,1 / 0,45 / 1,6)
MARCA = (6.8, INTRO)         # tramo de la portada que se reutiliza como cierre de marca
AMBAR, FONDO, TINTA = (255, 176, 32), (5, 8, 11), (233, 241, 245)

def fuente(t, peso=b'Bold'):
    f = ImageFont.truetype(str(RAIZ / 'tools' / 'fonts' / 'Oswald-Variable.woff2'), t); f.set_variation_by_name(peso); return f

def insignia(n, ruta, sub='CURSO IFR'):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f, fs = fuente(220), fuente(46, b'SemiBold')
    txt = n if not str(n).isdigit() else f'EP {n}'; x0, y0, x1, y1 = d.textbbox((0, 0), txt, font=f); w, h = x1 - x0, y1 - y0
    cx, top = 540, 640
    caja = (cx - w // 2 - 46, top, cx + w // 2 + 46, top + h + 70)
    d.rounded_rectangle(caja, 20, fill=FONDO + (205,), outline=AMBAR + (255,), width=9)
    d.text((cx - w // 2 - x0, top + 35 - y0), txt, font=f, fill=AMBAR + (255,))
    s = sub; sx0, _, sx1, _ = d.textbbox((0, 0), s, font=fs)
    d.rounded_rectangle((cx - (sx1 - sx0) // 2 - 24, caja[3] + 18, cx + (sx1 - sx0) // 2 + 24, caja[3] + 90), 12, fill=FONDO + (205,))
    d.text((cx - (sx1 - sx0) // 2 - sx0, caja[3] + 24), s, font=fs, fill=TINTA + (255,))
    im.save(ruta)

def duracion(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)],
                                capture_output=True, text=True, check=True).stdout)

def main(src, dst=None, nuevo=False):
    src = Path(src); m = re.match(r'EP(\d+)', src.name)
    # videos extra (EXTRA-ISA.mp4): insignia 'EXTRA' + tema, sin número
    n, sub = (m.group(1), 'CURSO IFR') if m else ('EXTRA', src.stem.split('-', 1)[-1].upper() + ' · CURSO IFR')
    resp = RAIZ / 'respaldo-portada' / src.name
    resp.parent.mkdir(exist_ok=True)
    if nuevo or not resp.exists(): shutil.copy2(src, resp)          # el original con portada, una sola vez
    dst = Path(dst) if dst else src
    png = RAIZ / '.hyperframes' / f'insignia_{src.stem}.png'; png.parent.mkdir(exist_ok=True); insignia(n, png, sub)
    D = duracion(resp); m0, m1 = MARCA; dm = m1 - m0
    fc = (f"[0:v]trim={INTRO}:{D},setpts=PTS-STARTPTS[cv];"
          f"[1:v]format=rgba,fade=t=out:st={EP_FUNDE}:d={EP_FUNDIDO}:alpha=1[ins];"
          f"[cv][ins]overlay=0:0:enable='lt(t,{EP_FIN})'[cv2];"
          f"[0:v]trim={m0}:{m1},setpts=PTS-STARTPTS,fade=t=in:st=0:d=0.35,fade=t=out:st={dm - 0.4}:d=0.4[mv];"
          f"[0:a]atrim={INTRO}:{D},asetpts=PTS-STARTPTS[ca];"
          f"[0:a]atrim={m0}:{m1},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.3,afade=t=out:st={dm - 0.8}:d=0.8[ma];"
          f"[cv2][ca][mv][ma]concat=n=2:v=1:a=1[v][a]")
    tmp = dst.with_suffix('.tmp.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(resp), '-loop', '1', '-t', '2', '-i', str(png), '-filter_complex', fc,
                    '-map', '[v]', '-map', '[a]', '-r', '30', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(tmp)], check=True)
    tmp.replace(dst)
    portada = dst.with_name(dst.name.split('-')[0] + '-portada.jpg') if m else dst.with_name(dst.stem + '-portada.jpg')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '0.2', '-i', str(dst), '-frames:v', '1', '-q:v', '2', str(portada)], check=True)
    print('LISTO', dst.name, round(D, 2), '->', round(duracion(dst), 2))

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if a != '--nuevo']
    main(*args, nuevo='--nuevo' in sys.argv)
