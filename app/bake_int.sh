#!/bin/bash
# Bake interior: volume cahaya halus (gibake) + lightmap (lmbake) per bangunan. pemakaian: ./bake_int.sh [proyek] [grup] [spp]
cd "$(dirname "$0")"; PROJ=$(realpath "${1:-../projects/mojowiryo}"); export PROJ; T=$(realpath ../tools); O=${3:-32}; W=${WD:-/home/claude/work_int}; mkdir -p "$W"
for b in gibake lmbake; do [ -x "$T/$b" ] || gcc -O3 -march=native -fno-finite-math-only -ffast-math -pthread -o "$T/$b" "$T/$b.c" -lm || exit 1; done
cp "$PROJ/project.json" src/_project.json && node mkkit.mjs >/dev/null && node --max-old-space-size=3000 int_export.mjs "$W" "$PROJ/assets/propi" $2 || exit 1
mkdir -p "$PROJ/assets/lm" "$PROJ/assets/lml"
for d in "$W"/*/; do g=$(basename "$d"); [ -n "$2" ] && [ "$g" != "$2" ] && continue; [ -f "$d/scene.bin" ] || continue; G="$PROJ/assets/gi/i_$g"; mkdir -p "$G"
  if [ -z "$NOGI" ]; then (cd "$d" && "$T/gibake" scene.bin cfg.json . | tail -1) && gzip -9 -c "$d/gi.bin" > "$G/gi.bin" && cp "$d/gi.json" "$G/" || exit 1; fi
  if [ -z "$NOLM" ]; then for l in "$d"/*.lm; do n=$(basename "$l" .lm); "$T/lmbake" "$d/scene.bin" "$d/lamps.json" "$l" "$d/$n" $O | grep -E "jejak|rata" || exit 1; python3 - "$d/$n" "$PROJ/assets" "$n" <<'P' || exit 1
import sys; from PIL import Image
s,o,n=sys.argv[1:4]; e=Image.open(s+'_e.ppm'); a=Image.open(s+'_a.pgm').convert('L'); S=e.size[0]
e.save(f'{o}/lm/{n}_e.webp',quality=86,method=6); a.save(f'{o}/lm/{n}_a.webp',quality=80,method=6); h=(S//2,S//2); e.resize(h,Image.BOX).save(f'{o}/lml/{n}_e.webp',quality=84,method=6); a.resize(h,Image.BOX).save(f'{o}/lml/{n}_a.webp',quality=78,method=6)
P
  done; fi; done; rm -f src/x; ls -la "$PROJ/assets/lm" | awk '{print $5,$9}' | tr '\n' ' '; echo SELESAI
