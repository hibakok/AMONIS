# KubeJS data/ — кастомные дата-паки сборки (полный разбор)

Источник: `serverpack/kubejs/data/` (и `clientpack/overrides/kubejs/data/`), 23 неймспейса,
489 файлов. Каждый факт ниже — из JSON-файла сборки. Это ИЗМЕНЕНИЯ сборки поверх
данных самих модов (замены рецептов/лута/генерации), поэтому здесь, а не в 02_Код_модов.

## 1. chronicles — жидкое топливо паровозов (Steam Rails)

Папка `chronicles/railways_liquid_fuel/` — чем заправлять локомотив (fuel_ticks на бак):

| Жидкость | fuel_ticks |
|---|---|
| tfmg:diesel | 1200 |
| tfmg:gasoline | 900 |
| tfmg:kerosene | 800 |
| tfmg:naphtha | 650 |
| createaddition:bioethanol (+flowing) | 800 |

Лучшее топливо — **дизель TFMG**. Плюс биоэтанол (легкодоступен из биомассы).

## 2. createaddition — жидкое горючее для генераторов (liquid_burning)

Ведро (1000 mB) → burnTime (тактов печи), `superheated` = перегретое:

| Жидкость | burnTime | superheated |
|---|---|---|
| tfmg:heavy_oil | 19200 | нет |
| tfmg:kerosene | 24000 | нет |
| tfmg:lpg | 24000 | **да** |
| tfmg:naphtha | 14000 | нет |

LPG — самое мощное (и перегревает котёл Create). Керосин/тяжёлая нефть — дешёвая
альтернатива для базового тепла.

## 3. hostilenetworks — 78 моделей данных мобов (СИМУЛЯЦИИ)

Папка `data_models/` (78 моделей). Формат: симуляция моба в Фабрикаторе даёт
«прогноз» (prediction) соответствующего мира; из данных + матрицы предсказаний
крафтится дроп. Ключевые поля: `sim_cost` (цена симуляции в mB опыта/энергии),
`data_per_kill` [t1..t4] — данных за убийство по тирам, `tier_data` [t1..t4] —
пороги данных, `fabricator_drops` — что выпадает.

Важные модели (полный список — в кэше, см. ниже):

| Модель | sim_cost | Дроп фабрикатора | данные/kill (t1–t4) |
|---|---|---|---|
| minecraft:warden (самая дорогая) | 15560 | дроп Вардена | — |
| twilightforest:ur_ghast | 8192 | дроп Ур-Гаста | — |
| twilightforest:snow_queen / minecraft:ender_dragon | 7096 | дропы | — |
| iceandfire:lightning_dragon | **9000** | lightning_dragon_blood ×1 | 2/4/50/200 |
| minecraft:pig (+twilight boar, naturalist boar) | 64 | porkchop ×8 | 1/4/10/18 |
| minecraft:squid | 250 | чернила | — |
| ad_astra:star_crawler / martian_raptor | — | дропы Луны/Марса | — |
| twilightforest: hydra/lich/naga/yeti/minoshroom… | — | дропы боссов Twilight | — |
| alex_caves: 26 мобов (radgill, gloomoth, tripodfish…) | 32+ | дропы пещер (самые дешёвые) | — |
| born_in_chaos: dark_vortex, restless_spirit, spirit_guide | — | духи | — |
| quark: crab, forgotten, stoneling, wraith | — | дропы | — |
| artifacts: mimic | — | лут мимиков | — |
| ars_nouveau: wilden (5 шт) | — | дропы wilden | — |

⚠ Драконья кровь Ice and Fire добывается симуляцией (9000 опыта) — альтернатива
реальной охоте. Полный JSON всех моделей: `04_Инструменты/кэш/hostilenetworks_модели.json`.

## 4. ringsofascension — где и с каким шансом падают кольца

25 лут-модификаторов (глобальные глобы). Шанс НА СУНДУК (random_chance):

