import asyncio, os, pathlib
from playwright.async_api import async_playwright
BASE = pathlib.Path(__file__).parent
# Visual do mwl.seg.br: papel #F5F7F9, tinta #0E1A28, cinza #5B6878, linha #DFE5EB, azul #1E5DA6,
# azul-esc #11325A, azul-claro #E6EEF8, sinal #E8A23A, raio 28px, Bricolage Grotesque + Figtree.
CSS = """:root{--papel:#F5F7F9;--tinta:#0E1A28;--cinza:#5B6878;--linha:#DFE5EB;--azul:#1E5DA6;--azul-esc:#11325A;--azul-claro:#E6EEF8;--sinal:#E8A23A;--raio:28px}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;font-family:Figtree,sans-serif;color:var(--tinta);background:var(--papel);position:relative;overflow:hidden}
.raio{position:absolute;right:-220px;top:-280px;width:520px;height:520px;border-radius:50%;border:4px dashed var(--azul);background:rgba(30,93,166,.07)}
.raio:after{content:"";position:absolute;left:24%;top:76%;width:32px;height:32px;margin:-16px;border-radius:50%;background:var(--sinal);box-shadow:0 0 0 12px rgba(232,162,58,.28)}
.w{position:absolute;inset:80px 84px 120px;display:flex;flex-direction:column}.ct{flex:1;display:flex;flex-direction:column;justify-content:center}.ct>*:first-child{margin-top:0!important}.ct .eb{align-self:flex-start}.marca{display:flex;align-items:center;gap:18px}.marca img{width:84px}.marca b{font-family:"Bricolage Grotesque";font-size:40px;font-weight:800;letter-spacing:-.5px;line-height:1}.marca small{display:block;font-size:21px;color:var(--cinza);font-weight:600;margin-top:6px}
.eb{display:inline-block;margin-top:70px;font-size:24px;font-weight:700;letter-spacing:.5px;color:var(--azul);background:var(--azul-claro);border:2px solid #cfdcee;padding:10px 24px;border-radius:999px}
h1{font-family:"Bricolage Grotesque";font-size:100px;line-height:1.02;font-weight:800;letter-spacing:-2.5px;margin-top:34px}h1 span{color:var(--azul)}
h2{font-family:"Bricolage Grotesque";font-size:80px;line-height:1.04;font-weight:700;letter-spacing:-1.5px;margin-top:60px}h2 span{color:var(--azul)}
p.t{font-size:38px;line-height:1.45;color:var(--cinza);margin-top:34px}
.cards{display:grid;gap:22px;margin-top:46px}.c{background:#fff;border:2px solid var(--linha);border-radius:var(--raio);padding:34px 36px 34px 80px;position:relative}.c:before{content:"";position:absolute;left:36px;top:48px;width:20px;height:20px;border-radius:50%;background:var(--c,var(--azul))}.c b{font-size:40px;font-weight:700;display:block;line-height:1.2}.c span{font-size:31px;color:var(--cinza);line-height:1.4;display:block;margin-top:6px}
.pg{position:absolute;right:84px;bottom:56px;font-size:24px;color:var(--cinza);font-weight:700}.ar{position:absolute;left:84px;bottom:52px;font-size:24px;color:var(--azul);font-weight:700;display:flex;align-items:center;gap:10px}
.cta{margin-top:60px;background:var(--azul-esc);color:#fff;border-radius:var(--raio);padding:40px 44px;position:relative}.cta b{font-family:"Bricolage Grotesque";font-size:48px;font-weight:700;letter-spacing:-.5px;display:flex;align-items:center;gap:20px}.cta b i{width:60px;height:60px;border-radius:50%;background:rgba(255,255,255,.16);display:inline-flex;align-items:center;justify-content:center;flex-shrink:0}.cta span{font-size:30px;color:#DCE6F2;display:block;margin-top:12px;line-height:1.4}
.av{position:absolute;left:84px;right:84px;bottom:50px;font-size:20px;color:var(--cinza);line-height:1.4}
"""
SETA = '<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg>'
SETA_AZ = SETA.replace('#fff', '#1E5DA6').replace('28', '26')
MARCA = '<div class="marca"><img src="logo.png"><div><b>MWL.camera</b><small>Segurança colaborativa</small></div></div>'
def page(inner, n=None, tot=None, arraste=False, story=False):
    h = 1920 if story else 1350
    extra = f'<div class="pg">{n}/{tot}</div>' if n else ''
    extra += f'<div class="ar">Arraste {SETA_AZ}</div>' if arraste else ''
    css = CSS.replace('height:1350px', f'height:{h}px')
    if story: css += '.w{inset:250px 84px 380px}'
    return f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../../brand/mwl/fontes/fontes.css"><style>{css}</style></head><body><div class="raio"></div><div class="w">{MARCA}<div class="ct">{inner}</div></div>{extra}</body></html>'
