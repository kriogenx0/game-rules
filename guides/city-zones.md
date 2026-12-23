# City Zones & Their Models

How to lay out a city or regional map by zone (residential, commercial, industrial, civic, parks, transport, rural
and farmland), and which models make each zone read as what it is. A street of detached houses with lawns and
mailboxes is a suburb before the player sees a sign; a block of warehouses, loading docks and forklifts is an
industrial estate.

This guide is the map-scale companion to [Game settings and their components](game-settings.md), which lists what
fills a single place (an office, a kitchen, a farm), and [Building components](building-components.md), which
lists the parts of the buildings themselves. Like them, it is an idea bank, not a requirement: a map needs only the
zones and models that the game's camera and scope can show.

## How to read this guide

Each zone has a one-line description, how it plays in a game, then its models in up to seven groups:

- **Buildings:** the structures the zone is made of, from the street.
- **Street and lot:** what sits between the buildings: roads, sidewalks, fences, yards, parking.
- **Props:** street furniture and the small objects that make the zone recognisable.
- **Vehicles:** what is parked and driving there.
- **Characters:** people and animals who belong there.
- **Sounds:** Party Assets game sound tags (`game=` on `/api/sounds/search`), plus plain words to search for where no
  tag fits.
- **Surfaces:** texture and sky words for `/api/assets/search` (`type=textures` or `type=skies`).

