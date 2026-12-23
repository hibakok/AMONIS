#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Инструмент: разобрать_квесты.py

ВХОД:  папка quests сборки (client overrides) + папка вывода.
ВЫХОД: 04_Инструменты/кэш/квесты/<имя>.json — JSON каждой главы квестов
       и таблиц наград; 01_Сборка/главы_квестов.md — обзор глав;
       01_Сборка/квесты/<глава>.md — человекочитаемый разбор каждой главы.
ФУНКЦИЯ: пакетный разбор всех SNBT-файлов квестов FTB Quests через snbt_в_json;
       для каждой главы строит таблицу квестов: id, название, задачи (тип+предмет+счётчик),
       награды, зависимости, координаты на сетке (порядок прохождения).
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from snbt_в_json import snbt_loads  # noqa: E402

QUESTS_DIR = Path("/home/z/my-project/work/clientpack/overrides/config/ftbquests/quests")
REPO = Path("/home/z/my-project/repo_amonis")
CACHE = REPO / "04_Инструменты" / "кэш" / "квесты"
OUT_DIR = REPO / "01_Сборка" / "квесты"

# Человекочитаемые названия типов задач FTB Quests
TASK_TYPES = {
    "item": "получить предмет",
    "checkmark": "отметить галочку (визит/осмотр)",
    "observation": "наблюдение (осмотр блока)",
    "kill": "убить существ",
    "location": "достичь местоположения",
    "dimension": "попасть в измерение",
    "biome": "найти биом",
    "stat": "достичь значения статистики",
    "game_stage": "достичь этапа игры (gamestage)",
    "advancement": "получить достижение",
    "bossbar": "победить босса (боссбар)",
    "stage": "достичь этапа (quest stage)",
    "structure": "найти структуру",
    "xp": "получить опыт",
    "fluid": "получить жидкость",
    "energy": "накопить энергию FE",
}
REWARD_TYPES = {
    "item": "предмет(ы)",
    "xp": "опыт",
    "command": "команда",
    "loot": "лут-таблица",
    "choice": "выбор одного из",
    "random": "случайный из",
    "toast": "уведомление",
}
SHAPE_ICON = {}

# Реестры таблиц наград: числовой long id → таблица, hex-строка → таблица
TABLES_BY_NUM = {}
TABLES_BY_HEX = {}


