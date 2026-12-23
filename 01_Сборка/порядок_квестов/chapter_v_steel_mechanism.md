# Порядок прохождения: Chapter V: Steel Mechanism

Файл главы: `chapter_v_steel_mechanism.snbt`. Квестов: 49.
Порядок: топологическая сортировка по зависимостям
(зависимый квест идёт ПОСЛЕ своих зависимостей; при равных
возможностях — сверху вниз по сетке).

## 1. [create:scorchia]
* требует (хотя бы ОДНА выполнена): [kubejs:locomotive_mechanism] (глава chapter_iv_the_locomotive_machine)
* позиция: (4.7, -10.0)
* ЗАДАЧА: получить: create:scorchia
* награда: numismatics:spur ×1

## 2. [minecraft:iron_ingot]
* требует (ВСЕ выполнены): [kubejs:locomotive_mechanism] (глава chapter_iv_the_locomotive_machine)
* позиция: (1.5, -7.0)
* ЗАДАЧА: получить: minecraft:iron_ingot
* награда: numismatics:spur ×1

## 3. [tfmg:fireclay_ball]
* требует (ВСЕ выполнены): [kubejs:locomotive_mechanism] (глава chapter_iv_the_locomotive_machine)
* позиция: (4.0, -1.5)
* ЗАДАЧА: получить: tfmg:fireclay_ball

## 4. [create:crushed_raw_iron]
* требует (ВСЕ выполнены): [kubejs:locomotive_mechanism] (глава chapter_iv_the_locomotive_machine)
* позиция: (-1.0, -1.0)
* ЗАДАЧА: получить: create:crushed_raw_iron
* награда: numismatics:spur ×1

## 5. [minecraft:lava_bucket]
* требует (ВСЕ выполнены): [kubejs:locomotive_mechanism] (глава chapter_iv_the_locomotive_machine)
* позиция: (-3.5, 0.5)
* ЗАДАЧА: получить: minecraft:lava_bucket
* награда: numismatics:spur ×1

## 6. [minecraft:honey_bottle]
* требует (ВСЕ выполнены): [kubejs:locomotive_mechanism] (глава chapter_iv_the_locomotive_machine)
* позиция: (-3.5, 1.5)
* ЗАДАЧА: получить: minecraft:honey_bottle
* награда: numismatics:spur ×1

## 7. [tfmg:ingot_mold]
* требует (ВСЕ выполнены): [kubejs:locomotive_mechanism] (глава chapter_iv_the_locomotive_machine)
* позиция: (1.5, 3.0)
* ЗАДАЧА: получить: tfmg:ingot_mold
* ЗАДАЧА: получить: tfmg:block_mold
* награда: numismatics:spur ×1

## 8. [minecraft:red_sand]
* требует (ВСЕ выполнены): [kubejs:locomotive_mechanism] (глава chapter_iv_the_locomotive_machine)
* позиция: (7.5, 4.5)
* ЗАДАЧА: получить: minecraft:red_sand
* награда: numismatics:spur ×1

## 9. [create_dd:coal_piece]
* требует (хотя бы ОДНА выполнена): [create:scorchia]
* позиция: (3.5, -8.5)
* ЗАДАЧА: получить: create_dd:coal_piece
* награда: numismatics:spur ×1

## 10. [create:cinder_flour]
* требует (ВСЕ выполнены): [create:scorchia]
* позиция: (6.0, -8.5)
* ЗАДАЧА: получить: create:cinder_flour
* награда: numismatics:spur ×1

## 11. [create:limestone]
* требует (хотя бы ОДНА выполнена): [minecraft:honey_bottle]; [minecraft:lava_bucket]
* позиция: (-2.5, 1.0)
* ЗАДАЧА: получить: create:limestone
* награда: numismatics:spur ×1

## 12. [minecraft:coal]
* требует (ВСЕ выполнены): [create_dd:coal_piece]
* позиция: (3.5, -7.0)
* ЗАДАЧА: получить: minecraft:coal
* награда: numismatics:spur ×1

## 13. [tfmg:limesand]
* требует (ВСЕ выполнены): [create:limestone]
* позиция: (-1.0, 1.0)
* ЗАДАЧА: получить: tfmg:limesand
* награда: numismatics:spur ×1

## 14. [tfmg:bauxite]
* требует (ВСЕ выполнены): [create:cinder_flour]; [minecraft:red_sand]
* позиция: (6.0, 4.5)
* ЗАДАЧА: получить: tfmg:bauxite
* награда: numismatics:spur ×1

## 15. cast iron ingot
* требует (хотя бы ОДНА выполнена): [minecraft:coal]; [minecraft:iron_ingot]
* позиция: (2.5, -6.0)
* ЗАДАЧА: получить: tfmg:cast_iron_ingot
* награда: numismatics:spur ×1

