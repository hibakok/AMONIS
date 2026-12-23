# Порядок прохождения: Chapter X: Applied Energetics 2

Файл главы: `chapter_x_applied_energetics.snbt`. Квестов: 58.
Порядок: топологическая сортировка по зависимостям
(зависимый квест идёт ПОСЛЕ своих зависимостей; при равных
возможностях — сверху вниз по сетке).

## 1. Virtual Storage System
* требует (ВСЕ выполнены): [create_dd:calculation_mechanism] (глава chapter_ix_calculation_mechanism)
* позиция: (-1.5, -3.0)
* ЗАДАЧА: отметить: Click to Acknowledge
* награда: numismatics:bevel ×1

## 2. [minecraft:sand]
* требует (ВСЕ выполнены): [create_dd:calculation_mechanism] (глава chapter_ix_calculation_mechanism)
* позиция: (-5.5, 0.0)
* ЗАДАЧА: получить: minecraft:sand

## 3. [minecraft:clay_ball]
* требует (ВСЕ выполнены): [create_dd:calculation_mechanism] (глава chapter_ix_calculation_mechanism)
* позиция: (-5.5, 2.0)
* ЗАДАЧА: получить: minecraft:clay_ball

## 4. [create_dd:integrated_circuit]
* требует (ВСЕ выполнены): [create_dd:calculation_mechanism] (глава chapter_ix_calculation_mechanism)
* позиция: (3.0, 2.5)
* ЗАДАЧА: получить: create_dd:integrated_circuit
* награда: numismatics:bevel ×1

## 5. [ae2:sky_stone_block]
* требует (ВСЕ выполнены): Virtual Storage System
* позиция: (-1.5, -1.0)
* ЗАДАЧА: получить: ae2:sky_stone_block
* ЗАДАЧА: получить: ae2:calculation_processor_press
* ЗАДАЧА: получить: ae2:engineering_processor_press
* ЗАДАЧА: получить: ae2:logic_processor_press
* ЗАДАЧА: получить: ae2:silicon_press
* награда: numismatics:bevel ×1

## 6. [itemfilters:tag]
* требует (ВСЕ выполнены): Virtual Storage System
* позиция: (0.0, -1.0)
* ЗАДАЧА: получить: itemfilters:tag
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 7. [kubejs:siliceous_compound]
* требует (ВСЕ выполнены): [minecraft:clay_ball]; [minecraft:sand]
* позиция: (-4.5, 1.0)
* ЗАДАЧА: получить: kubejs:siliceous_compound

## 8. [ae2:printed_calculation_processor]
* требует (ВСЕ выполнены): [create_dd:integrated_circuit]
* позиция: (0.5, 2.5)
* ЗАДАЧА: получить: ae2:printed_calculation_processor
* ЗАДАЧА: получить: ae2:printed_engineering_processor
* ЗАДАЧА: получить: ae2:printed_logic_processor
* награда: numismatics:bevel ×1

## 9. [ae2:silicon]
* требует (ВСЕ выполнены): [create_dd:calculation_mechanism] (глава chapter_ix_calculation_mechanism); [kubejs:siliceous_compound]
* позиция: (-3.0, 1.0)
* ЗАДАЧА: получить: ae2:silicon
* награда: numismatics:bevel ×1

## 10. [ae2:printed_silicon]
* требует (ВСЕ выполнены): [ae2:silicon]; [ae2:sky_stone_block]
* позиция: (-1.5, 1.0)
* ЗАДАЧА: получить: ae2:printed_silicon
* награда: numismatics:bevel ×1

## 11. [ae2:logic_processor]
* требует (хотя бы ОДНА выполнена): [ae2:printed_silicon]; [ae2:printed_calculation_processor]
* позиция: (-1.5, 4.0)
* ЗАДАЧА: получить: ae2:logic_processor
* ЗАДАЧА: получить: ae2:calculation_processor
* ЗАДАЧА: получить: ae2:engineering_processor
* награда: numismatics:bevel ×1

