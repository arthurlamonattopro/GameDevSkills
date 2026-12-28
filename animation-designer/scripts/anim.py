#!/usr/bin/env python3
"""anim.py checar PASTA  |  anim.py gif PASTA SAIDA [--ms N] [--ms-lista a,b,c] [--escala N] [--sem-loop]"""
import argparse, re, sys
from pathlib import Path
from PIL import Image

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("cmd", choices=["checar", "gif"]); p.add_argument("pasta"); p.add_argument("saida", nargs="?")
p.add_argument("--ms", type=int, default=100); p.add_argument("--ms-lista")
p.add_argument("--escala", type=int, default=1); p.add_argument("--sem-loop", action="store_true")
p.add_argument("--fundo", default="#404040")
a = p.parse_args()

chave = lambda f: [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", f.name)]
fs = sorted(Path(a.pasta).glob("*.png"), key=chave)
if not fs:
    sys.exit("Nenhum PNG na pasta.")
ims = [Image.open(f).convert("RGBA") for f in fs]

if a.cmd == "checar":
    if len({i.size for i in ims}) > 1:
        print("PROBLEMA: telas de tamanhos diferentes")
    bases, centros = [], []
    for f, im in zip(fs, ims):
        c = im.getchannel("A").getbbox()
        if not c:
            print(f"{f.name}: VAZIO"); continue
        if c == (0, 0, *im.size):
            print(f"{f.name}: ocupa a tela toda (sem transparência ou encostando nas bordas)")
        bases.append(c[3]); centros.append((c[0] + c[2]) / 2)
        print(f"{f.name}: tela={im.size} base={c[3]} centro_x={centros[-1]:.1f} tamanho={c[2]-c[0]}x{c[3]-c[1]}")
    if bases:
        print(f"Variação da base: {max(bases)-min(bases)} px; do centro: {max(centros)-min(centros):.1f} px")
else:
    if not a.saida:
        sys.exit("Informe o GIF de saída.")
    ms = [int(x) for x in a.ms_lista.split(",")] if a.ms_lista else [a.ms] * len(ims)
    if len(ms) != len(ims) or min(ms) < 20:
        sys.exit(f"Informe {len(ims)} durações de pelo menos 20 ms.")
    W, H = max(i.width for i in ims), max(i.height for i in ims)
    quadros = []
    for im in ims:
        q = Image.new("RGBA", (W, H), a.fundo)
        q.alpha_composite(im, ((W - im.width) // 2, H - im.height))
        quadros.append(q.convert("RGB").resize((W * a.escala, H * a.escala), Image.NEAREST))
    extra = {} if a.sem_loop else {"loop": 0}
    quadros[0].save(a.saida, save_all=True, append_images=quadros[1:], duration=ms, **extra)
    print(f"{a.saida}: {len(ims)} frames, {sum(ms)} ms (GIF arredonda para 10 ms)")
