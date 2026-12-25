#!/bin/bash
cd /root/allaun/app; export DIST=/root/allaun/beku
[ -f /root/allaun/media/gal/g14.jpg ] || python3 test/gal.py g /tmp/gal.json 1600 900 q=high
python3 test/film.py l; python3 test/film.py p; echo SELESAI
