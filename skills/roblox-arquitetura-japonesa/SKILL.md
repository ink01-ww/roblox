---
name: roblox-arquitetura-japonesa
description: Avaliar composição e escala das construções japonesas da biblioteca 3D do +1 Respiração (casa, dojô, pagode, santuário, torii, ponte): escolher o gerador certo, medir porta, beiral, escada e circulação em relação ao avatar (~5 studs), conferir se uma construção cabe num terreno da vila e separar o que é medida do que é decisão artística. Use em "essa porta do dojô cabe no avatar?", "confere se essa casa cabe na vila", "qual gerador uso para um portal?". Não fixa direção de arte, não reconstrói os 13 dojôs e não executa as melhorias da DEC-008.
---
# Arquitetura japonesa: composição e escala

## Encaminhar
Localizar ou gerar o modelo → `roblox-blender`. Triângulos, colisão e orçamento → `roblox-geometria`. Ver no Studio com personagem → `roblox-model-lab`. Paleta e estilo da vila → consultar `planejamento/DIRECAO_ARTISTICA.md` (só a seção pedida).

## Geradores (`python tools/blender/build.py --list` para os parâmetros)
| Precisa de | Gerador | Amostras |
|---|---|---|
| Casa | `japanese_house` (`roof` gable/hip/irimoya, `door` sliding/noren, `veranda`) | `JP_House_A/B/C_001` |
| Dojô | `dojo` (`element`, plataforma, escada, guarda-corpo) | `JP_Dojo_A_001` |
| Torre | `pagoda` | `JP_Pagoda_A_001` |
| Santuário | `shrine` (`porch`, lanternas guardiãs) | `JP_Shrine_A_001` |
| Portal | `torii` (curvo / reto) | `JP_Torii_A/B_001` |
| Travessia | `bridge` (arqueada) | `JP_Bridge_A_001` |

## O que dá para medir (fatos)
- Tamanho Roblox: `modelos.py ver <ID>` (X × Y altura × Z profundidade). Pivô no centro da base; frente = −Z.
- Avatar R15 ≈ 5 studs de altura (`tools/blender/lib/arch.py`). Porta: altura mínima `DOOR_MIN_H = 7` e `dh = min(max(7, 0,82 × altura da parede), altura − 0,8)`; largura = vão entre pilares − pilar.
- **Passagem real = colisão**, não malha: `modelos.py colisao <ID>`. Caixa `COL_Body` sólida significa que ninguém entra, mesmo com a porta do tamanho certo.
- Exemplo medido (dojô A): parede 11 → porta 9,02 de altura × 5,0 de largura (vão 6 − pilar 1), cortina noren a partir de 7,02 acima da plataforma: **cabe visualmente**; mas `COL_Body` 36×26×11 é sólida, então **o avatar não entra** (porta decorativa). Se deve entrar é decisão de design: registrar e perguntar, não mudar o gerador.
- Caber na vila: comparar a pegada X × Z (mais beiral e escada) com o terreno; deixar ≥ 4 studs de circulação (dois avatares lado a lado) e conferir a escada (`COL_Stairs`) na frente.

## O que depende de avaliação artística (não decidir)
Silhueta, proporção de telhado, ritmo da fachada, ornamentos, cores. Descrever o que se vê na prévia (`assets/models/previews/<ID>_front.jpg`) e apontar o parâmetro relacionado (ex.: `roof_rise`, `overhang`, `upturn`), sem aprovar.

## Passos
1. Identificar a amostra (`modelos.py buscar dojo`).
2. Medir: tamanho, colisão, porta/escada pela fórmula ou nos dados `assets/models/exports/<ID>.rbxmesh.json`.
3. Se precisar de prova no motor, pedir/usar o MODEL_LAB (personagem na porta; captura já existente: `prints/modelagem/02_model_lab/14_play_casaB_personagem_na_porta.jpg`).
4. Registrar: medida, conclusão (cabe / não cabe / bloqueado pela colisão) e o que fica para o INK.

## Guia visual (Missão 06, proposta)
Antes de opinar sobre estilo, consultar `planejamento/INFRA_CLAUDE/06_IDENTIDADE_VISUAL/GUIA_VISUAL.md`: §1 (princípios P1 silhueta e P3 estrutura × preenchimento; o que preservar no pagode, dojô e ponte), §3 (entradas medidas 4,4–5,1 × 6,7–9,0 studs; faixas recomendadas; o que **não** está calibrado) e §4 (papel de cada material). Variantes de telhado por bairro em `estilo/tema_v1.json` são **propostas**, não aprovadas: citar como tal. Medidas por construção: `evidencias/proporcoes.json`.

## Limites
Não reconstruir os 13 dojôs nem mexer na vila (produção parada; 00.1B pausada). Melhorias de telhados, fachadas, entradas e ornamentos = **ASSET-002, bloqueada até as Missões 05/06**.

## Evidência
Números com a origem (manifesto, fórmula do `arch.py` ou medição no lab) e a separação medida × avaliação.
