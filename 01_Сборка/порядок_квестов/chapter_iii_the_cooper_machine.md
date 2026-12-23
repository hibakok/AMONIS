# Порядок прохождения: Chapter II: The Valve Machine

Файл главы: `chapter_iii_the_cooper_machine.snbt`. Квестов: 11.
Порядок: топологическая сортировка по зависимостям
(зависимый квест идёт ПОСЛЕ своих зависимостей; при равных
возможностях — сверху вниз по сетке).

## 1. Copper Ore
* требует (ВСЕ выполнены): Building the Rotation Mechanism (глава chapter_i_the_andesite_machine)
* позиция: (-3.0, 1.5)
* ЗАДАЧА: получить: minecraft:copper_ingot
* награда: случайная награда

## 2. Sand
* требует (ВСЕ выполнены): Building the Rotation Mechanism (глава chapter_i_the_andesite_machine)
* позиция: (-1.0, 1.5)
* ЗАДАЧА: получить: itemfilters:tag
* награда: случайная награда

## 3. [supplementaries:wrench]
* требует (ВСЕ выполнены): Building the Rotation Mechanism (глава chapter_i_the_andesite_machine)
* позиция: (1.0, 4.5)
* ЗАДАЧА: получить: supplementaries:wrench
* награда: случайная награда

## 4. [create:copper_sheet]
* требует (ВСЕ выполнены): Copper Ore
* позиция: (-3.0, 4.5)
* ЗАДАЧА: получить: create:copper_sheet
* награда: случайная награда

## 5. [minecraft:glass]
* требует (ВСЕ выполнены): Sand
* позиция: (-1.0, 4.5)
* ЗАДАЧА: получить: minecraft:glass
* награда: случайная награда

## 6. [create_sa:hydraulic_engine]
* требует (хотя бы ОДНА выполнена): [minecraft:glass]; [supplementaries:wrench]; [create:copper_sheet]
* позиция: (-0.9, 6.75)
* ЗАДАЧА: получить: create_sa:hydraulic_engine
* награда: create_sa:hydraulic_engine ×8
* награда: create:deployer ×2
* награда: выбор награда
* награда: выбор награда

## 7. [kubejs:copper_machine]
* требует (ВСЕ выполнены): [create_sa:hydraulic_engine]
* позиция: (-0.9, 9.75)
* ЗАДАЧА: получить: kubejs:copper_machine
* награда: create:filter ×1
* награда: выбор награда
* награда: выбор награда
* награда: выбор награда
* награда: выбор награда
* награда: kubejs:copper_machine ×2
* награда: create:spout ×1

## 8. [create_dd:sap_bucket]
* требует (ВСЕ выполнены): [kubejs:copper_machine]
* позиция: (3.0, 1.5)
* ЗАДАЧА: получить: create_dd:sap_bucket
* награда: create:experience_nugget ×5
* награда: случайная награда

## 9. [create_dd:raw_rubber]
* требует (ВСЕ выполнены): [create_dd:sap_bucket]
* позиция: (3.0, 4.5)
* ЗАДАЧА: получить: create_dd:raw_rubber
* награда: create:experience_nugget ×5
* награда: случайная награда

## 10. [create_dd:rubber]
* требует (ВСЕ выполнены): [create_dd:raw_rubber]
* позиция: (3.0, 7.0)
* ЗАДАЧА: получить: create_dd:rubber
* награда: create:experience_nugget ×5
* награда: случайная награда

## 11. Belts
* требует (ВСЕ выполнены): [create_dd:rubber]
* позиция: (3.0, 10.0)
* ЗАДАЧА: получить: create:belt_connector
* награда: create:belt_connector ×10
* награда: moped:copper_moped_item ×1
* награда: moped:moped_key ×1
* награда: выбор награда

