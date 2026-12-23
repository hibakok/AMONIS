# Порядок прохождения: Chapter VIII: Building The Rocket

Файл главы: `chapter_vii_building_a_rocket.snbt`. Квестов: 20.
Порядок: топологическая сортировка по зависимостям
(зависимый квест идёт ПОСЛЕ своих зависимостей; при равных
возможностях — сверху вниз по сетке).

## 1. [forbidden_arcanus:whirlwind_prism]
* требует (ВСЕ выполнены): [create_dd:infernal_mechanism] (глава chapter_vii_infernal_mechanism)
* позиция: (-4.0, 2.5)
* ЗАДАЧА: получить: forbidden_arcanus:whirlwind_prism
* награда: numismatics:bevel ×1

## 2. [create:black_seat]
* требует (ВСЕ выполнены): [create_dd:infernal_mechanism] (глава chapter_vii_infernal_mechanism)
* позиция: (-2.5, 4.0)
* ЗАДАЧА: получить: create:black_seat
* награда: numismatics:bevel ×1

## 3. [ad_astra:rocket_fin]
* требует (ВСЕ выполнены): [create_dd:infernal_mechanism] (глава chapter_vii_infernal_mechanism)
* позиция: (-1.0, 4.0)
* ЗАДАЧА: получить: ad_astra:rocket_fin
* награда: numismatics:bevel ×1

## 4. [ad_astra:steel_tank]
* требует (хотя бы ОДНА выполнена): [create_dd:infernal_mechanism] (глава chapter_vii_infernal_mechanism)
* позиция: (0.5, 4.0)
* ЗАДАЧА: получить: ad_astra:steel_tank
* награда: numismatics:bevel ×1

## 5. [tfmg:turbine_engine]
* требует (ВСЕ выполнены): [create_dd:infernal_mechanism] (глава chapter_vii_infernal_mechanism)
* позиция: (2.0, 4.0)
* ЗАДАЧА: получить: tfmg:turbine_engine
* награда: numismatics:bevel ×1

## 6. [tfmg:radial_engine]
* требует (ВСЕ выполнены): [create_dd:infernal_mechanism] (глава chapter_vii_infernal_mechanism)
* позиция: (3.5, 4.0)
* ЗАДАЧА: получить: tfmg:radial_engine
* награда: numismatics:bevel ×1

## 7. [ad_astra:steel_engine]
* требует (ВСЕ выполнены): [create_dd:infernal_mechanism] (глава chapter_vii_infernal_mechanism)
* позиция: (5.0, 4.0)
* ЗАДАЧА: получить: ad_astra:steel_engine
* награда: numismatics:bevel ×1

## 8. [kubejs:tier_1_plating]
* требует (ВСЕ выполнены): [create_dd:infernal_mechanism] (глава chapter_vii_infernal_mechanism)
* позиция: (6.5, 4.0)
* ЗАДАЧА: получить: kubejs:tier_1_plating
* награда: numismatics:bevel ×1

## 9. Preparing Some Oxygen
* требует (ВСЕ выполнены): [create_dd:infernal_mechanism] (глава chapter_vii_infernal_mechanism)
* позиция: (-1.0, 7.0)
* ЗАДАЧА: получить: ad_astra:oxygen_loader
* ЗАДАЧА: получить: ad_astra:oxygen_tank
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 10. Suiting Up
* требует (ВСЕ выполнены): [create_dd:infernal_mechanism] (глава chapter_vii_infernal_mechanism)
* позиция: (3.0, 7.0)
* ЗАДАЧА: получить: ad_astra:space_helmet
* ЗАДАЧА: получить: ad_astra:space_suit
* ЗАДАЧА: получить: ad_astra:space_pants
* ЗАДАЧА: получить: ad_astra:space_boots
* награда: опыт ×100
* награда: numismatics:bevel ×1

## 11. [ad_astra:fuel_bucket]
* требует (ВСЕ выполнены): [create_dd:infernal_mechanism] (глава chapter_vii_infernal_mechanism)
* позиция: (-0.5, 8.5)
* ЗАДАЧА: получить: ad_astra:fuel_bucket
* награда: numismatics:bevel ×1

## 12. [ad_astra:launch_pad]
* требует (ВСЕ выполнены): [create_dd:infernal_mechanism] (глава chapter_vii_infernal_mechanism)
* позиция: (2.5, 8.5)
* ЗАДАЧА: получить: ad_astra:launch_pad
* награда: numismatics:bevel ×1

## 13. [ad_astra:rocket_nose_cone]
* требует (ВСЕ выполнены): [forbidden_arcanus:whirlwind_prism]
* позиция: (-4.0, 4.0)
* ЗАДАЧА: получить: ad_astra:rocket_nose_cone
* награда: numismatics:bevel ×1

## 14. We are going to the moon!!!
* требует (хотя бы ОДНА выполнена): [ad_astra:rocket_nose_cone]; [create:black_seat]; [ad_astra:rocket_fin]; [ad_astra:steel_tank]; [tfmg:turbine_engine]; [tfmg:radial_engine]; [ad_astra:steel_engine]; [kubejs:tier_1_plating]; Preparing Some Oxygen; Suiting Up; [ad_astra:launch_pad]; [ad_astra:fuel_bucket]
* позиция: (1.0, 7.0)
* ЗАДАЧА: получить: ad_astra:tier_1_rocket
* награда: numismatics:bevel ×20

## 15. <dimension>
* требует (ВСЕ выполнены): We are going to the moon!!!
* позиция: (1.0, 11.0)
* ЗАДАЧА: измерение: ad_astra:moon
* награда: numismatics:bevel ×1

## 16. Space Stations
* требует (ВСЕ выполнены): <dimension>
* позиция: (0.0, 14.0)
* ЗАДАЧА: получить: ad_astra:desh_ingot
* награда: numismatics:bevel ×1

## 17. [ad_astra:tier_1_rover]
* требует (хотя бы ОДНА выполнена): <dimension>
* позиция: (2.0, 14.0)
* ЗАДАЧА: получить: ad_astra:tier_1_rover
* награда: ad_astra:desh_ingot ×5
* награда: numismatics:bevel ×1

## 18. [ad_astra:water_pump]
* требует (ВСЕ выполнены): Space Stations
* позиция: (-1.0, 15.5)
* ЗАДАЧА: получить: ad_astra:water_pump
* награда: xp_levels
* награда: numismatics:bevel ×1

## 19. Craft a Solar Panel
* требует (ВСЕ выполнены): Space Stations
* позиция: (1.0, 15.5)
* ЗАДАЧА: получить: ad_astra:solar_panel
* награда: xp_levels
* награда: numismatics:bevel ×1

## 20. Oxygen for your Bases!
* требует (хотя бы ОДНА выполнена): Space Stations; [ad_astra:water_pump]; Craft a Solar Panel
* позиция: (0.0, 17.0)
* ЗАДАЧА: получить: ad_astra:oxygen_distributor
* награда: numismatics:bevel ×1

