# Modelos e MCP

## Qual usar
| Situação | Escolha |
|---|---|
| Anime/ilustração, uso não comercial do modelo | Anima |
| Muitas LoRAs e ControlNets prontos | SDXL (Illustrious/NoobAI/Pony) |
| GPU fraca | SD 1.5 |

Prefira o que já está instalado. LoRA só funciona na mesma família do modelo (Illustrious, Pony e SDXL puro também diferem entre si).

## Anima (conferir a model card, pois muda)
https://huggingface.co/circlestone-labs/Anima
- `models/diffusion_models/anima-base-v1.0.safetensors` (há variantes Aesthetic e Turbo)
- `models/text_encoders/qwen_3_06b_base.safetensors`
- `models/vae/qwen_image_vae.safetensors`
- 30–50 steps, CFG 4–5, sampler `er_sde` (cores chapadas) ou `euler_ancestral` (mais suave); 512²–1536². Turbo usa outros valores: siga a card.
- Positivo começa com `masterpiece, best quality, score_7, safe,`
- Negativo: `worst quality, low quality, score_1, score_2, score_3, artist name`
- Aceita tags e linguagem natural. Texto na imagem é fraco.
- Licença CircleStone Non-Commercial: modelo e derivados (inclusive LoRAs) têm restrição comercial; as imagens geradas podem ser usadas. Em projeto comercial, mande o usuário ler a licença.

## Stable Diffusion
- SDXL: ~28 steps, CFG 5–7, `euler_ancestral`, 832x1216.
- SD 1.5: ~28 steps, CFG 7, `dpmpp_2m` + `karras`, 512x768.
- Pony usa tags `score_9, score_8_up, ...`. Sempre confira a card do checkpoint.

## MCP
Local (oficial): `pip install comfy-mcp "comfy-cli>=1.14.0"`, `comfy launch`, e no cliente:
`{"mcpServers":{"comfy-mcp":{"command":"comfy-mcp"}}}`
Cloud: `https://cloud.comfy.org/mcp`
Docs: https://github.com/Comfy-Org/comfy-mcp

Não use nós ou ferramentas pagas (partner nodes) sem o usuário pedir: gastam créditos.
Se o workflow do script falhar na validação, pegue o template oficial (`search_templates` → `fetch_template`) e aplique prompt, seed e LoRAs nele.
