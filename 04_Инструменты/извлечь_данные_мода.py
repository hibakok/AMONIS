#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Инструмент: извлечь_данные_мода.py

ВХОД:  путь к JAR-файлу мода (аргумент 1).
ВЫХОД: рабочая область work/raw/extracted/<modid>/ (сырые файлы JAR) +
       черновик 02_Код_модов/<modid>/данные.md в репозитории.
ФУНКЦИЯ: этапы 1–9 конвейера разбора мода (см. методология_разбора_мода.md):
       идентификация (mods.toml), извлечение (data/, lang), инвентаризация
       (полный список файлов JAR), рецепты → таблицы, предметы из lang,
       лут-таблицы, теги, конфиги, kubejs-связи. Черновик «Что даёт мод для
       прохождения» оставляется пустым — заполняет аналитик (ИИ).
"""
import json
import re
import sys
import zipfile
from pathlib import Path

REPO = Path("/home/z/my-project/repo")
WORK = Path("/home/z/my-project/work/raw/extracted")
KUBEJS = Path("/home/z/my-project/work/raw/serverpack/extracted/kubejs")
CONFIG = Path("/home/z/my-project/work/raw/serverpack/extracted/config")

RECIPE_TYPE_RU = {
    "minecraft:crafting_shaped": "крафт по сетке",
    "minecraft:crafting_shapeless": "бесформенный крафт",
    "minecraft:crafting_transmute": "трансмутация",
    "minecraft:crafting_special_*": "особый крафт",
    "minecraft:smelting": "печь",
    "minecraft:blasting": "доменная печь",
    "minecraft:smoking": "коптильня",
    "minecraft:campfire": "костёр",
    "minecraft:stonecutting": "камнерез",
    "minecraft:smithing": "кузнечный стол",
    "minecraft:smithing_transform": "кузнечное улучшение",
    "minecraft:smithing_trim": "кузнечная отделка",
    "create:mixing": "Create: смешение",
    "create:crushing": "Create: дробление",
    "create:milling": "Create: помол",
    "create:pressing": "Create: пресс",
    "create:cutting": "Create: резка",
    "create:compacting": "Create: уплотнение",
    "create:haunting": "Create: д haunt (заряж. соул-огонь)",
    "create:splashing": "Create: промывка",
    "create:filling": "Create: заполнение",
    "create:emptying": "Create: опустошение",
    "create:deploying": "Create: деплойер",
    "create:mechanical_crafting": "Create: механический крафт",
    "create:sequenced_assembly": "Create: последовательная сборка",
    "create:conversion": "Create: конверсия",
    "create:item_application": "Create: применение предмета",
    "create:crushing_wheel": "Create: дробильное колесо",
}


def fmt_stack(stack) -> str:
    """Ингредиент/результат рецепта → строка."""
    if stack is None:
        return "—"
    if isinstance(stack, str):
        return stack
    if isinstance(stack, list):
        return " ЛИБО ".join(fmt_stack(s) for s in stack)
    if isinstance(stack, dict):
        if "item" in stack:
            n = stack.get("count", 1)
            return f"{stack['item']}" + (f" ×{n}" if n and n != 1 else "")
        if "fluid" in stack or "fluidTag" in stack:
            f = stack.get("fluid", stack.get("fluidTag"))
            n = stack.get("amount", stack.get("nbt", ""))
            return f"жидкость {f} {n}"
        if "tag" in stack:
            return f"#{stack['tag']}"
        if "chance" in stack:
            return f"{fmt_stack({k: v for k, v in stack.items() if k != 'chance'})} (шанс {stack['chance']})"
    return str(stack)


def recipe_row(path: str, r: dict) -> str:
    """Рецепт JSON → строка таблицы."""
    typ = r.get("type", "?")
    ru = RECIPE_TYPE_RU.get(typ, typ)
    ins = []
    if "ingredient" in r:  # stonecutting/smelting и др.
        ins.append(fmt_stack(r["ingredient"]))
    if "ingredients" in r:
        ins.extend(fmt_stack(x) for x in r["ingredients"])
    if "key" in r and "pattern" in r:
        letters = sorted({ch for row in r["pattern"] for ch in row if ch != " "})
        kmap = "; ".join(f"{l}={fmt_stack(r['key'][l])}" for l in letters)
        ins.append("сетка [" + " / ".join(p.strip() or "·" * len(p or "") or " " for p in r["pattern"]) + "] {" + kmap + "}")
    key = r.get("in") or r.get("input") or r.get("input_fluid") or r.get("ingredients")
    if key and not ins:
        ins.append(fmt_stack(key))
    inp = "; ".join(x for x in ins if x) or "—"
    out = ""
    res = r.get("result") or r.get("results") or r.get("output")
    if res is not None:
        out = fmt_stack(res)
    elif r.get("transitional"):
        out = f"SA: {r.get('transitional')}, шаги: {len(r.get('sequence', []))}"
    cond = r.get("conditions")
    condstr = ""
    if cond:
        names = []
        for c in cond if isinstance(cond, list) else [cond]:
            if isinstance(c, dict):
                names.append(str(c.get("value", c.get("type", ""))))
        condstr = f" (условие: {', '.join(names)})" if names else ""
    return f"| {ru} | {inp} | {out} |{condstr}"


def loot_summary(path: str, lt: dict) -> str:
    """Лут-таблица → строка."""
    pools = lt.get("pools", [])
    entries_desc = []
    for p in pools:
        rolls = p.get("rolls", 1)
        for e in p.get("entries", []):
            t = e.get("type", "")
            w = e.get("weight", 1)
            if t == "minecraft:item":
                fn = e.get("functions", [])
                count = 1
                for f in fn:
                    if f.get("function") in ("minecraft:set_count", "minecraft:set_damage") and isinstance(f.get("count"), int):
                        count = f["count"]
                entries_desc.append(f"{e.get('name')}×{count}(вес {w})")
            elif t == "minecraft:tag":
                entries_desc.append(f"#{e.get('name')}(вес {w})")
            elif t == "minecraft:loot_table":
                entries_desc.append(f"→{e.get('value')}(вес {w})")
            elif t == "minecraft:empty":
                entries_desc.append("пусто(вес %s)" % w)
    return f"| {path} | {rolls} | {', '.join(entries_desc)[:300]} |"


def main():
    jar_path = Path(sys.argv[1])
    zf = zipfile.ZipFile(jar_path)
    names = zf.namelist()

    # --- Идентификация ---
    toml = ""
    for n in ("META-INF/mods.toml", "META-INF/neoforge.mods.toml"):
        try:
            toml = zf.read(n).decode("utf-8", errors="replace")
            break
        except KeyError:
            continue
    modid = (re.search(r'modId\s*=\s*"([^"]+)"', toml) or [None, "?"])[1]
    version = (re.search(r'version\s*=\s*"?([^"\n]+)"?', toml) or [None, "?"])[1]
    disp = (re.search(r'displayName\s*=\s*"([^"]+)"', toml) or [None, ""])[1]
    deps = re.findall(r'modId\s*=\s*"([^"]+)"', toml)

    modid_dir = WORK / modid
    modid_dir.mkdir(parents=True, exist_ok=True)
    (REPO / "02_Код_модов" / modid).mkdir(parents=True, exist_ok=True)

    # --- Извлечение (data + lang + mods.toml) ---
    recipes, loots, tags, advs, lang = {}, {}, {}, {}, {}
    other_data = []
    for n in names:
        if n.endswith("/"):
            continue
        low = n.lower()
        if n == "META-INF/mods.toml" or n == "META-INF/neoforge.mods.toml":
            (modid_dir / "mods.toml").write_bytes(zf.read(n))
            continue
        if f"data/{modid}/" in n and n.endswith(".json"):
            data = json.loads(zf.read(n).decode("utf-8", errors="replace"))
            rel = n.split(f"data/{modid}/", 1)[1]
            if rel.startswith("recipe"):
                recipes[rel] = data
            elif rel.startswith("loot_table"):
                loots[rel] = data
            elif rel.startswith("tags/"):
                tags[rel] = data
            elif rel.startswith("advancement"):
                advs[rel] = data
            else:
                other_data.append(rel)
            out = modid_dir / "data" / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(zf.read(n))
        if f"assets/{modid}/lang/" in n and low.endswith((".json", ".lang")):
            lang[n.rsplit("/", 1)[1].replace(".json", "")] = zf.read(n).decode("utf-8", errors="replace")
            out = modid_dir / "lang" / n.rsplit("/", 1)[1]
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(zf.read(n))

    # --- Инвентаризация JAR ---
    cats = {}
    for n in names:
        top = "/".join(n.split("/")[:2]) if "/" in n else n
        cats[top] = cats.get(top, 0) + 1
    inv_lines = sorted(cats.items(), key=lambda kv: -kv[1])

    # --- Предметы/блоки из lang ---
    en = {}
    if "en_us" in lang and lang["en_us"].lstrip().startswith("{"):
        try:
            en = json.loads(lang["en_us"])
        except json.JSONDecodeError:
            en = {}
    items = {k: v for k, v in en.items() if k.startswith("item.") or k.startswith("block.")}
    entities = {k: v for k, v in en.items() if k.startswith("entity.")}
    other_en = {k: v for k, v in en.items() if not (k.startswith(("item.", "block.", "entity.")))}
    ru = {}
    if "ru_ru" in lang and lang["ru_ru"].lstrip().startswith("{"):
        try:
            ru = json.loads(lang["ru_ru"])
        except json.JSONDecodeError:
            ru = {}

    # --- KubeJS-связи ---
    kjs_hits = []
    for js in KUBEJS.rglob("*.js"):
        try:
            txt = js.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        if modid in txt:
            kjs_hits.append(str(js.relative_to(KUBEJS)))

    # --- Конфиги ---
    cfg_files = [str(p.relative_to(CONFIG)) for p in CONFIG.rglob("*")
                 if p.is_file() and modid in p.name.lower()]

    # --- Черновик данные.md ---
    L = [f"# Мод: {disp or modid}", "",
         "## Идентификация", "",
         "| Параметр | Значение |", "|---|---|",
         f"| modid | {modid} |",
         f"| версия | {version} |",
         f"| JAR | {jar_path.name} ({jar_path.stat().st_size // 1024} КБ) |",
         f"| зависимости (modId) | {', '.join(sorted(set(deps) - {modid})) or '—'} |",
         f"| lang ru_ru | {'есть' if ru else 'нет'} |", "",
         "## Инвентарь JAR (полнота разбора)", "",
         "Все записи архива по категориям:", "",
         "| Категория | Файлов |", "|---|---|"]
    for cat, cnt in inv_lines:
        L.append(f"| {cat} | {cnt} |")
    L += ["", f"Итого записей: {len(names)}.", ""]

    L += ["## Предметы и блоки (из en_us.json)", ""]
    if items:
        L += ["| id | английское имя |", "|---|---|"]
        for k, v in sorted(items.items()):
            iid = k.replace("item.", "").replace("block.", "")
            L.append(f"| {modid}:{iid} | {v} |")
    else:
        L.append("в коде не найдено (предметов/блоков нет)")
    L += [""]
    if entities:
        L += ["## Существа", "", "| id | имя |", "|---|---|"]
        for k, v in sorted(entities.items()):
            L.append(f"| {modid}:{k.replace('entity.', '')} | {v} |")
        L.append("")

    L += ["## Рецепты", ""]
    if recipes:
        L += ["| Тип | Ингредиенты | Результат |", "|---|---|---|"]
        for p in sorted(recipes):
            L.append(recipe_row(p, recipes[p]))
    else:
        L.append("в коде не найдено (рецептов нет)")
    L += [""]

    L += ["## Дроп и лут", ""]
    if loots:
        L += ["| Таблица | Роллы | Записи |", "|---|---|---|"]
        for p in sorted(loots):
            L.append(loot_summary(p, loots[p]))
    else:
        L.append("в коде не найдено")
    L += [""]

    L += ["## Теги", ""]
    if tags:
        for p in sorted(tags):
            vals = tags[p].get("values", [])
            L.append(f"- `{p}`: {', '.join(str(v) for v in vals)[:400]}")
    else:
        L.append("в коде не найдено")
    L += [""]

    L += ["## Прочие данные", ""]
    L += [f"advancements: {len(advs)}, прочие data-файлы: {len(other_data)}"
          + (f" ({', '.join(sorted(set(x.split('/')[0] for x in other_data)))})" if other_data else "") + ".",
         f"Прочие ключи lang (не item/block/entity): {len(other_en)}.", ""]

    L += ["## Конфигурация", ""]
    if cfg_files:
        L += [f"Файлы конфигов сборки: {', '.join(cfg_files)}"]
    else:
        L.append("конфига в serverpack/config не найдено")
    L += [""]

    L += ["## Взаимодействие со сборкой (kubejs)", ""]
    if kjs_hits:
        L += ["Скрипты, упоминающие мод:"]
        for h in kjs_hits:
            L.append(f"- `kubejs/{h}`")
    else:
        L.append("kubejs-скрипты мод не упоминают")
    L += [""]

    L += ["## Что даёт мод для прохождения", "",
          "(заполняется аналитиком)", "",
          f"Статус разбора: черновик-автогенерация, требует проверки аналитиком.",
          ""]
    out = REPO / "02_Код_модов" / modid / "данные.md"
    out.write_text("\n".join(L), encoding="utf-8")
    print(f"OK: {modid} v{version} → {out}")
    print(f"   рецептов: {len(recipes)}, лут-таблиц: {len(loots)}, тегов: {len(tags)},"
          f" предметов/блоков: {len(items)}, существ: {len(entities)}")


if __name__ == "__main__":
    main()
