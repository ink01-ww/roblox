"""Testes simulados do escolher_alvo.py (Missão 04). Rodar: python -m unittest discover -s .claude/skills/roblox-studio-mcp/scripts -v"""
from __future__ import annotations

import copy
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from escolher_alvo import classificar  # noqa: E402

# formato real (list_roblox_studios, 26/12/2026), sem o campo "state"
PROD = {"id": "53ad3d7e-346f-4804-92bd-7a0cfb4058e2", "mode": "Edit", "name": "Jogo experimental (placeId: 79023603872426)",
        "persistedToCloud": True, "placeId": 79023603872426, "universeId": 10775613994}
LAB = {"file": "MODEL_LAB.rbxlx", "id": "a6649407-db6a-4f4d-8fcc-9148f49d1d75", "mode": "Edit",
       "name": "MODEL_LAB.rbxlx", "persistedToCloud": False}


def lab(**mud):
    s = copy.deepcopy(LAB)
    for k, v in mud.items():
        if v is ...:
            s.pop(k, None)
        else:
            s[k] = v
    return s


def c(studios, alvo="lab", interno=None):
    return classificar({"studios": studios}, alvo, interno)[0]


class TestEscolherAlvo(unittest.TestCase):
    def test_zero_instancias(self):
        self.assertEqual(c([]), 1)

    def test_instancia_indisponivel(self):
        self.assertEqual(c([{"id": "x", "mode": "Unavailable", "name": ""}]), 1)

    def test_lab_unico(self):
        self.assertEqual(c([LAB]), 0)

    def test_producao_isolada(self):
        self.assertEqual(c([PROD], "producao"), 0)
        self.assertEqual(c([PROD], "lab"), 1)

    def test_ambos_em_ordens_diferentes(self):
        for ordem in ([PROD, LAB], [LAB, PROD]):
            self.assertEqual(c(ordem, "lab"), 0)
            self.assertEqual(c(ordem, "producao"), 0)
            self.assertIn(LAB["id"], classificar({"studios": ordem}, "lab")[1])

    def test_dois_labs(self):
        outro = lab(id="b6649407-db6a-4f4d-8fcc-9148f49d1d75")
        self.assertEqual(c([LAB, outro]), 2)

    def test_nome_parecido(self):
        self.assertEqual(c([lab(file="MODEL_LAB (1).rbxlx", name="MODEL_LAB (1).rbxlx")]), 4)
        self.assertEqual(c([lab(file="model_lab.rbxlx")]), 4)

    def test_placeid_errado_ou_tipo_errado(self):
        self.assertEqual(c([lab(placeId=79023603872426)]), 4)  # achado do ChatGPT
        self.assertEqual(c([lab(placeId=5)]), 4)
        self.assertEqual(c([lab(placeId=False)]), 4)  # booleano no lugar do número
        self.assertEqual(c([lab(placeId="0")]), 4)
        self.assertEqual(c([lab(placeId=None)]), 4)
        self.assertEqual(c([lab(placeId=0)]), 0)  # inteiro 0 explícito é válido
        self.assertEqual(c([lab(placeId=...)]), 0)  # ausente = formato real do lab local

    def test_persisted_ausente_ou_invalido(self):
        self.assertEqual(c([lab(persistedToCloud=...)]), 4)  # achado do ChatGPT
        self.assertEqual(c([lab(persistedToCloud="false")]), 4)
        self.assertEqual(c([lab(persistedToCloud=None)]), 4)
        self.assertEqual(c([lab(persistedToCloud=0)]), 4)
        self.assertEqual(c([lab(persistedToCloud=True)]), 4)

    def test_id_ausente_invalido_duplicado(self):
        self.assertEqual(c([lab(id=...)]), 4)
        self.assertEqual(c([lab(id="")]), 4)
        self.assertEqual(c([lab(id=123)]), 4)
        dup = copy.deepcopy(PROD)
        dup["id"] = LAB["id"]
        self.assertEqual(c([LAB, dup]), 4)

    def test_modo_inadequado(self):
        self.assertEqual(c([lab(mode="Play")]), 4)
        self.assertEqual(c([lab(mode=...)]), 1)  # sem modo = indisponível

    def test_producao_contraditoria(self):
        p = copy.deepcopy(PROD)
        p["persistedToCloud"] = False
        self.assertEqual(c([p], "producao"), 4)
        p = copy.deepcopy(PROD)
        p["placeId"] = "79023603872426"
        self.assertEqual(c([p], "producao"), 4)
        self.assertEqual(c([LAB, p], "lab"), 0)  # produção com defeito não atrapalha o lab válido

    def test_lista_malformada(self):
        self.assertEqual(classificar([], "lab")[0], 3)
        self.assertEqual(classificar({"studios": "x"}, "lab")[0], 3)
        self.assertEqual(classificar({"studios": [1, 2]}, "lab")[0], 3)
        self.assertEqual(classificar({}, "lab")[0], 3)

    def test_identidade_interna(self):
        self.assertEqual(c([PROD, LAB], "lab", "MODEL_LAB.rbxlx | 0"), 0)
        self.assertEqual(c([PROD, LAB], "lab", "Jogo experimental | 79023603872426"), 4)
        self.assertEqual(c([PROD, LAB], "lab", "MODEL_LAB.rbxlx | 79023603872426"), 4)
        self.assertEqual(c([PROD, LAB], "producao", "Jogo experimental | 79023603872426"), 0)
        self.assertEqual(c([PROD, LAB], "producao", "MODEL_LAB.rbxlx | 0"), 4)

    def test_cli_entrada_invalida_sem_excecao(self):
        script = Path(__file__).resolve().parent / "escolher_alvo.py"
        r = subprocess.run([sys.executable, str(script), "--alvo", "lab"], input="nao json", capture_output=True,
                           text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 3)
        self.assertNotIn("Traceback", r.stderr)


