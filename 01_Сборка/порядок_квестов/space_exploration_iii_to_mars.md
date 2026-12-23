# Порядок прохождения: Space Exploration I: To Mars

Файл главы: `space_exploration_iii_to_mars.snbt`. Квестов: 10.
Порядок: топологическая сортировка по зависимостям
(зависимый квест идёт ПОСЛЕ своих зависимостей; при равных
возможностях — сверху вниз по сетке).

## 1. [minecraft:stone]
* требует (ВСЕ выполнены): [ae2:controller] (глава chapter_x_applied_energetics)
* позиция: (-11.5, -6.0)
* ЗАДАЧА: получить: minecraft:stone
* награда: numismatics:bevel ×2

## 2. [ae2:sky_dust]
* требует (ВСЕ выполнены): [ae2:controller] (глава chapter_x_applied_energetics)
* позиция: (-9.5, -6.0)
* ЗАДАЧА: получить: ae2:sky_dust
* награда: numismatics:bevel ×2

## 3. [ad_astra:cheese]
* требует (ВСЕ выполнены): [ae2:controller] (глава chapter_x_applied_energetics)
* позиция: (-13.5, -3.0)
* ЗАДАЧА: получить: ad_astra:cheese
* награда: numismatics:bevel ×2

## 4. [twilightforest:ironwood_ingot]
* требует (ВСЕ выполнены): [ae2:controller] (глава chapter_x_applied_energetics)
* позиция: (-12.0, -3.0)
* ЗАДАЧА: получить: twilightforest:ironwood_ingot
* награда: numismatics:bevel ×2

## 5. [ad_astra:moon_stone]
* требует (ВСЕ выполнены): [ae2:sky_dust]; [minecraft:stone]
* позиция: (-10.5, -4.5)
* ЗАДАЧА: получить: ad_astra:moon_stone
* награда: numismatics:bevel ×2

## 6. [ad_astra:moon_sand]
* требует (ВСЕ выполнены): [ad_astra:moon_stone]
* позиция: (-10.5, -3.0)
* ЗАДАЧА: получить: ad_astra:moon_sand
* награда: numismatics:bevel ×2

## 7. [ad_astra:desh_ingot]
* требует (ВСЕ выполнены): [ad_astra:moon_sand]; [ad_astra:cheese]; [twilightforest:ironwood_ingot]
* позиция: (-12.0, -1.0)
* ЗАДАЧА: получить: ad_astra:desh_ingot
* награда: numismatics:bevel ×2

## 8. [ad_astra:desh_plate]
* требует (ВСЕ выполнены): [ad_astra:desh_ingot]
* позиция: (-12.0, 1.0)
* ЗАДАЧА: получить: ad_astra:desh_plate
* награда: numismatics:bevel ×2

## 9. [ad_astra:tier_2_rocket]
* требует (ВСЕ выполнены): [ad_astra:desh_plate]
* позиция: (-12.0, 3.0)
* ЗАДАЧА: получить: ad_astra:tier_2_rocket
* награда: numismatics:bevel ×2

## 10. Mars
* требует (ВСЕ выполнены): [ad_astra:tier_2_rocket]
* позиция: (-12.0, 5.0)
* ЗАДАЧА: измерение: ad_astra:mars
* награда: numismatics:bevel ×2

