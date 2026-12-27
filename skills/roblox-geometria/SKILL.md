---
name: roblox-geometria
description: Revisar a geometria dos modelos próprios da biblioteca 3D do +1 Respiração pelos manifestos: triângulos e orçamento, dimensões, pivô, materiais, caixas de colisão, normais e faces defeituosas, considerando distância de observação e número de instâncias. Use em "as pedras têm poucos triângulos?", "por que o personagem atravessa a pedra (ou outro modelo da biblioteca)?", "a colisão está menor que o modelo", "o pagode está pesado?". Pedra, árvore, casa ou objeto = modelos NAT_/JP_/DEC_ da biblioteca, salvo se o pedido citar inimigo ou fase. Para modelo de terceiros use roblox-auditoria-modelos; para gerar use roblox-blender.
---
# Geometria: revisão de modelos próprios

## Diferença da auditoria
`roblox-auditoria-modelos` = conteúdo **externo** (scripts escondidos, licença, quarentena). Esta = modelos **gerados por nós**, com manifesto e testes.

## Ferramenta
`python .claude/skills/roblox-blender/scripts/modelos.py ver|comparar|colisao <ID...>` (só leitura; manifestos em `assets/models/manifests/`).

## O que o manifesto já prova (`checks`)
`geometry_ok` (sem vértice inválido, face degenerada ou peça fechada com normais invertidas; ver `tools/blender/lib/validate.py`), `under_roblox_tri_limit`, `budget_ok`, `blender_size_matches_python`, `blender_tris_match_python`, `pivot_on_ground`, `pivot_in_footprint`, reimportação FBX/GLB com o mesmo tamanho. Avisos (não bloqueiam): faces duplicadas, peças abertas (`stats.open_pieces`).

## O que exige inspeção a mais
Normais em peças abertas, faces internas escondidas, z-fighting com o chão (lição LES-029: base coplanar pisca; a montanha usa `base_sink`), escala relativa a outros objetos da cena, aparência sombreada. Isso só aparece no MODEL_LAB ou na prévia, não no número.

## Orçamento (regra do INK, DEC-008)
Pelo tamanho, distância de observação, importância visual e número de instâncias. **Pedra pequena com 128 triângulos é aceita; nunca aumentar geometria só para atingir uma faixa** (a faixa 500–1.500 do CLAUDE.md é referência para pedra importada em destaque, não piso). Exemplo real (`modelos.py comparar`):
| Modelo | Tri | Tamanho Roblox | Tri/100 st³ | Leitura |
|---|---|---|---|---|
| `NAT_Rock_A_001` | 128 | 6,3 × 4,1 × 5,5 | 88 | pequena e de cena: adequada; dezenas de cópias custam pouco |
| `JP_Pagoda_A_001` | 12.444 | 26,6 × 53,3 × 29,9 | 29 | marco único, visto de longe; orçamento 4.000–18.000, ok. Muitas cópias pediriam LOD |
Custo total = triângulos × instâncias. Somar antes de espalhar (`roblox-procedural`).

## "O personagem atravessa a pedra"
A malha visual tem `CanCollide=false`; quem colide são as caixas `COL_*`. Conferir `modelos.py colisao <ID>` contra o tamanho. Caso real (Missão 02): a caixa cobria ~75% e o personagem entrava na pedra; o gerador passou a usar os limites reais a 85% (`tools/blender/lib/generators.py`); no lab, Rock D parou a −4,42 contra a face em −4,50 (`prints/modelagem/02_model_lab/11_…` e `12_…`). Se ainda atravessa: no Studio, conferir se as Parts de colisão existem e têm `CanCollide=true`.

## Limites
- Não mudar gerador sem tarefa; melhorias artísticas = ASSET-002 (bloqueada).
- **FPS do Studio no PC não prova desempenho em celular** (o Studio limita a 60). Medida em aparelho = TST-005, pendente.
- Estatística do arquivo (triângulos, MB de malha) ≠ medição em dispositivo.

## Evidência
Saída do `modelos.py` + conclusão por modelo (ok / revisar / precisa de lab) com o motivo.
