# Порядок прохождения: Chapter VI: Rocket Fuel

Файл главы: `chapter_vi_rocket_fuel.snbt`. Квестов: 31.
Порядок: топологическая сортировка по зависимостям
(зависимый квест идёт ПОСЛЕ своих зависимостей; при равных
возможностях — сверху вниз по сетке).

## 1. [create:cinder_flour]
* требует (ВСЕ выполнены): [tfmg:steel_mechanism] (глава chapter_v_steel_mechanism)
* позиция: (4.5, -3.0)
* ЗАДАЧА: получить: create:cinder_flour

## 2. Finding the ore deposit
* требует (ВСЕ выполнены): [tfmg:steel_mechanism] (глава chapter_v_steel_mechanism)
* позиция: (-8.0, -2.0)
* ЗАДАЧА: получить: tfmg:surface_scanner
* награда: tfmg:industrial_pipe ×10
* награда: create:hand_crank ×1
* награда: minecraft:diamond_pickaxe ×1
* награда: create:super_glue ×1
* награда: numismatics:spur ×5

## 3. [createaddition:biomass]
* требует (ВСЕ выполнены): [tfmg:steel_mechanism] (глава chapter_v_steel_mechanism)
* позиция: (4.5, -2.0)
* ЗАДАЧА: получить: createaddition:biomass

## 4. [minecraft:sugar]
* требует (ВСЕ выполнены): [tfmg:steel_mechanism] (глава chapter_v_steel_mechanism)
* позиция: (4.5, -1.0)
* ЗАДАЧА: получить: minecraft:sugar

## 5. Pumpjack
* требует (ВСЕ выполнены): Finding the ore deposit
* позиция: (-5.5, -2.0)
* ЗАДАЧА: получить: tfmg:pumpjack_hammer_head
* ЗАДАЧА: получить: tfmg:pumpjack_hammer_part
* ЗАДАЧА: получить: tfmg:pumpjack_hammer
* ЗАДАЧА: получить: tfmg:pumpjack_crank
* ЗАДАЧА: получить: tfmg:pumpjack_base
* ЗАДАЧА: получить: tfmg:steel_truss
* ЗАДАЧА: получить: tfmg:pumpjack_hammer_connector
* награда: tfmg:steel_fluid_tank ×16
* награда: xp_levels
* награда: numismatics:spur ×3

## 6. [createaddition:bioethanol_bucket]
* требует (ВСЕ выполнены): [create:cinder_flour]; [createaddition:biomass]; [minecraft:sugar]
* позиция: (3.0, -2.0)
* ЗАДАЧА: получить: createaddition:bioethanol_bucket
* награда: numismatics:spur ×1

## 7. Distilation
* требует (ВСЕ выполнены): Pumpjack
* позиция: (-3.0, -2.0)
* ЗАДАЧА: получить: tfmg:steel_distillation_controller
* ЗАДАЧА: получить: tfmg:steel_truss
* ЗАДАЧА: получить: tfmg:steel_fluid_tank
* ЗАДАЧА: получить: tfmg:steel_distillation_output
* ЗАДАЧА: получить: tfmg:industrial_pipe
* награда: minecraft:diamond ×1
* награда: create:experience_nugget ×10
* награда: numismatics:spur ×5

## 8. [tfmg:gasoline_bucket]
* требует (ВСЕ выполнены): Distilation
* позиция: (-1.5, -7.0)
* ЗАДАЧА: получить: tfmg:gasoline_bucket
* награда: numismatics:spur ×1

## 9. [tfmg:kerosene_bucket]
* требует (ВСЕ выполнены): Distilation
* позиция: (-1.5, -5.5)
* ЗАДАЧА: получить: tfmg:kerosene_bucket
* награда: numismatics:spur ×1

## 10. LPG
* требует (ВСЕ выполнены): Distilation
* позиция: (-1.5, -4.0)
* ЗАДАЧА: получить: tfmg:lpg_bucket
* награда: numismatics:spur ×4

## 11. [tfmg:diesel_bucket]
* требует (ВСЕ выполнены): Distilation
* позиция: (-1.5, -2.0)
* ЗАДАЧА: получить: tfmg:diesel_bucket
* награда: numismatics:spur ×1

## 12. What to do with excess liquids?
* требует (ВСЕ выполнены): Distilation
* позиция: (-1.5, -0.5)
* ЗАДАЧА: получить: tfmg:flarestack
* награда: numismatics:spur ×2

## 13. [tfmg:naphtha_bucket]
* требует (ВСЕ выполнены): Distilation
* позиция: (-1.5, 1.0)
* ЗАДАЧА: получить: tfmg:naphtha_bucket
* награда: numismatics:spur ×2

## 14. [tfmg:heavy_oil_bucket]
* требует (ВСЕ выполнены): Distilation
* позиция: (-1.5, 4.0)
* ЗАДАЧА: получить: tfmg:heavy_oil_bucket
* награда: numismatics:spur ×2

