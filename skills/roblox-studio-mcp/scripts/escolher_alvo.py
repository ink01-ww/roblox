"""Decide a instância do Studio a partir da saída do list_roblox_studios (JSON na entrada padrão ou em arquivo).

Uso:  python escolher_alvo.py --alvo lab        < lista.json
      python escolher_alvo.py --alvo producao   lista.json
      python escolher_alvo.py --alvo lab lista.json --interno "MODEL_LAB.rbxlx | 0"   (confere a 2ª leitura)
      python escolher_alvo.py --alvo ui_lab lista.json --interno "Place1 | 0 | vazio"   (cópia vazia para a vitrine)
Saída: uma linha "DECISAO: ..." e o código de saída
  0 = alvo único e consistente (ainda exige a 2ª leitura interna antes de escrever; não é autorização para agir)
  1 = nenhum alvo (Studio fechado, sem place, ou alvo não aberto)
  2 = ambíguo (dois candidatos válidos)
  3 = entrada inválida (não é JSON, sem lista 'studios')
  4 = dados incompletos ou contraditórios (campo ausente/de tipo errado, id duplicado, identidade interna diferente)
Só classifica; não conecta em nada. Códigos 1–4: nenhuma escrita no Studio.

Formato real observado (MCP do Studio 0.751, 26/12/2026):
  produção: {"id": "<uuid>", "mode": "Edit", "name": "Jogo experimental (placeId: 79023603872426)",
             "persistedToCloud": true, "placeId": 79023603872426, "universeId": 10775613994, "state": "..."}
  lab:      {"file": "MODEL_LAB.rbxlx", "id": "<uuid>", "mode": "Edit", "name": "MODEL_LAB.rbxlx",
             "persistedToCloud": false, "state": "..."}           ← SEM o campo placeId (arquivo local)
Por isso, no lab, placeId ausente é o formato normal; se vier, tem de ser o inteiro 0. A prova do 0 é a
2ª leitura interna (game.PlaceId), obrigatória antes de qualquer escrita.

UI_LAB (TST-006): place novo, não salvo e não publicado, só para a vitrine do tools/ui_lab:
  {"id": "<uuid>", "mode": "Edit", "name": "Place1", "persistedToCloud": false}   ← sem file e sem placeId
  Não pode parecer lab nem produção. A produção também se chama "Place1" por dentro, por isso a 2ª leitura
  exige PlaceId 0 e um 3º campo: "vazio" (só Camera/Terrain/Baseplate/SpawnLocation, antes de montar) ou
  "UI_LAB" (atributo UI_LAB=true no Workspace, gravado pelo Claude na montagem)."""
from __future__ import annotations

import argparse
import json
import re
import sys

