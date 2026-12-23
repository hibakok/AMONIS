# Рецепты цепочки механизмов — по главам

Точные рецепты из `kubejs/server_scripts/main.js` (+ misc_recipes.js, remove.js).
Обозначения: «Deploy X» = установить предмет X деплоером; «Press» = пресс;
«Loop N» = количество полных циклов сборки. Chance указан в долях
(withChance(100.0)=гарантия основного продукта).

## Глава I — Rotation Mechanism (kubejs:rotation_mechanism)

Sequenced Assembly (id: kubejs:rotation_mechanism), вход: `#minecraft:wooden_slabs`:
1. Deploy create:andesite_alloy ×2 (дважды)
2. Deploy ad_astra:hammer
3. Loop 1

Альтернатива крафтом (шаблон):
```
B B B      B = create:andesite_alloy
E D E      D = ad_astra:hammer (инструмент, изнашивается 4)
E A E      E = minecraft:iron_nugget, A = #minecraft:wooden_slabs
```
Андезит: smoking гравий 900 тиков (7.5 сек за шт). Andesite alloy — стандартный
рецепт Create, но from_zinc удалён.

### andesite_machine → компоненты (stonecutting)

Из 1× kubejs:andesite_machine (8× rotation_mechanism вокруг create:andesite_casing):

| Выход ×N | | Выход ×N |
|---|---|---|
| water_wheel ×3 | | large_water_wheel ×1 |
| cart_assembler ×1 | | andesite_tunnel ×4 |
| radial_chassis ×4 | | linear_chassis ×4 |
| andesite_funnel ×4 | | basin ×2 |
| sticky_mechanical_piston ×4 | | mechanical_piston ×4 |
| rope_pulley ×2 | | weighted_ejector ×4 |
| mechanical_harvester ×1 | | mechanical_plough ×1 |
| mechanical_saw ×1 | | mechanical_drill ×1 |
| encased_chain_drive ×4 | | adjustable_chain_gearshift ×2 |
| gearshift ×2 | | clutch ×2 |
| gearbox ×4 | | gantry_carriage ×2 |
| chute ×3 | | empty_blaze_burner ×2 |
| depot ×4 | | rolling_mill ×2 (createaddition) |
| windmill_bearing ×2 | | mechanical_bearing ×2 |
| portable_storage_interface ×2 | | analog_lever ×2 |
| reversed_gearshift ×2 (create_dd) | | kinetic_motor ×2 (create_dd) |
| freewheel_clutch ×2 (create_connected) | | |

Shapeless-улучшения (andesite_machine + предмет → машина):
- compass → speedometer; propeller → encased_fan; iron_block → mechanical_press;
- whisk → mechanical_mixer; brass_hand → deployer; diamond_block → schematicannon;
- obsidian → create_connected:brake.
Конверсии: speedometer↔stressometer, gearbox↔vertical_gearbox (shapeless).

## Глава II — Valve Mechanism (create_sa:hydraulic_engine)

Sequenced Assembly (id: create_sa:hydraulic_engine_recipe), вход: kubejs:rotation_mechanism:
1. Deploy create:copper_sheet
2. Deploy #forge:glass
3. Deploy supplementaries:wrench
4. Press
5. Loop 1
Оригинальный рецепт удалён (remove.js). Предмет переименован в «Valve Mechanism».

### copper_machine → компоненты (stonecutting)

Из 1× kubejs:copper_machine (8× hydraulic_engine вокруг create:copper_casing):

| Выход ×N | | Выход ×N |
|---|---|---|
| fluid_pipe ×12 | | mechanical_pump ×2 |
| fluid_valve ×3 | | hose_pulley ×2 |
| portable_fluid_interface ×2 | | steam_engine ×2 |
| copper_valve_handle ×6 | | steam_whistle ×4 |
| fluid_tank ×2 | | fluid_vessel ×2 (create_connected) |

Shapeless-улучшения (copper_machine + предмет):
- iron_bars → item_drain; bucket → spout; copper_block → copper_backtank;
- sprinkler_head → sprinkler (create_things_and_misc); slime_block → sticky_launcher;
- pyrope_gem (blue_skies) → copper_jetpack_chestplate;
- emerald_block → copper_exoskeleton_chestplate.

