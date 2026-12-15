"""Gera o lote semanal de 15 a 17/12/2026: carrossel, resumo, story, telas do Reels, capa do Reels.
Uso: python3 social/gerar_posts_2026-12-15.py  (depois: PDF e MP4 com o script de montagem)"""
import asyncio, pathlib
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOGO = "../../brand/flycomp-logo.png"  # relativo à pasta do post
VG = "../../brand/vigilant-branco.png"  # Vision XDR by Vigilant: logo da Vigilant no card

ICONS = {
 "database": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5V19A9 3 0 0 0 21 19V5"/><path d="M3 12A9 3 0 0 0 21 12"/>',
 "cart": '<circle cx="8" cy="21" r="1"/><circle cx="19" cy="21" r="1"/><path d="M2.05 2.05h2l2.66 12.42a2 2 0 0 0 2 1.58h9.78a2 2 0 0 0 1.95-1.57l1.65-7.43H5.12"/>',
 "msgwarn": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M12 7v2"/><path d="M12 13h.01"/>',
}
def svg(k, s=100, c="#FFFFFF"):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>'

POSTS = [
 dict(slug="2026-12-15-dados-viram-chantagem", icon="database", kicker="ROUBO DE DADOS",
  titulo="Roubaram os dados. <span>Agora vem a chantagem.</span>",
  sub="Hoje o criminoso nem precisa parar a empresa para cobrar caro.",
  fatos=["A Nestlé confirmou em 10/12 que criminosos <b>acessaram sem autorização</b> dados de funcionários, consumidores e parceiros comerciais.",
         "Dois grupos dizem ser os autores. Segundo a imprensa, um deles pede <b>US$ 80 milhões</b> para não divulgar o material.",
         "A empresa diz que as <b>operações seguem normais</b>, que contratou especialistas e avisou as autoridades."],
  fonte="Times Brasil (CNBC)",
  riscos=["Lista de clientes, contratos e folha de pagamento valem dinheiro para o criminoso.",
          "A ameaça de divulgar os dados vira pressão sobre a empresa e os parceiros.",
          "Clientes, auditoria e seguradora vão querer saber o que saiu e quando."],
  passos=["Saiba onde estão os dados importantes e quem acessa cada um.",
          "Dê acesso só a quem precisa e ative a verificação em duas etapas.",
          "Monitore 24h para perceber cópia ou envio estranho de arquivos.",
          "Tenha um plano para investigar, conter e avisar quem precisa saber."],
  passos_curtos=["Saiba onde estão os dados", "Acesso só para quem precisa",
                 "Monitoramento 24h", "Plano para conter e avisar"],
  story_t="Roubaram os dados. <span>Vem a chantagem.</span>",
  story_p="O criminoso nem precisa parar a empresa para cobrar caro.",
  story_li=["Dados importantes mapeados", "Acesso só para quem precisa", "Monitoramento 24h"]),
 dict(slug="2026-12-16-loja-online-fora-do-ar", icon="cart", kicker="ATAQUE AO VAREJO",
  titulo="Em pleno dezembro, <span>a venda online parou.</span>",
  sub="E o segundo ataque veio quatro dias depois do primeiro.",
  fatos=["A Woolworths, maior rede de supermercados da Austrália, informou em 4/12 um <b>acesso indevido</b> a uma base com cerca de 14 milhões de registros de clientes.",
         "Em 8/12, achou criminosos <b>em outros sistemas</b> e desligou as compras online e o programa de fidelidade.",
         "As lojas físicas seguiram abertas. Em 14/12, a rede informou perda de cerca de <b>A$ 180 milhões em vendas</b> (perto de R$ 668 milhões) em seis dias."],
  fonte="ANTI/HYPE",
  riscos=["No fim de ano, cada dia fora do ar pesa mais no caixa.",
          "Depois de um ataque, o invasor pode continuar escondido em outro sistema.",
          "Sem plano B, venda, entrega e pagamento param juntos."],
  passos=["Depois de um incidente, investigue todas as máquinas, não só a afetada.",
          "Troque senhas e revise os acessos de funcionários e fornecedores.",
          "Tenha um plano B para vender e receber se o sistema cair.",
          "Monitore 24h para pegar o invasor antes do segundo golpe."],
  passos_curtos=["Investigue todas as máquinas", "Troque senhas e acessos",
                 "Plano B para vender", "Monitoramento 24h"],
  story_t="A loja online <span>saiu do ar</span>",
  story_p="No fim de ano, cada dia parado pesa mais no caixa.",
  story_li=["Investigação completa", "Plano B para vender", "Monitoramento 24h"]),
 dict(slug="2026-12-17-golpes-fim-de-ano", icon="msgwarn", kicker="GOLPES DE FIM DE ANO",
  titulo="Golpista também <span>usa o nome de empresas.</span>",
  sub="No fim de ano, perfis e números falsos se espalham.",
  fatos=["O Google publicou um alerta sobre golpes de fim de ano, como <b>perfis falsos de empresas</b> em aplicativos de mensagem.",
         "As mensagens trazem <b>QR codes</b> que levam a uma tela falsa para roubar o login. Também circulam <b>números falsos de atendimento</b>.",
         "Pesquisa da Serasa: <b>22%</b> dos entrevistados já receberam tentativa de golpe ligada às compras de Natal."],
  fonte="Forbes Brasil e Agência Brasil",
  riscos=["Seu cliente pode pagar um golpista achando que fala com você.",
          "Um login roubado da equipe abre a porta para o <span style=\"white-space:nowrap\">e-mail</span> e os sistemas.",
          "Golpe com o seu nome desgasta a confiança na marca."],
  passos=["Divulgue com clareza os canais oficiais de atendimento.",
          "Não faça login por link ou QR code recebido em mensagem.",
          "Confirme por outro canal pedidos de pagamento ou troca de conta.",
          "Ative a verificação em duas etapas e monitore as máquinas 24h."],
  passos_curtos=["Canais oficiais divulgados", "Nada de login por QR code",
                 "Confirme pagamentos", "Duas etapas e monitoramento"],
  story_t="Golpista usa <span>nome de empresa</span>",
  story_p="Perfis e números falsos de atendimento se espalham no fim de ano.",
  story_li=["Canais oficiais divulgados", "Nada de login por QR code", "Pagamento confirmado"]),
]

CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{width:{W}px;height:{H}px;background:linear-gradient(180deg,#EBF5FF 0%,#FFFFFF 60%);font-family:Inter,sans-serif;color:#111827;position:relative;overflow:hidden}
h1,h2{font-family:'Inter Display',Inter,sans-serif;font-weight:800;letter-spacing:-1.5px;color:#111827}
h1 span,h2 span{color:#0B66FF}
.k{font-size:26px;font-weight:600;letter-spacing:4px;color:#0B66FF}
.logo{width:211px;height:120px;object-fit:contain;object-position:left}
.ic{width:150px;height:150px;border-radius:40px;background:linear-gradient(160deg,#0B66FF,#0A4A9E);display:flex;align-items:center;justify-content:center}
.lead{font-size:40px;line-height:1.38;color:#4B5563}
.fato{font-size:40px;line-height:1.38;color:#4B5563;padding-left:28px;border-left:6px solid #2BA3FF}
.fato b,.lead b{color:#111827}
.src{font-size:26px;color:#6B7280}
.card{background:#fff;border:2px solid #E5E7EB;border-left:10px solid #0B66FF;border-radius:22px;padding:28px 34px;font-size:40px;line-height:1.32;color:#111827}
.step{display:flex;gap:28px;align-items:flex-start;font-size:40px;line-height:1.32;color:#111827}
.n{flex:0 0 68px;height:68px;border-radius:20px;background:#0B66FF;color:#fff;font-weight:700;font-size:34px;display:flex;align-items:center;justify-content:center}
.fly{background:#0A4A9E;color:#fff;border-radius:26px;padding:30px 34px}
.fly h3{font-family:'Inter Display';font-weight:800;font-size:38px;margin-bottom:6px}
.fly p{font-size:30px;line-height:1.35;color:#DCEBFF}
.cta{background:#fff;border:3px solid #0B66FF;border-radius:24px;padding:24px 32px;font-size:34px;font-weight:700;color:#0A4A9E}
.foot{position:absolute;left:96px;right:96px;bottom:56px;display:flex;justify-content:space-between;align-items:center;font-size:26px;color:#6B7280;border-top:1px solid #E5E7EB;padding-top:28px}
.foot strong{color:#0A4A9E}
"""

def page(W, H, body):
    return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS.replace("{W}",str(W)).replace("{H}",str(H))}</style></head><body>{body}</body></html>'

def foot(i, n, arraste=False):
    right = '<span style="color:#111827;font-weight:600">Arraste →</span>' if arraste else ''
    return f'<div class="foot"><span><strong>FlyComp Digital</strong> · {i}/{n}</span>{right}</div>'

def telas(p, cta="Fale com a gente pelo direct."):
    """Conteúdo das 5 telas, sem moldura (usado no carrossel e no Reels)."""
    t1 = f'''<img class="logo" src="{LOGO}"><div style="height:40px"></div><div class="ic">{svg(p["icon"])}</div><div style="height:48px"></div>
<div class="k">{p["kicker"]}</div><div style="height:28px"></div>
<h1 style="font-size:92px;line-height:1.04">{p["titulo"]}</h1><div style="height:40px"></div><p class="lead">{p["sub"]}</p>'''
    t2 = '<div class="k">O QUE ACONTECEU</div><div style="height:28px"></div><h2 style="font-size:72px;line-height:1.06">Nesta semana, <span>no noticiário</span></h2><div style="height:52px"></div>' + \
         '<div style="display:flex;flex-direction:column;gap:36px">' + "".join(f'<p class="fato">{f}</p>' for f in p["fatos"]) + \
         f'</div><div style="height:40px"></div><p class="src">Fonte: {p["fonte"]}</p>'
    t3 = '<div class="k">O RISCO</div><div style="height:28px"></div><h2 style="font-size:72px;line-height:1.06">O que isso tem a ver <span>com a sua empresa</span></h2><div style="height:52px"></div>' + \
         '<div style="display:flex;flex-direction:column;gap:24px">' + "".join(f'<div class="card">{r}</div>' for r in p["riscos"]) + '</div>'
    t4 = '<div class="k">O QUE FAZER</div><div style="height:28px"></div><h2 style="font-size:72px;line-height:1.06">4 passos <span>para começar</span></h2><div style="height:52px"></div>' + \
         '<div style="display:flex;flex-direction:column;gap:34px">' + "".join(f'<div class="step"><div class="n">{i}</div><div>{s}</div></div>' for i, s in enumerate(p["passos"], 1)) + '</div>'
    t5 = f'''<img class="logo" src="{LOGO}"><div style="height:28px"></div><h2 style="font-size:72px;line-height:1.06">Como a FlyComp <span>ajuda</span></h2><div style="height:36px"></div>
<div style="display:flex;flex-direction:column;gap:22px">
<div class="fly"><img src="{VG}" style="height:34px;margin-bottom:14px;display:block"><h3>Vision XDR by Vigilant</h3><p>Monitoramento e resposta 24h em todas as máquinas. Analisa o comportamento, não só vírus conhecidos, e integra com o que você já tem.</p></div>
<div class="fly"><h3>Vision MDR</h3><p>Analista da FlyComp que responde e corrige o incidente. Inclui diagnóstico e teste de invasão com a Thallium Security.</p></div>
<p style="font-size:27px;line-height:1.4;color:#4B5563">Time com atuação no Muralha Paulista (SSP-SP), no Disque Denúncia 181 e na segurança da PMESP.</p>
<div class="cta">Teste grátis do Vision XDR. {cta}</div></div>'''
    return [t1, t2, t3, t4, t5]

def carrossel(p, cta="Fale com a gente pelo direct."):
    out = []
    for i, c in enumerate(telas(p, cta), 1):
        out.append(page(1080, 1350, f'<div style="position:absolute;left:96px;right:96px;top:88px;bottom:150px;display:flex;flex-direction:column;justify-content:center"><div>{c}</div></div>{foot(i, 5, arraste=(i == 1))}'))
    return out

def reel(p):
    # área segura: 250 px em cima, 350 px embaixo; tela centralizada nessa faixa
    return [page(1080, 1920, f'<div style="position:absolute;left:96px;right:96px;top:250px;bottom:350px;display:flex;flex-direction:column;justify-content:center"><div>{c}</div></div>') for c in telas(p)]

def resumo(p):
    passos = "".join(f'<div class="step" style="font-size:38px"><div class="n" style="flex-basis:66px;height:66px;font-size:32px">{i}</div><div style="padding-top:8px">{s}</div></div>' for i, s in enumerate(p["passos_curtos"], 1))
    body = f'''<div style="position:absolute;left:80px;right:80px;top:64px;bottom:56px;display:flex;flex-direction:column">
<div style="display:flex;justify-content:space-between;align-items:center"><img class="logo" style="width:190px;height:100px" src="{LOGO}"><div class="k" style="font-size:24px">{p["kicker"]}</div></div>
<div style="height:24px"></div><h1 style="font-size:70px;line-height:1.05">{p["titulo"]}</h1>
<div style="height:48px"></div><div class="k" style="font-size:24px">O QUE FAZER</div><div style="height:20px"></div>
<div style="display:flex;flex-direction:column;gap:30px">{passos}</div>
<div style="margin-top:auto" class="fly"><div style="font-size:24px;letter-spacing:3px;font-weight:600;color:#9CC8FF;margin-bottom:14px">COMO A FLYCOMP AJUDA</div>
<img src="{VG}" style="height:30px;margin-bottom:12px;display:block"><h3 style="font-size:36px">Vision XDR by Vigilant</h3><p style="margin-bottom:14px">Monitoramento e resposta 24h em todas as máquinas</p>
<h3 style="font-size:36px">Vision MDR</h3><p>Analista que responde e corrige o incidente</p></div>
<div style="height:18px"></div><div style="display:flex;justify-content:space-between;align-items:center;font-size:30px"><b style="color:#0A4A9E">Peça o teste grátis do Vision XDR</b><span style="font-size:22px;color:#6B7280">Fonte: {p["fonte"]}</span></div></div>'''
    return page(1080, 1350, body)

def story(p):
    lis = "".join(f'<li>{x}</li>' for x in p["story_li"])
    body = f'''<style>.w{{position:absolute;left:90px;right:90px;top:250px;bottom:370px;display:flex;flex-direction:column}}.w>*{{flex-shrink:0}}
.w .logo{{width:240px;height:auto;margin-bottom:56px}}.w .ic{{width:170px;height:170px;border-radius:44px;margin-bottom:44px}}
.w h1{{font-size:88px;line-height:1.04;margin-bottom:36px}}.w p{{font-size:42px;line-height:1.4;color:#4B5563;margin-bottom:44px}}
ul{{list-style:none;display:flex;flex-direction:column;gap:24px}}li{{font-size:40px;line-height:1.3;padding:26px 32px;background:#fff;border:2px solid #E5E7EB;border-left:10px solid #0B66FF;border-radius:22px;color:#111827}}
.sc{{margin-top:auto;font-size:40px;font-weight:700;color:#0A4A9E}}</style>
<div class="w"><img class="logo" src="{LOGO}"><div class="ic">{svg(p["icon"])}</div><h1>{p["story_t"]}</h1><p>{p["story_p"]}</p><ul>{lis}</ul><div class="sc">Fale com a gente pelo direct</div></div>'''
    return page(1080, 1920, body)

async def shot(pg, html_path, out, w, h):
    await pg.set_viewport_size({"width": w, "height": h})
    await pg.goto("file://" + str(html_path)); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(150)
    await pg.screenshot(path=str(out), type="jpeg", quality=92, clip={"x": 0, "y": 0, "width": w, "height": h})

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome"); pg = await b.new_page()
        import os
        so = os.environ.get("SO_POST")
        for p in POSTS:
            if so and p["slug"] != so: continue
            d = ROOT / "social" / p["slug"]; (d / "html").mkdir(parents=True, exist_ok=True); (d / "reel-telas").mkdir(exist_ok=True)
            jobs = []
            for i, h in enumerate(carrossel(p), 1): jobs.append((f"html/slide{i}.html", h, f"slide{i}.jpg", 1080, 1350))
            for i, h in enumerate(reel(p), 1): jobs.append((f"html/reel{i}.html", h, f"reel-telas/reel{i}.jpg", 1080, 1920))
            jobs.append(("html/slide5-facebook.html", carrossel(p, "Fale com a gente por mensagem.")[4], "slide5-facebook.jpg", 1080, 1350))
            jobs.append(("html/slide5-linkedin.html", carrossel(p, "WhatsApp <span style=\"white-space:nowrap\">(11) 4283-7330</span> ou flycomp.digital")[4], "slide5-linkedin.jpg", 1080, 1350))
            jobs.append(("html/resumo.html", resumo(p), "resumo.jpg", 1080, 1350))
            jobs.append(("html/story.html", story(p), "story.jpg", 1080, 1920))
            for hp, h, out, w, hh in jobs:
                f = d / hp; f.write_text(h.replace('src="../../brand', 'src="../../../brand'), encoding="utf-8")
                await shot(pg, f, d / out, w, hh)
        await b.close()

asyncio.run(main())