PRODUCAO_PLACE_ID = 79023603872426
LAB_FILE = "MODEL_LAB.rbxlx"
MODOS_OK = ("Edit",)  # nesta fase só Edit; Play/Run exigem parar antes de qualquer escrita
ID_RE = re.compile(r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$")


def inteiro(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


def parece_lab(s: dict) -> bool:
    texto = f"{s.get('file', '')} {s.get('name', '')}".lower()
    return "model_lab" in texto or "modellab" in texto or "model lab" in texto


def parece_producao(s: dict) -> bool:
    return str(PRODUCAO_PLACE_ID) in f"{s.get('placeId', '')} {s.get('name', '')}" or "jogo experimental" in str(s.get("name", "")).lower()


def checar_lab(s: dict) -> list[str]:
    p = []
    if s.get("file") != LAB_FILE:
        p.append(f"file={s.get('file')!r} (esperado {LAB_FILE!r} exato)")
    if "persistedToCloud" not in s:
        p.append("persistedToCloud ausente")
    elif s["persistedToCloud"] is not False:
        p.append(f"persistedToCloud={s['persistedToCloud']!r} (esperado o booleano false)")
    if "placeId" in s and not (inteiro(s["placeId"]) and s["placeId"] == 0):
        p.append(f"placeId={s['placeId']!r} (num lab local, ausente ou o inteiro 0)")
    return p


def checar_producao(s: dict) -> list[str]:
    p = []
    if not (inteiro(s.get("placeId")) and s.get("placeId") == PRODUCAO_PLACE_ID):
        p.append(f"placeId={s.get('placeId')!r} (esperado o inteiro {PRODUCAO_PLACE_ID})")
    if s.get("persistedToCloud") is not True:
        p.append(f"persistedToCloud={s.get('persistedToCloud')!r} (esperado o booleano true)")
    if "file" in s:
        p.append(f"file={s['file']!r} (produção não é arquivo local)")
    return p


def parece_ui_lab(s: dict) -> bool:
    return not parece_lab(s) and not parece_producao(s) and "file" not in s and "placeId" not in s


def checar_ui_lab(s: dict) -> list[str]:
    p = []
    if "persistedToCloud" not in s:
        p.append("persistedToCloud ausente")
    elif s["persistedToCloud"] is not False:
        p.append(f"persistedToCloud={s['persistedToCloud']!r} (esperado o booleano false)")
    if "universeId" in s:
        p.append("universeId presente (place publicado não serve de UI_LAB)")
    return p


def checar_comum(s: dict) -> list[str]:
    p = []
    if not isinstance(s.get("id"), str) or not ID_RE.match(s["id"]):
        p.append(f"id={s.get('id')!r} inválido")
    if s.get("mode") not in MODOS_OK:
        p.append(f"mode={s.get('mode')!r} (esperado {' ou '.join(MODOS_OK)})")
    return p


def interno_confere(alvo: str, texto: str) -> bool:
    partes = [x.strip() for x in texto.split("|")]
    if len(partes) < 2:
        return False
    nome, pid = partes[0], partes[1]
    if alvo == "lab":
        return nome == LAB_FILE and pid == "0"
    if alvo == "ui_lab":
        return len(partes) >= 3 and nome != LAB_FILE and pid == "0" and partes[2] in ("vazio", "UI_LAB")
    return pid == str(PRODUCAO_PLACE_ID)


def classificar(dados, alvo: str, interno: str | None = None) -> tuple[int, str]:
    if not isinstance(dados, dict) or not isinstance(dados.get("studios"), list):
        return 3, "entrada sem a lista 'studios'"
    studios = dados["studios"]
    if not studios:
        return 1, "nenhuma instância: Studio fechado ou MCP desligado. Pedir ao INK para abrir; seguir só local."
    if not all(isinstance(s, dict) for s in studios):
        return 3, "item da lista que não é objeto"
    ids = [s.get("id") for s in studios if isinstance(s.get("id"), str)]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        return 4, f"id de instância repetido {dup}: lista contraditória. Nenhuma escrita; listar de novo."
    disponiveis = [s for s in studios if s.get("mode") not in (None, "Unavailable")]
    if not disponiveis:
        return 1, f"{len(studios)} instância(s) sem place aberto. open_place só se a tarefa autorizar."
    parece = {"lab": parece_lab, "producao": parece_producao, "ui_lab": parece_ui_lab}[alvo]
    checar = {"lab": checar_lab, "producao": checar_producao, "ui_lab": checar_ui_lab}[alvo]
    candidatos = [s for s in disponiveis if parece(s)]
    validos, ruins = [], []
    for s in candidatos:
        probs = checar_comum(s) + checar(s)
        (ruins if probs else validos).append((s, probs))
    if len(validos) > 1:
        return 2, f"{len(validos)} instâncias válidas para {alvo}: ambíguo. Nenhuma escrita; perguntar ao INK."
    if ruins:
        detalhes = " | ".join(f"{s.get('id')}: {', '.join(p)}" for s, p in ruins)
        return 4, f"candidato a {alvo} com dados incompletos ou contraditórios ({detalhes}). Nenhuma escrita; confirmar com o INK."
    if not validos:
        nomes = ", ".join(str(s.get("name")) for s in disponiveis)
        return 1, f"alvo {alvo} não está aberto (abertos: {nomes}). Não usar outro por semelhança."
    s = validos[0][0]
    if interno is not None:
        if not interno_confere(alvo, interno):
            return 4, f"2ª leitura interna {interno!r} não confere com {alvo} ({s['id']}). Nenhuma escrita; listar de novo."
        return 0, f"alvo {alvo} = {s['id']} ({s.get('name')}); 2ª leitura interna confere. Identidade ok (agir ainda depende da tarefa autorizada)."
    return 0, (f"alvo {alvo} = {s['id']} ({s.get('name')}). Antes de escrever: 2ª leitura interna "
               f"(game.Name | game.PlaceId) e repetir após reconexão ou troca de place. Identidade não é autorização.")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--alvo", choices=["lab", "producao", "ui_lab"], required=True)
    ap.add_argument("arquivo", nargs="?")
    ap.add_argument("--interno", help="saída da 2ª leitura no Studio, ex.: 'MODEL_LAB.rbxlx | 0'")
    a = ap.parse_args(argv)
    try:
        texto = open(a.arquivo, encoding="utf-8").read() if a.arquivo else sys.stdin.read()
        dados = json.loads(texto)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as ex:
        print(f"DECISAO: entrada inválida ({ex})")
        return 3
    codigo, msg = classificar(dados, a.alvo, a.interno)
    print(f"DECISAO: {msg}")
    return codigo


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
