import re,sys,os
from playwright.sync_api import sync_playwright
# uso: dc2pdf.py saida.pdf mapa.json arq1.dc.html arq2.dc.html ...   (mapa: blob_id -> arquivo local)
import json
out=sys.argv[1]; mapa=json.load(open(sys.argv[2])); arqs=sys.argv[3:]
pages=[]
head=None
for a in arqs:
    s=open(a,encoding='utf-8').read()
    hel=re.search(r'<helmet>(.*?)</helmet>',s,re.S).group(1)
    body=re.search(r'</helmet>(.*?)</x-dc>',s,re.S).group(1)
    for k,v in mapa.items(): body=body.replace('/_blob/'+k,'file://'+os.path.abspath(v))
    head=hel; pages.append(body)
html='<!doctype html><html><head><meta charset="utf-8">'+head+'<style>@page{size:105mm 148mm;margin:0}html,body{margin:0}.pg{width:397px;height:559px;overflow:hidden;page-break-after:always;zoom:1}</style></head><body>'+''.join('<div class="pg">'+p+'</div>' for p in pages)+'</body></html>'
tmp=os.path.abspath(out)+'.html'; open(tmp,'w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=b.new_page()
    pg.goto('file://'+tmp); pg.wait_for_timeout(2500); pg.evaluate('document.fonts.ready')
    pg.pdf(path=out,width='105mm',height='148mm',print_background=True,margin={'top':'0','bottom':'0','left':'0','right':'0'})
    b.close()
os.remove(tmp)
