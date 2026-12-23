# Разбор KubeJS-скриптов сборки

Источник: `kubejs/` из серверного пака 2.5.3 (совпадает с клиентскими overrides).
Всего 15 скриптов JS + папки `data/` (кастомные даты 23 модов) и `assets/`.
KubeJS здесь — «ядро» сборки: он создаёт собственную цепочку механизмов,
заменяет/удаляет рецепты модов и меняет лут. Без этого файла рецепты из
модов дают НЕВЕРНУЮ картину игры.

Детальные рецепты цепочки механизмов: `kubejs_рецепты_по_главам.md`.

## Карта скриптов (15 файлов)

| Файл | Строк | Назначение |
|---|---|---|
| startup_scripts/worldgenRemove.js | 9 | Убирает генерацию руд серебра Ice and Fire |
| startup_scripts/fluids.js | 40 | Кастомные жидкости: destabilized_redstone, shimmer |
| startup_scripts/launch.js | 186 | Кастомные предметы/блоки сборки (механизмы, бейджи, фрагменты) |
| server_scripts/alexs_caves.js | 35 | Рецепты Alex's Caves через Create (амбер, абиссмарин, ржавчина) |
| server_scripts/ars_noveau.js | 36 | Замены рецептов Ars Nouveau, mystic coal |
| server_scripts/irons_and_spell_books.js | 54 | Чернила Iron's Spells через Create Mixing |
| server_scripts/rightClicks.js | 55 | Предметы очков навыков (ПКМ), soul_extractor |
| server_scripts/loot_boss_money.js | 84 | Награды боссам в монетах numismatics:spur |
| server_scripts/tags.js | 105 | Теги: биомы/сущности/предметы (drygmy, космос, чёрный список molten_vents) |
| server_scripts/replacesUnity.js | 110 | УНИФИКАЦИЯ предметов между модами (сталь, серебро, цинк, жесть) |
| server_scripts/remove.js | 240 | УДАЛЁННЫЕ рецепты (нерфы сборки) — полный список |
| server_scripts/misc_recipes.js | 440 | Кастомные рецепты: еда, возобновляемые, переработка, Twilight |
| server_scripts/main.js | 1304 | ГЛАВНОЕ: цепочка механизмов, машины, ракеты, AE2, финал |
| server_scripts/loot.js | 938 | Лут-модификаторы: механизмы в сундуках, дроп боссов |
| client_scripts/main.js | 221 | JEI-скрытие предметов, переименования |

## 1. Цепочка кастомных механизмов (суть прогрессии сборки)

Сборка добавляет свою линейку «механизмов», каждая — этап главы квестов:

```
Rotation Mechanism (kubejs)      — Глава I (андезит)
  └→ Valve Mechanism (create_sa:hydraulic_engine) — Глава II (медь) [переименован в «Valve Mechanism»]
      └→ Precision Mechanism (create)  — Глава II/III (латунь; оригинал Create, но рецепт ЗАМЕНЁН)
          └→ Locomotive Mechanism (kubejs) — Глава IV (локомотив)
              └→ Steel Mechanism (tfmg)  — Глава V (сталь)
                  └→ Infernal Mechanism (create_dd) — Глава VII (инфернальный)
                      └→ Calculation Mechanism (create_dd) — Глава IX (расчётный)
                          └→ Integrated Circuit (create_dd) — AE2-глава X
                              └→ Integrated Mechanism (create_dd) — «painfull», 64 цикла сборки
                              └→ Inductive Mechanism (create_dd) — из tier_3_plating, 64 цикла
```

Каждый механизм производится **Sequenced Assembly** (последовательная сборка на
деплоере/прессе), а «машина» главы — блок из 8 механизмов вокруг корпуса:

| Блок машины | Корпус | Механизмы |
|---|---|---|
| kubejs:andesite_machine | create:andesite_casing | 8× kubejs:rotation_mechanism |
| kubejs:copper_machine | create:copper_casing | 8× create_sa:hydraulic_engine |
| kubejs:brass_machine | create:brass_casing | 8× create:precision_mechanism |
| kubejs:obsidian_machine | create:railway_casing | 8× kubejs:locomotive_mechanism |

Каждая «машина» режется камнерезом (stonecutting) на компоненты Create
(точные количества — в kubejs_рецепты_по_главам.md), либо shapeless с
доп. предметом даёт улучшенные машины (multicut/machine_shape).

## 2. Ракеты Ad Astra полностью переделаны

