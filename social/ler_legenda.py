"""Imprime o texto exato de uma seção do legenda.md de um post FlyComp.
Uso: python3 social/ler_legenda.py <pasta-do-post> <Instagram|Facebook|LinkedIn>"""
import sys, pathlib, re
pasta, rede = sys.argv[1], sys.argv[2]
txt = (pathlib.Path(__file__).parent / pasta / "legenda.md").read_text(encoding="utf-8")
secs = re.split(r"^## ", txt, flags=re.M)
for s in secs[1:]:
    titulo, _, corpo = s.partition("\n")
    if titulo.strip().lower().startswith(rede.lower()):
        print(corpo.strip()); break
else:
    sys.exit(f"seção {rede} não encontrada")
