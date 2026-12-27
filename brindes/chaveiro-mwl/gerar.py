# Escudo resinado do chaveiro (MWL e ODL): hexágono com ponta para cima,
# 34 mm de ponta a ponta, cantos com raio 1,5 mm, sangria de 1 mm.
# Saída: PDF com a arte e a linha de corte em cor especial "CutContour", e PNG 1200 dpi.
import math
from PIL import Image, ImageDraw
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import CMYKColorSep, Color

def hexpts(R, cx, cy):
    return [(cx + R * math.cos(math.radians(90 + 60 * k)), cy + R * math.sin(math.radians(90 + 60 * k))) for k in range(6)]

def hex_path(c, R, cx, cy, r):
    pts = hexpts(R, cx, cy); p = c.beginPath(); t = r * math.tan(math.radians(30))
    def mv(a, b, s):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); return (a[0] + (b[0] - a[0]) * s / L, a[1] + (b[1] - a[1]) * s / L)
    for i in range(6):
        a, b, d = pts[i - 1], pts[i], pts[(i + 1) % 6]
        p1, p2 = mv(b, a, t), mv(b, d, t)
        (p.moveTo if i == 0 else p.lineTo)(*p1)
        p.curveTo(b[0] + (p1[0] - b[0]) * .45, b[1] + (p1[1] - b[1]) * .45, b[0] + (p2[0] - b[0]) * .45, b[1] + (p2[1] - b[1]) * .45, *p2)
    p.close(); return p

def trim(path):
    im = Image.open(path).convert('RGBA')
    return im.crop(im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())

CUT = CMYKColorSep(0, 1, 0, 0, spotName='CutContour', density=1)
S = 50 * mm; cx = cy = S / 2; R = 17 * mm; BLEED = R + 1.155 * mm  # 1 mm além do corte nas faces
LOTE = [('MWL', 'mwl-simbolo.png', 23.0, 1.0), ('ODL', 'odl-lince.png', 22.5, -0.6)]
FUNDO = {'MWL': (1, 1, 1), 'ODL': (0, 0, 0)}  # o lince vai sobre fundo preto  # altura da arte em mm, deslocamento vertical em mm

if __name__ == '__main__':
    for nome, arq, alt_mm, dy_mm in LOTE:
        im = trim(arq); im.save(f'_{nome}.png')
        w, h = im.size; dh = alt_mm * mm; dw = w * dh / h; ay = cy - dh / 2 - dy_mm * mm
        c = canvas.Canvas(f'chaveiro-{nome}-escudo-34mm.pdf', pagesize=(S, S))
        c.setTitle(f'Chaveiro {nome}: escudo resinado de 34 mm')
        c.setFillColor(Color(*FUNDO[nome])); c.drawPath(hex_path(c, BLEED, cx, cy, 1.5 * mm), fill=1, stroke=0)
        c.drawImage(f'_{nome}.png', cx - dw / 2, ay, dw, dh, mask='auto')
        c.setStrokeColor(CUT); c.setLineWidth(0.25); c.drawPath(hex_path(c, R, cx, cy, 1.5 * mm), fill=0, stroke=1)
        c.showPage(); c.save()
        dpi = 1200; px = lambda v: v / 72 * dpi; N = int(px(S))
        mask = Image.new('L', (N, N), 0); ImageDraw.Draw(mask).polygon([(px(x), N - px(y)) for x, y in hexpts(BLEED, cx, cy)], fill=255)
        out = Image.new('RGBA', (N, N), (0, 0, 0, 0)); out.paste(Image.new('RGBA', (N, N), tuple(int(v * 255) for v in FUNDO[nome]) + (255,)), (0, 0), mask)
        out.alpha_composite(im.resize((int(px(dw)), int(px(dh))), Image.LANCZOS), (int(px(cx - dw / 2)), int(N - px(ay + dh))))
        out.crop(mask.getbbox()).save(f'chaveiro-{nome}-escudo-34mm-1200dpi.png', dpi=(dpi, dpi))
        print(nome, f'arte {dw / mm:.1f} x {dh / mm:.1f} mm')
