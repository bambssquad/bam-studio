#!/bin/bash
# Hero loop + poster + film web dari frame film. pemakaian: hero.sh <folder kerja film> <folder aset proyek>
WD=$(realpath "$1"); OUT=$(realpath "$2")/vid; mkdir -p "$OUT"; T=$(mktemp -d); cd "$WD" || exit 1
GR=null; [ "$GRADE" != 0 ] && ! grep -q legacy-kig proj.json 2>/dev/null && python3 "$(dirname "$(realpath "$0")")/../film/grade.py" $T/g.cube && GR="lut3d=$T/g.cube:interp=tetrahedral"   # frame film tanpa grade → warna akhir di sini
seq_link() { local d=$1; shift; local n=0; mkdir -p $d; for s in "$@"; do IFS=: read a b c <<< "$s"; [ -z "$c" ] && c=$(ls fr/${a}_*.jpg 2>/dev/null | wc -l) && c=$((c-1)); for f in $(seq $b $c); do printf -v i %04d $f; [ -f fr/${a}_$i.jpg ] || continue; printf -v j %05d $n; ln -sf $WD/fr/${a}_$i.jpg $d/$j.jpg; n=$((n+1)); done; done; echo $n; }
HL=$(python3 -c "import json,sys;print(' '.join(json.load(open(sys.argv[1])).get('hero',[])))" "$(dirname "$OUT")/../film.json" 2>/dev/null); N=$(seq_link $T/l ${HL:-kawasan:30:90 cb4:20:110 halaman:6:100 masuk:36:112 malam:70:150})
[ "$N" -gt 24 ] && nice ffmpeg -v error -y -framerate 24 -i $T/l/%05d.jpg -vf $GR,scale=1440:612:flags=lanczos -c:v libx264 -preset slow -crf 26 -maxrate 3M -bufsize 6M -pix_fmt yuv420p -an -movflags +faststart "$OUT/hero_l.mp4" && ffmpeg -v error -y -i $T/l/00000.jpg -vf $GR,scale=1440:612 -q:v 80 "$OUT/hp_l.webp"
if ls fr/p1_*.jpg >/dev/null 2>&1; then N=$(seq_link $T/p p1:0: p2:0: p3:0: p4:0: p5:0:)
  nice ffmpeg -v error -y -framerate 24 -i $T/p/%05d.jpg -vf $GR,scale=720:1280:flags=lanczos -c:v libx264 -preset slow -crf 26 -maxrate 3M -bufsize 6M -pix_fmt yuv420p -an -movflags +faststart "$OUT/hero_p.mp4" && ffmpeg -v error -y -i $T/p/00000.jpg -vf $GR,scale=720:1280 -q:v 80 "$OUT/hp_p.webp"
else # tanpa render portrait: potong tengah frame lanskap
  nice ffmpeg -v error -y -framerate 24 -i $T/l/%05d.jpg -vf "$GR,crop=ih*9/16:ih,scale=720:1280:flags=lanczos" -c:v libx264 -preset slow -crf 26 -pix_fmt yuv420p -an -movflags +faststart "$OUT/hero_p.mp4" && ffmpeg -v error -y -i $T/l/00000.jpg -vf "$GR,crop=ih*9/16:ih,scale=720:1280" -q:v 80 "$OUT/hp_p.webp"; fi
P=$(ls fr/malam_0100.jpg fr/kawasan_0060.jpg 2>/dev/null | head -1); [ -n "$P" ] && ffmpeg -v error -y -i $P -vf $GR,scale=960:408 -q:v 75 "$OUT/f_l.webp" && ffmpeg -v error -y -i $P -vf "$GR,crop=ih*9/16:ih,scale=540:960" -q:v 75 "$OUT/f_p.webp"
[ -f film_1080.mp4 ] && nice ffmpeg -v error -y -i film_1080.mp4 -vf scale=1280:544:flags=lanczos -c:v libx264 -preset slow -crf 31 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "$OUT/film.mp4"
rm -rf $T; ls -la "$OUT" | awk '{print $5,$9}' | tr '\n' ' '; echo
