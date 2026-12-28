# Padrões por sistema

## Arquitetura
Pastas por funcionalidade (player, inimigos, inventario, ui). Poucos singletons: save, áudio, troca de cena. Entrada lida num só lugar.

## Combate
Hitbox ativa só nos frames de ataque; cada golpe acerta cada alvo uma vez. Fluxo: pedido de dano → defesa → vida → evento (UI, som, VFX). Invencibilidade curta, knockback e input buffer são parâmetros.

## Inventário
Separe a definição do item (dado fixo, id estável) da instância (quantidade, estado). A UI só observa. O save grava ids, nunca referências. Teste: cheio, pilha parcial, remover mais do que há.

## IA de inimigos
Comece com máquina de estados: patrulha, alerta, perseguição, ataque, retorno, morte. Behavior tree só se os estados explodirem. Ataques precisam de telegrafia visível. Não rode pathfinding todo frame. Tenha um desenho de debug com estado e alcance.
