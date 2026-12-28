#!/usr/bin/env python3
"""Ferramentas de limpeza de assets 2D. Uso: assets.py COMANDO ENTRADA [SAIDA] [opções]"""
import argparse, json, re, shutil, sys, unicodedata
from collections import deque
from pathlib import Path
from PIL import Image, ImageChops, ImageColor, ImageDraw, ImageOps

EXT = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tga"}

def natural(p):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.name)]

def listar(d):
    d = Path(d)
    fs = [d] if d.is_file() else sorted((f for f in d.iterdir() if f.suffix.lower() in EXT), key=natural)
    if not fs:
        sys.exit(f"Nenhuma imagem em {d}")
    return fs

def abrir(f):
    return ImageOps.exif_transpose(Image.open(f)).convert("RGBA")

def destino(a):
    d, o = Path(a.saida), Path(a.entrada)
    if d.resolve() == (o if o.is_dir() else o.parent).resolve():
        sys.exit("A saída precisa ser uma pasta diferente da entrada.")
    d.mkdir(parents=True, exist_ok=True)
    return d

def lote(a, fn):
    fs, d, feitos = listar(a.entrada), destino(a), set()
    for f in fs:
        nome = f.stem + ".png"
        if nome.lower() in feitos:
            sys.exit(f"Duas entradas gerariam {nome}; renomeie antes.")
        feitos.add(nome.lower())
        fn(abrir(f)).save(d / nome)
    print(f"{len(fs)} arquivo(s) em {d}")

def vizinhos(x, y, w, h):
    for nx, ny in ((x+1, y), (x-1, y), (x, y+1), (x, y-1)):
        if 0 <= nx < w and 0 <= ny < h:
            yield nx, ny

def inspecionar(a):
    for f in listar(a.entrada):
        im = abrir(f); h = im.getchannel("A").histogram(); n = im.width * im.height
        print(f"{f.name}: {im.width}x{im.height} transparente={h[0]/n:.0%} semi={sum(h[1:255])/n:.1%} "
              f"caixa={im.getchannel('A').getbbox()} canto={im.getpixel((0, 0))}")

def fundo(a):
    if a.ia:
        try:
            from rembg import remove, new_session
        except ImportError:
            sys.exit("rembg não instalado: pip install 'rembg[cpu]'")
        s = new_session()
        return lote(a, lambda im: remove(im, session=s).convert("RGBA"))
    def um(im):
        w, h = im.size; px = im.load()
        cantos = [px[0, 0], px[w-1, 0], px[0, h-1], px[w-1, h-1]]
        cor = ImageColor.getrgb(a.cor)[:3] if a.cor else max(cantos, key=cantos.count)[:3]
        igual = lambda p: p[3] == 0 or max(abs(p[i] - cor[i]) for i in range(3)) <= a.tolerancia
        if a.buracos:
            alvo = [(x, y) for y in range(h) for x in range(w) if igual(px[x, y])]
        else:
            borda = [(x, y) for x in range(w) for y in (0, h-1)] + [(x, y) for y in range(h) for x in (0, w-1)]
            fila = deque(p for p in set(borda) if igual(px[p])); vistos = set(fila)
            while fila:
                for p in vizinhos(*fila.popleft(), w, h):
                    if p not in vistos and igual(px[p]):
                        vistos.add(p); fila.append(p)
            alvo = vistos
        for p in alvo:
            px[p] = (0, 0, 0, 0)
        return im
    lote(a, um)

def artefatos(a):
    def um(im):
        w, h = im.size; al = im.getchannel("A").load(); px = im.load(); vistos = set()
        for y in range(h):
            for x in range(w):
                if al[x, y] == 0 or (x, y) in vistos:
                    continue
                ilha, fila = [], deque([(x, y)]); vistos.add((x, y))
                while fila:
                    cx, cy = fila.popleft(); ilha.append((cx, cy))
                    for dx in (-1, 0, 1):
                        for dy in (-1, 0, 1):
                            p = (cx+dx, cy+dy)
                            if 0 <= p[0] < w and 0 <= p[1] < h and p not in vistos and al[p]:
                                vistos.add(p); fila.append(p)
                if len(ilha) < a.min_area:
                    for p in ilha:
                        px[p] = (0, 0, 0, 0)
        return im
    lote(a, um)

