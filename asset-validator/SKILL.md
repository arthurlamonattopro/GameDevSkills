---
name: asset-validator
description: Valida assets de jogo contra regras do projeto e emite um relatório de aprovado/reprovado, sem alterar arquivos. Confere nomes, formato, dimensões, transparência, margens, tamanho em disco, duplicatas, sequências de animação e atlas JSON. Use sempre que o usuário pedir para validar, conferir, checar ou aprovar assets, sprites, ícones, texturas ou uma entrega de arte antes de importar na engine, fazer build ou commit, mesmo sem dizer "asset validator".
compatibility: Python 3 com Pillow.
---

# Asset validator

Responda no idioma do usuário. A skill é um portão de qualidade: aponta o problema, não corrige.

## Regras
- Somente leitura. Não apague, renomeie nem redimensione; corrigir é outro passo, com aprovação.
- A norma vem do projeto (GDD, art_bible.md, tech_art.md, guia da engine). Não trate um padrão genérico como obrigatório.

## 1. Regras de validação
Se o projeto não tiver `regras.json`, copie `assets/regras.json`, ajuste com o que os documentos dizem e pergunte só o que faltar e mudar o resultado (engine, tipo de arte, convenção de nomes). Mostre as regras assumidas.

Cada perfil vale para os caminhos que casam com `pasta` (ex.: `sprites/*`; `*` atravessa subpastas). Vale o primeiro perfil que casar. Campos opcionais: `formatos`, `nome` (regex), `max`, `multiplo`, `potencia_de_2`, `alfa`, `margem`, `max_kb`, `sequencia` (frames `nome_01`, `nome_02`).

## 2. Rodar
```
python scripts/validar.py PASTA --regras regras.json [--relatorio validacao.md]
```
Código de saída: 0 sem erros, 1 com erros, 2 se não deu para validar. Serve para hook ou CI.

## 3. Conferir
O script não julga o desenho. Abra uma amostra e os casos suspeitos: halo, recorte comendo o desenho, arte trocada, marca d’água, texto ilegível. Diga quantos você olhou. Estilo e paleta são da skill `art-director`, se instalada.

## 4. Entregar
- Veredito: **APROVADO**, **APROVADO COM AVISOS** ou **REPROVADO**.
- Erros agrupados por causa, com exemplos e a correção sugerida.
- O que não foi verificado (arquivos sem perfil, formatos ignorados, configurações de importação na engine).

Para corrigir, ofereça `asset-cleanup`; para desempenho e importação, `technical-artist`.
