# Game Design Inspiration & Reference

A reusable, genre-independent idea bank for game developers and AI agents. These are optional design directions, not mandatory requirements. Choose mechanics and aesthetics appropriate to each game.

## 1. Weapons

### Human-scale weapons (real-world categories)
- Pistols, revolvers, machine pistols
- Assault rifles, battle rifles, carbines, submachine guns
- Sniper rifles, designated marksman rifles, hunting rifles
- Shotguns, light and heavy machine guns
- Rocket launchers, grenade launchers, recoilless rifles
- Grenades: fragmentation, smoke, flash, incendiary
- Flamethrowers, bows, crossbows, slings
- Melee: knives, swords, axes, spears, clubs, hammers, shields

### Mounted and vehicle weapons
- Tank cannons, autocannons, rotary cannons, mounted machine guns
- Artillery, mortars, naval guns, missile batteries, torpedoes
- Mounted flamethrowers, anti-aircraft guns, defensive turrets
- Railguns and coilguns (experimental or speculative depending on scale)
- Spacecraft-inspired giant cannons, orbital weapons and automated defense systems

### Science fiction and supernatural weapons
- Laser rifles, beam cannons, plasma guns, pulse blasters
- Particle beams, ion cannons, electromagnetic weapons
- Gravity guns, tractor beams, repulsors, singularity generators
- Sonic weapons, freeze rays, arc lightning, energy blades
- Disintegration rays, teleportation weapons, time-distortion devices
- Nanobot swarms, holographic decoys, hard-light constructs
- Magical staffs, enchanted blades, elemental spells, psychic attacks, summoned creatures
- Organic weapons, living ammunition, symbiotic weapons

### Weapon design dimensions
Consider range, accuracy, projectile speed, fire rate, recoil animation, spread, damage, cooldown, heat, energy consumption, reload time, sound, visual feedback, rarity and counterplay. Distinguish weapons through gameplay roles rather than damage alone.

## 2. Ammunition, inventory and pickups

- Model weapons, magazines and loose ammunition as distinct inventory entities when realism is desirable.
- A magazine holds ammunition; ammunition is consumed, while the magazine remains a reusable item. An empty magazine is not automatically destroyed or discarded.
- Allow players to replenish magazines from compatible ammunition in inventory through an abstract loading action.
- Track partially filled magazines separately if the game benefits from that complexity.
- Offer simpler pooled ammunition for arcade modes.
- Allow players to pick up, swap, drop, store or inspect weapons found in the world or dropped by defeated enemies.
- Decide whether pickups preserve their ammunition, condition and attachments. Make inventory capacity, compatibility and pickup prompts clear.
- Consider quick slots, equipment weight, weapon rarity, upgrades and shared ammunition pools.

## 3. Map layouts

| Type | Description |
|---|---|
| Arena | Bounded combat space with multiple routes and encounters. |
| Linear | Directed progression through a sequence of spaces; common in campaigns. |
| Branching | Multiple paths, optional areas and alternate routes. |
| Open world | Large freely explorable environment with distributed objectives. |
| Semi-open world | Large individual regions connected by transitions. |
| Hub-and-spoke | Central location connecting missions or regions. |
| Corridor | Narrow, directed spaces emphasizing controlled pacing. |
| Labyrinth | Interconnected passages, navigation puzzles and secrets. |
| Metroidvania | Interconnected areas unlocked by new abilities or equipment. |
| Dungeon crawl | Rooms and corridors organized around exploration and encounters. |
| Procedural | Layout generated from rules, potentially changing each session. |
| Modular | Handcrafted sections assembled into different configurations. |
| Vertical | Multiple elevations, platforms and traversal routes. |
| Symmetrical | Mirrored or equivalent layouts for competitive balance. |
| Asymmetrical | Unequal layouts or starting conditions with distinct roles. |
| Battle royale | Large shared map with a progressively constrained playable area. |
| Sandbox | Environment emphasizing experimentation and emergent interactions. |
| Endless | Continuously generated or repeating traversal space. |

Map design considerations: landmarks, sightlines, traversal time, elevation, cover, spawn fairness, chokepoints, alternate paths, secrets, environmental storytelling, navigation clarity and objective placement.

## 4. Visual and creative styles

