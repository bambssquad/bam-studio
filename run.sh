#!/bin/bash
# sap-gudang-3d: satu perintah dari folder proyek → web 3D interaktif + film 1080p + hero + galeri, siap rilis.
# pemakaian: ./run.sh <folder proyek> [tahap...]   tahap: ekstrak bake web galeri film hero rilis  (kosong = semua)
# folder proyek: project.json (wajib) + in/ (PDF, DXF/DWG, model 3D, foto, lagu/video musik)
set -o pipefail
ENG=$(cd "$(dirname "$0")" && pwd); PROJ=$(realpath "${1:?folder proyek}"); shift; STAGES="${*:-ekstrak bake web galeri film hero rilis}"
SLUG=$(node -e "console.log(require('$PROJ/project.json').meta?.slug||'gudang')"); OUT=${OUT:-$ENG/out/$SLUG}; PORT=${PORT:-8150}; export PROJ; mkdir -p "$OUT/film/fr" "$PROJ/in"
log() { printf '\n== %s %s\n' "$(date +%H:%M:%S)" "$*"; }
has() { [[ " $STAGES " == *" $1 "* ]]; }
serve() { pkill -f "http.server $PORT" 2>/dev/null; (cd "$OUT/dist" && exec python3 -m http.server $PORT) </dev/null >/dev/null 2>&1 & SRV=$!; sleep 1; }
build() { (cd "$ENG/app" && ./build.sh "$PROJ" txt >/dev/null) || { echo "BUILD GAGAL"; exit 1; }; rm -rf "$OUT/dist"; cp -r "$ENG/app/dist" "$OUT/dist"; python3 "$ENG/tools/landing.py" "$PROJ" "$OUT/dist"; }
if has ekstrak; then log "ekstrak masukan"
  ls "$PROJ"/in/*.pdf >/dev/null 2>&1 && [ ! -f "$PROJ/sheets.json" -o -n "$FORCE" ] && python3 "$ENG/tools/pdf_extract.py" "$PROJ" "$PROJ"/in/*.pdf
  for f in "$PROJ"/in/*.dxf "$PROJ"/in/*.dwg; do [ -f "$f" ] && python3 "$ENG/tools/dxf_scan.py" "$PROJ" "$f"; done
  node -e "process.exit(require('$PROJ/project.json').model?0:1)" && python3 "$ENG/tools/model_import.py" "$PROJ"
  [ -f "$PROJ/assets/ctx/context.json" -a -z "$FORCE" ] || python3 "$ENG/tools/context.py" "$PROJ"
fi
if has bake; then log "bake GI"; (cd "$ENG/app" && ./bake.sh "$PROJ") || exit 1; fi
if has web; then log "build web"; build; serve
  python3 "$ENG/test/look.py" $PORT "$SLUG" "5,30,60,85" | tail -2; cp "$ENG"/shots/"$SLUG"_end.jpg "$OUT/cek_web.jpg" 2>/dev/null; fi
if has galeri; then log "galeri render"; serve; (cd "$ENG/app" && node ../film/mkshots.mjs "$OUT/film" >/dev/null); python3 "$ENG/tools/gal.py" "$PROJ" $PORT "$OUT/film" && build; fi
if has film; then log "film"; serve; cd "$ENG/app" && node ../film/mkshots.mjs "$OUT/film" && cd "$OUT/film"
  SONG=$(ls "$PROJ"/in/*.{mp3,wav,m4a,aac,flac,ogg,mp4,mov} 2>/dev/null | head -1); [ -z "$SONG" ] && SONG="$ENG/film/song_default.m4a"
  [ -f song.json -a -z "$FORCE" ] || python3 "$ENG/film/song_analyze.py" "$SONG" "$OUT/film"
  # frame tahap pembangunan: tb.json dari registry halaman
  python3 - "$PORT" <<'PY'
import sys, json
from playwright.sync_api import sync_playwright
import os, glob
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=(os.environ.get('CHROME') or (sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome')) + [None])[-1]), args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
    pg = b.new_page(); pg.goto(f'http://127.0.0.1:{sys.argv[1]}/index.html?shot=1&q=low'); pg.wait_for_function('window.READY===1', timeout=600000)
    tb = pg.evaluate("()=>{const K=KIG,o={};for(const it of K.reg.items){if(it&&it.tb!=null)(o[it.cat]||=[]).push([+it.tb.toFixed(3),+it.c[0].toFixed(2)])}for(const k in o)o[k].sort((a,b)=>a[0]-b[0]);return o}")
    col = pg.evaluate("()=>{const o={};for(const k in KIG.CATS)o[k]=KIG.CATS[k].c;return o}")
json.dump({'tb': tb, 'col': col}, open('tb.json', 'w')); print('tb', sum(len(v) for v in tb.values()))
PY
  W=${WORKERS:-2}; mapfile -t SH < <(node -e "const c={window:{}};require('vm').runInNewContext(require('fs').readFileSync('shots.js','utf8'),c);console.log(c.window.SHOTS.filter(s=>!s.aux).map(s=>s.n).join('\n'))")
  for ((w=0; w<W; w++)); do L=""; for ((i=w; i<${#SH[@]}; i+=W)); do L="$L,${SH[$i]}"; done; PORT=$PORT python3 "$ENG/film/render.py" "${L:1}" > render_$w.log 2>&1 & PIDS="$PIDS $!"; done; wait $PIDS
  grep -h "HITAM\|PE " render_*.log | head -3
  PORT=$PORT python3 "$ENG/film/render_p.py" > render_p.log 2>&1
  python3 "$ENG/film/comp.py" > comp.log 2>&1 && tail -1 comp.log
  nice ffmpeg -v error -y -i film_1080.mp4 -c:v libx264 -preset slow -crf 21 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a copy -movflags +faststart "$OUT/Film_${SLUG}_1080p.mp4" && ls -la "$OUT/Film_${SLUG}_1080p.mp4"
fi
if has hero; then log "hero + poster"; bash "$ENG/tools/hero.sh" "$OUT/film" "$PROJ/assets"; python3 "$ENG/tools/loader.py" "$PROJ" "$OUT/film/proj.json" | tail -1; build; fi
if has rilis; then log "rilis (staging)"; build; rm -rf "$OUT/deploy"; cp -r "$OUT/dist" "$OUT/deploy"; cat "$ENG"/app/assets/*/CREDITS.txt > "$OUT/deploy/CREDITS.txt"; [ -f "$PROJ/KREDIT.md" ] && { echo; cat "$PROJ/KREDIT.md"; } >> "$OUT/deploy/CREDITS.txt" || true; du -sh "$OUT/deploy"
  echo "siap: $OUT/deploy  (artifact: publish folder ini; Vercel: push ke branch $SLUG lalu create_deployment)"; fi
log selesai; [ -n "$SRV" ] && kill $SRV 2>/dev/null; exit 0
