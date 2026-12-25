#!/bin/bash
# ./rilis.sh "pesan"  -> dist ke branch allaun-peneleh (bambssquad saja, tanpa co-author)
set -eo pipefail; R=/root/allaun/rilis; cd "$(dirname "$0")"; ./build.sh cepat; cd $R; [ "$(git config user.email)" = "137799776+bambssquad@users.noreply.github.com" ]; find . -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +; cp -r /root/allaun/app/dist/. .; rm -f sizes.json; git add -A; git commit -q -m "$1"; git -c push.negotiate=true -c http.postBuffer=157286400 push -q origin allaun-peneleh; git rev-parse HEAD; git show --stat --format='%an | %s' HEAD | tail -6
