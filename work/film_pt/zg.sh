# zg.sh : peta jarak semua adegan gudang di bingkai kunci (awan, CPU), berurutan
cd /home/claude/work_film
for n in "$@"; do mapfile -t E < /tmp/eg_$n; case $n in 2[123]*) D=pg2;; *) D=pg;; esac; k=$(python3 -c "import json;q=json.load(open('pg/kerja_g.json'))['$n'];print(q['langkah'],max(q['kunci']))"); set -- $k; O=/home/claude/film_r/z/$n; mkdir -p $O
env "${E[@]}" ZSAJA=1 LANGKAH=$1 nice -n 5 /home/claude/bl42/blender -b --factory-startup --python /home/claude/eng/cycles/cyc.py -- $D $n $O 1920 1080 1 --jalur=$D/${n}_jalur.json --bingkai=0-$2 2>&1 | grep -E "^BINGKAI|Error|Killed|error" | tail -4 | sed "s/^/$n /"; done; echo SELESAI-Z
