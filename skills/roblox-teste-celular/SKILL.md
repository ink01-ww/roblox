---
name: roblox-teste-celular
description: Testar o +1 Respiração para celular e tablet: botões de toque, HUD sobre o botão de pular/joystick, legibilidade, área segura e tempo até a primeira ação.
---
# Teste para celular

## Trocar o aparelho
`game:GetService("StudioDeviceSimulatorService"):SetDeviceAsync("iphone_14")` (também `"ipad_pro_M5_13in"`, `"hd_1080"`). Com o emulador ligado, os cliques do `user_mouse_input` caem no elemento errado: usar o emulador só para prints e medidas (AbsoluteSize/AbsolutePosition) e acionar o jogo pelos remotes. Testar pelo menos celular pequeno e tablet.

## Fluxo
1. `list_roblox_studios`; `start_stop_play`.
2. Trocar o aparelho; `screen_capture` (se travar, sem `camera_position`; janela do Studio não pode estar coberta).
3. Medir a UI via `execute_luau` (AbsolutePosition fica abaixo da barra do topo, ~58 px no celular).
4. Acionar ações pelos remotes. Para saídas longas, `LogService:GetLogHistory()`.

## Checklist
- Primeira ação em 10–30 s.
- Botões grandes e separados; nada sobre o pular nem o joystick.
- Toque faz o mesmo que o teclado; nada exige teclado.
- Texto legível; chat do Roblox rouba cliques no canto superior esquerdo.
- Desempenho suave na área inicial.

## Entregar
Aparelhos testados, tempo até a primeira ação, problemas e correções de maior impacto. Atualizar ESTADO_DO_PROJETO.md.
