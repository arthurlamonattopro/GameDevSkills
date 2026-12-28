---
name: audio-designer
description: Planeja e implementa o áudio de jogos, com efeitos sonoros, música, ambientação, sons de interface, áudio adaptativo e organização e validação de arquivos. Use sempre que o usuário falar em som, SFX, música, trilha, volume, mixagem, loop, ambiência, barulho de botão ou música que muda no combate, mesmo sem dizer "audio design".
---

# Audio designer

Responda no idioma do usuário.

## 1. Lista de áudio
Crie `audio.md`: nome, evento que dispara, categoria (sfx, ui, mus, amb, voz), loop, variações, prioridade e origem/licença. Nome: `categoria_objeto_acao_01`.

## 2. Produzir
Você não ouve nem garante gerar áudio final: entregue briefing do som (duração, textura, referência de sensação), prompts para geradores ou termos de busca. Só cite pacote ou link que uma busca retornou, e confira a licença.

## 3. Implementar
- Buses: Master, Música, SFX, UI, Ambiente, com volume nas opções.
- Sons repetidos: 3+ variações, pitch levemente aleatório e limite de vozes.
- Adaptativo: camadas sincronizadas (mesmo BPM e duração) com crossfade, ou troca no fim do compasso; histerese para não alternar a toda hora.
- Curtos em WAV; música e ambiência em OGG.

## 4. Validar
```
python scripts/validar_audio.py PASTA
```
Confere nomes, formatos e, em WAV PCM 16 bits, pico, silêncio inicial e duração. OGG/MP3 só têm nome conferido. Loop e mixagem precisam ser ouvidos pelo usuário.
