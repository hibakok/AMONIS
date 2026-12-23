# Порядок прохождения: Space Exploration III: To Glacio

Файл главы: `space_exploration_iii_to_glacio.snbt`. Квестов: 11.
Порядок: топологическая сортировка по зависимостям
(зависимый квест идёт ПОСЛЕ своих зависимостей; при равных
возможностях — сверху вниз по сетке).

## 1. <kill>
* требует (ВСЕ выполнены): to Venus (глава space_exploration_ii_to_venus)
* позиция: (1.0, -6.5)
* ЗАДАЧА: убить: iceandfire:lightning_dragon ×1
* награда: numismatics:bevel ×4

## 2. [iceandfire:lightning_dragon_blood]
* требует (ВСЕ выполнены): to Venus (глава space_exploration_ii_to_venus)
* позиция: (-0.5, -1.5)
* ЗАДАЧА: получить: iceandfire:lightning_dragon_blood
* награда: numismatics:bevel ×4

## 3. [iceandfire:dragon_stick]
* требует (ВСЕ выполнены): <kill>
* позиция: (1.0, -4.5)
* ЗАДАЧА: получить: iceandfire:dragon_stick
* ЗАДАЧА: получить: iceandfire:dragon_horn
* ЗАДАЧА: получить: iceandfire:dragon_flute
* ЗАДАЧА: получить: iceandfire:summoning_crystal_lightning
* награда: numismatics:bevel ×4

## 4. Build a Dragonforge
* требует (ВСЕ выполнены): [iceandfire:dragon_stick]
* позиция: (1.0, -2.5)
* ЗАДАЧА: получить: iceandfire:dragonforge_lightning_input
* ЗАДАЧА: получить: iceandfire:dragon_bone_block
* ЗАДАЧА: получить: iceandfire:dragonforge_lightning_brick
* ЗАДАЧА: получить: iceandfire:dragonforge_lightning_core_disabled
* награда: numismatics:bevel ×4

## 5. [iceandfire:dragonsteel_lightning_ingot]
* требует (ВСЕ выполнены): [iceandfire:lightning_dragon_blood]; Build a Dragonforge
* позиция: (1.0, -0.5)
* ЗАДАЧА: получить: iceandfire:dragonsteel_lightning_ingot
* награда: numismatics:bevel ×4

## 6. [ad_astra:calorite_ingot]
* требует (ВСЕ выполнены): [iceandfire:dragonsteel_lightning_ingot]
* позиция: (1.0, 1.5)
* ЗАДАЧА: получить: ad_astra:calorite_ingot
* награда: numismatics:bevel ×4

## 7. [ad_astra:calorite_plate]
* требует (ВСЕ выполнены): [ad_astra:calorite_ingot]
* позиция: (1.0, 3.5)
* ЗАДАЧА: получить: ad_astra:calorite_plate

## 8. Craft a Jet Suit
* требует (ВСЕ выполнены): [ad_astra:calorite_plate]
* позиция: (1.0, 5.5)
* ЗАДАЧА: получить: ad_astra:jet_suit_helmet
* ЗАДАЧА: получить: ad_astra:jet_suit
* ЗАДАЧА: получить: ad_astra:jet_suit_pants
* ЗАДАЧА: получить: ad_astra:jet_suit_boots
* награда: numismatics:bevel ×4

## 9. [ad_astra:tier_4_rocket]
* требует (ВСЕ выполнены): Craft a Jet Suit
* позиция: (1.0, 7.5)
* ЗАДАЧА: получить: ad_astra:tier_4_rocket
* награда: numismatics:bevel ×4

## 10. to Glacio
* требует (ВСЕ выполнены): [ad_astra:tier_4_rocket]
* позиция: (1.0, 9.5)
* ЗАДАЧА: достижение: ad_astra:interstellar
* награда: numismatics:bevel ×4

## 11. THE END!!!!
* требует (ВСЕ выполнены): to Glacio
* позиция: (1.0, 12.0)
* ЗАДАЧА: отметить: &aSee you on the next adventure!
* награда: kubejs:engineer_badge ×1
* награда: numismatics:crown ×20

