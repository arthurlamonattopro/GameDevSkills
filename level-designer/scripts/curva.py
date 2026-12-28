#!/usr/bin/env python3
"""Mostra a curva de dificuldade de uma fase e aponta problemas de ritmo."""
import json, sys

d = json.load(open(sys.argv[1], encoding="utf-8"))
ant, seguidos, sem_cp = None, 0, 0
for t in d["trechos"]:
    n = t["dificuldade"]
    print(f"{t['nome'][:20]:20} {'#' * int(n):10} {n}")
    if ant is not None and n - ant > 3:
        print(f"  AVISO: salto de {ant} para {n}")
    seguidos = seguidos + 1 if n >= 6 else 0
    if seguidos == 3:
        print("  AVISO: 3 trechos difíceis seguidos, sem respiro")
    if t.get("checkpoint"):
        sem_cp = 0
    if n >= 7 and sem_cp >= 2:
        print("  AVISO: pico longe do checkpoint")
    sem_cp += 1
    ant = n