- Photorealistic 3D: materials, lighting and proportions approximate reality.
- Stylized realism: believable forms with deliberately exaggerated colors, shapes or lighting.
- Stylized 3D: deliberately non-realistic artistic treatment; may be cartoonish, painterly or geometric.
- Cartoon 3D: exaggerated proportions, expressive animation and simplified shapes.
- Low-poly / polygonal: visible geometric facets and simplified meshes.
- Voxel: block-based three-dimensional forms.
- Cel-shaded / comic-book: flat tonal regions, graphic outlines and illustrated shading.
- Painterly / hand-painted: brushwork, illustrated textures and expressive color.
- Pixel art: intentionally low-resolution raster artwork.
- Hand-drawn 2D, vector 2D, minimalist geometric, silhouette-based and paper-cutout styles.
- 2.5D: 2D gameplay or presentation combined with three-dimensional elements.
- Retro 3D: intentionally evokes early console or PC graphics.
- Claymation, stop-motion, miniature and diorama aesthetics.
- Surreal, abstract, psychedelic, monochrome, neon, cyberpunk, steampunk and dark fantasy art directions.

Visual style is independent of camera perspective: first-person, third-person, side-scrolling, top-down, isometric, fixed camera or free camera. Establish a coherent palette, lighting, material language, UI and effects style.

## 5. Physics and environmental interaction

- Gravity: normal, reduced, increased, zero, directional or variable by zone.
- Momentum, inertia, acceleration, friction, traction, drag and terminal velocity.
- Collisions: believable contact, bouncing, sliding and object mass differences.
- Explosions: game-defined radial damage, knockback, debris, particles, sound, camera shake and optional environmental destruction. Scale reactions for readability and balance.
- Characters: hit reactions, stagger, knockback, ragdolls and recovery animations.
- Projectiles: instant-hit or simulated travel, optional gravity, bouncing and fictional energy behavior.
- Destructible environments, breakable props, movable objects, structural collapse and chain reactions.
- Water, buoyancy, currents, wind, weather, ice, fire and environmental hazards.
- Decide where to prioritize physical plausibility versus responsiveness and fun. Use stable simulation and collision handling.

## 6. Movement and animation

- Walking, running, sprinting, crouching, crawling, jumping, climbing, vaulting, sliding, swimming and flying.
- Match locomotion animation speed and stride length to actual ground-relative movement speed. Avoid visible foot sliding.
- Keep planted feet stable using foot locking or inverse kinematics where appropriate; adapt feet to slopes, stairs and uneven terrain.
- Blend idle, walk, run, turns and transitions smoothly. Coordinate upper-body aiming with lower-body locomotion.
- Consider acceleration, deceleration, turn speed, air control, stamina and landing recovery.
- Choose root motion or code-driven locomotion based on gameplay needs; synchronize animation and movement in either case.
- Optional accessibility and comfort settings: camera shake, motion blur, field of view and input sensitivity.

## 7. General game mechanics

- Combat: health, shields, armor, status effects, dodging, blocking, parrying, cooldowns and abilities.
- Progression: experience, skill trees, unlocks, equipment upgrades, crafting and character customization.
- Exploration: secrets, collectibles, puzzles, traversal abilities and environmental storytelling.
- Resources: ammunition, energy, stamina, currency, materials and consumables.
- AI: patrols, awareness, searching, fleeing, cooperation, varied enemy archetypes and difficulty scaling.
- Objectives: survival, exploration, capture, defense, escort, racing, extraction and puzzle solving.
- Modes: campaign, cooperative, competitive, sandbox, wave survival, roguelike and challenge modes.
- Feedback: clear audio and visual cues, responsive controls, readable UI and meaningful rewards.
- Systems: checkpoints, saves, respawns, matchmaking, tutorials and accessibility.

## 8. Guidance for AI development agents

Treat this document as an inspiration library. Do not implement every feature by default. Select a coherent subset for the game's genre, scope, target hardware and intended experience. Prototype the core gameplay loop first. Test movement and animation synchronization, collision stability, inventory state transitions and map navigation. Document intentional deviations from realism and avoid unnecessary complexity.

## 9. Elemental damage and attack types

Elemental attacks can apply to weapons, spells, creatures, abilities, traps and environmental hazards. These are optional fictional gameplay systems.

