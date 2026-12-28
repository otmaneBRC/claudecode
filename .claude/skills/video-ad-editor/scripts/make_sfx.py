#!/usr/bin/env python3
"""Free built-in sound effects, made from scratch.   python3 make_sfx.py OUTDIR"""
import sys, wave
from pathlib import Path
import numpy as np
R = 48000
def t(d): return np.arange(int(R * d)) / R
def noise(d, seed=1): return np.random.default_rng(seed).normal(0, 1, int(R * d))
def band(x, centre, width):
    """Noise through a moving band: overlapping FFT windows, centre and width in Hz per window."""
    N, H = 2048, 512; w = np.hanning(N); y = np.zeros(len(x) + N); x = np.pad(x, (0, N)); f = np.fft.rfftfreq(N, 1 / R)
    for i in range(0, len(x) - N, H):
        p = min(1, i / max(1, len(x) - 2 * N)); y[i:i+N] += np.fft.irfft(np.fft.rfft(x[i:i+N] * w) * np.exp(-((f - centre(p)) / width(p)) ** 2)) * w
    return y[:len(x) - N]
def whoosh(d=.42, lo=500, hi=3800, s=1):
    p = np.linspace(0, 1, int(R * d)); hump = lambda q: np.exp(-((q - .5) / .24) ** 2)
    return band(noise(d, s), lambda q: lo + (hi - lo) * hump(q), lambda q: 350 + 1300 * hump(q)) * np.exp(-((p - .5) / .19) ** 2)
def pop(): x = t(.11); return np.sin(2 * np.pi * (420 * x + 900 * x ** 2 * 6)) * np.exp(-x * 42)
def click(): x = t(.06); return (noise(.06, 3) * np.exp(-x * 420) + .7 * np.sin(2 * np.pi * 2300 * x) * np.exp(-x * 160))
def impact(): x = t(.7); return np.sin(2 * np.pi * (46 * x + 5.5 * (1 - np.exp(-x * 24)))) * np.exp(-x * 6.5) + .22 * band(noise(.7, 4), lambda q: 500, lambda q: 700) * np.exp(-x * 26)
def riser(d=1.1):
    p = np.linspace(0, 1, int(R * d)); y = band(noise(d, 5), lambda q: 500 + 5500 * q ** 2, lambda q: 500 + 900 * q) * p ** 2.2; y[-600:] *= np.linspace(1, 0, 600); return y
def ding(): x = t(.9); return sum(a * np.sin(2 * np.pi * f * x) * np.exp(-x * k) for f, a, k in ((1318.5, 1, 5), (1975.5, .55, 6), (2637, .3, 9)))
def shutter():
    y = np.zeros(int(R * .16)); c = click(); y[:len(c)] += c; y[int(R * .07):int(R * .07) + len(c)] += .8 * c; return y
ALL = dict(whoosh=whoosh, swish=lambda: whoosh(.24, 1500, 6500, 2), pop=pop, click=click, impact=impact, riser=riser, ding=ding, shutter=shutter)
def build(out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    for n, f in ALL.items():
        y = f(); y = y / np.abs(y).max() * .7; y[-200:] *= np.linspace(1, 0, 200)
        with wave.open(str(out / f"{n}.wav"), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((y * 32767).astype("<i2").tobytes())
    return out
if __name__ == "__main__": print(*sorted(build(sys.argv[1] if len(sys.argv) > 1 else "sfx").glob("*.wav")), sep="\n")