## 15. [tfmg:napalm_bucket]
* требует (ВСЕ выполнены): [tfmg:gasoline_bucket]
* позиция: (0.0, -8.0)
* ЗАДАЧА: получить: tfmg:napalm_bucket
* награда: numismatics:spur ×4

## 16. Petrol Engine
* требует (ВСЕ выполнены): [tfmg:gasoline_bucket]
* позиция: (0.0, -7.0)
* ЗАДАЧА: получить: tfmg:gasoline_engine_back
* ЗАДАЧА: получить: tfmg:gasoline_engine
* награда: numismatics:spur ×4

## 17. Turbine Engine
* требует (ВСЕ выполнены): [tfmg:kerosene_bucket]
* позиция: (0.0, -5.5)
* ЗАДАЧА: получить: tfmg:turbine_engine_back
* ЗАДАЧА: получить: tfmg:turbine_engine
* награда: numismatics:spur ×4

## 18. LPG Engine
* требует (ВСЕ выполнены): LPG
* позиция: (0.0, -4.0)
* ЗАДАЧА: получить: tfmg:lpg_engine_back
* ЗАДАЧА: получить: tfmg:lpg_engine
* награда: numismatics:spur ×4

## 19. Astral rocket fuel
* требует (ВСЕ выполнены): [tfmg:diesel_bucket]; [createaddition:bioethanol_bucket]
* позиция: (1.0, -2.0)
* ЗАДАЧА: получить: ad_astra:fuel_bucket
* награда: numismatics:spur ×30

## 20. [tfmg:diesel_engine]
* требует (ВСЕ выполнены): [tfmg:diesel_bucket]
* позиция: (0.0, -0.5)
* ЗАДАЧА: получить: tfmg:diesel_engine
* ЗАДАЧА: получить: tfmg:air_intake
* награда: numismatics:spur ×2

## 21. [tfmg:ethylene_bucket]
* требует (ВСЕ выполнены): [tfmg:naphtha_bucket]
* позиция: (0.0, 0.5)
* ЗАДАЧА: получить: tfmg:ethylene_bucket
* награда: numismatics:spur ×3

## 22. [tfmg:propylene_bucket]
* требует (ВСЕ выполнены): [tfmg:naphtha_bucket]
* позиция: (0.0, 2.0)
* ЗАДАЧА: получить: tfmg:propylene_bucket
* награда: numismatics:spur ×3

## 23. [tfmg:bitumen]
* требует (ВСЕ выполнены): [tfmg:heavy_oil_bucket]
* позиция: (0.0, 3.0)
* ЗАДАЧА: получить: tfmg:bitumen
* награда: numismatics:spur ×2

## 24. [tfmg:sulfur_dust]
* требует (ВСЕ выполнены): [tfmg:heavy_oil_bucket]
* позиция: (0.0, 4.0)
* ЗАДАЧА: получить: tfmg:sulfur_dust
* награда: numismatics:spur ×2

## 25. [tfmg:lubrication_oil_bucket]
* требует (ВСЕ выполнены): [tfmg:heavy_oil_bucket]
* позиция: (0.0, 5.0)
* ЗАДАЧА: получить: tfmg:lubrication_oil_bucket
* награда: numismatics:spur ×2

## 26. [tfmg:napalm_bomb]
* требует (ВСЕ выполнены): [tfmg:napalm_bucket]
* позиция: (1.5, -8.0)
* ЗАДАЧА: получить: tfmg:napalm_bomb
* награда: numismatics:spur ×4

## 27. [tfmg:radial_engine]
* требует (ВСЕ выполнены): Petrol Engine
* позиция: (1.5, -7.0)
* ЗАДАЧА: получить: tfmg:radial_engine
* награда: numismatics:spur ×4

## 28. [tfmg:large_radial_engine]
* требует (ВСЕ выполнены): Turbine Engine
* позиция: (1.5, -5.5)
* ЗАДАЧА: получить: tfmg:large_radial_engine
* награда: numismatics:spur ×4

## 29. [tfmg:diesel_engine_expansion]
* требует (ВСЕ выполнены): [tfmg:diesel_engine]
* позиция: (1.5, -0.5)
* ЗАДАЧА: получить: tfmg:diesel_engine_expansion
* награда: numismatics:spur ×2

## 30. [tfmg:liquid_plastic_bucket]
* требует (ВСЕ выполнены): [tfmg:ethylene_bucket]; [tfmg:propylene_bucket]
* позиция: (1.5, 1.0)
* ЗАДАЧА: получить: tfmg:liquid_plastic_bucket
* награда: numismatics:spur ×2

## 31. [tfmg:plastic_sheet]
* требует (ВСЕ выполнены): [tfmg:liquid_plastic_bucket]
* позиция: (3.0, 1.0)
* ЗАДАЧА: получить: tfmg:plastic_sheet
* награда: numismatics:spur ×2

