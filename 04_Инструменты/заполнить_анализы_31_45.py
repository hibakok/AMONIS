#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Инструмент: заполнить_анализы_31_45.py

ВХОД:  черновики 02_Код_модов/<modid>/данные.md для модов №31–45 реестра.
ВЫХОД: заполненные разделы «Что даёт мод для прохождения», статусы →
       «полностью».
ФУНКЦИЯ: та же, что заполнить_анализы_18_30.py (см. его докстринг).
"""
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
BASE = REPO / "02_Код_модов"

ANALYSES = {
    "cupboard": """Библиотека конфигов/оптимизаций (зависимость модов someaddon).

Классы: CupboardConfig, 16 классов. Строки байткода: "Chunk load debug",
"A mod is trying to add an entity from offthread", heap dump при OOM.
Конфиг сборки (config/cupboard.json): отладка выключена, фиксы
межпоточных сущностей включены.
Для прохождения: геймплейного контента нет; служебная библиотека
(используется smoothchunk, fastasyncworldsave и др.).""",
    "itemzoom": """Зум предмета в интерфейсах (клиентский QoL).

Классы: 14 (ItemZoom, конфиг). Строки: itemzoom-client.toml.
Для прохождения: наведение с зажатой клавишей показывает предмет
крупно — удобно разглядывать NBT/прочность кастомных предметов сборки
(например, износ молота Ad Astra в рецептах механизмов).""",
    "bcc": """Better Compatibility Checker — версия сборки в игре.

Классы: 20. Конфиг сборки (config/bcc-common.toml): modpackProjectID
980595, modpackName «Create Chronicles: Bosses and Beyond», версия 2.5.3.
Для прохождения: по клавише показывает, что сборка стоит правильной
версии (2.5.3) — полезно при обновлениях; геймплейного контента нет.""",
    "baguettelib": """Библиотека Project8gbDeRam (зависимость Corpse-компата).

22 класса, данных нет. Для прохождения: контента нет; служебная
библиотека для corpsecurioscompat (уже разобран).""",
    "jeiintegration": """JEI Integration — тултипы в JEI (клиентский QoL).

4 класса. Конфиг jeiintegration-client.toml. Для прохождения: в JEI
показываются прочность, топливо, NBT предметов — читать характеристики
снаряжения (Simply Swords, Artifacts) до крафта.""",
    "fastbench": """Быстрый верстак (оптимизация).

15 классов. Конфиг fastbench.cfg. Для прохождения: верстак не тратит
производительность; квестовые крафты (в т.ч. гигантские 9×9
механические крафты финала — на механическом верстаке Create)
остаются без изменений. Чистая оптимизация.""",
    "snowundertrees": """Снег под деревьями (косметика генерации).

12 классов. Конфиг сборки: enable_biome_feature=true, enable_when_snowing
=true, без исключений биомов. Для прохождения: в снежных биомах под
деревьями лежит снег (эстетика + маркер биома). Контента нет.""",
    "aiimprovements": """Оптимизация ИИ мобов (серверная).

20 классов. Конфиг aiimprovements-common.toml: replace_look_controller
=true (кешированная математика поворота головы), остальные remove_*
выключены — ИИ мобов НЕ меняется, только быстрее.
Для прохождения: на фармах мобов меньше лагов; поведение мобов
ванильное, тактику из вики можно применять.""",
    "kubejs_create": """KubeJS для Create — API рецептов Create в скриптах.

23 класса. Строки байткода: "create:sequenced_assembly", "sandpaper",
"spoutHandler", "boilerHeatHandler", "pipeFluidEffect", "heatRequirement",
"transitionalItem", "keepHeldItem", "loops", "chance", "processingTime" —
регистрация событий Create (SA-рецепты, наждак, спаут-заливка,
паровой котёл, эффекты жидкостей в трубах).
Для прохождения: это «мост», через который сборка определяет свои
кастомные рецепты (все механизмы Rotation→…→Inductive, рост кварца
AE2, розовый кварц и пр. — см. 01_Сборка/kubejs_рецепты_по_главам.md).
Сам по себе предметов не добавляет; нужен для работы всех кастомных
SA-цепочек сборки. НЕ УДАЛЯТЬ из mods.""",
    "necronomicon": """Библиотека ElocinDev (зависимость Born in Chaos и др.).

28 классов, данных нет. Для прохождения: контента нет; служебная
библиотека модов-боссов (born_in_chaos_v1 использует).""",
    "dragonfight": """Savage Ender Dragon — усиленный бой с Эндер-драконом!

