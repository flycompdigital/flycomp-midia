"""Vídeo de 30 s do MWL.camera em motion graphics (Reels 1080x1920), sem avatar e sem narração.
Gera as telas em HTML, renderiza com Playwright e monta com ffmpeg (zoom suave + transições)."""
import asyncio, pathlib, subprocess

D = pathlib.Path(__file__).parent.resolve()
# Visual do mwl.seg.br: papel #F5F7F9, tinta #0E1A28, cinza #5B6878, linha #DFE5EB, azul #1E5DA6,
# azul-esc #11325A, azul-claro #E6EEF8, sinal #E8A23A, raio 28px, Bricolage Grotesque + Figtree.
CSS = """
:root{--papel:#F5F7F9;--tinta:#0E1A28;--cinza:#5B6878;--linha:#DFE5EB;--azul:#1E5DA6;--azul-esc:#11325A;--azul-claro:#E6EEF8;--sinal:#E8A23A;--raio:28px}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:Figtree,sans-serif;color:var(--tinta);background:var(--papel);position:relative;overflow:hidden}
.w{position:absolute;left:90px;right:90px;top:260px;bottom:420px;display:flex;flex-direction:column;justify-content:center}
.eb{align-self:flex-start;font-size:32px;font-weight:700;letter-spacing:.5px;color:var(--azul);background:var(--azul-claro);border:2px solid #cfdcee;padding:12px 28px;border-radius:999px}
h1{font-family:"Bricolage Grotesque";font-weight:800;font-size:102px;line-height:1.02;letter-spacing:-2.5px;margin-top:24px}
h1 span{color:var(--azul)}
p{font-size:48px;line-height:1.42;color:var(--cinza);margin-top:28px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:60px;position:relative}
.cam{height:320px;border-radius:var(--raio);background:#1b2633 center/cover no-repeat;border:6px solid #fff;box-shadow:0 18px 40px rgba(14,26,40,.14);position:relative;padding:20px;font-size:30px;font-weight:700;color:#fff;overflow:hidden;filter:saturate(.8) contrast(1.05)}
.cam:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.5),transparent 35%,transparent 70%,rgba(0,0,0,.5)),repeating-linear-gradient(0deg,rgba(255,255,255,.04) 0 2px,transparent 2px 4px);pointer-events:none}
.cam span{position:relative;z-index:2}.cam em{position:absolute;left:18px;bottom:14px;font-style:normal;font-family:monospace;font-size:22px;color:#e5e7eb;z-index:2}
.cam:after{content:"● AO VIVO";position:absolute;right:16px;top:16px;z-index:3;background:#C62828;color:#fff;font-size:20px;font-weight:800;padding:6px 12px;border-radius:999px}
.cam.off{filter:grayscale(1) brightness(.6)}.cam.gr:after{content:"● GRAVAÇÃO";background:var(--sinal);color:var(--tinta)}.cam.off:after{content:"SOZINHA";background:var(--cinza)}
svg.lig{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.raio{width:600px;height:600px;flex-shrink:0;border-radius:50%;border:4px dashed var(--azul);margin:60px auto 0;position:relative;background:rgba(30,93,166,.08)}
.raio i{position:absolute;width:44px;height:44px;border-radius:50%;background:var(--azul);box-shadow:0 0 0 10px rgba(30,93,166,.18)}
.raio:after{content:"";position:absolute;left:50%;top:50%;width:40px;height:40px;margin:-20px;border-radius:50%;background:var(--sinal);box-shadow:0 0 0 14px rgba(232,162,58,.3)}
.raio b{position:absolute;right:-20px;top:50%;transform:translate(60%,-50%);font:700 46px Figtree;background:var(--azul);color:#fff;padding:10px 26px;border-radius:999px;white-space:nowrap}
.duo{display:grid;gap:30px;margin-top:50px}
.pl{display:flex;gap:40px;align-items:center;background:#fff;border:2px solid var(--linha);border-radius:var(--raio);padding:44px;box-shadow:0 18px 40px rgba(14,26,40,.06)}
.pl img{width:220px;height:220px;object-fit:contain;background:var(--azul-esc);border-radius:var(--raio);padding:22px;flex-shrink:0}
.pl small{display:block;font-size:28px;font-weight:700;color:var(--azul)}
.pl b{display:block;font-family:"Bricolage Grotesque";font-weight:700;font-size:62px;letter-spacing:-1px;line-height:1.05;margin-top:6px}
.oc{background:#fff;border:2px solid var(--linha);border-left:12px solid var(--sinal);border-radius:var(--raio);padding:40px 44px;margin-top:44px;font-size:42px;line-height:1.4;color:var(--cinza)}
.oc b{color:#B06A10;display:block;font-size:48px;margin-bottom:8px}
.painel{background:var(--azul-esc);border-radius:var(--raio);padding:44px;margin-top:34px;font-size:42px;line-height:1.42;color:#DCE6F2}
.painel b{display:block;color:#fff;font-family:"Bricolage Grotesque";font-weight:700;font-size:50px;letter-spacing:-.5px;margin-bottom:8px}
.fim{align-items:center;text-align:center}
.fim img.logo{width:240px}
.qr{width:360px;height:360px;flex-shrink:0;background:#fff;border:2px solid var(--linha);border-radius:var(--raio);padding:16px;margin:40px auto 0}
.url{font-family:"Bricolage Grotesque";font-size:80px;font-weight:800;letter-spacing:-1.5px;color:var(--azul);margin-top:26px}
.l190{position:absolute;left:90px;right:90px;bottom:430px;text-align:center;font-size:36px;color:var(--cinza)}
.marca{position:absolute;left:90px;top:130px;display:flex;align-items:center;gap:18px;font-family:"Bricolage Grotesque";font-size:38px;font-weight:800;letter-spacing:-.5px}
.marca img{width:70px}
"""
def tela(corpo, marca=True, extra=""):
    m = '<div class="marca"><img src="mwl-logo.png">MWL.camera</div>' if marca else ""
    return f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><link rel="stylesheet" href="../../brand/mwl/fontes/fontes.css"><style>{CSS}</style></head><body>{m}<div class="w {extra}">{corpo}</div></body></html>'

