import asyncio, os, pathlib
from playwright.async_api import async_playwright
B=pathlib.Path(__file__).resolve().parent; LOGO="../brand/mwl/mwl-simbolo-800.png"
I={
"users":'<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
"cctv":'<path d="M16.75 12h3.632a1 1 0 0 1 .894 1.447l-2.034 4.069a1 1 0 0 1-1.708.134l-2.124-2.97"/><path d="M17.106 9.053a1 1 0 0 1 .447 1.341l-3.106 6.211a1 1 0 0 1-1.342.447L3.61 12.3a2.92 2.92 0 0 1-1.3-3.91L3.69 5.6a2.92 2.92 0 0 1 3.92-1.3z"/><path d="M2 19h3.76a2 2 0 0 0 1.8-1.1L9 15"/><path d="M2 21v-4"/><path d="M7 9h.01"/>',
"handshake":'<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/>',
"shield":'<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
"chat":'<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
"heart":'<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
}
def svg(k,size,color): return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{I[k]}</svg>'
D=[
("como-funciona","cctv","Como <span>funciona</span>","Segurança colaborativa, rua por rua.",["As câmeras que você já tem entram na plataforma","Ao vivo e gravações, no celular e na web","Ocorrências chegam ao integrador e às forças de segurança, com a gravação anexada"]),
("vizinhos","users","Raio de <span>500 m</span>","Cada participante vê as câmeras compartilhadas perto do seu endereço.",["Moradores, comércios e condomínios juntos","A rede cresce a cada câmera nova","Os vizinhos acompanham as câmeras compartilhadas"]),
("forcas-de-seguranca","shield","Forças de <span>segurança</span>","As polícias e a Guarda Civil que aderirem veem as ocorrências no painel delas, sem custo.",["Cada comando vê só a sua área","Todo acesso fica registrado","Integração com o Muralha Paulista, o Smart Sampa e sistemas de outros estados"]),
("integradores","handshake","Para <span>integradores</span>","Sistema e hardware white label com a sua marca.",["MWL.camera: o sistema","ODL.camera: o hardware","Você fica com o cliente e com a receita"]),
("apep","heart","Parte do lucro vai para a <span>APEP Brasil</span>","Associação Poder Emana do Povo: associação civil sem fins lucrativos e apartidária que fiscaliza a gestão pública com dados auditáveis.",["Parte do lucro do MWL.camera e do ODL.camera é doada à APEP","É o povo pelo povo","Saiba mais em apepbrasil.org"]),
("contato","chat","Fale com <span>a gente</span>","Quer a sua rua na rede? Encontre um integrador perto de você.",["Direct aqui do Instagram","WhatsApp (11) 4283-7330","mwl.camera"]),
]
FONTES=os.path.relpath(B.parent/"brand"/"mwl"/"fontes"/"fontes.css",B)
# Visual do mwl.seg.br: papel #F5F7F9, tinta #0E1A28, cinza #5B6878, linha #DFE5EB, azul #1E5DA6,
# azul-esc #11325A, azul-claro #E6EEF8, sinal #E8A23A, raio 28px, Bricolage Grotesque + Figtree.
ROOT=":root{--papel:#F5F7F9;--tinta:#0E1A28;--cinza:#5B6878;--linha:#DFE5EB;--azul:#1E5DA6;--azul-esc:#11325A;--azul-claro:#E6EEF8;--sinal:#E8A23A;--raio:28px}"
SETA='<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg>'
CAPA="""<!doctype html><html><head><meta charset="utf-8"><style>"""+ROOT+"""*{margin:0}body{width:1080px;height:1920px;background:var(--papel);display:flex;align-items:center;justify-content:center}
.c{width:660px;height:660px;border-radius:50%;background:var(--azul-esc);display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 18px var(--azul-claro);position:relative}
.c:after{content:"";position:absolute;right:92px;top:92px;width:46px;height:46px;border-radius:50%;background:var(--sinal);box-shadow:0 0 0 12px rgba(232,162,58,.28)}</style></head><body><div class="c">{ICON}</div></body></html>"""
STORY="""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="{FONTES}"><style>"""+ROOT+"""
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;background:var(--papel);font-family:Figtree,sans-serif;color:var(--tinta);position:relative;overflow:hidden}
.raio{position:absolute;right:-230px;top:-200px;width:760px;height:760px;border-radius:50%;border:4px dashed var(--azul);background:rgba(30,93,166,.07)}
.raio:after{content:"";position:absolute;left:50%;top:50%;width:40px;height:40px;margin:-20px;border-radius:50%;background:var(--sinal);box-shadow:0 0 0 14px rgba(232,162,58,.28)}
.w{position:absolute;left:90px;right:90px;top:250px;bottom:370px;display:flex;flex-direction:column}.w>*{flex-shrink:0}
.marca{display:flex;align-items:center;gap:22px;margin-bottom:50px}.marca img{width:110px}.marca b{font-family:"Bricolage Grotesque";font-size:50px;font-weight:800;letter-spacing:-.5px;display:block;line-height:1}.marca small{display:block;font-size:26px;font-weight:600;color:var(--cinza);margin-top:8px}
.ic{width:170px;height:170px;border-radius:var(--raio);background:var(--azul-claro);border:2px solid #cfdcee;display:flex;align-items:center;justify-content:center;margin-bottom:40px}
h1{font-family:"Bricolage Grotesque";font-weight:800;font-size:90px;line-height:1.02;letter-spacing:-2px;margin-bottom:28px}h1 span{color:var(--azul)}
p{font-size:42px;line-height:1.4;color:var(--cinza);margin-bottom:40px}
ul{list-style:none;display:flex;flex-direction:column;gap:22px}
li{font-size:40px;font-weight:500;line-height:1.3;padding:28px 34px 28px 78px;background:#fff;border:2px solid var(--linha);border-radius:var(--raio);position:relative}
li:before{content:"";position:absolute;left:34px;top:50%;width:18px;height:18px;margin-top:-9px;border-radius:50%;background:var(--azul)}
.cta{margin-top:auto;align-self:flex-start;display:flex;align-items:center;gap:22px;background:var(--azul-esc);color:#fff;border-radius:999px;padding:24px 26px 24px 44px;font-size:40px;font-weight:700}
.cta i{width:64px;height:64px;border-radius:50%;background:rgba(255,255,255,.16);display:flex;align-items:center;justify-content:center}
ul{margin-bottom:40px}
.s-apep .marca{margin-bottom:40px}.s-apep .ic{width:140px;height:140px;margin-bottom:32px}.s-apep h1{font-size:76px;margin-bottom:24px}.s-apep p{font-size:36px;margin-bottom:32px}.s-apep li{font-size:36px;padding:22px 30px 22px 72px}.s-apep ul{gap:18px}
</style></head><body class="s-{SLUG}"><div class="raio"></div><div class="w"><div class="marca"><img src="{LOGO}"><div><b>MWL.camera</b><small>Segurança colaborativa</small></div></div><div class="ic">{ICON}</div><h1>{T}</h1><p>{P}</p><ul>{LI}</ul>{CTA}</div></body></html>"""
PERFIL="""<!doctype html><html><head><meta charset="utf-8"><style>"""+ROOT+"""*{margin:0}body{width:1080px;height:1080px;background:var(--papel);display:flex;align-items:center;justify-content:center}
img{width:760px}</style></head><body><img src="{LOGO}"></body></html>"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        for slug,ic,t,txt,itens in D:
            for kind,h in [("capa",CAPA.replace("{ICON}",svg(ic,360,"#FFFFFF"))),
                           ("story",STORY.replace("{SLUG}",slug).replace("{FONTES}",FONTES).replace("{LOGO}",LOGO).replace("{ICON}",svg(ic,100,"#1E5DA6")).replace("{T}",t).replace("{P}",txt).replace("{LI}","".join(f"<li>{x}</li>" for x in itens)).replace("{CTA}",f'<div class="cta">Fale com a gente pelo direct<i>{SETA}</i></div>' if slug!="contato" else ""))]:
                f=B/f"{kind}-{slug}.html"; f.write_text(h,encoding="utf-8")
                await pg.goto("file://"+str(f)); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(120)
                await pg.screenshot(path=str(B/f"{kind}-{slug}.jpg"),type="jpeg",quality=92)
                if kind=="story":
                    fim=await pg.evaluate("Math.max(...[...document.querySelectorAll('.w *')].map(e=>e.getBoundingClientRect().bottom))")
                    print(f"story-{slug}: conteúdo termina em y={fim:.0f} (limite 1550)")
        pp=await b.new_page(viewport={"width":1080,"height":1080})
        f=B/"perfil.html"; f.write_text(PERFIL.replace("{LOGO}",LOGO),encoding="utf-8")
        await pp.goto("file://"+str(f)); await pp.evaluate("document.fonts.ready"); await pp.wait_for_timeout(150)
        await pp.screenshot(path=str(B/"perfil.jpg"),type="jpeg",quality=95)
        await b.close()
asyncio.run(main())
