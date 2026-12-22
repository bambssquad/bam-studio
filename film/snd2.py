# Audio film: lagu dari video mykasir (diatur ulang di ketukan) + SFX sintetis + ducking + master.
import json, numpy as np, wave
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR = 48000; J = json.load(open('sched.json')); D = J['D']; M = J['marks']; S0 = J['S0']; P = J['P']; P0 = J['P0']; K = J['K']
N = int(D * SR) + SR; rng = np.random.default_rng(7)
DD = J.get('d', 19); TDROP, TOUT = P0 + DD * P, P0 + (DD + 32) * P; BAR = 4 * P
bp = lambda x, a, b, o=2: sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
lp = lambda x, c, o=2: sosfilt(butter(o, c, fs=SR, output='sos'), x)
hp = lambda x, c, o=2: sosfilt(butter(o, c, 'high', fs=SR, output='sos'), x)
I = lambda t: int(max(0, t) * SR)
# ---------- musik ----------
w = wave.open('song/src.wav'); song = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768
mus = np.zeros((N, 2), np.float32)
def place(a, b, at, fi=.012, fo=.012):
    x = song[I(a):I(b)].copy(); n = len(x); e = np.ones(n, np.float32); k1, k2 = int(fi * SR), int(fo * SR)
    if k1: e[:k1] = np.linspace(0, 1, k1)
    if k2: e[-k2:] = np.minimum(e[-k2:], np.linspace(1, 0, k2))
    j = I(at); m = min(n, N - j); mus[j:j + m] += x[:m] * e[:m, None]
# drop diperpanjang tanpa terasa diulang: lompat hanya antar-bar yang awal ketukannya mirip (>=0.91)
def path(X):
    A, B = [0, 1, 2, 3], [4, 5, 6, 7]; ops = ['B5', 'A21', 'B6', 'B4', 'A10', 'B5', 'A21', 'B6', 'A10', 'B4']; ex = 0; i = 0
    while ex < X:
        o = ops[i % len(ops)]; i += 1
        if o[0] == 'A' and X - ex < 2: continue
        if o == 'B5': B.insert(B.index(5), 5); ex += 1
        elif o == 'B6': B.insert(B.index(6), 6); ex += 1
        elif o == 'B4': B.insert(0, 4); ex += 1
        elif o == 'A21': k = len(A) - 1 - A[::-1].index(2); A[k + 1:k + 1] = [1, 2]; ex += 2
        elif o == 'A10': k = A.index(1); A[k + 1:k + 1] = [0, 1]; ex += 2
    return A + B
A12 = [0, 1, 2, 1, 2, 2, 1, 0, 1, 2, 1, 3]  # lompatan: 2-1 .94, 2-2 .92, 1-0 .92, 1-3 .92
BE = {0: [4, 5, 6, 7], 1: [4, 5, 5, 6, 7], 2: [4, 4, 5, 6, 6, 7], 3: [4, 4, 5, 5, 6, 6, 7], 4: [4, 4, 5, 5, 5, 6, 6, 7]}
BARS = A12 + BE[K - 8] if (K - 8) in BE else path(K); print('bar drop 2', BARS, len(BARS))
bt = lambda n: P0 + n * P; XF = .012
# lagu: intro + drop 1 utuh (32 ketukan) → ekor outro 2 ketukan → build-up ketukan 7–19 (jeda) → drop 2 diperpanjang → outro di akhir malam
segs = [(max(0., -S0), bt(DD + 32), .25, XF), (bt(DD + 32), bt(DD + 32) + 2 * P, XF, .09), (bt(DD - 12), bt(DD), .09, XF)] + [(bt(DD + 4 * b), bt(DD + 4 + 4 * b), XF, XF) for b in BARS[:-1]] + [(bt(DD + 28), len(song) / SR, XF, .6)]
at = max(S0, 0.)
for k, (a, b, fi, fo) in enumerate(segs):
    pre = 0 if k == 0 else fi / 2; post = 0 if k == len(segs) - 1 else fo / 2
    place(a - pre, b + post, at - pre, fi, fo); at += b - a
