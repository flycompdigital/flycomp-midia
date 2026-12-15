"""Monta o Reels de RESERVA (sem avatar): telas reel1..reel5 + música original.
Uso: python3 brand/reel_reserva.py <pasta_do_post> <semente_musica>
Saída: reel.mp4 (1080x1920, H.264 + AAC, 30 fps, faststart, ~19 s, pico de música perto de -4 dB)
e reel-capa.jpg (cópia da tela reel1, sem "Arraste" nem numeração)."""
import os, re, shutil, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
TELA, XF, N = 4.2, 0.4, 5


def sh(cmd):
    return subprocess.run(cmd, check=True, capture_output=True, text=True)


pasta, semente = sys.argv[1], sys.argv[2]
L = N * TELA - (N - 1) * XF
tmp = tempfile.mkdtemp()
trilha = os.path.join(tmp, "trilha.wav")
sh(["python3", os.path.join(AQUI, "gerar_trilha.py"), trilha, str(L + 1), semente])
err = subprocess.run(["ffmpeg", "-i", trilha, "-af", "volumedetect", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
ganho = -4 - float(re.search(r"max_volume: (-?[\d.]+) dB", err).group(1))

ent, f = [], []
for i in range(1, N + 1):
    ent += ["-loop", "1", "-t", str(TELA + 1), "-i", os.path.join(pasta, "reel-telas", f"reel{i}.jpg")]
    f.append(f"[{i-1}:v]scale=1080:1920,fps=30,setsar=1,trim=0:{TELA:.2f},setpts=PTS-STARTPTS[t{i}]")
atual = "t1"
for i in range(2, N + 1):
    off = (i - 1) * (TELA - XF)
    f.append(f"[{atual}][t{i}]xfade=transition=fade:duration={XF}:offset={off:.2f}[x{i}]")
    atual = f"x{i}"
f.append(f"[{atual}]format=yuv420p[v]")
f.append(f"[{N}:a]atrim=0:{L:.2f},volume={ganho:.2f}dB,afade=t=in:d=0.3,afade=t=out:st={L-1.2:.2f}:d=1.2,alimiter=limit=0.7:level=0[a]")
saida = os.path.join(pasta, "reel.mp4")
sh(["ffmpeg", "-y", *ent, "-i", trilha, "-filter_complex", ";".join(f), "-map", "[v]", "-map", "[a]",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-r", "30", "-c:a", "aac", "-b:a", "160k",
    "-ar", "44100", "-movflags", "+faststart", "-t", f"{L:.2f}", saida])
shutil.copy(os.path.join(pasta, "reel-telas", "reel1.jpg"), os.path.join(pasta, "reel-capa.jpg"))
print(f"{saida}: {L:.1f} s, ganho da música {ganho:.1f} dB")
