---
name: roblox-revisao-visual
description: Revisão e controle de qualidade visual do +1 Respiração por imagens (prévias do Blender, capturas do Studio): revisar um modelo, construção, encosta ou fachada, comparar duas fotos ou versões (antes/depois, mesma câmera?), dizer o que parece artificial, priorizar defeitos, separar luz de material, dizer o que uma imagem prova ou não (colisão, desempenho) e gerar a galeria local de revisão (tools/visual_review). Use em "revise o dojô pela câmera do jogador", "compara essas duas fotos do pagode", "o que parece artificial nessa encosta?", "quais defeitos dessa fachada corrigir primeiro?", "a neve está cinza pela luz ou pelo material?", "essas imagens provam que a colisão melhorou?", "o penhasco está estranho". Não executa as melhorias da ASSET-002, não testa toque no celular (roblox-teste-celular), não escolhe o Studio (roblox-studio-mcp) e não gera modelos (roblox-blender).
---
# Revisão visual (processo da Missão 05)

Manual completo: `planejamento/INFRA_CLAUDE/05_QUALIDADE_VISUAL/01_OPERACAO.md`. Dados: `planejamento/INFRA_CLAUDE/05_QUALIDADE_VISUAL/revisao/` (`evidencias.json` liga captura → IDs; `fichas.json` gerado por `montar_fichas.py`; `anotacoes_humanas.json` só o INK escreve; `metricas_malha.json`). Galeria: `.../05_QUALIDADE_VISUAL/galeria/galeria.html`.

## Encaminhar (não é desta skill)
Toque, HUD sobre o pulo, área segura → `roblox-teste-celular`. Qual Studio/lab usar → `roblox-studio-mcp` (depois `roblox-model-lab`). Gerar ou regerar modelo → `roblox-blender`. Números de malha e caixa de colisão → `roblox-geometria`. Porta × avatar → `roblox-arquitetura-japonesa`. Modelo de terceiros → `roblox-auditoria-modelos`. "Onde paramos?" → HANDOFF / `/fila estado`.

## 1. Evidência antes de opinião
- Procure primeiro na galeria/`relatorio.json` (fichas, achados VQ-NNN, pendências) e no registro de capturas. Abra só as imagens da pergunta.
- Estados separados, nunca deduzidos um do outro: prévia Blender · Studio Edit (medido/visto) · Play (montado em lote/visto/teste físico individual) · importação FBX/GLB (nunca feita) · aparelho · aprovação do INK.
- O que uma imagem NÃO prova: colisão (precisa de medição no Play), ausência de piscar (precisa de movimento), desempenho em celular (FPS do Studio no PC é teto 60), melhoria entre fotos com câmera ou luz diferentes.
- Captura compartilhada (vários modelos) não é teste individual. Identificação incerta não conta como "visto".

## 2. Comparar duas imagens
Mesma câmera **e** mesma luz comprovadas → comparação direta. "Parece igual"/metadado ausente → **qualitativa com ressalva**. Diga se a correção é visual ou física (ex.: pedra D 75%→85% é física; a foto não prova). Diferença de pixels não é melhoria.

## 3. Ficha e achado
- Critérios por família: arquitetura (silhueta a distância, proporção do avatar, entrada, beirais/pilares, fundação, profundidade, portas/rotas) · natureza (repetição, copas, distribuição, inclinação, contato com o solo, transição de cor, escala) · terreno (perfil, estratos, base, piscar, neve, repetição mecânica) · decoração (função, apoio, escala, contraste, iluminação) · comum (experiência do jogador, desempenho).
- Situação: verificado · problema · inconclusivo · não aplicável. "Verificado" exige imagem; só metadados → inconclusivo.
- Achado: modelos, evidência, região, observação concreta, impacto, gravidade (bloqueante = impede uso/circulação; alta = prejudica leitura/função; média = inconsistência perceptível; baixa = acabamento), hipótese + confiança, origem no código, sugestão, o que preservar, reteste. **Preferência artística** marcada como tal. Agrupe por gerador.
- Métrica ajuda a localizar e retestar (`medir_malha.py`: faces coplanares com o chão, % de neve/musgo no topo, paredes verticais, camadas), não substitui a imagem.

## 4. Comandos (testados; aceitam caminhos com espaço)
```
python tools/visual_review/revisao.py gerar --dados planejamento/INFRA_CLAUDE/05_QUALIDADE_VISUAL/revisao --saida planejamento/INFRA_CLAUDE/05_QUALIDADE_VISUAL/galeria [--ids A,B] [--categoria terreno] [--copiar-imagens]
python tools/visual_review/validar.py --etapa todas --dados .../revisao --galeria .../galeria
python tools/visual_review/medir_malha.py --saida .../revisao/metricas_malha.json [--ids A]
python planejamento/INFRA_CLAUDE/05_QUALIDADE_VISUAL/revisao/montar_fichas.py   # depois de editar fichas
```
Nova evidência: salvar em `prints/<área>/NN_assunto_antes|depois.jpg` (nunca sobrescrever), registrar em `evidencias.json` (IDs certos × incertos, câmera, modo, versão), regenerar e validar. Filtro pela URL: `galeria.html#aba=achados&fam=terreno&grav=alta`.

## 5. Captura nova (só no MODEL_LAB)
Só com o lab identificado (`roblox-studio-mcp`: placeId 0, `persistedToCloud` false, `game.Name`). Sem lab aberto e montado: continuar com as evidências existentes e registrar o bloqueio; não reconstruir, não usar a produção. Construção principal: frontal, três quartos, altura do jogador, distância de aproximação; pares com o mesmo enquadramento; anotar câmera, FOV, luz, modo.

## Limites
ASSET-002 (penhascos, montanha, neve, lanternas, bambu, cerejeiras, pinheiros/arbustos, materiais e detalhes) só recebe diagnóstico e recomendação até a Missão 06 autorizar: identificar o achado VQ-NNN e **não editar** geradores. Nunca marcar aprovação em nome do INK (`approved_by_user` fica false). Interface: diagnosticar onde mora (`sync/ServerStorage_Tools/Tools/UIBuilder.luau`, `Client/Menus.luau`); biblioteca de UI é da Missão 07.
