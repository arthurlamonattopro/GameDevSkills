---
name: love2d
description: Desenvolve jogos 2D em LÖVE (Love2D) com Lua, incluindo estrutura do projeto, game loop, entrada, física, colisão, animação, áudio, câmera, save, depuração e empacotamento. Use sempre que o usuário falar em Love2D, LÖVE, main.lua, conf.lua, arquivo .love ou pedir um jogo em Lua, mesmo sem citar a skill.
---

# LÖVE (Love2D)

Responda no idioma do usuário. Alvo padrão: **LÖVE 11.5** (estável). A 12.0 estava em desenvolvimento em dezembro de 2026: não misture APIs; confira a wiki se o projeto usar outra versão.

## 1. Contexto
Leia `conf.lua` (`t.version`) e o código existente; siga o estilo e as bibliotecas do projeto. Projeto novo: copie `assets/template/`.

## 2. Regras
- Lua é a do LuaJIT (5.1): sem `//`, `&`, `|` ou `<const>`.
- `local` sempre. Carregue imagens, fontes e sons em `love.load`, nunca em `update`/`draw`.
- Lógica em `update(dt)`, desenho em `draw`. Todo movimento multiplica por `dt`.
- Cores vão de 0 a 1.
- `require("src.player")` com pontos; nomes de arquivo com maiúsculas exatas (quebra no `.love` e no Linux).
- Pixel art: `love.graphics.setDefaultFilter("nearest", "nearest")` antes de carregar.
- Salve só com `love.filesystem`. Não execute com `load` um save que o usuário possa ter editado.
- Biblioteca externa (bump, anim8, hump, STI) só com aprovação; confira a licença. Para colisão de plataforma, AABB própria ou bump costuma bastar; `love.physics` (Box2D) é para física de verdade.

Padrões prontos (estados, colisão, animação, câmera, áudio, save): `references/padroes.md`.

## 3. Verificar
```
python scripts/checar.py PASTA
love PASTA
```
`checar.py` procura `main.lua`, erros de sintaxe (se houver `luac5.1` ou `luajit`) e `require` de arquivos que não existem. Não testa o jogo: se não o executou, diga e explique o que conferir.

## 4. Empacotar
```
python scripts/checar.py PASTA --love jogo.love
```
O `main.lua` fica na raiz do zip. Para Windows, concatene `love.exe` + `jogo.love` e distribua com as DLLs e a licença do LÖVE. Android, macOS e web exigem passos próprios: confira a documentação atual.

## Outras skills
`game-programmer` (arquitetura), `level-designer` (fases), `audio-designer`, `qa-tester`, `asset-cleanup` (atlas).
