#!/usr/bin/env bash
# Rehace episodios con la voz HeyGen (Hernando, velocidad normal) y el comienzo sin portada (2026-12-14).
# pipefail: un fallo de la voz ya no se pierde tras '| head'. Si HeyGen falla, el lote se DETIENE.
# Uso: bash tools/rehacer_voz.sh 04 05 06 ...   (registro en rehacer_voz.log)
cd "$(dirname "$0")/.."
set -o pipefail
CLI="node C:/Users/USUARIO/.claude/skills/hyperframes/scripts/plugin-cli.mjs"
for n in "$@"; do
  d=$(ls -d episodios/EP$n-* | head -1); slug=$(basename "$d"); a="$d/assets/audio"
  echo "=== EP$n $(date +%H:%M)"
  cp -n "$a/narracion.mp3" "$a/narracion-alonso.mp3"; cp -n "$a/narracion.tiempos.json" "$a/narracion-alonso.tiempos.json"
  $CLI auth refresh > /dev/null 2>&1
  { python tools/narracion.py guion/EP${n}_narracion.txt "$a/narracion.mp3" > "$a/narracion.log" 2>&1 && head -1 "$a/narracion.log" &&
    { [ ! -f "$d/build.py" ] || python "$d/build.py" > /dev/null; } &&
    python tools/sincronizar.py "$d" --cola 1.5 > "$a/sincronizar.log" && tail -1 "$a/sincronizar.log" &&
    python tools/subtitulos.py "$d" --sin cta > /dev/null &&
    (cd "$d" && $CLI check --json > .hyperframes/check-voz.json 2>/dev/null; python -c "import json;d=json.load(open('.hyperframes/check-voz.json',encoding='utf8'));exit(0 if d.get('ok') else 1)") &&
    (cd "$d" && $CLI render -q delivery > /dev/null 2>&1) &&
    r=$(ls -t "$d"/renders/*.mp4 | head -1) && cp "$r" "renders/$slug.mp4" &&
    python tools/sin_portada.py "renders/$slug.mp4" --nuevo; } && rm -f "$a/narracion.log" "$a/sincronizar.log" || {
      echo "FALLO EP$n: vuelvo a la voz de Alonso"
      cp "$a/narracion-alonso.mp3" "$a/narracion.mp3"; cp "$a/narracion-alonso.tiempos.json" "$a/narracion.tiempos.json"
      python tools/sincronizar.py "$d" --cola 1.5 > /dev/null; python tools/subtitulos.py "$d" --sin cta > /dev/null
      echo "=== DETENIDO en EP$n $(date +%H:%M)"; exit 1; }
done
echo "=== FIN $(date +%H:%M)"