def transparencia(a):
    def um(im):
        w, h = im.size; px = im.load()
        bg = ImageColor.getrgb(a.descontaminar)[:3] if a.descontaminar else None
        for y in range(h):
            for x in range(w):
                r, g, b, al = px[x, y]
                if al <= a.corte: al = 0
                elif al >= a.solido: al = 255
                elif bg:
                    k = al / 255
                    r, g, b = (max(0, min(255, round((c - bg[i]*(1-k)) / k))) for i, c in enumerate((r, g, b)))
                if a.binario: al = 255 if al >= 128 else 0
                px[x, y] = (r, g, b, al) if al else (0, 0, 0, 0)
        # sangria: copia a cor vizinha para pixels transparentes (evita halo com filtro na engine)
        cheios = {(x, y) for y in range(h) for x in range(w) if px[x, y][3]}
        frente = cheios
        for _ in range(a.sangria):
            nova = {}
            for p in frente:
                for q in vizinhos(*p, w, h):
                    if q not in cheios and q not in nova:
                        nova[q] = px[p][:3]
            for q, c in nova.items():
                px[q] = (*c, 0)
            cheios |= set(nova); frente = set(nova)
        return im
    lote(a, um)

def uniao(caixas):
    c = [x for x in caixas if x]
    return (min(b[0] for b in c), min(b[1] for b in c), max(b[2] for b in c), max(b[3] for b in c)) if c else None

def pot(n):
    return 1 << (n - 1).bit_length()

