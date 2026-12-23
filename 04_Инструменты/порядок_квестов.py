#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Инструмент: порядок_квестов.py

ВХОД:  имя главы (файл 04_Инструменты/кэш/квесты/<имя>.json) или "все".
ВЫХОД: 01_Сборка/порядок_квестов/<имя>.md — квесты главы, отсортированные
       топологически по зависимостям (какой квест за каким выполняется),
       с названиями, задачами, наградами и разрешёнными межглавными
       зависимостями (ссылка на главу+квест).
ФУНКЦИЯ: строит корректный порядок прохождения квестов главы:
       1) топологическая сортировка по dependencies (учитывая
          dependency_requirement: one_started/one_completed = достаточно
          одной зависимости);
       2) при неоднозначности — сортировка по координатам сетки (y, x);
       3) циклы (если есть) разрываются и помечаются в файле.
       Также строит глобальный индекс id → (глава, название) по ВСЕМ главам,
       чтобы зависимости на квесты других глав показывались читаемо.
"""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CACHE = REPO / "04_Инструменты" / "кэш" / "квесты"
OUT = REPO / "01_Сборка" / "порядок_квестов"

REWARD_RU = {"item": "предмет", "xp": "опыт", "command": "команда",
             "loot": "лут", "choice": "выбор", "random": "случайная",
             "toast": "уведомление"}


def load_all() -> dict:
    """Загрузить кэш всех глав → {имя файла: данные главы}."""
    out = {}
    for p in sorted(CACHE.glob("*.json")):
        if p.stem == "chapter_groups" or p.stem.startswith("таблица_"):
            continue
        try:
            out[p.stem] = json.loads(p.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            continue
    return out


def quest_title(q: dict) -> str:
    """Название квеста: title или краткое описание задачи."""
    import re
    t = q.get("title")
    if t:
        return re.sub(r"[&§][0-9a-fk-or]", "", str(t))
    # без названия — из первой item-задачи
    for task in q.get("tasks", []):
        it = task.get("item") if isinstance(task, dict) else None
        if isinstance(it, str):
            return f"[{it}]"
        it2 = it.get("id") if isinstance(it, dict) else None
        if isinstance(it2, str):
            return f"[{it2}]"
    for task in q.get("tasks", []):
        if isinstance(task, dict) and task.get("type"):
            return f"<{task['type']}>"
    return "<без задач>"


def task_str(task: dict) -> str:
    """Задача квеста → строка."""
    t = task.get("type", "?")
    if t == "item":
        items = task.get("items") or [task.get("item")]
        parts = []
        for i in items:
            if isinstance(i, str):
                parts.append(i)
            elif isinstance(i, dict):
                iid = i.get("id", "?")
                if isinstance(iid, dict):
                    iid = iid.get("item", str(iid))
                n = i.get("Count", 1)
                try:
                    n = int(n) if not isinstance(n, dict) else int(n.get("value", 1))
                except (TypeError, ValueError):
                    n = 1
                parts.append(f"{iid}" + (f" ×{n}" if n > 1 else ""))
        return "получить: " + "; ".join(parts)
    if t == "kill":
        return f"убить: {task.get('entity', '?')} ×{task.get('value', task.get('count', 1))}"
    if t == "checkmark":
        return "отметить: " + str(task.get("title", ""))[:60]
    if t == "observation":
        return "осмотреть: " + str(task.get("description", ""))[:60]
    if t == "dimension":
        d = task.get("dimension", "?")
        return f"измерение: {d.get('dimension', d) if isinstance(d, dict) else d}"
    if t == "biome":
        b = task.get("biome", "?")
        return f"биом: {b.get('biome', b) if isinstance(b, dict) else b}"
    if t == "structure":
        s = task.get("structure", "?")
        return f"структура: {s.get('structure', s) if isinstance(s, dict) else s}"
    if t == "stat":
        return f"статистика: {task.get('stat')} ≥ {task.get('value')}"
    if t == "advancement":
        a = task.get("advancement", "?")
        return f"достижение: {a.get('advancement', a) if isinstance(a, dict) else a}"
    if t == "stage":
        return f"этап: {task.get('stage')}"
    if t == "xp":
        return f"опыт: {task.get('value')}"
    if t == "location":
        return f"локация: {task.get('structure', '')} {task.get('position', '')}".strip()
    for k in ("value", "title", "description", "fluid"):
        if task.get(k) is not None:
            v = task[k]
            return f"{t}: {v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)[:60]}"
    return t


def reward_str(r: dict) -> str:
    """Награда → строка."""
    rt = r.get("type", "?")
    if rt == "item":
        it = r.get("item", "?")
        cnt = r.get("count", 1)
        if isinstance(it, dict):
            it = it.get("id", str(it))
        return f"{it} ×{cnt}"
    if rt == "xp":
        return f"опыт ×{r.get('xp')}"
    if rt == "choice" or rt == "random":
        return f"{REWARD_RU.get(rt, rt)} награда"
    return REWARD_RU.get(rt, rt)


def topo_sort(quests: list, qmap: dict) -> tuple:
    """Топологическая сортировка. Возвращает (порядок, циклические id)."""
    # Kahn's algorithm с приоритетом по (y, x)
    done, order, cyclic = set(), [], set()
    pending = {q["id"]: q for q in quests}
    while pending:
        ready = [q for q in pending.values()
                 if all((d not in qmap) or (d in done)
                        for d in q.get("dependencies", [])
                        if isinstance(d, str))]
        if not ready:
            # цикл: берём квест с минимальным числом нерешённых зависимостей
            best = min(pending.values(),
                       key=lambda q: sum(1 for d in q.get("dependencies", [])
                                         if isinstance(d, str) and d in pending))
            cyclic.add(best["id"])
            ready = [best]
        ready.sort(key=lambda q: (q.get("y", 0), q.get("x", 0)))
        for q in ready:
            order.append(q)
            done.add(q["id"])
            del pending[q["id"]]
    return order, cyclic


def chapter_md(name: str, data: dict, index: dict) -> str:
    """Markdown с топологическим порядком квестов одной главы."""
    quests = data.get("quests", [])
    qmap = {q["id"]: q for q in quests}
    order, cyclic = topo_sort(quests, qmap)
    import re
    title = re.sub(r"[&§][0-9a-fk-or]", "", str(data.get("title", name)))
    lines = [f"# Порядок прохождения: {title}", "",
             f"Файл главы: `{name}.snbt`. Квестов: {len(quests)}.",
             f"Порядок: топологическая сортировка по зависимостям",
             f"(зависимый квест идёт ПОСЛЕ своих зависимостей; при равных",
             f"возможностях — сверху вниз по сетке).", ""]
    if cyclic:
        lines.append(f"⚠ Обнаружены циклы зависимостей у квестов: "
                     f"{', '.join(cyclic)} — порядок внутри цикла условен.")
        lines.append("")
    for i, q in enumerate(order, 1):
        lines.append(f"## {i}. {quest_title(q)}")
        meta = [f"id: `{q['id']}`"]
        if q.get("hide") is True:
            meta.append("**скрытый**")
        deps = []
        for d in q.get("dependencies", []):
            if not isinstance(d, str):
                continue
            dep_q = index.get(d)
            if dep_q:
                dep_title, dep_ch, dep_obj = dep_q
                mark = "" if dep_ch == name else f" (глава {dep_ch})"
                deps.append(f"{quest_title(dep_obj)}{mark}")
            else:
                deps.append(f"`{d}` (вне сборки?)")
        if deps:
            req = q.get("dependency_requirement", "all")
            req_ru = {"one_started": "хотя бы ОДНА начата",
                      "one_completed": "хотя бы ОДНА выполнена"}.get(req, "ВСЕ выполнены")
            lines.append(f"* требует ({req_ru}): " + "; ".join(deps))
        pos = f"({q.get('x')}, {q.get('y')})"
        lines.append(f"* позиция: {pos}")
        for t in q.get("tasks", []):
            lines.append(f"* ЗАДАЧА: {task_str(t)}")
        for r in q.get("rewards", []):
            lines.append(f"* награда: {reward_str(r)}")
        lines.append("")
    return "\n".join(lines), title


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    all_ch = load_all()
    # глобальный индекс: id квеста → (название, глава, объект квеста)
    index = {}
    for name, data in all_ch.items():
        for q in data.get("quests", []):
            index[q["id"]] = (q.get("title", ""), name, q)
    names = sys.argv[1:] or ["все"]
    if names == ["все"]:
        names = sorted(all_ch)
    total = 0
    for name in names:
        data = all_ch.get(name)
        if not data:
            print(f"нет кэша главы: {name}")
            continue
        text, title = chapter_md(name, data, index)
        (OUT / f"{name}.md").write_text(text + "\n", encoding="utf-8")
        n = len(data.get("quests", []))
        total += n
        print(f"OK: {name} ({n} квестов) → порядок_квестов/{name}.md")
    print(f"Итого обработано квестов: {total}")


if __name__ == "__main__":
    main()
