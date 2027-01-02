# Realism techniques

Applies to games whose recorded art style is realistic, 3D or 2D. Other styles use only what fits their look. In a 2D game, skip what needs a 3D scene.

**A plain surface never ships, and nothing looks pasted onto the scene.** A flat white plane looks like a sheet of paper. Add noise and it becomes snow.

## The expected level

**This is the level every realistic game is expected to reach, on every platform, in a browser too.** It is the standard for finished work, not an extra for later.

Picture a walk through a jungle, in first person:

- **Close up, things hold.** A leaf an arm's length away has veins, holes, a curved edge and a stem. The ground is soil, roots and single fallen leaves.
- **Light makes the scene.** Sun breaks through the treetops in patches, leaves glow when lit from behind, beams show in the mist, and deep shade still holds bounced light.
- **It is full, and no two parts look alike.** Many kinds of plants in several heights, grown where they would really grow, from the ground to the treetops.
- **Depth goes all the way back.** Layer after layer fades into haze, and something real always stands behind the last one.
- **Water belongs there.** It shows its bed in the shallows, darkens with depth, ripples, and mirrors what is above it.
- **The world answers.** Plants press aside, leaves stir underfoot, and everything that grows moves a little in the wind.
- **It stays steady.** Shadows, leaves and distant things don't shimmer, pop or change when the player turns their head.

A street, a room or a racetrack reaches the same level with its own details: close-up surfaces, light, fullness, depth and response.

- **Reach it in one small place first,** then build the rest of the game to match.
- **If the person names a game or picture as their standard,** record it in the game's docs and compare with it side by side. New work that looks worse isn't finished.
- **Frame rate still counts.** Get there by drawing only what can be seen and simplifying what is far away (see [Frame rate](game-frame-rate.md)), not by settling for a plainer look.

## No visible polygons, ever

**In a realistic game, the player never sees a polygonal shape in the game world. There are no exceptions:** not in an explosion, not for a single frame, not in the distance and not at the lowest quality level.

A polygonal shape is anything that shows the mesh it is made of: flat facets on something that should be curved or rough, corners along a round outline, or a plain triangle, cube, low poly ball or flat card standing in for a real thing. Things that really have flat sides, such as a wall, a crate or a cut gem, look like the real one, with worn or rounded edges and real material.

| Where it slips in | What to do instead |
|---|---|
| Explosions, fire and smoke | Soft, lit volumes, simulated or recorded flames and smoke, or soft particles with detailed textures. Never balls, cubes, shards or shells of flat color |
| Debris, rubble, chips and broken parts | Irregular pieces with rough broken faces, in the material they came from. Never triangles, cubes or plain wedges |
| Sparks, blood, splashes, dust, snow, leaves | Soft or properly shaped particles with no visible card edges |
| Shockwaves, beams, muzzle flashes, trails | Smooth curves and soft edges, with no segments or straight-sided rings |
| Water, terrain, snow, cloth, hair | Enough detail that waves, hills, folds and strands curve smoothly |
| Shadows and reflections | Drawn from a model smooth enough that their outline shows no corners |
| Simpler versions for distance or frame rate | Used only where their corners can't be seen. If they can, use a more detailed version or switch farther away |
| Placeholders, loading and spawning | Nothing blocky is shown while the real model loads. Load it first, or keep it out of view |

- **Smooth shading isn't enough.** It hides facets on the surface, but the outline still shows corners. Add geometry until both are smooth from as close as the camera can get, including zoom, scopes and cutscenes.
- **If an effect or object can't be made without visible polygons, leave it out** until it can.

## The techniques

The guide `realism-techniques.md` (Realism techniques in detail) is required too. It says how to do each one, what goes wrong and how to check it. **Read a technique's section there before working on it;** the numbers match. If the game has no copy of the guide, read it at `https://raw.githubusercontent.com/kriogenx0/game-rules/main/guides/realism-techniques.md`.

