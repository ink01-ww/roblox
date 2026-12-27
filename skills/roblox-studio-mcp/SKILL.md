---
name: roblox-studio-mcp
description: Conectar ao Roblox Studio pelo MCP e escolher o place certo no +1 Respiração antes de ler, editar ou dar Play. Lista as instâncias, separa a produção (placeId 79023603872426) do MODEL_LAB, diagnostica Studio fechado, plugin desconectado ou dois Studios abertos e decide se a mudança é código (Script Sync em sync/) ou objeto do place. Use primeiro (antes de roblox-model-lab) quando o Studio "sumiu", "não consigo ver o Studio/o laboratório", houver dois Studios ou dúvida sobre qual instância usar, e antes de qualquer execute_luau, captura ou Play.
---
# Studio MCP: conexão e escolha do alvo

Objetivo: nunca escrever no place errado. **Na dúvida, nenhuma escrita.**

## Quando usar / encaminhar
- Use em: "o Studio sumiu", "tem dois Studios, qual é o lab?", "conecta no jogo", ou antes de qualquer operação no Studio.
- Encaminhe a: `roblox-model-lab` (o que fazer no laboratório), `roblox-teste-celular` (Device Simulator), `roblox-lessons` → `references/studio-mcp.md` (manias do execute_luau: cache de require, retorno cortado, chamadas que demoram).

## Passos
1. `list_roblox_studios` sempre primeiro. O `studio_id` muda quando o Studio reinicia e a cada `close_place`/`open_place`; não reaproveite id antigo.
2. Classifique o resultado com `python .claude/skills/roblox-studio-mcp/scripts/escolher_alvo.py --alvo lab|producao <lista.json>` (ou pela entrada padrão). Códigos: 0 alvo único e consistente · 1 nenhum · 2 dois válidos (ambíguo) · 3 entrada inválida · 4 campo ausente, tipo errado, id repetido ou contradição. **Só 0 permite seguir**, e ainda assim só depois do passo 3. Formato real: o lab local vem **sem `placeId`** e com `persistedToCloud: false`; a produção vem com `placeId` 79023603872426 e `persistedToCloud: true` (detalhes no topo do script; testes em `scripts/test_escolher_alvo.py`).

| Situação | Sinal na lista | Conduta |
|---|---|---|
| Studio fechado ou MCP desligado | `studios: []` | pedir ao INK para abrir o Studio com o place e conferir o MCP; seguir só com tarefas locais |
| Studio aberto sem place | `mode: Unavailable`, `Place is not open` | `open_place` só se a tarefa autorizar; senão, pedir |
| Produção | `placeId 79023603872426`, `persistedToCloud: true` | só com tarefa de produção autorizada (hoje: produção parada) |
| MODEL_LAB | `file: MODEL_LAB.rbxlx`, `persistedToCloud: false` | alvo das tarefas da biblioteca 3D |
| Ambíguo | dois iguais, nome parecido, sem `file`/`placeId` | não escrever; perguntar |

3. Confirme por dentro, só leitura: `execute_luau` (Edit) com `return game.Name .. " | " .. game.PlaceId`. Lab = `MODEL_LAB.rbxlx | 0`. Para registrar, passe a saída em `--interno "<saída>"`: se divergir, código 4 e nenhuma escrita. Identidade correta não é autorização para agir: a tarefa precisa permitir.
4. Toda escrita começa com uma trava: `assert(game.Name == "MODEL_LAB.rbxlx" and game.PlaceId == 0)` (ou o placeId de produção, quando autorizado).
5. Depois de reconectar, abrir ou fechar, repita os passos 1 e 3.

## Leitura, edição e Play
- **Leitura**: `execute_luau` que só devolve dados, `script_read`, `inspect_instance`, `screen_capture` (Edit).
- **Edição**: `execute_luau` que altera instâncias, `multi_edit`. Salvar (`save_place`) só se a tarefa pedir; nunca publicar.
- **Play**: `start_stop_play`; contextos `Client` e `Server`. O que muda neles se perde ao parar. Parar o Play no fim.

## Código ou objeto?
- Código Luau: editar `sync/**/*.luau` no disco (Script Sync nativo do Studio leva ao place). Nunca Rojo/Azul.
- Mapa, modelos, UI gerada e Lighting existem só no place: mudam pelo MCP.
- Disco e Studio diferentes: comparar antes de escolher um lado (procedimento em `memoria/tecnico/SINCRONIZACAO.md`). Nunca Keep Disk/Keep Studio sem comparar.

## Evidência de sucesso
A saída da lista + a string de identidade (nome | placeId) registradas antes da primeira escrita.

## Exemplos de pedido
"O Studio sumiu, consegue ver o laboratório?" · "Tem dois Studios. Qual deles é o laboratório?" · "Conecta no lab e me diz o que está montado."
