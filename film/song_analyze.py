#!/usr/bin/env python3
"""Analisis lagu untuk film: periode ketukan P, ketukan pertama P0, ketukan drop d (awal bagian paling keras setelah build-up),
dan skor kemiripan antar-bar di drop (untuk memperpanjang drop tanpa terasa diulang).
pemakaian: song_analyze.py <file audio/video> <folder kerja>  → <kerja>/song/src.wav + song.json"""
import sys, os, json, subprocess, numpy as np, librosa
src, wd = sys.argv[1], sys.argv[2]; os.makedirs(f'{wd}/song', exist_ok=True); wav = f'{wd}/song/src.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vn', '-ac', '2', '-ar', '48000', '-c:a', 'pcm_s16le', wav], check=True)
y, sr = librosa.load(wav, sr=22050, mono=True); dur = len(y) / sr
oenv = librosa.onset.onset_strength(y=y, sr=sr, hop_length=256)
tempo, beats = librosa.beat.beat_track(onset_envelope=oenv, sr=sr, hop_length=256, units='time', tightness=120)
bt = np.asarray(beats); P = float(np.median(np.diff(bt))) if len(bt) > 8 else 60 / float(np.atleast_1d(tempo)[0])
# fase: cocokkan grid P ke semua ketukan (median residu)
ot = librosa.frames_to_time(np.arange(len(oenv)), sr=sr, hop_length=256); on = (oenv - oenv.mean()) / (oenv.std() + 1e-9)
def score(Pc, ph): t = ph + np.arange(int((dur - ph) / Pc)) * Pc; return float(np.interp(t, ot, on).mean())
bestS = -9
for Pc in np.arange(P * .96, P * 1.04, .0004):
    for ph in np.arange(0, Pc, .004):
        sc = score(Pc, ph)
        if sc > bestS: bestS, P1, Q0 = sc, Pc, ph
for Pc in np.arange(P1 - .0005, P1 + .0005, .00002):
    for ph in np.arange(Q0 - .006, Q0 + .006, .0005):
        sc = score(Pc, ph)
        if sc > bestS: bestS, P1, Q0 = sc, Pc, ph
P, P0 = float(P1), float(Q0 % P1)
nb = int((dur - P0) / P); T = P0 + np.arange(nb + 1) * P
rms = librosa.feature.rms(y=y, frame_length=2048, hop_length=256)[0]; tr = librosa.frames_to_time(np.arange(len(rms)), sr=sr, hop_length=256)
low = librosa.feature.spectral_contrast(y=y, sr=sr, hop_length=256)[0]
def seg(a, b, v): m = (tr >= a) & (tr < b); return float(v[m].mean()) if m.any() else 0.
E = np.array([seg(T[i], T[i] + P, rms) for i in range(nb)])
# kandidat drop: ketukan i (kelipatan 4 dari fase bar), energi 8 ketukan sesudah ≫ 8 ketukan sebelum, i ≥ 12, cukup panjang sesudahnya
best, d = -1, None
for off in range(4):
    for i in range(max(12, off), nb - 33):
        if (i - off) % 4: continue
        a, b = E[i - 8:i].mean(), E[i:i + 8].mean(); s = (b - a) / (a + 1e-6) + .5 * b / (E.max() + 1e-6)
        if s > best: best, d, bo = s, i, off
d = d if d is not None else min(19, max(12, nb // 3))
# kemiripan bar di drop (chroma+onset per bar) untuk lompatan
C = librosa.feature.chroma_cqt(y=y, sr=sr, hop_length=256); ct = librosa.frames_to_time(np.arange(C.shape[1]), sr=sr, hop_length=256)
def bv(k): a = T[min(nb, d + 4 * k)]; m = (ct >= a) & (ct < a + 4 * P); v = C[:, m].mean(1) if m.any() else np.zeros(12); return v / (np.linalg.norm(v) + 1e-9)
V = [bv(k) for k in range(8)]; SIM = [[round(float(V[i] @ V[j]), 3) for j in range(8)] for i in range(8)]
out = {'P': round(P, 8), 'P0': round(P0, 8), 'd': int(d), 'bpm': round(60 / P, 2), 'dur': round(dur, 3), 'beats': nb, 'sim': SIM, 'src': os.path.basename(src)}
json.dump(out, open(f'{wd}/song.json', 'w'), indent=1); print(json.dumps({k: out[k] for k in ('P', 'P0', 'd', 'bpm', 'dur')}))
