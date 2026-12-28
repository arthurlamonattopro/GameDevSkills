#!/usr/bin/env python3
"""cenario.py compor SAIDA FUNDO [CAMADAS...]  |  cenario.py loop ENTRADA SAIDA"""
import sys
from PIL import Image, ImageChops

def compor(saida, caminhos):
    base = Image.open(caminhos[0]).convert("RGBA")
    for c in caminhos[1:]:
        im = Image.open(c).convert("RGBA")
        if im.size != base.size:
            sys.exit(f"Tamanho diferente do fundo: {c} {im.size} != {base.size}")
        if im.getchannel("A").getextrema()[0] == 255:
            sys.exit(f"Camada opaca, remova o fundo dela primeiro: {c}")
        base.alpha_composite(im)
    base.save(saida)

def loop(entrada, saida):
    im = Image.open(entrada).convert("RGBA")
    ImageChops.offset(im, im.width // 2, 0).save(saida)

a = sys.argv[1:]
if len(a) >= 3 and a[0] == "compor":
    compor(a[1], a[2:])
elif len(a) == 3 and a[0] == "loop":
    loop(a[1], a[2])
else:
    sys.exit(__doc__)
print("salvo")