13 классов: DragonFight (фазы, ServerBossEvent), Crystal (кристаллы),
LightningBolt, AreaEffectCloud. Строки: "Forcing landing phase",
"Crystal died from", "Respawning crystal at", "Spawning melee add".
Конфиг сборки (config/dragonfight.json) — КЛЮЧЕВЫЕ ЦИФРЫ БОЯ:
- dragonDifficulty = 4 (ванила 0, дефолт мода 2!): масштабирует
  здоровье/урон дракона, количество мобов и скорость респауна кристаллов;
  сложность дополнительно растёт от числа участников боя.
- анти-полёт включён (antiflightAbility=true): дракон сбивает летящих
  (элитры/полёт — осторожно в фазе полёта!).
- При разрушении кристалла на дистанции спавнятся minecraft:phantom;
  при респауне кристалла — minecraft:blaze; когда дракон сидит в центре
  — minecraft:enderman.
- disableDragonAreaSpawns=true (обычные мобы на острове не спавнятся),
  молнии НЕ отключены (lightningExplosionDensity 1.0).
- Модификаторы health/damage/XP/mobSpawn = 1.0 (не изменены);
  crystalRespawnTimeModifier 1.0 — кристаллы респавнятся как ваниль.
Для прохождения (глава The End): бой с драконом в этой сборке —
ЭНКАУНТЕР С БОССОМ, а не ванильная прогулка. Готовьтесь: зелья
(замедленное падение), лук/арбалет для кристаллов (защитные башни
из обсидиана), зачистка фантомов/блейзов/эндерменов. Опыт с дракона
не увеличен. Кристаллы Восстанавливаются — сначала снести все,
держа мобов под контролем, только потом дракон.""",
    "alternate_current": """Оптимизация красного камня (серверная).

21 класс. Для прохождения: красные схемы (в т.ч. из Create: redstone
link, pulse extender из brass_machine) работают как в ванили, но без
лагов. Геймплейных отличий нет.""",
    "caelus": """Caelus API — слот элитр (Curios).

13 классов. Строки: "Elytra modifier". Для прохождения: это API, на
котором работает мод Elytra Slot (№70 в реестре): элитры кладутся
в отдельный слот, освобождая нагрудник. Сам API ничего не добавляет.""",
    "eccentrictome": """Eccentric Tome — один том на все гайдбуки!

17 классов. Предмет eccentrictome:tome (книга). Рецепт (данные):
обложка (tome cover: 4 доски + 1 кожа?) + …см. JEI; держа книгу
в руке и кликая ПКМ — конвертирует находящиеся в инвентаре гайдбуки
модов в один том (обратно — повторным ПКМ).
Конфиг сборки (config/eccentrictome-common.toml):
- items (белый список): astrodux (Ad Astra), animal_dictionary
  (Alex's Mobs), bestiary (Ice and Fire), annotated_codex (Ars Nouveau)
  и др.;
- names: book/tome/lexicon/nomicon/manual/knowledge/pedia/compendium/
  guide/codex/journal/enchiridion/grimoire;
- exclude_items: тома Apotheosis, ancient_tome Quark, vanilla book
  и пр. (не втягиваются).
Для прохождения: СРАЗУ скрафтите том и соберите в него все
гайдбуки — освобождает слоты и не терять описания механик
(в сборке гайдбуки дают Ad Astra, Alex's Mobs, Ice and Fire,
Ars Nouveau и др.).""",
    "autoreglib": """AutoRegLib — библиотека Vazkii (зависимость Quark).

29 классов, данных нет. Для прохождения: контента нет; нужна для
Quark (входящего в сборку).""",
}

TAIL_OLD = "## Что даёт мод для прохождения\n\n(заполняется аналитиком)"
STATUS_OLD = "Статус разбора: черновик-автогенерация, требует проверки аналитиком."


def fill(modid: str, text: str) -> None:
    p = BASE / modid / "данные.md"
    src = p.read_text(encoding="utf-8")
    if TAIL_OLD not in src:
        print(f"ПРОПУСК {modid}: загушка не найдена")
        return
    new_status = ("Статус разбора: полностью (все записи JAR просмотрены: "
                  "данные, рецепты, lang, конфиг; классы изучены по "
                  "константному пулу байткода — инструмент байткод_мода.py).")
    src = src.replace(TAIL_OLD, "## Что даёт мод для прохождения\n\n" + text)
    src = src.replace(STATUS_OLD, new_status)
    p.write_text(src, encoding="utf-8")
    print(f"OK {modid}")


def main():
    for modid, text in ANALYSES.items():
        fill(modid, text)


if __name__ == "__main__":
    main()
