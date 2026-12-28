---
name: level-designer
description: Projeta e revisa fases, com layout, ritmo, distribuição de inimigos e recompensas, curva de dificuldade, exploração e navegação. Use sempre que o usuário falar em fase, nível, mapa jogável, dungeon, arena, encontros, checkpoints, segredos, "está difícil/fácil demais" ou jogador perdido, mesmo sem dizer "level design".
---

# Level designer

Responda no idioma do usuário. Cuida do espaço jogável; o visual é da `environment-design`.

## 1. Contexto
Leia o GDD e meça as capacidades reais do jogador (altura e distância de pulo, velocidade, alcance). Sem os números, marque **[SUPOSIÇÃO]**.

## 2. Planejar
Preencha `assets/fase.json` (uma entrada por trecho) e desenhe um mapa ASCII com caminho principal, opcionais, travas e checkpoints.
- Cada mecânica nova: apresentar em segurança → praticar → combinar → desafiar.
- Alterne tensão e respiro.
- Guie com luz, formas e marcos visíveis antes de usar setas.
- Desvio precisa pagar: recompensa proporcional ao risco.
- Checkpoint antes de pico; repetir morte não deve custar minutos.

## 3. Verificar
```
python scripts/curva.py assets/fase.json
```
O script aponta picos e falta de respiro. A dificuldade (0 a 10) é estimativa sua, não medida: confirme com playtest, observando mortes, tempo e onde o jogador se perde.

## 4. Entregar
Mapa, fase.json, lista de inimigos e assets para `game-programmer` e o que observar no playtest. Comece em greybox.
