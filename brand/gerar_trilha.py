"""Gera uma trilha de fundo ORIGINAL (sem direitos de terceiros) para os Reels da FlyComp.
Estilo: corporativo/tecnologia, calmo e positivo (pad + arpejo + batida leve).
Uso: python3 brand/gerar_trilha.py saida.wav [duracao_s] [semente]
A semente muda a progressão/arpejo para variar entre semanas."""
import sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter, fftconvolve

SR = 44100
out = sys.argv[1] if len(sys.argv) > 1 else "trilha.wav"
DUR = float(sys.argv[2]) if len(sys.argv) > 2 else 20.0
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
rng = np.random.default_rng(seed)

BPM = 104
beat = 60 / BPM
bar = 4 * beat
N = int(SR * (DUR + 2))
t_all = np.arange(N) / SR
mix = np.zeros((N, 2))

def hz(m): return 440 * 2 ** ((m - 69) / 12)

# progressões (acordes em MIDI), escolhidas pela semente
PROGS = [
    [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 59], [55, 59, 62, 66]],   # Am7 Fmaj7 Cmaj7 G(add)
    [[50, 53, 57, 60], [55, 58, 62, 65], [48, 52, 55, 59], [53, 57, 60, 64]],   # Dm7 Gm7 Cmaj7 Fmaj7
    [[52, 55, 59, 62], [48, 52, 55, 59], [55, 59, 62, 65], [50, 54, 57, 61]],   # Em7 Cmaj7 G7 Dmaj7
]
prog = PROGS[seed % len(PROGS)]

def add(sig, start, gain=1.0, pan=0.0):
    i = int(start * SR); j = min(N, i + len(sig))
    if i >= N: return
    l = np.cos((pan + 1) * np.pi / 4); r = np.sin((pan + 1) * np.pi / 4)
    mix[i:j, 0] += sig[: j - i] * gain * l
    mix[i:j, 1] += sig[: j - i] * gain * r

def env(n, a, d, s, rl):
    e = np.ones(n) * s
    na, nd, nr = int(a * SR), int(d * SR), int(rl * SR)
    e[:na] = np.linspace(0, 1, na)
    e[na:na + nd] = np.linspace(1, s, len(e[na:na + nd]))
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e

def lp(x, fc, order=2):
    b, a = butter(order, fc / (SR / 2)); return lfilter(b, a, x)

nbars = int(np.ceil(DUR / bar)) + 1
for k in range(nbars):
    ch = prog[k % len(prog)]; t0 = k * bar
    # pad: serras desafinadas, filtradas
    n = int((bar + 0.6) * SR); tt = np.arange(n) / SR
    pad = np.zeros(n)
    for m in ch:
        for det in (-0.08, 0.08):
            f = hz(m + det)
            pad += 2 * ((tt * f) % 1) - 1
    pad = lp(pad, 1400) * env(n, 0.5, 0.3, 0.8, 0.6) / 8
    add(pad, t0, 0.16, 0.0)
    # baixo
    n = int(bar * SR); tt = np.arange(n) / SR
    bs = np.sin(2 * np.pi * hz(ch[0] - 12) * tt) * env(n, 0.02, 0.4, 0.6, 0.2)
    add(bs, t0, 0.22)
    # arpejo em colcheias
    if k == 0: pattern = [0, 1, 2, 3, 2, 1, 3, 2]
    elif k % 4 == 0: pattern = list(rng.permutation(pattern))
    for s in range(8):
        m = ch[pattern[s] % 4] + 12
        n = int(0.5 * SR); tt = np.arange(n) / SR
        note = (np.sin(2 * np.pi * hz(m) * tt) + 0.3 * np.sin(4 * np.pi * hz(m) * tt)) * np.exp(-tt * 9)
        add(note, t0 + s * beat / 2, 0.10, -0.4 if s % 2 else 0.4)
    # batida leve (entra a partir do 2º compasso)
    if k >= 1:
        for b in range(4):
            n = int(0.35 * SR); tt = np.arange(n) / SR
            kick = np.sin(2 * np.pi * (45 + 80 * np.exp(-tt * 25)) * tt) * np.exp(-tt * 10)
            add(kick, t0 + b * beat, 0.32)
            n = int(0.06 * SR)
            hat = lp(rng.standard_normal(n), 9000) - lp(rng.standard_normal(n), 5000)
            add(hat * np.exp(-np.arange(n) / SR * 60), t0 + b * beat + beat / 2, 0.05, 0.2)

# reverb simples
ir_n = int(1.6 * SR)
ir = rng.standard_normal(ir_n) * np.exp(-np.arange(ir_n) / SR * 3.2)
ir /= np.abs(ir).sum() / 6
wet = np.stack([fftconvolve(mix[:, c], ir)[:N] for c in range(2)], axis=1)
y = 0.8 * mix + 0.25 * wet

y = y[: int(DUR * SR)]
fade_in, fade_out = int(0.8 * SR), int(1.5 * SR)
y[:fade_in] *= np.linspace(0, 1, fade_in)[:, None]
y[-fade_out:] *= np.linspace(1, 0, fade_out)[:, None]
y = np.tanh(y * 1.2)
y = y / np.max(np.abs(y)) * 0.6  # ~ -4,4 dBFS de pico: fica de fundo
wavfile.write(out, SR, (y * 32767).astype(np.int16))
print(out, DUR, "s, semente", seed)
