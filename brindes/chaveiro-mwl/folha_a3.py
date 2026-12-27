# Folha A3 de teste (vinil): escudos do chaveiro MWL e ODL em 34 mm, a placa do Box
# (250 x 166,7 mm) e, no espaço que sobra, adesivos do Eye (35 x 11,9 mm).
# Todas as peças com sangria e linha de corte em cor especial CutContour.
import io, math, os
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A3
from reportlab.lib.colors import CMYKColorSep, Color
from pypdf import PdfReader, PdfWriter, Transformation
from PIL import Image
from gerar import hex_path, FUNDO

D = os.path.dirname(os.path.abspath(__file__))
CUT = CMYKColorSep(0, 1, 0, 0, spotName='CutContour', density=1)
ARTE = {'MWL': ('_MWL.png', 23.0 / 34, 1.0 / 34), 'ODL': ('_ODL.png', 22.5 / 34, -0.6 / 34)}
W, H = A3; M = 10 * mm; GAP = 4 * mm
PLACA = (250, 630 / 945 * 250, 2.0)   # largura, altura (mm), sangria
EYE = (132 / 96 * 25.4, 45 / 96 * 25.4, 1.0, 8 / 96 * 25.4)  # largura, altura, sangria, raio

base = io.BytesIO(); c = canvas.Canvas(base, pagesize=A3)
cortes = io.BytesIO(); k = canvas.Canvas(cortes, pagesize=A3)
k.setStrokeColor(CUT); k.setLineWidth(0.25)

def rotulo(txt, y):
    c.setFillColor(Color(0, 0, 0)); c.setFont('Helvetica', 7); c.drawString(M, y, txt)

def escudo(nome, cx, cy, alto=34):
    R = alto / 2 * mm; arq, fa, fd = ARTE[nome]
    w, h = Image.open(os.path.join(D, arq)).size; dh = alto * fa * mm; dw = w * dh / h
    c.setFillColor(Color(*FUNDO[nome])); c.drawPath(hex_path(c, R + 1.155 * mm, cx, cy, 1.5 * mm), fill=1, stroke=0)
    c.drawImage(os.path.join(D, arq), cx - dw / 2, cy - dh / 2 - alto * fd * mm, dw, dh, mask='auto')
    k.drawPath(hex_path(k, R, cx, cy, 1.5 * mm), fill=0, stroke=1)

c.setFillColor(Color(0, 0, 0)); c.setFont('Helvetica-Bold', 11)
c.drawString(M, H - M - 4, 'Teste de vinil (A3): chaveiros MWL e Olho de Lince, placa do Box e adesivos do Eye')
c.setFont('Helvetica', 8)
c.drawString(M, H - M - 15, 'Recortar na linha magenta (CutContour). Medidas finais: escudo 34 mm de ponta a ponta; placa 250 × 166,7 mm; Eye 35 × 11,9 mm. Sangria já incluída.')
y = H - M - 26

larg = 34 * math.cos(math.radians(30)) * mm + 2 * mm
n = int((W - 2 * M + GAP) // (larg + GAP)); x0 = (W - (n * larg + (n - 1) * GAP)) / 2
for nome, titulo in [('MWL', 'Chaveiro MWL · escudo 34 mm'), ('ODL', 'Chaveiro Olho de Lince · escudo 34 mm')]:
    rotulo(titulo, y - 2); y -= 5 * mm
    for _ in range(2):
        cy = y - 18 * mm
        for i in range(n): escudo(nome, x0 + larg / 2 + i * (larg + GAP), cy)
        y = cy - 18 * mm - 2.5 * mm
    y -= 1.5 * mm

pw, ph, ps = PLACA
rotulo('Placa do Box · 250 × 166,7 mm', y - 2); y -= 5 * mm
px = (W - (pw + 2 * ps) * mm) / 2; py = y - (ph + 2 * ps) * mm
pos_placa = (px, py)
k.rect(px + ps * mm, py + ps * mm, pw * mm, ph * mm, fill=0, stroke=1)
y = py - 3 * mm

ew, eh, es, er = EYE
rotulo('Adesivo do Eye · 35 × 11,9 mm', y - 2); y -= 5 * mm
cw, ch = (ew + 2 * es) * mm, (eh + 2 * es) * mm; eg = 3 * mm
ne = int((W - 2 * M + eg) // (cw + eg)); ex0 = (W - (ne * cw + (ne - 1) * eg)) / 2
pos_eye = []
while y - ch >= M:
    for i in range(ne):
        x = ex0 + i * (cw + eg); pos_eye.append((x, y - ch))
        k.roundRect(x + es * mm, y - ch + es * mm, ew * mm, eh * mm, er * mm, fill=0, stroke=1)
    y -= ch + eg
print('escudos por fileira:', n, '· adesivos do Eye:', len(pos_eye))
c.showPage(); c.save(); k.showPage(); k.save()

out = PdfWriter(); pg = PdfReader(io.BytesIO(base.getvalue())).pages[0]
placa = PdfReader(os.path.join(D, 'odl', 'placa-box.pdf')).pages[0]
eye = PdfReader(os.path.join(D, 'odl', 'adesivo-eye.pdf')).pages[0]
pg.merge_transformed_page(placa, Transformation().translate(*pos_placa))
for p in pos_eye: pg.merge_transformed_page(eye, Transformation().translate(*p))
pg.merge_page(PdfReader(io.BytesIO(cortes.getvalue())).pages[0])
out.add_page(pg); out.add_metadata({'/Title': 'Teste de vinil A3: chaveiros, placa do Box e adesivos do Eye'})
out.write(os.path.join(D, 'chaveiros-teste-A3.pdf'))
