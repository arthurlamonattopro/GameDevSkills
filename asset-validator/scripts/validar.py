#!/usr/bin/env python3
"""Valida assets (somente leitura). validar.py PASTA --regras regras.json [--relatorio x.md]"""
import argparse, fnmatch, hashlib, json, re, sys
from collections import defaultdict
from pathlib import Path
from PIL import Image

IMAGENS = {"png", "jpg", "jpeg", "webp", "tga", "bmp", "gif"}

def sair(msg):
    print(msg, file=sys.stderr); sys.exit(2)

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("pasta"); p.add_argument("--regras", required=True); p.add_argument("--relatorio")
a = p.parse_args()
raiz = Path(a.pasta)
if not raiz.is_dir(): sair(f"Pasta não encontrada: {raiz}")
try:
    perfis = json.loads(Path(a.regras).read_text(encoding="utf-8"))["perfis"]
except Exception as e:
    sair(f"Regras inválidas: {e}")

erros, avisos = [], []
hashes, caixas, seqs = {}, {}, defaultdict(list)
n = 0
for f in sorted(x for x in raiz.rglob("*") if x.is_file()):
    rel = f.relative_to(raiz).as_posix()
    if any(s.startswith(".") for s in rel.split("/")): continue
    chave = rel.lower()
    if chave in caixas: erros.append((rel, f"nome difere só em maiúsculas de {caixas[chave]}"))
    caixas[chave] = rel
    ext = f.suffix.lower().lstrip(".")
    if ext == "json":
        try:
            dados = json.loads(f.read_text(encoding="utf-8-sig"))
        except Exception as e:
            erros.append((rel, f"JSON inválido: {e}")); continue
        quadros = dados.get("frames") if isinstance(dados, dict) else None
        if not isinstance(quadros, dict): continue
        try:
            img = f.parent / dados.get("meta", {}).get("image", f.stem + ".png")
            with Image.open(img) as im: W, H = im.size
            for nome, q in quadros.items():
                r = q["frame"]; w, h = r["w"], r["h"]
                if q.get("rotated"): w, h = h, w
                if r["x"] < 0 or r["y"] < 0 or r["x"] + w > W or r["y"] + h > H:
                    erros.append((rel, f"quadro {nome} fora da imagem {W}x{H}"))
        except Exception as e:
            erros.append((rel, f"atlas não pôde ser conferido: {e}"))
        continue
    if ext not in IMAGENS: continue
    r = next((x for x in perfis if fnmatch.fnmatchcase(rel, x.get("pasta", "*"))), None)
    if r is None:
        avisos.append((rel, "nenhum perfil casa: não validado")); continue
    n += 1
    if "formatos" in r and ext not in r["formatos"]: erros.append((rel, f"formato {ext} não permitido"))
    if "nome" in r and not re.fullmatch(r["nome"], f.stem): erros.append((rel, "nome fora do padrão"))
    if "max_kb" in r and f.stat().st_size > r["max_kb"] * 1024:
        erros.append((rel, f"{f.stat().st_size // 1024} KB, limite {r['max_kb']}"))
    try:
        with Image.open(f) as im:
            tem_alfa = "A" in im.getbands() or "transparency" in im.info
            rgba = im.convert("RGBA")
    except Exception as e:
        erros.append((rel, f"não abre: {e}")); continue
    w, h = rgba.size
    if "max" in r and max(w, h) > r["max"]: erros.append((rel, f"{w}x{h}, máximo {r['max']}"))
    m = r.get("multiplo")
    if m and (w % m or h % m): erros.append((rel, f"{w}x{h} não é múltiplo de {m}"))
    if r.get("potencia_de_2") and (w & (w - 1) or h & (h - 1)): erros.append((rel, f"{w}x{h} não é potência de 2"))
    alfa = rgba.getchannel("A"); caixa = alfa.getbbox()
    if not caixa: erros.append((rel, "totalmente transparente"))
    if r.get("alfa") and (not tem_alfa or alfa.getextrema()[0] == 255):
        erros.append((rel, "sem transparência"))
    g = r.get("margem", 0)
    if g and caixa and (caixa[0] < g or caixa[1] < g or w - caixa[2] < g or h - caixa[3] < g):
        avisos.append((rel, f"desenho a menos de {g}px da borda"))
    d = hashlib.sha256(f"{w}x{h}".encode() + rgba.tobytes()).hexdigest()
    if d in hashes: avisos.append((rel, f"pixels iguais aos de {hashes[d]}"))
    else: hashes[d] = rel
    s = re.fullmatch(r"(.+)_(\d+)", f.stem)
    if r.get("sequencia") and s:
        seqs[(f.parent.relative_to(raiz).as_posix(), s[1])].append((int(s[2]), (w, h)))

for (pasta, nome), q in seqs.items():
    rot = f"{pasta}/{nome}_*"
    nums = sorted(i for i, _ in q)
    faltam = sorted(set(range(nums[0], nums[-1] + 1)) - set(nums))
    if faltam: erros.append((rot, f"faltam frames {faltam}"))
    if len(nums) != len(set(nums)): erros.append((rot, "número de frame repetido"))
    tam = {t for _, t in q}
    if len(tam) > 1: erros.append((rot, f"frames com tamanhos diferentes: {sorted(tam)}"))

if n == 0 and not erros: sair("Nenhuma imagem validada: confira a pasta e os perfis.")
veredito = "REPROVADO" if erros else "APROVADO COM AVISOS" if avisos else "APROVADO"
linhas = [f"# Validação: {veredito}", f"{n} imagens, {len(erros)} erros, {len(avisos)} avisos"]
for titulo, lista in (("Erros", erros), ("Avisos", avisos)):
    if lista: linhas += [f"\n## {titulo}"] + [f"- `{x}`: {y}" for x, y in lista]
texto = "\n".join(linhas)
print(texto)
if a.relatorio: Path(a.relatorio).write_text(texto + "\n", encoding="utf-8")
sys.exit(1 if erros else 0)