def load_tables(quests_dir: Path):
    """Заполняет реестры таблиц наград из reward_tables/*.snbt."""
    for tb in sorted((quests_dir / "reward_tables").glob("*.snbt")):
        data = snbt_loads(tb.read_text(encoding="utf-8"))
        (CACHE / ("таблица_" + tb.stem + ".json")).write_text(
            json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        hex_id = str(data.get("id", ""))
        TABLES_BY_HEX[hex_id] = data
        try:
            num_id = int(hex_id, 16)
            TABLES_BY_NUM[num_id] = data
        except ValueError:
            pass


def fmt_item(stack) -> str:
    """Стек предметов из SNBT → строка 'id ×N'. Декодирует itemfilters."""
    if isinstance(stack, str):
        return stack
    iid = stack.get("id", "?")
    if isinstance(iid, dict):
        iid = iid.get("item", str(iid))
    cnt = stack.get("Count", 1)
    if isinstance(cnt, dict):
        cnt = cnt.get("value", cnt)
    try:
        cnt = int(cnt)
    except (TypeError, ValueError):
        cnt = 1
    nbt = stack.get("tag", {})
    suffix = ""
    if isinstance(nbt, dict) and nbt:
        val = nbt.get("value")
        if iid == "itemfilters:tag" and val:
            return f"ЛЮБОЙ предмет из тега {val}"
        if iid == "itemfilters:mod" and val:
            return f"ЛЮБОЙ предмет из мода {val}"
        if nbt.get("display", {}).get("Name"):
            suffix = f" «{strip_fmt(nbt['display']['Name'])}»"
        elif nbt.get("Enchantments"):
            suffix = " (зачарован)"
        else:
            suffix = " +NBT:" + json.dumps(nbt, ensure_ascii=False)[:80]
    return f"{iid}{' ×' + str(cnt) if cnt != 1 else ''}{suffix}"


def strip_fmt(s: str) -> str:
    """Убрать коды форматирования &x/§x."""
    return re.sub(r"[&§][0-9a-fk-or]", "", s)


def task_desc(task: dict) -> str:
    """Описание задачи."""
    t = task.get("type", "?")
    ru = TASK_TYPES.get(t, t)
    if t == "item":
        items = task.get("items", [])
        if not items:
            items = [task.get("item", "?")]
        return "; ".join(fmt_item(i) if isinstance(i, dict) else str(i) for i in items)
    if t in ("kill",):
        ent = task.get("entity", "?")
        if isinstance(ent, dict):
            ent = ent.get("entity", str(ent))
        val = task.get("value", task.get("count", 1))
        return f"{ent} ×{val}"
    if t == "checkmark":
        return strip_fmt(task.get("title", task.get("description", "")) or "")
    if t == "observation":
        return strip_fmt(task.get("description", "") or "")
    if t == "dimension":
        d = task.get("dimension", "?")
        return str(d)
    if t == "biome":
        b = task.get("biome", "?")
        if isinstance(b, dict):
            b = b.get("biome", str(b))
        return str(b)
    if t == "location":
        return f"{task.get('structure', '')} {task.get('position', '')}".strip()
    if t == "stat":
        return f"{task.get('stat', '?')} ≥ {task.get('value', '?')}"
    if t == "advancement":
        a = task.get("advancement", "?")
        if isinstance(a, dict):
            a = a.get("advancement", str(a))
        return str(a)
    if t == "stage" or t == "game_stage":
        return str(task.get("stage", "?"))
    if t == "xp":
        return f"опыт: {task.get('value', '?')}"
    for key in ("value", "title", "description"):
        if task.get(key) is not None:
            v = task[key]
            return v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    return ""


def quest_lines(q: dict) -> list:
    """Строки человекочитаемого разбора одного квеста."""
    lines = []
    title = strip_fmt(q.get("title", q.get("id", "?")))
    lines.append(f"### Квест «{title}»")
    meta = []
    if q.get("hide") is True:
        meta.append("скрытый")
    for dep in q.get("dependencies", []):
        if isinstance(dep, dict):
            dep = dep.get("uuid", dep.get("id", str(dep)))
        meta.append(f"зависимость: {dep}")
    if q.get("dependency_requirement") in ("one", "one_started", "one_completed"):
        req = q["dependency_requirement"]
        what = {"one": "зависимости",
                "one_started": "начатой зависимости",
                "one_completed": "выполненной зависимости"}[req]
        meta.append(f"достаточно одной {what}")
    if meta:
        lines.append("* " + "; ".join(meta))
    x, y = q.get("x", "?"), q.get("y", "?")
    lines.append(f"* позиция на сетке: ({x}, {y})")
    desc = q.get("description", [])
    if isinstance(desc, str):
        desc = [desc]
    for d in desc:
        if isinstance(d, list):
            d = " ".join(str(x) for x in d)
        if d:
            lines.append(f"* описание: {strip_fmt(str(d))[:400]}")
    tasks = q.get("tasks", [])
    if tasks:
        lines.append("* задачи:")
        for t in tasks:
            td = task_desc(t)
            typ = t.get("type", "?")
            lines.append(f"  * [{TASK_TYPES.get(typ, typ)}] {td}")
    rewards = q.get("rewards", [])
    if rewards:
        lines.append("* награды:")
        for r in rewards:
            rt = r.get("type", "?")
            if rt == "item":
                items = r.get("items", [])
                if not items and r.get("item") is not None:
                    it = fmt_item(r["item"])
                    cnt = r.get("count", 1)
                    items = [it + (f" ×{cnt}" if isinstance(cnt, int) and cnt > 1 else "")]
                lines.append("  * " + "; ".join(items))
            elif rt == "xp":
                lines.append(f"  * опыт: {r.get('xp', '?')}")
            elif rt == "loot":
                lines.append(f"  * лут-таблица: {r.get('table', '?')} ×{r.get('count', 1)}")
            elif rt == "command":
                lines.append(f"  * команда: `{r.get('command', '')}`")
            elif rt == "choice":
                items = r.get("items", [])
                lines.append("  * выбор одного: " + "; ".join(fmt_item(i) for i in items))
            elif rt == "random":
                tid = r.get("table_id")
                tinfo = TABLES_BY_NUM.get(tid) or TABLES_BY_HEX.get(str(tid))
                if tinfo:
                    preview = "; ".join(fmt_item(x.get("item", x))
                                       for x in tinfo["rewards"][:6])
                    more = "" if len(tinfo["rewards"]) <= 6 else f" … (+{len(tinfo['rewards']) - 6})"
                    lines.append(f"  * случайная награда из таблицы «{tinfo['title']}» "
                                 f"×{r.get('count', 1)}: {preview}{more}")
                else:
                    lines.append(f"  * случайная награда, таблица id={tid}")
            else:
                lines.append(f"  * {REWARD_TYPES.get(rt, rt)}")
    return lines


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    load_tables(QUESTS_DIR)
    chapters = sorted((QUESTS_DIR / "chapters").glob("*.snbt"))
    tables = sorted((QUESTS_DIR / "reward_tables").glob("*.snbt"))
    overview = ["# Главы квестов FTB Quests", "",
                f"Источник: config/ftbquests/quests (клиентские overrides сборки 2.5.3).",
                f"Глав: {len(chapters)}. Таблиц наград: {len(tables)}.",
                "Полный разбор каждой главы — в `01_Сборка/квесты/<глава>.md`.", "",
                "| Файл главы | Квестов | Задач | Скрытых |",
                "|---|---|---|---|"]
    total_q, total_t = 0, 0
    for ch in chapters:
        data = snbt_loads(ch.read_text(encoding="utf-8"))
        (CACHE / (ch.stem + ".json")).write_text(
            json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        quests = data.get("quests", [])
        n_tasks = sum(len(q.get("tasks", [])) for q in quests)
        n_hidden = sum(1 for q in quests if q.get("hide") is True)
        total_q += len(quests)
        total_t += n_tasks
        overview.append(f"| [{ch.stem}](квесты/{ch.stem}.md) | {len(quests)} | {n_tasks} | {n_hidden} |")
        # человекочитаемый файл главы
        lines = [f"# Глава: {ch.stem}", "",
                 f"Квестов: {len(quests)}, задач: {n_tasks}, скрытых: {n_hidden}.",
                 f"Группа: {data.get('group', '')}",
                 f"Название: {strip_fmt(data.get('title', ''))}",
                 f"Иконка: {data.get('icon', '')}", ""]
        # сортировка квестов по y, затем x — примерно порядок прохождения
        def sort_key(q):
            try:
                return (float(q.get("y", 0)), float(q.get("x", 0)))
            except (TypeError, ValueError):
                return (0.0, 0.0)
        for q in sorted(quests, key=sort_key):
            lines.extend(quest_lines(q))
            lines.append("")
        text = "\n".join(lines)
        ls = text.splitlines()
        if len(ls) > 480:
            # разбиение на части по ≤480 строк: файл, _продолжение, _продолжение2…
            part_names = [ch.stem] + [f"{ch.stem}_продолжение{i}" for i in range(2, 99)]
            for pi in range(0, len(ls), 480):
                part = ls[pi:pi + 480]
                name = part_names[pi // 480]
                head = (f"# Глава: {ch.stem}" if pi == 0 else
                        f"# Глава: {ch.stem} (продолжение {pi // 480 + 1})")
                body = (f"{head}\n\n" if pi == 0 else f"{head}\n\n")
                (OUT_DIR / f"{name}.md").write_text(
                    body + "\n".join(part) + "\n", encoding="utf-8")
        else:
            (OUT_DIR / (ch.stem + ".md")).write_text(text + "\n", encoding="utf-8")
    overview += ["", f"**Итого квестов: {total_q}, задач: {total_t}**", "",
                 "## Таблицы наград (reward_tables)", "",
                 "Каждая таблица — пул случайных наград квестов (тип random).", ""]
    for tb in tables:
        data = snbt_loads(tb.read_text(encoding="utf-8"))
        title = strip_fmt(str(data.get("title", tb.stem)))
        n = len(data.get("rewards", []))
        overview.append(f"- «{title}» — {n} вариантов; полный состав: "
                        f"`04_Инструменты/кэш/квесты/таблица_{tb.stem}.json`")
    (REPO / "01_Сборка" / "главы_квестов.md").write_text("\n".join(overview) + "\n", encoding="utf-8")
    print(f"OK: {len(chapters)} глав, {total_q} квестов, {total_t} задач; {len(tables)} таблиц наград")


if __name__ == "__main__":
    main()
