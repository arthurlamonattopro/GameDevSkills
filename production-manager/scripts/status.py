#!/usr/bin/env python3
"""Valida tarefas.json e mostra progresso, bloqueios e próximas tarefas."""
import json, sys

STATUS = {"afazer", "fazendo", "revisao", "feito"}
PESO = {"game-programmer": 0, "level-designer": 1}

def main(caminho):
    dados = json.load(open(caminho, encoding="utf-8"))
    lista = dados["tarefas"]
    t = {x["id"]: x for x in lista}
    erros = []
    if len(t) != len(lista):
        erros.append("há ids repetidos")
    for i, x in t.items():
        if x.get("status") not in STATUS:
            erros.append(f"{i}: status inválido")
        if not x.get("pronto_quando"):
            erros.append(f"{i}: sem critério de pronto")
        erros += [f"{i}: depende de {d}, que não existe" for d in x.get("depende", []) if d not in t]
    visto = {}
    def ciclo(i):
        if visto.get(i) == 1: return True
        if visto.get(i) == 2 or i not in t: return False
        visto[i] = 1
        r = any(ciclo(d) for d in t[i].get("depende", []))
        visto[i] = 2
        return r
    if any(ciclo(i) for i in t):
        erros.append("dependência circular")
    if erros:
        print("ERROS:\n- " + "\n- ".join(erros)); return 1
    feitas = sum(x["status"] == "feito" for x in lista)
    print(f"Marco: {dados.get('marco', '?')} | {feitas}/{len(lista)} feitas")
    abertas = [x for x in lista if x["status"] != "feito"]
    livres, presas = [], []
    for x in abertas:
        falta = [d for d in x.get("depende", []) if t[d]["status"] != "feito"]
        (presas if falta else livres).append((x, falta))
    livres.sort(key=lambda p: (p[0].get("prioridade", "P2"), PESO.get(p[0].get("skill"), 2)))
    print("\nPodem andar:")
    for x, _ in livres:
        print(f"  [{x.get('prioridade','P2')}] {x['id']} {x['titulo']} ({x.get('skill','?')}, {x['status']})")
    print("\nBloqueadas:")
    for x, falta in presas:
        print(f"  {x['id']} {x['titulo']} <- {', '.join(falta)}")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
