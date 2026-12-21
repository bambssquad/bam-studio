#!/bin/bash
# Bake GI volume proyek. pemakaian: ./bake.sh [folder proyek]   (butuh tools/gibake hasil gcc dari tools/gibake.c)
cd "$(dirname "$0")"; PROJ=$(realpath "${1:-../projects/kig}"); export PROJ; GB=$(realpath ../tools)/gibake
[ -x "$GB" ] || gcc -O3 -march=native -ffast-math -o "$GB" ../tools/gibake.c -lm -lpthread || exit 1
cp "$PROJ/project.json" src/_project.json && node mkkit.mjs >/dev/null || exit 1
OPTS=$(node -e "const p=require('$PROJ/project.json');const o=['P'];if((p.opsi||[]).length>1||(p.gudang.axes||[]).some(a=>a.opt))o.push('D');o.push('O');if(((p.eksisting||{}).objek||[]).length||p.mode==='legacy-kig')o.push('E');console.log(o.join(' '))")
W=$(mktemp -d); for o in $OPTS; do mkdir -p $W/$o "$PROJ/assets/gi/$o"; node gi_export.mjs $o $W/$o && (cd $W/$o && "$GB" scene.bin cfg.json . | tail -1) && gzip -9 -c $W/$o/gi.bin > "$PROJ/assets/gi/$o/gi.bin" && cp $W/$o/gi.json "$PROJ/assets/gi/$o/" || { echo "GAGAL $o"; exit 1; }; done; rm -rf $W; echo "BAKED $OPTS"