Рецепты всех 4 тиров ракет — Mechanical Crafting из кастомных обшивок
`kubejs:tier_N_plating` (T1 из infernal_mechanism, T2 из T1+desh_plate ×4 цикла,
T3 из T2+ostrum_plate ×8 циклов, T4 из T3+calorite_plate). Двигатели —
tfmg:radial_engine/turbine_engine/large_radial_engine. Ostrum слиток — из
sol_ingot (mithril + sol_visage) через imbuement Ars Nouveau (4000 source).
Калорит — копчение dragonsteel_lightning_ingot 1500 тиков (25 мин в коптильне).

## 3. Унификация предметов (replacesUnity.js + tags.js + misc)

Глобальные замены входов во ВСЕХ рецептах (важно для JEI и автоматизации):

| Заменяемый вход | На что |
|---|---|
| minecraft:glass | #forge:glass (любое стекло) |
| #forge:ingots/silver, #forge:nuggets/silver | samurai_dynasty:silver_ingot/nugget |
| create_dd:industrial_iron_ingot | tfmg:cast_iron_ingot |
| create_dd:steel_ingot, ad_astra:steel_ingot, samurai_dynasty:steel_ingot | tfmg:steel_ingot |
| ad_astra:steel_plate, create_dd:steel_sheet | tfmg:heavy_plate |
| createaddition:zinc_sheet, createdeco:zinc_sheet | create_dd:zinc_sheet |
| createdeco:andesite_sheet | create_dd:andesite_sheet |
| create_confectionery:caramel | create_dd:caramel |
| alexscaves:sulfur_dust | tfmg:sulfur_dust |
| iceandfire:silver_ore (генерация) | убрана из мира (worldgenRemove) |

Варочная руда серебра: iceandfire слитки/самородки → samurai_dynasty
(9 самородков → слиток, shapeless конверсия).

## 4. Ключевые нерфы (remove.js — что удалено)

- Andesite: удалены ВСЕ ванильные пути (andesite из гравия-копчения оставлены
  с изменениями; удалены milling andesite, andesite_alloy_from_zinc,
  compacting andesite from flint и др. — андезит добывается копчением гравия
  900 тиков или в мире).
- Precision Mechanism (create) — оригинальный sequenced assembly УДАЛЁН,
  заменён кастомным из hydraulic_engine.
- Дуality: удалены crushing asurine/diorite (заменены кастомными с побочными
  продуктами), splashing crushed_raw_gold/zinc (zinc washing пере-добавлен
  как 9 самородков за пыль).
- Ad Astra: удалены ВСЕ оригинальные рецепты ракет (nasa_workbench/tier_*),
  скафандров (space_helmet/suit/pants/boots), компрессора, hammer'а,
  coal_generator, fuel_refinery — всё даётся иначе (см. главы).
- AE2: удалены fluix-трансформации, зарядник (charger), конденсер, печатные
  процессоры (перепроектированы через Create Sequenced Assembly + press'ы
  из лута лунных сундуков), краски-шарики перепроектированы.
- Twilight: удалён uncrafting_table (эксплойт разборки).
- waystones: warp_dust и warp_stone — новые рецепты (warp_dust из
  разбитых вейпстоунов, warp_stone механическим крафтом).
- Хостилнетворкс: удалены лёгкие living_matter (gunpowder, iron, blaze...).
- Импакт: удалены infinity_card/dimension_card рецепты (только через
  хроники-фрагменты), infinity_wand, ascended_flight_ring (только через
  фрагменты) и пр. «эндинг»-предметы.

## 5. Лут-модификаторы (loot.js + loot_boss_money.js)

- rotation_mechanism падает в сундуках: деревенские (1-3, шанс 6),
  dimdungeons (1-8, шанс 7), ribbits (1-5, шанс 7) — ранний буст.
- Курица, убитая Дригми (специфичный UUID), дропает яйцо — ферма яиц.
- Космос: лунные сундуки (blacksmith/house) — refined_radiance ×10 (60-70%),
  diamond ×5 (30-70%); лунные данжи — пресс-формы AE2 (silicon/logic/
  calculation/engineering press, 15% каждая) и sky_stone.
- Waystones при поломке дропают warp_dust (не себя).
- Боссы дропают уникальное оружие Simply Swords (шансы 3-12%) — полный
  список в 01_Сборка/квесты/ (главы боссов) и ниже.
- ДЕНЬГИ: все 41 босс дропают numismatics:spur ×5 (шанс 5, диапазон min-max
  на босса: см. таблицу ниже) — валюта Чёрного рынка.

### Награды боссам монетами (numismatics:spur ×5 за единицу, шанс 5)

