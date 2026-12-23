# Глава: chapter_x_applied_energetics (продолжение 2)

* описание: Up to 6 Assemblers can be connected to a single Pattern Provider for parallel crafting. 
* описание: Each Assembler has a slot for a crafting pattern and can operate standalone when powered.
* задачи:
  * [получить предмет] ae2:molecular_assembler
* награды:
  * опыт: 10
  * numismatics:bevel

### Квест «Redstone-Controlled ME»
* зависимость: 4BEC405C5EC58218
* позиция на сетке: (0.0, 10.5)
* описание: Individual ME devices can also be configured to respond to redstone signals. When upgraded with a Redstone Card, a device can be configured to do work only when powered with redstone or otherwise as needed.
* описание: This behavour can also apply to entire sections of an ME network by using an ME Toggle Bus. This allows a section of the network on the other side of the bus to come online only when the bus is powered by redstone, or to go offline if using an inverted toggle bus.
* задачи:
  * [получить предмет] ae2:redstone_card
  * [получить предмет] ae2:toggle_bus
* награды:
  * опыт: 10
  * numismatics:bevel

### Квест «15B4189EFAD4B6E2»
* зависимость: 06252C87B61A19F3
* позиция на сетке: (2.0, 10.5)
* описание: The Crafting Co-Processing Unit helps speed up crafting jobs by allowing pattern providers to either send items out to their connected devices faster or to work concurrently to make multiple required ingredients.
* описание: The base AE2 co-processor provides one co-processor "thread".
* задачи:
  * [получить предмет] itemfilters:id_regex +NBT:{"value": "(.*)crafting_accelerator"}
* награды:
  * опыт: 10
  * numismatics:bevel

### Квест «3D2DDC65DED45F4A»
* зависимость: 52E7496E0A9118F6
* позиция на сетке: (-5.0, 12.0)
* описание: The last piece of the puzzle for any large ME network is the ME Controller.
* описание: A controller supplies an ME Network with a far larger number of channels than the standard 8 channels for ad-hoc networks, providing 32 channels out of each face of the block for a total of 216 channels.
* описание: That's only for a single-block controller, however, since the ME Controller is in fact a multi-block structure. The controller can be up to 7x7x7 blocks in size and can come in any freeform arrangement within that maximum size. Each individual block can then provide its own separate set of channels, so long as no single controller block is surrounded by 4 other blocks along the same plane.
* описание: An ME Network may only contain one multiblock controller at any given time. Attempting to connect more than one controller on separate parts of the network will cause a conflict, shutting down the whole network.
* задачи:
  * [получить предмет] ae2:controller
* награды:
  * опыт: 100
  * numismatics:bevel
  * numismatics:cog ×5

### Квест «32728BD9BD6384F3»
* зависимость: 2506598B0A22BE75
* позиция на сетке: (-2.0, 12.0)
* описание: The Acceleration Card, depending on the device being upgraded with it, will either increase the speed at which the device operates or allow the device to carry out more operations in one go.
* описание: In the case of the Molecular Assembler, a full set of 5 cards reduces the time taken for the MA to fulfil a craft from one second (with no cards) to one tick.
* задачи:
  * [получить предмет] ae2:speed_card
* награды:
  * опыт: 10
  * numismatics:bevel

### Квест «2393A0DC1A59CDEC»
* зависимость: 16BF82CCB4624E9C
* позиция на сетке: (0.0, 12.0)
* описание: When applied as an upgrade to any supported device such as an Interface or Export Bus, the Crafting Card allows the device in question to automatically send out its own crafting requests for a required (filtered) item. Crafting CPUs can be set to respond only to these requests to prevent taking up CPUs meant for player-requested crafts.
* описание: When the Level Emitter is upgraded with the Crafting Card, it can be configured to emit redstone in order to directly facilitate in crafting, by emitting a signal either while a crafting job for its given item is detected or specifically to craft the item. The latter would apply for cases where the only thing needed to make a given item is a redstone signal, without even requiring a crafting patte
* задачи:
  * [получить предмет] ae2:crafting_card
* награды:
  * опыт: 10
  * numismatics:bevel

### Квест «753831874D7C3BC8»
* зависимость: 15B4189EFAD4B6E2
* позиция на сетке: (2.0, 12.0)
* описание: The Crafting Monitor displays the overall item being crafted, along with the remaining quantity of that item still being crafted.
* описание: Both the base AE2 monitor and the MEGA monitor function identically, but are provided for aesthetic purposes.
* задачи:
  * [получить предмет] itemfilters:id_regex +NBT:{"value": "(ae2|mega)(.*)crafting_monitor"}
* награды:
  * опыт: 10
  * numismatics:bevel

### Квест «The Storage»
* зависимость: 3D2DDC65DED45F4A
* позиция на сетке: (-5.0, 13.75)
* описание: Arguably the most important aspect of Applied Energistics 2 is its storage system, making use of digital Storage Cells. These cells are accessible through either an ME Chest for single cells, or an ME Drive for multiple cells.
* описание: The ME Chest holds a single Cell at a time, which can then be read from and written to from any other terminal on the same network. The ME Chest itself also provides its own terminal screen on the top with specific access only to the cell it contains.
* описание: The ME Drive can hold up to 10 assorted Storage Cells in the space of a single block and a single ME channel. However, it does not provide its own terminal screen, requiring some external terminal elsewhere on the network for storage access.
* задачи:
  * [получить предмет] ae2:chest
  * [получить предмет] ae2:drive
