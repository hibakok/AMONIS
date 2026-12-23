#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Инструмент: заполнить_анализы_18_30.py

ВХОД:  черновики 02_Код_модов/<modid>/данные.md (автогенерация извлечь_данные_мода.py)
       для модов №18–30 реестра.
ВЫХОД: те же файлы с заполненным разделом «Что даёт мод для прохождения»
       (по итогам анализа байткода инструментом байткод_мода.py и конфигов
       серверного пака). Статус разбора → «полностью».
ФУНКЦИЯ: заменяет хвост-заглушку «(заполняется аналитиком)» на готовый
       аналитический текст. Факты взяты только из кода/конфигов сборки.
"""
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
BASE = REPO / "02_Код_модов"

# модid → текст раздела (все факты из байткода .class и конфигов serverpack)
ANALYSES = {
    "smoothchunk": """Оптимизация сохранения чанков (серверная).

Классы (байткод): SmoothchunkMod, CommonConfiguration, миксины ChunkAccessMixin,
ServerChunkCacheMixin, PersistentEntitySectionManagerMixin, world/PosTimeEntry
— сохранение чанков откладывается и выполняется порциями.
Конфиг сборки (config/smoothchunk.json): задержка сохранения чанка 300 с;
лимит выгрузки 20 чанков/тик (ваниль 200); disableProtoSave=true.
Для прохождения: на производительность игрока не влияет, чистый серверный QoL;
знать не обязательно, но при «пропаже» построек помнить — чанк пишется на диск
с задержкой до 5 минут (аварийное закрытие сервера может откатить последние
изменения).""",
    "fastasyncworldsave": """Асинхронное сохранение данных мира (серверная).

Классы: FastAsyncWorldSave, EventHandler, ModEventHandler, миксины
DimensionDataStorageMixin, LevelStorageSourceMixin. Строки байткода:
"skipWeatherOnSleep" (config CommonConfiguration), "tmp_", ".dat" —
сохранение идёт во временные файлы асинхронно.
Для прохождения: чистая оптимизация, геймплейных фактов нет.""",
    "letmedespawn": """Принудательный деспаун мобов (серверная).

Классы: LetMeDespawn, LetMeDespawnCommands (команды add/remove item/mob),
config/LetMeDespawnConfig, mixin/MobMixin. Метод hasDespawnableName +
Almanac.matchesStackedName: мобы с «наклейками» (Named) тоже деспаунятся,
если их имя из списка mobNames; persistenceEnablers — предметы, держа
которые моб НЕ деспаунится. Конфиг сборки пуст: mobNames=[],
persistenceEnablers=[] — то есть в этой сборке ЛЮБОЙ переименованный моб
деспаунится как обычный (важно: фермы с именованными мобами НЕ работают
вечностью; держать мобов можно только зацепив persistenceEnabler'ом, но
список пуст — фактически все мобы деспаунят).
Для прохождения: не строить фермы, рассчитанные на вечную жизнь
именованных мобов; привязка — только через удержание предмета
(в ванилле это намордник/седло и т.п., но по коду проверяется picked item).""",
    "polyeng": """Polymorphic Energistics — Polymorph в терминалах AE2.

Классы: PolymorphicEnergistics + виджеты CraftingTerminalWidget,
PatternEncodingTermWidget; миксины CraftingTermMenuMixin,
PatternEncodingTermMenuMixin (классы appeng.menu.me.items.* — терминалы
крафта и паттернов AE2). Строки байткода: "has_item", id предмета
ae2:wrapped_generic_stack и т.п.
Для прохождения: в терминале крафта AE2 и терминале паттернов появляется
кнопка выбора альтернативного рецепта (как Polymorph в верстаке) — удобно,
когда у предмета несколько рецептов (в т.ч. кастомных от kubejs):
не надо перебирать рецепты JEI, выбор делается прямо в интерфейсе.
Требует установленного Polymorph (есть в сборке).""",
    "almanac": """Библиотека конфигов и команд (зависимость letmedespawn).

Классы: Almanac, command/ReloadCommand (команда almanac reload),
mixin/CommandsMixin, mixin/EntityMixin; методы addCommandRegistration,
addConfigChangeListener, matchesStackedName (используется letmedespawn),
поле pickedItems. Строки: "almanac", "reload", "config", " x\\d+".
Для прохождения: сам по себе геймплейного контента не даёт; служебная
библиотека (команда /almanac reload перечитывает конфиги на лету).""",
    "clickadv": """Кликабельные достижения (клиент-серверный QoL).

Классы: ClickAdvancements, AdvancementHelper, PlayerAdvancementsMixin,
ScreenMixin, EventHandler. Строки: "advopen", "/root", showAllInLocalChat.
Конфиг сборки (config/clickadv.json): showAllInLocalChat=true — все
достижения (не только широковещательные) видны в личном чате.
Для прохождения: достижения открываются кликом из чата (сразу видно
что открылось); «личный чат достижений» включён — удобно отслеживать
прогресс (в т.ч. для квестов на достижения FTB Quests).""",
    "eyesoficeandfire": """Глаза драконов Ice and Fire — 3 предмета-поисковика.