| Element or damage type | Possible gameplay effects |
| --- | --- |
| Fire / heat | Burning, damage over time, ignition. |
| Ice / frost | Slowing, freezing, brittle targets. |
| Water | Soaking, currents, extinguishing fire. |
| Electricity / lightning | Shock, stun, chain attacks. |
| Earth / stone | Barriers, tremors, knockback. |
| Air / wind | Push, pull, lift, deflection. |
| Poison / venom | Damage over time, weakened abilities. |
| Acid / corrosion | Gradual armor or shield degradation. |
| Light / holy | Blinding, purification, healing allies. |
| Darkness / shadow | Blindness, concealment, curses. |
| Arcane / magic | Magical disruption, unpredictable effects. |
| Psychic / mental | Confusion, fear, illusions. |
| Gravity | Attraction, repulsion, altered movement. |
| Plasma / energy | Fictional energy damage, shield disruption. |
| Radiation | Fictional contamination and persistent hazards. |
| Sonic / vibration | Stagger, disorientation, resonance. |
| Nature / plant | Entanglement, growth, regeneration. |
| Time | Slow, haste, temporary stasis. |
| Void / cosmic | Teleportation, distortion, energy drain. |
| Physical | Impact, slashing, piercing, crushing. |

### Attack delivery patterns

- Single-target, melee, projectile, beam, cone, area-of-effect, aura, wave, chain, orbiting, homing, trap and persistent field.
- Instant damage, damage over time, charged attacks, delayed effects and continuous attacks.

### Elemental interactions and balance

- Optional strengths, weaknesses, resistances, immunities and vulnerabilities.
- Example fictional combos: water plus electricity creates chain shock; water plus frost creates ice; fire plus ice creates steam; wind spreads fire; earth plus water creates slowing mud.
- Consider elemental buildup, status duration, stacking, cooldowns, cleansing and diminishing returns.
- Give each element a distinct visual, sound and gameplay identity. Use icons and shapes as well as color for accessibility.
- Elements may be combined, switched, infused into equipment or tied to environmental conditions. Choose interactions that suit the game rather than implementing every combination.

## 10. Health, armor, shields and persistent status effects

### Health points (HP)

- Health represents a character's remaining vitality. At zero HP, a character may die, become incapacitated or enter a revive state.
- Consider maximum health, healing, regeneration, temporary bonus health and health pickups.
- Distinguish actual health from effective health provided by protective equipment.

### Armor

- Damage reduction: armor absorbs a percentage or fixed amount of incoming damage before it reaches HP.
- Armor points: a separate protective pool that can be depleted, repaired or replaced.
- Equipment-based armor: helmets, chest plates and other pieces may provide different protection, durability and movement trade-offs.
- Optional resistances by damage type, armor penetration as an abstract game stat, and temporary armor buffs.

### Shields and shielding

- Energy shields: a separate pool that absorbs damage before health, optionally regenerating after a period without damage.
- Physical shields: directional protection, blocking, durability and stamina costs.
- Magical shields, temporary barriers, overshields, deployable cover and protective team bubbles.
- Optional shield-specific weaknesses, recharge delays and shield-breaking effects.
- Example damage order: shield absorbs damage first, armor reduces remaining damage, and HP receives the remainder. This is one possible model, not a requirement.

### Modified attacks and persistent status effects

Separate immediate damage from ongoing resource drains and other status modifiers. Not every status needs to cause damage.

| Status | Possible gameplay behavior |
| --- | --- |
| Bleeding | Gradual HP loss until expiration or treatment. |
| Poisoned | HP drain over time, optionally reduced healing. |
| Burning / on fire | Repeated heat damage; may be extinguished. |
| Chilled / frozen | Slower movement or temporary immobilization; optional frost damage. |
| Corroded | Gradual armor degradation. |
| Electrified | Periodic shock, interruptions or shield drain. |
| Drained | Loss of stamina, mana, energy or another resource. |
| Cursed | Reduced attributes, healing or damage resistance. |
| Weakened | Reduced attack power. |
| Vulnerable | Increased incoming damage. |
| Stunned / staggered | Temporary interruption or loss of control. |
| Rooted / slowed | Restricted movement without necessarily losing HP. |
| Blinded / silenced | Restricted perception or ability use. |
| Life steal | Attacker restores health from damage dealt. |
| Regeneration | Positive status restoring health over time. |

### Status effect design

- Define affected resource, intensity, duration, tick interval, application chance or buildup threshold, and expiration behavior.
- Choose whether repeated applications stack, refresh duration, replace weaker effects or have no additional effect.
- Decide whether shields and armor prevent status application or merely reduce direct damage; allow explicit exceptions when appropriate.
- Consider cleansing, antidotes, healing, resistance, immunity and diminishing returns for repeated crowd control.
- Communicate active effects through icons, timers, character animations, sound and readable resource bars.
- Balance ongoing drains and movement restrictions so players have meaningful counterplay. These are optional inspiration systems, not mandatory requirements.

