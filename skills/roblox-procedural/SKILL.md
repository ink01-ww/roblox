---
name: roblox-procedural
description: Distribuição procedural de modelos da biblioteca 3D do +1 Respiração (bosques, grupos de pedras, arbustos): regras de seed, densidade, espaçamento mínimo, exclusões e escala do módulo tools/blender/lib/scatter.py, como gerar layouts numa pasta temporária, comparar duas gerações (mesma seed = mesma distribuição), conferir sobreposição e testar amostra pequena antes de milhares. Use em "quero três bosques com a mesma distribuição", "espalha pedras sem cobrir o caminho". Não povoa o mapa de produção.
---
# Procedural: variantes e distribuição

## Encaminhar
Gerar o modelo em si → `roblox-blender`. Ver o bosque no Studio → `roblox-model-lab`. Desempenho com muitas cópias → `roblox-geometria`.

## O que existe (conferido no código)
- `tools/blender/lib/scatter.py` `scatter(rng, area, min_dist, density|count, exclusions, max_tries=30, edge_margin)`:
  área `("rect", w, d)` centrada na origem ou `("circle", r)`; `density` = pontos por 100 studs² (ignorada se vier `count`, máx. 5.000); `min_dist` entre pontos; exclusões `("circle", x, y, r)` e `("rect", x0, y0, x1, y1)`; `edge_margin` afasta da borda.
- Cada ponto = `(x, y, rotação 0–360°, escala 0,85–1,15)`. **Rotação e faixa de escala são fixas** (não configuráveis hoje).
- `tools/blender/lib/scatter_layout.py` `run(cfg, raiz)` (o `build.py --scatter` chama com `--out` ou `assets/models`): lê um JSON com `name`, `seed`, `area`, `layers` (`models`, `min_dist`, `density`/`count`, `edge_margin`, `keep_away` = distância das camadas anteriores) e `exclusions`. Grava `<raiz>/experiments/scatter_<name>.json` já no referencial do Roblox (`x_rbx = −x`, `z_rbx = y`).
- Determinismo: o rng sai de `seed + name + índice da camada`. Mesma seed, mesmo nome e mesmas regras dão o mesmo layout. Mudar o `name` muda o resultado.
- Exemplo real: `tools/blender/presets/scatter/bosque_demo.json` (seed 7, área 120×90, caminho de 16 studs e clareira livres) → `assets/models/experiments/scatter_bosque_demo.json` (67 instâncias).

## Isolamento
`python tools/blender/build.py --scatter <regras.json> --out <pasta temporária>` grava só `<pasta>/experiments/scatter_<name>.json` (corrigido na Missão 04; antes ignorava `--out`). Sem `--out` grava em `assets/models/experiments/` e **sobrescreve** o layout de mesmo nome: usar só com pedido. `name` aceita apenas letras, números, `_` e `-` (nome com pasta é recusado, código 2). Erro de gravação → código 1. Não grava log.

## Passos
1. Copiar o JSON de regras para a pasta temporária e ajustar (seed, densidade, exclusões).
2. Gerar com `build.py --scatter <cfg> --out <tmp>`. Para "três bosques iguais": gerar uma vez e **reusar o mesmo layout com deslocamentos diferentes** (mesma seed = mesma distribuição). Para três diferentes, mudar a seed.
3. Comparar duas gerações: os dois JSON devem ser idênticos byte a byte (`cmp` ou `filecmp`). Conferir sobreposição: nenhum par de pontos da mesma camada mais perto que `min_dist`, nenhum ponto dentro das exclusões (o teste `TestScatter.test_rules` faz isso).
4. Muitos objetos (milhares): rodar antes com `count` pequeno (20–50), olhar no MODEL_LAB e só então aumentar; registrar contagem, triângulos totais e tempo de montagem.

## Sugestões futuras (não existem; não prometer)
Faixa de escala e rotação configuráveis, inclinação do terreno, densidade por mapa de pintura, LOD por distância. Ficam para as missões de qualidade visual (05) ou para um pedido explícito.

## Limites
Não montar no mapa de produção nem em `sync/`. Não editar `scatter.py` sem tarefa. Sem upload.

## Evidência
Caminho do JSON gerado, número de instâncias e resultado da comparação (idêntico / diferente, menor distância medida).