POSTS = {
 '2026-11-mwl-integradores': {
  'slides': [
   '<div class="eb">Para integradores</div><h1>Sistema e hardware <span>white label</span> com a sua marca.</h1><p class="t">O MWL.camera é o sistema. O ODL.camera é o hardware. Os dois saem com a marca da sua empresa.</p>',
   '<h2>MWL.camera: <span>o sistema</span></h2><div class="cards"><div class="c"><b>Câmeras da rua no celular</b><span>Ao vivo e gravações, pela web e pelo celular.</span></div><div class="c"><b>Raio de 500&nbsp;m</b><span>Vizinhos compartilham câmeras e a rede cresce sozinha.</span></div><div class="c"><b>Ocorrências e painel das forças</b><span>Com a gravação anexada, visível para as forças que aderirem.</span></div></div>',
   '<h2>ODL.camera: <span>o hardware</span></h2><div class="cards"><div class="c" style="--c:#11325A"><b>Totem 360° ou fachada</b><span>Câmeras Full HD que filmam colorido à noite.</span></div><div class="c" style="--c:#11325A"><b>Sirene, giroflex e botão de emergência</b><span>Integrados ao MWL.camera.</span></div><div class="c" style="--c:#11325A"><b>Locação mensal</b><span>Sem custo de equipamento para o seu cliente.</span></div></div>',
   '<h2>O ODL com a <span>sua marca</span></h2><p class="t">Sai com a marca ODL.camera ou com a sua. Para usar a sua, você envia:</p><div class="cards"><div class="c" style="--c:#E8A23A"><b>Kit de adesivos e cor do totem</b><span>A arte com o seu logo e a cor da sua marca.</span></div><div class="c" style="--c:#E8A23A"><b>WhatsApp e site</b><span>O seu atendimento e onde o cliente conhece o produto.</span></div></div>',
   '<h2>Seja um <span>integrador</span></h2><p class="t">Você fica com o cliente e com a receita da instalação, da locação e da manutenção. A FlyComp cuida da tecnologia.</p><div class="cta"><b>Fale com a gente pelo direct<i>'+SETA+'</i></b><span>Ou tire suas dúvidas com o agente Bip IA em mwl.camera.</span></div>',
  ],
  'resumo': '<div class="eb">Para integradores</div><h2 style="margin-top:40px">Sistema e hardware <span>white label</span> com a sua marca.</h2><div class="cards"><div class="c"><b>MWL.camera: o sistema</b><span>Câmeras da rua no celular, raio de 500&nbsp;m e ocorrências.</span></div><div class="c" style="--c:#11325A"><b>ODL.camera: o hardware</b><span>Totem ou fachada com sirene, giroflex e botão de emergência.</span></div><div class="c" style="--c:#E8A23A"><b>Com a sua marca</b><span>Adesivos, cor do totem, seu WhatsApp e seu site.</span></div></div>',
  'story': '<div class="eb">Para integradores</div><h1 style="font-size:84px">Sistema e hardware <span>white label</span> com a sua marca.</h1><div class="cards"><div class="c"><b>MWL.camera: o sistema</b></div><div class="c" style="--c:#11325A"><b>ODL.camera: o hardware</b></div></div><div class="cta"><b>Fale com a gente pelo direct<i>'+SETA+'</i></b></div>',
 },
 '2026-11-mwl-sua-rua': {
  'slides': [
   '<div class="eb">Segurança colaborativa</div><h1>A sua rua vigiada <span>por quem mora nela.</span></h1><p class="t">Com o MWL.camera, vizinhos compartilham câmeras e acompanham a rua pelo celular.</p>',
   '<h2>Como <span>funciona</span></h2><div class="cards"><div class="c"><b>1. O integrador conecta</b><span>As câmeras que você já tem entram na plataforma.</span></div><div class="c"><b>2. Os vizinhos compartilham</b><span>Cada um vê as câmeras num raio de 500&nbsp;m.</span></div><div class="c"><b>3. As ocorrências têm destino certo</b><span>Chegam ao integrador e às forças de segurança, com a gravação anexada.</span></div></div>',
   '<h2>E as forças de <span>segurança?</span></h2><p class="t">As polícias e a Guarda Civil da região que aderirem veem as ocorrências no painel delas, sem custo.</p><div class="cards"><div class="c" style="--c:#E8A23A"><b>Cada comando vê só a sua área</b><span>E todo acesso fica registrado.</span></div></div>',
   '<h2>Quer a sua rua <span>na rede?</span></h2><p class="t">Encontre um integrador certificado perto de você.</p><div class="cta"><b>Fale com a gente pelo direct<i>'+SETA+'</i></b><span>Ou acesse mwl.camera e clique em Buscar integrador.</span></div><p class="t" style="font-size:22px;color:#5B6878;margin-top:40px">O MWL.camera é uma plataforma de tecnologia e não substitui o 190.</p>',
  ],
  'resumo': '<div class="eb">Segurança colaborativa</div><h2 style="margin-top:40px">A sua rua vigiada <span>por quem mora nela.</span></h2><div class="cards"><div class="c"><b>1. O integrador conecta as câmeras</b></div><div class="c"><b>2. Vizinhos compartilham num raio de 500&nbsp;m</b></div><div class="c" style="--c:#E8A23A"><b>3. Ocorrências com a gravação</b><span>Chegam ao integrador e ao painel das forças que aderirem.</span></div></div>',
  'story': '<div class="eb">Segurança colaborativa</div><h1 style="font-size:84px">A sua rua vigiada <span>por quem mora nela.</span></h1><div class="cards"><div class="c"><b>Câmeras num raio de 500&nbsp;m</b></div><div class="c" style="--c:#E8A23A"><b>Painel das forças de segurança</b></div></div><div class="cta"><b>Fale com a gente pelo direct<i>'+SETA+'</i></b></div>',
 },
}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for slug, d in POSTS.items():
            out = BASE / slug; out.mkdir(exist_ok=True)
            (out/'logo.png').write_bytes((BASE/'logo.png').read_bytes())
            jobs = [(f'slide{i+1}', page(s, i+1, len(d['slides']), i == 0), 1350) for i, s in enumerate(d['slides'])]
            jobs += [('resumo', page(d['resumo']), 1350), ('story', page(d['story'], story=True), 1920)]
            for name, html, h in jobs:
                f = out/f'{name}.html'; f.write_text(html)
                pg = await b.new_page(viewport={'width':1080,'height':h})
                await pg.goto('file://'+str(f)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(200)
                await pg.screenshot(path=str(out/f'{name}.jpg'), type='jpeg', quality=90); await pg.close()
        await b.close()
asyncio.run(main())
