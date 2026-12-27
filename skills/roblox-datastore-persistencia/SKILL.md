---
name: roblox-datastore-persistencia
description: Revisar e corrigir o salvamento de dados do +1 Respiração (Respiracao_Perfis_v1, ranking global). Use ao mexer em save/load, autosave, BindToClose, migração de dados, perda de progresso ou antes de ligar Robux.
---
# DataStore — persistência segura

## Regras do esquema
- Salvar só estado canônico, nunca estado de UI.
- Ter `schemaVersion` e uma função de migração que aceite dados antigos, faltando campos ou parciais.
- Padrões centralizados; validar tudo que for carregado.
- Estado temporário de sessão separado do perfil permanente.
- Nunca renomear o DataStore para mudar o formato.

## Estratégia de salvamento
- Carregar uma vez ao entrar; o perfil em memória no servidor é a verdade.
- Salvar em intervalo, ao sair e no BindToClose com tempo limite.
- Preferir `UpdateAsync` a `SetAsync`; considerar trava de sessão (ProfileStore) para dois servidores não gravarem o mesmo perfil.
- Retry com espera crescente; só gravar perfis que mudaram.
- Rebirth atômico: zerar e dar o bônus na mesma gravação.

## Fluxo
1. `list_roblox_studios`.
2. Buscar nos scripts: `DataStore`, `UpdateAsync`, `SetAsync`, `GetAsync`, `BindToClose`, `save`, `load`.
3. Ler cada script de persistência e mapear: carregar → alterar → salvar → desligar.
4. Editar só o necessário — editar o arquivo em `sync\` (nunca o `.Source` pelo MCP; enquanto a sync do item 59 não estiver ligada, usar o fluxo antigo: Studio + `src\`) — e reler.
5. Testar no Play (contexto Server); checar `get_console_output`.

## Entregar
Esquema do perfil, fluxo de save/load, plano de migração, falhas cobertas e testes que só dá para fazer publicado. Atualizar ESTADO_DO_PROJETO.md.