### Armor calculation models

Let D be incoming damage, A armor rating or remaining armor points, and H current HP. Clamp resource losses to available points and damage to nonnegative values. These are alternative game balance models, not mandatory requirements.

| Model | Calculation | Example: 40 incoming damage |
| --- | --- | --- |
| Flat reduction | HP damage = max(0, D - A); armor rating stays constant. | A=15: 25 HP lost. |
| Percentage reduction | HP damage = D × (1 - resistance); armor rating stays constant. | 50% resistance: 20 HP lost. |
| Depletable armor pool | Absorbed = min(A, D); subtract absorbed from armor; HP damage = D - absorbed. | A=30: 30 armor lost, 10 HP lost. |
| Split absorption | Absorbed = min(A, D × absorption fraction); subtract absorbed from armor; HP damage = D - absorbed. | A=30, fraction=75%: 30 armor lost, 10 HP lost. |
| Diminishing returns | Resistance = A / (A + K); HP damage = D × (1 - resistance), with positive balance constant K. | A=50, K=100: approximately 26.7 HP lost. |

- Armor durability may be independent of armor rating. For example, reduce damage by 50% while durability is positive, and deduct durability according to a configurable wear rate. Broken armor loses protection; repairs restore it.
- For a combined system, resolve shield absorption first, then armor mitigation, then HP loss. Example: 100 incoming damage, 40 shield points, 50% armor resistance results in 40 shield points lost and 30 HP lost.
- A depletable split-absorption model is useful for shooters where armor should visibly wear down while the player still takes some health damage. With 100 armor, 100 HP and 75% absorption, a 40-damage hit leaves 70 armor and 90 HP.
- Define overflow, rounding, minimum damage, damage-type resistances, repair, shield recharge and status-effect bypass rules explicitly. For example, poison may bypass armor, electricity may drain shields, and acid may reduce durability.

## 11. Weather and environmental conditions

Weather can be decoration, a hazard, a tactical layer or the core of a level. These are optional systems: choose the conditions that suit the game's setting, camera and pace, and make each one change how the player moves, sees, hears or fights rather than only how the scene looks.

### Precipitation

| Condition | Possible gameplay effects |
| --- | --- |
| Rain (drizzle to downpour) | Wet, slippery surfaces; puddles and rising water; muffled footsteps; reduced visibility at range; extinguishes small fires; conducts electricity; soaked characters. |
| Thunderstorm | Lightning strikes on tall or metal objects, brief flash reveals, thunder that masks gunfire, power outages, starting fires. |
| Snow (flurries to blizzard) | Slower movement in deep snow, visible footprints and tracks, accumulation that buries items or paths, whiteout visibility, cold exposure, snowballs and snow cover for stealth. |
| Hail | Impact damage or stagger in the open, noise that hides footsteps, dented vehicles and broken glass, forcing players under cover. |
| Sleet and freezing rain | Ice glaze on surfaces, roads and stairs; ice-coated weapons or mechanisms that jam; falling icicles. |
| Fog, mist and haze | Short sight lines, enemies that appear late, sound becoming the main cue, ambushes, lights that bloom and give positions away. |

### Wind

Wind is one of the most expressive conditions because it can act on almost everything in the world.

- **Direction and strength:** steady breeze, gusts, crosswinds, updrafts and downdrafts, vortices, wind that changes with altitude, terrain or time.
- **Movement:** pushes characters and vehicles, slows walking into it, speeds running with it, extends jumps and glides, lifts gliders, kites, parachutes and sails, knocks players off ledges in strong gusts.
- **Projectiles:** drifts bullets, arrows, grenades and thrown objects; long-range shots need wind reading; smoke, gas and spores blow downwind.
- **Fire and elements:** spreads fire along the wind, carries embers to new areas, fans or snuffs flames, carries poison clouds, sand and snow.
- **Sound and scent:** carries sound downwind and muffles it upwind; creatures may smell the player from downwind.
- **Visual readability:** show wind through grass, trees, flags, cloth, hair, particles, debris, water ripples and wind socks, so players can read direction and strength without a UI meter.
- **Extremes:** gales, dust devils, tornadoes and hurricanes that pull in loose objects, tear off roofs, toss vehicles and reshape a level.
- **Interaction:** let players use wind as well as fight it: fans, wind spells, vents, sails, turbines and windmills as puzzles, traversal and power sources.

