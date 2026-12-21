#!/bin/bash
# Siapkan mesin sap-gudang-3d di sesi baru. pemakaian: bash bootstrap.sh [folder tujuan=~/eng]
D=${1:-$HOME/eng}; REPO=${REPO:-https://github.com/bambssquad/bam-studio.git}; BR=${BR:-engine-gudang3d}
[ -d "$D/.git" ] && git -C "$D" pull -q || git clone -q --depth 1 -b $BR "$REPO" "$D" || { echo "clone gagal (repo privat? tambahkan repo ke sesi dulu)"; exit 1; }
cd "$D/app" && [ -d node_modules/three ] || npm i -s --no-audit --no-fund >/dev/null
pip install -q --break-system-packages trimesh rhino3dm ifcopenshell librosa ezdxf playwright pillow opencv-python-headless 2>&1 | grep -v WARNING | tail -1
ls /opt/pw-browsers/chromium-*/chrome-linux64/chrome >/dev/null 2>&1 || python3 -m playwright install chromium >/dev/null
gcc -O3 -march=native -ffast-math -o "$D/tools/gibake" "$D/tools/gibake.c" -lm -lpthread && echo "gibake ok"
command -v dwg2dxf >/dev/null && echo "dwg2dxf ok" || echo "dwg2dxf tidak ada: DWG → minta DXF (atau pasang LibreDWG bila diizinkan)"
echo "mesin siap di $D  →  ./run.sh projects/<slug>"