## 12. [ae2:energy_acceptor]
* требует (ВСЕ выполнены): [ae2:logic_processor]
* позиция: (-9.5, 7.0)
* ЗАДАЧА: получить: ae2:energy_acceptor
* ЗАДАЧА: получить: createappliedkinetics:energy_provider
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 13. Quantum Network Bridge
* требует (ВСЕ выполнены): [ae2:logic_processor]
* позиция: (-8.0, 7.0)
* ЗАДАЧА: получить: ae2:quantum_ring
* ЗАДАЧА: получить: ae2:quantum_link
* ЗАДАЧА: получить: ae2:quantum_entangled_singularity
* награда: опыт ×100
* награда: numismatics:bevel ×1

## 14. [ae2:wireless_access_point]
* требует (ВСЕ выполнены): [ae2:logic_processor]
* позиция: (-6.5, 7.0)
* ЗАДАЧА: получить: ae2:wireless_access_point
* ЗАДАЧА: получить: ae2:wireless_booster
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 15. Fluix Crystal
* требует (ВСЕ выполнены): [ae2:logic_processor]
* позиция: (-5.0, 7.0)
* ЗАДАЧА: получить: ae2:fluix_dust
* ЗАДАЧА: получить: ae2:fluix_crystal
* награда: ae2:fluix_dust ×4
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 16. The... Weapons?
* требует (ВСЕ выполнены): [ae2:logic_processor]
* позиция: (-2.5, 7.0)
* ЗАДАЧА: получить: ae2:charged_staff
* ЗАДАЧА: получить: ae2:entropy_manipulator
* ЗАДАЧА: получить: ae2:matter_cannon
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 17. Auto-Crafting
* требует (ВСЕ выполнены): [ae2:logic_processor]
* позиция: (0.0, 7.0)
* ЗАДАЧА: получить: itemfilters:tag
* ЗАДАЧА: получить: ae2:pattern_access_terminal
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 18. Spatial IO
* требует (ВСЕ выполнены): [ae2:logic_processor]
* позиция: (4.5, 7.0)
* ЗАДАЧА: получить: ae2:spatial_io_port
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 19. The IO
* требует (ВСЕ выполнены): [ae2:logic_processor]
* позиция: (10.0, 7.0)
* ЗАДАЧА: получить: itemfilters:tag
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 20. [ae2:energy_cell]
* требует (ВСЕ выполнены): [ae2:energy_acceptor]
* позиция: (-9.5, 8.5)
* ЗАДАЧА: получить: ae2:energy_cell
* ЗАДАЧА: получить: ae2:dense_energy_cell
* награда: опыт ×100
* награда: numismatics:bevel ×1