## Глава II/III — Precision Mechanism (create:precision_mechanism)

Оригинальный sequenced assembly удалён. Новый (id: create:precision_mechanism),
вход: create_sa:hydraulic_engine:
1. Deploy create:brass_sheet
2. Deploy create:electron_tube
3. Deploy create:cogwheel
4. Press
5. Loop 2
Побочные продукты: brass_sheet/rose_quartz/quartz (chance 4.0).

Подготовка компонентов:
- electron_tube: Deploy create:iron_sheet + create:polished_rose_quartz
  (вместо оригинального крафта на столе; brass_hand теперь из golden_sheet).
- rose_quartz: Sequenced Assembly из AE2 certus_quartz_crystal,
  3 цикла Deploy Fluid kubejs:destabilized_redstone 50mB (id: create:rose_quartz).
- destabilized_redstone (жидкость): Mixing 3× redstone + 4× nether_wart
  → 600mB, heated.
- AE2 кварц: Mixing water 100mB + sand + 2× sugar + quartz → small_quartz_bud;
  bud растёт Sequenced Assembly (Deploy вода 100mB, loops 3) → medium → large →
  cluster; Milling cluster → 3× certus_quartz_crystal.
- Certus-решётки из лута лунных сундуков (см. kubejs_разбор.md §5).

### brass_machine → компоненты (stonecutting)

Из 1× kubejs:brass_machine (8× precision_mechanism вокруг create:brass_casing):

| Выход ×N | | Выход ×N |
|---|---|---|
| sequenced_gearshift ×2 | | rotation_speed_controller ×1 |
| mechanical_arm ×1 | | content_observer ×2 |
| stockpile_switch ×2 | | brass_funnel ×4 |
| brass_tunnel ×4 | | display_link ×2 |
| display_board ×6 | | redstone_link ×4 |
| powered_toggle_latch ×2 | | powered_latch ×2 |
| pulse_extender ×2 | | pulse_repeater ×2 |
| linked_controller ×1 | | repeater ×4 (ванилла) |
| comparator ×4 | | daylight_detector ×1 |
| smart_chute ×2 | | smart_fluid_pipe ×2 |
| clockwork_bearing ×2 | | elevator_pulley ×2 |
| contraption_controls ×2 | | redstone_contact ×2 |
| nixie_tube ×2 | | redstone_relay ×2 (createaddition) |
| portable_energy_interface ×2 | | accelerator_motor ×1 (create_dd) |
| flywheel ×1 (create_dd) | | overstress_clutch ×1 (cc) |
| sequenced_pulse_generator ×2 (cc) | | empty_fan_catalyst ×2 (cc) |
| inventory_access_port ×2 (cc) | | inventory_bridge ×2 (cc) |
| redstone_randomizer ×2 (quark) | | |

Shapeless-улучшения (brass_machine + предмет):
- crafting_table → mechanical_crafter ×3;
- glowstone_dust → torchmaster:feral_flare_lantern;
- crushing_wheel → mechanical_roller;
- speedometer → create_connected:centrifugal_clutch.

## Глава IV — Locomotive Mechanism (kubejs:locomotive_mechanism)

Sequenced Assembly (id: kubejs:locomotive_mechanism), вход: create:precision_mechanism:
1. Deploy create:sturdy_sheet
2. Deploy minecraft:slime_ball
3. Deploy alexscaves:metal_rebar ×2 (дважды)
4. Press
5. Loop 2
Побочные: smile_ball/metal_rebar/ferrousslime_ball/powdered_obsidian (chance 6).

sturdy_sheet — оригинальный рецепт Create (pressing). metal_rebar:
- Cutting alexscaves:scrap_metal ×1 → 2× metal_rebar (500 тиков);
- оригинальный рецепт удалён.
Travel anchors/staff теперь требуют locomotive_mechanism вместо iron_ingot.

### obsidian_machine → компоненты (stonecutting)

Из 1× kubejs:obsidian_machine (8× locomotive_mechanism вокруг create:railway_casing):

