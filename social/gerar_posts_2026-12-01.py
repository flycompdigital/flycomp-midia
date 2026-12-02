"""Gera o lote semanal de 01 a 04/12/2026: carrossel, resumo, story, telas do Reels, capa do Reels.
Uso: python3 social/gerar_posts_2026-12-01.py  (depois: PDF e MP4 com o script de montagem)"""
import asyncio, pathlib
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOGO = "../../brand/flycomp-logo.png"  # relativo à pasta do post
VG = "../../brand/vigilant-branco.png"  # Vision XDR by Vigilant: logo da Vigilant no card

ICONS = {
 "mic": '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" x2="12" y1="19" y2="22"/>',
 "shieldoff": '<path d="m2 2 20 20"/><path d="M5 5a1 1 0 0 0-1 1v7c0 5 3.5 7.5 7.67 8.94a1 1 0 0 0 .67.01c2.35-.82 4.48-1.97 5.9-3.71"/><path d="M9.309 3.652A12.252 12.252 0 0 0 11.24 2.28a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1v7a9.784 9.784 0 0 1-.08 1.264"/>',
 "package": '<path d="M11 21.73a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73z"/><path d="M12 22V12"/><path d="m3.3 7 8.7 5 8.7-5"/><path d="m7.5 4.27 9 5.15"/>',
}
def svg(k, s=100, c="#FFFFFF"):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[k]}</svg>'

POSTS = [
 dict(slug="2026-12-01-voz-clonada", icon="mic", kicker="GOLPE COM IA",
  titulo="A voz é conhecida. <span>O pedido é golpe.</span>",
  sub="Criminosos já usam inteligência artificial para imitar a voz de quem você confia.",
  fatos=["A OAB alertou que golpistas usam <b>inteligência artificial</b> para clonar a voz de advogados e mandar áudios falsos pelo WhatsApp.",
         "O áudio fala de uma suposta liberação de dinheiro de processo e pede uma transferência. No RS, uma vítima perdeu <b>mais de R$ 100 mil</b>.",
         "Em 25/11, a Polícia Civil gaúcha fez uma operação em São Paulo contra suspeitos do golpe."],
  fonte="TV Sim Brasil",
  riscos=["O mesmo truque pode imitar a voz do seu diretor pedindo um pagamento.",
          "Pressa e sigilo servem para impedir que alguém confira o pedido.",
          "Um áudio convincente passa por cima do bom senso da equipe."],
  passos=["Tenha regras claras para autorizar pagamentos, valendo também para a diretoria.",
          "Confirme pedidos fora do comum por um telefone já cadastrado, nunca pelo número que pediu.",
          "Trate como suspeito qualquer pedido urgente, sigiloso ou de troca de conta bancária.",
          "Treine o financeiro e combine uma palavra-código entre os gestores."],
  passos_curtos=["Regras claras para autorizar pagamentos", "Confirme por um telefone já cadastrado",
                 "Desconfie de pressa, sigilo e troca de conta", "Treine o financeiro e use palavra-código"],
  story_t="A voz é conhecida. <span>O pedido é golpe.</span>",
  story_p="Áudios falsos feitos com IA já pedem transferências pelo WhatsApp.",
  story_li=["Confirme por outro canal", "Desconfie de pressa e sigilo", "Regras claras para pagar"]),
 dict(slug="2026-12-02-ransomware-desliga-defesa", icon="shieldoff", kicker="RANSOMWARE",
  titulo="Antes do ataque, <span>eles desligam o alarme.</span>",
  sub="Grupos de ransomware tentam apagar as defesas da empresa antes de sequestrar os dados.",
  fatos=["Relatório da Trellix: entre abril e setembro, <b>102 organizações brasileiras</b> foram expostas em sites de grupos de ransomware, 1º lugar na América Latina.",
         "Em <b>40 de 94</b> campanhas analisadas, os criminosos tentaram desativar ou alterar as ferramentas de segurança.",
         "Falhas já conhecidas e senhas roubadas seguem entre as principais portas de entrada."],
  fonte="Olhar Digital (relatório Trellix)",
  riscos=["Um antivírus desligado não avisa ninguém que foi desligado.",
          "Falha conhecida e sem atualização é porta aberta.",
          "Senha vazada ou acesso de fornecedor vira caminho de entrada."],
  passos=["Tenha alguém de olho 24h no comportamento das máquinas.",
          "Receba alerta na hora se a proteção for desligada.",
          "Aplique as atualizações de segurança sem atraso.",
          "Use verificação em duas etapas e revise os acessos de fornecedores."],
  passos_curtos=["Olho 24h no comportamento das máquinas", "Alerta se a proteção for desligada",
                 "Atualizações de segurança em dia", "Duas etapas e acessos revisados"],
  story_t="Antes do ataque, <span>eles desligam o alarme</span>",
  story_p="O ransomware tenta apagar as defesas antes de sequestrar os dados.",
  story_li=["Monitoramento 24h", "Alerta se a proteção cair", "Atualizações em dia"]),
 dict(slug="2026-12-03-fornecedor-de-software", icon="package", kicker="CADEIA DE FORNECEDORES",
  titulo="Quando o fornecedor de software <span>vira o alvo.</span>",
  sub="O sistema em que a sua empresa confia também pode ser caminho de ataque.",
  fatos=["A SAP, gigante alemã de sistemas de gestão, identificou <b>atividade suspeita</b> e suspendeu parte do desenvolvimento de software.",
         "Segundo a Der Spiegel, invasores teriam comprometido o ambiente onde a empresa desenvolve seus programas. A SAP diz não ter achado acesso a dados de clientes.",
         "E a Trellix aponta que os ataques à cadeia de fornecedores de software subiram de <b>9,1% para 11,9%</b> das campanhas."],
  fonte="NC News e Olhar Digital",
  riscos=["O sistema de gestão guarda finanças, estoque, compras e RH.",
          "Se o fornecedor é invadido, uma atualização pode chegar alterada.",
          "Programa de confiança raramente é vigiado depois de instalado."],
  passos=["Liste os sistemas e fornecedores críticos da empresa.",
          "Instale atualizações só de fontes oficiais e teste antes.",
          "Dê a cada sistema só o acesso de que ele precisa.",
          "Monitore o comportamento, inclusive dos programas confiáveis."],
  passos_curtos=["Liste sistemas e fornecedores críticos", "Atualize só por fonte oficial",
                 "Cada sistema só com o acesso necessário", "Vigie até os programas confiáveis"],
  story_t="O fornecedor <span>também é alvo</span>",
  story_p="Um sistema de confiança pode virar caminho de ataque.",
  story_li=["Liste os fornecedores críticos", "Atualize só por fonte oficial", "Vigie o comportamento"]),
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
