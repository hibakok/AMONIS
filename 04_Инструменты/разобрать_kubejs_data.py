#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Инструмент: разобрать_kubejs_data.py

ВХОД:  папка kubejs/data серверного пака (23 неймспейса кастомных дата-паков).
ВЫХОД: 04_Инструменты/кэш/hostilenetworks_модели.json — все 46 моделей
       данных мобов (hostilenetworks/data_models) в одном JSON;
       печать краткой сводки по остальным неймспейсам.
ФУНКЦИЯ: извлекает игровые факты из кастомных дата-паков сборки.
       Результаты анализа вручную сведены в 01_Сборка/kubejs_дата_паки.md;
       скрипт обеспечивает машинно-читаемый кэш моделей симуляций.
"""
import json
from pathlib import Path

DATA = Path("/home/z/my-project/work/serverpack/kubejs/data")
CACHE = Path(__file__).resolve().parents[1] / "04_Инструменты" / "кэш"


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    models = {}
    dmodels = DATA / "hostilenetworks" / "data_models"
    for p in sorted(dmodels.rglob("*.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        if not d:
            continue
        models[str(p.relative_to(dmodels)).removesuffix(".json")] = {
            "entity": d.get("entity"),
            "variants": d.get("variants", []),
            "sim_cost": d.get("sim_cost"),
            "input": d.get("input"),
            "base_drop": d.get("base_drop"),
            "fabricator_drops": d.get("fabricator_drops", []),
            "tier_data": d.get("tier_data", []),
            "data_per_kill": d.get("data_per_kill", []),
            "trivia": d.get("trivia"),
        }
    out = CACHE / "hostilenetworks_модели.json"
    out.write_text(json.dumps(models, ensure_ascii=False, indent=1),
                   encoding="utf-8")
    print(f"OK: {len(models)} моделей → {out}")
    # сводка по остальным неймспейсам
    for ns in sorted(p.name for p in DATA.iterdir() if p.is_dir()):
        n = sum(1 for _ in (DATA / ns).rglob("*.json"))
        print(f"  {ns}: {n} json")


if __name__ == "__main__":
    main()