Предметы (lang): eye_of_fire_dragon, eye_of_ice_dragon,
eye_of_lightning_dragon. Рецепты (data/eyesoficeandfire/recipes):
эндер-жемчуг + кровь соответствующего дракона (fire/ice/lightning_dragon_blood
из iceandfire) в сетке 1×2. Классы: Strings "chat.no_dragons_found" —
сообщение, когда драконов не найдено.
Для прохождения: глаз показывает направление к ближайшему дракону
соответствующего типа (в радиусе). Нужно: убить/нанести удар дракону,
чтобы набрать кровь (ведро/флакон крови = механика Ice and Fire),
затем скрафтить глаз. Использовать перед охотой на драконов
(глава Ice and Fire / боссы).""",
    "foodeffecttooltips": """Тултипы эффектов еды (клиентский QoL).

Классы: 5 классов (tooltips). Строки байткода: "Effects", "EffectId",
"EffectDuration", "Blacklisted Item.", "Blacklisted Mod IDs.",
"Show suspicious stew food effects tooltips", "Use Lists as Whitelists
instead." — конфиг с чёрными списками предметов/модов.
Для прохождения: наведение на еду показывает, какие эффекты она даст
(мощность/длительность) — выбирать лучшую еду для походов (например,
кастомная еда из kubejs misc_recipes.js: Farmer's Delight блюда).""",
    "attributefix": """Снятие ванильных пределов атрибутов.

Классы: Constants, AttributeConfig$Entry (enabled/min/max), модифицирует
net.minecraftforge.registries ForgeRegistries.ATTRIBUTES.
Конфиг сборки (config/attributefix.json) — КЛЮЧЕВЫЕ геймплейные числа:
- minecraft:generic.max_health: max 1024 → 1 000 000
- minecraft:generic.armor: max 30 → 1 000 000
- minecraft:generic.armor_toughness: max 20 → 1 000 000
- minecraft:generic.attack_damage: max 2048 → 1 000 000
- minecraft:generic.attack_knockback: max 5 → 1 000 000
- minecraft:generic.attack_speed/flying_speed/movement_speed: max 1024
- minecraft:generic.follow_range: max 2048; luck: ±1024
Остальные (модовые) атрибуты enabled=false (не трогаются).
Для прохождения: снаряжение и баффы сборки (Puffish Skills, зачарования,
Artifacts, зелья) НЕ упираются в ванильный потолок брони 30 — стекайте
защиту без страха потери; урон аналогично. Это делает поздних боссов
(Cataclysm, Ice and Fire) реально убиваемыми.""",
    "clumps": """Объединение орбов опыта (серверная оптимизация).

Классы: Clumps, ClumpsEvents, ClumpedOrb; строки: "clumpedMap".
Для прохождения: опыт с мобов падает «клубками» — меньше лагов на
фармах опыта (механика получения опыта не меняется).""",
    "deathknell": """Кастомные сообщения о смерти (косметика).

Классы: DeathKnell и 10+ классов сообщений. Строки байткода — тексты
смертей: "assassinate", "bested", "bonked", "butchered", "cooked_alive",
"death_by_axe", "death_by_book", "death_by_cookie", "defeated", "demise",
"dissolve", "done_in", "disturb_den" и др. — вариантные «эпитафии»
в чате при гибели игрока.
Для прохождения: контента не даёт, чистая косметика сообщений о смерти.""",
    "aeroblender": """Генерация биомов Эфира через TerraBlender.

Классы: AeroBlender (16 классов). Строки байткода: "THE_AETHER",
"aether:the_aether", "Aether Region Size", "Aether Region Weight".
Конфиг сборки (config/aeroblender-common.toml): размер региона Эфира 2,
вес ванильных биомных регионов 10.
Для прохождения: Эфир генерируется как набор биомных регионов
(как TerraBlender для Оверворлда) — биомы Эфира сгруппированы в крупные
области; при поиске конкретного биома Эфира летите «по регионам»,
а не наугад. Карта Эфира (Aether) поможет ориентироваться.""",
    "aeinfinitybooster": """Бесконечный беспроводной бустер AE2 — 2 предмета.

Предметы (lang): infinity_card (Infinity Range Booster),
dimension_card (Dimension Card). Рецепты (data):
- infinity_card: сетка [ERE/RSR/NNN] = 3× ender_eye (E), 4×
  ae2:wireless_booster (R), nether_star (S) центр, 3× netherite_ingot (N).
- dimension_card: сетка [RNR/NEN/RNR] = 4× infinity_card (R),
  4× ender_eye (N), nether_star (E) центр.
Для прохождения (глава X Applied Energistics): infinity_card кладётся
в беспроводной терминал — снимает лимит дальности беспроводной связи
(ванильный wireless_booster лишь расширяет радиус до 256 блоков);
dimension_card дополнительно работает ЧЕРЕЗ ИЗМЕРЕНИЯ (доступ к ME-сети
с Марса/Венеры/Эфира и т.д. — нужен для автоматизации космических баз).
Строки байткода: "has_item" — проверка карты в инвентаре/слоте.""",
}

TAIL_OLD = "## Что даёт мод для прохождения\n\n(заполняется аналитиком)"
STATUS_OLD = "Статус разбора: черновик-автогенерация, требует проверки аналитиком."


def fill(modid: str, text: str) -> None:
    p = BASE / modid / "данные.md"
    src = p.read_text(encoding="utf-8")
    if TAIL_OLD not in src:
        print(f"ПРОПУСК {modid}: загушка не найдена (уже заполнен?)")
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
