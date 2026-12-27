"""Consulta somente leitura dos modelos da biblioteca 3D (manifestos em assets/models/manifests/).

Uso (da raiz do projeto):
  python .claude/skills/roblox-blender/scripts/modelos.py buscar casa          # por ID, nome, categoria ou gerador
  python .claude/skills/roblox-blender/scripts/modelos.py ver JP_House_B_001   # caminhos (com existência), números, status
  python .claude/skills/roblox-blender/scripts/modelos.py comparar NAT_Rock_A_001 JP_Pagoda_A_001
  python .claude/skills/roblox-blender/scripts/modelos.py colisao JP_Dojo_A_001
Opção --assets <pasta> para ler outra saída (ex.: uma pasta temporária gerada com build.py --out).
Não escreve nada. Código de saída: 0 ok · 1 nada encontrado · 2 uso inválido."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]


def carregar(assets: Path) -> dict[str, dict]:
    pasta = assets / "manifests"
    if not pasta.is_dir():
        return {}
    return {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted(pasta.glob("*.json"))}


def tam(d: dict) -> str:
    s = d.get("roblox_size_studs") or []
    return " × ".join(f"{v:.1f}" for v in s) if s else "?"


def cmd_buscar(mans, termo):
    t = termo.lower()
    achados = [d for d in mans.values()
               if any(t in str(d.get(k, "")).lower() for k in ("id", "name", "category", "generator", "description"))]
    for d in achados:
        print(f"{d['id']:18} {d.get('name', '')[:34]:34} gerador={d.get('generator')} seed={d.get('seed')} "
              f"tri={d['stats']['tris']} roblox={tam(d)} status={d.get('status')}")
    return 0 if achados else 1


def cmd_ver(mans, mid, assets):
    d = mans.get(mid)
    if not d:
        print(f"{mid}: não encontrado em {assets / 'manifests'}")
        return 1
    st = d["stats"]
    print(f"{d['id']} — {d.get('name')} ({d.get('category')})")
    print(f"gerador={d.get('generator')} seed={d.get('seed')} paleta={d.get('palette')} detalhe={d.get('detail')}")
    print(f"params={json.dumps(d.get('params'), ensure_ascii=False)}")
    print(f"triângulos={st['tris']} orçamento={d.get('budget_tris')} budget_ok={d.get('budget_ok')} "
          f"peças={st.get('pieces')} abertas={st.get('open_pieces')} materiais={len(st.get('materials', []))}")
    print(f"tamanho Roblox (X×Y×Z studs)={tam(d)} pivô={d.get('pivot')}")
    print(f"colisão: {len(d.get('collision', {}).get('boxes', []))} caixa(s)")
    print(f"checks.all_ok={d.get('checks', {}).get('all_ok')} status={d.get('status')} "
          f"approved_by_user={d.get('approved_by_user')}")
    faltando = 0
    for k, rel in (d.get("files") or {}).items():
        p = Path(rel) if Path(rel).is_absolute() else RAIZ / rel
        ok = p.exists()
        faltando += not ok
        print(f"  {k:14} {'ok   ' if ok else 'FALTA'} {rel}")
    return 0 if not faltando else 1


def cmd_comparar(mans, ids):
    print(f"{'ID':18} {'tri':>6} {'X×Y×Z (studs)':>22} {'vol caixa':>10} {'tri/100st³':>10} {'orçamento':>14} ok")
    rc = 0
    for mid in ids:
        d = mans.get(mid)
        if not d:
            print(f"{mid:18} não encontrado")
            rc = 1
            continue
        x, y, z = d["roblox_size_studs"]
        vol = x * y * z
        tri = d["stats"]["tris"]
        print(f"{mid:18} {tri:6d} {tam(d):>22} {vol:10.0f} {100 * tri / vol:10.2f} {str(d.get('budget_tris')):>14} "
              f"{d.get('budget_ok')}")
    return rc


def cmd_colisao(mans, mid):
    d = mans.get(mid)
    if not d:
        print(f"{mid}: não encontrado")
        return 1
    print(f"{mid} (coordenadas Blender: Z cima, frente −Y) — {d['collision'].get('method')}")
    for b in d["collision"]["boxes"]:
        print(f"  {b['name']:14} centro={b['center']} tamanho={b['size']} rot={b.get('rot')}")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="consulta somente leitura dos manifestos")
    ap.add_argument("comando", choices=["buscar", "ver", "comparar", "colisao"])
    ap.add_argument("args", nargs="+")
    ap.add_argument("--assets", default=str(RAIZ / "assets" / "models"))
    a = ap.parse_args(argv)
    assets = Path(a.assets).resolve()
    mans = carregar(assets)
    if not mans:
        print(f"nenhum manifesto em {assets / 'manifests'}")
        return 1
    if a.comando == "buscar":
        return cmd_buscar(mans, " ".join(a.args))
    if a.comando == "ver":
        return cmd_ver(mans, a.args[0], assets)
    if a.comando == "comparar":
        return cmd_comparar(mans, a.args)
    return cmd_colisao(mans, a.args[0])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
