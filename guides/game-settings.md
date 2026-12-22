# Game Settings & Their Components

The places a game can be set in, and the things that make each one recognisable: an office reads as an office because of
its desks, office chairs, monitors, whiteboards and filing cabinets. Use it to plan a level's asset list, then find each
piece on [Party Assets](https://partyassets.dancepartygames.com).

Like the [game design guide](game-design.md), this is an optional idea bank, not a requirement. A level needs only the
few components that sell the place to the player; pick from each list, don't build all of it.

## How to read this guide

Each setting has a one-line description, then its components in up to six groups:

- **Shell:** the architecture or terrain the level is built from (walls, floors, doors, windows, cliffs, roads).
- **Furniture:** large pieces people sit at, sleep in, store things in or work at.
- **Props:** the small and medium objects that fill the space and tell the player where they are.
- **Characters:** people and creatures who belong there (players, NPCs, enemies).
- **Sounds:** Party Assets game sound tags (`game=` on `/api/sounds/search`), plus plain words to search for where no
  tag fits.
- **Surfaces:** texture and sky words for `/api/assets/search` (`type=textures` or `type=skies`).

Component names in backticks are written as Party Assets tags (lowercase, singular, hyphens for spaces). To find one,
search its words with `q=`, which matches titles and tags: `GET /api/search?q=filing cabinet`. A one-word name also works
as a tag filter (`tag=desk`), but most sources tag in single words, so a hyphenated name like `filing-cabinet` finds far
more with `q=` than with `tag=`. Every name here returned results from the model search when this guide was written.
Add `commercial=1`, a `format=` and a `style=` that fits the game (or use
the search tools of its MCP connector, `https://partyassets.dancepartygames.com/mcp`).

Components that nearly every setting needs (doors, lights, clutter, foliage) are listed once, under
[Shared components](#shared-components) at the end, rather than in every setting. What fills each building or room by
its purpose (an office, an armoury, a mess hall) is in [Rooms and buildings by purpose](#rooms-and-buildings-by-purpose).

## Settings at a glance

| Group | Settings |
|---|---|
| [Home](#1-home) | Living room, Kitchen, Bedroom, Bathroom, Garage and workshop, Basement and attic, Backyard and garden |
| [Work and public buildings](#2-work-and-public-buildings) | Office, Classroom, Library, Hospital, Laboratory, Police station, Prison, Courtroom, Hotel, Museum, Church, Gym |
| [Food, shops and nightlife](#3-food-shops-and-nightlife) | Restaurant and diner, Café, Bar and nightclub, Supermarket, Shopping mall, Gas station, Casino |
| [Industry and transport](#4-industry-and-transport) | Warehouse, Factory, Construction site, Junkyard, Docks and harbour, Airport, Train and subway station, Parking garage, Farm |
| [Town and city outdoors](#5-town-and-city-outdoors) | City street, Back alley, Rooftop, Park and playground, Suburb, Highway, Race track, Stadium, Fairground |
| [Military and conflict](#6-military-and-conflict) | Military base, Battlefield and trenches, Bunker |
| [Nature](#7-nature) | Forest, Jungle, Desert, Snow and arctic, Mountains, Beach and island, Swamp, Cave, Underwater, Grassland |
| [Historical and fantasy](#8-historical-and-fantasy) | Medieval village, Castle, Dungeon, Tavern, Ancient temple and ruins, Pirate ship, Wild West town, Feudal Japan, Wizard tower |
| [Horror](#9-horror) | Haunted house, Graveyard, Abandoned asylum |
| [Science fiction](#10-science-fiction) | Spaceship interior, Space station, Moon and alien planet, Cyberpunk city, Post-apocalyptic wasteland |

## 1. Home

### Living room

The main room of a house or apartment; the default for cosy, comedy, mystery and home-invasion games.

- **Shell:** `wall`, `floor`, `window`, `curtain`, `fireplace`, `staircase`, `door`, `ceiling-light`
- **Furniture:** `sofa`, `armchair`, `coffee-table`, `tv-stand`, `bookshelf`, `side-table`, `cabinet`, `rug`
- **Props:** `television`, `lamp`, `floor-lamp`, `remote-control`, `cushion`, `picture-frame`, `vase`, `houseplant`, `book`,
  `clock`, `game-console`, `speaker`, `magazine`
- **Characters:** `family`, `child`, `dog`, `cat`
- **Sounds:** `world-door-open`, `world-door-close`, `movement-steps-wood`, `world-fire` (fireplace); search `tv static`
- **Surfaces:** wood floor, carpet, wallpaper, plaster

### Kitchen

Cooking and eating space; good for cooking games, chases and horror jump scares.

- **Shell:** `counter`, `kitchen-cabinet`, `kitchen-island`, `sink`, `window`, `tile`
- **Furniture:** `dining-table`, `chair`, `bar-stool`, `pantry`, `shelf`
- **Props:** `refrigerator`, `stove`, `oven`, `microwave`, `dishwasher`, `toaster`, `kettle`, `coffee-maker`, `blender`,
  `pot`, `pan`, `knife`, `cutting-board`, `plate`, `bowl`, `cup`, `mug`, `glass`, `bottle`, `fruit`, `bread`, `spice`,
  `trash-can`
- **Characters:** `chef`, `family`
- **Sounds:** `world-splash`, `world-drip`, `world-glass-break`, `character-eating`, `character-drinking`; search `frying`,
  `boiling`, `fridge hum`
- **Surfaces:** tiles, marble, linoleum, wood

### Bedroom

Sleeping room; often a starting room, a hiding place or a safe room.

- **Shell:** `window`, `curtain`, `closet`, `door`, `ceiling-fan`
- **Furniture:** `bed`, `bunk-bed`, `crib`, `nightstand`, `dresser`, `wardrobe`, `desk`, `chair`, `mirror`, `rug`
- **Props:** `pillow`, `blanket`, `lamp`, `alarm-clock`, `book`, `toy`, `teddy-bear`, `clothes`, `shoe`, `laptop`, `poster`,
  `photo`, `jewelry-box`
- **Characters:** `child`, `teenager`
- **Sounds:** `character-breathing`, `character-whisper`, `world-door-creak`, `ambience-night`
- **Surfaces:** carpet, wood floor, wallpaper, fabric

### Bathroom

Small tiled room; tight hiding spots and classic horror mirrors.

- **Shell:** `tile`, `shower`, `bathtub`, `window`, `door`
- **Furniture:** `toilet`, `sink`, `vanity`, `medicine-cabinet`, `mirror`, `towel-rack`
- **Props:** `towel`, `toilet-paper`, `soap`, `toothbrush`, `shampoo`, `razor`, `hair-dryer`, `scale`, `plunger`,
  `shower-curtain`, `rubber-duck`
- **Sounds:** `world-drip`, `world-splash`; search `toilet flush`, `shower`
- **Surfaces:** ceramic tile, grout, porcelain, chrome

### Garage and workshop

Car garage or hobby workshop; crafting, repair and zombie-survival bases.

- **Shell:** `garage-door`, `concrete-floor`, `shelf`, `pegboard`, `fluorescent-light`
- **Furniture:** `workbench`, `tool-cabinet`, `tool-chest`, `storage-rack`, `stool`
- **Props:** `car`, `bicycle`, `lawn-mower`, `toolbox`, `hammer`, `wrench`, `screwdriver`, `drill`, `saw`, `chainsaw`,
  `jerrycan`, `tire`, `car-jack`, `ladder`, `cardboard-box`, `paint-can`, `extension-cord`, `vice`
- **Sounds:** `world-metal-clang`, `vehicles-engine`, `movement-steps-concrete`; search `power drill`, `garage door`
- **Surfaces:** concrete, oil-stained concrete, painted metal, plywood

### Basement and attic

Storage spaces under and over the house; dark, dusty and full of secrets.

- **Shell:** `stairs`, `brick-wall`, `wooden-beam`, `pipe`, `small-window`, `trapdoor`
- **Furniture:** `shelf`, `old-chair`, `trunk`, `wardrobe`, `crate`
- **Props:** `boiler`, `water-heater`, `washing-machine`, `fuse-box`, `light-bulb`, `cardboard-box`, `old-toy`, `doll`,
  `rocking-chair`, `mannequin`, `sheet` (dust sheet), `cobweb`, `lantern`, `suitcase`
- **Sounds:** `world-drip`, `world-door-creak`, `character-heavy-breathing`; search `mice`, `pipes knocking`
- **Surfaces:** concrete, brick, rough wood, insulation

### Backyard and garden

Outdoor space behind a house; barbecues, gardening games and neighbourhood stealth.

- **Shell:** `fence`, `gate`, `patio`, `deck`, `garden-path`, `shed`, `greenhouse`
- **Furniture:** `garden-chair`, `picnic-table`, `bench`, `hammock`, `swing`, `sun-lounger`, `parasol`
- **Props:** `barbecue`, `grill`, `flower-pot`, `watering-can`, `hose`, `wheelbarrow`, `shovel`, `rake`, `mailbox`,
  `doghouse`, `trampoline`, `swimming-pool`, `garden-gnome`, `birdhouse`, `trash-bin`
- **Characters:** `gardener`, `dog`, `bird`, `squirrel`
- **Sounds:** `creatures-birds`, `creatures-insects`, `creatures-dog`, `movement-steps-grass`
- **Surfaces:** grass, soil, paving stones, gravel, wood decking

## 2. Work and public buildings

### Office

Open-plan or cubicle workplace; stealth, heist, comedy, office horror and work sims.

- **Shell:** `cubicle`, `partition`, `glass-wall`, `drop-ceiling`, `fluorescent-light`, `elevator`, `blinds`, `door`
- **Furniture:** `desk`, `office-chair`, `conference-table`, `filing-cabinet`, `bookshelf`, `reception-desk`, `sofa`,
  `locker`
- **Props:** `monitor`, `computer`, `keyboard`, `mouse`, `laptop`, `phone`, `printer`, `photocopier`, `whiteboard`,
  `projector`, `water-cooler`, `coffee-machine`, `vending-machine`, `houseplant`, `trash-can`, `paper`, `folder`,
  `binder`, `stapler`, `clock`, `name-plate`, `mug`
- **Characters:** `businessman`, `businesswoman`, `office-worker`, `receptionist`, `security-guard`, `janitor`
- **Sounds:** `ambience-office`, `ui-typing`, `world-switch`; search `printer`, `phone ringing`, `air conditioning`
- **Surfaces:** office carpet, ceiling tiles, drywall, glass

### Classroom

School room; school-life games, horror schools and puzzle rooms.

- **Shell:** `window`, `door`, `locker` (hallway), `fluorescent-light`, `noticeboard`
- **Furniture:** `school-desk`, `chair`, `teacher-desk`, `bookshelf`, `cabinet`
- **Props:** `chalkboard`, `blackboard`, `whiteboard`, `globe`, `map`, `book`, `notebook`, `pencil`, `backpack`, `ruler`,
  `clock`, `projector`, `poster`, `skeleton` (science), `microscope`, `abacus`, `apple`
- **Characters:** `student`, `teacher`, `child`, `janitor`
- **Sounds:** `ambience-crowd`, `ui-notification`; search `school bell`, `chalk`
- **Surfaces:** linoleum, tiles, painted plaster, wood

### Library

Quiet hall of books; puzzles, mystery, stealth and magic-school levels.

- **Shell:** `column`, `arch`, `staircase`, `balcony`, `stained-glass`, `window`
- **Furniture:** `bookshelf`, `bookcase`, `reading-table`, `chair`, `armchair`, `desk`, `ladder`, `card-catalog`
- **Props:** `book`, `book-stack`, `scroll`, `globe`, `desk-lamp`, `candle`, `map`, `quill`, `inkwell`, `magnifying-glass`
- **Characters:** `librarian`, `student`, `scholar`
- **Sounds:** `character-whisper`; search `page turn`, `book close`, `room tone`
- **Surfaces:** wood panelling, parquet, leather, marble

### Hospital

Wards, corridors and operating rooms; horror, medical sims and outbreak games.

- **Shell:** `corridor`, `double-door`, `elevator`, `fluorescent-light`, `curtain` (ward), `window`
- **Furniture:** `hospital-bed`, `wheelchair`, `stretcher`, `gurney`, `medical-cabinet`, `reception-desk`, `waiting-chair`
- **Props:** `iv-stand`, `heart-monitor`, `defibrillator`, `oxygen-tank`, `syringe`, `pill`, `medicine-bottle`,
  `first-aid-kit`, `operating-table`, `x-ray`, `stethoscope`, `scalpel`, `clipboard`, `biohazard`
- **Characters:** `doctor`, `nurse`, `surgeon`, `patient`, `paramedic`
- **Sounds:** `character-heartbeat`, `character-breathing`, `items-health`; search `heart monitor beep`, `hospital ambience`
- **Surfaces:** white tiles, linoleum, stainless steel, vinyl

### Laboratory

Science or research lab; sci-fi, zombie outbreak, puzzle and escape games.

- **Shell:** `clean-room`, `airlock`, `glass-wall`, `vent`, `fluorescent-light`
- **Furniture:** `lab-bench`, `lab-stool`, `fume-hood`, `cabinet`, `shelf`
- **Props:** `microscope`, `test-tube`, `beaker`, `flask`, `bunsen-burner`, `centrifuge`, `petri-dish`, `computer`,
  `monitor`, `server-rack`, `specimen-jar`, `tank` (stasis), `hazmat-suit`, `gas-cylinder`, `lab-coat`, `chemical`
- **Characters:** `scientist`, `researcher`, `hazmat` workers, `mutant`, `zombie`
- **Sounds:** `sci-fi-hum`, `sci-fi-computer`, `sci-fi-alarm`, `world-drip`
- **Surfaces:** epoxy floor, white panels, brushed steel, glass

### Police station

Front desk, offices, interrogation room and cells; crime, detective and siege games.

- **Shell:** `jail-cell`, `bars`, `mirror`, `door`, `fluorescent-light`
- **Furniture:** `desk`, `office-chair`, `filing-cabinet`, `locker`, `bench`, `table`
- **Props:** `police-car`, `handcuffs`, `badge`, `radio`, `computer`, `evidence`, `evidence-board`, `wanted-poster`,
  `coffee-cup`, `donut`, `gun-rack`, `riot-shield`, `fingerprint`
- **Characters:** `police-officer`, `detective`, `criminal`, `prisoner`
- **Sounds:** `ambience-office`, `world-locked-door`, `world-metal-clang`; search `police siren`, `police radio`
- **Surfaces:** linoleum, painted concrete, steel

### Prison

Cell blocks, yards and guard towers; escape, survival and action games.

- **Shell:** `prison-cell`, `cell-door`, `bars`, `catwalk`, `guard-tower`, `chain-link-fence`, `razor-wire`, `searchlight`
- **Furniture:** `prison-bed`, `bunk-bed`, `steel-toilet`, `bench`, `canteen-table`
- **Props:** `tray`, `handcuffs`, `baton`, `keys`, `security-camera`, `metal-detector`, `weight-bench` (yard), `basketball-hoop`
- **Characters:** `prisoner`, `prison-guard`, `warden`
- **Sounds:** `world-metal-clang`, `world-locked-door`, `world-chains`, `ambience-crowd`; search `prison alarm`
- **Surfaces:** concrete, painted cinder block, steel

### Courtroom

Wood-panelled court; trial and detective games.

- **Shell:** `column`, `wood-panel`, `railing`, `double-door`
- **Furniture:** `courtroom` (whole-room kits), `podium`, `pew`, `table`, `chair`
- **Props:** `gavel`, `flag`, `scales-of-justice`, `microphone`, `document`, `briefcase`, `book`
- **Characters:** `judge`, `lawyer`, `police-officer`, `defendant`
- **Sounds:** `ambience-crowd`; search `gavel`, `murmur`
- **Surfaces:** dark wood, marble, carpet

### Hotel

Lobby, corridors and rooms; mystery, heist and horror.

- **Shell:** `lobby`, `revolving-door`, `elevator`, `corridor`, `chandelier`, `staircase`
- **Furniture:** `reception-desk`, `bed`, `armchair`, `sofa`, `luggage-cart`, `nightstand`, `wardrobe`, `minibar`
- **Props:** `room-key`, `bell` (desk), `suitcase`, `luggage`, `trolley`, `do-not-disturb` sign, `towel`,
  `potted-plant`, `painting`
- **Characters:** `receptionist`, `bellhop`, `maid`, `tourist`
- **Sounds:** `ambience-crowd`; search `elevator ding`, `hotel lobby`
- **Surfaces:** carpet, marble, wallpaper, brass

### Museum

Exhibit halls; heist, mystery and educational games.

- **Shell:** `gallery`, `column`, `skylight`, `velvet-rope`, `display-case`, `pedestal`
- **Furniture:** `bench`, `information-desk`
- **Props:** `painting`, `statue`, `sculpture`, `bust`, `dinosaur-skeleton`, `fossil`, `vase`, `amphora`, `armor`
  (suit of armour), `mummy`, `sarcophagus`, `artifact`, `security-camera`, `laser-grid`
- **Characters:** `security-guard`, `tourist`, `curator`
- **Sounds:** `character-whisper`, `movement-steps-concrete`; search `museum ambience`, `alarm`
- **Surfaces:** marble, polished stone, parquet

### Church

Church, chapel or cathedral; horror, medieval and quiet story beats.

- **Shell:** `nave`, `arch`, `column`, `stained-glass`, `bell-tower`, `altar`, `crypt`
- **Furniture:** `pew`, `pulpit`, `lectern`, `confessional`, `organ`
- **Props:** `cross`, `candle`, `candelabra`, `chalice`, `bible`, `statue`, `bell`, `font`, `icon`, `chandelier`
- **Characters:** `priest`, `nun`, `monk`, `choir`
- **Sounds:** search `church bell`, `organ`, `choir`, `church ambience`
- **Surfaces:** stone, marble, dark wood, stained glass

### Gym

Fitness gym or school gymnasium; sports, training and boxing games.

- **Shell:** `mirror-wall`, `rubber-floor`, `locker-room`, `shower`
- **Furniture:** `bench`, `locker`, `weight-rack`
- **Props:** `dumbbell`, `barbell`, `kettlebell`, `treadmill`, `exercise-bike`, `weight-bench`, `punching-bag`,
  `boxing-ring`, `yoga-mat`, `medicine-ball`, `jump-rope`, `towel`, `water-bottle`, `basketball`
- **Characters:** `athlete`, `boxer`, `coach`
- **Sounds:** `character-heavy-breathing`, `character-grunt`, `world-metal-clang`
- **Surfaces:** rubber flooring, sports hall wood, mirror

## 3. Food, shops and nightlife

### Restaurant and diner

Dining room and kitchen; cooking, management and shoot-out games.

- **Shell:** `booth`, `counter`, `kitchen`, `swinging-door`, `neon-sign`, `window`
- **Furniture:** `table`, `chair`, `bar-stool`, `booth-seat`, `high-chair`
- **Props:** `menu`, `plate`, `cutlery`, `glass`, `napkin`, `ketchup`, `salt-shaker`, `jukebox`, `cash-register`,
  `burger`, `pizza`, `fries`, `milkshake`, `coffee-pot`, `griddle`, `deep-fryer`
- **Characters:** `waiter`, `waitress`, `chef`, `cook`, `customer`
- **Sounds:** `ambience-crowd`, `character-eating`; search `restaurant ambience`, `sizzling`, `cutlery`
- **Surfaces:** checkerboard tile, vinyl, chrome, wood

### Café

Small coffee shop; cosy, slice-of-life and management games.

- **Shell:** `counter`, `display-case`, `window`, `chalkboard-menu`
- **Furniture:** `cafe-table`, `chair`, `armchair`, `sofa`, `bar-stool`
- **Props:** `espresso-machine`, `coffee-grinder`, `cup`, `mug`, `saucer`, `croissant`, `cake`, `muffin`, `sugar`,
  `milk-jug`, `pendant-light`, `houseplant`, `laptop`, `book`
- **Characters:** `barista`, `customer`
- **Sounds:** `ambience-crowd`; search `coffee shop`, `espresso machine`
- **Surfaces:** wood, brick, concrete, tile

### Bar and nightclub

Pub, saloon or club; brawls, social games, crime and rhythm games.

- **Shell:** `bar-counter`, `dance-floor`, `stage`, `dj-booth`, `neon-sign`, `disco-ball`
- **Furniture:** `bar-stool`, `table`, `sofa`, `booth-seat`
- **Props:** `beer-bottle`, `beer-glass`, `wine-glass`, `cocktail`, `liquor-bottle`, `beer-tap`, `shaker`, `pool-table`,
  `dartboard`, `jukebox`, `speaker`, `turntable`, `stage-light`, `laser`, `ashtray`, `cigar`
- **Characters:** `bartender`, `bouncer`, `dj`, `dancer`, `musician`
- **Sounds:** `ambience-crowd`, `character-laugh`, `world-glass-break`, `character-drinking`; search `bar ambience`, `club`
- **Surfaces:** dark wood, leather, metal, glowing floor tiles

### Supermarket

Aisles of food and goods; zombie survival, shopping sims and stealth.

- **Shell:** `aisle`, `checkout`, `automatic-door`, `fluorescent-light`, `freezer` (walk-in)
- **Furniture:** `shelf`, `fridge` (display), `checkout-counter`
- **Props:** `shopping-cart`, `shopping-basket`, `cash-register`, `barcode-scanner`, `can`, `cereal-box`, `bottle`,
  `fruit`, `vegetable`, `bread`, `milk`, `price-tag`, `shopping-bag`, `pallet`, `wet-floor-sign`
- **Characters:** `cashier`, `shopper`, `security-guard`
- **Sounds:** `ambience-crowd`; search `supermarket`, `checkout beep`, `fridge hum`
- **Surfaces:** vinyl tiles, painted metal, plastic

### Shopping mall

Indoor shops on several floors; action, zombie and social games.

- **Shell:** `escalator`, `elevator`, `atrium`, `skylight`, `storefront`, `food-court`, `fountain`
- **Furniture:** `bench`, `kiosk`, `table`, `chair`
- **Props:** `mannequin`, `clothes-rack`, `display-case`, `shopping-bag`, `sign`, `potted-plant`, `trash-can`,
  `vending-machine`, `atm`, `map`
- **Characters:** `shopper`, `security-guard`, `teenager`
- **Sounds:** `ambience-crowd`; search `mall ambience`, `escalator`
- **Surfaces:** polished tile, glass, marble

### Gas station

Fuel stop with a small shop; road trips, robberies and horror.

- **Shell:** `canopy`, `fuel-pump`, `convenience-store`, `car-wash`
- **Furniture:** `shelf`, `counter`, `fridge`
- **Props:** `jerrycan`, `oil-can`, `tire`, `air-pump`, `ice-chest`, `snack`, `soda-can`, `newspaper-stand`,
  `price-sign`, `trash-can`, `payphone`
- **Characters:** `cashier`, `mechanic`, `trucker`
- **Sounds:** `vehicles-car`, `vehicles-engine`; search `fuel pump`, `buzzing neon`
- **Surfaces:** asphalt, concrete, painted metal

### Casino

Gaming floor; heist, crime and party games.

- **Shell:** `chandelier`, `vault`, `carpet`, `stage`
- **Furniture:** `poker-table`, `blackjack-table`, `roulette-table`, `bar-stool`, `slot-machine`
- **Props:** `playing-card`, `poker-chip`, `dice`, `roulette`, `money`, `gold-bar`, `cocktail`, `security-camera`
- **Characters:** `dealer`, `gambler`, `bouncer`, `security-guard`
- **Sounds:** `items-coin`, `ambience-crowd`; search `slot machine`, `casino`
- **Surfaces:** patterned carpet, felt, gold trim

## 4. Industry and transport

### Warehouse

Big storage hall; shoot-outs, stealth and logistics games.

- **Shell:** `loading-dock`, `roller-door`, `catwalk`, `steel-beam`, `industrial-light`
- **Furniture:** `pallet-rack`, `shelf`, `workbench`
- **Props:** `pallet`, `crate`, `cardboard-box`, `shipping-container`, `forklift`, `pallet-jack`, `barrel`, `drum`
  (oil drum), `tarp`, `rope`, `chain`, `ladder`, `hand-truck`
- **Characters:** `worker`, `security-guard`
- **Sounds:** `world-metal-clang`, `movement-steps-concrete`, `vehicles-engine`; search `warehouse ambience`, `forklift`
- **Surfaces:** concrete, corrugated metal, rusted steel

### Factory

Production lines and heavy machines; industrial puzzles, horror and boss fights.

- **Shell:** `catwalk`, `pipe`, `chimney`, `smokestack`, `steel-beam`, `vent`, `stairs`
- **Furniture:** `control-panel`, `locker`, `workbench`
- **Props:** `conveyor-belt`, `machine`, `generator`, `boiler`, `tank`, `valve`, `gear`, `lever`, `robot-arm`, `press`,
  `furnace`, `crane`, `barrel`, `gas-cylinder`, `hard-hat`, `warning-sign`
- **Characters:** `worker`, `engineer`, `robot`
- **Sounds:** `sci-fi-hum`, `world-metal-clang`, `world-lever`, `world-chains`; search `factory`, `machinery`, `steam`
- **Surfaces:** steel, rust, oily concrete, hazard stripes

### Construction site

Building under construction; platforming, demolition and physics games.

- **Shell:** `scaffolding`, `steel-beam`, `girder`, `fence`, `concrete-wall`, `rebar`
- **Furniture:** `site-office` (portacabin), `portable-toilet`
- **Props:** `crane`, `excavator`, `bulldozer`, `cement-mixer`, `dump-truck`, `traffic-cone`, `barrier`, `wheelbarrow`,
  `shovel`, `jackhammer`, `brick`, `cinder-block`, `pipe`, `ladder`, `hard-hat`, `toolbox`, `sandbag`
- **Characters:** `construction-worker`, `engineer`
- **Sounds:** `vehicles-engine`, `world-metal-clang`; search `jackhammer`, `construction`
- **Surfaces:** dirt, gravel, concrete, plywood

### Junkyard

Scrap and wrecked cars; post-apocalyptic, crafting and car games.

- **Shell:** `chain-link-fence`, `gate`, `shack`, `scrap-pile`
- **Props:** `car-wreck`, `rusty-car`, `tire`, `barrel`, `scrap-metal`, `car-crusher`, `crane`, `magnet`, `fridge`, `washing-machine`,
  `mattress`, `junk`
- **Characters:** `scavenger`, `guard-dog`
- **Sounds:** `world-metal-clang`, `creatures-dog`, `ambience-wind`
- **Surfaces:** rust, mud, corrugated metal

### Docks and harbour

Port with ships and containers; smuggling, shoot-outs and fishing games.

- **Shell:** `pier`, `dock`, `quay`, `warehouse`, `lighthouse`, `breakwater`
- **Props:** `shipping-container`, `container-crane`, `cargo-ship`, `boat`, `fishing-boat`, `bollard`, `rope`, `anchor`,
  `buoy`, `life-ring`, `crate`, `fishing-net`, `forklift`
- **Characters:** `sailor`, `fisherman`, `worker`, `seagull`
- **Sounds:** `ambience-ocean`, `vehicles-boat`, `creatures-birds`; search `harbour`, `foghorn`, `seagulls`
- **Surfaces:** wet concrete, wood planks, rust, water

### Airport

Terminal, gates and runway; heist, disaster and travel games.

- **Shell:** `terminal`, `gate`, `runway`, `control-tower`, `hangar`, `escalator`
- **Furniture:** `bench`, `counter`, `information-desk`
- **Props:** `airplane`, `luggage`, `suitcase`, `baggage-cart`, `conveyor-belt`, `scanner`, `metal-detector`,
  `departure-board`, `trolley`, `fuel-truck`, `traffic-cone`
- **Characters:** `pilot`, `flight-attendant`, `passenger`, `security-guard`
- **Sounds:** `vehicles-jet`, `ambience-crowd`; search `airport announcement`, `airport ambience`
- **Surfaces:** polished floor, glass, carpet, asphalt

### Train and subway station

Platforms, tracks and tunnels; chases, horror and commuting games.

- **Shell:** `platform`, `railway`, `rail-track`, `tunnel`, `station`, `turnstile`, `escalator`, `stairs`
- **Furniture:** `bench`, `ticket-machine`, `ticket-booth`
- **Props:** `train`, `subway-train`, `tram`, `locomotive`, `train-car`, `signal`, `clock`, `timetable`, `trash-can`,
  `vending-machine`, `poster`, `graffiti`
- **Characters:** `commuter`, `conductor`, `homeless`
- **Sounds:** `vehicles-train`, `ambience-crowd`, `ambience-city`; search `subway`, `station announcement`
- **Surfaces:** tiled walls, concrete, gravel ballast, steel

### Parking garage

Multi-storey car park; chases, ambushes and horror.

- **Shell:** `ramp`, `concrete-pillar`, `barrier-gate`, `stairwell`, `elevator`, `fluorescent-light`
- **Props:** `car`, `parking-meter`, `ticket-machine`, `fire-extinguisher`, `traffic-cone`, `speed-bump`, `sign`
- **Sounds:** `vehicles-car`, `vehicles-skid`, `movement-steps-concrete`, `world-drip`
- **Surfaces:** concrete, painted lines, oil stains

### Farm

Fields, barns and animals; farming sims, horror and open worlds.

- **Shell:** `barn`, `farmhouse`, `silo`, `windmill`, `fence`, `gate`, `stable`, `chicken-coop`, `field`
- **Furniture:** `hay-bale`, `trough`, `workbench`
- **Props:** `tractor`, `plough`, `wagon`, `pitchfork`, `scythe`, `hoe`, `bucket`, `milk-can`, `scarecrow`, `water-pump`,
  `crate`, `sack`, `crop`, `pumpkin`, `corn`, `wheat`
- **Characters:** `farmer`, `cow`, `pig`, `sheep`, `chicken`, `horse`, `goat`, `dog`
- **Sounds:** `creatures-animals`, `creatures-birds`, `vehicles-engine`; search `farm ambience`, `rooster`
- **Surfaces:** dirt, straw, weathered wood, grass

## 5. Town and city outdoors

### City street

Downtown road with shops and traffic; open worlds, driving, crime and superhero games.

- **Shell:** `building`, `skyscraper`, `storefront`, `sidewalk`, `road`, `crosswalk`, `street-light`, `traffic-light`
- **Furniture:** `bench`, `bus-stop`, `newspaper-stand`, `phone-booth`
- **Props:** `car`, `taxi`, `bus`, `truck`, `fire-hydrant`, `trash-can`, `mailbox`, `parking-meter`, `manhole`,
  `street-sign`, `billboard`, `traffic-cone`, `bollard`, `bicycle`, `scooter`, `food-cart`, `planter`
- **Characters:** `pedestrian`, `police-officer`, `taxi-driver`, `businessman`, `pigeon`
- **Sounds:** `ambience-city`, `vehicles-car`, `vehicles-horn`, `ambience-crowd`; search `traffic`, `siren`
- **Surfaces:** asphalt, concrete, brick, glass facade

### Back alley

Narrow passage behind buildings; crime, stealth, horror and fights.

- **Shell:** `brick-wall`, `fire-escape`, `back-door`, `chain-link-fence`, `drainpipe`, `wall-light`
- **Props:** `dumpster`, `trash-bag`, `trash-can`, `cardboard-box`, `pallet`, `crate`, `air-conditioner`, `pipe`,
  `graffiti`, `puddle`, `rat`, `bottle`
- **Characters:** `thug`, `homeless`, `cat`, `rat`
- **Sounds:** `world-drip`, `ambience-rain`, `ambience-city`; search `alley`, `distant siren`
- **Surfaces:** wet asphalt, grimy brick, rust

### Rooftop

Top of a building; chases, sniping, parkour and showdowns.

- **Shell:** `roof`, `parapet`, `rooftop-door`, `skylight`, `helipad`, `antenna`
- **Props:** `water-tower`, `air-conditioner`, `hvac`, `satellite-dish`, `vent`, `chimney`, `solar-panel`, `pipe`,
  `ladder`, `pigeon`
- **Sounds:** `ambience-wind`, `ambience-city`, `vehicles-helicopter`
- **Surfaces:** tar roof, gravel, concrete; city skyline skies (`type=skies`)

### Park and playground

Green space in a town; casual, social and open-world games.

- **Shell:** `path`, `pond`, `fountain`, `gazebo`, `bridge`, `fence`, `lamp-post`
- **Furniture:** `bench`, `picnic-table`
- **Props:** `swing`, `slide`, `seesaw`, `sandbox`, `climbing-frame`, `merry-go-round`, `trash-can`, `drinking-fountain`,
  `kite`, `ball`, `ice-cream-cart`, `statue`, `tree`, `flower-bed`
- **Characters:** `child`, `jogger`, `dog`, `duck`, `squirrel`
- **Sounds:** `creatures-birds`, `character-laugh`, `world-splash`
- **Surfaces:** grass, gravel path, rubber playground, sand

### Suburb

Rows of houses and quiet streets; horror, delivery and neighbourhood games.

- **Shell:** `house`, `driveway`, `garage`, `lawn`, `picket-fence`, `sidewalk`, `street-light`, `cul-de-sac`
- **Props:** `mailbox`, `car`, `trash-bin`, `basketball-hoop`, `sprinkler`, `garden-gnome`, `bicycle`, `doghouse`,
  `newspaper`, `halloween-decoration`, `christmas-lights`
- **Characters:** `neighbour`, `mail-carrier`, `child`, `dog`
- **Sounds:** `creatures-birds`, `creatures-dog`, `vehicles-car`; search `lawnmower`, `suburban ambience`
- **Surfaces:** grass, asphalt, siding, roof shingles

### Highway

Open road between places; driving, chase and road-trip games.

- **Shell:** `road`, `highway`, `overpass`, `bridge`, `tunnel`, `booth`, `guardrail`, `barrier`
- **Props:** `car`, `truck`, `semi-truck`, `motorcycle`, `road-sign`, `billboard`, `traffic-cone`, `street-light`,
  `power-line`, `motel`, `diner`
- **Sounds:** `vehicles-car`, `vehicles-engine`, `vehicles-horn`, `ambience-wind`
- **Surfaces:** asphalt, road markings, gravel shoulder; daytime and sunset skies

### Race track

Circuit or rally stage; racing and car-combat games.

- **Shell:** `race-track`, `pit-lane`, `grandstand`, `tire-wall`, `barrier`, `kerb`, `start-gate`
- **Props:** `race-car`, `go-kart`, `checkered-flag`, `traffic-cone`, `tire`, `fuel-can`, `banner`, `podium`,
  `scoreboard`
- **Characters:** `racer`, `mechanic`, `spectator`
- **Sounds:** `vehicles-engine`, `vehicles-skid`, `vehicles-crash`, `ambience-crowd`
- **Surfaces:** asphalt, tyre marks, red-white kerb, gravel trap

### Stadium

Sports ground; sports, party and arena games.

- **Shell:** `stadium`, `grandstand`, `pitch`, `field`, `court`, `scoreboard`, `floodlight`, `tunnel`
- **Props:** `goal`, `ball`, `soccer-ball`, `football`, `basketball-hoop`, `net`, `bench`, `flag`, `trophy`, `camera`
- **Characters:** `athlete`, `referee`, `spectator`, `cheerleader`, `mascot`
- **Sounds:** `ambience-crowd`, `music-stings-win`; search `stadium crowd`, `whistle`
- **Surfaces:** grass pitch, running track, hardwood court

### Fairground

Funfair or theme park; party games, horror and management sims.

- **Shell:** `ferris-wheel`, `carousel`, `roller-coaster`, `tent`, `booth`, `fence`, `string-lights`
- **Props:** `ticket-booth`, `balloon`, `cotton-candy`, `popcorn`, `prize`, `teddy-bear`, `ring-toss`, `bumper-car`,
  `strength-tester`, `clown`, `mirror` (funhouse)
- **Characters:** `clown`, `child`, `mascot`
- **Sounds:** `ambience-crowd`, `character-laugh`, `character-scream`; search `carnival`, `calliope`
- **Surfaces:** painted wood, canvas, sawdust

## 6. Military and conflict

### Military base

Barracks, hangars and fences; shooters, stealth and strategy.

- **Shell:** `barracks`, `hangar`, `guard-tower`, `bunker`, `gate`, `chain-link-fence`, `razor-wire`, `helipad`,
  `radar`, `tent`
- **Furniture:** `bunk-bed`, `locker`, `field-desk`, `table`
- **Props:** `tank`, `jeep`, `humvee`, `helicopter`, `truck`, `ammo-box`, `crate`, `sandbag`, `barrel`, `fuel-tank`,
  `radio`, `map`, `flag`, `searchlight`, `weapon-rack`, `generator`
- **Characters:** `soldier`, `officer`, `pilot`, `guard`
- **Sounds:** `vehicles-helicopter`, `vehicles-engine`, `guns-gunshot`, `sci-fi-alarm`
- **Surfaces:** camo netting, concrete, dirt, corrugated metal

### Battlefield and trenches

Frontline from any era; war shooters and strategy.

- **Shell:** `trench`, `crater`, `barbed-wire`, `sandbag`, `bunker`, `ruined-building`, `foxhole`, `tank-trap`
- **Props:** `tank`, `artillery`, `cannon`, `machine-gun`, `ammo-box`, `helmet`, `rifle`, `grenade`, `flag`,
  `stretcher`, `crate`, `burnt-car`, `debris`
- **Characters:** `soldier`, `medic`, `officer`
- **Sounds:** `combat-explosion-distant`, `combat-artillery`, `guns-machine-gun`, `guns-ricochet`, `combat-explosion-debris`
- **Surfaces:** mud, scorched earth, wet wood, smoke-filled overcast skies

### Bunker

Underground shelter or command post; survival, horror and Cold War games.

- **Shell:** `bunker`, `blast-door`, `hatch`, `ladder`, `corridor`, `pipe`, `vent`, `caged-light`
- **Furniture:** `bunk-bed`, `metal-shelf`, `table`, `locker`, `control-panel`
- **Props:** `radio`, `generator`, `gas-mask`, `canned-food`, `water-tank`, `first-aid-kit`, `map`, `computer` (retro),
  `oxygen-tank`, `geiger-counter`, `rifle`
- **Sounds:** `sci-fi-hum`, `world-drip`, `world-metal-clang`, `sci-fi-alarm`
- **Surfaces:** concrete, painted steel, rust

## 7. Nature

### Forest

Temperate woods; survival, fantasy, horror and exploration.

- **Shell:** terrain with hills, `path`, `stream`, `river`, `log-bridge`, `cliff`, `clearing`
- **Props:** `tree`, `pine`, `oak`, `birch`, `bush`, `fern`, `mushroom`, `log`, `stump`, `fallen-tree`, `rock`, `boulder`,
  `moss`, `flower`, `campfire`, `tent`, `cabin`, `hunting-stand`
- **Characters:** `deer`, `wolf`, `bear`, `fox`, `rabbit`, `owl`, `hunter`, `ranger`
- **Sounds:** `ambience-forest`, `creatures-birds`, `creatures-wolf`, `movement-steps-grass`, `ambience-wind`
- **Surfaces:** forest floor, leaves, bark, moss (`type=foliage` for tree and grass packs)

### Jungle

Dense tropical rainforest; adventure, war and survival.

- **Shell:** terrain, `river`, `waterfall`, `rope-bridge`, `cliff`, `temple-ruin`
- **Props:** `palm-tree`, `tropical-tree`, `vine`, `liana`, `fern`, `giant-leaf`, `banana`, `bamboo`, `log`, `rock`,
  `machete`, `canoe`, `hut`
- **Characters:** `monkey`, `parrot`, `snake`, `jaguar`, `crocodile`, `explorer`
- **Sounds:** `ambience-jungle`, `creatures-insects`, `creatures-birds`, `ambience-rain`
- **Surfaces:** mud, wet leaves, moss, river water

### Desert

Sand dunes or rocky badlands; adventure, western and military games.

- **Shell:** dunes, `mesa`, `canyon`, `rock-formation`, `oasis`, `ruins`
- **Props:** `cactus`, `dead-tree`, `tumbleweed`, `rock`, `skull`, `bone`, `camel`, `tent`, `well`, `abandoned-car`,
  `oil-pump`
- **Characters:** `camel`, `scorpion`, `snake`, `vulture`, `nomad`
- **Sounds:** `ambience-wind`, `creatures-insects`; search `desert wind`, `sandstorm`
- **Surfaces:** sand, cracked earth, sandstone; clear and hazy skies

### Snow and arctic

Snowfields, glaciers and polar stations; survival and exploration.

- **Shell:** snow terrain, `glacier`, `ice-cave`, `frozen-lake`, `igloo`, `research-station`, `log-cabin`
- **Props:** `pine`, `snowy-tree`, `ice`, `icicle`, `snowman`, `sled`, `snowmobile`, `ski`, `snowboard`, `fire-barrel`,
  `supply-crate`, `flag`
- **Characters:** `polar-bear`, `penguin`, `seal`, `husky`, `explorer`, `yeti`
- **Sounds:** `ambience-wind`, `movement-steps-snow`; search `blizzard`, `ice crack`
- **Surfaces:** snow, ice, frozen rock

### Mountains

Peaks, passes and cliffs; climbing, exploration and fantasy.

- **Shell:** `mountain`, `cliff`, `ledge`, `cave-entrance`, `mountain-path`, `rope-bridge`, `waterfall`
- **Props:** `pine`, `rock`, `boulder`, `climbing-rope`, `pickaxe`, `ice-axe`, `tent`, `campfire`, `cairn`, `shrine`,
  `cable-car`, `mountain-hut`
- **Characters:** `climber`, `goat`, `eagle`
- **Sounds:** `ambience-wind`, `creatures-birds`, `movement-climb`, `movement-steps-gravel`
- **Surfaces:** rock, scree, snow cap, alpine grass (`type=heightmaps` for terrain)

### Beach and island

Coast, sand and sea; survival, pirate, resort and party games.

- **Shell:** sand terrain, `pier`, `dock`, `lighthouse`, `beach-hut`, `lifeguard-tower`, `cliff`, `reef`
- **Props:** `palm-tree`, `coconut`, `seashell`, `driftwood`, `rock`, `umbrella`, `beach-chair`, `towel`, `surfboard`,
  `boat`, `raft`, `life-ring`, `sandcastle`, `crab`, `treasure-chest`
- **Characters:** `crab`, `seagull`, `turtle`, `lifeguard`, `tourist`, `castaway`
- **Sounds:** `ambience-ocean`, `creatures-birds`, `world-splash`, `movement-swim`
- **Surfaces:** sand, wet sand, water, coral

### Swamp

Wetland and bayou; horror, fantasy and survival.

- **Shell:** shallow water, `boardwalk`, `stilt-house`, `shack`, `dock`, `mud`
- **Props:** `cypress`, `dead-tree`, `reed`, `lily-pad`, `moss`, `log`, `rowboat`, `lantern`, `fog`, `bones`
- **Characters:** `alligator`, `crocodile`, `frog`, `snake`, `heron`, `witch`
- **Sounds:** `creatures-insects`, `world-splash`, `movement-steps-water`; search `frogs`, `swamp ambience`
- **Surfaces:** mud, murky water, rotting wood

### Cave

Natural caverns and mines; exploration, horror and dungeon crawls.

- **Shell:** cave terrain, `stalactite`, `stalagmite`, `mine-shaft`, `tunnel`, `cliff`
- **Props:** `rock`, `crystal`, `ore`, `gem`, `mushroom`, `torch`, `lantern`, `mine-cart`, `rail-track`, `pickaxe`,
  `wooden-support`, `rope`, `bones`, `skull`
- **Characters:** `bat`, `spider`, `miner`, `cave-troll`
- **Sounds:** `ambience-cave`, `world-drip`, `creatures-screech`
- **Surfaces:** rock, wet stone, crystal

### Underwater

Sea floor, reef or wreck; diving, survival and exploration.

- **Shell:** sea floor terrain, `coral-reef`, `shipwreck`, `underwater-cave`, `trench`
- **Props:** `coral`, `seaweed`, `kelp`, `anemone`, `rock`, `treasure-chest`, `anchor`, `submarine`, `diving-helmet`,
  `oxygen-tank`, `bubble`
- **Characters:** `fish`, `shark`, `octopus`, `jellyfish`, `whale`, `diver`, `turtle`
- **Sounds:** `movement-swim`, `world-splash`; search `underwater`, `bubbles`, `sonar`
- **Surfaces:** sand, coral, caustics (`type=shaders` for water)

### Grassland

Open plains and meadows; open worlds, racing, strategy and farming.

- **Shell:** rolling terrain, `river`, `pond`, `dirt-road`, `stone-wall`
- **Props:** `grass`, `wildflower`, `bush`, `oak`, `rock`, `fence`, `windmill`, `haystack`, `well`
- **Characters:** `horse`, `cow`, `sheep`, `rabbit`, `bison`, `hawk`
- **Sounds:** `ambience-wind`, `creatures-insects`, `creatures-birds`, `movement-steps-grass`
- **Surfaces:** grass, dirt path, wildflowers; clear and partly cloudy skies

## 8. Historical and fantasy

### Medieval village

Farms, cottages and a market square; RPGs, strategy and life sims.

- **Shell:** `cottage`, `thatched-roof`, `timber-frame`, `market-stall`, `well`, `stone-wall`, `bridge`, `windmill`,
  `blacksmith`, `church`
- **Furniture:** `wooden-table`, `stool`, `bench`, `bed`, `chest`, `shelf`
- **Props:** `cart`, `barrel`, `crate`, `sack`, `basket`, `anvil`, `forge`, `hay-bale`, `torch`, `lantern`, `signpost`,
  `bucket`, `pottery`, `bread`, `cheese`, `vegetables`
- **Characters:** `peasant`, `villager`, `blacksmith`, `merchant`, `knight`, `chicken`, `horse`
- **Sounds:** `creatures-animals`, `ambience-crowd`, `world-metal-clang` (smithy), `world-fire`
- **Surfaces:** cobblestone, mud, thatch, plaster, timber

### Castle

Keep, walls and great hall; RPGs, siege, stealth and strategy.

- **Shell:** `castle`, `castle-wall`, `tower`, `gatehouse`, `drawbridge`, `portcullis`, `battlement`, `moat`, `throne-room`,
  `spiral-staircase`, `great-hall`
- **Furniture:** `throne`, `banquet-table`, `bench`, `four-poster-bed`, `chest`, `tapestry`, `banner`
- **Props:** `chandelier`, `candle`, `torch`, `sconce`, `armor` (suit of armour), `shield`, `sword`, `weapon-rack`,
  `goblet`, `crown`, `cannon`, `catapult`, `trebuchet`, `ballista`
- **Characters:** `king`, `queen`, `knight`, `guard`, `archer`, `servant`, `jester`
- **Sounds:** `combat-sword-clash`, `combat-arrow-fire`, `world-chains` (drawbridge), `world-fire`
- **Surfaces:** stone brick, flagstone, dark wood, iron

### Dungeon

Underground cells and corridors; dungeon crawlers, roguelikes and horror.

- **Shell:** `dungeon`, `stone-wall`, `arch`, `pillar`, `iron-door`, `gate`, `prison-cell`, `stairs`, `trapdoor`,
  `pit`, `bridge`
- **Furniture:** `table`, `bench`, `rack` (torture), `chest`
- **Props:** `torch`, `chain`, `shackles`, `cage`, `skull`, `bones`, `skeleton`, `barrel`, `crate`, `cobweb`, `lever`,
  `spike-trap`, `treasure`, `gold`, `potion`, `key`, `altar`
- **Characters:** `skeleton`, `goblin`, `orc`, `rat`, `spider`, `slime`, `jailer`
- **Sounds:** `ambience-dungeon`, `world-chains`, `world-drip`, `world-door-creak`, `items-chest`, `world-lever`
- **Surfaces:** wet stone, mossy brick, iron, straw

### Tavern

Inn with a hearth and rooms upstairs; RPG hubs, brawls and management sims.

- **Shell:** `bar-counter`, `fireplace`, `hearth`, `stairs`, `wooden-beam`, `sign`
- **Furniture:** `wooden-table`, `bench`, `stool`, `chair`, `bed` (rooms), `shelf`
- **Props:** `tankard`, `mug`, `barrel`, `keg`, `bottle`, `candle`, `chandelier`, `plate`, `roast`, `bread`, `cheese`,
  `dice`, `playing-card`, `lute`, `mounted-head` (trophy), `notice-board`
- **Characters:** `innkeeper`, `bard`, `barmaid`, `adventurer`, `drunk`
- **Sounds:** `ambience-crowd`, `character-laugh`, `character-drinking`, `world-fire`; search `tavern`, `lute`
- **Surfaces:** rough wood, stone, straw floor

### Ancient temple and ruins

Lost temple, tomb or ancient city; adventure, puzzle and treasure hunting.

- **Shell:** `temple`, `ruin`, `pillar`, `column`, `arch`, `pyramid`, `ziggurat`, `stairs`, `colosseum`, `aqueduct`,
  `broken-wall`
- **Props:** `statue`, `idol`, `altar`, `sarcophagus`, `tomb`, `urn`, `amphora`, `relief`, `obelisk`, `brazier`,
  `pressure-plate`, `treasure`, `gold`, `vine`, `rubble`
- **Characters:** `mummy`, `explorer`, `snake`, `scarab`, `guardian`
- **Sounds:** `ambience-cave`, `world-drip`, `music-stings-discovery`; search `stone door`, `rumble`
- **Surfaces:** sandstone, carved stone, marble, gold

### Pirate ship

Sailing ship and its deck; pirate, naval and adventure games.

- **Shell:** `ship`, `deck`, `mast`, `sail`, `rigging`, `crow-s-nest`, `cabin`, `hull`, `plank`
- **Furniture:** `captain-desk`, `hammock`, `chest`, `barrel`, `table`
- **Props:** `cannon`, `cannonball`, `ship-wheel`, `anchor`, `rope`, `flag` (Jolly Roger), `treasure-chest`, `gold-coin`,
  `map`, `spyglass`, `compass`, `lantern`, `bottle`, `parrot`
- **Characters:** `pirate`, `captain`, `sailor`, `parrot`, `skeleton`
- **Sounds:** `ambience-ocean`, `combat-artillery` (cannons), `vehicles-boat`; search `ship creak`, `sails`
- **Surfaces:** weathered wood, canvas, brass, rope

### Wild West town

Frontier main street; westerns, shoot-outs and horse riding.

- **Shell:** `saloon`, `sheriff-office`, `bank`, `general-store`, `wooden-building`, `boardwalk`, `water-tower`,
  `windmill`, `railroad`, `corral`
- **Furniture:** `bar-counter`, `poker-table`, `rocking-chair`, `bench`
- **Props:** `wagon`, `stagecoach`, `barrel`, `crate`, `hay-bale`, `wanted-poster`, `revolver`,
  `cowboy-hat`, `lasso`, `horseshoe`, `cactus`, `tumbleweed`, `steam-locomotive`, `piano`
- **Characters:** `cowboy`, `sheriff`, `outlaw`, `horse`, `bartender`
- **Sounds:** `guns-pistol`, `ambience-wind`, `creatures-animals`, `vehicles-train`; search `saloon piano`, `spurs`
- **Surfaces:** dust, weathered planks, adobe

### Feudal Japan

Castles, villages and shrines of old Japan; samurai, ninja and stealth games.

- **Shell:** `pagoda`, `torii`, `shrine`, `japanese-house`, `shoji`, `tatami`, `wooden-bridge`, `stone-lantern`,
  `castle`
- **Furniture:** `low-table`, `futon`, `folding-screen`, `cushion`
- **Props:** `katana`, `paper-lantern`, `bonsai`, `cherry-blossom`, `bamboo`, `koi-pond`, `tea-set`, `sake`,
  `armor` (samurai), `bell`, `drum`, `umbrella`
- **Characters:** `samurai`, `ninja`, `monk`, `geisha`, `peasant`
- **Sounds:** `combat-sword-swing`, `creatures-birds`, `ambience-wind`; search `shakuhachi`, `temple bell`
- **Surfaces:** tatami, rice paper, dark timber, stone

### Wizard tower

A mage's home and workshop; fantasy RPGs and puzzle games.

- **Shell:** `tower`, `spiral-staircase`, `round-room`, `balcony`, `observatory`
- **Furniture:** `bookshelf`, `desk`, `alchemy-table`, `chair`, `chest`
- **Props:** `spellbook`, `book`, `scroll`, `potion`, `cauldron`, `crystal-ball`, `wand`, `staff`, `candle`, `skull`,
  `telescope`, `globe`, `hourglass`, `herb`, `jar`, `rune`, `magic-circle`
- **Characters:** `wizard`, `witch`, `familiar` (`cat`, `owl`, `raven`)
- **Sounds:** `items-potion`, `sci-fi-teleport`; search `magic spell`, `bubbling cauldron`
- **Surfaces:** stone, wood, parchment (`type=vfx` for magic effects)

## 9. Horror

### Haunted house

Old mansion with something inside; horror and mystery.

- **Shell:** `mansion`, `victorian-house`, `staircase`, `corridor`, `fireplace`, `secret-door`
- **Furniture:** `antique-chair`, `four-poster-bed`, `grandfather-clock`, `piano`, `wardrobe`, `dresser`, `sofa`
  (sheet-covered)
- **Props:** `portrait`, `mirror`, `candle`, `candelabra`, `doll`, `music-box`, `rocking-chair`, `cobweb`, `cross`,
  `ouija-board`, `old-photo`, `key`, `blood`
- **Characters:** `ghost`, `zombie`, `doll`, `cat`
- **Sounds:** `world-door-creak`, `character-whisper`, `character-heartbeat`, `music-stings-danger`, `ambience-thunder`
- **Surfaces:** rotten wood, peeling wallpaper, dust

### Graveyard

Cemetery at night; horror, Halloween and zombie games.

- **Shell:** `cemetery`, `gravestone`, `tombstone`, `mausoleum`, `crypt`, `iron-fence`, `gate`, `chapel`
- **Props:** `grave`, `coffin`, `cross`, `angel-statue`, `skull`, `bones`, `shovel`, `lantern`, `dead-tree`, `pumpkin`,
  `candle`, `fog`, `crow`
- **Characters:** `zombie`, `skeleton`, `ghost`, `gravedigger`, `vampire`
- **Sounds:** `ambience-night`, `creatures-zombie`, `creatures-wolf`, `ambience-wind`; search `crows`
- **Surfaces:** dark grass, mud, mossy stone; night and full moon skies

### Abandoned asylum

Derelict hospital or institution; psychological horror.

- **Shell:** `corridor`, `cell`, `broken-window`, `rusty-door`, `flickering-light`, `stairwell`
- **Furniture:** `hospital-bed`, `wheelchair`, `straitjacket`, `operating-table`, `filing-cabinet`
- **Props:** `debris`, `broken-glass`, `syringe`, `medical-tray`, `old-tv`, `writing` (on walls), `blood`, `doll`,
  `chains`
- **Characters:** `patient`, `doctor`, `ghost`, `monster`
- **Sounds:** `character-scream`, `character-heavy-breathing`, `world-door-creak`, `world-drip`, `music-stings-danger`
- **Surfaces:** cracked tiles, mould, peeling paint, rust

## 10. Science fiction

### Spaceship interior

Corridors, bridge and engine room of a starship; sci-fi shooters, horror and sims.

- **Shell:** `sci-fi-corridor`, `airlock`, `bulkhead`, `sliding-door`, `bridge`, `hangar`, `vent`, `cockpit`
- **Furniture:** `captain-chair`, `control-panel`, `console`, `bunk`, `cryopod`, `locker`
- **Props:** `hologram`, `screen`, `terminal`, `reactor`, `engine`, `pipe`, `cable`, `crate`, `cargo-container`,
  `med-bay`, `space-suit`, `helmet`, `robot`, `drone`, `fire-extinguisher`
- **Characters:** `astronaut`, `alien`, `android`, `robot`, `space-marine`
- **Sounds:** `space-engine`, `space-door`, `space-alarm`, `space-ui`, `space-comms`, `sci-fi-hum`, `space-ambience`
- **Surfaces:** panelled metal, scratched steel, glowing trim

### Space station

Orbital station with modules and docking bays; survival, puzzle and exploration.

- **Shell:** `space-station`, `module`, `docking-bay`, `solar-panel`, `window` (viewport), `airlock`, `truss`
- **Furniture:** `console`, `sleeping-bag`, `exercise-bike`, `table`
- **Props:** `satellite`, `antenna`, `space-shuttle`, `capsule`, `space-suit`, `oxygen-tank`, `tool`, `debris`,
  `laptop`, `plant` (hydroponics)
- **Characters:** `astronaut`, `robot`
- **Sounds:** `space-ambience`, `sci-fi-hum`, `space-door`, `space-comms`, `space-alarm`
- **Surfaces:** white panels, foil, metal; starfield and planet skies

### Moon and alien planet

Barren moons, alien jungles and colonies; exploration, survival and shooters.

- **Shell:** crater terrain, `moon-base`, `dome`, `habitat`, `landing-pad`, `alien-structure`, `rock-arch`
- **Props:** `rover`, `lander`, `rocket`, `spaceship`, `flag`, `antenna`, `alien-plant`, `crystal`, `meteorite`,
  `mining-drill`, `solar-panel`, `space-suit`
- **Characters:** `astronaut`, `alien`, `creature`, `robot`
- **Sounds:** `space-ambience`, `space-alien`, `space-thrusters`, `ambience-wind`
- **Surfaces:** regolith, alien rock, ice; planet and nebula skies (`type=skies`)

### Cyberpunk city

Neon megacity in the rain; action, stealth, driving and RPGs.

- **Shell:** `skyscraper`, `megastructure`, `neon-sign`, `billboard`, `walkway`, `alley`,
  `rooftop`, `street`
- **Props:** `flying-car`, `hover-car`, `motorcycle`, `vending-machine`, `food-stall`, `drone`, `security-camera`,
  `cable`, `antenna`, `screen`, `cyberdeck`, `implant`, `trash`, `umbrella`
- **Characters:** `cyborg`, `hacker`, `android`, `gang-member`, `cop`
- **Sounds:** `ambience-city`, `ambience-rain`, `sci-fi-hum`, `sci-fi-computer`; search `cyberpunk ambience`
- **Surfaces:** wet asphalt, neon glow, concrete, chrome

### Post-apocalyptic wasteland

Ruined world after a collapse; survival, shooters and crafting.

- **Shell:** `ruined-building`, `ruins`, `shack`, `barricade`, `scrap-wall`, `watchtower`, `bunker`
- **Props:** `car-wreck`, `rusty-car`, `barrel`, `fire-barrel`, `tire`, `scrap-metal`, `sandbag`, `gas-mask`,
  `jerrycan`, `canned-food`, `radio`, `generator`, `water-purifier`, `skull`, `radiation-sign`, `makeshift-weapon`
- **Characters:** `survivor`, `raider`, `mutant`, `zombie`, `dog`
- **Sounds:** `ambience-wind`, `world-fire`, `creatures-zombie`, `world-metal-clang`; search `geiger counter`
- **Surfaces:** cracked asphalt, rust, dust, scorched concrete; hazy, orange skies

## Rooms and buildings by purpose

A setting says what a whole level is (a military base, a refinery); inside it, every building and room is also *for*
something: an armoury, a mess hall, a pump house. When a level has buildings, each one should read as what it is for
the moment the player looks in, without a word of text. Three things do that:

1. **A sign by the door** naming it in plain words (`ARMOURY`, `PUMP HOUSE`), where the player approaches.
2. **Its signature furniture**, visible from the door: the two or three pieces nobody would put anywhere else (gun
   racks in an armoury, bunks in a barracks, long tables in a mess hall).
3. **Something on the walls** that belongs there: a whiteboard in an office, a notice board in a barracks, tools on a
   pegboard in a garage, a map in a headquarters.

Furnish the building for its purpose, not for the level's setting: an office on a military base still has desks and a
whiteboard. Keep the purpose's pieces in the same style as the rest of the level, and don't block the way through
(signature pieces stand against walls and in corners). A small hut needs only one signature piece and one wall item.

Each purpose below lists its **signature** pieces (pick at least two), **also** pieces that round it out, what goes on
its **walls**, and the **sign** words that fit it. Names are Party Assets search terms, as elsewhere in this guide.

| Purpose | Signature | Also | Walls | Sign |
|---|---|---|---|---|
| Office | `desk`, `office-chair`, `filing-cabinet` | `computer`, `monitor`, `water-cooler`, `houseplant`, `printer` | `whiteboard`, `notice-board`, `clock` | Office, Site office, Yard office |
| Headquarters / command | `map-table`, `desk`, `filing-cabinet` | `radio`, `flag`, `safe`, `conference-table` | `whiteboard`, wall `map`, `notice-board` | Headquarters, Command post, Captain's quarters |
| Control room | `control-desk`, `console`, `switch-cabinet` | `monitor`, `office-chair`, `control-panel` | `whiteboard`, `schematic`, `warning-sign` | Control room, Launch control, Signal box |
| Server room | `server-rack`, `switch-cabinet`, `console` | `cable`, `air-conditioner`, `fire-extinguisher` | `notice-board`, `warning-sign` | Server room, Data centre |
| Armoury | `gun-rack` / `weapon-rack`, `ammo-box`, `ammo-crate` | `workbench`, `locker`, `rifle`, `helmet` | `notice-board`, `weapon-rack` | Armoury, Arms store |
| Barracks / quarters | `bunk-bed`, `locker` | `footlocker`, `desk`, `chair`, `boots` | `notice-board`, `poster`, `clock` | Barracks, Crew quarters, Bunkhouse, Workers' hut |
| Mess hall / canteen | `picnic-table` or long `table` with `bench` | `water-cooler`, `fridge`, `serving-counter`, `tray` | `notice-board`, `menu-board`, `clock` | Mess hall, Canteen |
| Guard post / checkpoint | `desk` with a `radio`, `gun-rack` | `filing-cabinet`, `chair`, `monitor`, `barrier` | `notice-board`, wall `map` | Gatehouse, Checkpoint, Guard hut, Security office |
| Radio room | `radio` on a `desk`, `switch-cabinet` | `headphones`, `antenna`, `chair` | `notice-board` (frequencies, call signs) | Radio hut, Radio room |
| Pump house / plant room | `electric-motor`, `pump`, `valve`, `switch-cabinet` | `pipe`, `gauge`, `control-terminal` | `notice-board`, `warning-sign` | Pump house, Plant room |
| Garage / workshop | `workbench`, `jerrycan`, `drill-press` | `pallet`, `tire`, `toolbox`, `generator`, a vehicle | `pegboard` with tools, `notice-board` | Garage, Motor pool, Vehicle shed |
| Store / depot | `crate`, `pallet`, `ammo-box`, `shelf` | `jerrycan`, `barrel`, `forklift`, `sack` | `notice-board` (stock list), nothing | Store, Stores, Rail depot |
| Cell / lock-up | `bed` or `bunk-bed`, `bucket` | `chain`, `prison-bars`, `stool` | bare | Lock-up, Cells, Detention |

Free wall and rack pieces for this (CC BY 4.0, from Sketchfab; credit the author): `Whiteboard` by tboiston
(sketchfab.com/3d-models/d0b05bd140734a799666f0a29e1fe1bb), `Notice Apocalypse Board` by Chloe Groombridge
(sketchfab.com/3d-models/2adc1b272c2a4b3ca8d7226ddba3a85d), `Gun Rack` by Javier_Fernandez
(sketchfab.com/3d-models/394e6e2958e04c3bbc8bc7c305e48f4c) and `Picnic Table` by Jay
(sketchfab.com/3d-models/bf2dc890a1d647f1a7e91066411cd14b).

## Shared components

Components most settings need, whatever the place. Pick the version that matches the setting's era and style. For the
parts of the building itself (shutters, air conditioning, circuit panels, solar panels, pipes, alarms...), see
[Building components](building-components.md).

| Kit | Components |
|---|---|
| Building shell | `wall`, `floor`, `ceiling`, `door`, `window`, `stairs`, `railing`, `column`, `beam`, `roof`, `modular` kits |
| Lighting | `ceiling-light`, `lamp`, `wall-light`, `street-light`, `torch`, `candle`, `lantern`, `spotlight`, `neon-sign` |
| Storage | `crate`, `barrel`, `box`, `cardboard-box`, `chest`, `shelf`, `cabinet`, `locker`, `sack` |
| Clutter | `paper`, `book`, `bottle`, `cup`, `can`, `trash`, `debris`, `rubble`, `cobweb`, `graffiti`, `poster` |
| Interaction | `door`, `lever`, `switch`, `button`, `key`, `keycard`, `chest`, `ladder`, `elevator`, `console` |
| Safety and signs | `fire-extinguisher`, `sign`, `exit-sign`, `warning-sign`, `security-camera`, `traffic-cone`, `barrier` |
| Nature dressing | `tree`, `bush`, `grass`, `flower`, `rock`, `boulder`, `log`, `cloud` (`type=foliage`, `type=skies`) |
| Vehicles | `car`, `truck`, `bus`, `motorcycle`, `bicycle`, `boat`, `airplane`, `helicopter`, `train`, `spaceship` |
| Pickups | `coin`, `gem`, `health-pack`, `ammo`, `potion`, `key` (`game=items` sounds to match) |
| Effects | fire, smoke, sparks, dust, water, magic (`type=vfx`, `type=shaders`) |
| Footsteps | `movement-steps-wood`, `-concrete`, `-metal`, `-grass`, `-gravel`, `-snow`, `-water`: match the floor surface |

## Building a setting's asset list

1. Pick the setting, then mark the components that matter for the game's genre and camera. Give every building or
   room a purpose and furnish it from [Rooms and buildings by purpose](#rooms-and-buildings-by-purpose). A top-down game needs
   recognisable silhouettes (desks, beds, cars); a first-person game also needs the small props players walk up to.
2. Check the files your games already share first (see [Getting assets into a game](asset-library.md)), then search
   each component on Party Assets with the game's filters, for example `GET /api/search?q=office chair&commercial=1&format=glb&style=realistic`.
3. Keep one style across the set: the same `style=` value, similar triangle counts (`sort=poly-asc`) and, where
   possible, one author or pack. A pack from one source (search the setting itself, such as `q=office`, `q=dungeon`)
   often covers half the list in a matching style.
4. Add the matching ambience and footstep sounds and the floor and wall textures, then any characters.
5. Record every license and credit in the game's credits: author, source URL and license.