print('drop1', round(S0 + bt(DD), 3), 'drop2', round(S0 + bt(DD + 32) + 2 * P + 12 * P, 3), 'musik akhir', round(at, 3))
mus = np.stack([hp(mus[:, 0], 28), hp(mus[:, 1], 28)], 1)
# ---------- SFX ----------
L = np.zeros(N); R = np.zeros(N); RV = np.zeros(N)  # RV = kirim ke reverb dalam ruang
def add(sig, at, pan=.5, g=1., rv=0.):
    j = I(at); n = min(len(sig), N - j)
    if n <= 0: return
    s = sig[:n] * g; L[j:j + n] += s * np.sqrt(1 - pan); R[j:j + n] += s * np.sqrt(pan); RV[j:j + n] += s * rv
def env(n, a=.01, r=.2):
    t = np.arange(n) / SR; T = n / SR; return np.minimum(1, t / max(a, 1e-4)) * np.minimum(1, np.maximum(0, (T - t) / max(r, 1e-4)))
noise = lambda d: rng.standard_normal(int(d * SR))
def varbp(x, fl, fh):
    y = np.empty_like(x); z1 = z2 = 0.; a1 = 1 - np.exp(-2 * np.pi * np.asarray(fh) / SR); a2 = 1 - np.exp(-2 * np.pi * np.asarray(fl) / SR)
    for i in range(len(x)): z1 += a1[i] * (x[i] - z1); z2 += a2[i] * (z1 - z2); y[i] = z1 - z2
    return y
def whoosh(at, d=.5, g=.5, up=True, pan=.5):
    n = int(d * SR); t = np.arange(n) / n; sh = np.sin(np.pi * t) ** 1.5; fc = 350 + 4200 * sh
    out = varbp(noise(d), fc * .35, fc * 1.4) * np.sin(np.pi * t) ** 2; out /= max(1e-6, np.abs(out).max()); add(out * .3, at - d / 2, pan, g)
def impact(at, g=.8, f0=58, d=1.6):
    n = int(d * SR); t = np.arange(n) / SR; f = f0 * (1 + 1.2 * np.exp(-t * 18)); ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * np.exp(-t * 3.2) + lp(noise(d), 900) * np.exp(-t * 14) * .5; add(s * .9, at, .5, g, .25)
