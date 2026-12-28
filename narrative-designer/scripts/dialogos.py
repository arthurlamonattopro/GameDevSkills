#!/usr/bin/env python3
"""Acha destinos inexistentes e nós inalcançáveis em dialogos.json."""
import json, sys

d = json.load(open(sys.argv[1], encoding="utf-8"))
nos = d["nos"]
erros, vistos, fila = [], set(), [d["inicio"]]
if d["inicio"] not in nos:
    erros.append(f"início inexistente: {d['inicio']}")
for i, n in nos.items():
    for e in n.get("escolhas", []):
        if e["vai"] is not None and e["vai"] not in nos:
            erros.append(f"{i}: destino inexistente {e['vai']}")
while fila:
    i = fila.pop()
    if i in vistos or i not in nos:
        continue
    vistos.add(i)
    fila += [e["vai"] for e in nos[i].get("escolhas", []) if e["vai"]]
erros += [f"nó inalcançável: {i}" for i in nos if i not in vistos]
print("\n".join(erros) if erros else f"OK: {len(nos)} nós")
sys.exit(1 if erros else 0)
