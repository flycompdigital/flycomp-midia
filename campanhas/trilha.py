"""Trilha original de fundo (46 s, 100 BPM): pad + arpejo + batida suave.
Uso: python3 trilha.py saida.wav duracao_s"""
import sys
import numpy as np
from scipy.io import wavfile

SR = 44100
out, dur = sys.argv[1], float(sys.argv[2])
n = int(SR * dur)
t = np.arange(n) / SR
bpm = 100
beat = 60 / bpm
bar = 4 * beat

def note(m):
    return 440 * 2 ** ((m - 69) / 12)

# Am - F - C - G (uma por compasso)
chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
mix = np.zeros(n)

# Pad: senoides levemente desafinadas, com envelope suave por compasso
pad = np.zeros(n)
for i in range(int(dur / bar) + 1):
    s, e = int(i * bar * SR), min(int((i + 1) * bar * SR + 0.3 * SR), n)
    if s >= n:
        break
    tt = np.arange(e - s) / SR
    env = np.minimum(1, tt / 0.6) * np.minimum(1, (e - s) / SR - tt) ** 0.5
    for m in chords[i % 4]:
        f = note(m)
        for d in (-0.15, 0.15):
            pad[s:e] += np.sin(2 * np.pi * (f + d) * tt) * env
    # baixo
    fb = note(chords[i % 4][0] - 12)
    pad[s:e] += 0.8 * np.sin(2 * np.pi * fb * tt) * env
mix += 0.06 * pad

# Arpejo em colcheias (pluck), entra depois de 4 s
arp = np.zeros(n)
step = beat / 2
k = 0
while k * step < dur:
    s = int(k * step * SR)
    i = int((k * step) // bar) % 4
    m = chords[i][k % 3] + 12
    L = min(int(0.35 * SR), n - s)
    tt = np.arange(L) / SR
    f = note(m)
    arp[s:s + L] += (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 9) * np.minimum(1, tt / 0.004) * np.minimum(1, (L / SR - tt) / 0.05)
    k += 1
arp *= np.clip((t - 4) / 2, 0, 1)
mix += 0.05 * arp

# Batida: kick suave nos tempos 1 e 3, hi-hat nos contratempos, entra depois de 8 s
rng = np.random.default_rng(33)
drums = np.zeros(n)
k = 0
while k * beat < dur:
    s = int(k * beat * SR)
    if k % 2 == 0:
        L = min(int(0.25 * SR), n - s)
        tt = np.arange(L) / SR
        f = 90 * np.exp(-tt * 18) + 45
        drums[s:s + L] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 14)
    s2 = int((k + 0.5) * beat * SR)
    if s2 < n:
        L = min(int(0.05 * SR), n - s2)
        noise = rng.standard_normal(L)
        noise = np.diff(np.concatenate([[0], noise]))  # agudo
        drums[s2:s2 + L] += 0.25 * noise * np.exp(-np.arange(L) / SR * 80)
    k += 1
drums *= np.clip((t - 8) / 1, 0, 1)
mix += 0.12 * drums

# Fade in/out e normalização
mix *= np.clip(t / 1.5, 0, 1) * np.clip((dur - t) / 2.5, 0, 1)
mix /= np.max(np.abs(mix)) + 1e-9
mix *= 0.8
st = np.stack([mix, np.roll(mix, int(0.012 * SR))], axis=1)  # leve abertura estéreo
wavfile.write(out, SR, (st * 32767).astype(np.int16))
