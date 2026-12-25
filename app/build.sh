#!/bin/bash
# ./build.sh [cepat]  -> dist/ ; "cepat" = tidak mengemas ulang aset
set -eo pipefail; cd "$(dirname "$0")"; mkdir -p dist/assets; [ "$1" = cepat ] && [ -f dist/sizes.json ] || node pack.mjs txt
npx esbuild src/main.js --bundle --format=esm --minify --outfile=dist/app.js --log-level=warning --define:__EXT__='"txt"' --define:__SIZES__="$(cat dist/sizes.json)"
[ -f src/land.js ] && npx esbuild src/land.js --bundle --external:./app.js --format=esm --minify --outfile=dist/land.js --log-level=warning
cp src/index.html src/gaya.css src/CREDITS.txt dist/; mkdir -p dist/assets/{dwg,gal,vid,pano}; cp -r assets_luar/* dist/assets/ 2>/dev/null || true; [ -d assets/font ] && cp assets/font/* dist/assets/font/ 2>/dev/null || true; ls -la dist/*.js dist/index.html | awk '{print $5,$9}' | tr '\n' ' '; echo
