---
name: animation-designer
description: Planeja, produz e revisa animações 2D de jogos e anime (idle, walk, run, ataque, pulo, dano, morte, efeitos e UI), com animation.md, keyframes, timing, prévia em GIF e checagem de consistência. Use sempre que o usuário falar em animar um personagem ou objeto, frames, spritesheet animada, ciclo de caminhada, timing, rig, Spine, ou pedir revisão de uma animação.
---

# Animation designer

Responda no idioma do usuário. Fluxo: briefing → animation.md → keyframes → aprovação → frames intermediários → prévia e checagem → export.

## 1. Briefing
Descubra: personagem ou objeto (peça a arte de referência), câmera (lateral, top-down, isométrica), direções, resolução, engine, estilo (pixel, frame a frame, recorte/rig) e lista de animações. Se houver GDD ou character.md, use-os.

## 2. animation.md
Copie `assets/animation_template.md`. Para cada animação, explique o que a pose e o timing comunicam (peso, personalidade, perigo) e consulte `references/guia.md`.

## 3. Escolher o método
| Método | Quando | Limite |
|---|---|---|
| Rig de recorte (Spine, DragonBones, engine) | muitas animações, arte em alta | pouca deformação e rotação 3D |
| ComfyUI com controle de pose por frame | ilustração/anime | rosto e roupa variam entre frames |
| Modelo de vídeo no ComfyUI e extração de frames | movimento solto, efeitos | artefatos, exige limpeza |
| Frame a frame manual, com guia da skill | pixel art | alguém precisa desenhar |

Gerar uma spritesheet inteira com um único prompt não dá frames consistentes: não prometa isso. Com ComfyUI, confira `server_info`, `search_models` e os nós instalados; instalar ou baixar só com aprovação.

## 4. Produzir
Keyframes primeiro (contato, extremos, impacto), mesma referência, seed, tela e linha do chão. Mostre e peça aprovação antes dos intermediários.
Salve como `nome_acao_01.png`, todos na mesma tela. Não apare frames individualmente.

## 5. Verificar
```
python scripts/anim.py checar PASTA
python scripts/anim.py gif PASTA saida.gif --ms 100 [--ms-lista 200,80,60,120] [--escala 4]
```
`checar` mede tamanho da tela, base e centro de cada frame. Variação pode ser intencional (pulo, avanço): julgue pelo tipo de animação. Olhe também os frames lado a lado: rosto, cores, proporção, membros trocados, loop entre o último e o primeiro. Não afirme que a animação ficou fluida só pelos números; peça ao usuário para ver o GIF.

## 6. Entregar
Frames, GIF, animation.md com durações, loop e eventos (acerto, passo, som). Para limpar e montar a spritesheet, use a skill `asset-cleanup`, se instalada.
