# Порядок прохождения: Chapter IV: The Locomotive Machine

Файл главы: `chapter_iv_the_locomotive_machine.snbt`. Квестов: 34.
Порядок: топологическая сортировка по зависимостям
(зависимый квест идёт ПОСЛЕ своих зависимостей; при равных
возможностях — сверху вниз по сетке).

## 1. [minecraft:honey_bottle]
* требует (ВСЕ выполнены): [create:precision_mechanism] (глава chapter_ii_the_brass_machine)
* позиция: (2.0, -19.5)
* ЗАДАЧА: получить: minecraft:honey_bottle
* награда: numismatics:spur ×1

## 2. [minecraft:lava_bucket]
* требует (ВСЕ выполнены): [create:precision_mechanism] (глава chapter_ii_the_brass_machine)
* позиция: (4.0, -19.5)
* ЗАДАЧА: получить: minecraft:lava_bucket
* награда: numismatics:spur ×1

## 3. [minecraft:clay_ball]
* требует (хотя бы ОДНА начата): [create:precision_mechanism] (глава chapter_ii_the_brass_machine)
* позиция: (5.0, -16.0)
* ЗАДАЧА: получить: minecraft:clay_ball
* награда: numismatics:spur ×1

## 4. [minecraft:water_bucket]
* требует (ВСЕ выполнены): [create:precision_mechanism] (глава chapter_ii_the_brass_machine)
* позиция: (1.0, -14.0)
* ЗАДАЧА: получить: minecraft:water_bucket
* награда: numismatics:spur ×1

## 5. [minecraft:gravel]
* требует (ВСЕ выполнены): [create:precision_mechanism] (глава chapter_ii_the_brass_machine)
* позиция: (2.0, -14.0)
* ЗАДАЧА: получить: minecraft:gravel
* награда: numismatics:spur ×1

## 6. [minecraft:sand]
* требует (ВСЕ выполнены): [create:precision_mechanism] (глава chapter_ii_the_brass_machine)
* позиция: (3.0, -14.0)
* ЗАДАЧА: получить: minecraft:sand
* награда: numismatics:spur ×1

## 7. [tfmg:formwork_block]
* требует (ВСЕ выполнены): [create:precision_mechanism] (глава chapter_ii_the_brass_machine)
* позиция: (4.5, -11.5)
* ЗАДАЧА: получить: tfmg:formwork_block
* награда: numismatics:spur ×1

## 8. [hostilenetworks:deep_learner]
* требует (ВСЕ выполнены): [create:precision_mechanism] (глава chapter_ii_the_brass_machine)
* позиция: (4.5, -10.0)
* ЗАДАЧА: получить: hostilenetworks:deep_learner
* награда: numismatics:spur ×1

## 9. [createaddition:alternator]
* требует (ВСЕ выполнены): [create:precision_mechanism] (глава chapter_ii_the_brass_machine)
* позиция: (-2.0, -8.5)
* ЗАДАЧА: получить: createaddition:alternator

## 10. [hostilenetworks:prediction_matrix]
* требует (ВСЕ выполнены): [create:precision_mechanism] (глава chapter_ii_the_brass_machine)
* позиция: (4.5, -8.5)
* ЗАДАЧА: получить: hostilenetworks:prediction_matrix
* награда: numismatics:spur ×1

## 11. [minecraft:obsidian]
* требует (ВСЕ выполнены): [create:precision_mechanism] (глава chapter_ii_the_brass_machine)
* позиция: (-2.5, -5.0)
* ЗАДАЧА: получить: minecraft:obsidian
* награда: numismatics:spur ×1

## 12. [minecraft:slime_ball]
* требует (ВСЕ выполнены): [create:precision_mechanism] (глава chapter_ii_the_brass_machine)
* позиция: (0.0, -1.0)
* ЗАДАЧА: получить: minecraft:slime_ball
* награда: numismatics:spur ×1

## 13. [create:limestone]
* требует (хотя бы ОДНА выполнена): [minecraft:lava_bucket]; [minecraft:honey_bottle]
* позиция: (3.0, -18.0)
* ЗАДАЧА: получить: create:limestone
* награда: numismatics:spur ×1

## 14. [createaddition:connector]
* требует (ВСЕ выполнены): [createaddition:alternator]
* позиция: (-0.5, -8.5)
* ЗАДАЧА: получить: createaddition:connector

## 15. [create:powdered_obsidian]
* требует (ВСЕ выполнены): [minecraft:obsidian]
* позиция: (-2.5, -3.0)
* ЗАДАЧА: получить: create:powdered_obsidian
* награда: numismatics:spur ×1

## 16. [tfmg:limesand]
* требует (ВСЕ выполнены): [create:limestone]
* позиция: (3.0, -16.0)
* ЗАДАЧА: получить: tfmg:limesand
* награда: numismatics:spur ×1

## 17. [createaddition:copper_spool]
* требует (ВСЕ выполнены): [createaddition:connector]
* позиция: (1.0, -8.5)
* ЗАДАЧА: получить: createaddition:copper_spool

## 18. [create:sturdy_sheet]
* требует (ВСЕ выполнены): [create:powdered_obsidian]
* позиция: (-2.5, -1.0)
* ЗАДАЧА: получить: create:sturdy_sheet
* награда: numismatics:spur ×1

