"""Monta o Reels com o avatar do Marcus (reel-avatar.mp4) a partir de UM vídeo do HeyGen
que traz só a ABERTURA e a CHAMADA (nesta ordem, no mesmo vídeo).

Formato: avatar na abertura -> telas reel2, reel3 e reel4 (só música, ~4 s cada, transição
curta) -> avatar na chamada. As falas do avatar viram legenda embutida na área segura.
A música fica ~20 dB abaixo da voz e sobe (pico perto de -4 dB) no trecho das telas.

Uso:
  python3 brand/reel_avatar.py <pasta_do_post> <avatar.mp4> <roteiro.json> <semente_musica>

roteiro.json: {"abertura": "texto", "chamada": "texto", "corte": 8.8}   # "corte" é opcional
Sem "corte", o script usa a pausa da fala mais próxima do fim estimado da abertura.
Saída: reel-avatar.mp4 e reel-avatar-capa.jpg na pasta do post.
"""
import json, os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
SAFE_BOTTOM = H - 350
FONT = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
AQUI = os.path.dirname(os.path.abspath(__file__))
TELA = 4.0     # segundos por tela
XF = 0.4       # transição entre telas


def sh(cmd):
    return subprocess.run(cmd, check=True, capture_output=True, text=True)


def duracao(arq):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                     "-of", "csv=p=0", arq]).stdout.strip())


