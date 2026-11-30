"""Preenche os placeholders {{CHAVE}} de agents/, shared/ e canal.md com config/perfil.json.

Uso:
    python scripts/render.py                # lê config/perfil.json, escreve em build/
    python scripts/render.py meu.json saida # arquivo e pasta de saída próprios
"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ["agents", "shared", "canal.md"]
PLACEHOLDER = re.compile(r"\{\{([A-Z_]+)\}\}")


def main() -> int:
    cfg_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "config" / "perfil.json"
    out_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build"
    if not cfg_path.exists():
        print(f"Não achei {cfg_path}. Copie config/perfil.example.json para config/perfil.json e preencha.")
        return 1
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))

    if out_dir.exists():
        shutil.rmtree(out_dir)
    missing: set[str] = set()

    def fill(match: re.Match) -> str:
        key = match.group(1)
        if key not in cfg:
            missing.add(key)
            return match.group(0)
        return str(cfg[key])

    for name in SOURCES:
        src = ROOT / name
        files = [src] if src.is_file() else [p for p in src.rglob("*") if p.is_file()]
        for f in files:
            dest = out_dir / f.relative_to(ROOT)
            dest.parent.mkdir(parents=True, exist_ok=True)
            if f.suffix in {".md", ".json", ".txt"}:
                dest.write_text(PLACEHOLDER.sub(fill, f.read_text(encoding="utf-8")), encoding="utf-8")
            else:
                shutil.copy2(f, dest)

    if missing:
        print("Placeholders sem valor em perfil.json: " + ", ".join(sorted(missing)))
        return 1
    print(f"Pronto: {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