| Выход ×N |
|---|
| railways:track_coupler ×2, semaphore ×2, remote_lens ×1, track_switch_brass ×2 |
| create:track_observer ×2, track_station ×2, track_signal ×2, schedule ×4 |
| create:controls ×1, railways:track_switch_andesite ×2 |
| railways:portable_fuel_interface ×2, railways:fuel_tank ×2 |

toms_storage:ts.adv_wireless_terminal: Mechanical Crafting из
locomotive_mechanism + wireless_terminal + netherite_ingot (вертикально).

## Глава V — Steel Mechanism (tfmg:steel_mechanism)

Sequenced Assembly (id: tfmg:steel_mechanism), вход: kubejs:locomotive_mechanism:
1. Deploy tfmg:heavy_plate
2. Deploy tfmg:steel_ingot
3. Deploy tfmg:aluminum_ingot
4. Deploy tfmg:screw
5. Deploy tfmg:screwdriver
6. Loop 2
Побочный: tfmg:screw (chance 12). Оригинал удалён (remove.js).

Сталь и металлургия TFMG:
- molten_steel 112mB + tfmg:ingot_mold → Compacting → steel_ingot (+инgot_mold).
- bauxite: Mechanical Crafting (cinder_flour вокруг red_sand).
- magnetic_ingot: charging createaddition (15000 FE) из steel_ingot.
- create_optical машины: замена корпусов на steel_mechanism.

## Глава VI — ракетное топливо

Mixing (superheated): tfmg:diesel 700mB + createaddition:bioethanol 400mB
→ ad_astra:fuel 400mB. Оригинальные fuel_conversion удалены, ad_astra:fuel
рецепты удалены (только этот путь).

## Глава VII — Infernal Mechanism (create_dd:infernal_mechanism)

Sequenced Assembly (id: create_dd:infernal_mechanism), вход: tfmg:steel_mechanism:
1. Filling tfmg:gasoline 25mB
2. Deploy create_things_and_misc:crushed_magma
3. Deploy create_dd:ember_alloy
4. Press
5. Loop 2
Побочные: rod_mystic_coal/crushed_magma/cinder_flour (chance 5).

Подготовка:
- crushed_magma: Crushing minecraft:magma_block (100 тиков): 2× (100%) +
  1× (25%); оригинального рецепта create_things_and_misc не было — добавлен.
- mystic coal: rolling createaddition из ingot_mystic_coal → 3× rod_mystic_coal;
  mystic_coal_block — enchanting_apparatus Ars (4000 source:
  arcane_crystal_dust + prismarine_crystals + glow_ink_sac вокруг coal_block).
- blaze_rod: Sequenced Assembly из rod_mystic_coal (Deploy blue_skies:fiery_beans,
  Filling lava 250mB ×2, Press; loop 1). Оригинальный blaze-крафт (стойло/дроп)
  оставлен; create:crushing/blaze_rod удалён (блейз-порошок только:
  create_optical:focusing blaze_rod → 3× blaze_powder, 50 тиков, beam type 2).