## 19. [tfmg:cement]
* требует (хотя бы ОДНА выполнена): [tfmg:limesand]; [minecraft:clay_ball]
* позиция: (4.0, -14.0)
* ЗАДАЧА: получить: tfmg:cement
* награда: numismatics:spur ×1

## 20. [tfmg:concrete]
* требует (ВСЕ выполнены): [tfmg:formwork_block]; [minecraft:sand]; [minecraft:gravel]; [minecraft:water_bucket]; [tfmg:cement]
* позиция: (2.5, -11.5)
* ЗАДАЧА: получить: tfmg:concrete
* награда: numismatics:spur ×1

## 21. [hostilenetworks:blank_data_model]
* требует (ВСЕ выполнены): [tfmg:concrete]
* позиция: (2.5, -10.0)
* ЗАДАЧА: получить: hostilenetworks:blank_data_model
* награда: numismatics:spur ×1

## 22. [hostilenetworks:sim_chamber]
* требует (хотя бы ОДНА выполнена): [hostilenetworks:blank_data_model]; [hostilenetworks:prediction_matrix]; [hostilenetworks:deep_learner]; [createaddition:copper_spool]
* позиция: (2.5, -8.5)
* ЗАДАЧА: получить: hostilenetworks:sim_chamber
* награда: numismatics:spur ×1

## 23. [hostilenetworks:loot_fabricator]
* требует (ВСЕ выполнены): [hostilenetworks:sim_chamber]
* позиция: (2.5, -7.0)
* ЗАДАЧА: получить: hostilenetworks:loot_fabricator
* награда: numismatics:spur ×1

## 24. Exp Farm
* требует (ВСЕ выполнены): [hostilenetworks:loot_fabricator]
* позиция: (4.5, -7.0)
* ЗАДАЧА: отметить: I acknowledge this!
* награда: create:experience_nugget ×5

## 25. [alexscaves:ferrouslime_ball]
* требует (ВСЕ выполнены): [hostilenetworks:loot_fabricator]
* позиция: (2.5, -5.5)
* ЗАДАЧА: получить: alexscaves:ferrouslime_ball
* награда: numismatics:spur ×1

## 26. [alexscaves:metal_swarf]
* требует (ВСЕ выполнены): [alexscaves:ferrouslime_ball]
* позиция: (2.5, -4.0)
* ЗАДАЧА: получить: alexscaves:metal_swarf
* награда: numismatics:spur ×1

## 27. [alexscaves:scrap_metal]
* требует (ВСЕ выполнены): [alexscaves:metal_swarf]
* позиция: (2.5, -2.5)
* ЗАДАЧА: получить: alexscaves:scrap_metal
* награда: numismatics:spur ×1

## 28. [alexscaves:metal_rebar]
* требует (ВСЕ выполнены): [alexscaves:scrap_metal]
* позиция: (2.5, -1.0)
* ЗАДАЧА: получить: alexscaves:metal_rebar
* награда: numismatics:spur ×1

## 29. [kubejs:locomotive_mechanism]
* требует (хотя бы ОДНА выполнена): [alexscaves:metal_rebar]; [minecraft:slime_ball]; [create:sturdy_sheet]
* позиция: (0.0, 1.5)
* ЗАДАЧА: получить: kubejs:locomotive_mechanism
* награда: kubejs:locomotive_mechanism ×8
* награда: выбор награда
* награда: выбор награда
* награда: выбор награда
* награда: выбор награда
* награда: numismatics:spur ×10

## 30. [toms_storage:ts.adv_wireless_terminal]
* требует (ВСЕ выполнены): [kubejs:locomotive_mechanism]
* позиция: (-2.0, 1.5)
* ЗАДАЧА: получить: toms_storage:ts.adv_wireless_terminal
* награда: create:item_vault ×9

## 31. [travelanchors:travel_staff]
* требует (ВСЕ выполнены): [kubejs:locomotive_mechanism]
* позиция: (2.0, 1.5)
* ЗАДАЧА: получить: travelanchors:travel_staff
* ЗАДАЧА: получить: travelanchors:travel_anchor
* награда: numismatics:spur ×1

## 32. [pipez:improved_upgrade]
* требует (ВСЕ выполнены): [kubejs:locomotive_mechanism]
* позиция: (-1.5, 2.7)
* ЗАДАЧА: получить: pipez:improved_upgrade
* награда: numismatics:spur ×2
* награда: pipez:improved_upgrade ×1

## 33. [pipez:energy_pipe]
* требует (ВСЕ выполнены): [kubejs:locomotive_mechanism]
* позиция: (1.4, 2.7)
* ЗАДАЧА: получить: pipez:energy_pipe
* награда: pipez:energy_pipe ×20

## 34. [kubejs:obsidian_machine]
* требует (ВСЕ выполнены): Building the Rotation Mechanism (глава chapter_i_the_andesite_machine); [kubejs:locomotive_mechanism]
* позиция: (0.0, 3.75)
* ЗАДАЧА: получить: kubejs:obsidian_machine
* награда: kubejs:obsidian_machine ×1
* награда: create:experience_nugget ×60
* награда: numismatics:spur ×10