Model names in backticks are written as [Party Assets](https://partyassets.dancepartygames.com) tags (lowercase, singular, hyphens for spaces). To find one,
search its words with `q=`, which matches titles and tags: `GET /api/search?q=fire hydrant`. A one-word name also works
as a tag filter (`tag=house`), but most sources tag in single words, so a hyphenated name finds far more with `q=` than
with `tag=`. Every name here returned results from the model search when this guide was written. Add `commercial=1`, a
`format=` and a `style=` that fits the game (or use
the search tools of its MCP connector, `https://partyassets.dancepartygames.com/mcp`).

For the inside of a building in any zone (an office floor, a hospital ward, a barn), use the matching setting in the
[game settings guide](game-settings.md).

## Zones at a glance

The colours are the ones planners commonly use on zoning maps; city-builder games often use their own (green
residential, blue commercial, yellow industrial). Use either consistently on a minimap or a planning overlay.

| Zone | Map colour | Types |
|---|---|---|
| [Residential](#1-residential) | Yellow (light to dark by density) | Suburban houses, Townhouses and row houses, Apartment blocks, Informal settlement |
| [Commercial](#2-commercial) | Red | Downtown core, Main street, Strip mall and big box, Entertainment district, Hotel and tourist strip |
| [Mixed use](#3-mixed-use) | Orange or striped | Shops below, homes above |
| [Industrial](#4-industrial) | Purple | Business park and light industry, Heavy industry, Port and logistics |
| [Civic and institutional](#5-civic-and-institutional) | Blue | Civic centre, Campus, Medical district, Emergency services, Places of worship |
| [Parks and open space](#6-parks-and-open-space) | Green | City park, Plaza and square, Waterfront, Cemetery, Sports grounds |
| [Transport and utilities](#7-transport-and-utilities) | Grey | Road network, Rail, Airport, Power and water, Waste |
| [Rural and farmland](#8-rural-and-farmland) | Light green or tan | Crop farmland, Pasture and ranch, Orchard and vineyard, Village, Countryside roads, Forestry and wild edge |
| [Historic district](#9-historic-district) | Brown or outlined | Old town |

## 1. Residential

Where people live. Density rises toward the centre: detached houses at the edge, row houses between, towers near
downtown. Residential streets are quiet, narrow and lined with trees, driveways and parked cars.

### Suburban houses

Detached family houses on their own lots; horror, delivery, neighbourhood and open-world games.

- **In a game:** safe-looking streets for a slow-burn threat, front doors for deliveries, back yards to cut through.
- **Buildings:** `house`, `bungalow`, `garage`, `shed`, `porch`
- **Street and lot:** `driveway`, `lawn`, `picket-fence`, `hedge`, `sidewalk`, `street-light`, `cul-de-sac`
- **Props:** `mailbox`, `trash-bin`, `basketball-hoop`, `sprinkler`, `garden-gnome`, `doghouse`, `swing-set`,
  `trampoline`, `barbecue`, `lawn-mower`, `for-sale-sign`
- **Vehicles:** `car`, `minivan`, `pickup-truck`, `bicycle`, `school-bus`
- **Characters:** `neighbour`, `mail-carrier`, `child`, `jogger`, `dog`
- **Sounds:** `creatures-birds`, `creatures-dog`, `vehicles-car`; search `lawnmower`, `suburban ambience`
- **Surfaces:** grass, asphalt, siding, roof shingles

### Townhouses and row houses

Attached houses sharing side walls along a street; dense, walkable neighbourhoods in older cities.

- **In a game:** long continuous facades for rooftop runs and doorway cover; stoops and back gardens for encounters.
- **Buildings:** `townhouse`, `row-house`, `terraced-house`, `brownstone`, `duplex`
- **Street and lot:** `stoop`, `sidewalk`, `railing`, `street-tree`, `back-garden`, `alley`
- **Props:** `trash-can`, `mailbox`, `bicycle-rack`, `planter`, `flower-box`, `street-sign`, `fire-hydrant`
- **Vehicles:** `car`, `bicycle`, `scooter`, `delivery-van`
- **Characters:** `pedestrian`, `neighbour`, `child`, `cat`
- **Sounds:** `ambience-city`, `creatures-birds`, `world-door-close`
- **Surfaces:** brick, brownstone, cobblestone, asphalt

### Apartment blocks

Multi-storey housing, from walk-ups to high-rise towers and estates; urban crime, survival and vertical levels.

- **In a game:** many windows and floors to search, stairwells and lifts as choke points, balconies to climb between.
- **Buildings:** `apartment-building`, `high-rise`, `tower-block`, `apartment-complex`
- **Street and lot:** `parking-lot`, `courtyard`, `playground`, `entrance-canopy`, `fire-escape`, `balcony`
- **Props:** `intercom`, `mailbox`, `dumpster`, `bicycle-rack`, `satellite-dish`, `air-conditioner`, `clothesline`,
  `bench`
- **Vehicles:** `car`, `scooter`, `bicycle`
- **Characters:** `pedestrian`, `resident`, `child`, `teenager`
- **Sounds:** `ambience-city`, `world-door-close`, `movement-steps-concrete`; search `elevator`
- **Surfaces:** concrete, render, brick, tile

### Informal settlement

Self-built housing on the edge of a city (shanty town, favela, slum); parkour, survival and crime games.

- **In a game:** dense, irregular routes over roofs and through narrow lanes; every surface climbable.
- **Buildings:** `shack`, `shanty`, `hut`, `favela`
- **Street and lot:** `dirt-road`, `stairs`, `corrugated-fence`, `water-tank`, `power-line`
- **Props:** `tarp`, `barrel`, `bucket`, `clothesline`, `crate`, `tire`, `satellite-dish`, `graffiti`, `stall`
- **Vehicles:** `motorcycle`, `scooter`, `bicycle`
- **Characters:** `child`, `vendor`, `gang-member`, `dog`, `chicken`
- **Sounds:** `ambience-crowd`, `creatures-dog`, `world-metal-clang`; search `rain on tin roof`
- **Surfaces:** corrugated metal, rust, dirt, painted concrete

## 2. Commercial

Where people buy, sell and work in offices. The busiest streets of a map: wide roads, traffic lights, signs and
shop windows. Commercial land sits along main roads and at the centre.

### Downtown core

The tall centre of a city with offices, banks and towers (the central business district); open worlds, heists,
superhero and driving games.

- **In a game:** the skyline landmark players navigate by; lobbies, rooftops and helipads for set pieces.
- **Buildings:** `skyscraper`, `office-building`, `bank`, `glass-tower`, `parking-garage`, `hotel`
- **Street and lot:** `road`, `crosswalk`, `traffic-light`, `street-light`, `sidewalk`, `bollard`, `subway-entrance`
- **Props:** `bench`, `bus-stop`, `newspaper-stand`, `phone-booth`, `fire-hydrant`, `parking-meter`, `manhole`,
  `billboard`, `atm`, `planter`, `food-cart`, `trash-can`
- **Vehicles:** `car`, `taxi`, `bus`, `police-car`, `limousine`, `delivery-truck`
- **Characters:** `businessman`, `pedestrian`, `police-officer`, `taxi-driver`, `pigeon`
- **Sounds:** `ambience-city`, `vehicles-car`, `vehicles-horn`, `ambience-crowd`; search `traffic`, `siren`
- **Surfaces:** asphalt, concrete, glass facade, steel, marble

### Main street

A high street of small shops, cafés and services, two or three storeys tall; cosy, mystery and small-town games.

- **In a game:** a hub to shop, talk to NPCs and pick up quests; each storefront a recognisable destination.
- **Buildings:** `storefront`, `shop`, `cafe`, `bakery`, `pharmacy`, `barbershop`, `post-office`, `diner`
- **Street and lot:** `sidewalk`, `awning`, `street-light`, `crosswalk`, `street-parking`, `shop-sign`
- **Props:** `bench`, `planter`, `flower-pot`, `trash-can`, `bicycle-rack`, `sandwich-board`, `cafe-table`,
  `parking-meter`, `mailbox`, `clock`
- **Vehicles:** `car`, `bicycle`, `delivery-van`
- **Characters:** `shopkeeper`, `pedestrian`, `waiter`, `dog`
- **Sounds:** `ambience-crowd`, `world-door-open`; search `shop bell`, `cafe ambience`
- **Surfaces:** brick, painted wood, paving stones, asphalt

### Strip mall and big box

Car-centred shopping: a row of shops or one large store behind a big parking lot; zombie, survival and looting games.

- **In a game:** open parking lots as killing fields, wide store interiors full of loot, rooftop vents to sneak through.
- **Buildings:** `supermarket`, `shopping-mall`, `warehouse-store`, `gas-station`, `fast-food-restaurant`, `car-wash`
- **Street and lot:** `parking-lot`, `parking-space`, `curb`, `light-pole`, `pylon-sign`
- **Props:** `shopping-cart`, `cart-corral`, `traffic-cone`, `speed-bump`, `dumpster`, `vending-machine`, `ice-chest`,
  `fuel-pump`, `price-sign`
- **Vehicles:** `car`, `suv`, `pickup-truck`, `delivery-truck`
- **Characters:** `shopper`, `cashier`, `security-guard`
- **Sounds:** `vehicles-car`, `ambience-crowd`; search `shopping cart`, `supermarket ambience`
- **Surfaces:** asphalt with painted lines, concrete, stucco, metal cladding

### Entertainment district

Bars, clubs, cinemas and theatres lit up at night; crime, nightlife, rhythm and social games.

- **In a game:** neon-lit night streets, queues and bouncers, crowds to blend into.
- **Buildings:** `nightclub`, `bar`, `cinema`, `theatre`, `casino`, `arcade`
- **Street and lot:** `neon-sign`, `marquee`, `red-carpet`, `velvet-rope`, `street-light`
- **Props:** `billboard`, `poster`, `food-truck`, `taxi`, `bench`, `trash-can`, `bottle`
- **Vehicles:** `taxi`, `limousine`, `car`, `police-car`
- **Characters:** `bouncer`, `dancer`, `pedestrian`, `police-officer`
- **Sounds:** `ambience-crowd`, `ambience-night`, `ambience-city`; search `club music muffled`
- **Surfaces:** wet asphalt, neon glow, brick, chrome

### Hotel and tourist strip

Hotels, souvenir shops and attractions along a beach, a resort or a famous view; holiday, mystery and heist games.

- **In a game:** crowds of strangers, room keys, lobbies and pools as social spaces.
- **Buildings:** `hotel`, `motel`, `resort`, `souvenir-shop`, `restaurant`
- **Street and lot:** `promenade`, `palm-tree`, `pool`, `parking-lot`, `sign`
- **Props:** `umbrella`, `sun-lounger`, `luggage`, `ice-cream-cart`, `postcard`, `bench`
- **Vehicles:** `taxi`, `tour-bus`, `rental-car`, `scooter`
- **Characters:** `tourist`, `bellhop`, `receptionist`, `lifeguard`
- **Sounds:** `ambience-crowd`, `ambience-ocean`, `world-splash`
- **Surfaces:** stucco, tile, sand, palm-lined paving

## 3. Mixed use

### Shops below, homes above

Streets where the ground floor is shops and the floors above are apartments or offices; the default for old European
and Asian cities and for new walkable districts.

- **In a game:** one block holds a shop, a flat and a rooftop: good for dense, small maps that still feel lived in.
- **Buildings:** `shophouse`, `apartment-building`, `storefront`, `balcony`, `cafe`
- **Street and lot:** `sidewalk`, `awning`, `street-tree`, `bicycle-lane`, `crosswalk`
- **Props:** `cafe-table`, `planter`, `bicycle-rack`, `scooter`, `trash-can`, `shop-sign`, `air-conditioner`,
  `flower-box`
- **Vehicles:** `bicycle`, `scooter`, `car`, `tram`
- **Characters:** `pedestrian`, `shopkeeper`, `resident`, `cyclist`
- **Sounds:** `ambience-city`, `ambience-crowd`
- **Surfaces:** render, brick, paving stones, tile

## 4. Industrial

Where things are made, stored and shipped. Big plots, fences and few windows, kept away from houses by roads, rail or
green buffers. Usually beside a highway, a rail line or water.

### Business park and light industry

Low warehouses, workshops and offices on wide plots; stealth, delivery and shooter maps.

- **In a game:** fenced lots with one gate, loading bays to breach, open yards between long, blank walls.
- **Buildings:** `warehouse`, `workshop`, `garage`, `office-building`, `storage-unit`
- **Street and lot:** `loading-dock`, `chain-link-fence`, `gate`, `parking-lot`, `security-booth`
- **Props:** `pallet`, `forklift`, `crate`, `dumpster`, `oil-drum`, `shipping-container`, `roller-door`,
  `security-camera`
- **Vehicles:** `van`, `box-truck`, `forklift`, `pickup-truck`
- **Characters:** `worker`, `security-guard`, `driver`
- **Sounds:** `world-metal-clang`, `vehicles-engine`; search `forklift`, `reversing beeper`
- **Surfaces:** concrete, corrugated metal, asphalt, painted lines

### Heavy industry

Factories, refineries, steel works and chemical plants; shooters, industrial horror and disaster games.

- **In a game:** catwalks and pipes for vertical routes, hazards (fire, steam, molten metal, toxic tanks), a
  smokestack landmark.
- **Buildings:** `factory`, `refinery`, `smokestack`, `silo`, `storage-tank`, `cooling-tower`, `power-plant`
- **Street and lot:** `catwalk`, `pipe`, `conveyor`, `chain-link-fence`, `rail-track`, `crane`
- **Props:** `barrel`, `oil-drum`, `valve`, `pressure-gauge`, `warning-sign`, `scaffolding`, `generator`
- **Vehicles:** `truck`, `tanker-truck`, `freight-train`, `excavator`
- **Characters:** `worker`, `engineer`, `hazmat`
- **Sounds:** `world-metal-clang`, `world-fire`, `vehicles-train`; search `factory ambience`, `steam hiss`
- **Surfaces:** rust, steel, grimy concrete, oil stains; smoggy skies

### Port and logistics

Container terminals, docks, rail yards and distribution centres; heist, smuggling and open-world missions.

- **In a game:** stacks of containers form a maze; cranes give high ground; ships and trains carry the objective away.
- **Buildings:** `warehouse`, `container-crane`, `gantry-crane`, `lighthouse`, `customs-office`
- **Street and lot:** `dock`, `pier`, `quay`, `rail-track`, `fence`, `gate`
- **Props:** `shipping-container`, `bollard`, `rope`, `crate`, `pallet`, `buoy`, `fishing-net`
- **Vehicles:** `cargo-ship`, `tugboat`, `freight-train`, `semi-truck`, `forklift`
- **Characters:** `dock-worker`, `sailor`, `security-guard`, `seagull`
- **Sounds:** `ambience-ocean`, `vehicles-boat`, `world-metal-clang`; search `ship horn`, `seagulls`
- **Surfaces:** concrete, rusted steel, wet wood, water

## 5. Civic and institutional

Public buildings, usually landmarks on a square or a main road, with steps, flags and open space in front.

### Civic centre

Town hall, courts, library and post office around a square; story hubs, protests and siege set pieces.

- **Buildings:** `town-hall`, `courthouse`, `library`, `post-office`, `museum`, `capitol`
- **Street and lot:** `plaza`, `steps`, `column`, `flagpole`, `fountain`
- **Props:** `statue`, `monument`, `bench`, `flag`, `notice-board`, `lamp-post`
- **Characters:** `politician`, `guard`, `police-officer`, `pigeon`
- **Sounds:** `ambience-crowd`, `ambience-city`; search `bell tower`
- **Surfaces:** marble, limestone, granite, paving stones

### Campus

Schools and universities: buildings around lawns and paths; school, mystery and horror games.

- **Buildings:** `school`, `university`, `gymnasium`, `dormitory`, `library`
- **Street and lot:** `lawn`, `path`, `fence`, `parking-lot`, `sports-field`, `bleachers`
- **Props:** `school-bus`, `bicycle-rack`, `bench`, `locker`, `notice-board`, `flagpole`
- **Characters:** `student`, `teacher`, `janitor`, `child`
- **Sounds:** `ambience-crowd`, `character-laugh`; search `school bell`
- **Surfaces:** brick, grass, asphalt, concrete

### Medical district

Hospitals, clinics and care homes; outbreak, horror and rescue games.

- **Buildings:** `hospital`, `clinic`, `helipad`, `parking-garage`
- **Street and lot:** `emergency-entrance`, `canopy`, `parking-lot`, `sign`
- **Props:** `stretcher`, `wheelchair`, `bench`, `vending-machine`
- **Vehicles:** `ambulance`, `helicopter`
- **Characters:** `doctor`, `nurse`, `paramedic`, `patient`
- **Sounds:** `ambience-crowd`, `vehicles-helicopter`; search `ambulance siren`, `heart monitor`
- **Surfaces:** white render, glass, concrete, lino

### Emergency services

Fire, police and ambulance stations, spread across the map so every zone is covered; dispatch and response games.

- **Buildings:** `fire-station`, `police-station`, `watchtower`
- **Street and lot:** `garage`, `parking-lot`, `flagpole`, `barrier`
- **Props:** `fire-hydrant`, `hose`, `traffic-cone`, `barricade`, `police-tape`
- **Vehicles:** `fire-truck`, `police-car`, `ambulance`, `police-van`
- **Characters:** `firefighter`, `police-officer`, `paramedic`
- **Sounds:** `vehicles-car`, `world-fire`; search `siren`, `fire alarm`
- **Surfaces:** brick, concrete, red paint

### Places of worship

Churches, mosques, temples and synagogues; landmarks, story beats and safe zones.

- **Buildings:** `church`, `cathedral`, `mosque`, `temple`, `synagogue`, `chapel`
- **Street and lot:** `steps`, `bell-tower`, `courtyard`, `graveyard`, `gate`
- **Props:** `bell`, `candle`, `bench`, `statue`, `cross`
- **Characters:** `priest`, `monk`, `pilgrim`
- **Sounds:** `ambience-wind`; search `church bells`, `choir`
- **Surfaces:** stone, stained glass, plaster

## 6. Parks and open space

Green and open land that breaks up the built zones, gives long sight lines and works as a buffer between noisy and
quiet zones.

### City park

- **Buildings:** `gazebo`, `pavilion`, `bandstand`, `public-toilet`
- **Street and lot:** `path`, `pond`, `bridge`, `fence`, `lamp-post`, `lawn`
- **Props:** `bench`, `picnic-table`, `swing`, `slide`, `fountain`, `statue`, `drinking-fountain`, `trash-can`,
  `flower-bed`, `tree`, `bush`
- **Characters:** `jogger`, `child`, `dog`, `duck`, `squirrel`
- **Sounds:** `creatures-birds`, `character-laugh`, `world-splash`
- **Surfaces:** grass, gravel path, rubber playground, sand

### Plaza and square

Paved open space in front of civic or commercial buildings; markets, protests, festivals and boss arenas.

- **Street and lot:** `plaza`, `fountain`, `steps`, `bollard`, `lamp-post`
- **Props:** `statue`, `monument`, `market-stall`, `bench`, `kiosk`, `planter`, `pigeon`
- **Characters:** `pedestrian`, `street-performer`, `vendor`, `tourist`
- **Sounds:** `ambience-crowd`, `ambience-city`
- **Surfaces:** paving stones, cobblestone, granite

### Waterfront

River banks, canals, lakes and beaches inside the city; chases, boats and sunset scenery.

- **Street and lot:** `promenade`, `boardwalk`, `pier`, `railing`, `sea-wall`, `bridge`
- **Props:** `bench`, `lamp-post`, `bollard`, `life-buoy`, `ice-cream-cart`, `fishing-rod`
- **Vehicles:** `boat`, `ferry`, `kayak`, `jet-ski`
- **Characters:** `jogger`, `fisherman`, `tourist`, `seagull`
- **Sounds:** `ambience-ocean`, `ambience-river`, `vehicles-boat`
- **Surfaces:** wet stone, wood planks, sand, water

### Cemetery

- **Street and lot:** `gate`, `iron-fence`, `path`, `mausoleum`, `crypt`
- **Props:** `gravestone`, `tombstone`, `cross`, `angel-statue`, `wreath`, `lantern`, `dead-tree`
- **Characters:** `mourner`, `gravedigger`, `crow`
- **Sounds:** `ambience-wind`, `ambience-night`; search `crows`
- **Surfaces:** grass, moss, weathered stone, fog

### Sports grounds

Stadiums, pitches and courts; sports games, rallies and battles in the stands.

- **Buildings:** `stadium`, `arena`, `grandstand`, `locker-room`
- **Street and lot:** `sports-field`, `running-track`, `bleachers`, `floodlight`, `scoreboard`, `fence`
- **Props:** `goal`, `basketball-hoop`, `tennis-net`, `ball`, `bench`
- **Characters:** `athlete`, `referee`, `fan`
- **Sounds:** `ambience-crowd`; search `whistle`, `stadium crowd`
- **Surfaces:** grass, artificial turf, rubber track, concrete

## 7. Transport and utilities

The networks that tie the zones together and the plants that keep the city running. Roads set the map's structure, so
plan them first.

### Road network

A hierarchy from highways to arterial roads to local streets and alleys. Fewer, wider roads move traffic; many small
streets make a walkable grid. For lane widths, painted lines, intersections and traffic lights, see
[Road design](road-design.md).

- **Street and lot:** `highway`, `road`, `intersection`, `roundabout`, `bridge`, `tunnel`, `overpass`, `crosswalk`,
  `traffic-light`, `street-light`, `guardrail`, `toll-gate`
- **Props:** `road-sign`, `traffic-cone`, `barrier`, `speed-bump`, `manhole`, `billboard`
- **Vehicles:** `car`, `truck`, `bus`, `motorcycle`, `semi-truck`
- **Sounds:** `vehicles-car`, `vehicles-engine`, `vehicles-horn`, `vehicles-skid`; search `highway traffic`
- **Surfaces:** asphalt, road markings, concrete

### Rail

- **Buildings:** `train-station`, `subway-station`, `signal-box`
- **Street and lot:** `rail-track`, `platform`, `level-crossing`, `tram-stop`, `overhead-line`
- **Vehicles:** `train`, `subway`, `tram`, `freight-train`, `locomotive`
- **Sounds:** `vehicles-train`; search `train horn`, `level crossing bell`
- **Surfaces:** gravel ballast, concrete, steel

### Airport

- **Buildings:** `airport`, `terminal`, `hangar`, `control-tower`
- **Street and lot:** `runway`, `taxiway`, `jet-bridge`
- **Props:** `luggage-cart`, `fuel-truck`, `baggage`, `windsock`
- **Vehicles:** `airplane`, `jet`, `helicopter`, `tug`
- **Sounds:** `vehicles-jet`, `vehicles-helicopter`; search `airport announcement`
- **Surfaces:** concrete, asphalt, runway markings

### Power and water

Usually on the edge of the city or next to industry; sabotage, blackout and repair objectives.

- **Buildings:** `power-plant`, `substation`, `water-tower`, `water-treatment`, `dam`, `wind-turbine`
- **Street and lot:** `power-line`, `pylon`, `transformer`, `pipeline`, `solar-farm`, `fence`
- **Props:** `utility-pole`, `transformer-box`, `warning-sign`, `valve`, `pipe`
- **Sounds:** `world-switch`; search `electrical hum`, `transformer buzz`
- **Surfaces:** concrete, galvanised steel, gravel

### Waste

- **Buildings:** `landfill`, `junkyard`, `recycling-plant`, `incinerator`
- **Props:** `trash-bag`, `dumpster`, `car-wreck`, `scrap-metal`, `tire`, `compactor`
- **Vehicles:** `garbage-truck`, `bulldozer`, `crane`
- **Characters:** `worker`, `rat`, `seagull`
- **Sounds:** `world-metal-clang`, `vehicles-engine`; search `garbage truck`
- **Surfaces:** dirt, rust, trash, mud

## 8. Rural and farmland

The land around and between towns: fields, farms, villages and the roads that link them. Open, low and wide, with
long sight lines, so a few landmarks (a silo, a church spire, a windmill) carry the whole view. Farms are large, so
build fields from textures and scattered crop models rather than one model per plant.

### Crop farmland

Fields of grain and vegetables around a farmstead; farming sims, horror, survival and open-world driving.

- **In a game:** tall crops hide players and threats; fields are planted, grown and harvested over a season.
- **Buildings:** `farmhouse`, `barn`, `silo`, `grain-bin`, `shed`, `windmill`, `greenhouse`
- **Street and lot:** `field`, `dirt-road`, `wooden-fence`, `gate`, `hedgerow`, `irrigation`, `ditch`
- **Props:** `hay-bale`, `scarecrow`, `wheat`, `corn`, `pumpkin`, `crate`, `sack`, `wheelbarrow`, `water-trough`,
  `pitchfork`, `well`
- **Vehicles:** `tractor`, `combine-harvester`, `pickup-truck`, `trailer`, `plough`
- **Characters:** `farmer`, `crow`, `dog`
- **Sounds:** `creatures-birds`, `creatures-insects`, `ambience-wind`, `vehicles-engine`; search `tractor`
- **Surfaces:** soil, ploughed field, wheat, grass, dirt road

### Pasture and ranch

Grazing land for livestock with fences, barns and stables; farming, western and survival games.

- **In a game:** herding and rounding up animals; open land for riding and chases.
- **Buildings:** `barn`, `stable`, `chicken-coop`, `pigsty`, `farmhouse`
- **Street and lot:** `pasture`, `wooden-fence`, `barbed-wire`, `gate`, `cattle-guard`, `windpump`
- **Props:** `hay-bale`, `water-trough`, `feed-bucket`, `saddle`, `horseshoe`, `milk-can`, `hay-feeder`
- **Vehicles:** `tractor`, `pickup-truck`, `horse-trailer`
- **Characters:** `farmer`, `cowboy`, `cow`, `horse`, `sheep`, `pig`, `chicken`, `goat`, `dog`
- **Sounds:** `creatures-animals`, `creatures-birds`, `ambience-wind`; search `cow moo`, `sheep`, `rooster`
- **Surfaces:** grass, mud, straw, weathered wood

### Orchard and vineyard

Rows of fruit trees or vines; farming and cosy games, and long straight lanes for chases.

- **Buildings:** `farmhouse`, `winery`, `shed`, `farm-stand`
- **Street and lot:** `orchard`, `vineyard`, `trellis`, `dirt-road`, `wooden-fence`
- **Props:** `apple-tree`, `fruit-tree`, `grape`, `basket`, `ladder`, `crate`, `barrel`, `wine-barrel`
- **Vehicles:** `tractor`, `trailer`
- **Characters:** `farmer`, `picker`, `bee`
- **Sounds:** `creatures-insects`, `creatures-birds`
- **Surfaces:** grass, soil, bark, gravel

### Village

A small settlement at a crossroads: a church, a pub, a shop and a few houses; mystery, cosy and folk-horror games.

- **In a game:** a compact hub where every villager is known; a starting town in an RPG.
- **Buildings:** `cottage`, `church`, `pub`, `general-store`, `post-office`, `farmhouse`, `gas-station`
- **Street and lot:** `village-green`, `stone-wall`, `lane`, `bridge`, `well`
- **Props:** `bench`, `mailbox`, `signpost`, `phone-booth`, `flower-pot`, `bicycle`, `notice-board`
- **Vehicles:** `car`, `tractor`, `bicycle`, `bus`
- **Characters:** `villager`, `elderly`, `farmer`, `dog`, `cat`
- **Sounds:** `creatures-birds`, `ambience-wind`; search `church bells`, `country ambience`
- **Surfaces:** stone, thatch, cobblestone, grass

### Countryside roads

The links between towns and farms; driving, road-trip and chase games.

- **Street and lot:** `country-road`, `dirt-road`, `bridge`, `guardrail`, `level-crossing`, `power-line`
- **Props:** `road-sign`, `signpost`, `mailbox`, `fence`, `hay-bale`, `tree`, `rock`, `billboard`
- **Vehicles:** `pickup-truck`, `tractor`, `car`, `truck`, `motorcycle`
- **Characters:** `hitchhiker`, `deer`, `crow`
- **Sounds:** `vehicles-car`, `ambience-wind`, `creatures-insects`
- **Surfaces:** asphalt, gravel, dirt, grass verge

### Forestry and wild edge

Where farmland gives way to woods, hills and water: the natural border of the map.

- **In a game:** a believable map edge (see the no-invisible-barriers rule in the games rules): dense trees, a river
  or hills rather than a wall.
- **Buildings:** `cabin`, `hunting-stand`, `lumber-mill`, `ranger-station`
- **Street and lot:** `forest`, `trail`, `river`, `log-pile`, `stream`
- **Props:** `tree`, `pine-tree`, `log`, `stump`, `rock`, `bush`, `axe`
- **Vehicles:** `logging-truck`, `atv`
- **Characters:** `hunter`, `lumberjack`, `deer`, `fox`, `wolf`
- **Sounds:** `ambience-forest`, `ambience-river`, `creatures-birds`, `creatures-wolf`
- **Surfaces:** forest floor, bark, moss, mud

## 9. Historic district

### Old town

The oldest part of a city: narrow, winding streets around a square, a church and a market; mystery, stealth and
tourist games.

- **In a game:** irregular streets break sight lines for stealth and chases; the market square is the hub.
- **Buildings:** `medieval-house`, `half-timbered-house`, `townhouse`, `church`, `city-gate`, `clock-tower`,
  `city-wall`
- **Street and lot:** `cobblestone`, `alley`, `archway`, `steps`, `fountain`, `well`
- **Props:** `lantern`, `market-stall`, `barrel`, `cart`, `flower-box`, `shop-sign`, `statue`
- **Vehicles:** `horse-carriage`, `bicycle`, `scooter`
- **Characters:** `tourist`, `vendor`, `pedestrian`, `pigeon`
- **Sounds:** `ambience-crowd`, `movement-steps-concrete`; search `church bells`, `market ambience`
- **Surfaces:** cobblestone, plaster, timber, terracotta roof tiles

## Laying out a city map

1. **Start with terrain and water.** Rivers, coasts and hills decide where the old centre, the port and the bridges go.
2. **Draw the roads.** Highways and rail along the edges and between towns, arterial roads out from the centre, local
   streets inside each block. Leave the old town's streets irregular and make new districts on flat land a grid.
   Near rivers, hills and coasts, bend them as in [Cities that don't follow a grid](organic-cities.md).
3. **Zone by density.** Downtown and mixed use in the centre; apartments around it; row houses, then suburbs further
   out; farmland and villages beyond the edge of the city.
4. **Keep incompatible zones apart.** Put industry next to rail, the port, highways or other industry, and buffer it
   from housing with parks, commercial strips or water. Waste and power plants go on the far side of industry.
5. **Place civic landmarks.** A town hall on the main square, schools and parks inside residential areas, fire and
   police stations spread so every zone is close to one, a hospital on an arterial road.
6. **Give every zone a landmark** the player can see from a distance (a tower, a smokestack, a silo, a spire, a stadium)
   so the map is easy to read. [Open world maps](open-world-maps.md) covers their sizes, spacing and night colors.
7. **Hide the edges.** End the map with farmland running into forest, hills or water, not an invisible wall.

## Building a zone's asset list

1. For each zone on the map, mark the models from its lists that the game's camera will show. A top-down or
   city-builder camera needs building silhouettes and vehicles; a street-level camera also needs the props players walk
   past.
2. Check the files your games already share first (see [Getting assets into a game](asset-library.md)), then search
   each model on Party Assets with the game's filters, for example `GET /api/search?q=apartment building&commercial=1&format=glb&style=realistic`.
3. Keep one style across the whole city: the same `style=` value, similar triangle counts (`sort=poly-asc`) and, where
   possible, one author or pack. Search the zone or kit itself (`q=city`, `q=suburb`, `q=farm`, `q=modular building`)
   for packs that cover many models at once.
4. Make a few building models go far: swap their materials, mirror them and vary their height so a street doesn't
   repeat the same house.
5. Add each zone's ambience and footstep sounds and its road and wall textures, then the vehicles and characters.
6. Record every license and credit in the game's credits: author, source URL and license.