- **common** (0.05): experience, jump_boost, slow_resistance, water_walking;
  (0.01): night_vision, steadfast_steps.
- **rare**: lava_sponge 0.07; fire_resistance 0.04; invisibility, water_breathing 0.03;
  dolphin, knockback_resistance, slow_falling, speed, sponge 0.05.
- **epic** (все 0.03): growth, magnetism, mining, poison_resistance, strength, wither.
- **legendary**: health 0.01, luck 0.01, regeneration 0.01, hungerless **0.007** (самое редкое).

Таблицы, куда добавлены кольца: деревенские (butcher!), end_city_treasure,
woodland_mansion, ancient_city (+ice_box), ВСЕ пещеры драконов Ice and Fire
(graveyard, hydra_cave, 6 пещер драконов, cyclops_cave, mausoleum, myrmex).
⇔ Стратегия: кольца лучше всего фармить в пещерах драконов (их много, сундуки
богатые) и древних городах.

## 5. paraglider — сферы духов (spirit orbs) из сундуков

Модификаторы `paraglider:spirit_orb`: в 13 таблицах (bastion_*, desert_pyramid,
stronghold_*, jungle_temple, buried_treasure, nether_bridge, underwater_ruin_*,
) шанс 0.15 → +1 сфера духа (стамина параглайдера). Прокатывает и по
подструктурам бастионов (treasure/bridge/hoglin_stable/other).

## 6. quark — коробка монстров (monster box)

`quark/loot_tables/misc/monster_box_spawns.json`: при открытии «коробки монстров»
спавнятся мобы с весами: zombie 5, witch/cave_spider 2, + редкие: alexsmobs
farseer 1 и др. (полный список в JSON). Опасно открывать без подготовки.

## 7. twilightforest — два изменения

- **Активатор портала**: тег `portal/activator` = ТОЛЬКО
  `ars_nouveau:jar_of_light` (replace=true)! Ванильные алмазы больше НЕ
  открывают портал в Сумеречный лес — нужен «сосуд света» Ars Nouveau
  (крафт: стекло + источник света Ars, см. Часть Ars).
- Лут `chests/aurora_room` (Ледяной сад Снежной королевы): maze_wafer 1–12 и др.

## 8. ars_nouveau — Архимаг-гримуар (заменён!)

Рецепт `archmage_spell_book_upgrade` (book_upgrade, 9 ингредиентов):
apprentice_spell_book + nether_star + wilden_tribute + emerald ×2 +
**alexscaves:tectonic_shard ×3** + totem_of_undying.
⇔ Для апгрейда книги магии до архимагской нужны осколки тектонита из пещер
Alex's Caves (биом Forlorn Hollows) — идти в пещеры ДО финала магии.

## 9. ad_astra — скафандр и биомы планет

