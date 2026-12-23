#!/bin/bash
set -eo pipefail
# pemakaian: ./build.sh [folder proyek] [txt|bin]
cd "$(dirname "$0")"; PROJ=$(realpath "${1:-../projects/kig}"); EXT=${2:-txt}; export PROJ
node -e "const fs=require('fs');const p=JSON.parse(fs.readFileSync('$PROJ/project.json'));const f='$PROJ/sheets.json';if(fs.existsSync(f)){const s=JSON.parse(fs.readFileSync(f));p.sheets=s.sheets.map(q=>({k:q.k,title:q.title}));p.lembar={...s.lembar,...(p.lembar||{})};}fs.writeFileSync('src/_project.json',JSON.stringify(p))" && node mkkit.mjs || exit 1
mkdir -p dist; [ -L dist/assets ] && rm dist/assets; node pack.mjs $EXT && npx esbuild src/main.js --bundle --format=esm --minify --outfile=dist/app.js --log-level=warning --define:__EXT__="\"$EXT\"" --define:__SIZES__="$(cat dist/sizes.json)" && npx esbuild src/land/main.js --bundle --format=esm --minify --outfile=dist/land.js --log-level=warning && { [ ! -f "$PROJ/assets/pano/titik.json" ] || npx esbuild src/land/foto360.js --bundle --format=esm --minify --outfile=dist/foto360.js --log-level=warning; } && cp src/index.html dist/index.html && rm -f dist/sizes.json; ls -la dist dist/assets | awk '{print $5,$9}' | tr '\n' ' '
