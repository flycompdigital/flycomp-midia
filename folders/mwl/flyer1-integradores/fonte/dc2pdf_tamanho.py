# Panfleto 10 x 14 cm a partir dos lados do Claude Design (feitos em A6, 397 x 559 px).
# Qualquer tamanho final: o lado A6 é ajustado por igual e centrado; a sobra e a sangria levam a cor de fundo do próprio lado.
# uso: dc2pdf_10x14.py saida.pdf sangria_mm mapa.json lado1.dc.html lado2.dc.html
import re, sys, os, json
from playwright.sync_api import sync_playwright
# Uso: python3 dc2pdf_tamanho.py saida.pdf LARGURA_MM ALTURA_MM SANGRIA_MM mapa.json frente.dc.html verso.dc.html
out, LW, LH, sang = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); mapa = json.load(open(sys.argv[5])); arqs = sys.argv[6:]
W, H = LW + 2 * sang, LH + 2 * sang  # mm
PX = 96 / 25.4; Z = min(LW / 105, LH / 148)  # o lado A6 (105 x 148) cresce ou diminui por igual até caber
pages, head = [], None
for a in arqs:
    s = open(a, encoding="utf-8").read()
    head = re.search(r"<helmet>(.*?)</helmet>", s, re.S).group(1)
    body = re.search(r"</helmet>(.*?)</x-dc>", s, re.S).group(1)
    for k, v in mapa.items(): body = body.replace("/_blob/" + k, "file://" + os.path.abspath(os.path.join(os.path.dirname(a), v)))
    pages.append(body)
css = f"@page{{size:{W}mm {H}mm;margin:0}}html,body{{margin:0}}.pg{{width:{W*PX:.2f}px;height:{H*PX:.2f}px;overflow:hidden;page-break-after:always;display:flex;align-items:center;justify-content:center}}.in{{width:397px;height:559px;zoom:{Z:.5f};flex:none}}"
html = '<!doctype html><html><head><meta charset="utf-8">' + head + "<style>" + css + "</style></head><body>" + "".join(f'<div class="pg"><div class="in">{p}</div></div>' for p in pages) + "</body></html>"
tmp = os.path.abspath(out) + ".html"; open(tmp, "w").write(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg = b.new_page()
    pg.goto("file://" + tmp); pg.wait_for_timeout(2500); pg.evaluate("document.fonts.ready")
    # fundo da página = fundo do próprio lado (a sangria não fica branca)
    pg.evaluate("""()=>{for(const g of document.querySelectorAll('.pg')){const f=g.querySelector('.in > *');const c=getComputedStyle(f).backgroundColor;g.style.background=(c&&c!=='rgba(0, 0, 0, 0)')?c:'#fff'}}""")
    pg.pdf(path=out, width=f"{W}mm", height=f"{H}mm", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
    b.close()
os.remove(tmp)
