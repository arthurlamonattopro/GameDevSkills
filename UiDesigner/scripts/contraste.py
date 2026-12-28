#!/usr/bin/env python3
"""Uso: contraste.py "#texto:#fundo" [...]  -> razão de contraste WCAG."""
import re, sys

def lum(cor):
    h = cor.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise SystemExit(f"Cor inválida (use hex opaco): {cor}")
    c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

if len(sys.argv) < 2:
    raise SystemExit(__doc__)
for par in sys.argv[1:]:
    if par.count(":") != 1:
        raise SystemExit(f"Par inválido: {par}")
    a, b = par.split(":")
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    r = (hi + 0.05) / (lo + 0.05)
    nivel = "AA" if r >= 4.5 else "só texto grande/controles" if r >= 3 else "REPROVADO"
    print(f"{a} sobre {b}: {r:.2f}:1  {nivel}")
