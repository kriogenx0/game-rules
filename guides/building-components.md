# Building Components

The parts that make a building work: its shell, openings, heating and cooling, power, solar, water, safety and
security systems. These are the details that make a house, office, factory or space station believable, and many of
them make good game mechanics: a circuit panel to cut the lights, ducts to crawl through, shutters to close before a
storm, a generator to refuel.

This guide sits next to [Game settings and their components](game-settings.md), which lists the furniture and
props of each place. That guide says what fills a room; this one says what the building itself is made of. Both are
idea banks, not requirements: a level needs only the parts the player sees or uses.

## How to read this guide

Each system has a table:

- **Component:** its name, written as a [Party Assets](https://partyassets.dancepartygames.com) search term (lowercase, hyphens for spaces). Search the words with
  `q=`, for example `GET /api/search?q=circuit breaker panel`, and add `commercial=1`, a `format=` and a `style=` that
  fits the game.
- **What it is:** what it does and where it is found, inside or out.
- **In a game:** how it can look, sound or play: an interaction, a hazard, a clue or just set dressing.

Sound suggestions use Party Assets game sound tags (`game=` on `/api/sounds/search`) where one fits, otherwise words to
search for.

## 1. Roof and exterior walls

The envelope that keeps weather out. Its materials tell the player the era, climate and wealth of a place at a glance.

| Component | What it is | In a game |
|---|---|---|
| `roof` | Covering of the building: pitched (gable, hip), flat, mansard, dome | Rooftop routes, sniper perches, landing pads; pitch and material set the style |
| `roof-tile` / `shingles` | Overlapping clay, slate, asphalt or wooden pieces on a pitched roof | Loose tiles slide and fall; noisy to walk on |
| `metal-roof` | Corrugated or standing-seam sheets | Rain drums loudly on it; sheds, barns, shanty towns |
| `chimney` | Brick or metal flue for a fireplace, stove or furnace | Climbable, a hiding spot, smoke shows a building is occupied |
| `gutter` / `downspout` | Channels along the eaves and pipes that drain rainwater to the ground | Climbable drainpipe; overflows and drips in rain |
| `skylight` | Window set into the roof | Break-in point, light shaft, a view down into a room |
| `dormer` | Small roofed window structure that sticks out of a sloped roof | Attic windows, rooftop cover |
| `parapet` | Low wall around the edge of a flat roof | Cover on rooftops, edge that stops falls |
| `siding` | Wood, vinyl or metal boards covering outer walls | Suburban houses; bullet holes and weathering show damage |
| `brick-wall` / `stone-wall` / `stucco` | Solid or rendered masonry walls | Durable cover; cracks and soot show age or fire |
| `insulation` | Fibre, foam or board inside walls and roofs | Exposed in attics, ruins and construction sites |
| `scaffolding` | Temporary frame of poles and boards for work on walls | Climbing routes, platforms, collapse hazard |

## 2. Windows, shutters and doors

The openings people and light pass through: where players look, enter, hide and get ambushed.

| Component | What it is | In a game |
|---|---|---|
| `window` | Glazed opening: sash, casement, sliding, fixed, bay | Breakable entry point; light and line of sight; `world-glass-break` |
| `window-frame` / `windowsill` | The frame around the glass and the ledge below it | Ledges to walk along on the outside; plants and items rest on sills |
| `shutters` | Hinged panels beside a window that close over it, louvred or solid | Close before a storm or a siege; open to signal; light through the slats |
| `rolling-shutter` | Metal slats that roll down over a shopfront, garage or window | Shops at night, lockdowns, alarms; loud rattle when raised |
| `blinds` | Slatted or roller shades inside a window | Hide from view; light stripes across a room |
| `awning` | Fabric or metal canopy over a window, door or shopfront | Breaks a fall, shade, colour on a street |
| `window-bars` / `security-grille` | Steel bars or grilles over windows and doors | Blocks entry; prisons, pawnshops, bad neighbourhoods |
| `door` | Panel, glass, steel, sliding, double or revolving door | Locked, barred, kicked in, breached; `world-door-open`, `world-locked-door` |
| `garage-door` | Sectional or roll-up door for vehicles | Slow to open, loud, a big entrance for vehicles or monsters |
| `screen-door` | Light frame of insect mesh in front of a door | Slams in the wind; Southern and rural houses |
| `doorbell` / `intercom` | Button or panel by the entrance, sometimes with a camera | Calls someone to the door; a voice from the speaker |
| `porch` / `stoop` | Covered platform or steps at the entrance | Rocking chairs, packages, a place to wait |
| `fire-escape` | Outside metal stairs and landings down the side of a building | Climb up or escape down; city alleys |

## 3. Heating, cooling and ventilation (HVAC)

Machines that keep a building comfortable. They hum, rattle, drip and leak, and their ducts and vents are a classic
way to sneak through a level.

| Component | What it is | In a game |
|---|---|---|
| `air-conditioner` | Unit that cools air: window unit, wall split unit, or a whole-building system | Rattles in windows, drips on the street, breaks in a heatwave |
| `ac-unit` / `condenser` | The outdoor box with a fan that releases heat from a central or split system | Rows on rooftops and beside houses; cover; loud fan noise |
| `hvac` / `rooftop-unit` | Large heating and cooling machine on a commercial roof | Rooftop cover and climb points; sabotage to change a level's temperature |
| `heat-pump` | Outdoor unit that heats and cools by moving heat | Modern and eco houses |
| `ductwork` / `air-duct` | Metal channels that carry air through ceilings and walls | Crawl through to sneak between rooms; things move inside them |
| `vent` / `air-vent` | Grille where air enters or leaves a room | Unscrew to enter ducts; gas and smoke spread through them |
| `exhaust-fan` | Fan that pulls air out of kitchens, bathrooms and factories | Spinning blades as a hazard or a timing puzzle |
| `furnace` | Burns gas or oil to heat air for the whole building | Basement boss room, pilot light, carbon monoxide danger |
| `boiler` | Heats water for radiators and taps | Pressure gauges, steam leaks, explosions |
| `radiator` | Metal panel or coil that gives off heat from hot water or steam | Clanks and hisses; old buildings |
| `thermostat` | Wall control for heating and cooling | Hack or set to change the climate; a small puzzle |
| `fireplace` / `wood-stove` | Open fire or iron stove that burns wood | Warmth in survival games, light, a hiding place for clues |
| `cooling-tower` | Large tower that cools water for big buildings and plants | Industrial skylines, climbable landmarks |
| `swamp-cooler` | Evaporative cooler used in dry climates | Desert towns and trailers |

Sounds: `sci-fi-hum` for running machines, `world-metal-clang` for ducts; search `air conditioner`, `hvac`, `radiator
clank`, `boiler`.

## 4. Electrical power

How electricity arrives, gets split up and reaches every light and machine. Cutting it is one of the most useful level
mechanics there is: lights out, doors unlocked, alarms off, or the monster wakes up.

| Component | What it is | In a game |
|---|---|---|
| `power-line` / `utility-pole` | Overhead cables on wooden or metal poles that bring power in | Line the streets; downed lines are an electric hazard |
| `transformer` | Box or drum that steps voltage down for buildings, on poles or pads | Humming, sparking, explodes when shot |
| `electric-meter` | Meter on the outside wall that counts power used | Detail on house walls; tampering |
| `circuit-panel` / `breaker-box` / `fuse-box` | Panel of circuit breakers or fuses that feeds every circuit in the building | Flip breakers to cut power room by room; a classic puzzle; `world-switch` |
| `circuit-breaker` / `fuse` | A single switch or fuse that cuts a circuit on overload | Missing fuse to find; tripped breaker to reset |
| `electrical-outlet` / `power-outlet` | Socket in the wall to plug things in | Detail; charge devices; shock hazard |
| `light-switch` | Switch that turns a room's lights on and off | Turn lights off to hide or on to see |
| `conduit` / `cable-tray` | Pipes and trays that carry wiring along walls and ceilings | Industrial walls; follow the cable to the machine |
| `junction-box` | Box where wires join | Repair or sabotage spot |
| `generator` | Engine that makes power when the grid is down | Refuel to restore power; noise attracts enemies |
| `ups` / `battery-bank` | Backup batteries that keep power on for a while | Server rooms and bunkers; countdown until they run out |
| `emergency-light` | Battery light that comes on when power fails | Dim red or white light in a blackout |
| `substation` | Fenced yard of transformers and switches for a district | Blackout the whole map; electric hazard |
| `server-rack` | Racks of computers in a data room | Hacking objectives, blinking lights, cooling noise |

Sounds: `world-switch`, `sci-fi-hum`, `sci-fi-alarm`; search `electric hum`, `power down`, `sparks`.

## 5. Solar and renewable energy

How a building makes its own power and heat. Useful for modern, eco, off-grid, post-apocalyptic and sci-fi settings.

| Component | What it is | In a game |
|---|---|---|
| `solar-panel` | Photovoltaic (PV) panel that turns sunlight into electricity, on roofs, poles or in fields | Clean to restore power; angle toward the sun as a puzzle; shatter when shot |
| `solar-farm` | Rows of panels across open land | Open-world landmarks, cover in rows |
| `inverter` | Box that turns the panels' DC power into AC for the building | Repair point; sparks when damaged |
| `home-battery` / `battery` | Wall battery that stores solar power for night | Survival base power; charge level as a resource |
| `solar-water-heater` / `solar-collector` | Rooftop panels or tubes that heat water with sunlight, often with a tank on top | Hot water in hot climates; rooftop detail in the Mediterranean, Middle East, Asia |
| `solar-thermal` / `solar-heater` | Larger systems that heat air or water for a building with sunlight | Greenhouses, eco houses, research stations |
| `wind-turbine` | Turbine on a mast that makes power from wind, from small roof units to giant towers | Landmarks, climbable towers, blade hazards |
| `windmill` | Older wind-powered mill for grinding grain or pumping water | Farms, the Wild West, fantasy villages |
| `water-wheel` | Wheel turned by a stream to drive machines | Medieval mills, fantasy and steampunk power |
| `geothermal` | Plant or heat pump that uses the ground's heat | Volcanic and sci-fi bases |
| `rainwater-tank` | Tank that collects rain from the roof | Off-grid homes; drinkable water source |

## 6. Plumbing and water

Water in, waste out. Pipes give levels routes, leaks and flooding hazards.

| Component | What it is | In a game |
|---|---|---|
| `water-heater` | Tank or tankless unit that heats water, in basements, garages and closets | Basement detail; can burst |
| `pipe` / `plumbing` | Copper, steel or plastic pipes that carry water, gas and waste | Climb along them; burst for a flood or steam hazard; `world-drip` |
| `valve` / `shutoff-valve` | Wheel or lever that stops a pipe's flow | Turn to drain or flood a room; a puzzle |
| `pressure-gauge` | Dial that shows pressure in a pipe or tank | Watch the needle climb before something bursts |
| `water-meter` | Meter where water enters the building | Outdoor detail |
| `sump-pump` | Pump in a basement pit that keeps it from flooding | Fails in a storm; flooding basement |
| `septic-tank` | Underground tank for waste in rural houses | Gross puzzle locations |
| `water-tower` / `water-tank` | Raised tank that stores water for a building or town | Rooftop and town landmarks, sniper perches |
| `well` / `hand-pump` | Shaft or pump for groundwater | Villages, farms, survival water |
| `fire-hydrant` | Street valve for fire hoses | Open it for a water jet; street dressing |
| `manhole` / `sewer` | Covered access to drains and sewers below the street | Enter the sewer level; monsters below |
| `drain` / `floor-drain` | Grate that takes away water | Small items fall through; things come up |

## 7. Gas and fuel

| Component | What it is | In a game |
|---|---|---|
| `gas-meter` | Meter and regulator where the gas line enters | Turn off to stop a leak |
| `gas-tank` / `propane-tank` | Tank of propane or heating oil beside rural houses | Explodes when shot or set on fire |
| `gas-cylinder` | Portable pressurized cylinder of gas | Barbecues, labs, welding; explosive barrel |
| `fuel-tank` | Tank of diesel for a generator or boiler | Refuel the generator; leaks and fires |
| `oil-tank` | Heating oil tank in a basement or yard | Old houses; smell and leaks |

## 8. Fire and life safety

Systems that warn people and save lives. In games they are alarms, timers and tools.

| Component | What it is | In a game |
|---|---|---|
| `smoke-detector` | Ceiling sensor that beeps at smoke | Set off to cause a distraction or an evacuation |
| `fire-alarm` | Pull station, bell and horn that alert the building | Pull it to clear a level; `sci-fi-alarm` |
| `sprinkler` | Ceiling heads that spray water when they sense heat | Puts out fires; wet floors and electric hazards |
| `fire-extinguisher` | Portable tank of foam, powder or CO2 | Put out fires, blind enemies, throw it |
| `fire-hose` / `hose-reel` | Hose cabinet on a wall | Water jet to push or extinguish |
| `exit-sign` | Lit sign over emergency exits | Guides the player in the dark |
| `fire-door` | Heavy self-closing door that stops fire spreading | Closes behind the player; blocks a route |
| `emergency-stairs` / `stairwell` | Protected stairs used when the lifts can't be | Vertical routes through tall buildings |
| `defibrillator` | Box that restarts a heart, in public buildings | Revive a character |
| `first-aid-kit` | Box of medical supplies on a wall | Health pickup |

## 9. Security and access

| Component | What it is | In a game |
|---|---|---|
| `security-camera` / `cctv` | Camera watching a space | Avoid its view, loop its feed, shoot it out |
| `alarm-system` / `keypad` | Panel that arms sensors and asks for a code | Find the code; a countdown when tripped |
| `motion-sensor` | Sensor that sees movement | Sneak past slowly; lasers in heist games |
| `card-reader` / `keycard` | Reader that opens a door with a card | Find the right card to progress |
| `safe` / `vault` | Locked box or room for valuables | Crack it; heist objective |
| `lock` / `padlock` | Locks on doors, gates and boxes | Pick, shoot or find the key; `items-key` |
| `fence` / `gate` | Wood, chain-link, iron or electric fence and its gate | Bounds a yard believably; climb or cut through |
| `floodlight` / `security-light` | Bright light, often motion-triggered | Exposes the player at night |
| `turnstile` | Rotating barrier that lets one person through | Stations, stadiums, offices |
| `bollard` | Short post that keeps vehicles out | Street cover, vehicle stoppers |

## 10. Communications

| Component | What it is | In a game |
|---|---|---|
| `antenna` / `tv-antenna` | Roof antenna for TV or radio | Rooftop dressing; adjust to get a signal |
| `satellite-dish` | Dish for satellite TV or data | Aim it to send a message; rooftop cover |
| `cell-tower` / `radio-tower` | Tall mast with antennas | Climb for a view or a signal; open-world landmarks |
| `router` / `network-switch` | Network boxes with blinking lights | Hack points; cut the connection |
| `telephone-pole` / `phone-line` | Poles and lines for phone service | Cut the line so no one can call for help |
| `mailbox` / `letterbox` | Box for post outside or in the door | Notes and clues arrive here |
| `pa-speaker` / `loudspeaker` | Speakers for announcements | A voice that guides or taunts the player |

## 11. Structure and circulation

The frame that holds the building up, and the ways people move through it.

| Component | What it is | In a game |
|---|---|---|
| `foundation` | Concrete base or footings the building stands on | Crawl spaces and basements |
| `column` / `pillar` | Vertical support | Cover; destroy to bring a ceiling down |
| `beam` / `girder` | Horizontal steel or timber support | Walk along exposed beams; construction sites |
| `truss` | Triangulated frame that holds up roofs and bridges | Climbable roof spaces, warehouse ceilings |
| `staircase` / `stairs` | Steps between floors: straight, spiral, open or enclosed | Chokepoints and vertical routes |
| `railing` / `handrail` / `balustrade` | Barrier along stairs, balconies and walkways | Stops falls; vault over it |
| `balcony` | Platform outside an upper floor | Jump between balconies; speeches and ambushes |
| `elevator` / `lift` | Car in a shaft that carries people between floors | Climb the shaft; a trap when the power fails |
| `escalator` | Moving stairs | Malls and stations; walk up a stopped one |
| `ramp` / `wheelchair-ramp` | Slope instead of steps | Accessible entrances; vehicle and skate routes |
| `crawl-space` / `attic` / `basement` | Unfinished spaces above and below the living floors | Hiding places, storage, horror |
| `drop-ceiling` | Ceiling of tiles hung below the real one, hiding ducts and cables | Push tiles up to hide or crawl above the room |

## 12. Lighting fixtures

| Component | What it is | In a game |
|---|---|---|
| `ceiling-light` / `pendant-light` | Fixtures hung from or set into the ceiling | Shoot out to darken a room |
| `fluorescent-light` | Long tube lights in offices, schools, hospitals and garages | Flicker and buzz for unease |
| `chandelier` | Branched hanging fixture in grand rooms | Drop it on enemies |
| `wall-light` / `sconce` | Fixture mounted on a wall | Old houses, castles, corridors |
| `street-light` / `lamp-post` | Pole light along streets and paths | Pools of light to move between at night |
| `porch-light` | Light by the front door | Someone is home (or wants you to think so) |
| `neon-sign` | Gas-tube sign on shops and bars | City nights, cyberpunk; buzzes and flickers |

## Components by setting

Which systems to show first for common settings (see the settings guide for their furniture and props).

| Setting | Building components that sell it |
|---|---|
| Suburban house | `siding`, `shutters`, `gutter`, `ac-unit`, `electric-meter`, `circuit-panel` (garage), `water-heater`, `garage-door`, `porch-light`, `mailbox` |
| City apartment block | `fire-escape`, window `air-conditioner`, `rolling-shutter` (shops), `intercom`, `water-tower`, `satellite-dish`, `elevator` |
| Office tower | `drop-ceiling`, `fluorescent-light`, `air-vent`, `rooftop-unit`, `card-reader`, `security-camera`, `sprinkler`, `exit-sign`, `elevator` |
| Factory or warehouse | `metal-roof`, `truss`, `conduit`, `exhaust-fan`, `boiler`, `pipe`, `valve`, `transformer`, `fire-door`, `rolling-shutter` |
| Off-grid cabin or eco house | `solar-panel`, `inverter`, `home-battery`, `solar-water-heater`, `wood-stove`, `rainwater-tank`, `wind-turbine`, `propane-tank` |
| Post-apocalyptic base | `generator`, `fuel-tank`, `solar-panel`, `window-bars`, `fence`, `floodlight`, `radio-tower`, `water-tank` |
| Hospital or lab | `emergency-light`, `fire-door`, `air-vent`, `ups`, `card-reader`, `sprinkler`, `defibrillator` |
| Medieval or fantasy village | `shutters` (wooden), `chimney`, thatch `roof`, `well`, `windmill`, `water-wheel`, `wall-light` (torches) |
| Space station | `air-vent`, `ductwork`, `conduit`, `battery-bank`, `solar-panel` (arrays), `emergency-light`, `pressure-gauge` |

## Ideas for gameplay

- **Power as a system:** the `circuit-panel` feeds circuits; a `generator` or `solar-panel` with a `home-battery` feeds
  the panel. Tripping or restoring one changes lights, doors, alarms and cameras across a level.
- **Climate as a threat:** a broken `air-conditioner` in a heatwave or a dead `furnace` in a blizzard turns comfort into
  a survival timer.
- **Routes through the building:** `ductwork`, `drop-ceiling`, `fire-escape`, `gutter` drainpipes, `scaffolding` and
  `elevator` shafts give stealth and escape paths that feel earned because they are real parts of the building.
- **Storm prep:** close `shutters`, lower `rolling-shutter`s, start the `generator`, check the `sump-pump`.
- **Sabotage and clues:** a tampered `gas-meter`, a missing `fuse`, a `valve` turned the wrong way, a `security-camera`
  facing a wall.