CAMS = [("Casa 12", "casa", "18:42:07"), ("Padaria", "padaria", "18:42:07"), ("Condomínio", "condominio", "18:42:08"), ("Mercadinho", "mercadinho", "18:42:08")]
def grade(ligada):
    cams = "".join(f'<div class="cam{"" if ligada else " off"}" style="background-image:url(cams/{f}.svg)"><span>{c}</span><em>21/11/2026 {h}</em></div>' for c, f, h in CAMS)
    # Linhas só nos vãos entre as câmeras (não cruzam nomes, letreiros nem horário).
    linhas = ('<svg class="lig" viewBox="0 0 900 668" preserveAspectRatio="none"><g stroke="#1E5DA6" stroke-width="7" stroke-dasharray="16 10" stroke-linecap="round">'
              '<line x1="450" y1="30" x2="450" y2="638"/><line x1="30" y1="334" x2="870" y2="334"/></g>'
              '<g fill="#1E5DA6"><circle cx="450" cy="160" r="12"/><circle cx="450" cy="508" r="12"/><circle cx="218" cy="334" r="12"/><circle cx="682" cy="334" r="12"/></g>'
              '<circle cx="450" cy="334" r="18" fill="#E8A23A" stroke="#F5F7F9" stroke-width="6"/></svg>') if ligada else ""
    return f'<div class="grid">{cams}{linhas}</div>'