* награды:
  * опыт: 100
  * numismatics:bevel

### Квест «4256AD377F068FF4»
* зависимость: 171DB69D600EBD90
* позиция на сетке: (-7.5, 15.5)
* описание: The Cell Workbench allows for cells to be "partitioned" to hold specific items, i.e. given a whitelist filter. It also allows the cell to be upgraded with certain upgrade cards such as the Inverter Card, which sets the aforementioned whitelist to be a blacklist instead.
* описание: Cells can also be given a higher or lower "priority" via the workbench, i.e. allow the cell to be the first to receive certain items until full, or made to wait for other higher-priority cells to fill up first.
* задачи:
  * [получить предмет] ae2:cell_workbench
* награды:
  * опыт: 10
  * numismatics:bevel

### Квест «Creating your first Storage Cell»
* зависимость: 171DB69D600EBD90
* позиция на сетке: (-5.0, 15.5)
* описание: Each individual cell has a certain capacity dictated by the component that the cell has been crafted with.
* описание: The first of the components is the 1k ME Storage Component, providing 1024 "bytes" of storage for a given cell.
* описание: The last component 256k, provides 262144 bytes of storage.
* задачи:
  * [получить предмет] ae2:cell_component_1k
* награды:
  * опыт: 10
  * numismatics:bevel

### Квест «580F889F027A87FE»
* зависимость: 171DB69D600EBD90
* позиция на сетке: (-3.0, 15.5)
* описание: The ME IO Port allows for the contents of an ME network's storage to be quickly rearranged between different storage media such as ME cells and external containers connected to storage buses.
* описание: When a cell is inserted in an input slot on the left, the IO Port can be toggled to either empty the cell out into other ME storages or fill the (ideally, partitioned) cell with certain items spread out across other storages.
* задачи:
  * [получить предмет] ae2:io_port
* награды:
  * опыт: 10
  * numismatics:bevel

### Квест «3D470D57CC2E7A9E»
* зависимость: 4256AD377F068FF4
* позиция на сетке: (-8.0, 17.0)
* описание: The Overflow Destruction Card is a cell upgrade that allows storage cells to delete (void) any items of a type already contained within them, when try to move into the cell and the cell is already full.
* задачи:
  * [получить предмет] ae2:void_card
* награды:
  * опыт: 10
  * numismatics:bevel

### Квест «61742FBBD1E5D42F»
* зависимость: 4256AD377F068FF4
* позиция на сетке: (-7.0, 17.0)
* описание: The Equal Distribution Card is an upgrade for storage cells that pre-allocates a certain amount of items that can be taken up by any individual type.
* описание: This behaviour is comparable to something like a Functional Storage drawer, wherein each compartment holds a set number of stacks as opposed to allowing items from one compartment to leak into the others and crowd other kinds of items out.
* задачи:
  * [получить предмет] ae2:equal_distribution_card
* награды:
  * опыт: 10
  * numismatics:bevel

### Квест «Item Storage»
* зависимость: 35029D28522C7A28
* позиция на сетке: (-6.0, 17.0)
* описание: With the 1k Storage Component, you can now craft yourself a 1k ME Item Storage Cell to start your digital item storage system. You'll most likely want the majority of your storage to be for items, so you'll probably want to make a few ME Item Storage Cells.
* описание: ME Item Storage Cells can each hold up to 63 different types of items. Each new type of item added to a cell will take up a certain fraction of the storage cell's total capacity in bytes. For each type already present, 1 "byte" counts for 8 items of that same type.
* описание: As an example, a 1k Item Storage Cell containing only cobblestone can hold up to 8128 cobblestone (8*1024b - 8b/type * 1 type).
* описание: If a cell is empty, it can be repurposed by disassembling it into its respective component and housing. This is done by sneaking and right-clicking in the air with the cell in your hand.
* задачи:
  * [получить предмет] ae2:item_storage_cell_1k
* награды:
  * опыт: 10
  * ae2:item_cell_housing
  * numismatics:bevel

### Квест «Fluid Storage»
* зависимость: 35029D28522C7A28
* позиция на сетке: (-5.0, 17.0)
* описание: Items are not the only things that can be stored in ME cells. ME Fluid Storage Cells can store liquids such as water, lava and any variety of modded oils and fuels, just to give a few examples.
* описание: Note that all storage cells, regardless of what they're designed to store, only differ in terms of their housing; both item and fluid cells use the same kind of storage component to make.
* описание: For fluids, 1 byte equals 8 buckets (8000mb).
* задачи:
  * [получить предмет] itemfilters:id_regex +NBT:{"value": ":fluid_storage_cell_"}
* награды:
  * опыт: 10
  * numismatics:bevel

### Квест «2C7EE6C411E3CF59»
* зависимость: 35029D28522C7A28
* позиция на сетке: (-4.0, 17.0)
* описание: Portable Cells function identically to regular cells in that they can they be inserted into a chest or drive and filled accordingly.
* описание: However, unlike regular cells, their contents can also be accessed standalone via the cell item itself, a bit like a digital ME-flavoured backpack.
* задачи:
  * [получить предмет] itemfilters:id_regex +NBT:{"value": ":portable_(.*)_cell_"}
* награды:
  * опыт: 10
  * numismatics:bevel
