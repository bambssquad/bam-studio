/* Suara: semua disintesis WebAudio, tanpa file. AudioContext baru dibuat di nyala(), jadi panggil dari ketukan pengguna. */
const Suara = (() => {
  let ac = null, out = null, nois = null, gm = null, an = null, tKriet = 0;
  const now = () => ac.currentTime, jepit = v => Math.max(0, Math.min(1, +v || 0));
  const aman = f => (...a) => { try { if (S.aktif && ac) return f(...a) } catch (e) {} };
  // derau putih 2 detik, dipakai bersama
  const derau = () => {
    if (nois) return nois;
    nois = ac.createBuffer(1, ac.sampleRate * 2, ac.sampleRate);
    const d = nois.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    return nois;
  };
  const amp = (t, puncak, serang, lepas) => {
    const g = ac.createGain();
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(Math.max(puncak, 0.0002), t + serang);
    g.gain.exponentialRampToValueAtTime(0.0001, t + serang + lepas);
    g.connect(out);
    return g;
  };
  const nada = (f, t, puncak, lama, tipe = 'sine', f2, serang = .005) => {
    const o = ac.createOscillator();
    o.type = tipe;
    o.frequency.setValueAtTime(f, t);
    if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + lama);
    o.connect(amp(t, puncak, serang, lama));
    o.start(t); o.stop(t + serang + lama + .05);
  };
  const desis = (t, puncak, lama, tipe, f, q = 1, f2, serang = .003) => {
    const s = ac.createBufferSource(), b = ac.createBiquadFilter();
    s.buffer = derau(); s.loop = true;
    b.type = tipe; b.Q.value = q;
    b.frequency.setValueAtTime(f, t);
    if (f2) b.frequency.exponentialRampToValueAtTime(f2, t + lama);
    s.connect(b); b.connect(amp(t, puncak, serang, lama));
    s.start(t, Math.random()); s.stop(t + serang + lama + .05);
  };
  // sumber menerus (gemuruh, angin): dibuat sekali, volumenya digeser tiap frame
  const terus = (tipe, f, q) => {
    const s = ac.createBufferSource(), b = ac.createBiquadFilter(), g = ac.createGain();
    s.buffer = derau(); s.loop = true; b.type = tipe; b.frequency.value = f; b.Q.value = q; g.gain.value = 0;
    s.connect(b); b.connect(g); g.connect(out); s.start();
    return { b, g };
  };
  const S = {
    aktif: false,
    nyala() {
      try {
        const A = globalThis.AudioContext || globalThis.webkitAudioContext;
        if (!A) return false;
        if (!ac) {
          ac = new A();
          const k = ac.createDynamicsCompressor();
          out = ac.createGain(); out.gain.value = .5;
          out.connect(k); k.connect(ac.destination);
        }
        if (ac.state === 'suspended') { const p = ac.resume(); if (p && p.catch) p.catch(() => {}) }
        out.gain.setTargetAtTime(.5, now(), .05);
        S.aktif = true;
        return true;
      } catch (e) { S.aktif = false; return false }
    },
    mati() {
      try { if (ac) { out.gain.setTargetAtTime(0, now(), .04); setTimeout(() => { try { if (!S.aktif) ac.suspend() } catch (e) {} }, 300) } } catch (e) {}
      S.aktif = false;
    },
    klik: aman(() => { const t = now(); nada(1500, t, .07, .03, 'triangle', 900, .001) }),
    // makin berat makin rendah dan panjang
    taruh: aman((kN = 5) => {
      const t = now(), b = jepit(Math.log10(1 + Math.max(0, kN)) / 2.2);
      nada(150 - 85 * b, t, .22 + .25 * b, .12 + .3 * b, 'sine', 70 - 35 * b);
      desis(t, .08 + .12 * b, .05 + .1 * b, 'lowpass', 900 - 500 * b, .7);
    }),
    // rasio 0,7 ke bawah diam; naik sampai 1,6. Dibatasi sendiri supaya boleh dipanggil tiap frame
    kriet: aman((rasio = 1) => {
      const k = jepit((rasio - .7) / .9), t = now();
      if (k <= 0 || t - tKriet < .5 - .3 * k) return;
      tKriet = t;
      const n = 2 + Math.round(6 * k), f = 170 + 260 * k;
      for (let i = 0; i < n; i++) {
        const a = t + i * (.05 - .02 * k) + Math.random() * .02;
        desis(a, .05 + .13 * k, .04 + .03 * k, 'bandpass', f * (1 + .25 * i / n) * (.95 + Math.random() * .1), 14);
      }
      nada(f * .5, t, .03 + .05 * k, .25, 'sawtooth', f * .56, .04);
    }),
    retak: aman(() => {
      const t = now();
      desis(t, .4, .05, 'highpass', 1800, .7);
      desis(t + .015, .25, .12, 'bandpass', 900, 2, 300);
      for (let i = 0; i < 4; i++) desis(t + .05 + Math.random() * .2, .1, .02, 'highpass', 2500 + Math.random() * 2000, 1);
    }),
    runtuh: aman(() => {
      const t = now();
      nada(75, t, .5, 1.6, 'sine', 28);
      desis(t, .5, 1.9, 'lowpass', 700, .6, 90, .04);
      for (let i = 0; i < 16; i++) {
        const a = t + .1 + Math.pow(Math.random(), 1.4) * 1.7;
        desis(a, .22 * (1 - (a - t) / 2.4), .05 + Math.random() * .1, 'bandpass', 250 + Math.random() * 1100, 2.5);
      }
    }),
    // satu nada per bintang, lalu akor penutup
    lulus: aman((bintang = 1) => {
      const t = now(), n = Math.max(1, Math.min(3, Math.round(bintang) || 1)), f = [523.25, 659.25, 783.99];
      for (let i = 0; i < n; i++) { nada(f[i], t + i * .13, .16, .4, 'triangle'); nada(f[i] * 2, t + i * .13, .04, .25) }
      const a = t + n * .13 + .02;
      (n === 3 ? [523.25, 783.99, 1046.5] : [f[n - 1]]).forEach(q => nada(q, a, .1, .3 + .3 * n, 'sine'));
    }),
    gemuruh: aman((x = 0) => {
      x = jepit(x);
      if (!gm) { if (x <= 0) return; gm = terus('lowpass', 60, .8) }
      gm.g.gain.setTargetAtTime(.85 * x, now(), .06);
      gm.b.frequency.setTargetAtTime(55 + 90 * x, now(), .06);
    }),
    angin: aman((x = 0) => {
      x = jepit(x);
      if (!an) { if (x <= 0) return; an = terus('bandpass', 350, 1.2) }
      const t = now(), h = 1 + .25 * Math.sin(t * .9) + .15 * Math.sin(t * 2.3);
      an.g.gain.setTargetAtTime(.3 * x * h, t, .15);
      an.b.frequency.setTargetAtTime((280 + 520 * x) * h, t, .2);
    }),
  };
  return S;
})();
if (typeof module !== 'undefined') module.exports = Suara;
globalThis.Suara = Suara;
