---
name: environment-design
description: Cria cenários 2D para jogos, visual novels e ilustração (backgrounds, cidades, interiores, florestas, dungeons e cenários de batalha), com environment.md, prévia no ComfyUI e camadas para parallax. Use sempre que o usuário pedir cenário, fundo, ambiente, mapa de fundo, arena, sala, paisagem ou concept art de lugar, mesmo sem dizer "environment design".
---

# Environment design

Fluxo: briefing → environment.md → thumbnail → prévia → aprovação → camadas/variações → entrega.
Responda no idioma do usuário; prompts de imagem em inglês.

## 1. Briefing
Descubra o que mudaria o resultado: tipo, uso (VN, side-scroller, top-down, batalha, ilustração), câmera, resolução, onde ficam personagens e UI, mundo e hora do dia. Assuma e declare o resto. Se já houver outros cenários ou personagens no projeto, siga o estilo, a perspectiva e a paleta deles.

## 2. environment.md
Copie `assets/environment_template.md` para `cenarios/<slug>/`. Cada escolha precisa de um porquê (história, leitura ou jogabilidade). Leia em `references/tipos.md` só a seção do tipo pedido.

## 3. Composição
- Um ponto focal e três planos (frente, meio, fundo) separados por valor: deve funcionar em cinza.
- Área onde entram personagens: baixo detalhe e contraste, horizonte coerente com a câmera deles.
- Escala: inclua uma referência (porta ≈ 1,2 altura de pessoa).
- Faça um thumbnail ASCII marcando foco, área de jogo e UI.

## 4. Gerar (MCP do ComfyUI)
Chame `server_info` e `search_models`; use o modelo instalado adequado (Anima ou Stable Diffusion) e confira a model card. Baixar modelo ou LoRA só com aprovação explícita.

```
python scripts/montar_workflow.py --familia anima|sdxl|sd15 --modelo ARQUIVO --largura 1344 --altura 768 \
  --positivo "no humans, scenery, ..." --negativo "1girl, 1boy, people, text, watermark, ..." \
  --seed 1 --saida cenarios/<slug>/workflow.json
```
`validate_workflow` → `run_workflow` → `fetch_outputs(..., inline_images=True)`. Gere em resolução nativa do modelo (SD 1.5: 768x512) e amplie depois. Olhe a imagem: perspectiva, escala, área livre, objetos deformados, pessoas intrusas. No máximo 3 rodadas, depois mostre e peça aprovação.
Sem MCP: entregue environment.md, prompts e workflow, e diga que não há prévia.

## 5. Camadas e variações (após aprovação)
- **Parallax:** gere cada plano separado, com mesma câmera, paleta e luz; fundo liso nos planos da frente para recorte. Recortar uma imagem pronta deixa buracos atrás dos objetos, que exigem inpaint.
- `python scripts/cenario.py compor saida.png fundo.png meio.png frente.png`
- **Loop horizontal:** `python scripts/cenario.py loop camada.png teste.png` mostra a emenda no centro. Corrija-a com inpaint e teste de novo.
- **Dia/noite, clima:** img2img com denoise baixo (0.3–0.5) ou ControlNet de linhas para manter a geometria.
- **Tiles:** modelos de difusão não respeitam grade exata. Entregue conceito e lista de tiles, e avise que o tileset precisa de ajuste manual.

## 6. Entregar
Imagens, environment.md atualizado (seed, modelo, parâmetros), camadas em ordem com velocidade de parallax sugerida e o que ainda precisa de retoque.