## 21. [ae2:wireless_terminal]
* требует (ВСЕ выполнены): [ae2:wireless_access_point]
* позиция: (-6.5, 8.5)
* ЗАДАЧА: получить: ae2:wireless_terminal
* ЗАДАЧА: получить: ae2:wireless_crafting_terminal
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 22. Spatial Pylon
* требует (ВСЕ выполнены): Spatial IO
* позиция: (4.5, 8.5)
* ЗАДАЧА: получить: ae2:spatial_pylon
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 23. Forgot to Mention
* требует (ВСЕ выполнены): The IO
* позиция: (6.5, 8.5)
* ЗАДАЧА: получить: ae2:quartz_fiber
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 24. P2P Tunnels
* требует (ВСЕ выполнены): The IO
* позиция: (8.0, 8.5)
* ЗАДАЧА: получить: ae2:me_p2p_tunnel
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 25. [ae2:export_bus]
* требует (ВСЕ выполнены): The IO
* позиция: (9.5, 8.5)
* ЗАДАЧА: получить: ae2:export_bus
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 26. [ae2:storage_bus]
* требует (ВСЕ выполнены): The IO
* позиция: (11.0, 8.5)
* ЗАДАЧА: получить: ae2:storage_bus
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 27. [ae2:import_bus]
* требует (ВСЕ выполнены): The IO
* позиция: (12.5, 8.5)
* ЗАДАЧА: получить: ae2:import_bus
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 28. Patterns
* требует (ВСЕ выполнены): Auto-Crafting
* позиция: (-2.0, 9.0)
* ЗАДАЧА: получить: ae2:pattern_encoding_terminal
* ЗАДАЧА: получить: ae2:blank_pattern
* награда: ae2:blank_pattern ×8
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 29. [ae2:level_emitter]
* требует (ВСЕ выполнены): Auto-Crafting
* позиция: (0.0, 9.0)
* ЗАДАЧА: получить: ae2:level_emitter
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 30. [itemfilters:id_regex]
* требует (ВСЕ выполнены): Auto-Crafting
* позиция: (2.0, 9.0)
* ЗАДАЧА: получить: itemfilters:id_regex
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 31. Basic Cabling
* требует (ВСЕ выполнены): Fluix Crystal
* позиция: (-5.0, 9.5)
* ЗАДАЧА: получить: itemfilters:tag
* ЗАДАЧА: получить: itemfilters:tag
* ЗАДАЧА: получить: itemfilters:tag
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 32. Color Applicator
* требует (ВСЕ выполнены): Basic Cabling
* позиция: (-3.5, 8.5)
* ЗАДАЧА: получить: ae2:color_applicator
* награда: опыт ×100
* награда: numismatics:bevel ×1

## 33. Cable Anchor
* требует (ВСЕ выполнены): Basic Cabling
* позиция: (-3.5, 9.5)
* ЗАДАЧА: получить: itemfilters:tag
* ЗАДАЧА: получить: ae2:cable_anchor
* ЗАДАЧА: получить: ae2:name_press
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 34. [ae2:energy_card]
* требует (ВСЕ выполнены): [ae2:energy_cell]
* позиция: (-9.5, 10.0)
* ЗАДАЧА: получить: ae2:energy_card
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 35. [itemfilters:id_regex]
* требует (ВСЕ выполнены): Spatial Pylon
* позиция: (3.5, 10.0)
* ЗАДАЧА: получить: itemfilters:id_regex
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 36. [ae2:spatial_anchor]
* требует (ВСЕ выполнены): Spatial Pylon
* позиция: (5.5, 10.0)
* ЗАДАЧА: получить: ae2:spatial_anchor
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 37. [ae2:memory_card]
* требует (ВСЕ выполнены): P2P Tunnels
* позиция: (8.0, 10.0)
* ЗАДАЧА: получить: ae2:memory_card
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 38. [ae2:formation_plane]
* требует (ВСЕ выполнены): [ae2:export_bus]
* позиция: (9.5, 10.0)
* ЗАДАЧА: получить: ae2:formation_plane
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 39. [ae2:capacity_card]
* требует (ВСЕ выполнены): [ae2:storage_bus]
* позиция: (10.5, 10.0)
* ЗАДАЧА: получить: ae2:capacity_card
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 40. [ae2:fuzzy_card]
* требует (ВСЕ выполнены): [ae2:storage_bus]
* позиция: (11.5, 10.0)
* ЗАДАЧА: получить: ae2:fuzzy_card
* ЗАДАЧА: получить: ae2:inverter_card
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 41. [ae2:annihilation_plane]
* требует (ВСЕ выполнены): [ae2:import_bus]
* позиция: (12.5, 10.0)
* ЗАДАЧА: получить: ae2:annihilation_plane
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 42. Advanced Cabling
* требует (ВСЕ выполнены): Basic Cabling
* позиция: (-3.5, 10.5)
* ЗАДАЧА: получить: itemfilters:tag
* ЗАДАЧА: получить: itemfilters:tag
* награда: опыт ×10
* награда: ae2:quartz_fiber ×2
* награда: numismatics:bevel ×1

