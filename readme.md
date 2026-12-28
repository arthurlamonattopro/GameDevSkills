<div align="center">

# 🎮 GameDevSkills

### Skills para transformar ideias em jogos jogáveis

Uma coleção modular de skills para agentes de IA — do primeiro conceito ao
protótipo, da produção aos assets finais.

</div>

<br>

## ✨ Sobre o projeto

**GameDevSkills** organiza conhecimentos práticos de desenvolvimento de jogos
em skills independentes. Cada uma possui um `SKILL.md` com seu processo de
trabalho e pode incluir templates, referências e scripts auxiliares.

> Escolha apenas o que o seu projeto precisa. As skills funcionam isoladamente,
> mas também podem ser combinadas em um fluxo completo de produção.

## 🧭 Navegação

- [Skills disponíveis](#-skills-disponíveis)
- [Início rápido](#-início-rápido)
- [Fluxo recomendado](#-fluxo-recomendado)
- [Estrutura do projeto](#-estrutura-do-projeto)
- [Princípios](#-princípios)

## 🧰 Skills disponíveis

### Planejamento e design

| Skill | O que ela faz |
|---|---|
| [`game-designer`](game-designer/) | Cria GDDs, mecânicas, core loop, progressão e escopo |
| [`production-manager`](production-manager/) | Organiza backlog, prioridades, marcos, dependências e riscos |
| [`level-designer`](level-designer/) | Projeta fases, mapas jogáveis, encontros e curva de dificuldade |
| [`narrative-designer`](narrative-designer/) | Desenvolve lore, roteiro, diálogos, missões e escolhas |

### Programação e qualidade

| Skill | O que ela faz |
|---|---|
| [`game-programmer`](game-programmer/) | Implementa combate, IA, inventário e sistemas de jogo |
| [`qa-tester`](qa-tester/) | Cria testes, investiga bugs, crashes, regressões e desempenho |
| [`technical-artist`](technical-artist/) | Trabalha com shaders, VFX, importação, texturas e otimização |

### Arte, interface e áudio

| Skill | O que ela faz |
|---|---|
| [`art-director`](art-director/) | Define art bible, estilo visual, paleta e consistência |
| [`CharacterDesigner`](CharacterDesigner/) | Cria personagens 2D, fichas de design e referências de LoRA |
| [`environment-design`](environment-design/) | Cria cenários, fundos, ambientes e camadas de parallax |
| [`animation-designer`](animation-designer/) | Planeja animações, keyframes, timing e spritesheets |
| [`UiDesigner`](UiDesigner/) | Projeta interfaces, wireframes, tokens, estados e acessibilidade |
| [`audio-designer`](audio-designer/) | Planeja música, SFX, mixagem, loops e áudio adaptativo |

### Pipeline de assets

| Skill | O que ela faz |
|---|---|
| [`asset-cleanup`](asset-cleanup/) | Limpa, recorta, padroniza e empacota assets |
| [`asset-validator`](asset-validator/) | Valida assets antes da importação, build ou commit |

## 🚀 Início rápido

1. Disponibilize esta coleção no diretório de skills do seu agente.
2. Faça o pedido normalmente ou mencione uma skill pelo nome.
3. A skill selecionada lê os arquivos existentes e produz a saída indicada em
   seu `SKILL.md`.

### Exemplos

```text
Crie o GDD de um roguelike de pesca com foco em exploração.
```

```text
Use a skill game-programmer para implementar um inventário com slots e stack.
```

```text
Valide os sprites da pasta assets antes do commit.
```

## 🗺️ Fluxo recomendado

Para começar um projeto do zero, use esta ordem como ponto de partida:

```mermaid
flowchart LR
    A[🎯 Conceito] --> B[📋 Produção]
    B --> C[💻 Protótipo]
    C --> D[🧩 Fase]
    D --> E[🎨 Direção de arte]
    E --> F[🛠️ Assets e UI]
    F --> G[🔊 Áudio e VFX]
    G --> H[✅ QA e entrega]
```

| Etapa | Skill principal | Resultado |
|---|---|---|
| 1 | `game-designer` | Conceito, pilares e core loop |
| 2 | `production-manager` | Backlog priorizado e próximos marcos |
| 3 | `game-programmer` | Protótipo jogável |
| 4 | `level-designer` | Fase e curva de dificuldade testáveis |
| 5 | `art-director` | Linguagem visual consistente |
| 6 | `CharacterDesigner`, `environment-design`, `animation-designer`, `UiDesigner` | Personagens, cenários, animações e interfaces |
| 7 | `audio-designer`, `technical-artist` | Áudio, VFX e performance |
| 8 | `qa-tester`, `asset-validator`, `asset-cleanup` | Verificação e preparação da entrega |

Esse fluxo é uma sugestão, não uma regra. Para um protótipo pequeno, talvez
você precise apenas de `game-designer` e `game-programmer`.

## 📁 Estrutura do projeto

```text
GameDevSkills/
├── nome-da-skill/
│   ├── SKILL.md       # comportamento e processo da skill
│   ├── assets/        # templates e arquivos de apoio
│   ├── references/    # guias e critérios
│   └── scripts/       # automações opcionais
└── readme.md
```

## 🧠 Princípios

- **Modularidade:** use somente as skills relevantes para cada tarefa.
- **Clareza:** cada entrega deve indicar arquivos, decisões e próximos passos.
- **Escopo honesto:** o MVP vem antes de conteúdo e polimento.
- **Suposições explícitas:** quando faltar contexto, a skill declara o que
  assumiu em vez de inventar dados.
- **Idioma do usuário:** as respostas acompanham o idioma do pedido.

## 🤝 Contribuindo

Ao criar ou melhorar uma skill, mantenha a estrutura existente e inclua:

- um `SKILL.md` com objetivo, processo e critérios de entrega;
- templates em `assets/` quando ajudarem a padronizar resultados;
- referências em `references/` para regras ou checklists;
- scripts em `scripts/` apenas quando trouxerem automação útil.