| Technique | What must be true |
|---|---|
| 1. High poly geometry | Meshes are smooth in outline, built from real parts with real thickness, slightly rounded at the edges and joined to the ground. Simpler with distance, and the switch never shows. |
| 2. Procedural generation and modeling | Worlds are built in nature's order: land, erosion, water, climate, plants, then people. Objects built from rules follow real measurements. No two look the same, none is broken, and people still place what matters. |
| 3. PBR materials | Every surface uses the same full set of maps with real values, and looks right in any light. |
| 4. Noise | No surface is one flat color. Noise at three sizes or more varies height, normals, roughness and color together: white paper becomes snow. No visible repeat. |
| 5. Normal maps and parallax occlusion mapping | Small detail catches the light the right way: tire tracks look pressed in. Brick, cobbles, bark and mud seen from nearby use parallax occlusion mapping, so gaps shift as the player moves. Anything deeper is modeled. |
| 6. Roughness maps | Every material shines as it should: ice does, rubber doesn't. Never one value all over. |
| 7. Subsurface scattering and leaf translucency | Skin, snow and wax let light in and glow softly. Every leaf and blade of grass glows against the sun, with darker veins, at every quality level. |
| 8. HDRI sky | One sky is the background, the soft light and the reflections, with a matching sun. |
| 9. Bounced light (global illumination) | Lit surfaces light what is near them, with a hint of their color, indoors and out, moving characters included. Shade is never black or flat gray, and light never leaks through walls. |
| 10. Ambient occlusion | Soft shade where things meet and under trees, baked in so it never disappears. |
| 11. Soft shadows and cascaded shadow maps | Shadows are crisp where things touch and softer farther away. Outdoors, cascades keep them sharp near the player, with no visible line, crawling edge or sudden end. |
| 12. Dynamic reflections | Every shiny surface reflects its real surroundings. Moving things, lights, time and weather show in it, and nothing cuts off at the screen edge. |
| 13. Volumetric lighting and god rays | Sunlight, lamps, headlights and fires all show in mist, dust and smoke, in their own color, and objects cut the beams. Shafts line up with real gaps and with the light they cast, and clear air has none. |
| 14. FFT water | Seas and large lakes have waves of every size that fit the wind, with foam, light through the crests and no repeat. Boats float on the waves the player sees, and ripples and wakes show on top. |
| 15. Ray-traced water | An extra for fast hardware. The water looks right without it. |
| 16. Fluid and ripple simulation | Whatever touches water makes ripples that spread, bounce, bend the reflection and fade. Liquids pour, splash, run downhill and wet what they touch, each with its own thickness, and never look like blobs. Simulate them only where the player touches or watches them closely. |
| 17. Ray-marched clouds | Clouds have real depth, fit the weather, glow at the edges near the sun, drift with the wind and shade the land. Where the sky never changes and the player stays on the ground, the sky picture can hold them. |
| 18. Smoke | Smoke has thickness, a bright and a dark side and a color from its source. It rolls, thins, follows the wind and fills rooms. Never flat cards or a visible loop. |
| 19. Particles | Every particle has a cause and matches its material. It is lit by the scene, hits things, leaves marks and has soft edges. |
| 20. Motion blur | Short, per object, never on what the player aims at, and can be turned off. |
| 21. Camera aperture blur | Full for aiming, cutscenes and photo mode, slight or off in normal play. Lights blur into round discs, edges stay clean, and it can be turned off. |
| 22. Color grade | Last, small, and one look for the whole game. |

Get them right in this order. Later ones can't hide what earlier ones lack.

**Not every game needs all of them.** Shapes, materials, noise, light and reflections (1 and 3 to 12) are for every realistic game. Use the rest where the game has something for them to do: no ocean without a sea, no simulated fluid nobody touches. The most expensive are live global illumination, FFT water, ray-traced water, fluid simulation and ray-marched clouds. Add those one at a time, measure each, and have a cheaper version ready.

## Keep it fast

- All of this still holds the frame rate in [Frame rate](game-frame-rate.md), which sets what is cut first: motion blur and aperture blur, then volumetric lighting and real-time ambient occlusion, then ray tracing, then how often particles, fluids, clouds, the ocean and reflections are updated.
- **Never cut:** noise, normal and roughness maps, baked light and shade, leaf translucency, the sky, the sun's shadow and the color grade.
- Never run several heavy effects at full quality at once. Give each a time budget.

## Check before calling it done

- The checks in the guide pass for every technique the game uses.
- Explosions, impacts and breaking objects show no polygonal shape when stepped through frame by frame, at the lowest quality level too.
- With motion blur, aperture blur, volumetric lighting and the color grade off, the scene still looks real.
- It looks right up close, at normal play distance and from far above, next to a photo of the real thing.
- The heaviest scene still looks real on the slowest device, at the full frame rate.
- It holds up against [The expected level](#the-expected-level), point by point, and against any game or picture the person named as their standard.
