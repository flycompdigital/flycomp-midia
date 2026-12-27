# Gera em PDF vetorial, no tamanho real e com sangria, a placa do Box (250 x 166,7 mm)
# e o adesivo do Eye (35 x 11,9 mm), a partir dos desenhos do canvas "Olho de Lince".
import os
from playwright.sync_api import sync_playwright

D = os.path.dirname(os.path.abspath(__file__))
f = lambda n: 'file://' + os.path.join(D, n)
PX = 96 / 25.4

PLACA = f'''
<div style="width: 945px; height: 630px; box-sizing: border-box; background: #0e1216; font-family: Inter, sans-serif; color: #ffffff; position: relative; overflow: hidden; display: flex; flex-direction: column">
<div style="height: 15px; background: #f2c230"></div>
<div style="flex: 1; display: flex; gap: 40px; padding: 36.7px 53.3px 23.3px 46.7px; align-items: center">
<img src="{f('lince-completo.svg')}" alt="" style="width: 292px; height: 476px; object-fit: contain; flex: none">
<div style="flex: 1; display: flex; flex-direction: column; gap: 18.3px; min-width: 0">
<div style="font-size: 18.3px; font-weight: 700; letter-spacing: 3.3px; color: #8ee4e9">ESTE LOCAL TEM</div>
<div style="font-size: 34px; font-weight: 900; letter-spacing: 6px; color: #ffffff; line-height: 1; margin-top: 4px">TOTEM</div>
<h1 style="margin: 0; font-size: 73.3px; font-weight: 900; line-height: 0.95; letter-spacing: -0.8px">OLHO DE<br><span style="color: #f2c230">LINCE</span></h1>
<div style="font-size: 21.7px; font-weight: 500; line-height: 1.35; color: #d6dbe0">Câmeras com gravação, sirene e giroflex acionados pelo app.</div>
<div style="display: flex; gap: 18.3px; align-items: center; margin-top: 5px">
<div style="background: #ffffff; padding: 8.3px; border-radius: 8.3px; flex: none"><img src="{f('qr-olhodelince.svg')}" alt="" style="width: 106.7px; height: 106.7px; display: block"></div>
<div style="display: flex; flex-direction: column; gap: 5px">
<div style="font-size: 18.3px; font-weight: 700; line-height: 1.25">Aconteceu algo aqui?<br>Quer um na sua rua?</div>
<div style="font-size: 21.7px; font-weight: 900; color: #8ee4e9">olhodelince.com.br</div>
</div></div></div></div>
<div style="display: flex; align-items: center; justify-content: space-between; gap: 20px; padding: 0 46.7px; height: 76.7px; background: #000000; border-top: 1.7px solid #3a1416">
<div style="display: flex; align-items: center; gap: 13.3px">
<img src="{f('flyseg.png')}" alt="" style="height: 46.7px; width: 66.7px; object-fit: contain">
<div style="font-size: 13.3px; font-weight: 500; line-height: 1.35; color: #b8c0c8">FlySeg Vision, uma empresa do Ecossistema FlyGroup<br>WhatsApp (11) 4283-7330</div>
</div>
<div style="display: flex; align-items: center; gap: 11.7px">
<div style="font-size: 15px; font-weight: 500; color: #d6dbe0">Em emergência:</div>
<div style="font-size: 28.3px; font-weight: 900; color: #ff5a5f; letter-spacing: 0.8px">LIGUE 190</div>
</div></div></div>'''

EYE = f'''
<div style="width: 132px; height: 45px; box-sizing: border-box; border-radius: 8px; background: #0e1216; border: 1.5px solid #f2c230; display: flex; align-items: center; justify-content: center; gap: 5px; padding: 0 6px; font-family: Inter, sans-serif; overflow: hidden">
<img src="{f('lince-eye.svg')}" alt="" style="width: 28px; height: 37px; object-fit: contain; flex: none">
<div style="display: flex; flex-direction: column; gap: 1.5px">
<div style="font-size: 6.5px; font-weight: 800; letter-spacing: 1.6px; color: #8ee4e9; line-height: 1">TOTEM</div>
<div style="font-size: 10.5px; font-weight: 900; letter-spacing: 0.6px; color: #ffffff; line-height: 1; white-space: nowrap">OLHO DE <span style="color: #f2c230">LINCE</span></div>
<div style="font-size: 7px; font-weight: 700; color: #8ee4e9; line-height: 1">olhodelince.com.br</div>
</div></div>'''

FAIXAS = {}
def faixas(s, w, h):
    return ''.join(f'<div style="position:absolute;left:0;right:0;{lado}:0;height:{s + alt}px;background:{cor}"></div>' for lado, alt, cor in FAIXAS.get((w, h), []))

def gerar(html, w, h, sang, fundo, saida):
    W, H = w / PX + 2 * sang, h / PX + 2 * sang
    s = sang * PX
    pg_html = f'''<!doctype html><html><head><meta charset="utf-8"><style>@page{{size:{W}mm {H}mm;margin:0}}html,body{{margin:0}}
    .pg{{width:{W*PX}px;height:{H*PX}px;background:{fundo};position:relative;overflow:hidden}}.in{{position:absolute;left:{s}px;top:{s}px}}</style></head>
    <body><div class="pg">{faixas(s, w, h)}<div class="in">{html}</div></div></body></html>'''
    tmp = saida + '.html'; open(tmp, 'w').write(pg_html)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page()
        pg.goto('file://' + tmp); pg.wait_for_timeout(1500); pg.evaluate('document.fonts.ready')
        pg.pdf(path=saida, width=f'{W}mm', height=f'{H}mm', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
        b.close()
    os.remove(tmp)
    return W, H

if __name__ == '__main__':
    # placa: sangria de 2 mm; em cima o amarelo da faixa, embaixo o preto do rodapé
    FAIXAS[(945, 630)] = [('top', 15, '#f2c230'), ('bottom', 76.7, '#000000')]
    print(gerar(PLACA, 945, 630, 2, '#0e1216', os.path.join(D, 'placa-box.pdf')))
    # adesivo do Eye: sangria de 1 mm em amarelo, a cor da borda
    print(gerar(EYE, 132, 45, 1, '#f2c230', os.path.join(D, 'adesivo-eye.pdf')))
