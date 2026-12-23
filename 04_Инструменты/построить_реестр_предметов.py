#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Инструмент: построить_реестр_предметов.py

ВХОД:  папка mods серверного пака (все JAR).
ВЫХОД: 02_Код_модов/_реестр_предметов.md — сводка: количество предметов/блоков
       по каждому моду (из lang en_us.json) и общий итог по сборке;
       плюс 04_Инструменты/кэш/реестр_предметов.json (мод → счётчики).
ФУНКЦИЯ: измерить масштаб цели «получить хотя бы 1 экземпляр каждого
       предмета»: сколько предметов/блоков зарегистрировано в каждом моде.
       Полный перечень id → имя заполняется в данные.md каждого мода
       по мере разбора (ключи lang уже извлекаются инструментом
       извлечь_данные_мода.py).
"""
import json
import re
import zipfile
from pathlib import Path

MODS = Path("/home/z/my-project/work/raw/serverpack/extracted/mods")
REPO = Path("/home/z/my-project/repo")
OUT_MD = REPO / "02_Код_модов" / "_реестр_предметов.md"
OUT_JSON = REPO / "04_Инструменты" / "кэш" / "реестр_предметов.json"


def read_modid(zf):
    for n in ("META-INF/mods.toml", "META-INF/neoforge.mods.toml"):
        try:
            t = zf.read(n).decode("utf-8", errors="replace")
            m = re.search(r'modId\s*=\s*"([^"]+)"', t)
            if m:
                return m.group(1)
        except KeyError:
            continue
    return None


def count_lang(zf, modid):
    """Счётчики ключей lang: items/blocks/entities/прочее."""
    counts = {"items": 0, "blocks": 0, "entities": 0, "other": 0}
    for n in zf.namelist():
        if n == f"assets/{modid}/lang/en_us.json":
            try:
                d = json.loads(zf.read(n).decode("utf-8", errors="replace"))
            except json.JSONDecodeError:
                return counts
            for k in d:
                if k.startswith("item."):
                    counts["items"] += 1
                elif k.startswith("block."):
                    counts["blocks"] += 1
                elif k.startswith("entity."):
                    counts["entities"] += 1
                else:
                    counts["other"] += 1
            return counts
    return counts


def main():
    rows = []
    for jar in sorted(MODS.glob("*.jar")):
        try:
            zf = zipfile.ZipFile(jar)
        except zipfile.BadZipFile:
            continue
        modid = read_modid(zf)
        if not modid:
            continue
        c = count_lang(zf, modid)
        c["jar"] = jar.name
        c["total"] = c["items"] + c["blocks"]
        rows.append((modid, c))
    rows.sort(key=lambda r: -r[1]["total"])

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps({m: c for m, c in rows}, ensure_ascii=False,
                                   indent=1), encoding="utf-8")
    total_items = sum(c["items"] for _, c in rows)
    total_blocks = sum(c["blocks"] for _, c in rows)
    total_entities = sum(c["entities"] for _, c in rows)
    lines = ["# Реестр предметов сборки (цель «получить каждый предмет»)", "",
             "Счётчики по lang-файлам (en_us.json) всех 270 серверных модов.",
             "Полные списки id → имя появляются в `02_Код_модов/<modid>/данные.md`",
             "по мере полного разбора мода (конвейер извлечь_данные_мода.py).", "",
             f"**Итого по сборке: {total_items} предметов, {total_blocks} блоков",
             f"(={total_items + total_blocks} предметов+блоков), {total_entities} существ.**", "",
             "| modid | Предметов | Блоков | Всего | Существ |",
             "|---|---|---|---|---|"]
    for modid, c in rows:
        if c["total"] == 0 and c["entities"] == 0:
            continue
        lines.append(f"| {modid} | {c['items']} | {c['blocks']} | "
                     f"{c['total']} | {c['entities']} |")
    lines += ["", "Моды без предметов/блоков (0 в таблице): библиотеки, фиксы, "
                  "клиентские улучшения — для цели «каждый предмет» не учитываются."]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"OK: {len(rows)} модов, {total_items} предметов, {total_blocks} блоков, "
          f"{total_entities} существ → {OUT_MD}")


if __name__ == "__main__":
    main()