def clank(at, g=.4, pan=.5, rv=.3, base=1.):
    d = .9; n = int(d * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for f, a, k in [(523, 1, 7), (1187, .7, 9), (2093, .5, 12), (3301, .35, 16), (4410, .2, 20)]: s += np.sin(2 * np.pi * f * base * t * (1 + .002 * rng.standard_normal())) * a * np.exp(-t * k)
    s += hp(noise(d), 1500) * np.exp(-t * 60) * .8; add(s * .35, at, pan, g, rv)
def rattle(at, d, g=.3, pan=.5):
    n = int(d * SR); s = np.zeros(n)
    for k in range(int(d * 22)):
        j = int(rng.random() * (n - 4000)); b = hp(noise(.08), 800) * np.exp(-np.arange(int(.08 * SR)) / SR * 50); s[j:j + len(b)] += b * (.4 + rng.random())
    s += bp(noise(d), 300, 2500) * .12; add(s * env(n, .05, .2) * .5, at, pan, g, .2)
def tone_bed(at, d, f, g, pan=.5, harm=(1, .5, .3), mod=0., rv=0., noi=0.):
    n = int(d * SR); t = np.arange(n) / SR; fm = f * (1 + mod * np.sin(2 * np.pi * .7 * t)); ph = 2 * np.pi * np.cumsum(fm) / SR
    s = sum(a * np.sin((i + 1) * ph) for i, a in enumerate(harm)); s += noi * bp(noise(d), f * 2, f * 12); add(s * env(n, .15, .3) * .25, at, pan, g, rv)
def grinder(at, d=.28, g=.35, pan=.6):
    n = int(d * SR); t = np.arange(n) / SR; s = bp(noise(d), 2800, 7500) * .7 + np.sin(2 * np.pi * (5200 + 300 * np.sin(2 * np.pi * 9 * t)) * t) * .15
    cr = np.zeros(n); ix = rng.integers(0, n, int(d * 300)); cr[ix] = rng.random(len(ix)); s += hp(cr, 3000) * .9; add(s * env(n, .03, .06), at, pan, g, .15)
def breaker(at, d, g=.45, pan=.55, hz=7.5):
    for k in range(int(d * hz)):
        tt = at + k / hz; n = int(.11 * SR); t = np.arange(n) / SR; s = (lp(noise(.11), 1600) * 1.2 + np.sin(2 * np.pi * 95 * t)) * np.exp(-t * 40)
        add(s * .55, tt, pan, g * (.8 + .4 * rng.random()), .15); clank(tt + .004, g * .12, pan, .05, 1.6)
def engine(at, d, f=28, g=.35, pan=.5, rv=0.):
    n = int(d * SR); t = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(f * (1 + .03 * np.sin(2 * np.pi * .4 * t))) / SR
    pulses = np.maximum(0, np.sin(ph)) ** 6; s = lp(pulses * (1 + .3 * noise(d)), 420) * 1.4 + lp(noise(d), 160) * .3; add(s * env(n, .4, .5), at, pan, g, rv)
def beeps(at, d, g=.12, pan=.4, rv=.0):
    for k in range(int(d / 1.0)):
        n = int(.45 * SR); t = np.arange(n) / SR; s = np.sign(np.sin(2 * np.pi * 1020 * t)) * .3 * env(n, .005, .01); add(lp(s, 3500), at + k, pan, g, rv)
def birds(at, d, g=.08, rate=1.2):
    for k in range(int(d * rate)):
        tt = at + rng.random() * d; n = int(.16 * SR); t = np.arange(n) / SR; f0 = 3000 + rng.random() * 2500
        s = np.sin(2 * np.pi * np.cumsum(f0 + 1400 * np.sin(2 * np.pi * (14 + rng.random() * 9) * t)) / SR) * env(n, .01, .06)
        for r in range(int(1 + rng.random() * 3)): add(s, tt + r * .19, rng.random(), g * (.5 + rng.random()))
def wind(at, d, g=.12, c=380):
    n = int(d * SR); t = np.arange(n) / SR; m = .55 + .45 * np.sin(2 * np.pi * .13 * t + rng.random() * 6) * np.sin(2 * np.pi * .041 * t)
    for pan in (.25, .75): add(lp(noise(d), c) * m * env(n, .8, .8) * .5, at, pan, g)
def crickets(at, d, g=.06):
    n = int(d * SR); t = np.arange(n) / SR
    for pan, f, r in ((.3, 4400, 17), (.7, 4700, 19)):
        s = np.sin(2 * np.pi * f * t) * (np.sin(2 * np.pi * r * t) > .2) * (np.sin(2 * np.pi * .9 * t + pan * 5) > -.2); add(s * env(n, 1.2, .8) * .4, at, pan, g)
def roll(at, d, g=.3, pan=.5, rv=0.):
    n = int(d * SR); t = np.arange(n) / SR; s = bp(noise(d), 180, 900) * (.7 + .3 * np.sin(2 * np.pi * 11 * t))
    ck = np.zeros(n); ix = rng.integers(0, n, int(d * 26)); ck[ix] = rng.random(len(ix)); s += bp(ck, 1500, 5000) * 2; add(s * env(n, .15, .25) * .5, at, pan, g, rv)
def room(at, d, g=.06):
    n = int(d * SR); s = lp(noise(d), 220) + bp(noise(d), 120, 180) * .3; add(s * env(n, .4, .4), at, .5, g, .6)
def riser(at, d, g=.25):
    n = int(d * SR); t = np.arange(n) / n; fc = 250 * 2 ** (t * 4.6); out = varbp(noise(d), fc * .5, np.minimum(18000, fc * 1.8)) * t ** 2; out /= max(1e-6, np.abs(out).max()); add(out * .35, at, .5, g, .2)
m = lambda n: M[n][0]
# intro SAP CRT
tone_bed(0, 4.4, 60, .12, harm=(1, .4, .2), noi=.2); add(hp(noise(2.4), 2000) * (rng.random(int(2.4 * SR)) > .985) * 1.1 * env(int(2.4 * SR), .02, 1.0), 0, .5, .22)
clank(.04, .15, .5, .1, 2.4); whoosh(.95, .7, .4); clank(1.55, .22, .4, .3, 1.9); clank(2.05, .22, .6, .3, 2.1); whoosh(4.0, .6, .35)
# kawasan
wind(4, 5.2, .1); birds(4.2, 4.8, .06, 1.3); engine(5, 3.5, 22, .05, .7)
# pembangunan (jam timeline → waktu film per shot cb)
import re as _re
_SRC = open('shots.js').read(); CK = {}
for _m in _re.finditer(r"\{n:'(cb\d)',[^\n]*?ck:(\[\[.*?\]\]),p:", _SRC): CK[_m[1]] = json.loads(_m[2])
def fc(c):
    for n in sorted(CK):
        a, b = M[n]; k = CK[n]; c0, c1 = k[0][1], k[-1][1]
        if c <= c1 or n == 'cb7': return a + (c - c0) * k[-1][0] / (c1 - c0)
import collections as _co; TBJ = _co.defaultdict(list, json.load(open('tb.json'))['tb']); c = fc
if sum(map(len, TBJ.values())) > 700:   # kompleks banyak gudang: jarangkan supaya bunyi tidak menumpuk
    for k in list(TBJ):
        o = []
        for q in TBJ[k]:
            if not o or q[0] - o[-1][0] >= .5: o.append(q)
        TBJ[k] = o
def crackle(at, d, g=.12, pan=.5):
    n = int(max(.05, d) * SR); x = hp(noise(n / SR + 2 / SR)[:n], 2500) * (rng.random(n) > .9) * (.5 + .5 * np.sin(np.arange(n) / SR * 2 * np.pi * 6) ** 2); add(x * env(n, .05, .2), at, pan, g, .15)
def tap(at, g=.12, f=320, pan=.5):
    n = int(.07 * SR); t = np.arange(n) / SR; x = np.sin(2 * np.pi * f * t) * np.exp(-t * 70) + hp(noise(n / SR), 1500)[:n] * np.exp(-t * 120) * .3; add(x, at, pan, g, .1)
ev = lambda st: fc((st + .62) / (.62 - .0004) * 13)
for k in range(3): clank(ev(-.56) + k * .13, .32, .35 + .15 * k, .2, .8 + .1 * k)
tone_bed(ev(-.5), .65, 98, .22, harm=(1, .6, .3, .2), mod=.02, noi=.5)
rattle(ev(-.445), .45, .45, .62); clank(ev(-.43), .3, .6, .25, 1.2); rattle(ev(-.39), .5, .45, .35); clank(ev(-.345), .3, .35, .25, 1.1)
tone_bed(ev(-.336), ev(-.17) - ev(-.336), 190, .2, .35, harm=(1, .35, .2, .1), mod=.05, noi=.3); engine(ev(-.336), ev(-.17) - ev(-.336), 26, .15, .35)
for k in range(7): grinder(ev(-.322 + k * .012) - .12, .26, .3, .62)
for k in range(4): grinder(ev(-.225 + k * .012) - .12, .24, .26, .66)
beeps(ev(-.3), 1.6, .07, .3)
breaker(ev(-.165), ev(-.04) - ev(-.165), .4, .55); engine(ev(-.172), ev(-.035) - ev(-.172), 31, .18, .7); engine(ev(-.058), ev(0) - ev(-.058) + .3, 24, .2, .45)
engine(c(13.0), c(18.8) - c(13.0), 34, .16, .65); breaker(c(13.4), c(18.6) - c(13.4), .16, .4, hz=11)
engine(c(14.2), c(21.2) - c(14.2), 27, .13, .35); tone_bed(c(15.6), c(22.6) - c(15.6), 46, .15, .5, harm=(1, .6, .3), mod=.15, noi=.3)
for tb, x in TBJ['pedestal'][::2]: rattle(c(tb) - .05, .18, .1, .5)
for tb, x in TBJ['sloof'][::3]: tap(c(tb), .1, 260, .5)
engine(c(21.6), c(53.8) - c(21.6), 24, .15, .5, rv=.1); beeps(c(21.8), c(24.4) - c(21.8), .06, .5)
for tb, x in TBJ['kolom']: clank(c(tb), .3, .3 if x < 29.5 else .7, .25, 1.0); rattle(c(tb) + .06, .16, .13, .3 if x < 29.5 else .7)
impact(J['TD1'], .5, 54, 1.7)
for tb, x in TBJ['kuda']: crackle(c(tb - 2.5), c(tb - 1.5) - c(tb - 2.5), .12); clank(c(tb), .38, .5, .35, .75); impact(c(tb), .22, 64, .9)
rattle(c(51.2), c(55.6) - c(51.2), .13, .45)
for tb, x in TBJ['gording'][::3]: clank(c(tb), .12, .5, .3, 1.6)
for k in range(10): clank(c(57.8) + k * (c(63.6) - c(57.8)) / 10, .14, .3 + .04 * k, .25, 1.3)
roll(c(57.8), c(63.6) - c(57.8), .12, .55); rattle(c(64.8), c(67.6) - c(64.8), .12, .6)
for k in range(16): tap(c(68.4) + k * (c(73.8) - c(68.4)) / 16, .11, 340 + 40 * (k % 3), .35 + .3 * (k % 2))
tone_bed(c(73.8), c(77.6) - c(73.8), 44, .15, .5, harm=(1, .6, .3), mod=.15, noi=.4); wind(c(74.2), c(77.4) - c(74.2), .07, 900)
roll(c(78.6), .9, .25, .4); clank(c(80.6), .22, .6, .3, 1.1)
for k in range(4): clank(c(81.6) + k * .35, .14, .5, .3, 1.4)
whoosh(M['cb7'][1] - .35, .6, .3)
impact(J['TD2'], .42, 60, 1.5); whoosh(J['TD2'] - .45, .5, .25)
j = m('jalan'); wind(j, M['jalan'][1] - j, .08); birds(j, 3, .06); engine(j + .6, 2.8, 30, .22, .2); whoosh(j + 2.0, 1.6, .25, pan=.3)
g0 = m('gerbang'); roll(g0 + .4, 3.0, .32, .55); clank(g0 + 3.4, .3, .55, .2, .9); birds(g0, 4, .05)
h = m('halaman'); wind(h, 4.1, .07); beeps(h + .5, 3, .04, .7); birds(h, 4, .06); engine(h, 4, 20, .06, .4)
s_ = m('sosoran'); wind(s_, 3.4, .12, 520); rattle(s_ + 1.2, .6, .08, .7)
# dalam gudang
mk = m('masuk'); roll(mk, 1.8, .3, .45, .3); room(mk + 1.4, M['rangka'][1] - mk - 1.4, .07); tone_bed(mk + 2.0, 2.7, 640, .07, .6, harm=(1, .3), mod=.08, rv=.4); beeps(mk + 3.0, 1.7, .05, .65, .5)
rk = m('rak'); tone_bed(rk, 3.3, 700, .07, .4, harm=(1, .3), mod=.1, rv=.4); clank(rk + 1.2, .18, .35, .7, .7)
rg = m('rangka'); clank(rg + 1.5, .08, .6, .8, 2.6); clank(rg + 2.6, .06, .4, .8, 2.9)
st = m('struktur'); wind(st, 4.7, .1, 600)
for k, tt in enumerate([.5, 1.3, 2.1, 2.9]): clank(st + tt, .1, .3 + k * .13, .5, 2.2 + k * .15)
sp = m('spek2'); room(sp, M['spek2'][1] - sp, .06); tone_bed(sp, M['spek2'][1] - sp, 660, .05, .5, harm=(1, .3), mod=.08, rv=.4)
def tick(at, g=.12, f=1900, pan=.5):
    n = int(.09 * SR); t = np.arange(n) / SR; x = (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 2.01 * t)) * np.exp(-t * 55) + hp(rng.standard_normal(n), 3000) * np.exp(-t * 160) * .25; add(x, at, pan, g, .25)