| Босс | Диапазон | | Босс | Диапазон |
|---|---|---|---|---|
| cataclysm:the_leviathan | 12–20 | | minecraft:ender_dragon | 6–12 |
| cataclysm:ancient_remnant | 12–33 | | cataclysm:netherite_monstrosity | 6–14 |
| cataclysm:maledictus | 10–30 | | cataclysm:ignis | 20–40 |
| cataclysm:the_harbinger | 5–9 | | cataclysm:ender_guardian | 6–12 |
| cataclysm:scylla | 4–10 | | graveyard:lich | 20–40 |
| iceandfire:*_dragon | 12–25 | | illageandspillage:* (3 босса) | 20–40 |
| alexscaves:hullbreaker/forsaken | 2–8 | | alexscaves:luxtructosaurus | 6–12 |
| bosses_of_mass_destruction:* | 2–14 | | blue_skies:* (4 босса) | 2–8 |
| aether:slider/valkyrie_queen/sun_spirit | 2–8 | | twilightforest:hydra/naga/snow_queen | 2–5 |
| mutantmonsters:mutant_* | 1–4 | | minecraft:wither | 4–10 |
| minecraft:warden | 2–4 | | ars_nouveau:wilden_boss | 6–12 |
| born_in_chaos_v1:lord_pumpkinhead | 2–6 | | conjurer_illager:conjurer | 2–4 |

## 6. Кастомные предметы (launch.js)

- Механизмы: rotation_mechanism, locomotive_mechanism (+неполные версии).
- Машины-блоки: andesite/copper/brass/obsidian_machine.
- Очки навыков: skill_add_point (+1 очко талантов, ПКМ), skill_reset (сброс).
- Финальные предметы: create_chronicles (собирается из 3 фрагментов),
  chronicles_fragment_head/wings/body (гигантские механические крафты).
- Бейджи: engineer_badge, slayer_badge, relic_badge, ascendant_badge,
  blade_badge.
- Ракетные обшивки tier_1..4_plating; sol_ingot; siliceous_compound;
  mystic coal: ingot_mystic_coal, rod_mystic_coal, mystic_coal_block.
- Жидкости: destabilized_redstone (смешение 3×редстоун+4×nether_wart=600mB,
  heated), shimmer (9 видов кристаллов корундума, superheated, 850mB).
- Стаки: ender_pearl/egg/chromatic_compound/overcharge_alloy(+sheet)/
  refined_radiance(+sheet)/heart_of_the_deep = 64.
- Waystone твёрдость 50/40 (медленно ломать).
- Переименования: create:brass_hand → «Golden Hand»,
  create_sa:hydraulic_engine → «Valve Mechanism».

## 7. JEI-скрытия (client main.js)

Скрыты (недоступны/замаскированы): все стальные слитки/пластины кроме tfmg,
shadow_steel_*, potassic_cobble, блокированные предметы (incomplete_*),
refurbished wheat_flour/dough, tfmg charcoal_dust/polarizer/creative_generator,
create_connected fan-катализаторы, shieldexp griefer/paragon,
orb_of_temporary_flight, lesser_spell_slot_upgrade, и др.

## 8. Теги (tags.js)

- `ad_astra:has_structure/meteor_biomes`, `oil_well_biomes`, `ae2:has_meteorites`
  — ОЧИЩЕНЫ (метеориты/нефтяные скважины НЕ спавнятся).
- ad_astra:steel_plate — все теги сняты (утилизация предмета).
- ars_nouveau:drygmy_blacklist — все мобы, КРОМЕ пассивных (сухгми не дропает
  с враждебных). jar_blacklist: драконы Ice and Fire.
- forbidden_arcanus:quantum_catcher_blacklisted: #forge:bosses + драконы.
- ad_astra:entities/lives_without_oxygen: драконы молний, мовзи-мобы;
  fire_immune: драконы молний.
- minecraft:logs_that_burn += forbidden_arcanus:aurum_log.
- ftbchunks:interact_whitelist: двери, card_reader, post_box, blaze_banker,
  contraption_controls, numismatics-терминалы/депозиторы/вендоры.
- ars_nouveau:relocation_not_supported: все блоки molten_vents (нельзя
  перемещать).

## 9. ПКМ-механики (rightClicks.js)

- skill_add_point: ПКМ → +1 очко талантов (puffish_skills points add talentree).
- skill_reset: ПКМ → сброс древа (сообщение «Your talent tree was been reseted!»).
- soul_extractor на soul_sand (только фейковые игроки — автоматизация!):
  soulless_sand + soul вылетает.

## 10. Данные kubejs/data/ (23 неймспейса)

Кастомные даты сборки: chronicles (свои рецепты/данные), замены для
ad_astra, alexscaves, ars_nouveau, blue_skies, born_in_chaos_v1, create_dd,
createaddition, curios, dungeons_arise, forbidden_arcanus, hostilenetworks
(модели данных!), idas, irons_spellbooks, molten_vents, mowziesmobs,
paraglider, quark, refurbished_furniture, ringsofascension, simplyswords,
totw_modded, twilightforest. Полный разбор каждого — план П9.5.
