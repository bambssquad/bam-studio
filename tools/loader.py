#!/usr/bin/env python3
"""Klip pembuka SAP (a/s/z, lanskap + portrait) dengan nama proyek. Sumber: klip KIG; teks proyek ditutup lalu ditulis ulang.
pemakaian: loader.py <folder proyek> <proj.json film>"""
import sys, os, json, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
pd, pj = sys.argv[1], json.load(open(sys.argv[2])); H = os.path.dirname(os.path.abspath(__file__)); SRC = H + '/../projects/kig/assets/vid'; OUT = pd + '/assets/vid'
if pj.get('mode') == 'legacy-kig' or not pj.get('intro'): raise SystemExit
os.makedirs(OUT, exist_ok=True); IN = pj['intro'][:3]; KOP = f"{pj.get('pendek', pj.get('nama', 'Gudang'))} ©2026"
F = lambda k, z: ImageFont.truetype(f'{H}/../film/ar_{k}.ttf', z)
def txt(sz, wh, x, y, lines, gap, wmax):
    im = Image.new('L', wh, 0); g = ImageDraw.Draw(im)
    for i, (t, k) in enumerate(lines):
        z = sz
        while z > 9 and g.textlength(t, font=F(k, z)) > wmax: z -= 1
        g.text((x, y + i * gap), t, font=F(k, z), fill=255)
    a = np.array(im).astype(np.float32) / 255; return np.clip(a + cv2.GaussianBlur(a, (0, 0), 5) * .45, 0, 1)
L3 = [(IN[0], 'm')] + [(t, 'r') for t in IN[1:]]
# (y0, y1, x0, x1, geser sumber latar), lapisan teks
G = {'l': ((1280, 720), [((359, 386, 96, 324, 36), txt(16, (1280, 720), 105, 361, [(KOP, 'r')], 0, 214)), ((318, 408, 974, 1279, 114), txt(17, (1280, 720), 985, 332, L3, 19, 290))]),
     'p': ((720, 1280), [((508, 542, 62, 420, -64), txt(25, (720, 1280), 72, 510, [(KOP, 'r')], 0, 330)), ((732, 818, 62, 660, 96), txt(26, (720, 1280), 72, 734, L3, 26, 580))])}
for o, ((w, h), R) in G.items():
    for c in 'asz':
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'{SRC}/{c}_{o}.mp4', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
        q = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', '24', '-i', '-', '-c:v', 'libx264', '-crf', '24', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-an', '-movflags', '+faststart', f'{OUT}/{c}_{o}.mp4'], stdin=subprocess.PIPE)
        while True:
            b = p.stdout.read(w * h * 3)
            if len(b) < w * h * 3: break
            f = np.frombuffer(b, np.uint8).reshape(h, w, 3).copy(); s = f.copy()
            for j, ((y0, y1, x0, x1, dy), O) in enumerate(R):
                if j and c != 'z': continue   # teks lokasi hanya muncul di klip z
                g = s[y0:y1, x0:x1].max(2).astype(np.int16); a = float(np.clip((g > np.median(g) + 50).mean() / .05, 0, 1))
                if a < .03: continue
                e = np.ones((y1 - y0, x1 - x0), np.float32); e = cv2.copyMakeBorder(e[4:-4, 4:-4], 4, 4, 4, 4, cv2.BORDER_CONSTANT); e = cv2.GaussianBlur(e, (0, 0), 2.5)[:, :, None]
                bg = s[y0 + dy:y1 + dy, x0:x1].astype(np.float32); bg += np.percentile(s[y0:y1, x0:x1].reshape(-1, 3), 12, 0) - np.percentile(bg.reshape(-1, 3), 12, 0)
                x = s[y0:y1, x0:x1] * (1 - e) + bg * e; al = O[y0:y1, x0:x1, None] * a; f[y0:y1, x0:x1] = np.clip(x * (1 - al) + 246 * al, 0, 255)
            q.stdin.write(f.tobytes())
        q.stdin.close(); q.wait()
print('loader: ok', KOP, IN)
