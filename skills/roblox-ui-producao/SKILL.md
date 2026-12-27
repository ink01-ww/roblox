---
name: roblox-ui-producao
description: Criar ou alterar telas e componentes de interface do +1 Respiração com a biblioteca isolada tools/ui_lab (tema, Botao, Janela, Cartao, Abas, Grade, Avisos, PainelEstado, Modal, Navegacao, Layout), com dados fictícios, testes em memória no Studio e vitrine. Use em "crie uma aba com inventário vazio", "faz um botão de fundir que não clica duas vezes", "monta uma tela de loja de teste", "adiciona um estado de erro com tentar de novo", "quantas colunas cabem no celular?", "como ligar a tela nova ao jogo?". Não revisa por fotos (roblox-revisao-visual), não testa toque no aparelho (roblox-teste-celular) e não integra no jogo sem decisão do INK (04_MIGRACAO.md).
---
# UI de produção com o UI_LAB (Missão 07)

Biblioteca: `tools/ui_lab` (README, versão em `VERSAO`). Contratos: `planejamento/INFRA_CLAUDE/07_INTERFACES/02_CONTRATOS.md`.
Guia por família (quando usar e quando não usar): `.../05_GUIA_COMPONENTES.md`. Mapa da UI atual: `.../01_MAPA_UI.md`.

## Qual skill usar
| Pedido | Skill |
|---|---|
| **Criar** tela/componente, mudar comportamento, estados, layout calculado | esta |
| **Revisar** por imagem (alinhamento, contraste visto, "está feio") | `roblox-revisao-visual` |
| **Testar no celular** (toque real, Device Simulator, pulo/joystick no Play) | `roblox-teste-celular` |
| **Integrar** no jogo (adaptador, remote, `sync/`) | esta, mas **só o plano**: `04_MIGRACAO.md`; aplicar exige decisão do INK |
| Remote novo ou valor ganho/gasto | `roblox-seguranca-economia` antes |
| Escolher o Studio | `roblox-studio-mcp` antes de qualquer `execute_luau` |

## Regras
- Trabalhe em `tools/ui_lab/src`, nunca em `sync/` (o UI_LAB não está no jogo). Não rode `UIBuilder.Build`. Não renomeie nada do `MainHUD`.
- Componha os componentes existentes antes de criar um novo; um novo segue o contrato `criar/root/refs/update/destroy` e põe tudo o que cria na `h.limpeza`.
- `update` não recria objetos (foco e rolagem ficam). Para limpar um campo, passe `false`, porque `nil` não chega ao `update`.
- Cores, fontes, tamanhos e tempos vêm do `Tema` (papéis semânticos). Estado nunca só por cor: texto ou marca junto.
- Toque ≥ 44 px (`tema.toqueMinimo`). Nada essencial só no hover. Uma ação por ativação (`Base.ligarAtivacao`).
- Dados só de `src/demo/Dados.luau` (fictícios). Telas emitem **intenção** por callback; não chamam remotes, DataStore, Marketplace nem Teleport.
- `require` só no formato `require(script.Parent.Nome)` (o empacotador depende disso; nomes de módulo únicos).

## Fluxo
1. Ler o guia da família e o contrato. Escrever ou alterar o módulo.
2. Escrever o teste em `tools/ui_lab/testes/Teste*.luau` (`ctx.tela()`, `ctx.igual`, `ctx.verdade`, `ctx.medida`; relógio falso para cliques).
3. `cd tools/ui_lab && ~/.rokit/bin/selene.exe src testes vitrine` (0 erros).
4. `python tools/ui_lab/ferramentas/empacotar.py --bundle <scratchpad>/b.luau` e enviar **o conteúdo exato** ao Studio (`execute_luau`, Edit). Conferir `falhas = []`, `datamodel.antes == depois`, `limpeza.antes == depois`. Custo: ~30k tokens por execução, então revise antes e rode uma vez.
5. Guardar o JSON em `planejamento/INFRA_CLAUDE/07_INTERFACES/evidencias/` com o sha do bundle. Mudou código depois? O validador acusa: rode de novo.
6. Ver de verdade: `--rbxmx tools/ui_lab/build/UILab.rbxmx`, montar **numa cópia vazia** (README) e dar Play. Sem ambiente vazio aberto: registrar como pendente; nunca montar na produção nem no MODEL_LAB.

## Exemplos
- **"Crie uma aba com inventário vazio"** → Janela + Abas + PainelEstado(`vazio`) + Grade (código pronto em `05_GUIA_COMPONENTES.md`); teste: abas trocam, painel some quando chegam itens, `destroy` volta `Limpeza.ativos()` ao valor anterior.
- **"Botão FUNDIR não pode disparar duas vezes"** → `Botao` já recusa duplo/ocupado; use `ocupado = true` enquanto espera e `textoIndisponivel = "FALTAM n"`.
- **"Lista com 500 mascotes travando?"** → `Grade` reusa células; meça com `ctx.medida` (200 grupos ≈ 57 ms e 5.576 objetos no Studio) antes de pensar em virtualização.
- **"Cabe no celular?"** → `Layout.calcular(Vector2.new(667, 375), "toque")`; tabela em `03_MATRIZ_DISPOSITIVOS.md`. O cálculo não substitui o Device Simulator (`roblox-teste-celular`).

## Limites
Sem aprovação artística em nome do INK (tema `proposta_06` é variante, não decisão). O Play da vitrine e o toque real ficam pendentes até haver ambiente vazio.
