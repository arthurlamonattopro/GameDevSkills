# Busca e avaliação de LoRAs

## Buscar
```
python scripts/buscar_loras.py --base Anima --termo "cel shading"
```
Bases: `Anima`, `Illustrious`, `Pony`, `SDXL 1.0`, `SD 1.5`. Se o script não tiver rede, use busca web no Civitai e Hugging Face. A busca por texto da API do Civitai pode falhar: tente `--tag`, ou sem termo, e filtre pelos nomes.

## Eliminatórios
Base incompatível; formato diferente de `.safetensors`; licença que proíbe o uso pretendido; scan do arquivo diferente de "Success"; sem exemplos.

## Nota (0–10)
| Critério | Pontos |
|---|---|
| Resolve a fraqueza observada ou o estilo pedido | 4 |
| Exemplos consistentes e variados, sem artefatos | 2 |
| Trigger words e peso documentados | 1 |
| Adoção e avaliações (considere a idade da LoRA) | 2 |
| Não conflita com outras LoRAs nem com o design | 1 |

Recomende só com nota 6 ou mais. Download alto sozinho não significa qualidade. Prefira poucas: uma de estilo e, se preciso, uma de detalhe ou conceito. Informe o que não deu para verificar.

Para consistência do próprio personagem em muitas imagens, a solução é treinar uma LoRA com 20–40 imagens aprovadas. Ofereça como próximo passo, sem iniciar.
