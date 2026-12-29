"""Gera reel-avatar-capa.jpg: quadro do avatar + título do tema (sem Arraste nem numeração)."""
import asyncio, sys, subprocess, pathlib
from playwright.async_api import async_playwright
ROOT=pathlib.Path('/home/claude/flycomp-midia')
jobs=[ (s,t,tt) for s,t,tt in [l.split('|') for l in sys.argv[1:]] ]
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1080,"height":1920})
        for slug,t,titulo in jobs:
            d=ROOT/'social'/slug
            subprocess.run(["ffmpeg","-v","error","-y","-ss",t,"-i",str(d/"reel-avatar-src.mp4"),"-frames:v","1",str(d/"html/capa-frame.jpg")],check=True)
            html=f'''<!doctype html><html><head><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;font-family:Inter;overflow:hidden}}
.bg{{position:absolute;inset:0;background:url(capa-frame.jpg) center/cover}}
.sh{{position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(180deg,rgba(10,74,158,0) 0%,rgba(10,30,70,.75) 55%,rgba(10,30,70,.88) 100%)}}
.logo{{position:absolute;top:260px;left:80px;background:#fff;border-radius:24px;padding:14px 22px}}.logo img{{height:76px;display:block}}
.t{{position:absolute;left:80px;right:80px;bottom:400px}}
.k{{display:inline-block;background:#0B66FF;color:#fff;font-weight:700;letter-spacing:3px;font-size:30px;padding:12px 22px;border-radius:14px;margin-bottom:28px}}
h1{{font-family:'Inter Display';font-weight:800;font-size:96px;line-height:1.02;letter-spacing:-2px;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.35)}}h1 span{{color:#7CC4FF}}</style></head>
<body><div class="bg"></div><div class="sh"></div><div class="logo"><img src="../../../brand/flycomp-logo.png"></div><div class="t">{titulo}</div></body></html>'''
            f=d/'html/reel-avatar-capa.html'; f.write_text(html,encoding='utf-8')
            await pg.goto('file://'+str(f)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
            await pg.screenshot(path=str(d/'reel-avatar-capa.jpg'),type='jpeg',quality=90)
        await b.close()
asyncio.run(main())