UI = {"id": "bf663ea1-3bab-4fb1-9c98-b3e915d6a105", "mode": "Edit", "name": "Place1", "persistedToCloud": False}


class TestUiLab(unittest.TestCase):
    """Alvo ui_lab (TST-006): cópia vazia, sem file/placeId; a 2ª leitura exige PlaceId 0 e vazio/UI_LAB."""
    def test_tres_instancias_reais(self):
        self.assertEqual(c([PROD, LAB, UI], "ui_lab"), 0)
        self.assertEqual(c([PROD, LAB, UI], "lab"), 0)
        self.assertEqual(c([PROD, LAB, UI], "producao"), 0)

    def test_interno(self):
        self.assertEqual(c([PROD, LAB, UI], "ui_lab", "Place1 | 0 | vazio"), 0)
        self.assertEqual(c([PROD, LAB, UI], "ui_lab", "Place1 | 0 | UI_LAB"), 0)
        self.assertEqual(c([PROD, LAB, UI], "ui_lab", "Place1 | 79023603872426 | vazio"), 4)  # produção também é "Place1"
        self.assertEqual(c([PROD, LAB, UI], "ui_lab", "Place1 | 0"), 4)  # sem prova de vazio/marcador
        self.assertEqual(c([PROD, LAB, UI], "ui_lab", "MODEL_LAB.rbxlx | 0 | vazio"), 4)

    def test_duas_copias_vazias_ambiguo(self):
        outra = dict(UI, id="cf663ea1-3bab-4fb1-9c98-b3e915d6a105")
        self.assertEqual(c([PROD, UI, outra], "ui_lab"), 2)

    def test_publicado_ou_salvo_na_nuvem(self):
        self.assertEqual(c([dict(UI, persistedToCloud=True)], "ui_lab"), 4)
        self.assertEqual(c([dict(UI, universeId=1)], "ui_lab"), 4)
        u = dict(UI); u.pop("persistedToCloud")
        self.assertEqual(c([u], "ui_lab"), 4)

    def test_so_producao_aberta(self):
        self.assertEqual(c([PROD], "ui_lab"), 1)


if __name__ == "__main__":
    unittest.main()
