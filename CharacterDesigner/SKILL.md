---
name: Character Designer
description: Cria personagens 2D de anime com ComfyUI usando Anima ou Stable Diffusion (SDXL/Illustrious/Pony/SD1.5). Gera um character.md com o design e o porquê de cada escolha, uma prévia via MCP do ComfyUI, avalia LoRAs e entrega protótipo + lista de LoRAs para o usuário aprovar antes de baixar. Use sempre que o usuário pedir personagem de anime, OC, waifu/husbando, character design, ficha ou conceito de personagem 2D, ou quiser melhorar um personagem com LoRA, mesmo sem citar ComfyUI.
---

# Criar personagem 2D de anime

Fluxo: briefing → character.md → ambiente → prévia → avaliar LoRAs → **aprovação** → download e teste A/B → entrega.
Responda no idioma do usuário. Os prompts de imagem são em inglês (tags Danbooru).

## Regras
- Nada é baixado nem instalado sem aprovação explícita, item por item. LoRA é arquivo de terceiros: ocupa disco, tem licença própria e pode ser inseguro.
- Só aceite LoRA em `.safetensors`.
- Não invente nomes de LoRA, links, downloads ou notas. Só liste o que uma busca retornou.

## 1. Briefing
Pergunte de uma vez apenas o que faltar e mudar o design: papel/história, idade, tom, mundo, uso (ilustração, VN, jogo, avatar; comercial ou não) e referências de estilo. Se o usuário der liberdade, assuma e registre as suposições.

## 2. character.md
Copie `assets/character_template.md` para `personagens/<slug>/character.md` e preencha tudo. Cada decisão visual precisa de um "porquê" ligado à personalidade, história ou legibilidade (silhueta, contraste, leitura em tamanho pequeno). "Ficou bonito" não é justificativa. Limite-se a 3 cores principais + 1 destaque e a 1–2 elementos assinatura: detalhes demais não se repetem entre imagens.
Mostre um resumo e siga para a prévia, sem esperar aprovação do texto (a imagem ajuda a julgar).

## 3. Ambiente
1. Chame `server_info` (MCP local `comfy-mcp`). No Comfy Cloud MCP, use as ferramentas equivalentes (`search_models`, `submit_workflow`, `get_output`). Nomes podem mudar: confira a lista de ferramentas disponíveis.
2. Liste o que está instalado com `search_models`.
3. Leia `references/modelos.md` e escolha o modelo. Se faltar modelo, peça aprovação antes de `download_model`.
4. Sem MCP ou ComfyUI parado: diga isso, explique como conectar (`references/modelos.md`) e entregue character.md + workflow JSON. Não finja que há prévia.

## 4. Prévia (sem LoRA)
A base sem LoRA é a referência para medir se cada LoRA ajuda.

```
python scripts/montar_workflow.py --familia anima|sdxl|sd15 --modelo ARQUIVO \
  --positivo "..." --negativo "..." --seed 12345 --saida personagens/<slug>/workflow_base.json
```
Depois: `validate_workflow` → `run_workflow` → `fetch_outputs(..., inline_images=True)`.

Olhe a imagem e compare com o character.md: cabelo, olhos, roupa, elemento assinatura, paleta, mãos e anatomia. Se algo importante falhar, ajuste o prompt mantendo a seed, no máximo 3 rodadas. Salve a melhor como `preview_base.png` e anote prompt, seed e parâmetros no character.md.

## 5. Avaliar LoRAs
Siga `references/loras.md`. Só procure LoRA para uma fraqueza observada na prévia ou um estilo pedido. Recomende de 0 a 3; "nenhuma é necessária" é um resultado válido.

## 6. Entrega para aprovação (pare aqui)
Mostre a prévia, o que acertou e errou, e a tabela:

| # | LoRA (link) | Resolve o quê | Base | Trigger | Peso | Tamanho | Licença | Confiança |

Deixe claro que a avaliação é **por metadados**: o efeito real só aparece depois de baixar e testar. Pergunte quais aprovar (todas, algumas, nenhuma) e encerre a resposta.

## 7. Download e teste A/B (só aprovadas)
1. `download_model` para a pasta `loras`, somente as aprovadas. Com ComfyUI remoto ou Cloud, entregue o link e a pasta de destino se o download não for possível.
2. Mesma seed e prompt da base, uma LoRA por vez: `--lora arquivo.safetensors:0.7` (some a trigger word ao positivo). Teste peso 0.5 e 0.8.
3. Depois a combinação (`--lora` repetido), reduzindo pesos se houver artefato.
4. Mostre base x LoRA lado a lado e diga quais manter. Descarte a que não melhorar ou descaracterizar o personagem.
5. Após o OK, salve `workflow_final.json`, `preview_final.png` e atualize o character.md.
