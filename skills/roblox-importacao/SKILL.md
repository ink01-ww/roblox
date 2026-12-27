---
name: roblox-importacao
description: Explicar e conferir em que etapa um modelo da biblioteca 3D do +1 Respiração está entre o Blender e o Roblox: exportação FBX/GLB, reimportação no Blender, reconstrução local por EditableMesh (MODEL_LAB), importação pelo Studio (Import 3D), persistência e publicação, com a evidência que prova cada uma. Valida orientação, unidades, cor e pivô pela calibração CAL_Axes_A_001. Use em "os 36 FBX já estão dentro do Roblox?", "dá para importar a casa?", "publica tudo agora". Upload e publicação não estão autorizados (DEC-008).
---
# Importação: do Blender ao Studio

## Seis etapas, seis provas
| Etapa | Prova de concluída | Estado atual (DEC-008) |
|---|---|---|
| 1. Exportação FBX/GLB | arquivo em `assets/models/exports/<ID>.fbx/.glb` | 36/36 |
| 2. Reimportação no Blender | manifesto `reimport.fbx/glb` com o mesmo tamanho e `checks.all_ok` | 36/36 |
| 3. Reconstrução local (EditableMesh) | MODEL_LAB: tamanho e pivô no Studio iguais ao JSON | 36/36 (Missão 02) |
| 4. Importação pelo Studio (Import 3D) | MeshPart com `MeshId` de asset + id registrado no manifesto | **0, não autorizada** |
| 5. Persistência | o modelo continua no place depois de salvar e reabrir | só `LabStatic`; a malha visual não persiste |
| 6. Publicação | asset/place publicado | **proibida sem o INK** |

**Por que 36 reconstruídas não são 36 importadas:** a reconstrução lê `*.rbxmesh.json` (os mesmos vértices) e cria malha efêmera no DataModel; não passa pelo leitor de FBX do Studio, por material ou cor por vértice do importador, por LOD nem pela moderação do upload, e não salva no arquivo. Ela prova geometria, escala, orientação, pivô, cores por papel e colisão, mas não prova o importador (`planejamento/INFRA_CLAUDE/02_MODELAGEM_3D/09_IMPORTACAO_ROBLOX.md`).

## Calibração `CAL_Axes_A_001` (fazer primeiro em qualquer importação)
Blender: Z cima, frente −Y; conversão `(x, y, z) → (−x, z, y)`; 1 unidade = 1 stud. Esperado no Roblox: tamanho **14,0 × 11,0 × 10,0** (X × Y × Z), pivô no centro da base (y = 0), braço da frente apontando para **−Z (LookVector)**, cores `calib_x/y/z` nos braços certos. Exportação FBX: Forward Z, Up Y, FBX Unit Scale. Teste automático: `TestRobloxConversion.test_calibration_axes` e `TestBlenderRoundTrip`.

## Passos ao responder
1. Separar a pergunta por etapa (tabela acima) e citar a prova de cada uma, sem misturar.
2. Conferir arquivos: `python .claude/skills/roblox-blender/scripts/modelos.py ver <ID>`.
3. Se o pedido exigir upload, Import 3D com envio ou publicação: **parar só essa operação**, dizer que não está autorizada (DEC-008: importação definitiva depois do controle visual e da amostra aprovada, Missões 05 e 08) e seguir com o resto.

## Quando houver autorização (futuro)
Import 3D com o FBX da calibração (World Forward = Front, World Up = Top) → medir → só depois os demais; registrar asset id no manifesto; testar persistência (salvar, fechar, reabrir). Celular e multijogador = TST-005.

## Limites
Não publicar, não enviar, não gastar créditos. Não declarar etapa 4/5/6 concluída sem a prova da tabela.
