#!/usr/bin/env python3
"""Find a track's tempo, beats and energy, and where to start it so cuts and the reveal land on the music.

  python3 music_fit.py TRACK --duration 18.4 --cuts 2.0,4.2,6.1 --reveal 9.5
"""
import argparse, json, subprocess, sys
import numpy as np
R, H = 22050, 256
def load(f):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vn", "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True)
    if r.returncode or not r.stdout: sys.exit("Cannot read the track: " + r.stderr.decode()[-300:])
    return np.frombuffer(r.stdout, np.float32)
def onsets(x):
    N = 1024; n = 1 + max(0, len(x) - N) // H; w = np.hanning(N)
    S = np.log1p(50 * np.array([np.abs(np.fft.rfft(x[i*H:i*H+N] * w))[:300] for i in range(n)]))
    D = np.maximum(0, np.diff(S, axis=0, prepend=S[:1])); k = int(R / H * .8)
    def flat(f): f = np.maximum(0, f - np.convolve(f, np.ones(k) / k, "same")); return f / (f.std() + 1e-9)
    return flat(D[:, 1:8].mean(1)) + .4 * flat(D.mean(1))  # kick and bass lead, so beats do not lock to off-beat hats
def beats(o):
    fr = R / H; z = o - o.mean(); a = np.correlate(z, z, "full")[len(z)-1:]
    lags = np.arange(int(fr * 60 / 185), min(int(fr * 60 / 65), len(a) - 1))
    sc = a[lags] * np.exp(-.5 * (np.log2(60 * fr / lags / 118) / .7) ** 2); i = int(sc.argmax()); L = float(lags[i])
    if 0 < i < len(sc) - 1:
        d = sc[i-1] - 2 * sc[i] + sc[i+1]; L += .5 * (sc[i-1] - sc[i+1]) / d if d else 0
    s, back = o.astype(float).copy(), -np.ones(len(o), int); lo, hi = int(L / 2), int(L * 2)
    pen = -120 * np.log(np.arange(hi, lo - 1, -1) / L) ** 2
    for t in range(hi, len(o)):
        c = s[t-hi:t-lo+1] + pen; j = int(c.argmax()); s[t] += c[j]; back[t] = t - hi + j
    t = len(o) - int(L) + int(s[-int(L):].argmax()); b = []
    while t >= 0: b.append(t); t = back[t]
    b = np.array(b[::-1]) * H / R + 512 / R
    return b, 60 / np.median(np.diff(b)) if len(b) > 2 else 60 * fr / L
def main():
    p = argparse.ArgumentParser(); p.add_argument("track"); p.add_argument("--duration", type=float); p.add_argument("--cuts", default=""); p.add_argument("--reveal", type=float)
    a = p.parse_args(); x = load(a.track); n = len(x) / R; b, bpm = beats(onsets(x))
    half = int(R / 2); e = np.array([20 * np.log10(np.sqrt(np.mean(x[i:i+half] ** 2)) + 1e-6) for i in range(0, len(x) - half + 1, half)])
    jump = np.array([e[i:i+4].mean() - e[max(0, i-4):i].mean() if i >= 2 else 0 for i in range(len(e))]); drop = float(jump.argmax() / 2) if len(jump) and jump.max() > 3 else None
    if drop is not None:  # the exact beat where it gets louder
        rms = lambda t, u: np.sqrt(np.mean(x[max(0, int(t * R)):max(1, int(u * R))] ** 2) + 1e-9); near = [q for q in b if abs(q - drop) < 1.2 and q > .5]
        if near: drop = float(max(near, key=lambda q: rms(q - .03, q + .4) / rms(q - .45, q - .05)))
    print(f"Length {n:.1f}s | about {bpm:.0f} BPM (could be read as half or double) | {len(b)} beats")
    print("Biggest lift: " + (f"{drop:.2f}s (+{jump.max():.0f} dB)" if drop is not None else "none, energy is steady"))
    lo = np.percentile(e, 5); print("Energy per 0.5s: " + "".join(" .:-=+*#%@"[int(np.clip((v - lo) / max(1, e.max() - lo) * 9, 0, 9))] for v in e))
    if not a.duration: return
    if n < a.duration: print(f"Track is shorter than the ad ({a.duration:.1f}s). Get a longer one; looping is usually audible."); return
    cuts = [float(c) for c in a.cuts.split(",") if c.strip()]; res = []
    for s in np.arange(0, n - a.duration + .001, .02):
        near = lambda c: np.abs(b - (s + c)).min(); sc = np.mean([np.exp(-(near(c) / .06) ** 2) for c in cuts]) if cuts else np.exp(-(near(0) / .06) ** 2)
        if a.reveal is not None: sc += .6 * np.exp(-(near(a.reveal) / .05) ** 2) + (.9 * np.exp(-((s + a.reveal - drop) / .12) ** 2) if drop is not None else 0)
        seg = e[int(s*2):int((s + a.duration) * 2)]; sc -= .5 * np.mean(seg < e.max() - 25) if len(seg) else 0
        res.append((float(sc), float(s)))
    pick = []
    for sc, s in sorted(res, reverse=True):
        if all(abs(s - q) > 1 for _, q in pick): pick.append((sc, s))
        if len(pick) == 3: break
    for r, (sc, s) in enumerate(pick):
        print(f"{'Best' if not r else 'Other'} start {s:.2f}s  score {sc:.2f}")
        if not r:
            for c in cuts: q = b[np.abs(b - s - c).argmin()] - s; print(f"   cut {c:6.2f}  nearest beat {q:6.2f}  ({q - c:+.2f}s)")
main()
