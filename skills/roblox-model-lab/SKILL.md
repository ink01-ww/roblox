---
name: roblox-model-lab
description: Usar o MODEL_LAB (place local assets/models/experiments/MODEL_LAB.rbxlx) para ver os modelos da biblioteca 3D do +1 Respiração no Studio sem upload: conferir se já está montado, montar sem duplicar, diferenciar Edit de Play, saber o que persiste no arquivo e registrar capturas, percurso e colisões. Inclui o diagnóstico do erro de memória de EditableMesh. Use em "por que o laboratório não aparece no Studio?" (depois de confirmar a conexão com roblox-studio-mcp), "a montanha ainda pisca no chão?", "mostra o bosque no lab". Se o problema é o Studio sumido ou desconectado, comece por roblox-studio-mcp. Não é o jogo de produção.
---
# MODEL_LAB: montagem e evidências

## Antes de tudo
`roblox-studio-mcp`: listar instâncias e confirmar `game.Name == "MODEL_LAB.rbxlx"` e `game.PlaceId == 0`. Produção (79023603872426) nunca.

## Peças (fontes no disco)
- `tools/blender/lib/model_lab.py` + `python tools/blender/build.py --lab` → grava o `.rbxlx` (dados `ReplicatedStorage/LabData/<ID>` + `Layout`). Recusa se existir `MODEL_LAB.rbxlx.lock` (place aberto). **Regravar o arquivo é escrita: só com tarefa que peça.**
- `tools/blender/studio/LabBuilder.luau`: `buildAllStatic()` (pasta `LabStatic`: molduras, rótulos, caixas de colisão; refaz do zero) e `buildAllVisual(parentName?)` (pasta `LabVisual`, `Archivable=false`, apaga a anterior antes).
- `tools/blender/studio/LabClient.luau`: no Play monta a malha visual sozinho e imprime `[MODEL_LAB] visual: ...`.

## Já está montado? (leitura, Edit)
```lua
local s, v = workspace:FindFirstChild("LabStatic"), workspace:FindFirstChild("LabVisual")
local n = 0; if v then for _, d in v:GetDescendants() do if d:IsA("MeshPart") then n += 1 end end end
return game.Name .. " | static=" .. tostring(s ~= nil) .. " | meshparts=" .. n
```
Referência (conferida ao vivo em 26/12): **462 MeshParts = 206 na grade** (36 modelos `<ID>_Visual`, 60.060 triângulos) **+ 256 no bosque** (`Scatter_bosque_demo`, 67 cópias); `LabStatic` com 287 Parts. Só uma pasta `LabVisual`. Duplicação = duas pastas ou grade acima de 206. As funções apagam a pasta anterior: chamar de novo não duplica.

## Edit × Play × arquivo
| | Edit | Play | Salvo no `.rbxlx` |
|---|---|---|---|
| `LabStatic` (molduras, rótulos, colisão) | sim | copiado | **sim** |
| Malha visual (MeshParts) | montada pelo MCP | montada pelo `LabClient` | **não** (0 MeshParts; refazer a cada abertura) |
"O lab não aparece": abriu o arquivo e não montou a malha (normal), ou o Studio está em outro place, ou o MCP está desconectado → `roblox-studio-mcp`.

## Erro de memória das malhas (diagnóstico)
Sintoma: `Failed to create empty EditableMesh … memory budget limits` no cliente. Na Missão 02 apareceu depois de 7 malhas no Play. **Esse número não é limite universal**: depende do aparelho e do tamanho das malhas. Solução já implementada no `LabBuilder`: `CreateEditableMesh` → `AssetService:CreateDataModelContentAsync(Content.fromObject(em))` → `CreateMeshPartAsync` → `em:Destroy()` (lição LES-026). Se voltar: conferir se o `Destroy` ainda acontece e quantas EditableMesh vivem ao mesmo tempo.

## Evidências a registrar
Capturas em `prints/modelagem/<missão>/NN_descricao.jpg` (Edit e Play separados); percurso do personagem (de onde a onde, posição do pé); colisões (onde parou × face visual); console (`get_console_output`, contar erros). Existentes: `prints/modelagem/02_model_lab/01…14` (montanha antes/depois do `base_sink`: 09 e 10; pedra 75%/85%: 11 e 12).

## Montanha pisca no chão?
Corrigido na Missão 02 (`base_sink = 0,6`, teste `test_mountain_has_no_flat_band_on_ground`). Verificar ao vivo só com o lab montado: captura rasante da borda (comparar com a 10). Sem lab, responder com o teste + a captura existente e dizer que não houve verificação ao vivo.

## Limites
Não salvar o place nem regravar o `.rbxlx` sem tarefa; parar o Play no fim; sem upload. Detalhes: `planejamento/INFRA_CLAUDE/02_MODELAGEM_3D/08_TESTES.md` e `09_IMPORTACAO_ROBLOX.md`.
