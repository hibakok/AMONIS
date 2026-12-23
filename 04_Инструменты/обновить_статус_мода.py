#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Инструмент: обновить_статус_мода.py

ВХОД:  modid (аргумент 1) и статус (аргумент 2: «полностью»/«не разобран»/произвольный).
ВЫХОД: обновлённые 01_Сборка/реестр_модов.md и 04_Инструменты/кэш/реестр.json.
ФУНКЦИЯ: отметить статус разбора мода в реестре (одна правка — одно место).
       Пример: python3 обновить_статус_мода.py create полностью
"""
import json
import sys
from pathlib import Path

REPO = Path("/home/z/my-project/repo_amonis")
MD = REPO / "01_Сборка" / "реестр_модов.md"
JS = REPO / "04_Инструменты" / "кэш" / "реестр.json"


def main():
    modid, status = sys.argv[1], sys.argv[2]
    rows = json.loads(JS.read_text(encoding="utf-8"))
    hits = 0
    for r in rows:
        if r["modid"] == modid:
            r["status"] = status
            hits += 1
    if hits == 0:
        sys.exit(f"мод {modid} не найден в реестре")
    JS.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    # пересборка MD-таблицы статусов
    lines = MD.read_text(encoding="utf-8").splitlines()
    out = []
    jar_by_id = {r["jar"]: r["status"] for r in rows}
    for ln in lines:
        if ln.startswith("| ") and " | " in ln:
            parts = [p.strip() for p in ln.split("|")]
            if len(parts) >= 8 and parts[2] in jar_by_id:
                parts[7] = jar_by_id[parts[2]]
                ln = "| " + " | ".join(parts[1:8]) + " |"
        out.append(ln)
    MD.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"OK: {modid} → {status} ({hits} строк)")


if __name__ == "__main__":
    main()
