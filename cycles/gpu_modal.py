# Render path tracing di Modal (GPU L40S). BELUM DIUJI DI GPU: jalankan dulu --uji 6 untuk mengukur detik per bingkai.
# modal run gpu_modal.py --data <folder dump> --pose lobi --jalur jalur.json --uji 6      (uji) ; tanpa --uji = semua bingkai
# Token Modal dibaca dari variabel lingkungan MODAL_TOKEN_ID / MODAL_TOKEN_SECRET (rahasia GitHub Actions), tidak pernah ditulis di berkas.
import os, sys, json, subprocess, time
import modal
BL = '5.2.6'; DATA = os.environ.get('DUMP', './dump'); ENG = os.path.dirname(os.path.abspath(__file__)) + '/..'; PRJ = os.environ.get('PROJ', ENG + '/projects/mojowiryo')
img = (modal.Image.debian_slim(python_version='3.11').apt_install('curl', 'xz-utils', 'libxrender1', 'libxi6', 'libxkbcommon0', 'libsm6', 'libgl1', 'libegl1', 'libxxf86vm1', 'libxfixes3')
       .run_commands(f'mkdir -p /opt/bl && curl -sL https://download.blender.org/release/Blender{BL.rsplit(".", 1)[0]}/blender-{BL}-linux-x64.tar.xz | tar xJ -C /opt/bl --strip-components=1'))
if modal.is_local():
    img = img.add_local_dir(DATA, '/d').add_local_file(ENG + '/cycles/cyc.py', '/k/cyc.py').add_local_dir(ENG + '/app/assets/tex', '/k/app/assets/tex').add_local_dir(PRJ + '/assets/texi', '/k/prj/assets/texi')
app = modal.App('inscom-cycles'); vol = modal.Volume.from_name('inscom-render', create_if_missing=True)
@app.function(image=img, gpu='L40S', cpu=4, memory=16384, timeout=3 * 3600, volumes={'/v': vol}, max_containers=4)
def potong(pose, a, b, w, h, spp, tag):
    t = time.time(); r = subprocess.run(['/opt/bl/blender', '-b', '--python', '/k/cyc.py', '--', '/d', pose, f'/v/{tag}', str(w), str(h), str(spp), '--gpu', '--jalur=/d/jalur.json', f'--bingkai={a}-{b}'], env={**os.environ, 'APP': '/k/app', 'PROJ': '/k/prj'}, capture_output=True, text=True)
    vol.commit(); return a, b, time.time() - t, [l for l in r.stdout.splitlines() if l.startswith('BINGKAI')], r.stderr[-800:] if r.returncode else ''
@app.local_entrypoint()
def main(pose: str, uji: int = 0, w: int = 1920, h: int = 816, spp: int = 128, tag: str = 'film'):
    n = len(json.load(open(DATA + '/jalur.json'))); n = min(n, uji) if uji else n; k = 60; jobs = [(pose, i, min(i + k, n) - 1, w, h, spp, tag) for i in range(0, n, k)]; tot = 0
    for a, b, s, L, e in potong.starmap(jobs): tot += s; print(a, b, f'{s:.0f} dtk', L[-1] if L else '', e)
    print(f'GPU {tot / 3600:.2f} jam, perkiraan ${tot / 3600 * 2.31:.2f}')