- **Костюм скафандра ЗАМЕНЁН**: helmet = 4× alexscaves:polymer_plate +
  glass_pane (полимер из пещер Alex's Caves, токсичные отвалы!);
  suit/pants/boots — аналогично из polymer_plate (см. файлы recipes/).
  Ванильные рецепты (алюминий/сталь) отключены (remove.js).
- Биомы планет переопределены: martian_wastelands (raptor'ы),
  martian_canyon_creek, martian_polar_caps, lunar_wastelands, venus_wastelands.

## 10. mowziesmobs — БОССЫ ПЕРЕНЕСЕНЫ НА ПЛАНЕТЫ (важно!)

- **Frostmaw (Ледяной клык)**: спавн-структура ТОЛЬКО в `ad_astra:glacio_snowy_barrens`
  (Глацио, заснеженные пустоши). В Сумеречном/верхнем мире его НЕТ.
- **Umvuthana Grove (роща Умвутаны)**: ТОЛЬКО `ad_astra:martian_wastelands` и
  `ad_astra:martian_canyon_creek` (Марс).
⇔ Квесты на боссов Mowzie's Mobs выполняются в космосе (главы Mars/Glacio),
не в верхнем мире. Планируйте экспедиции.

## 11. molten_vents — рудные жерла

`forge/biome_modifier/add_vents_overworld.json` + 7 configured/placed features:
жерла (vents) руд Create в верхнем мире: scoria, ochrum, crimsite, asurine,
potassic, battery (свинец?), schorchia. Венты генерируют структуру с рудой и
лавой — источник крупнокристаллических руд (scoria/asurine/crimsite/asurine
нужны для дробления → вторичные материалы: цинк из асурина и т.д.).

## 12. refurbished_furniture — еда и мебель (рецепты)

- **Выпечка в духовке** (oven_baking): create:dough → bread; мясо → жареное;
  farmersdelight:ham → smoked_ham.
- **Разделочная доска** (cutting_board_combining): все бутерброды/салаты
  Farmer's Delight собираются ЗДЕСЬ (hamburger, bacon_sandwich, fruit_salad…);
  **wheat_flour** = миска + 3 пшеницы + sea_salt (соль!) — альтернатива
  Create-помолу; **пиццы** (meatlovers/vegetable) = dough + начинка + сыр
  refurbished_furniture:cheese.
- **Морозильник** (freezer_solidifying): lava_bucket → obsidian;
  slime_ball → snowball; poisonous_potato → potato;
  rotten_tomato → tomato (утилизация мусора!).

## 13. born_in_chaos_v1 — спавн духов в мире

6 биом-модификаторов `forge:add_spawns` (биомы: ANY — весь мир):
missioner (вес 2), lifestealer, bonescaller, zombie_bruiser, nightmare_stalker,
skeleton_thrasher. Духи Born in Chaos спавнятся по всему миру ночью.

## 14. dungeons_arise — 126 файлов генерации/лута структур

Теги биомов для 12+ структур (heavenly_conqueror, small_blimp, bandit_towers,
abandoned_temple, aviary, ceryneian_hind, lighthouse, mines…), 40+ лут-таблиц
(полный разбор — при разборе самого мода dungeons_arise; файлы тут — правки
лута под сборку: в таблицы добавлены кастомные предметы, см. kubejs_разбор.md §5).

## 15. idas — «Интегрированные структуры» (114 файлов)

18 достижений за посещение структур (nexus, castle, enchanting_tower,
apothecary_abode, pillager_fortress…), 81 лут-таблица, 12 спавнеров,
пулы шаблонов (animal_den: bear_den…). Достижения дают опыт (rewards.experience).

## 16. curios — слот ожерелья

Тег `curios:necklace` += forbidden_arcanus:spectral_eye_amulet
(амулет Спектрального глаза носится как ожерелье).

## 17. Прочие мелкие

- `irons_spellbooks/advancements/grant_patchouli.json` и
  `simplyswords/advancements/grant_book_on_first_join.json` — ПУСТЫЕ
  (`{}`): выдача гайдбуков при входе ОТКЛЮЧЕНА сборкой (книги брать у
  Eccentric Tome или крафтить).
- `alexscaves`: биом toxic_caves переопределён (ambience, спавнеры:
  brainiac, nucleeper + ваниль); primordial_caves_grass — трава в
  Первозданных пещерах.
- `totw_modded/worldgen/structure_set/overworld.json`: башни Тьмы
  (Towers of the Wild): regular/desert/ice/jungle/badlands — все веса 1.
- `forbidden_arcanus`: mystic_coal_block → 9× ingot_mystic_coal в клибано
  (500 тиков, 0 опыта); структура nipas (spacing 35, separation 8);
  end_city_treasure_additions — доп. лут городов Энда.
- `blue_skies`: лут-сумки алхимика (dusk_arc с rarity 1 и др.).

## Кэш для инструментов

Полные JSON: `04_Инструменты/кэш/hostilenetworks_модели.json` (все 78 моделей,
сгенерирован скриптом `разобрать_kubejs_data.py`).