def dimensoes(a):
    comum = None
    if a.comum:
        ims = [abrir(f) for f in listar(a.entrada)]
        if len({i.size for i in ims}) > 1:
            sys.exit("--comum exige frames do mesmo tamanho de origem.")
        comum = uniao(i.getchannel("A").getbbox() for i in ims)
    filtro = Image.NEAREST if a.pixel else Image.LANCZOS
    def redim(im, tam):
        # RGBa (pré-multiplicado) evita franja escura na borda
        return im.resize(tam, filtro) if a.pixel else im.convert("RGBa").resize(tam, filtro).convert("RGBA")
    def um(im):
        if comum: im = im.crop(comum)
        elif a.aparar and im.getchannel("A").getbbox(): im = im.crop(im.getchannel("A").getbbox())
        if a.escala:
            im = redim(im, (max(1, round(im.width*a.escala)), max(1, round(im.height*a.escala))))
        m = a.margem
        if a.tamanho:
            W, H = map(int, a.tamanho.lower().split("x"))
            if W <= 2*m or H <= 2*m: sys.exit("Margem grande demais para o tamanho.")
            k = min((W-2*m) / im.width, (H-2*m) / im.height)
            if a.pixel and k >= 1: k = int(k)
            im = redim(im, (max(1, round(im.width*k)), max(1, round(im.height*k))))
        else:
            W, H = im.width + 2*m, im.height + 2*m
        if a.pot: W, H = pot(W), pot(H)
        tela = Image.new("RGBA", (W, H))
        tela.paste(im, ((W - im.width)//2, H - m - im.height if a.ancora == "base" else (H - im.height)//2))
        return tela
    lote(a, um)

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"([a-z])([A-Z])", r"\1_\2", s)
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_") or "asset"

def nomes(a):
    mapa, usados = [], set()
    for f in listar(a.entrada):
        base = slug(f.stem)
        if a.prefixo and not base.startswith(slug(a.prefixo) + "_"):
            base = f"{slug(a.prefixo)}_{base}"
        base = re.sub(r"(\d+)$", lambda m: f"{int(m.group()):02d}", base)
        novo, i = base + f.suffix.lower(), 2
        while novo in usados:
            novo, i = f"{base}_v{i}{f.suffix.lower()}", i + 1
        usados.add(novo); mapa.append((f, novo)); print(f"{f.name} -> {novo}")
    if a.aplicar:
        d = destino(a)
        for f, novo in mapa:
            shutil.copy2(f, d / novo)
        (d / "renomeacao.json").write_text(json.dumps({f.name: n for f, n in mapa}, indent=2, ensure_ascii=False), encoding="utf-8")
    else:
        print("(simulação; use --aplicar)")

def frame(x, y, w, h, sw, sh, ox=0, oy=0):
    return {"frame": {"x": x, "y": y, "w": w, "h": h}, "rotated": False, "trimmed": (w, h) != (sw, sh),
            "spriteSourceSize": {"x": ox, "y": oy, "w": w, "h": h}, "sourceSize": {"w": sw, "h": sh}}

def gravar(img, frames, caminho):
    caminho.parent.mkdir(parents=True, exist_ok=True)
    img.save(caminho)
    meta = {"image": caminho.name, "size": {"w": img.width, "h": img.height}, "scale": "1"}
    caminho.with_suffix(".json").write_text(json.dumps({"frames": frames, "meta": meta}, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"{caminho} {img.width}x{img.height}, {len(frames)} frames")

def spritesheet(a):
    fs = listar(a.entrada); ims = [abrir(f) for f in fs]; m = a.margem
    w, h = max(i.width for i in ims), max(i.height for i in ims)
    if len({i.size for i in ims}) > 1:
        print("AVISO: tamanhos diferentes; frames ancorados na base.")
    cols = a.colunas or int(len(ims) ** 0.5 + 0.999); rows = -(-len(ims) // cols)
    folha = Image.new("RGBA", (cols*(w+m)+m, rows*(h+m)+m)); frames = {}
    for i, (f, im) in enumerate(zip(fs, ims)):
        x, y = m + (i % cols)*(w+m), m + (i // cols)*(h+m)
        cel = Image.new("RGBA", (w, h)); cel.paste(im, ((w-im.width)//2, h-im.height))
        folha.paste(cel, (x, y)); frames[f.name] = frame(x, y, w, h, w, h)
    print(f"célula {w}x{h}, margem {m}, espaçamento {m}, {cols} colunas")
    gravar(folha, frames, Path(a.saida))

def atlas(a):
    m = a.margem; itens = []
    for f in listar(a.entrada):
        im = abrir(f); sw, sh = im.size; box = (0, 0, sw, sh)
        if a.aparar: box = im.getchannel("A").getbbox() or (0, 0, 1, 1)
        im = im.crop(box)
        if im.width + 2*m > a.max or im.height + 2*m > a.max: sys.exit(f"{f.name} não cabe em {a.max}px")
        itens.append((f.name, im, sw, sh, box[0], box[1]))
    itens.sort(key=lambda t: (-t[1].height, -t[1].width))
    paginas, pag, x, y, linha = [], [], m, m, 0
    for it in itens:
        im = it[1]
        if x + im.width + m > a.max: x, y, linha = m, y + linha + m, 0
        if y + im.height + m > a.max: paginas.append(pag); pag, x, y, linha = [], m, m, 0
        pag.append((it, x, y)); x += im.width + m; linha = max(linha, im.height)
    paginas.append(pag)
    saida = Path(a.saida)
    for n, pag in enumerate(paginas):
        W = pot(max(x + it[1].width + m for it, x, y in pag)); H = pot(max(y + it[1].height + m for it, x, y in pag))
        folha = Image.new("RGBA", (min(W, a.max), min(H, a.max))); frames = {}
        for (nome, im, sw, sh, ox, oy), x, y in pag:
            folha.paste(im, (x, y)); frames[nome] = frame(x, y, im.width, im.height, sw, sh, ox, oy)
        gravar(folha, frames, saida if len(paginas) == 1 else saida.with_name(f"{saida.stem}_{n}{saida.suffix}"))

def preview(a):
    fs = listar(a.entrada); c = 160; cols = min(8, len(fs))
    folha = Image.new("RGB", (cols*c*2, -(-len(fs)//cols)*c))
    for i, f in enumerate(fs):
        im = abrir(f); im.thumbnail((c-8, c-8))
        x, y = (i % cols)*c*2, (i // cols)*c
        for k, cor in enumerate(("#202020", "#ff00ff")):
            q = Image.new("RGBA", (c, c), cor); q.alpha_composite(im, ((c-im.width)//2, (c-im.height)//2))
            folha.paste(q, (x + k*c, y))
    folha.save(a.saida); print(a.saida)

p = argparse.ArgumentParser(description=__doc__)
sub = p.add_subparsers(dest="cmd", required=True)
def cmd(fn, saida=True):
    s = sub.add_parser(fn.__name__); s.add_argument("entrada")
    if saida: s.add_argument("saida")
    s.set_defaults(fn=fn); return s
cmd(inspecionar, False)
s = cmd(fundo); s.add_argument("--tolerancia", type=int, default=24); s.add_argument("--cor")
s.add_argument("--buracos", action="store_true"); s.add_argument("--ia", action="store_true")
cmd(artefatos).add_argument("--min-area", type=int, default=16)
s = cmd(transparencia); s.add_argument("--corte", type=int, default=8); s.add_argument("--solido", type=int, default=248)
s.add_argument("--descontaminar"); s.add_argument("--sangria", type=int, default=2); s.add_argument("--binario", action="store_true")
s = cmd(dimensoes)
for f in ("--aparar", "--comum", "--pot", "--pixel"): s.add_argument(f, action="store_true")
s.add_argument("--escala", type=float); s.add_argument("--tamanho"); s.add_argument("--margem", type=int, default=0)
s.add_argument("--ancora", choices=["centro", "base"], default="centro")
s = cmd(nomes); s.add_argument("--prefixo"); s.add_argument("--aplicar", action="store_true")
s = cmd(spritesheet); s.add_argument("--colunas", type=int); s.add_argument("--margem", type=int, default=2)
s = cmd(atlas); s.add_argument("--max", type=int, default=2048); s.add_argument("--margem", type=int, default=2)
s.add_argument("--aparar", action="store_true")
cmd(preview)
a = p.parse_args(); a.fn(a)