## 16. [tfmg:blasting_mixture]
* требует (хотя бы ОДНА выполнена): [tfmg:limesand]; [create:crushed_raw_iron]
* позиция: (0.0, 0.0)
* ЗАДАЧА: получить: tfmg:blasting_mixture
* награда: numismatics:spur ×1

## 17. [create:crushed_raw_aluminum]
* требует (ВСЕ выполнены): [tfmg:bauxite]
* позиция: (6.0, 6.0)
* ЗАДАЧА: получить: create:crushed_raw_aluminum
* награда: numismatics:spur ×1

## 18. Coke Oven
* требует (хотя бы ОДНА выполнена): cast iron ingot; [minecraft:coal]
* позиция: (2.5, -4.0)
* ЗАДАЧА: получить: tfmg:coke_oven
* награда: minecraft:coal ×32
* награда: numismatics:spur ×1

## 19. Aluminium
* требует (ВСЕ выполнены): [create:crushed_raw_aluminum]
* позиция: (6.0, 7.5)
* ЗАДАЧА: получить: tfmg:bauxite
* ЗАДАЧА: получить: tfmg:aluminum_ingot
* награда: numismatics:spur ×1

## 20. [tfmg:creosote_bucket]
* требует (хотя бы ОДНА выполнена): Coke Oven
* позиция: (1.5, -3.0)
* ЗАДАЧА: получить: tfmg:creosote_bucket
* награда: numismatics:spur ×1

## 21. [tfmg:coal_coke]
* требует (хотя бы ОДНА выполнена): Coke Oven
* позиция: (2.5, -3.0)
* ЗАДАЧА: получить: tfmg:coal_coke
* награда: numismatics:spur ×1

## 22. [tfmg:hardened_planks]
* требует (хотя бы ОДНА выполнена): [tfmg:creosote_bucket]
* позиция: (0.0, -3.0)
* ЗАДАЧА: получить: tfmg:hardened_planks
* награда: numismatics:spur ×1

## 23. [tfmg:coal_coke_dust]
* требует (ВСЕ выполнены): [tfmg:coal_coke]
* позиция: (2.5, -1.5)
* ЗАДАЧА: получить: tfmg:coal_coke_dust
* награда: numismatics:spur ×1

## 24. [tfmg:steel_casing]
* требует (ВСЕ выполнены): [tfmg:hardened_planks]
* позиция: (-1.5, -3.0)
* ЗАДАЧА: получить: tfmg:steel_casing
* награда: numismatics:spur ×1

## 25. Build a blast furnace
* требует (ВСЕ выполнены): [tfmg:blasting_mixture]; [tfmg:coal_coke_dust]; [tfmg:fireclay_ball]
* позиция: (2.5, 0.0)
* ЗАДАЧА: получить: tfmg:blast_furnace_output
* ЗАДАЧА: получить: tfmg:fireproof_brick_reinforcement
* ЗАДАЧА: получить: tfmg:fireproof_bricks
* награда: numismatics:spur ×1

## 26. [tfmg:molten_slag_bucket]
* требует (ВСЕ выполнены): Build a blast furnace
* позиция: (1.5, 1.5)
* ЗАДАЧА: получить: tfmg:molten_slag_bucket
* награда: numismatics:spur ×1

## 27. [tfmg:molten_steel_bucket]
* требует (ВСЕ выполнены): Build a blast furnace
* позиция: (3.0, 1.5)
* ЗАДАЧА: получить: tfmg:molten_steel_bucket
* награда: numismatics:spur ×1

## 28. [tfmg:casting_basin]
* требует (хотя бы ОДНА начата): [tfmg:molten_steel_bucket]; [tfmg:ingot_mold]
* позиция: (3.0, 3.0)
* ЗАДАЧА: получить: tfmg:casting_basin
* ЗАДАЧА: получить: tfmg:casting_spout
* награда: create:mechanical_pump ×1
* награда: create:fluid_tank ×1
* награда: numismatics:spur ×1

## 29. [tfmg:steel_ingot]
* требует (ВСЕ выполнены): [tfmg:casting_basin]
* позиция: (3.0, 4.5)
* ЗАДАЧА: получить: tfmg:steel_ingot
* награда: numismatics:spur ×1

## 30. [tfmg:rebar]
* требует (ВСЕ выполнены): [tfmg:steel_ingot]
* позиция: (4.5, 6.0)
* ЗАДАЧА: получить: tfmg:rebar
* награда: numismatics:spur ×1

## 31. [tfmg:heavy_plate]
* требует (ВСЕ выполнены): [tfmg:steel_ingot]
* позиция: (0.5, 6.5)
* ЗАДАЧА: получить: tfmg:heavy_plate
* награда: numismatics:spur ×1

## 32. [tfmg:screw]
* требует (ВСЕ выполнены): [tfmg:steel_ingot]
* позиция: (2.0, 6.5)
* ЗАДАЧА: получить: tfmg:screw
* награда: numismatics:spur ×1

