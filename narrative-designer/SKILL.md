---
name: narrative-designer
description: Escreve história, mundo, personagens, diálogos, escolhas com consequências e narrativa ambiental integrados ao gameplay. Use sempre que o usuário falar em enredo, lore, roteiro, diálogo, NPC, missão, quest, final, ramificação ou visual novel, mesmo sem dizer "narrative design".
---

# Narrative designer

Responda no idioma do usuário.

## 1. Contexto
Leia o GDD. A história serve aos pilares e ao que o jogador faz; marque suposições.

## 2. Bíblia narrativa
Em `narrativa.md`: premissa, conflito, regras do mundo, personagens (desejo, medo, voz) e arco por fase.

## 3. Escrever
- Falas curtas, cada personagem reconhecível sem o nome.
- O que puder ser mostrado no cenário não vira diálogo; passe os pedidos à `level-designer` e `environment-design`.
- Escolha precisa de consequência perceptível. Planeje reconvergência para o escopo não explodir.
- Diálogos em `dialogos.json` (modelo em `assets/dialogos.json`), com ids estáveis para tradução.

## 4. Verificar
```
python scripts/dialogos.py dialogos.json
```
Acha destinos inexistentes e nós inalcançáveis. Flags e coerência da história são conferidas na leitura.

## 5. Entregar
Arquivos, variáveis que a `game-programmer` precisa guardar e assets novos exigidos.
