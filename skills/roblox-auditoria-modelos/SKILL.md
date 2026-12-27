---
name: roblox-auditoria-modelos
description: Auditar qualquer modelo, pacote, UI ou script de terceiros (Creator Store, Toolbox, templates, .rbxl de outros jogos) antes de usar no +1 Respiração. Use sempre que for inserir algo que não foi feito por nós.
---
# Auditoria de modelos de terceiros

## Regra de importação
1. Inserir em `ServerStorage.Quarentena`.
2. Nunca ativar HttpService ou configuração sensível porque o asset pediu.
3. Desativar/remover scripts importados, salvo se necessários e revisados.
4. Preferir só o visual (malhas, partes, texturas, sons, partículas).
5. Registrar nome, ID, criador, caminho e resultado.

## Fluxo
1. Listar todos os descendentes (classe + caminho), inclusive scripts escondidos.
2. Buscar no código: `require`, `getfenv`, `setfenv`, `loadstring`, `HttpService`, `GetObjects`, `InsertService`, `MarketplaceService`, `DataStore`, `MessagingService`, `TeleportService`, `RemoteEvent`, `RemoteFunction`, `rbxassetid`, `string.reverse`, `string.char`, `byte`, `while true`.
3. Ler cada script inteiro; remover o desnecessário (scripts nossos: editar o arquivo em `sync\` (nunca o `.Source` pelo MCP; enquanto a sync do item 59 não estiver ligada, usar o fluxo antigo: Studio + `src\`)).
4. Testar isolado e checar o console.

## Sinais de alerta
Código ofuscado; `require` por ID; pedido para ativar HttpService ou instalar plugin; remotes/admin/GUIs escondidos; nomes como AntiLag, MainModule, Loader, HDAdmin, Free, Fix; DataStore/compras/teleporte em asset decorativo; código que se clona ou apaga objetos.

## Veredito
Seguro (só visual) · Seguro com scripts revisados · Quarentena · Rejeitar.
