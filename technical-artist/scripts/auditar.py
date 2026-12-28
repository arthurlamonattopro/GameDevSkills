#!/usr/bin/env python3
"""Audita texturas (somente leitura). auditar.py PASTA [--max N]"""
import argparse, hashlib
from pathlib import Path
from PIL import Image

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("pasta"); p.add_argument("--max", type=int, default=2048)
a = p.parse_args()
vistos, total, n = {}, 0, 0
for f in sorted(Path(a.pasta).rglob("*")):
    if f.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp", ".tga", ".bmp"}:
        continue
    try:
        im = Image.open(f).convert("RGBA")
    except Exception as e:
        print(f"{f}: ERRO ao abrir ({e})"); continue
    w, h = im.size; mem = w * h * 4; total += mem; n += 1
    avisos = []
    if max(w, h) > a.max: avisos.append(f"maior que {a.max}")
    if w & (w-1) or h & (h-1): avisos.append("não é potência de 2")
    alfa = im.getchannel("A"); caixa = alfa.getbbox()
    if not caixa: avisos.append("totalmente transparente")
    else:
        vazio = 1 - (caixa[2]-caixa[0]) * (caixa[3]-caixa[1]) / (w*h)
        if vazio > 0.3: avisos.append(f"{vazio:.0%} de borda vazia")
    d = hashlib.sha256(f"{im.size}".encode() + im.tobytes()).hexdigest()
    if d in vistos: avisos.append(f"duplicata de {vistos[d]}")
    else: vistos[d] = f
    print(f"{f}: {w}x{h} {mem/1048576:.2f} MB" + (" | " + ", ".join(avisos) if avisos else ""))
print(f"Total: {n} texturas, {total/1048576:.2f} MB (RGBA8, sem mipmaps)")
