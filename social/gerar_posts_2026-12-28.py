"""Gera o lote semanal de 29 a 31/12/2026: carrossel, resumo, story, telas do Reels, capa do Reels.
Uso: python3 social/gerar_posts_2026-12-28.py  (depois: PDF e MP4 com o script de montagem)"""
import asyncio, pathlib
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOGO = "../../brand/flycomp-logo.png"  # relativo à pasta do post
VG = "../../brand/vigilant-branco.png"  # Vision XDR by Vigilant: logo da Vigilant no card

ICONS = {
 "monitor": '<rect width="20" height="14" x="2" y="3" rx="2"/><path d="M8 21h8"/><path d="M12 17v4"/><path d="m7 10 3 3 7-7"/>',
 "card": '<rect width="20" height="14" x="2" y="5" rx="2"/><path d="M2 10h20"/><path d="M6 15h4"/>',
 "key": '<path d="m15.5 7.5 2.3 2.3a1 1 0 0 0 1.4 0l2.1-2.1a1 1 0 0 0 0-1.4L19 4"/><path d="m21 2-9.6 9.6"/><circle cx="7.5" cy="15.5" r="5.5"/>',
}
def svg(k, s=100, c="#FFFFFF"):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>'

NW = lambda t: f'<span style="white-space:nowrap">{t}</span>'

POSTS = [
 dict(slug="2026-12-29-computador-da-maquina", icon="monitor", kicker="RANSOMWARE",
  titulo="Um computador parou <span>uma máquina inteira.</span>",
  sub="O computador que comanda o equipamento costuma ser o mais esquecido.",
  fatos=["No domingo (20/12), um ataque de sequestro de dados atingiu <b>um computador ligado a um aparelho de radioterapia</b> do Caism, hospital da Unicamp, em Campinas.",
         "O aparelho <b>ficou fora de operação</b> e as sessões de 21 a 23/12 foram remarcadas.",
         "A equipe de TI <b>restaurou o computador a partir de cópias de segurança</b>. A Unicamp diz que não houve vazamento e reforçou a proteção dos equipamentos."],
  fonte="A Cidade ON e Canaltech", fonte_curta="A Cidade ON",
  riscos=["Na fábrica, a máquina também é comandada por um computador comum.",
          "Esse computador quase nunca é atualizado nem vigiado.",
          "Se ele para, a produção para junto, mesmo com o resto da rede funcionando."],
  passos=["Liste os computadores que comandam máquinas e equipamentos.",
          "Separe esses computadores da rede do escritório e da internet.",
          "Tenha cópia de segurança desses computadores e teste a volta.",
          "Monitore 24h também os computadores da produção."],
  passos_curtos=["Liste os computadores das máquinas", "Separe da rede do escritório",
                 "Cópia de segurança testada", "Monitoramento 24h"],
  story_t="Um computador <span>parou a máquina</span>",
  story_p="O computador que comanda o equipamento costuma ser o mais esquecido.",
  story_li=["Separe da rede do escritório", "Cópia de segurança testada", "Monitoramento 24h"]),
 dict(slug="2026-12-30-pagamento-grampeado", icon="card", kicker="VAREJO ONLINE",
  titulo="O cliente pagou. <span>O cartão foi junto para o golpista.</span>",
  sub="Um código escondido no pagamento pode passar meses sem ninguém ver.",
  fatos=["A Electrolux informou que um <b>código malicioso</b> foi colocado no pagamento de cinco lojas online de peças e acessórios na Austrália.",
         "O código levava o cliente a um <b>formulário falso</b> que pedia nome, contato e dados do cartão. A exposição pode ter durado de 1/9 a 25/12.",
         "Segundo a empresa, o código entrou <b>usando o acesso de um fornecedor</b>. Cerca de 18 mil clientes podem ter sido afetados."],
  fonte="Painel Político (com Reuters)", fonte_curta="Painel Político",
  riscos=["A loja segue vendendo normalmente, por isso ninguém desconfia.",
          "O prejuízo chega ao cliente, e a confiança na marca vai junto.",
          "Acesso de fornecedor ao site ou à plataforma também é porta de entrada."],
  passos=["Vigie mudanças nas páginas do site, principalmente no pagamento.",
          "Revise quem tem acesso à loja online e tire o que não é usado.",
          "Exija login com segunda etapa para equipe e fornecedores.",
          "Monitore 24h as máquinas e servidores que mexem no site."],
  passos_curtos=["Vigie a página de pagamento", "Revise os acessos à loja",
                 "Login com segunda etapa", "Monitoramento 24h"],
  story_t="Pagamento <span>grampeado</span>",
  story_p="Um código escondido no site pode copiar o cartão do cliente por meses.",
  story_li=["Vigie a página de pagamento", "Revise acessos de fornecedores", "Monitoramento 24h"]),
 dict(slug="2026-12-31-chave-do-fornecedor", icon="key", kicker="ACESSO DE FORNECEDOR",
  titulo="A chave do fornecedor <span>abriu a porta da empresa.</span>",
  sub="Quem trabalha com você também pode ser o caminho do invasor.",
  fatos=["Invasores atacaram um <b>fornecedor da Samsung</b> e pegaram uma chave digital de acesso guardada nos arquivos dele.",
         "Com ela, entraram numa <b>plataforma interna de documentos</b> da Samsung e tiraram arquivos entre 6 e 8/12.",
         "A equipe de segurança percebeu no dia 9, <b>trocou as chaves</b> e bloqueou acessos de fora. A autoridade de dados da Coreia investiga."],
  fonte="ANTI/HYPE",
  riscos=["Fornecedor com acesso aos seus sistemas é uma porta que você não controla.",
          "Chave de acesso esquecida em arquivos não pede senha a ninguém.",
          "Sem alguém vigiando, os dados saem aos poucos e ninguém percebe."],
  passos=["Liste os fornecedores que acessam seus sistemas e o que cada um vê.",
          "Troque chaves e senhas de acesso de terceiros com frequência.",
          "Dê a cada fornecedor só o acesso de que ele precisa.",
          "Monitore 24h para perceber cedo uma saída estranha de arquivos."],
  passos_curtos=["Liste os acessos de fornecedores", "Troque chaves e senhas",
                 "Acesso mínimo para cada um", "Monitoramento 24h"],
  story_t="A chave <span>do fornecedor</span>",
  story_p="Quem trabalha com você também pode ser o caminho do invasor.",
  story_li=["Liste os acessos de terceiros", "Troque chaves e senhas", "Monitoramento 24h"]),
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
