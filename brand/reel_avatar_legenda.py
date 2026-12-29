"""Monta o Reels SÓ COM O AVATAR (decisão do Marcus em 26/12/2026): vídeo contínuo do HeyGen,
sem telas, sem música e sem transições, com legenda embutida sincronizada com a fala.
Uso: python3 brand/reel_avatar_legenda.py <video_heygen.mp4> <pasta_do_post> "<texto falado>"
- No texto, escreva como na tela (ex.: "Vision MDR"); a legenda usa esse texto.
- Saída: <pasta>/reel-avatar.mp4 (1080x1920, 30 fps, H.264 + AAC, faststart, voz em ~-14 LUFS)
  e <pasta>/legenda-reel.ass (a legenda usada).
Sincronia: as pausas da fala (silencedetect) dividem o áudio em trechos; o texto é distribuído
pelos trechos de fala proporcionalmente ao número de letras, e cortado em blocos de até 6 palavras
(preferindo quebrar na pontuação). Área segura: nada nos 350 px de baixo nem nos 250 px de cima."""
import re, subprocess, sys, os

src, pasta, texto = sys.argv[1], sys.argv[2], sys.argv[3]
MAXW = 6


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]).stdout)
err = run(["ffmpeg", "-i", src, "-af", "silencedetect=n=-35dB:d=0.22", "-f", "null", "-"]).stderr
starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
sil = list(zip(starts, ends + [dur] * (len(starts) - len(ends))))
# trechos de fala = complemento dos silêncios
fala, t = [], 0.0
for a, b in sil:
    if a - t > 0.05: fala.append((t, a))
    t = b
if dur - t > 0.05: fala.append((t, dur))
corte = max(0.0, fala[0][0] - 0.25)  # tira o silêncio inicial, deixa 0,25 s
total = sum(b - a for a, b in fala)


def tempo(frac):
    """fração do texto (0..1) -> segundo no vídeo, andando só pelos trechos de fala"""
    alvo, acc = frac * total, 0.0
    for a, b in fala:
        if acc + (b - a) >= alvo: return a + (alvo - acc)
        acc += b - a
    return fala[-1][1]


# termos que não podem ser quebrados entre blocos
for termo in ["Vision XDR by Vigilant", "Vision XDR", "Vision MDR", "24 horas"]:
    texto = texto.replace(termo, termo.replace(" ", "\u00a0"))
palavras = texto.split(" ")
LIGA = {"e", "de", "do", "da", "o", "a", "um", "uma", "que", "num", "no", "na", "em", "para", "pelo", "ao"}
pesos = [len(re.sub(r"\W", "", w)) + 1 for w in palavras]
cum = [0]
for p in pesos: cum.append(cum[-1] + p)
N = cum[-1]

blocos, cur = [], []
for i, w in enumerate(palavras):
    cur.append(i)
    fim_frase = re.search(r"[.?!]$", w)
    virgula = re.search(r"[,;:]$", w)
    if fim_frase or (virgula and len(cur) >= 2):
        blocos.append(cur); cur = []
    elif sum(len(palavras[j].split('\u00a0')) for j in cur) >= MAXW:
        # não termina bloco em palavra de ligação: passa ela para o próximo
        if w.lower() in LIGA and len(cur) > 2:
            blocos.append(cur[:-1]); cur = [cur[-1]]
        else:
            blocos.append(cur); cur = []
if cur: blocos.append(cur)
# evita bloco final de 1 palavra pendurado
fixed = []
for b in blocos:
    if fixed and len(b) == 1 and len(fixed[-1]) < MAXW + 1 and not re.search(r"[.?!]$", palavras[fixed[-1][-1]]):
        fixed[-1] += b
    else:
        fixed.append(b)
blocos = fixed


def ts(s):
    s = max(0.0, s - corte)
    h, m = int(s // 3600), int(s % 3600 // 60)
    return f"{h}:{m:02d}:{s % 60:05.2f}"


mids = [(a + b) / 2 for a, b in sil]
def snap(t):
    m = min(mids, key=lambda x: abs(x - t)) if mids else t
    return m if abs(m - t) < 0.6 else t

ev = []
for k, b in enumerate(blocos):
    t0 = fala[0][0] if k == 0 else snap(tempo(cum[b[0]] / N))
    t1 = snap(tempo(cum[b[-1] + 1] / N)) if k + 1 < len(blocos) else fala[-1][1]
    txt = " ".join(palavras[i] for i in b).rstrip(",;:").replace("\u00a0", " ")
    ev.append(f"Dialogue: 0,{ts(t0)},{ts(t1 + 0.05)},L,,0,0,0,,{txt}")

ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: L,Inter Display,76,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,6,2,2,90,90,430,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(ev) + "\n"
assp = os.path.join(pasta, "legenda-reel.ass")
open(assp, "w", encoding="utf-8").write(ass)
out = os.path.join(pasta, "reel-avatar.mp4")
vf = f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,ass={assp},format=yuv420p"
r = run(["ffmpeg", "-y", "-ss", f"{corte:.3f}", "-i", src, "-vf", vf,
         "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", "30",
         "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
if r.returncode: sys.exit(r.stderr[-2000:])
print(f"{out}: corte inicial {corte:.2f} s, {len(blocos)} blocos de legenda, {len(fala)} trechos de fala")