### Temperature and exposure

- Heat waves, desert sun, cold snaps and arctic nights.
- Body temperature as a survival resource: shelter, fires, clothing layers, warm food and drinks, wet clothing that loses warmth faster.
- Effects: stamina drain, slower aim from shivering, heat shimmer that blurs distant targets, frostbite or heatstroke as status effects.
- Freezing and thawing: lakes and rivers that freeze into new paths or crack under weight, melting snow that floods lowlands.

### Ground, water and terrain conditions

- Mud, puddles, flooding, rising rivers, flash floods, tides and currents.
- Ice, black ice, slush, deep snow, quicksand and loose sand.
- Avalanches, rockslides, landslides and sinkholes triggered by weather, explosions or noise.
- Surfaces that change over time and leave persistent traces (wet stone, snow tracks, frozen puddles).

### Atmospheric and natural hazards

- Sandstorms and dust storms: visibility loss, abrasion damage, buried paths and objects.
- Volcanic ash and eruptions, lava flows, toxic gas vents.
- Wildfire and smoke: spreading fire fronts, smoke that blocks vision and breathing.
- Earthquakes and tremors: shaking aim, collapsing structures, opening fissures.
- Lightning storms, aurora, eclipses and solar flares that affect electronics or magic.
- Pollution, acid rain and radiation zones as fictional, persistent hazards.

### Meteor showers and sky events

- **Meteor showers:** from a calm night sky full of shooting stars (pure atmosphere, or a moment to stop and look) to deadly bombardments.
- **Impacts:** marked strike zones with shadows, glowing targets or a rising whistle before impact; craters that reshape terrain; fires, shockwaves, knockback and camera shake; debris that blocks or opens paths.
- **Rewards:** fallen meteorites as rare loot, crafting materials, power sources or magic crystals, so players race toward danger instead of only away from it.
- **Escalation:** a forecast or omen, a few streaks, then a full storm; a single huge meteor as a countdown or boss-level event.
- **Variants:** fire, ice or crystal meteors tied to the elements in section 9; alien meteors that carry spores, creatures or radiation; meteors players can call down as an ultimate ability.
- **Other sky events:** comets, eclipses that bring night or empower dark creatures, blood or double moons, aurora that guides or charges magic, falling satellites and space debris.
- **Readability and fairness:** telegraph every impact with time to react, keep strike zones visible in any weather, and scale frequency to the game's pace.

### Light and time of day

- Day and night cycles: darkness for stealth, flashlights and torches that reveal the carrier, creatures that only come out at night.
- Low sun glare, long shadows at dawn and dusk, moonlight and starlight, overcast flat light.
- Seasons that change the map: leaves, snow cover, frozen water, flooding and different wildlife.

### Fictional and science fiction conditions

- Magic storms, mana surges, cursed fog, blood moons.
- Electromagnetic storms that disable radar, HUDs, drones or vehicles.
- Low-gravity storms, solar wind, radiation belts and micrometeorite showers in space.
- Alien weather: acid rain, crystal hail, spore clouds, methane lakes and storms that shift gravity.

### Weather design considerations

- **Systemic interactions:** connect weather to the elemental system in section 9. Rain soaks targets for electric damage, frost freezes wet ground, wind spreads fire and gas, heat dries mud.
- **Pacing:** weather can be static per level, scripted for story moments, cycle on a timer, or follow a simple simulation with forecasts and warning signs (darkening clouds, rising wind, thunder in the distance).
- **Fairness:** in competitive modes, apply conditions equally or make them readable and predictable. Avoid weather that removes player agency for long stretches.
- **Readability:** signal each condition through visuals, audio and controller feedback, and keep the UI and important targets readable in heavy rain, fog, snow and darkness.
- **Audio:** layered rain on different surfaces, wind that rises and falls, distant thunder, muffled sound in snow and fog.
- **Animation:** characters lean into wind, shield their eyes, shiver, slip on ice and wade through snow and water.
- **Performance:** scale particle counts, volumetric fog and simulation detail to the target hardware. Prefer cheap tricks (screen-space rain, scrolling cloud shadows, wind shaders on foliage) before full simulation.
- **Accessibility:** offer options to reduce flashing (lightning), screen effects and camera shake, and do not rely on color alone to show hazards.
