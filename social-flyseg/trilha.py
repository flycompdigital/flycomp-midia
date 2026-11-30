"""Trilha instrumental original (sintetizada aqui, sem direitos de terceiros) para os Reels da FlySeg.

Uso: python3 trilha.py saida.wav [duracao_s=20] [semente=0]
A semente escolhe a progressão e o andamento, para os Reels não soarem todos iguais.
Estilo: eletrônica calma e firme (pad, baixo, batida leve e arpejo), com fade in/out.
"""
import sys, wave
import numpy as np
from scipy.signal import butter, lfilter

SR = 44100
PROGRESSOES = [  # graus em semitons a partir de Lá (A2 = 110 Hz), acordes menores/maiores
    [(0, "m"), (-4, "M"), (3, "M"), (-2, "M")],   # Am F C G
    [(0, "m"), (5, "m"), (-4, "M"), (-2, "M")],   # Am Dm F G
    [(0, "m"), (-2, "M"), (-4, "M"), (-5, "M")],  # Am G F E
    [(-4, "M"), (3, "M"), (-2, "M"), (0, "m")],   # F C G Am
]

def hz(semi, base=110.0):
    return base * 2 ** (semi / 12)

def lp(x, fc, order=2):
    b, a = butter(order, fc / (SR / 2), "low")
    return lfilter(b, a, x)

def hp(x, fc, order=2):
    b, a = butter(order, fc / (SR / 2), "high")
    return lfilter(b, a, x)

def env(n, a=0.01, r=0.2):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nr: e[-nr:] *= np.linspace(1, 0, nr)
    return e

def saw(f, t):
    return 2 * ((f * t) % 1) - 1

def gerar(dur=20.0, semente=0):
    rng = np.random.default_rng(semente)
    prog = PROGRESSOES[semente % len(PROGRESSOES)]
    bpm = [92, 96, 100, 104][(semente // len(PROGRESSOES)) % 4]
    beat = 60 / bpm
    barra = 4 * beat
    n = int(dur * SR)
    t = np.arange(n) / SR
    pad = np.zeros(n); baixo = np.zeros(n); arp = np.zeros(n); bat = np.zeros(n)

    k = 0
    while k * barra < dur:
        raiz, tipo = prog[k % len(prog)]
        terca = 3 if tipo == "m" else 4
        notas = [raiz + 12, raiz + 12 + terca, raiz + 19]
        i0, i1 = int(k * barra * SR), min(n, int((k + 1) * barra * SR))
        tt = t[i0:i1] - t[i0]
        # pad: dentes de serra levemente desafinados
        s = sum(saw(hz(x) * d, tt) for x in notas for d in (0.997, 1.003)) / 6
        pad[i0:i1] += s * env(i1 - i0, 0.4, 0.4)
        # baixo: seno na tônica, em semínimas
        for b in range(4):
            j0 = i0 + int(b * beat * SR); j1 = min(i1, j0 + int(beat * 0.9 * SR))
            if j0 >= n: break
            tb = t[j0:j1] - t[j0]
            baixo[j0:j1] += np.sin(2 * np.pi * hz(raiz - 12 if raiz > -6 else raiz) * tb) * env(j1 - j0, 0.005, 0.15)
        # arpejo em colcheias
        seq = notas + [notas[1] + 12] if k % 2 else [notas[0] + 12] + notas
        for c in range(8):
            j0 = i0 + int(c * beat / 2 * SR); j1 = min(i1, j0 + int(beat / 2 * SR))
            if j0 >= n: break
            tb = t[j0:j1] - t[j0]
            f = hz(seq[c % len(seq)] + 12)
            arp[j0:j1] += (np.sin(2 * np.pi * f * tb) + 0.3 * np.sin(4 * np.pi * f * tb)) * np.exp(-tb * 9)
        k += 1

    # batida: bumbo nos tempos 1 e 3, chimbal nas colcheias, palma no 2 e 4
    nb = int(dur / beat) + 1
    for b in range(nb):
        i0 = int(b * beat * SR)
        if i0 >= n: break
        if b % 2 == 0:
            m = min(n - i0, int(0.35 * SR)); tb = np.arange(m) / SR
            freq = 50 + 90 * np.exp(-tb * 30)
            bat[i0:i0 + m] += np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.exp(-tb * 9)
        else:
            m = min(n - i0, int(0.18 * SR)); tb = np.arange(m) / SR
            bat[i0:i0 + m] += 0.14 * lp(hp(rng.standard_normal(m), 900), 5000) * np.exp(-tb * 22)
        for h in (0, 0.5):
            j0 = i0 + int(h * beat * SR); m = min(n - j0, int(0.05 * SR))
            if m > 0:
                tb = np.arange(m) / SR
                bat[j0:j0 + m] += 0.05 * lp(hp(rng.standard_normal(m), 6000), 11000) * np.exp(-tb * 70)

    pad = lp(pad, 1400)
    # entrada da batida e do arpejo depois da primeira barra (intro mais calma)
    intro = np.clip((t - barra * 0.75) / (barra * 0.5), 0, 1)
    mix = 0.30 * pad + 0.45 * lp(baixo, 300) + intro * (0.16 * arp + 0.55 * bat)
    # fade in/out
    fi, fo = int(0.8 * SR), int(1.8 * SR)
    mix[:fi] *= np.linspace(0, 1, fi); mix[-fo:] *= np.linspace(1, 0, fo)
    mix = np.tanh(mix * 1.2)
    mix /= np.max(np.abs(mix)) + 1e-9
    # leve estéreo: atraso curto no canal direito do pad/arpejo
    d = int(0.012 * SR)
    r = np.concatenate([np.zeros(d), mix[:-d]]) * 0.35 + mix * 0.65
    return np.stack([mix, r], axis=1) * 0.89

def salvar(caminho, dados):
    pcm = (np.clip(dados, -1, 1) * 32767).astype("<i2")
    with wave.open(caminho, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

if __name__ == "__main__":
    out = sys.argv[1]
    dur = float(sys.argv[2]) if len(sys.argv) > 2 else 20.0
    sem = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    salvar(out, gerar(dur, sem))
