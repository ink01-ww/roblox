---
name: roblox-blender
description: Localizar ou gerar modelos 3D da biblioteca própria do +1 Respiração (tools/blender/build.py, Blender + Python): achar uma variante que já existe no catálogo e conferir seus arquivos, escolher gerador, parâmetros e seed, gerar numa pasta isolada (--out) sem sobrescrever originais, e separar falha de geração, de validação e de renderização. Use em "me mostra a casa B", "gera uma calibração numa pasta temporária", "faz uma variante do torii". Não serve para auditar modelo de terceiros (roblox-auditoria-modelos) nem para revisar números de um modelo pronto (roblox-geometria).
---
# Blender: localizar e gerar modelos

Objetivo: reaproveitar o que existe e gerar só em saída isolada, com prova de que o arquivo saiu certo.

## Encaminhar
`roblox-geometria` (triângulos, colisão, orçamento) · `roblox-arquitetura-japonesa` (escala e composição de construções) · `roblox-procedural` (distribuição) · `roblox-importacao` (levar ao Studio) · `roblox-model-lab` (ver no Studio).

## 1. Localizar antes de gerar (só leitura)
- `python .claude/skills/roblox-blender/scripts/modelos.py buscar <texto>` → ID, gerador, seed, triângulos, tamanho, status.
- `python .claude/skills/roblox-blender/scripts/modelos.py ver <ID>` → parâmetros e cada arquivo (`blend`, `fbx`, `glb`, 3 prévias, `rbxmesh`) com `ok`/`FALTA`.
- Visual: `assets/models/catalog/index.html` (navegador) ou `assets/models/catalog/CATALOGO.md`. Prévias em `assets/models/previews/<ID>_persp|front|side.jpg` (abrir só a necessária).
- Geradores e parâmetros aceitos: `python tools/blender/build.py --list`; presets em `tools/blender/presets/demo_set.json`.

## 2. Gerar (só se nada servir)
1. `python tools/blender/build.py --help` (as opções podem ter mudado).
2. Ensaio sem Blender: `python tools/blender/build.py <gerador|ID> [--seed N] [--param k=v] [--palette p] [--detail low|medium|high] --dry-run`.
3. Gerar **sempre com `--out <pasta temporária>`** (ex.: o scratchpad da sessão). Sem `--out` a saída vai para `assets/models` e sobrescreveria originais. **Nunca `--overwrite` por padrão**; código 3 = arquivo já existe, e isso é proteção, não erro a contornar.
4. Conferir: `python .claude/skills/roblox-blender/scripts/modelos.py ver <ID> --assets <pasta>` (todos `ok`, `checks.all_ok=True`).
5. Levar para `assets/models` só com pedido explícito do INK (DEC-008: protótipos; nada vai para o jogo).

## Diagnóstico pelo código de saída
| Código | Significa | Onde olhar |
|---|---|---|
| 0 | ok | manifesto `checks` |
| 1 | erro de **geração/validação** em Python (parâmetro fora da faixa, malha degenerada, normais invertidas, acima do limite de triângulos) | mensagem; `tools/blender/lib/validate.py` |
| 2 | argumento inválido | `--help`, `--list` |
| 3 | arquivo já existe | usar `--out` novo |
| 4 | Blender não encontrado | `--blender <caminho>`; Blender 5.3.1 |
| 5 | falha **dentro do Blender** (exportação, reimportação ou **render** das prévias) | `<out>/logs/`; repetir com `--no-render` para separar render de exportação |

## Exemplos reais
- Calibração isolada: `python tools/blender/build.py CAL_Axes_A_001 --out <tmp> --quiet --no-render` → esperar código 0 e reimportação FBX com tamanho `[14.0, 10.0, 11.0]` (mesmo teste de `tools/blender/tests/test_library.py`, `TestBlenderRoundTrip`).
- Consulta da casa B sem gerar: `modelos.py ver JP_House_B_001` (gerador `japanese_house`, seed 202, 2.560 triângulos, 7 arquivos ok).

## Limites
Não editar geradores nem o catálogo sem tarefa para isso. `approved_by_user` fica `false` (só o INK aprova). Sem upload. Testes da biblioteca: `python -m unittest discover -s tools/blender/tests` (28; com Blender ~6 s; `BLENDER_TESTS=0` pula os de Blender e **grava em pastas temporárias**).

## Evidência
Comando executado + código de saída + saída do `modelos.py ver` mostrando os arquivos.

Detalhes: `memoria/tecnico/BLENDER_ROBLOX.md` · `planejamento/INFRA_CLAUDE/02_MODELAGEM_3D/02_PIPELINE.md` e `04_GERADORES.md`.
