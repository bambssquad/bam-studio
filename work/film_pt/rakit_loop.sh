# rakit_loop.sh : tiap adegan yang bingkai + peta jaraknya lengkap -> klip -> lapisan informasi. Berhenti dengan touch /tmp/klip_stop
R=/home/claude/film_r; U="/mnt/user-data/uploads/Claude outputs/render_inscom/rakit/angkut"; cd /home/claude/work_film/rakit; rm -f /tmp/klip_stop
while [ ! -e /tmp/klip_stop ]; do
  for n in 21_a 22_b 24_jeda 25_tepi 31_a1 32_a2 33_a3 34_a11 35_b3 23_jalan; do
    for q in "$n.tar:$R/hasil/final3/film" "${n}_z.tar:$R/z"; do f="$U/${q%%:*}"; [ -s "$f" ] || continue; m=$(stat -c %Y.%s "$f"); [ "$(cat /tmp/tar_$n${q##*/} 2>/dev/null)" = "$m" ] || { tar xf "$f" -C "${q##*:}" 2>/dev/null && echo "$m" > /tmp/tar_$n${q##*/}; }; done
    [ -s $R/hasil/final3/klip/$n.mp4 ] || INTI=${INTI:-2} python3 klip.py $R $n >> /tmp/klip.log 2>&1
    [ -s $R/hasil/final3/klip/$n.mp4 ] && [ ! -s $R/hasil/final3/klip2/$n.mp4 ] && python3 lapis.py $R $n >> /tmp/klip.log 2>&1
  done; for n in 13_dispatch 14_repacking; do [ -s $R/hasil/final3/klip2/$n.mp4 ] || python3 lapis.py $R $n >> /tmp/klip.log 2>&1; done; sleep 15
done