TELAS = [
 ("t1a", tela('<div class="eb">Segurança colaborativa</div><h1>Na sua rua já tem <span>câmera.</span></h1><p>Mas cada uma olha só para o próprio portão.</p>' + grade(False))),
 ("t1b", tela('<div class="eb">Segurança colaborativa</div><h1>As câmeras da sua rua, <span>numa rede só.</span></h1><p>Quem decide o que compartilha é sempre o dono da câmera.</p>' + grade(True))),
 ("t2", tela('<div class="eb">Como funciona</div><h1>Vizinhos acompanham <span>pelo celular.</span></h1><p>As câmeras compartilhadas num raio de 500 metros, ao vivo e com gravação.</p>'
             '<div class="raio"><i style="left:120px;top:90px"></i><i style="right:110px;top:160px"></i><i style="left:200px;bottom:110px"></i><i style="right:180px;bottom:80px"></i><i style="left:60px;top:300px"></i><b>500 m</b></div>')),
 ("t3", tela('<div class="eb">Duas plataformas white label</div><h1>O sistema e <span>o hardware.</span></h1><div class="duo">'
             '<div class="pl"><img src="mwl-logo.png"><div><small>Sistema</small><b>Plataforma MWL</b></div></div>'
             '<div class="pl"><img src="lince.png" style=""><div><small>Hardware</small><b>Totem Olho de Lince</b></div></div></div>')),
 ("t4", tela('<div class="eb">Na ocorrência</div><h1>A gravação chega <span>junto.</span></h1>'
             '<div class="oc"><b>● Ocorrência registrada</b><div class="cam gr" style="background-image:url(cams/casa.svg);height:260px;margin:18px 0"><span>Casa 12 · gravação anexada</span><em>21/11/2026 18:42:07</em></div>Com local, hora e a gravação, para o integrador e as forças de segurança.</div>'
             '<div class="painel"><b>Painel das forças de segurança</b>As polícias e a Guarda Civil da região que aderirem veem as ocorrências no painel delas, sem custo.</div>')),
 ("t5", tela('<img class="logo" src="mwl-logo.png" style="align-self:center"><h1 style="text-align:center;font-size:88px">A sua rua vigiada <span>por quem mora nela.</span></h1>'
             '<img class="qr" src="qr.svg"><div class="url">mwl.camera</div><p style="font-size:42px">Encontre um integrador na sua região.</p><p style="font-size:34px;margin-top:22px">Em emergência, ligue 190.</p>', marca=False, extra="fim")
          ),
]
DUR = {"t1a": 3.5, "t1b": 4.5, "t2": 5.5, "t3": 5.5, "t4": 5.5, "t5": 5.5}
XF = 0.6

async def render():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        for nome, html in TELAS:
            f = D / f"{nome}.html"; f.write_text(html, encoding="utf-8")
            await pg.goto(f.as_uri()); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=str(D / f"{nome}.png"))
        await b.close()

def montar():
    nomes = [n for n, _ in TELAS]
    ins, filt = [], []
    for i, n in enumerate(nomes):
        d = DUR[n] + XF
        ins += ["-loop", "1", "-t", f"{d}", "-i", str(D / f"{n}.png")]
        fr = int(d * 30)
        filt.append(f"[{i}:v]scale=1188:-1,zoompan=z='min(zoom+0.0007,1.08)':d={fr}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30,format=yuv420p,setsar=1[v{i}]")
    cur, t = "v0", DUR[nomes[0]]
    for i in range(1, len(nomes)):
        out = f"x{i}"
        filt.append(f"[{cur}][v{i}]xfade=transition=fade:duration={XF}:offset={t - XF + XF}[{out}]")
        cur = out; t += DUR[nomes[i]]
    total = sum(DUR.values()) + XF
    cmd = ["ffmpeg", "-y", "-v", "error", *ins, "-f", "lavfi", "-t", f"{total}", "-i", "anullsrc=r=44100:cl=stereo",
           "-filter_complex", ";".join(filt), "-map", f"[{cur}]", "-map", f"{len(nomes)}:a",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
           "-movflags", "+faststart", str(D / "reel.mp4")]
    subprocess.run(cmd, check=True)

if __name__ == "__main__":
    from playwright.async_api import async_playwright
    asyncio.run(render())
    # capa do reel = tela t1b
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(D / "t1b.png"), "-q:v", "2", str(D / "reel-capa.jpg")], check=True)
    montar()
