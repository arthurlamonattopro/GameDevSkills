#!/usr/bin/env python3
"""Checa um projeto LÖVE e, opcionalmente, gera o .love."""
import argparse, re, shutil, subprocess, sys, zipfile
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("pasta")
ap.add_argument("--love", help="arquivo .love a criar")
a = ap.parse_args()
raiz = Path(a.pasta).resolve()
erros = []
if not (raiz / "main.lua").is_file():
    erros.append("main.lua não está na raiz")
luac = shutil.which("luac5.1")
jit = shutil.which("luajit")
for f in raiz.rglob("*.lua"):
    if luac or jit:
        cmd = [luac, "-p", str(f)] if luac else [jit, "-bl", str(f)]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode:
            erros.append(r.stderr.strip())
    texto = re.sub(r"--\[\[.*?\]\]|--[^\n]*", "", f.read_text(encoding="utf-8", errors="replace"), flags=re.S)
    for m in re.findall(r"""\brequire\s*\(?\s*["']([\w./-]+)["']""", texto):
        if m == "love" or m.startswith("love.") or m in {"ffi", "bit", "utf8", "socket", "enet"}:
            continue
        base = m.replace(".", "/")
        if not any((raiz / c).is_file() for c in (base + ".lua", base + "/init.lua")):
            erros.append(f"{f.relative_to(raiz)}: require não encontrado: {m}")
if not (luac or jit):
    print("AVISO: sintaxe não conferida (sem luac5.1/luajit)")
if erros:
    print("\n".join(erros)); sys.exit(1)
print("OK")
if a.love:
    destino = Path(a.love).resolve()
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for f in raiz.rglob("*"):
            rel = f.relative_to(raiz)
            if f.is_file() and f != destino and f.suffix != ".love" and not any(p.startswith(".") for p in rel.parts):
                z.write(f, rel)
    print("criado", destino)