## 33. [tfmg:heavy_machinery_casing]
* требует (ВСЕ выполнены): [tfmg:heavy_plate]
* позиция: (-1.0, 6.5)
* ЗАДАЧА: получить: tfmg:heavy_machinery_casing
* награда: numismatics:spur ×1

## 34. [tfmg:screwdriver]
* требует (ВСЕ выполнены): Aluminium; [tfmg:rebar]
* позиция: (4.0, 7.5)
* ЗАДАЧА: получить: tfmg:screwdriver
* награда: numismatics:spur ×1

## 35. [tfmg:steel_mechanism]
* требует (хотя бы ОДНА выполнена): Aluminium; [tfmg:screw]; [tfmg:heavy_plate]; [tfmg:screwdriver]; [tfmg:steel_ingot]
* позиция: (3.0, 10.0)
* ЗАДАЧА: получить: tfmg:steel_mechanism
* награда: numismatics:spur ×15

## 36. [pipez:fluid_pipe]
* требует (ВСЕ выполнены): [tfmg:steel_mechanism]
* позиция: (1.1, 9.5)
* ЗАДАЧА: получить: pipez:fluid_pipe
* награда: numismatics:spur ×2
* награда: pipez:fluid_pipe ×20

## 37. Better Energy Production
* требует (ВСЕ выполнены): [tfmg:steel_mechanism]
* позиция: (5.3999999999999995, 10.0)
* ЗАДАЧА: получить: tfmg:stator
* ЗАДАЧА: получить: tfmg:rotor
* награда: tfmg:cable_connector ×2
* награда: tfmg:copper_cable ×5
* награда: tfmg:accumulator ×1

## 38. [pipez:advanced_upgrade]
* требует (ВСЕ выполнены): [tfmg:steel_mechanism]
* позиция: (1.1, 10.6)
* ЗАДАЧА: получить: pipez:advanced_upgrade
* награда: numismatics:bevel ×2

## 39. [create_optical:optical_source]
* требует (ВСЕ выполнены): [tfmg:steel_mechanism]
* позиция: (3.0, 12.0)
* ЗАДАЧА: получить: create_optical:optical_source
* награда: create_optical:copper_coil ×1

## 40. [create_optical:thermal_optical_source]
* требует (ВСЕ выполнены): [create_optical:optical_source]
* позиция: (4.8, 12.0)
* ЗАДАЧА: получить: create_optical:thermal_optical_source
* награда: numismatics:bevel ×2

## 41. [create_optical:optical_receptor]
* требует (ВСЕ выполнены): [create_optical:optical_source]
* позиция: (-1.9, 13.5)
* ЗАДАЧА: получить: create_optical:optical_receptor
* награда: numismatics:spur ×10
* награда: numismatics:spur ×5

## 42. [create_optical:optical_sensor]
* требует (ВСЕ выполнены): [create_optical:optical_source]
* позиция: (-0.3999999999999999, 13.5)
* ЗАДАЧА: получить: create_optical:optical_sensor
* награда: numismatics:spur ×10
* награда: numismatics:spur ×5

## 43. [create_optical:encased_mirror]
* требует (ВСЕ выполнены): [create_optical:optical_source]
* позиция: (1.1, 13.5)
* ЗАДАЧА: получить: create_optical:encased_mirror
* награда: numismatics:spur ×10
* награда: numismatics:spur ×5

## 44. [create_optical:polarizing_beam_splitter_block]
* требует (ВСЕ выполнены): [create_optical:optical_source]
* позиция: (2.6, 13.5)
* ЗАДАЧА: получить: create_optical:polarizing_beam_splitter_block
* награда: numismatics:spur ×10
* награда: numismatics:spur ×5

## 45. [create_optical:hologram_source]
* требует (ВСЕ выполнены): [create_optical:optical_source]
* позиция: (3.7, 13.5)
* ЗАДАЧА: получить: create_optical:hologram_source
* награда: numismatics:spur ×10
* награда: numismatics:spur ×5

## 46. [create_optical:absorption_polarizing_filter]
* требует (ВСЕ выполнены): [create_optical:optical_source]
* позиция: (4.9, 13.5)
* ЗАДАЧА: получить: create_optical:absorption_polarizing_filter
* награда: numismatics:spur ×10
* награда: numismatics:spur ×5

## 47. [create_optical:beam_condenser]
* требует (ВСЕ выполнены): [create_optical:optical_source]
* позиция: (6.4, 13.5)
* ЗАДАЧА: получить: create_optical:beam_condenser
* награда: numismatics:spur ×5

## 48. [create_optical:beam_focuser]
* требует (ВСЕ выполнены): [create_optical:optical_source]
* позиция: (7.9, 13.5)
* ЗАДАЧА: получить: create_optical:beam_focuser
* награда: numismatics:spur ×5

## 49. [create_optical:heavy_optical_receptor]
* требует (ВСЕ выполнены): [create_optical:optical_receptor]
* позиция: (-1.9, 15.0)
* ЗАДАЧА: получить: create_optical:heavy_optical_receptor
* награда: numismatics:spur ×5