def pausas(arq):
    err = subprocess.run(["ffmpeg", "-i", arq, "-af", "silencedetect=noise=-35dB:d=0.3",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    ini = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    fim = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    return list(zip(ini, fim))


def media_db(arq):
    err = subprocess.run(["ffmpeg", "-i", arq, "-af", "volumedetect", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return (float(re.search(r"mean_volume: (-?[\d.]+) dB", err).group(1)),
            float(re.search(r"max_volume: (-?[\d.]+) dB", err).group(1)))


def pedacos(texto, max_palavras=7):
    frases = re.split(r"(?<=[.?!:])\s+", texto.strip())
    out = []
    for f in frases:
        p = f.split()
        n = max(1, -(-len(p) // max_palavras))
        tam = -(-len(p) // n)
        out += [" ".join(p[i:i + tam]) for i in range(0, len(p), tam)]
    return [x for x in out if x]


def legenda_png(texto, caminho):
    fonte = ImageFont.truetype(FONT, 50)
    img = Image.new("RGBA", (W, 400), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    linhas, atual = [], ""
    for pal in texto.split():
        teste = (atual + " " + pal).strip()
        if d.textlength(teste, font=fonte) <= 880:
            atual = teste
        else:
            linhas.append(atual)
            atual = pal
    linhas.append(atual)
    alt = 64
    caixa_h = alt * len(linhas) + 44
    caixa_w = max(d.textlength(l, font=fonte) for l in linhas) + 72
    x0, y0 = (W - caixa_w) / 2, 400 - caixa_h
    d.rounded_rectangle([x0, y0, x0 + caixa_w, 400], radius=28, fill=(10, 74, 158, 235))
    for i, l in enumerate(linhas):
        d.text(((W - d.textlength(l, font=fonte)) / 2, y0 + 22 + i * alt), l, font=fonte, fill="white")
    img.save(caminho)


def main():
    pasta, avatar, roteiro_arq, semente = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    rot = json.load(open(roteiro_arq, encoding="utf-8"))
    T = duracao(avatar)
    if "corte" in rot:
        c = float(rot["corte"])
    else:
        est = T * len(rot["abertura"]) / (len(rot["abertura"]) + len(rot["chamada"]))
        ps = [p for p in pausas(avatar) if 1.0 < p[0] < T - 2]
        a, b = min(ps, key=lambda p: abs((p[0] + p[1]) / 2 - est))
        c = (a + b) / 2
    M = 3 * TELA                      # duração do meio (telas)
    L = T + M                         # duração final
    tmp = tempfile.mkdtemp()

    # legendas: abertura em [0,c], chamada em [c+M, L]
    legs = []
    for txt, a, b in ((rot["abertura"], 0.0, c), (rot["chamada"], c + M, L)):
        ps_ = pedacos(txt)
        tot = sum(len(p) for p in ps_)
        t = a + 0.15
        for p in ps_:
            dt = (b - a - 0.3) * len(p) / tot
            legs.append((p, t, t + dt))
            t += dt

    entradas = ["-i", avatar]
    for i in (2, 3, 4):
        entradas += ["-loop", "1", "-t", str(TELA + 1), "-i", os.path.join(pasta, "reel-telas", f"reel{i}.jpg")]
    for i, (txt, a, b) in enumerate(legs):
        p = os.path.join(tmp, f"l{i}.png")
        legenda_png(txt, p)
        entradas += ["-i", p]
    trilha = os.path.join(tmp, "trilha.wav")
    sh(["python3", os.path.join(AQUI, "gerar_trilha.py"), trilha, str(L + 1), str(semente)])
    entradas += ["-i", trilha]
    i_tr = 4 + len(legs)

    voz_mean, _ = media_db(avatar)
    mus_mean, mus_max = media_db(trilha)
    sob_voz = (voz_mean - 20) - mus_mean        # música ~20 dB abaixo da voz
    meio = -4 - mus_max                          # pico perto de -4 dB nas telas

    f = []
    f.append(f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1,split=2[av1][av2]")
    f.append(f"[av1]trim=0:{c:.3f},setpts=PTS-STARTPTS[va]")
    f.append(f"[av2]trim={c:.3f}:{T:.3f},setpts=PTS-STARTPTS[vc]")
    for k in range(3):
        dur = TELA + (XF if k < 2 else 0)
        f.append(f"[{k+1}:v]scale={W}:{H},fps=30,setsar=1,trim=0:{dur:.3f},setpts=PTS-STARTPTS[t{k}]")
    f.append(f"[t0][t1]xfade=transition=fade:duration={XF}:offset={TELA - XF/2:.3f}[t01]")
    f.append(f"[t01][t2]xfade=transition=fade:duration={XF}:offset={2*TELA - XF:.3f},trim=0:{M:.3f},setpts=PTS-STARTPTS[vm]")
    f.append("[va][vm][vc]concat=n=3:v=1:a=0[base]")
    atual = "base"
    for i, (_, a, b) in enumerate(legs):
        f.append(f"[{atual}][{4+i}:v]overlay=0:{SAFE_BOTTOM - 410}:enable='between(t,{a:.2f},{b:.2f})'[o{i}]")
        atual = f"o{i}"
    f.append(f"[{atual}]format=yuv420p[vout]")
    # voz: abertura, silêncio do meio, chamada
    f.append(f"[0:a]aresample=44100,asplit=2[x1][x2]")
    f.append(f"[x1]atrim=0:{c:.3f},asetpts=PTS-STARTPTS[a1]")
    f.append(f"[x2]atrim={c:.3f}:{T:.3f},asetpts=PTS-STARTPTS,adelay={int(M*1000)}|{int(M*1000)}[a2]")
    f.append(f"[a1][a2]concat=n=2:v=0:a=1[voz0]")
    f.append(f"[voz0]apad=whole_dur={L:.3f}[voz]")
    vol = f"if(between(t\\,{c+0.3:.2f}\\,{c+M-0.3:.2f})\\,{10**(meio/20):.4f}\\,{10**(sob_voz/20):.4f})"
    f.append(f"[{i_tr}:a]atrim=0:{L:.3f},volume='{vol}':eval=frame,afade=t=out:st={L-1.2:.2f}:d=1.2[mus]")
    f.append("[voz][mus]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.95[aout]")

    saida = os.path.join(pasta, "reel-avatar.mp4")
    sh(["ffmpeg", "-y", *entradas, "-filter_complex", ";".join(f), "-map", "[vout]", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-r", "30",
        "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-movflags", "+faststart", "-t", f"{L:.3f}", saida])
    capa = os.path.join(pasta, "reel-avatar-capa.jpg")
    sh(["ffmpeg", "-y", "-ss", f"{max(0.5, c - 1.5):.2f}", "-i", saida, "-frames:v", "1", "-q:v", "2", capa])
    print(json.dumps({"duracao": round(L, 2), "corte": round(c, 2),
                      "musica_sob_voz_db": round(sob_voz, 1), "musica_meio_db": round(meio, 1)}))


if __name__ == "__main__":
    main()