CJ = json.load(open('spek2.json'))
for q in CJ['cl']:
    t0, t1 = q['t']; t1 = min(t1, M['spek2'][1] - sp - .15); pn = .5
    tick(sp + t0, .2, 1700, pn); tick(sp + t0 + .3, .08, 2600, pn)
    if len(q['P']) > 1 and t0 + 1.95 < t1: tick(sp + t0 + 1.95, .07, 2300, pn)
whoosh(sp + 4.1, .5, .12)
pt = m('potongan'); riser(pt + .2, 5.0, .12); tone_bed(pt, 5.4, 44, .25, harm=(1, .5), noi=.05)
ml = m('malam'); wind(ml, 7.4, .06); birds(ml, 3.0, .05, .8); crickets(ml + 2.0, 5.6, .05); clank(ml + .6 * 7.375, .2, .5, .2, 1.4); tone_bed(ml + .6 * 7.375, 7.375 * .4, 100, .05, harm=(1, .5, .25))
impact(M['malam'][1], .3, 75, 1.6); whoosh(M['malam'][1], .6, .25)
for n, (a, b) in M.items():
    if n not in ('kawasan', 'masuk', 'malam', 'halaman', 'cb1'): whoosh(a, .45, .12 if n.startswith('cb') else .16, pan=.5)
