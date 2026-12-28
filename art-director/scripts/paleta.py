#!/usr/bin/env python3
"""Compara imagens com a paleta aprovada. paleta.py --paleta "#112233,#445566" IMG... [--tolerancia 15]"""
import argparse, re
from PIL import Image

def lab(rgb):
    def lin(c):
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = map(lin, rgb)
    def f(t): return t ** (1/3) if t > 0.008856 else 7.787 * t + 16/116
    x = f((0.4124*r + 0.3576*g + 0.1805*b) / 0.95047)
    y = f(0.2126*r + 0.7152*g + 0.0722*b)
    z = f((0.0193*r + 0.1192*g + 0.9505*b) / 1.08883)
    return 116*y - 16, 500*(x - y), 200*(y - z)

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("imagens", nargs="+"); p.add_argument("--paleta", required=True)
p.add_argument("--tolerancia", type=float, default=15)
a = p.parse_args()
cores = [c.strip().lstrip("#") for c in a.paleta.split(",") if c.strip()]
if not cores or not all(re.fullmatch(r"[0-9a-fA-F]{6}", c) for c in cores):
    p.error("paleta deve ser uma lista de cores #rrggbb")
ref = [lab(tuple(int(c[i:i+2], 16) for i in (0, 2, 4))) for c in cores]

for arq in a.imagens:
    im = Image.open(arq).convert("RGBA")
    im.thumbnail((256, 256), Image.NEAREST)
    d = im.tobytes()
    px = [tuple(d[i:i+3]) for i in range(0, len(d), 4) if d[i+3] >= 128]
    if not px:
        print(f"{arq}: sem pixels visíveis"); continue
    faixa = Image.new("RGB", (len(px), 1)); faixa.putdata(px)
    q = faixa.quantize(8)
    pal = q.getpalette()
    print(arq)
    fora = 0.0; lum = 0.0
    for qtd, i in sorted(q.getcolors(), reverse=True):
        rgb = tuple(pal[i*3:i*3+3]); c = lab(rgb); parte = qtd / len(px)
        dist = min(sum((u - v) ** 2 for u, v in zip(c, r)) ** 0.5 for r in ref)
        lum += c[0] * parte
        longe = dist > a.tolerancia
        fora += parte if longe else 0
        print(f"  #{'%02x%02x%02x' % rgb}  {parte:6.1%}  distância {dist:5.1f}{'  FORA' if longe else ''}")
    print(f"  fora da paleta: {fora:.1%} | luminosidade média (L*): {lum:.0f}")
