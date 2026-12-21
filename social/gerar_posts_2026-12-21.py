"""Gera o lote semanal de 22 a 24/12/2026: carrossel, resumo, story, telas do Reels, capa do Reels.
Uso: python3 social/gerar_posts_2026-12-21.py  (depois: PDF e MP4 com o script de montagem)"""
import asyncio, pathlib
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOGO = "../../brand/flycomp-logo.png"  # relativo à pasta do post
VG = "../../brand/vigilant-branco.png"  # Vision XDR by Vigilant: logo da Vigilant no card

ICONS = {
 "phone": '<rect width="14" height="20" x="5" y="2" rx="2" ry="2"/><path d="M12 7v5"/><path d="M12 15.5h.01"/>',
 "puzzle": '<path d="M15.39 4.39a1 1 0 0 0 1.68-.474 2.5 2.5 0 1 1 3.014 3.015 1 1 0 0 0-.474 1.68l1.683 1.682a2.414 2.414 0 0 1 0 3.414L19.61 15.39a1 1 0 0 1-1.68-.474 2.5 2.5 0 1 0-3.014 3.015 1 1 0 0 1 .474 1.68l-1.683 1.682a2.414 2.414 0 0 1-3.414 0L8.61 19.61a1 1 0 0 0-1.68.474 2.5 2.5 0 1 1-3.014-3.015 1 1 0 0 0 .474-1.68l-1.683-1.682a2.414 2.414 0 0 1 0-3.414L4.39 8.61a1 1 0 0 1 1.68.474 2.5 2.5 0 1 0 3.014-3.015 1 1 0 0 1-.474-1.68l1.683-1.682a2.414 2.414 0 0 1 3.414 0z"/>',
 "moon": '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>',
}
def svg(k, s=100, c="#FFFFFF"):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>'

POSTS = [
 dict(slug="2026-12-22-golpe-com-dados-do-cliente", icon="phone", kicker="DADOS VAZADOS",
  titulo="Vazou o dado do cliente. <span>O golpe chega no celular dele.</span>",
  sub="Com informação verdadeira, a mensagem falsa fica fácil de acreditar.",
  fatos=["A Gol informou em 15/12 um <b>acesso não autorizado</b>, ocorrido em 10/12, a um de seus sistemas. Saíram nome, CPF, contato e dados de reservas.",
         "Logo depois, passageiros receberam no WhatsApp a cobrança de uma <b>taxa de embarque falsa</b>, com nome, destino e código da reserva verdadeiros.",
         "A empresa diz que <b>não cobra taxas por mensagem</b>, avisou a autoridade de dados e chamou especialistas independentes."],
  fonte="NC News",
  riscos=["Dado vazado vira isca: o golpe parece oficial porque usa informação real.",
          "Seu cliente perde dinheiro achando que está pagando a sua empresa.",
          "Quanto mais tempo o invasor fica lá dentro, mais dados ele leva."],
  passos=["Monitore 24h para perceber cedo um acesso estranho aos dados.",
          "Guarde só os dados de que precisa e limite quem acessa cada um.",
          "Diga ao cliente, com clareza, como você cobra e por onde fala.",
          "Tenha um plano para conter, investigar e avisar rápido."],
  passos_curtos=["Monitoramento 24h", "Menos dados, menos acessos",
                 "Canais de cobrança claros", "Plano para conter e avisar"],
  story_t="Vazou o dado. <span>Veio o golpe.</span>",
  story_p="Com informação real, a cobrança falsa parece oficial.",
  story_li=["Monitoramento 24h", "Canais de cobrança claros", "Plano para avisar o cliente"]),
 dict(slug="2026-12-23-falso-suporte-do-banco", icon="puzzle", kicker="GOLPE CONTRA EMPRESAS",
  titulo="O falso suporte do banco <span>pede para instalar algo.</span>",
  sub="E é aí que a senha da conta da empresa vai embora.",
  fatos=["A empresa de segurança Socket achou <b>19 extensões falsas</b> na loja oficial do Firefox, publicadas entre fevereiro e dezembro de 2026.",
         "Elas miravam <b>clientes empresariais do Banco do Brasil</b> e roubavam senha, códigos de acesso e a sessão aberta no navegador.",
         "Segundo alerta do banco, golpistas se passavam por <b>suporte</b>, por <span style=\"white-space:nowrap\">e-mail</span>, SMS, WhatsApp ou telefone, e pediam a instalação."],
  fonte="The Hacker News (pesquisa da Socket)", fonte_curta="The Hacker News",
  riscos=["Quem mexe no banco da empresa é alvo direto, a começar pelo financeiro.",
          "A extensão fica dentro do navegador e vê tudo o que é digitado.",
          "Proteção comum pode não estranhar algo que o próprio usuário instalou."],
  passos=["Banco não pede para instalar nada: desligue e ligue no número oficial.",
          "Só a TI instala extensões; bloqueie as demais nas máquinas.",
          "Use um computador só para o banco da empresa.",
          "Monitore 24h para pegar comportamento estranho no navegador."],
  passos_curtos=["Banco não pede instalação", "Só a TI instala extensões",
                 "Computador só para o banco", "Monitoramento 24h"],
  story_t="Falso suporte <span>do banco</span>",
  story_p="Ele pede para instalar uma ferramenta e leva a senha da empresa.",
  story_li=["Banco não pede instalação", "Só a TI instala extensões", "Monitoramento 24h"]),
 dict(slug="2026-12-24-ataque-no-recesso", icon="moon", kicker="FIM DE ANO",
  titulo="No recesso, a empresa para. <span>O ataque, não.</span>",
  sub="O criminoso aproveita a hora em que ninguém está olhando.",
  fatos=["Levantamento da Nava divulgado nesta semana: empresas no Brasil receberam em média <b>mais de 4,1 mil tentativas de ataque por semana</b> em 2026.",
         "É uma alta de <b>46%</b> em um ano, quase o dobro da média mundial.",
         "Uma das falhas mais comuns: <b>pouca gente vigiando fora do horário comercial</b>, período preferido para tirar dados das empresas."],
  fonte="Brasil Inovador (levantamento Nava)", fonte_curta="Brasil Inovador",
  riscos=["No recesso, um alerta pode passar dias sem ninguém ver.",
          "Quando a equipe volta, os dados já saíram e o estrago está feito.",
          "Acesso esquecido de fornecedor ou <span style=\"white-space:nowrap\">ex-funcionário</span> também abre a porta."],
  passos=["Defina quem responde a um alerta no recesso, de dia e de noite.",
          "Revise acessos de <span style=\"white-space:nowrap\">ex-funcionários</span> e fornecedores antes da folga.",
          "Atualize os sistemas e confira se o backup está funcionando.",
          "Monitore 24h, inclusive fins de semana e feriados."],
  passos_curtos=["Plantão definido", "Acessos revisados",
                 "Atualização e backup", "Monitoramento 24h"],
  story_t="No recesso, <span>quem vigia?</span>",
  story_p="O criminoso aproveita a hora em que ninguém está olhando.",
  story_li=["Plantão definido", "Acessos revisados", "Monitoramento 24h"]),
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
<div style="height:18px"></div><div style="display:flex;justify-content:space-between;align-items:center;font-size:30px"><b style="color:#0A4A9E">Peça o teste grátis do Vision XDR</b><span style="font-size:22px;color:#6B7280;white-space:nowrap">Fonte: {p.get("fonte_curta", p["fonte"])}</span></div></div>'''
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
