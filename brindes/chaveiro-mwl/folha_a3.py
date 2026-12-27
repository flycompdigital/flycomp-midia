# Folha A3 de teste: adesivos de vinil do chaveiro MWL e ODL em 30, 34 e 38 mm,
# com sangria de 1 mm e linha de corte em cor especial CutContour.
import math
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A3
from reportlab.lib.colors import CMYKColorSep, Color
from PIL import Image
from gerar import hex_path, trim, FUNDO

CUT = CMYKColorSep(0, 1, 0, 0, spotName='CutContour', density=1)
ARTE = {'MWL': ('_MWL.png', 23.0 / 34, 1.0 / 34), 'ODL': ('_ODL.png', 22.5 / 34, -0.6 / 34)}  # altura da arte e deslocamento, proporcionais à altura do hexágono
W, H = A3
c = canvas.Canvas('/home/claude/chaveiros/chaveiros-teste-A3.pdf', pagesize=A3)
c.setTitle('Chaveiros MWL e ODL: folha A3 de teste de vinil')

def adesivo(nome, alto_mm, cx, cy):
    R = alto_mm / 2 * mm; arq, fa, fd = ARTE[nome]
    w, h = Image.open(arq).size; dh = alto_mm * fa * mm; dw = w * dh / h
    c.setFillColor(Color(*FUNDO[nome])); c.drawPath(hex_path(c, R + 1.155 * mm, cx, cy, 1.5 * mm * alto_mm / 34), fill=1, stroke=0)
    c.drawImage(arq, cx - dw / 2, cy - dh / 2 - alto_mm * fd * mm, dw, dh, mask='auto')
    c.setStrokeColor(CUT); c.setLineWidth(0.25); c.drawPath(hex_path(c, R, cx, cy, 1.5 * mm * alto_mm / 34), fill=0, stroke=1)

M = 12 * mm; GAP = 4 * mm
c.setFillColor(Color(0, 0, 0)); c.setFont('Helvetica-Bold', 11)
c.drawString(M, H - M, 'Chaveiros MWL e Olho de Lince: teste de vinil (A3)')
c.setFont('Helvetica', 8)
c.drawString(M, H - M - 12, 'Vinil impresso e recortado na linha magenta (CutContour). Hexágono com ponta para cima; a medida é de ponta a ponta. Sangria de 1 mm.')
c.drawString(M, H - M - 23, 'O tamanho do chaveiro é o de 34 mm. As fileiras de 30 e 38 mm são só para comparar.')
y = H - M - 40
linhas = [('MWL', 34, 2), ('ODL', 34, 2), ('MWL', 30, 1), ('ODL', 30, 1), ('MWL', 38, 1), ('ODL', 38, 1)]
for nome, alto, rep in linhas:
    for _ in range(rep):
        larg = alto * math.cos(math.radians(30)) * mm + 2 * mm  # largura entre lados + sangria
        n = int((W - 2 * M + GAP) // (larg + GAP))
        x0 = (W - (n * larg + (n - 1) * GAP)) / 2
        c.setFillColor(Color(0, 0, 0)); c.setFont('Helvetica', 7)
        c.drawString(M, y - 2, f'{"Olho de Lince" if nome == "ODL" else "MWL"} · {alto} mm')
        cy = y - 6 * mm - (alto / 2 + 1) * mm
        for i in range(n):
            adesivo(nome, alto, x0 + larg / 2 + i * (larg + GAP), cy)
        y = cy - (alto / 2 + 1) * mm - 4 * mm
print('sobra embaixo (mm):', round((y - M) / mm, 1))
c.showPage(); c.save()
