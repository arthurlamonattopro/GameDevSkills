---
name: ui-designer
description: Projeta e revisa interfaces (telas, apps, sites, dashboards, componentes, design system) com fluxo, wireframe, tokens, estados, acessibilidade e handoff. Use sempre que o usuário pedir UI, tela, layout, mockup, protótipo, landing page, redesign, paleta ou tipografia para interface, ou crítica de um design ou screenshot, mesmo sem dizer "UI design".
---

# UI design

Responda no idioma do usuário. Há dois modos: **criar** (abaixo) e **revisar** (um design que já existe: leia `references/revisao.md`).

## 1. Briefing
Descubra: quem usa, a tarefa principal de cada tela, plataforma (web, iOS, Android, desktop) e marca ou design system existente. Pergunte só o que mudaria o design; o resto assuma e declare. Se já houver design system ou código, siga o que existe.

## 2. Estrutura antes de estilo
- Liste o fluxo em passos curtos e as telas necessárias. Só as pedidas ou indispensáveis.
- Para cada tela: uma ação principal e a ordem de importância do conteúdo.
- Faça um wireframe ASCII. Comece pelo menor viewport.
Em trabalho grande (3+ telas), mostre isso e peça OK antes do visual.

## 3. Direção visual
Preencha `assets/tokens.css`: cores por função (fundo, superfície, texto, ação, erro, sucesso), escala de tipo, espaçamento em base 4, raios e sombras. Cada escolha sai do assunto e do público, não do gosto padrão. Use um elemento marcante e mantenha o resto quieto.

## 4. Construir
Protótipo em um único HTML com CSS e JS, salvo se o usuário pedir outro stack ou uma ferramenta de design. Use conteúdo realista, não lorem ipsum.
- Estados: padrão, hover, foco, ativo, desabilitado; nas telas com dados: carregando, vazio, erro e sucesso.
- Texto: botão diz o que faz ("Salvar alterações"); erro diz o que houve e como resolver.
- Responsivo a partir de 360 px, sem rolagem lateral.

## 5. Verificar
- Rode o contraste para cada par texto/fundo, nos temas claro e escuro:
  `python scripts/contraste.py "#1f2937:#ffffff" "#ffffff:#2563eb"`
  Mínimo WCAG AA: 4.5 para texto normal; 3 para texto grande e bordas/ícones de controles.
- HTML semântico, rótulo visível nos campos, navegação por teclado, foco visível, `prefers-reduced-motion`.
- Alvos de toque: cerca de 44 pt (iOS) ou 48 dp (Android); na web, no mínimo 24×24 px.
- Cor nunca é o único sinal.
- Se houver como tirar screenshot, olhe a tela e corrija alinhamento, hierarquia e cortes. Se não houver, diga que não conferiu visualmente.

## 6. Entregar
Arquivo, 2–3 decisões com o motivo, suposições e o que falta validar com usuários reais. Se pedirem handoff, inclua tokens, componentes, estados e breakpoints.