- Haunting coal_block → diamond_shard (0.4/0.2@2/0.05@3).
- balancedflight:flight_anchor: Sequenced Assembly из beacon (Deploy
  precision_mechanism, sealed_mechanism, infernal_mechanism, railway_casing,
  #forge:glass, golden_feather; loop 1) — оригинал удалён.

## Главы VIII — Ракеты (Ad Astra)

Все оригинальные рецепты ракет/скафандров удалены. Новое:

- tier_1_plating: SA из infernal_mechanism (Deploy forbidden_arcanus:
  mundabitur_dust ×2, corrupti_dust ×2, tfmg:heavy_plate; Press; loop 1).
- tier_1_rocket: Mechanical Crafting:
  ```
     N    
    BBB   
    BTB   
    BTB   
    BSB   
    BXB   
   FRXRF  
   F E F  
  ```
  F=rocket_fin, T=steel_tank, R=tfmg:radial_engine, X=tfmg:turbine_engine,
  E=steel_engine, B=tier_1_plating, S=#create:seats, N=rocket_nose_cone.
  (nose_cone: lightning_rod заменён на whirlwind_prism; steel_engine:
  infernal_mechanism вместо #forge:plates/steel).
- Moon: moon_stone = Compacting stone + ae2:sky_dust; Crushing moon_stone →
  moon_sand; desh_ingot = Mixing cheese + ironwood_ingot + moon_sand (heated).
- tier_2_plating: SA из tier_1_plating (Deploy desh_plate; Press; loops 4).
- tier_2_rocket: как tier_1, но A=ae2:controller, T=desh_tank, E=desh_engine,
  B=tier_2_plating.
- sol_ingot: Deploy create_dd:mithril_ingot + mowziesmobs:sol_visage
  (keepHeldItem); ostrum_ingot = imbuement Ars Nouveau sol_ingot (4000 source).
- tier_3_plating: SA из tier_2_plating (Deploy ostrum_plate; Press; loops 8).
- tier_3_rocket: 9-рядный Mechanical Crafting (large_radial_engine ×2,
  turbine_engine, ae2:controller, ostrum_engine/tank, tier_3_plating).
- tier_4_plating: SA из tier_3_plating (Deploy calorite_plate; Press; loop 1).
- calorite_ingot: smoking iceandfire:dragonsteel_lightning_ingot 1500 тиков.
- tier_4_rocket: 9-рядный крафт с large_radial_engine ×4, calorite_engine,
  calorite_tank, tier_4_plating, ae2:controller ×4.
- oxygen_loader: redstone_block заменён на create_dd:infernal_mechanism.

## Глава IX — Calculation Mechanism (create_dd:calculation_mechanism)

Sequenced Assembly (id: create_dd:calculation_mechanism), вход: create_dd:infernal_mechanism:
1. Deploy create_dd:refined_radiance_sheet
2. Deploy create_dd:tin_sheet
3. Deploy createaddition:copper_spool
4. Deploy create_optical:optical_device
5. Press
6. Loop 2
Побочные: copper_spool/chromatic_compound/electron_tube (chance 5).
Оригиналы (create_dd sequenced_assembly) удалены.

Компоненты:
- shimmer (жидкость): Mixing (superheated) 9 видов quark corundum_cluster →
  850mB. aethersite = andesite + shimmer 200mB (Filling);
  frozen_nugget = compound_base + shimmer 200mB.
- chromatic_compound: Mixing 2× (superheated): polished_spectral_ruby +
  ae2:matter_ball + chromatic_waste 500mB. Оригинал удалён.
- overcharge_alloy: charging createaddition из chromatic_compound (2 000 000 FE);
  оригинал (compat) удалён.
- Paint balls: Crushing quantum_entangled_singularity (chance 0.06 каждый цвет);
  lumen: Mixing paint_ball + alexscaves rock_candy + shimmer (superheated);
  emptying-цепочка lumen→lumen→…→matter_ball даёт chromatic_waste.
- create_connected:control_chip: SA из golden_sheet (Deploy brass_nugget,
  electrum_nugget; loops 32) — оригинал удалён.

## Глава X — Integrated Circuit и процессоры AE2

- integrated_circuit: SA (id: create_dd:integrated_circuit) из calculation_mechanism:
  Deploy overcharge_alloy_sheet, create_connected:control_chip,
  minecraft:glowstone_dust, tfmg:resistor_, tfmg:capacitor_; loop 1. Оригинал удалён.
- AE2 печатные платы (createappliedkinetics):
  - printed_calculation_processor: SA из integrated_circuit (Deploy
    charged_certus_quartz_crystal, calculation_processor_press (keep), Press).
  - printed_engineering_processor: SA из integrated_circuit (Deploy diamond,
    engineering_processor_press (keep), Press).
  - printed_logic_processor: SA из integrated_circuit (Deploy golden_sheet,
    logic_processor_press (keep), Press).
  Прессы — лут лунных сундуков (15% каждый).
- ae2:silicon: Mixing #forge:sand + clay_ball → kubejs:siliceous_compound;
  blasting siliceous_compound → silicon. Оригинал удалён.
- ae2:sky_dust: Crushing sky_stone_block (800 тиков): 1× (100%) + 1× (10%).

## Финал — Интегрированный и индуктивный механизмы, фрагменты Хроник

- integrated_mechanism («Painfull mechanism»): SA из integrated_circuit,
  Deploy: ars_elemental:base_bangle, lesser_earth/air/water/fire_focus,
  twilightforest:magic_map_focus; **loops 64**.
- inductive_mechanism: SA из kubejs:tier_3_plating, Deploy/Filling:
  ad_astra:fuel 100mB, forbidden_arcanus:arcane_chiseled_darkstone,
  create_optical:rose_quartz_catalyst_coil, purifying_soap,
  irons_spellbooks:legendary_ink, forbidden_arcanus:dark_matter; **loops 64**.
- chronicles_fragment_head: 9×9 Mechanical Crafting (inductive_mechanism,
  forest_ravager, deforester_saw, 6 оружий simplyswords, ring_hungerless,
  infinity_card, dimension_card, infinity_wand, diamond_heart, sky_block,
  nether_brick_casing, warp_stone, resistor, antique_ink, ambrosium_block,
  zanite_block, enchanted_gravitite, rotor, scales/dragon/lightning,
  stargaze_singularity).
- chronicles_fragment_wings: 9×9 (integrated_mechanism, dark_nether_star_block,
  blaze_gold, end_crystal, heart_of_the_sea, fermented_spider_eye,
  amber_monolith ×2, эликсиры greater, disk_drive_256k, cinder_brick_slab,
  galena_gauntlet, telecore, tesla_bulb, ambersol, pearl, darkened_apple,
  moth_ball, sundae, conversion_crucible, straddlite_block, numismatics:sun,
  scales/dragon/ice).
- chronicles_fragment_body: 9×9 (spatial_cell_component_128, spatial_anchor,
  quantum_ring, mark_of_mastery, ars_elemental-эссенции, 4 тотема
  betterarcheology, death_totem, heat_engine, sculk_transmitter,
  item_homeward_pearl, energized_core, ice_crystal, flight_anchor,
  transmuting_elixir, 4 призмы forbidden_arcanus, eternal_stella,
  shiny_scales, scales/dragon/fire, block_portal_crown).
- kubejs:create_chronicles: Mechanical Crafting 3×3: head + wings + body.

## Misc-рецепты прочих скриптов

- alexs_caves.js: toxic_paste (slime_ball + acid 500mB), ambersol (Mixing
  heated), amber_curiosity (Crushing amber 30%), abyssmarine (Compacting
  obsidian+prismarine), muck (Crushing abyssmarine 100/70/50/20%),
  splashing-ржавчина (scrap_metal/metal_rebar/scaffolding/barrel → rusty_*).
- ars_noveau.js: warp_scroll — rod_mystic_coal вместо ляписа; dominion_wand =
  enchanting_apparatus (2 source_gem + gold_ingot вокруг create:wrench);
  storage_lectern = enchanting_apparatus (3 item_vault + 3 precision_mechanism
  вокруг lectern).
- irons_and_spell_books.js: чернила Mixing (common 30% из 2 arcane_essence +
  ink 300mB + 3 glass_bottle; uncommon из 4 эссенции + copper + 4 common;
  rare — heated + iron; epic — heated + gold; legendary — superheated +
  amethyst_shard). Crushing scroll → common_ink 100% + 30% + uncommon 10%.
  cinder_essence: Mixing 6 arcane_essence + 2 blaze_powder + netherite_scrap
  (superheated) → 4×.
- arcane_essence (main.js): Mixing superheated 2× lapis + 2× blaze_powder +
  create:experience_nugget → 7× arcane_essence.
- misc_recipes.js: еда Farmer's Delight через Mixing/SA (полный список в
  файле скрипта); возобновляемые (dirt, basalt, tuff, end_stone, glowstone из
  soul_sand 10/4%, moss, netherrack из deadrock SA, quark jasper/shale/myalite);
  окисление меди Splashing; переработка снаряжения Crushing (точные шансы в
  скрипте: например diamond_chestplate → diamond 100/30/10/5%); Twilight
  блоки (mazestone, underbrick, deadrock, castle_brick, rune bricks/doors
  через corundum_cluster); ventium_ingot → iron_ingot (Splashing).
