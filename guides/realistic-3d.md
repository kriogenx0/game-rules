# Realistic 3D in Detail

Strict, checkable rules for 3D games. Unlike the other guides, this one is a set of
**requirements**, not ideas: when a game is 3D, the rules here apply, and a build that breaks one isn't
done. It spells out the Realistic 3D rule (`game-realistic-3d.md`) as numbers and checks an agent can verify, for any engine (three.js, Unreal, RealityKit, SceneKit, Godot).

The goal: a screenshot from the game should read as a photograph of a real place. Nearly everything is textured, every
material looks like what it is, everything is at real-world size, and light comes from real sources.

## Contents

1. [When this applies](#1-when-this-applies)
2. [Never ship these](#2-never-ship-these)
3. [Materials and textures](#3-materials-and-textures)
4. [Material reference](#4-material-reference)
5. [Breaking up tiling and uniformity](#5-breaking-up-tiling-and-uniformity)
6. [Scale and real-world sizes](#6-scale-and-real-world-sizes)
7. [Geometry and models](#7-geometry-and-models)
8. [Lighting, shadows and sky](#8-lighting-shadows-and-sky), including [ray tracing](#ray-tracing)
9. [Rendering and post-processing](#9-rendering-and-post-processing)
10. [Environment, vegetation and water](#10-environment-vegetation-and-water)
11. [Effects and destruction](#11-effects-and-destruction)
12. [Performance without losing realism](#12-performance-without-losing-realism)
13. [Where assets come from](#13-where-assets-come-from)
14. [Checks before shipping](#14-checks-before-shipping)

## 1. When this applies

- **Realistic 3D games:** every rule.
- **Stylized 3D games** (painterly, toon-shaded, exaggerated shapes): the rules on texturing, scale, lighting, shadows,
  environment and checks still apply. Shapes, colors and textures may be exaggerated on purpose, but surfaces are still
  textured and lit, never flat colored boxes. Write the style down in the game's design docs so the choice is deliberate.
- **2D games** skip this guide. No 3D game is low poly (see the Games rule, `games.md`).

A game says which it is in its own docs (for example a design doc). If it doesn't say, ask, and treat it as realistic until answered.

## 2. Never ship these

Each of these is a failure on its own. Search for them before calling any visual work done.

| Never | Instead |
|---|---|
| A mesh with a plain color and no texture maps (the "gray box" or "red box") | A PBR material with at least base color, normal and roughness maps (see [3](#3-materials-and-textures)) |
| A raw primitive (box, cylinder, sphere, plane) as a finished object | A modeled object with bevels, parts and real proportions; primitives only as blockout that is replaced |
| Anything blocky: walls meeting walls at 90 degrees outside a building (cliffs, caves, canyons, tunnels, rock faces, riverbanks), stair-stepped terrain, box-shaped rocks, hedges or bushes | Irregular, organic shapes with varied angles; square wall-to-wall corners only on buildings and other built structures (see [7](#7-geometry-and-models)) |
| In a realistic game, any visible polygonal shape: facets, corners on a round outline, or triangles, cubes and low poly balls in explosions, smoke, debris or any other effect | Smooth outlines, soft lit effects and irregular debris (see [11](#11-effects-and-destruction) and the Realism techniques rule, `game-realism-techniques.md`) |
| Unlit or legacy shading for world objects (`MeshBasicMaterial`, `MeshLambertMaterial`, `MeshPhongMaterial`, unlit shaders) | Physically based materials (`MeshStandardMaterial` or `MeshPhysicalMaterial`, Unreal's default lit) |
| Light mostly from an ambient or hemisphere light, so everything is evenly lit | A sun or real light sources plus image-based lighting from an environment map (see [8](#8-lighting-shadows-and-sky)) |
| Objects with no shadows, or floating objects with no contact shadow | Shadows from the sun on every object that should cast them, plus ambient occlusion |
| A texture whose repeat is visible at a glance (the same stain every 2 m) | Variation at several scales (see [5](#5-breaking-up-tiling-and-uniformity)) |
| Pure black (`#000`) or pure white (`#fff`) base colors | Base colors within real albedo ranges (see [3](#3-materials-and-textures)) |
| Objects at the wrong size (a door 3 m tall, a brick as big as a cinder block) | Real-world sizes, 1 unit = 1 metre (see [6](#6-scale-and-real-world-sizes)) |
| A visible void: the edge of the map, an empty background, a missing sky | Terrain, buildings or water to the horizon, under a real sky |
| Windows drawn flat on a wall | Recessed windows with frames, sills and glass that reflects |
| Emojis, text labels or debug shapes standing in for models | Real models or nothing |
| A quality setting that swaps textures for flat colors | Lower-resolution textures, never no textures (see [12](#12-performance-without-losing-realism)) |

**Exceptions** (the only meshes that may be untextured): glass and clear plastic (they still reflect the environment),
emissive light sources (bulbs, screens, muzzle flashes), particles, UI and HUD, and the unseen collision meshes of visible objects (never an invisible wall). List any
other exception in the game's docs with the reason. In a realistic game, effects and light sources still never show a polygonal shape.

## 3. Materials and textures

**Every visible surface is a physically based material** (metallic-roughness workflow) with these maps:

| Map | Required | Notes |
|---|---|---|
| Base color (albedo) | Always | sRGB. No baked shadows or highlights. |
| Normal | Always | Linear (non-color). OpenGL (Y+) for three.js and Godot, DirectX (Y-) for Unreal; flip the green channel to match. |
| Roughness | Always | Linear. Never one value across a whole object. Ice shines, rubber doesn't (see [Realism techniques in detail](realism-techniques.md)). |
| Ambient occlusion | Almost always | Linear. Use the model's own baked AO, or the texture's AO for tiled surfaces. |
| Metalness | Metal parts | Linear. Metals are 1, everything else 0; only rust, dirt and paint edges fall between. |
| Height / displacement | Close-up rough surfaces | Brick, cobblestones, rock, bark: parallax or real displacement where the engine allows. |
| Emissive | Light sources | Lit windows, lamps, screens, indicators. |

Packed textures are fine (for example AO, roughness and metalness in the R, G, B of one image, as glTF expects).

**Color values.** Base color stays inside physically plausible albedo:

- Non-metals: sRGB about 30 to 240 (charcoal and fresh asphalt near 30 to 50, fresh snow and white paint near 220 to 240).
- Metals: sRGB about 180 to 255 with metalness 1 (steel, aluminium, chrome); the tint is in the base color (gold, copper).
- Nothing at 0 or 255.

**Texture resolution (texel density).** Measured in texture pixels per metre of surface:

| What | Minimum | Typical |
|---|---|---|
| Surfaces the player sees within 2 m (first person, cockpits, the player's own vehicle) | 1024 px/m | 2048 px/m |
| Buildings, ground and vehicles seen from 5 to 50 m (third person, streets) | 512 px/m | 1024 px/m |
| Distant terrain and buildings (more than 100 m) | 128 px/m | 256 px/m, plus a detail texture up close |

Texel density is consistent across neighboring objects: one blurry wall next to a sharp one breaks the illusion.

**Texture scale matches reality.** A brick texture tiles at the size of real bricks, a plank at real plank widths. Check
it against the reference sizes in [4](#4-material-reference) and [6](#6-scale-and-real-world-sizes): place a 1 m cube or
a 1.8 m figure next to the surface in a test scene and compare.

**Mipmaps and filtering.** Every texture has mipmaps and anisotropic filtering at 8x or more (three.js:
`texture.anisotropy = renderer.capabilities.getMaxAnisotropy()`), so ground and walls at grazing angles stay sharp.

## 4. Material reference

Each material must show the features that make it recognizable from a few metres away. If a material in the game isn't
listed, find a photo of the real thing and list its features the same way in the game's docs.

| Material | Must show | Real sizes |
|---|---|---|
| **Cast concrete** (walls, bunkers, barriers) | Formwork panel seams and tie holes, small air pockets, water streaks below sills and edges, darker damp base, chipped corners | Formwork panels 1.2 × 2.4 m; tie holes every 0.6 m |
| **Concrete block** | Stacked or running bond, recessed mortar joints, rough face, per-block tone variation | 390 × 190 mm face, 10 mm joints |
| **Precast concrete panel** (towers, offices) | Panel joints with sealant, slight tone change from panel to panel, staining under windows | Panels 1.5 to 3 m wide, one storey high |
| **Brick** | Bond pattern (running, Flemish, English), mortar recessed in the normal map, each brick a slightly different color, a few chipped or darker bricks, soot or efflorescence in places | UK 215 × 65 mm, US 194 × 57 mm, 10 mm joints; about 13 to 15 courses per metre |
| **Stone masonry** | Irregular blocks, deep joints, lichen and dirt at the base, worn edges | Blocks 0.2 to 0.6 m |
| **Plaster / stucco / render** | Trowel or spray texture, hairline cracks, paint fading, patches, dirt at the base and under sills | Cracks follow corners of openings |
| **Wood planks and siding** | Grain running along the board, knots, board-to-board color variation, gaps, weathering grey on exposed faces | Boards 90 to 200 mm wide; siding overlaps 25 mm |
| **Timber beams and logs** | End grain on cut ends, checks (cracks) along the length, bark on logs | Beams 150 to 300 mm |
| **Painted metal** (vehicles, doors, containers) | Paint chips and scratches at edges showing primer or bare metal, dust in recesses, rust bleeding from bolts and seams | Panel seams and rivets at real spacing |
| **Bare and galvanized steel** | Anisotropic or spangled finish, fingerprints and smudges in roughness, rust in damp spots | |
| **Rusted metal** | Rust as a rough, non-metal layer over smooth metal, streaks running down | |
| **Aluminium** | Brushed or dull oxidized finish, lighter than steel | |
| **Glass** | Reflections of the sky and surroundings, slight tint (green on the edge), dirt and water spots on the roughness map, frames | Window panes 0.6 to 1.5 m |
| **Asphalt** | Aggregate grain, cracks and patches, tire-darkened wheel tracks, oil stains, worn road markings | Lanes 3.0 to 3.7 m; markings 0.1 to 0.15 m wide |
| **Paving and curbs** | Slabs or bricks with joints, weeds in cracks, chipped curb edges | Slabs 0.6 × 0.6 m; curbs 0.15 m high |
| **Roof tiles and shingles** | Overlapping rows with real depth, moss and dirt in the lower rows, ridge caps | Tiles about 0.3 × 0.4 m; shingles 0.3 × 1 m |
| **Metal roofing** | Corrugation or standing seams in the geometry or normal map, rust at fasteners and edges | Corrugation pitch 76 mm |
| **Grass and soil** | Blades or clumps in 3D near the camera, mixed greens and browns, bare patches, worn paths | |
| **Snow** | Soft drifts, wind ripples, fine grain, off-white with bluer hollows, tracks and footprints pressed in (see [Realism techniques in detail](realism-techniques.md)) | Ripples 5 to 20 cm apart, under 1 cm high |
| **Sand, gravel, rock** | Grain at real size, larger stones scattered as meshes, wet darker band at water | |
| **Fabric and canvas** | Weave in the normal map, folds in the geometry, fraying and stains | |
| **Ice** | Clear reflections of the sky and surroundings, broken by duller scratches, frost and patches of snow; cracks and bubbles below the surface | |
| **Rubber** (tires, seals) | Tread in the geometry, dull with dust, lettering on sidewalls | |
| **Plastic** | Fine texture or gloss as appropriate, scratches, sun fading on outdoor plastic | |

## 5. Breaking up tiling and uniformity

A tiled texture on a large surface repeats. Use at least two of these on every surface larger than about 4 × 4 m:

- **Macro variation:** a large, low-frequency color and roughness variation multiplied over the tiled texture (a second,
  much larger noise or grunge map, or vertex colors).
- **Detail blending:** a second tiling of a different texture at a different scale, blended by a mask (moss on stone,
  dirt on concrete, wet patches on asphalt).
- **Decals:** cracks, stains, leaks, graffiti, oil spots, scorch marks and road markings projected onto surfaces.
- **Stochastic or rotated tiling:** random offsets or rotations per tile so the same tile never lines up twice.
- **Triplanar or world-space mapping** for terrain and cliffs, so textures never stretch on slopes.
- **Per-instance variation** for repeated objects: each copy of a building, car or crate gets a slightly different
  tint, roughness, dirt amount or rotation.

Weathering follows physics: dirt collects low and in corners, water streaks fall down from ledges and sills, rust
starts at edges and bolts, sun fades upward faces. Keep it subtle: realistic means lived-in, not everything ruined
(unless the setting is a war zone, where damage should follow where the fighting was).

## 6. Scale and real-world sizes

**1 unit = 1 metre**, Y up (Z up in Unreal, 1 unit = 1 cm there). Models are imported at real size, never scaled by eye.

Sizes to check against:

| Object | Size |
|---|---|
| Adult person | 1.6 to 1.9 m tall; eye height 1.6 m |
| Door | 0.8 to 0.9 m wide, 2.0 to 2.1 m tall |
| Garage door | 2.4 to 5 m wide, 2.1 to 2.4 m tall |
| Storey height | Homes 2.7 to 3.0 m; offices and shops 3.5 to 4.5 m |
| Window | Sill 0.8 to 1.0 m above floor; 1.2 to 1.5 m tall |
| Stair step | 0.17 to 0.19 m rise, 0.25 to 0.30 m tread |
| Railing / handrail | 0.9 to 1.1 m |
| Road lane | 3.0 to 3.7 m |
| Sidewalk | 1.5 to 3 m wide, curb 0.15 m |
| Street light | 6 to 12 m tall |
| Car | 4.0 to 5.0 m long, 1.8 m wide, 1.5 m tall |
| Shipping container | 6.1 or 12.2 m long, 2.44 m wide, 2.59 m tall |
| Main battle tank | 7 to 10 m long with gun, 3.5 to 3.7 m wide, 2.4 to 3.0 m tall |
| Attack helicopter | 15 to 18 m long, rotor 14 to 15 m across |
| Fighter jet | 15 to 20 m long, 10 to 14 m wingspan |
| Destroyer | 150 to 175 m long |
| Deciduous tree | 8 to 25 m tall; trunk 0.3 to 1 m across |

Camera scale matters too: a first-person camera sits at eye height (1.6 m) with a field of view of 60 to 90 degrees.
Movement speeds are real (walk 1.4 m/s, run 5 to 7 m/s, tanks 40 to 70 km/h) unless the design says otherwise for fun.

## 7. Geometry and models

- **No sharp CG edges.** Every hard edge has a bevel (or a bevelled normal map), usually 2 to 20 mm; nothing in the real
  world has a perfect 90-degree edge.
- **Nothing blocky.** Shapes read as organic and irregular, never as stacked boxes. Where two walls meet, they don't
  meet at 90 degrees unless the thing is a building, or something built like one (a room, a bunker, a wall around a
  yard, a crate, furniture). Cliffs, caves, canyons, tunnels, rock faces, riverbanks, trenches and mountain passes meet
  at varied, uneven angles, curve into each other and overhang; their floors and walls blend with no hard crease. A
  rock is never a cube, a hill is never a stepped block, and hedges and bushes have ragged outlines.
- **Parts, not boxes.** Objects are built from their real parts: a building has a plinth, ledges, window reveals, frames,
  sills, gutters, downpipes, roof edges, vents and antennas (see
  [Building components](building-components.md)); a vehicle has panel gaps, hatches, lights, wheels with
  tread, exhausts and mirrors.
- **Depth.** Windows are recessed 0.1 to 0.3 m with frames and glass; doors sit in frames; balconies stick out;
  roofs overhang.
- **Silhouettes are smooth.** Round things (wheels, barrels, tree trunks, domes) have enough segments that no facets
  or corners show from as close as the camera can get. Start at 32 sides for wheels and 16 for barrels and pipes, and
  add more until none show.
- **Modeled from reference.** Every hero model (vehicles, weapons, landmark buildings, characters) is built or chosen
  against real reference photos of the real thing, and its proportions are checked side by side with them.
- **Anatomy.** People are anatomically correct and proportionate (about 7.5 heads tall), with rigged, natural poses.
- **Variety.** No more than a few identical copies in view: repeated buildings get different heights, facades, colors
  and details.
- **Resting contact.** Everything touches what it rests on: wheels on the road, crates on the floor, nothing floating
  or sinking (see the 3D collision rule, `game-collision.md`).
- **Polygon budgets** come from the game's performance tier, but are spent on silhouettes and close-up detail first,
  with LODs for distance (see [12](#12-performance-without-losing-realism)).

## 8. Lighting, shadows and sky

For a realistic art style, [Realism techniques in detail](realism-techniques.md) covers ambient occlusion, HDRI
skies, soft shadows, reflections and volumetric light; this section adds the details.

- **Physically based lighting.** Use the engine's physical light units (three.js r155 and later does this by default;
  don't use legacy lighting).
- **The sun or real sources light the scene.** Outdoors: one directional sun plus image-based lighting from an HDR
  environment map (three.js: `PMREMGenerator` into `scene.environment`). Indoors: windows, lamps and ceiling fixtures,
  each an actual light or a baked lightmap from one.
- **Ambient and hemisphere lights are fill only.** If they're used at all, they add no more than about 10 to 15% of the
  light on a surface in full sun; shaded sides of buildings must be clearly darker than lit sides.
- **The sky and the light agree.** The sun's direction, color and the shadows' length match the sky shown (a physical
  sky model or an HDRI whose sun lines up with the directional light). Low sun is warm (about 3000 to 4000 K), noon
  sun is white (about 5500 to 6500 K), shade and sky light are bluish.
- **Shadows everywhere.** Every opaque object in the play area casts and receives shadows. The shadow map covers the
  play area at high enough resolution that a person's shadow is recognizable (2048 px at least, cascaded or fitted to
  the camera for large maps), with soft edges (PCF soft or VSM) and no acne or peter-panning gaps.
- **Contact shadows and ambient occlusion.** Corners, crevices and where objects meet the ground are darker: baked AO in
  the materials plus screen-space AO (SSAO, GTAO or N8AO). The shade under trees is baked or a soft dark patch on the
  ground, so it stays when screen-space AO is off.
- **Night and interiors.** Lit windows are emissive with some variation (not every window lit), street lights are
  actual lights with falloff, muzzle flashes and explosions light their surroundings for a moment.

### Ray tracing

Ray tracing follows light paths through the scene, so it gets right what shadow maps and screen-space effects only
approximate: reflections of things off screen, light bouncing between surfaces, and shadows that soften with distance.
It is an **upgrade on capable hardware, never a requirement**. The game must pass every rule in this guide with ray
tracing off, and ray tracing doesn't make up for missing textures, wrong sizes or bad light placement.

**When to use it.** Spend it where the player will notice, in this order, and stop when the frame budget is used:

| Effect | Worth it when | Without ray tracing |
|---|---|---|
| Global illumination (bounced light) | Interiors, caves, narrow streets, moving sun or destructible walls | Baked lightmaps and light probes when the lights and walls don't move; otherwise the engine's real-time or screen-space GI |
| Reflections | Wet streets, glass fronts, polished floors, mirrors, car paint | Screen-space reflections, falling back to local reflection probes, then the environment map; planar reflections for one flat mirror or water surface |
| Shadows | Large or close light sources, many small lights, fine detail near the camera | Cascaded shadow maps with soft edges, plus contact shadows |
| Ambient occlusion | Rarely on its own; ray-traced GI already includes it | Baked AO plus SSAO or GTAO |
| Full path tracing | Photo mode, cutscenes rendered ahead of time, baking, and reference images to compare the real-time look with | Not needed in play |

Skip ray tracing when the scene is mostly open daylight with rough surfaces, where a good sun, sky and shadow map look
nearly the same, or when the game can't hold its target frame rate with it on.

**What each platform can do** (checked December 2026; check again before relying on it):

| Platform | Ray tracing | Use |
|---|---|---|
| Web (three.js and others) | Standard WebGPU and WebGL have no access to ray tracing hardware. Compute shader ray tracers exist but are too slow for most games. | Baked lightmaps, probes and an environment map first. With `WebGPURenderer`, add `SSGINode` and `SSRNode` on fast devices. Keep `three-gpu-pathtracer` for stills and reference images. |
| Unreal | Lumen traces GI and reflections, in hardware or in software. | Hardware ray tracing on current consoles and capable PCs, software as the fallback. Epic's budget for Lumen on consoles is about 8 ms of a 30 fps frame and 4 ms at 60 fps. |
| Apple (custom Metal renderer) | The Metal ray tracing API, with dedicated hardware from A17 Pro and M3. | Check `supportsRaytracing`, but it is also true on older chips that trace slowly on the GPU's general cores, so check the GPU family or measure before turning it on. |
| Godot | Godot 4.7 exposes hardware ray tracing only as an experimental, low-level `RenderingDevice` API, not as a setting. | `LightmapGI` for fixed levels, `VoxelGI` for small dynamic spaces, `SDFGI` for large worlds. The last two need the desktop Forward+ renderer. |

**Falling back on slower devices.** Pick the tier from what the device supports and a short measured test, not from
its name, and let the player change it:

1. **High:** hardware ray-traced GI and reflections, with shadow maps for lights that don't need more.
2. **Medium:** baked or real-time GI without ray hardware, screen-space reflections over reflection probes,
   shadow maps and screen-space AO.
3. **Low:** baked lightmaps or probes, an environment map, one sun shadow map and the AO in the materials.

- Every tier shows the same scene: the same light sources, direction, color and overall brightness. A room that is
  readable with ray tracing isn't black without it, so light and check each level on the low tier too.
- If the frame rate still drops after the effect and model steps in
  [12](#12-performance-without-losing-realism), lower the ray-traced resolution and ray distance first, then turn off
  shadows, reflections and GI in that order. Never drop textures or the sun's shadows to pay for rays.
- Turn off what ray tracing replaces. Baked bounce light plus ray-traced GI, or screen-space AO on top of it, counts the
  same light or shade twice.
- Screen-space effects can't see what is off screen or hidden. Fade them out at the screen edges into a probe or the
  environment map, so reflections never cut off or vanish as the camera turns.

**Making it look right.**

- **Denoise.** Real-time ray tracing has only a few rays per pixel, so it needs a denoiser. No crawling noise, no
  boiling in dark corners, and no smeared trails behind moving objects.
- **Match reflections to roughness.** Trace sharp reflections only on smooth surfaces; above a roughness of about 0.4,
  use the GI or probes. Most of the world is rough: ray tracing is no reason to make streets and floors into mirrors.
- **Keep reflected objects complete.** What appears in a mirror has its textures and is lit. Simpler LODs are fine if
  the difference can't be seen, and characters and vehicles, including the player's own, appear in reflections.
- **Keep the ray-traced scene small.** Use instances and lower LODs, leave out tiny or distant objects, and avoid many
  large overlapping meshes. Alpha-tested leaves and fences are slow to trace, so use opaque or simplified versions.
- **Allow for animation.** Characters and other deforming meshes update their ray tracing data every frame, so limit
  how many do at once.

## 9. Rendering and post-processing

- **Tone mapping and color space:** a filmic tone mapper (ACES Filmic, AgX or Neutral) with sRGB output
  (three.js: `renderer.toneMapping = THREE.AgXToneMapping` or `ACESFilmicToneMapping`,
  `renderer.outputColorSpace = THREE.SRGBColorSpace`). Base color and emissive textures are sRGB; all other maps are
  linear.
- **Exposure** is set so that midday grass and concrete look like a well-exposed photo, not washed out or crushed.
- **Anti-aliasing:** MSAA, SMAA or TAA. No shimmering edges on fences, wires or distant buildings.
- **Subtle effects only:** a little bloom on bright lights and the sun, gentle color grading, depth of field mainly for
  cutscenes, photo mode and aiming (see [Realism techniques in detail](realism-techniques.md)), motion blur optional. No heavy vignettes,
  chromatic aberration, lens dirt or film grain that makes it look like a filter.
- **Aerial perspective:** distant objects fade toward the sky color with height-aware fog or atmospheric scattering, so
  depth reads like a real landscape.

## 10. Environment, vegetation and water

- **No edge of the world.** Terrain, buildings, hills or sea run to the horizon. Distant scenery can be low detail or
  an impostor, but it is there and lit the same way.
- **Natural terrain is never blocky.** Heightmaps and sculpted terrain have smooth, varied slopes, no stair steps or
  sheer 90-degree drops, and no straight grid-aligned edges. Paths, rivers and shorelines wind; cliffs and cave walls
  are irregular (see [7](#7-geometry-and-models)).
- **Ground is never one flat texture.** Mix materials (grass, dirt, gravel, asphalt, paving) with blended edges, and add
  ground clutter near the camera: grass clumps, stones, leaves, litter, puddles.
- **Vegetation.** Trees have real trunks, branch structure and alpha-tested leaf cards with two-sided lighting; species
  vary; foliage sways in the wind; grass is 3D near the camera.
- **Water** reflects the sky and the shore (planar, screen-space or probe reflections), has normal-mapped waves that
  move, foam where it meets shores, hulls and rocks, and is see-through and darker with depth in shallow areas.
- **Weather and time of day**, when the game has them, change the lighting, sky, wetness (darker, shinier surfaces when
  wet) and fog together.

## 11. Effects and destruction

- **No visible polygons** in a realistic game, in any effect or on any frame. Explosions, fire and smoke are soft and
  lit, never made of balls, cubes or triangles, and debris is irregular with rough broken faces.
- **Smoke and dust** are lit by the scene (soft particles, lit sprites or volumes), drift with the wind and fade, never
  flat grey cards. See [Realism techniques in detail](realism-techniques.md).
- **Fire and explosions** are emissive, light their surroundings, throw debris and leave scorch decals and smoke.
- **Impacts** leave material-specific marks and particles: chips and dust on concrete, splinters on wood, sparks and
  dents on metal, splashes on water.
- **Destruction shows what's inside.** Broken concrete shows rough aggregate and bent rebar, brick walls break along
  mortar joints, wood splinters, glass shatters into shards. Rubble piles use the same materials as the building.
- **Damaged vehicles** blacken, smoke and lose parts.

## 12. Performance without losing realism

Performance limits are real, but the fix is never to drop textures or switch to flat colors.

- **When the frame rate drops, follow the Frame rate rule** (`game-frame-rate.md`): turn off screen effects, blur
  first, then ray tracing, then render smoke, fire, water, clouds and reflections less, then low polygon versions of
  low priority models (grass, trees), then a smaller high polygon area, then lower polygon versions of distant models,
  then the quality tiers below.
- **Compressed textures:** KTX2 / Basis Universal for the web (three.js `KTX2Loader`), BC or ASTC natively. They are
  four to eight times smaller in GPU memory than PNG or JPEG.
- **Meshes:** compressed glTF (meshopt or Draco), instancing for repeated objects, merged static geometry.
- **Level of detail:** at least two LODs for anything that is seen from far away; distant buildings can become
  textured impostors.
- **Atlases and trim sheets** for building details, so a whole street shares a few materials.
- **Quality tiers** turn off ray tracing first (see [Ray tracing](#ray-tracing)), then lower shadow resolution
  and distance, then render resolution. Reflection probes, the sun's shadow and the AO in the materials stay. Every
  tier still meets [2](#2-never-ship-these).
- **Target frame rate:** above 60 fps, or higher if the game's own docs say so; measure on the slowest device it supports.

## 13. Where assets come from

In this order:

1. **Files your games already share**, pulled as in [Getting assets into a game](asset-library.md).
2. **[Party Assets](https://partyassets.dancepartygames.com) search:** models at `/api/search?q=...&commercial=1&format=glb,gltf`, textures and skies at
   `/api/assets/search?type=textures` or `type=skies`. Prefer CC0 PBR sets that include normal, roughness and AO maps.
   Good CC0 sources for PBR textures and HDRI skies are ambientCG and Poly Haven.
3. **Made for the game** in Blender or code, only when nothing usable exists, and then to the standard of this guide:
   from real reference photos, with real materials. Procedural textures made in code must still have normal and
   roughness detail and pass the same screenshot checks.

Check every license (no `-NC` or `-ND`), and record the credit in the game.

## 14. Checks before shipping

Visual work is done only when both the automated audit and the screenshot review pass.

### Automated scene audit

Add a test or debug command that walks the loaded scene and fails on:

- a visible mesh whose material isn't physically based (in three.js, anything other than `MeshStandardMaterial` or
  `MeshPhysicalMaterial`, apart from the exceptions in [2](#2-never-ship-these));
- a physically based material with no `map` or no `normalMap` (exceptions listed by name);
- a base color texture not marked sRGB, or a data map (normal, roughness, AO, metalness) marked sRGB;
- textures without mipmaps or with anisotropy below 8;
- an object whose bounding box is far from its real size (for example a door, a person or a vehicle outside the
  ranges in [6](#6-scale-and-real-world-sizes));
- renderer settings: no tone mapping, wrong output color space, shadows off, no environment map.

A three.js starting point:

```js
// Throws with a list of offending meshes; call it from a test or a debug key after the scene has loaded.
export function auditRealism(scene, renderer, allow = new Set()) {
  const problems = [];
  if (renderer.toneMapping === 0) problems.push('renderer: no tone mapping');
  if (renderer.outputColorSpace !== 'srgb') problems.push('renderer: output is not sRGB');
  if (!renderer.shadowMap.enabled) problems.push('renderer: shadows off');
  if (!scene.environment) problems.push('scene: no environment map');
  scene.traverseVisible((o) => {
    if (!o.isMesh || allow.has(o.name)) return;
    for (const m of [o.material].flat()) {
      if (!m.isMeshStandardMaterial) { problems.push(`${o.name}: ${m.type} is not PBR`); continue; }
      if (m.transparent && m.opacity < 0.5) continue; // glass
      if (!m.map) problems.push(`${o.name}: no base color map`);
      if (!m.normalMap) problems.push(`${o.name}: no normal map`);
      if (m.map && m.map.colorSpace !== 'srgb') problems.push(`${o.name}: base color map not sRGB`);
      if (m.normalMap && m.normalMap.colorSpace === 'srgb') problems.push(`${o.name}: normal map marked sRGB`);
    }
  });
  if (problems.length) throw new Error(`Realism audit:\n${problems.join('\n')}`);
}
```

### Screenshot review

Capture these at the highest quality tier and at the lowest one the game supports, and look at each next to a real
photo of the same kind of place:

1. Eye level or vehicle level in the busiest area of each map.
2. A close-up (1 to 2 m) of every main material: each wall type, the ground, a vehicle's paint, glass.
3. The player's own vehicle or character, close up, in third person.
4. From the air or a high point, looking toward the horizon.
5. Low sun or night, if the game has them.
6. Damage: a destroyed building, a wrecked vehicle, scorch marks.
7. If the game has ray tracing: an interior and a reflective surface, each with it on and off.

For each screenshot, answer every question with yes, or fix it:

- Could this pass for a photo, or a frame of a modern realistic game, at a glance?
- Is every surface textured, with its material recognizable (concrete reads as concrete, brick as brick)?
- Is nothing a plain colored box or an obvious primitive?
- In a realistic game, is no polygonal shape visible anywhere, including in explosions, smoke and debris stepped through
  frame by frame?
- Is nothing blocky, with no 90-degree wall-to-wall corners outside buildings?
- Do textures look the right size next to doors, people and vehicles, with no visible repeats?
- Does light come from a clear source, with darker shaded sides, soft shadows and darker corners?
- Is everything at its real size, resting on what holds it up?
- With ray tracing on, are reflections and dark corners free of noise and trails? With it off, is the scene as bright and
  readable, with no reflections cut off at the screen edge?
- Is there no void, no edge of the world, no unlit or flat area?

Share the screenshots with the person who asked for the work, and keep the latest set in the game's repo or project
files so the next change can be compared with them.
