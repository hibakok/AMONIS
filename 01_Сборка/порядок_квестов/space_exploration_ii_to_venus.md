# Порядок прохождения: Space Exploration II: To Venus

Файл главы: `space_exploration_ii_to_venus.snbt`. Квестов: 11.
Порядок: топологическая сортировка по зависимостям
(зависимый квест идёт ПОСЛЕ своих зависимостей; при равных
возможностях — сверху вниз по сетке).

## 1. [create_dd:mithril_ingot]
* требует (ВСЕ выполнены): Mars (глава space_exploration_iii_to_mars)
* позиция: (0.5, -1.0)
* ЗАДАЧА: получить: create_dd:mithril_ingot
* награда: numismatics:bevel ×2

## 2. [mowziesmobs:sol_visage]
* требует (ВСЕ выполнены): [create_dd:mithril_ingot]
* позиция: (0.5, 0.5)
* ЗАДАЧА: получить: mowziesmobs:sol_visage
* награда: numismatics:bevel ×2

## 3. [kubejs:sol_ingot]
* требует (ВСЕ выполнены): [mowziesmobs:sol_visage]
* позиция: (0.5, 2.0)
* ЗАДАЧА: получить: kubejs:sol_ingot
* награда: numismatics:bevel ×2

## 4. [ad_astra:ostrum_ingot]
* требует (ВСЕ выполнены): [kubejs:sol_ingot]
* позиция: (0.5, 3.5)
* ЗАДАЧА: получить: ad_astra:ostrum_ingot
* награда: numismatics:bevel ×2

## 5. [ad_astra:ostrum_plate]
* требует (ВСЕ выполнены): [ad_astra:ostrum_ingot]
* позиция: (0.5, 5.0)
* ЗАДАЧА: получить: ad_astra:ostrum_plate
* награда: numismatics:bevel ×2

## 6. Efficient Fuel
* требует (ВСЕ выполнены): [ad_astra:ostrum_plate]
* позиция: (-0.5, 6.0)
* ЗАДАЧА: получить: ad_astra:cryo_freezer
* награда: numismatics:bevel ×2

## 7. [ad_astra:oxygen_sensor]
* требует (ВСЕ выполнены): [ad_astra:ostrum_plate]
* позиция: (1.5, 6.0)
* ЗАДАЧА: получить: ad_astra:oxygen_sensor
* награда: ad_astra:oxygen_tank ×1

## 8. Craft a Netherite Space Helmet
* требует (ВСЕ выполнены): [ad_astra:ostrum_plate]
* позиция: (0.5, 6.5)
* ЗАДАЧА: получить: ad_astra:netherite_space_helmet
* ЗАДАЧА: получить: ad_astra:netherite_space_suit
* ЗАДАЧА: получить: ad_astra:netherite_space_pants
* ЗАДАЧА: получить: ad_astra:netherite_space_boots
* награда: numismatics:bevel ×2

## 9. [ad_astra:tier_3_rocket]
* требует (ВСЕ выполнены): Craft a Netherite Space Helmet
* позиция: (0.5, 8.0)
* ЗАДАЧА: получить: ad_astra:tier_3_rocket
* награда: numismatics:bevel ×2

## 10. <dimension>
* требует (ВСЕ выполнены): [ad_astra:tier_3_rocket]
* позиция: (-0.5, 9.5)
* ЗАДАЧА: измерение: ad_astra:mercury
* награда: numismatics:bevel ×2

## 11. to Venus
* требует (ВСЕ выполнены): [ad_astra:tier_3_rocket]
* позиция: (1.5, 9.5)
* ЗАДАЧА: измерение: ad_astra:venus
* награда: numismatics:bevel ×2