# reverb ruang
ir = rng.standard_normal(int(1.8 * SR)) * np.exp(-np.arange(int(1.8 * SR)) / SR * 3.4); ir = lp(ir, 5000); ir /= np.sqrt((ir ** 2).sum())
rv = fftconvolve(RV, ir)[:N] * .7; L += rv; R += np.roll(rv, 431)
sfx = np.stack([hp(L, 30), hp(R, 30)], 1).astype(np.float32)
tg = np.full(N, 3.3); ra, rb = I(M['cb1'][0] + .2), I(M['cb7'][1] - .2); tg[ra:rb] = 1.6; tg[:I(4.0)] = 2.2; tg = lp(lp(tg, 2), 2); sfx *= tg[:, None].astype(np.float32)
# ducking musik oleh SFX (lembut, maks -4 dB)
e = np.sqrt(np.convolve((sfx ** 2).mean(1), np.ones(int(.05 * SR)) / int(.05 * SR), 'same')); e = lp(e, 4); ref = np.percentile(e[e > 1e-5], 95) if (e > 1e-5).any() else 1
gr = 1 - .45 * np.clip(e / ref, 0, 1); gr = lp(gr, 3); mus *= gr[:, None]
mix = mus * .9 + sfx * 1.15
fo = np.ones(N); k2 = int(.9 * SR); end = I(D); fo[end - k2:end] = np.linspace(1, 0, k2); fo[end:] = 0; mix *= fo[:, None]
mix = np.tanh(mix / max(1e-6, np.abs(mix).max()) * 1.3) * .9
np.save('/tmp/bus.npy', np.stack([mus[:end].mean(1), sfx[:end].mean(1)])); wavfile.write('snd2.wav', SR, (mix[:end] * 32767).astype(np.int16)); print('ok', round(D, 2))
