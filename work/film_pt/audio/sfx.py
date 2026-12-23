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