## 43. [ae2:molecular_assembler]
* требует (ВСЕ выполнены): Patterns
* позиция: (-2.0, 10.5)
* ЗАДАЧА: получить: ae2:molecular_assembler
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 44. Redstone-Controlled ME
* требует (ВСЕ выполнены): [ae2:level_emitter]
* позиция: (0.0, 10.5)
* ЗАДАЧА: получить: ae2:redstone_card
* ЗАДАЧА: получить: ae2:toggle_bus
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 45. [itemfilters:id_regex]
* требует (ВСЕ выполнены): [itemfilters:id_regex]
* позиция: (2.0, 10.5)
* ЗАДАЧА: получить: itemfilters:id_regex
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 46. [ae2:controller]
* требует (ВСЕ выполнены): Basic Cabling
* позиция: (-5.0, 12.0)
* ЗАДАЧА: получить: ae2:controller
* награда: опыт ×100
* награда: numismatics:bevel ×1
* награда: numismatics:cog ×5

## 47. [ae2:speed_card]
* требует (ВСЕ выполнены): [ae2:molecular_assembler]
* позиция: (-2.0, 12.0)
* ЗАДАЧА: получить: ae2:speed_card
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 48. [ae2:crafting_card]
* требует (ВСЕ выполнены): Redstone-Controlled ME
* позиция: (0.0, 12.0)
* ЗАДАЧА: получить: ae2:crafting_card
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 49. [itemfilters:id_regex]
* требует (ВСЕ выполнены): [itemfilters:id_regex]
* позиция: (2.0, 12.0)
* ЗАДАЧА: получить: itemfilters:id_regex
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 50. The Storage
* требует (ВСЕ выполнены): [ae2:controller]
* позиция: (-5.0, 13.75)
* ЗАДАЧА: получить: ae2:chest
* ЗАДАЧА: получить: ae2:drive
* награда: опыт ×100
* награда: numismatics:bevel ×1

## 51. [ae2:cell_workbench]
* требует (ВСЕ выполнены): The Storage
* позиция: (-7.5, 15.5)
* ЗАДАЧА: получить: ae2:cell_workbench
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 52. Creating your first Storage Cell
* требует (ВСЕ выполнены): The Storage
* позиция: (-5.0, 15.5)
* ЗАДАЧА: получить: ae2:cell_component_1k
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 53. [ae2:io_port]
* требует (ВСЕ выполнены): The Storage
* позиция: (-3.0, 15.5)
* ЗАДАЧА: получить: ae2:io_port
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 54. [ae2:void_card]
* требует (ВСЕ выполнены): [ae2:cell_workbench]
* позиция: (-8.0, 17.0)
* ЗАДАЧА: получить: ae2:void_card
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 55. [ae2:equal_distribution_card]
* требует (ВСЕ выполнены): [ae2:cell_workbench]
* позиция: (-7.0, 17.0)
* ЗАДАЧА: получить: ae2:equal_distribution_card
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 56. Item Storage
* требует (ВСЕ выполнены): Creating your first Storage Cell
* позиция: (-6.0, 17.0)
* ЗАДАЧА: получить: ae2:item_storage_cell_1k
* награда: опыт ×10
* награда: ae2:item_cell_housing ×1
* награда: numismatics:bevel ×1

## 57. Fluid Storage
* требует (ВСЕ выполнены): Creating your first Storage Cell
* позиция: (-5.0, 17.0)
* ЗАДАЧА: получить: itemfilters:id_regex
* награда: опыт ×10
* награда: numismatics:bevel ×1

## 58. [itemfilters:id_regex]
* требует (ВСЕ выполнены): Creating your first Storage Cell
* позиция: (-4.0, 17.0)
* ЗАДАЧА: получить: itemfilters:id_regex
* награда: опыт ×10
* награда: numismatics:bevel ×1

