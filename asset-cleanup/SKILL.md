---
name: asset-cleanup
description: Limpa e prepara assets 2D em lote (jogos, apps, web). Remove fundo, corrige transparência e halos, ajusta dimensões, apaga artefatos, padroniza nomes e gera atlas e spritesheets com JSON. Use sempre que o usuário mandar sprites, ícones, PNGs ou imagens geradas por IA para limpar, recortar, redimensionar, renomear ou empacotar, mesmo sem dizer "asset cleanup".
compatibility: Python 3 com Pillow. Opcional rembg para fundos complexos.
---

# Asset cleanup

## Regras
- Nunca sobrescreva os originais: saia sempre para uma pasta nova.
- Rode só as etapas pedidas ou necessárias.
- Teste em 2–3 imagens, olhe o resultado sobre fundo escuro e magenta (`preview`), e só então rode o lote.
- Pixel art: redimensione com `--pixel` e use fator inteiro. Não suavize bordas.

## Ordem
Inspecionar → fundo → artefatos → transparência → dimensões → nomes → spritesheet/atlas. Cada etapa lê a pasta anterior.

```
S=scripts/assets.py
python $S inspecionar IN
python $S fundo IN OUT [--tolerancia 24] [--cor "#00ff00"] [--buracos] [--ia]
python $S artefatos IN OUT [--min-area 16]
python $S transparencia IN OUT [--corte 8] [--solido 248] [--descontaminar "#ffffff"] [--sangria 2] [--binario]
python $S dimensoes IN OUT [--aparar] [--comum] [--escala 2 | --tamanho 128x128] [--margem 2] [--ancora centro|base] [--pot] [--pixel]
python $S nomes IN OUT [--prefixo hero] [--aplicar]
python $S spritesheet IN OUT.png [--colunas 8] [--margem 2]
python $S atlas IN OUT.png [--max 2048] [--margem 2] [--aparar]
python $S preview IN OUT.png
```

## Como decidir
- **Fundo:** liso → padrão (remove só o que toca a borda; `--buracos` também remove áreas internas da mesma cor, o que pode apagar partes do desenho). Foto, degradê ou cenário → `--ia` (precisa de `rembg`, que baixa um modelo na primeira vez: avise antes de instalar).
- **Halo claro/escuro na borda:** `--descontaminar` com a cor do fundo antigo.
- **Artefatos:** apaga ilhas menores que `--min-area`. Confira se não apagou partículas, faíscas ou pingos de letras. Marca d’água ou defeito dentro do desenho não é resolvido por este script: diga isso.
- **Animação:** use `--comum` (mesmo recorte para todos os frames) para o personagem não tremer. Não apare frames um a um.
- **Nomes:** sem `--aplicar` só mostra o mapa antigo → novo. Mostre ao usuário antes. Padrão: `categoria_nome_acao_01.png`. Avise que referências no projeto podem quebrar.
- **Spritesheet** (grade fixa, para animação) x **atlas** (empacotado, para itens de tamanhos variados). O JSON segue o formato "hash" do TexturePacker (Phaser, PixiJS); para outra engine, converta.

## Entrega
Pasta final (zip se forem muitos arquivos), preview, e um resumo: quantos processados, o que mudou e quais precisam de revisão manual.
