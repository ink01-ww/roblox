---
name: roblox-seguranca-economia
description: Revisar a segurança de tudo que dá, gasta ou salva valor no +1 Respiração (Poder, Essência, Troféus, Rebirth, ovos, pets, códigos, presentes, compras com Robux e todos os remotes). Use antes de ligar Robux, ao criar remotes novos ou com suspeita de exploit.
---
# Segurança da economia

## Regras de autoridade do servidor
- Recompensas calculadas e elegibilidade validada no servidor.
- O cliente manda intenção ("quero renascer"), nunca valores ("me dê 500").
- Rejeitar pedidos malformados, repetidos, impossíveis ou rápidos demais (limite de cliques, cooldowns, alcance do ataque).
- Compras: conceder só pelo `ProcessReceipt`, registrar o PurchaseId antes de considerar concluído (idempotência) e logar.
- Passes checados no servidor.

## Fluxo
1. `list_roblox_studios`.
2. Listar todos os RemoteEvent/RemoteFunction e buscar `OnServerEvent`, `OnServerInvoke`, `ProcessReceipt`, `UserOwnsGamePassAsync`, `AddCurrency`, `SpendCurrency`, `Power`.
3. Ler cada script que toca valor; mapear de onde o valor vem até onde é salvo.
4. Só então editar — editar o arquivo em `sync\` (nunca o `.Source` pelo MCP; enquanto a sync do item 59 não estiver ligada, usar o fluxo antigo: Studio + `src\`).
5. Playtest dos caminhos sem compra; checar o console.

## Entregar
Valores protegidos, fronteira de confiança, validações, abusos bloqueados, riscos restantes e testes de compra manuais pendentes. Atualizar ESTADO_DO_PROJETO.md.
