# Realism techniques in detail

How to do each technique in the Realism techniques rule (`game-realism-techniques.md`): what makes it look right, what goes wrong, what it costs and how to check it. These are **requirements** for games with a realistic art style, 3D or 2D, wherever the game uses the technique. In a 2D game, skip what needs a 3D scene. The rule wins where the two disagree.

The numbers match the rule's list. Read a technique's section before working on it; there is no need to load the whole guide.

## Contents

1. [High poly geometry gives real shapes](#1-high-poly-geometry-gives-real-shapes)
2. [Procedural generation and modeling make variety](#2-procedural-generation-and-modeling-make-variety)
3. [PBR materials react to light like real ones](#3-pbr-materials-react-to-light-like-real-ones)
4. [Noise turns a color into a material](#4-noise-turns-a-color-into-a-material)
5. [Normal maps and parallax give it depth](#5-normal-maps-and-parallax-give-it-depth)
6. [Roughness maps decide what shines](#6-roughness-maps-decide-what-shines)
7. [Subsurface scattering lets light in](#7-subsurface-scattering-lets-light-in)
8. [An HDRI sky lights the scene](#8-an-hdri-sky-lights-the-scene)
9. [Bounced light fills the room](#9-bounced-light-fills-the-room)
10. [Ambient occlusion shades what is covered](#10-ambient-occlusion-shades-what-is-covered)
11. [Soft shadows](#11-soft-shadows)
12. [Reflections show the world around](#12-reflections-show-the-world-around)
13. [Volumetric lighting and god rays](#13-volumetric-lighting-and-god-rays)
14. [FFT water makes real waves](#14-fft-water-makes-real-waves)
15. [Ray-traced water](#15-ray-traced-water)
16. [Fluid and ripple simulation](#16-fluid-and-ripple-simulation)
17. [Ray-marched clouds](#17-ray-marched-clouds)
18. [Smoke has body](#18-smoke-has-body)
19. [Particles](#19-particles)
20. [Motion blur](#20-motion-blur)
21. [Camera aperture blur](#21-camera-aperture-blur)
22. [Color grade](#22-color-grade)
23. [Keep it fast](#23-keep-it-fast)
24. [Check](#24-check)

## 1. High poly geometry gives real shapes

- **Spend polygons where the player looks:** outlines, curves and anything close, such as faces, hands, weapons, vehicles and rocks. A flat wall needs few.
- **No visible corners on round things,** at any distance or quality level, and no perfectly sharp edges. Edges are slightly rounded so they catch the light.
- **Model what changes the outline,** use normal maps for the rest. Make a very detailed model first and bake its fine detail into the one the game uses.
- **Simpler with distance.** Every detailed model has simpler versions, or an engine system that does it by itself. The player never sees the switch.
- **Built from parts.** Panels have gaps, cloth has thickness and folds, straps have buckles, and wheels have bolts and brakes. Parts that are separate in real life are separate in the model.
- **Nothing is hollow or paper thin.** Doors, leaves, clothes and broken walls show their thickness, and the player never sees through the back of a surface.
- **It bends well.** Elbows, knees, shoulders and faces have enough geometry to fold without pinching or losing volume, and cloth and hair don't cut through the body.
- **Clean shading.** No dark smears, seams or odd highlights on smooth surfaces. Fix the mesh's normals; don't hide the fault with texture.
- **Joined to the world.** Rocks sink into the soil, roots enter the ground, and grass and dirt gather around the base. Nothing meets the ground in a clean straight line unless it was built that way.
- **Small triangles are waste.** Detail smaller than a pixel costs time and flickers.
- Collision uses simple shapes that still match what is visible.

## 2. Procedural generation and modeling make variety

Rules place and shape things, such as terrain, forests, rocks, buildings and clutter, instead of a person placing each one.

- **Follow the causes.** Water cuts valleys, trees thin out up a slope and stop at rock, moss grows on the damp side, paths go where people walk. Random scatter looks fake.
- **Vary each copy:** size, turn, shape, color and age. Things grow in groups, with gaps between them.
- **People finish it.** Landmarks, goals and the main route are placed on purpose, and generation fills in around them.
- **The same seed gives the same world,** on every device and for every player in it. Save the seed and what the player changed.
- **Check every result by code:** the goal can be reached, nothing floats, overlaps or blocks the way, and no one spawns inside anything. If a result fails, make another.
- **Generate ahead of time** or while loading, or in the background far from the player. Play never stutters and nothing pops in.

### Build the world in the order nature did

Each step reads the ones before it, so everything has a reason to be where it is.

1. **Land.** Start with large shapes such as ridges, plains and coasts, then hills, then small bumps. Layered noise alone looks like a crumpled sheet, so bend it, sharpen ridges and flatten valley floors.
2. **Erosion.** Let simulated rain carve gullies and carry soil down. Slopes end in loose rock, and valleys fill with soil.
3. **Water.** Rivers start high, join on the way down, widen and reach a lake or the sea. They never run uphill or split for no reason.
4. **Climate.** Height, distance from water and the side facing the sun decide snow, forest, grass or desert. Zones blend into each other over a wide band.
5. **Ground.** Slope, height and wetness pick the material: rock where it is steep, mud by the water, soil where it is flat.
6. **Plants.** Each kind has its own needs for light, water and slope. Big trees come first, smaller plants fill the gaps around them, and seedlings, dead wood and leaf litter come last.
7. **People.** Towns sit by water, crossings and harbors. Roads join them along gentle slopes, and fields, fences and buildings follow the roads.
8. **Detail and wear.** Rocks, litter, paths, puddles and tracks, placed by what happened there.

- **Space things naturally.** Keep a smallest distance between neighbors that changes with their size, and vary the density with soft noise. No rows, grids or even carpets, unless people planted them.
- **Give it rhythm.** Dense forest opens into a clearing, a narrow valley into a wide view. The same mix everywhere is boring, however varied each part is.
- **Lead the player.** Keep slopes walkable on the main routes, put something worth reaching in view, and leave room for play.
- **No seams.** When the world is built in pieces, each piece knows its neighbors, so rivers, roads, heights and forests continue across the edge.
- **Inside buildings too.** Rooms connect sensibly, stairs line up, windows match the outside, and furniture leaves room to walk.

### Procedural modeling builds the objects

Rules build the model itself, so one set of rules gives a hundred different trees, rocks, buildings, fences or pipes.

- **Good for** things that grow, repeat or follow a path: plants, rocks, cliffs, buildings, roads, walls, cables, stairs. Faces, hero vehicles and weapons are modeled by hand or scanned.
- **Build it the way the real thing is made.** A tree grows from trunk to branch to twig, thinner at each fork and reaching for light. A wall is laid brick by brick, a roof sits on beams, a cable sags under its own weight.
- **Start from photos.** Measure real sizes, angles and spacing, and set limits from them, so no setting gives an impossible object.
- **Few, clear settings,** such as height, age, width, damage and seed. Changing one keeps the rest believable: an older tree is thicker, more crooked and has dead branches.
- **Change the structure, not only the size.** Stretched copies of one shape still look like copies.
- **Finish it like any other model:** rounded edges, real thickness, clean joins with no gaps or parts cutting through each other, even texture scale with no stretching, normals, a collision shape and simpler versions for distance.
- **Never leave raw shapes.** Boxes, cylinders and smooth noise blobs are where the rules start, not what the player sees.
- **Add wear last,** where it would really happen: chipped corners, moss on the damp side, sag in the middle.
- **Build ahead of time** when you can, and save the result. What is built during play is built in the background and reused.
- **Look at many.** Lay out 20 or more results side by side with different seeds, next to photos. Fix the rules until none looks wrong and no two look the same.

## 3. PBR materials react to light like real ones

Physically based rendering (PBR) describes what a surface is, and the engine works out how it looks in any light.

- **Every surface uses it,** with the same set of maps: base color, normal, roughness, metalness and ambient occlusion. One surface without it stands out.
- **Metal or not.** Metalness is 1 for bare metal and 0 for everything else. Rust, paint and dirt aren't metal.
- **Base color is only color.** No shadows or highlights painted in, never pure black or pure white.
- **Use real values.** Take them from measured charts or scans, not by eye under one light.
- **One material works everywhere.** It looks right at noon, at night and indoors. If it needs a change for one place, fix the light instead.
- Some materials need an extra layer: car paint and wet surfaces a clear coat, velvet a soft edge, brushed metal a stretched highlight.

## 4. Noise turns a color into a material

- **Start from the real material.** Look at a photo, list what varies and at what size, then choose noise to match. The same noise on everything looks fake.
- **Layer at least three sizes:** large shapes, medium marks and fine grain. One size alone looks like clouds or static.
- **Vary more than color.** Noise drives height, normals and roughness too, from the same pattern, so a bump catches the light where it looks raised. Color changes least.
- **Give it a direction** where the material has one: wind across snow and sand, grain along wood, streaks down a wall. Stretch or bend the noise to follow it.
- **Hide the pattern.** No visible repeats, grid lines or even blotches, up close or from above.
- **Keep it still.** Noise is fixed to the world or the object. It never swims, or shimmers as the camera moves, and is the same each time the player returns.

### White paper becomes snow

| Layer | Size | What it does |
|---|---|---|
| Drifts | 2 to 10 m across | Real height in the ground, soft and rounded, piled against walls and rocks |
| Wind ripples | 5 to 20 cm apart, under 1 cm high | Normals, stretched across the wind, stronger in some places and missing in others |
| Grain | 1 to 5 mm | Normals and roughness, only near the camera |
| Color | Follows the drifts | Slightly off white, never pure white, with bluer shade in the hollows |
| Sparkle | Single points | A few glints facing the sun, only near the camera |

The same steps make other materials: sand from flat yellow, asphalt from flat gray, plaster from a flat wall.

## 5. Normal maps and parallax give it depth

- Use them for detail too small to model: treads, seams, scratches, cracks, pores, weave, shallow prints.
- **Marks go the right way.** Tire tracks, footprints and engraving look pressed in; rivets and welds look raised. If they look reversed, flip the map's green channel, which engines read in opposite ways. Check with light from one side.
- **Layer them properly.** Combine a detail normal map with the one under it using the engine's normal blending. Averaging two maps flattens both.
- **Normals need light from an angle.** Under flat, even light they disappear, so fix the lighting before making the map stronger.
- **Match the strength to the real depth.** Too strong looks like plastic or crumpled foil.
- **Know the limit.** A normal map doesn't change an outline, block a view or cast a shadow. Deep ruts, footprints in deep snow and anything seen edge-on need real height, from geometry, displacement or parallax.

### Tire tracks pressed in

- **The bottom is lower and packed.** The tread pattern shows in the normals, and the packed surface has less grain than the snow or mud around it: slightly darker, and smoother where it is icy or wet.
- **The edges are pushed up.** A small, uneven ridge runs along each side, with loose bits beside it.
- **They fit the vehicle.** Tire width, tread and the distance between left and right wheels match it, and tracks start and end where the wheels did. In a turn, the back wheels leave their own tracks inside the front ones.
- **They fit the ground.** Deep in fresh snow and mud, faint on packed dirt, no dent on asphalt.
- **They break up.** Noise varies the depth and edges, so the track isn't one stamp repeated.
- **They last, then fade.** Tracks stay while the player could notice, and fill in slowly with snow, rain or wind. None vanishes in view.

Footprints, sled marks and drag marks work the same way.

### Parallax occlusion mapping makes the depth move

A normal map only changes the light. Parallax occlusion mapping follows the eye's line into a height map, so high parts hide low parts and the gaps shift as the player walks past.

- **Use it on** surfaces with real depth seen from nearby: brick, cobblestones, gravel, cracked mud, tree bark, roof tiles, tire tracks and footprints. Depth of about 1 to 5 cm works best.
- **Not for** smooth surfaces, tiny detail (a normal map is enough), or anything deep, such as a ditch or a window recess. Those are modeled.
- **The outline stays flat.** It doesn't change the edge of a wall or the top of a step. Where the edge shows, use real geometry or displacement, or cover it with trim.
- **The maps match.** Height, normal, color and roughness come from the same source, so the mortar is low in all of them. Load height as data, not color.
- **Real depth.** Set it in centimeters from the real material. Too much makes the surface swim and stretch.
- **Shade the gaps.** Let high parts shadow the low ones from the main light, or the depth looks painted on.
- **No layers or steps.** Use more samples at low angles, where slices show first, and blend between the last two.
- **Things rest on top.** Feet, wheels and objects sit at the surface's high points, and don't float over it or sink in.
- **Fade it out with distance** into the plain normal map, so gradually that the player doesn't see it. It costs the most when it fills the screen, so near surfaces only, and fewer samples when the frame rate drops.

## 6. Roughness maps decide what shines

Roughness runs from 0 (mirror smooth) to 1 (fully dull). It tells the player what something is made of as much as its color does.

- **Every material gets its own roughness.** Ice shines, rubber doesn't. If everything shines the same, everything looks like plastic.
- **Shine comes from roughness, not metalness.** Ice, water, wet ground and polished stone are shiny but not metal. Only real metal is set as metal.
- **Nothing is one value all over.** Hands polish a handle, scratches dull ice, dust dulls glass. Use noise and wear to vary it, and keep the material recognizable.
- **It follows the other maps.** Raised edges wear smooth, dirt in the hollows stays dull, and a packed tire track differs from the loose snow beside it.
- **It changes with the world.** Rain makes ground darker and smoother, and puddles nearly mirrors. Frost and dust make shiny things dull.
- **Give shiny things something to reflect:** the sky, the surroundings and the light sources. With nothing to reflect, ice looks like gray plastic.
- **Load it as data, not color** (linear, not sRGB), or every value comes out wrong. Some engines and tools use smoothness or gloss instead, which is the reverse.

Starting points, to adjust next to a photo under the game's own light:

| Material | Roughness | What it looks like |
|---|---|---|
| Still water, wet ice | 0 to 0.1 | Clear reflections and a small, bright glint |
| Ice | 0.05 to 0.3 | Shiny, with duller scratches, frost and patches of snow |
| Wet asphalt or mud | 0.1 to 0.4 | Streaks of light, with drier, duller patches |
| Worn, packed snow | 0.4 to 0.7 | A soft sheen at a low angle |
| Rubber | 0.7 to 0.95 | Dark and dull, a wide faint highlight at most, a little smoother where it is worn |
| Fresh snow, dry soil | 0.8 to 1 | No shine; the snow's sparkle is separate points |

## 7. Subsurface scattering lets light in

Light goes a little way into some materials, spreads, and comes out again nearby.

- **Use it on** skin, snow, ice, leaves, wax, marble, milk, fruit and thin cloth. Never on metal, brick, dry wood or rubber.
- **Thin parts glow when lit from behind:** ears and fingers turn red, leaves turn a brighter yellow-green, snow edges and ice turn blue. A map of thickness says where; thick parts don't glow.
- **It softens the light, not the surface.** The line between light and shade blurs, with a hint of red on skin. Pores, grain and highlights stay sharp.
- **Real distances.** Light spreads millimetres in skin and centimetres in snow and ice. Too far and everything looks like wax.
- **It needs light.** Nothing glows in the dark or in full shadow.
- **Pay for it where it shows.** Faces and hands close to the camera get the full version. Leaves, snow and distant characters get a cheap one: a softer light falloff and a glow from behind. When the frame rate drops, use the cheap one everywhere before turning it off. Leaves always keep theirs.

### Leaf translucency lights up plants

A leaf is so thin that sunlight comes out the other side. Without this, trees and grass look like painted paper or dark plastic.

- **Every leaf, blade of grass, petal and fern has it,** near and far, so a forest doesn't go dark where the detailed plants end.
- **Brightest looking toward the sun.** Seen from below or against the light, leaves glow. With the sun behind the player, they show their normal color and a slight shine.
- **The color changes.** Light that comes through is a brighter, yellower green than the leaf's surface. Autumn leaves glow orange and red. Petals keep their own color.
- **Veins and stems stay darker.** A map of thickness shows them, along with holes, dry spots and brown edges. Thick or waxy leaves let less through, and bark none.
- **Shadows fall through it.** The shadow of one leaf shows on the glowing side of another, and leaves deep inside the tree or in full shade don't glow.
- **The light below changes too.** Under a thick canopy it is soft and slightly green, with brighter patches of sun.
- **Both sides are lit.** The back of a leaf is paler and duller, never black.
- **It moves with the wind.** Leaves flicker between bright and dark as they turn, without shimmering at a distance.
- **Keep it cheap.** Two-sided shading with one added light from behind is enough for nearly all plants. It stays on at every quality level.

## 8. An HDRI sky lights the scene

An HDRI is a photo of a whole sky that keeps how bright each part really is.

- **One sky does three jobs:** the background, the soft light on everything, and what shiny things reflect. Never show one sky and light with another.
- **Add a separate light for the sun,** because the sky alone doesn't cast sharp shadows. Match its direction, color and strength to the sun in the picture.
- **Count the sun once.** Use a sky with the sun removed or its brightness limited for the soft light, or everything is lit twice.
- **Use a true HDR file** (`.hdr` or `.exr`), loaded as linear data and shown with tone mapping. A normal photo loses the bright sun, so the light comes out flat and gray.
- **Fit the place:** the right weather, time and season, a level horizon, and no buildings or trees in the picture that don't belong. Hide its lower half with real ground.
- **Sharp to look at, small to light with.** The visible sky shows no blur or blocks. The copy used for lighting can be tiny, with blurrier versions made for rougher surfaces.
- **Change it with the world.** If time or weather changes, blend between skies, or use a computed sky, and move the sun with it.
- **Indoors** the sky lights only through openings. Rooms use their own reflection probes, so a closed room never reflects open sky.

## 9. Bounced light fills the room

Light hits one surface and lights the next (global illumination, or indirect light). A red wall tints the floor beside it, and one window lights a whole room.

- **Every realistic game has it,** outdoors too. Sunlit ground lights the underside of a roof, a chin and the belly of a car. The shaded side of anything is never black or one flat gray.
- **It carries color.** Grass sends up a little green, sand and wood a warm tint, snow lifts every shadow around it. Keep it faint: the player notices a warm room, not a painted wall.
- **It fades.** It is strongest near the lit surface and weaker with each bounce, so the far corner of a room stays darker. Use at least two bounces indoors, or rooms look too dark.
- **Bright surfaces bounce more.** A white room fills with light and a dark one stays moody with the same lamp. Base colors have to be realistic for this to work.
- **It is soft.** Bounced light has no sharp shadows, only gentle shade where things meet.
- **Glowing things count:** screens, neon, fire and lit windows light what is near them.
- **Rooms, caves, forests and narrow streets need it most.** Without it, they are black or evenly gray.
- **Bake it when the lights and walls don't move.** It costs almost nothing in play.
- **Do it live only when light really changes,** such as a moving sun, a lamp the player carries or walls that break, and the slowest device has room for it. Otherwise blend between a few baked versions.
- **Characters and moving things get it too.** Light probes give them the light and color of where they stand, which changes smoothly as they move, with no jump between probes.
- **No leaks.** Light never comes through walls, under floors or around closed doors.
- **No flicker, blotches or lag.** When a lamp goes out, its bounced light goes with it.
- **Don't add it twice.** Remove the flat fill light that stood in for it.

## 10. Ambient occlusion shades what is covered

Light comes from the whole sky, not only the sun. Where something blocks the sky, it is darker, even on a cloudy day.

- **Shade under trees.** The ground is darkest around the trunk and under the thickest leaves, and fades out softly past the edge of the branches. Leaves deep inside the tree are darker than the outer ones.
- **Shade where things meet.** Under bushes, rocks, cars and eaves, in corners, and where a wall meets the ground. Without it, things look like they float.
- **It isn't the shadow.** The sun's shadow points away from the sun and has a shape. This shade stays under the object and has no clear edge. A tree in sunlight has both.
- **It darkens sky and bounced light only,** not direct sunlight or things that glow. Don't paint it into the color texture.
- **Keep it soft.** No black outlines or dark halos around objects.
- **Build it in.** Bake it for things that don't move, and into each tree's own model. Put a soft dark patch on the ground under trees and moving objects. These cost almost nothing, so they stay when real-time ambient occlusion is turned off for the frame rate, and the shade under trees never disappears.

## 11. Soft shadows

- **Sharp where they touch, softer farther away.** A trunk's shadow is crisp at its base, and the shadow of high branches is blurred. In clear sun the blurred edge grows about 1 cm for each metre between the object and the ground.
- **The light sets the softness.** Clear sun gives fairly sharp shadows, a hazy sun or a large lamp softer ones, and an overcast sky almost none, only ambient occlusion.
- **Never black.** Sky light fills them, so outdoors they are a little blue and still show the ground's detail.
- **Leaves let light through.** Shadows under trees have gaps and patches of sun, and move with the branches.
- **No flaws:** no jagged or crawling edges, stripes on lit surfaces, gaps between an object and its shadow, or visible line where shadow quality changes.
- **When only one softness is affordable,** use a small, even blur and keep the dark patch where things touch the ground.

### Cascaded shadow maps cover the whole view

One shadow map stretched over a large world gives blocky shadows up close. Cascades split the view into zones by distance, each with its own map, so shadows near the player get the most detail.

- **Use them for the sun and moon** in any large outdoor place. Lamps and small rooms don't need them.
- **Three or four zones** on a strong device, two on a weak one. Make the nearest small, about 5 to 15 m, and each next one two to four times longer.
- **The switch never shows.** Blend neighboring zones over about a tenth of their length, and keep the softness the same in meters on both sides. No line runs across the ground ahead of the player.
- **Shadows hold still.** Keep each zone a fixed size and move it only in whole shadow-map pixels, so edges don't crawl as the camera moves or turns. A moving sun moves them smoothly.
- **Nothing is missing.** Tall things behind the camera or off screen still cast shadows into view.
- **Attached and clean.** Tune the bias for each zone: too little gives stripes, too much makes shadows come loose from feet and walls.
- **Shadows don't just stop.** Past the last zone, fade into baked shadows, a simple far shadow or ambient occlusion. Distant forests and hills still look shaded.
- **Save time in the far zones.** Update them every second to fourth frame, with simpler models and no small clutter. The nearest updates every frame. Things that never move can be kept from frame to frame.
- **When the frame rate drops,** lower the far zones' detail first, then the number of zones, then the distance. The nearest zone keeps its quality longest.
- An engine system that does the same job, such as virtual shadow maps, can replace them if it meets these points.

## 12. Reflections show the world around

Nearly everything reflects something, not only mirrors. A wet street, a car door, a window and an eye all look fake without it.

| Kind | Use it for | Watch out for |
|---|---|---|
| The sky (HDRI) | Everything outdoors, as the base | Shows sky where a wall or ceiling should be |
| Reflection probes | Rooms, streets and other places with their own surroundings | Match the probe's box to the room, or reflections slide as the player moves |
| Screen-space | Wet ground, polished floors, metal | Only knows what is on screen. Fade it into a probe at the edges, so nothing cuts off |
| Planar | One large, flat, smooth surface: still water, ice, a mirror | Can cost as much as drawing the scene twice |
| Ray-traced | Glass, car paint and curved metal, on fast hardware | Needs one of the others as its fallback |

- **No shiny surface is without one.** Start with the sky and probes everywhere, then add the better kinds where the player will notice.
- **Roughness blurs it.** Polished is sharp, brushed or damp is smeared, rough shows only a soft sheen.
- **Stronger at low angles.** Looking straight down, the player sees into water or ice. Looking across, they see the reflection. Glass does both: a room shows through it and the street shows on it.
- **The right color.** Bare metal tints what it reflects. Paint, glass, water and plastic don't.
- **The right place.** It shows what is really there, at the same time of day, moves correctly with the camera, and never shows sky inside a closed room.
- **Break it up.** Ripples, scratches, smudges and dust bend and dull it, and frost and snow hide it. Only a true mirror is perfect.
- **Steady.** No noise, trails, flicker or sudden jump from one probe to the next.

**Reflections are dynamic.** They change as the scene does, and never show a frozen picture of it.

- **Moving things show up** in clear reflections: people, vehicles, doors, fire, and the player's own character. They move in step with the real thing.
- **Light changes show at once.** A lamp that goes out, a muzzle flash, headlights and a passing neon sign all appear in wet ground, glass and metal.
- **Time and weather show too.** When the sky, sun or rain changes, every probe and sky reflection changes with it.
- **A baked probe is only the base.** It holds walls and furniture that never move. Add what moves with screen-space, planar or ray-traced reflections, or with a live probe near the player.
- **Update live probes a little at a time:** one side of the cube per frame, nearest probe first, sooner when something big changes. Blend from the old picture to the new, so nothing jumps.
- **A cheaper version still moves.** When the frame rate drops, update less often and draw fewer things, but keep the player, nearby characters, vehicles and bright lights in it.

For a planar reflection:

- **One at a time.** If several are in view, the most noticeable gets it. Curved, rough or small surfaces and distant water use another kind.
- **It lines up.** Things meet their reflection where they touch the surface, and nothing below the surface shows in it.
- **Draw less in it:** a lower resolution, simpler models, and no small clutter, screen effects or other reflections. Draw nothing when the surface is out of view.
- **When the frame rate drops,** update it every second to fourth frame at a lower resolution before removing it, as the Frame rate rule says. Then fall back to a probe or the sky, never to a surface with no reflection. A mirror that matters to play always works.

## 13. Volumetric lighting and god rays

Beams through trees, windows and doors, and the glow around a street light in fog.

- **Only when the air holds something:** mist, dust, smoke, rain or underwater. Clear air shows no beams.
- **From real lights.** Beams line up with the sun or lamp, start at the opening, and are broken by whatever blocks the light.
- **Strongest looking toward the light,** faint from the side or behind.
- **Keep it subtle.** The player still sees enemies, hazards and the path through it.
- **Uneven and moving.** Noise varies the mist, which drifts slowly. No stripes, blocks or flicker.
- It is an early cut when the frame rate drops. Plain distance fog stays.

### Every light can light the air

- **Lamps, headlights, flashlights, fires, signs and screens** do it as well as the sun. A street light in fog has a soft cone below it, a headlight a long beam, and a fire an uneven, flickering glow.
- **The air decides how much.** Thin haze gives a faint glow, thick fog a bright one that swallows what is behind it. Smoke, dust and steam catch the light only where they are.
- **It fades properly:** with distance from the lamp, and again on the way to the eye, so a far light in fog is a dim, blurred spot.
- **Objects cut it.** A person in front of a headlight throws a dark shaft through the fog. Light never fills the air behind a wall.
- **It keeps its color.** Two lights of different colors mix where their beams cross.
- **Fog has a shape.** It lies in hollows and over water, thins with height, drifts with the wind, and is stirred by what moves through it.
- **It lights everything in the fog the same way.** Smoke, particles, glass and characters in the same air get the same haze and glow.
- **Moving lights leave no trail,** and a light switched off takes its beam with it at once.
- **Use one shared 3D grid** in front of the camera for fog and light, finer near the player. Every light adds to it, so ten lamps cost little more than one. Small lamps that never move can use a soft glow shape instead.
- **Choose which lights count.** Only the few brightest or nearest cast shadows through the air.

### God rays are the gaps between shadows

Shafts of sunlight show when something blocks part of the light: treetops, clouds, a window frame, a broken roof, the surface of the sea.

- **Shaped by what blocks the light.** Each shaft comes through a real gap, matches its shape, and lands on a real patch of light on the ground.
- **Parallel, but they seem to spread.** Shafts from the sun run side by side and only appear to fan out from it because of perspective. Shafts from a lamp really do spread.
- **They move with the cause.** Leaves sway and the shafts flicker softly, clouds pass and they fade, someone walks through and cuts them.
- **Soft edges,** blurrier farther from the gap, and fainter as they go down through the air.
- **The time and the air decide.** Strongest with a low sun, morning mist, a dusty room or after rain. Most of the day there are few or none, so they stay special.
- **The sun's color:** warm when it is low, pale at noon, blue-green underwater, where they sway with the waves.
- **Use the sun's shadow maps** to find where the air is lit, so shafts are right from every direction, also when the sun is off screen.
- **The cheap version** smears bright sky outward from the sun on the screen. It works only while the sun is in view, so fade it out before the sun reaches the edge, and never let it shine through walls or objects in front.
- **Draw at half resolution or less,** with a little noise smoothed over several frames, and keep edges clean against trees and walls.

## 14. FFT water makes real waves

A fast Fourier transform (FFT) adds up thousands of waves of every size, as in a real sea. Use it for open sea and large lakes. Ponds, puddles and rivers use normal maps or a fluid simulation.

- **The wind decides.** Wind speed and direction set the height, length and direction of the waves, and match the clouds, trees and flags.
- **Hide the repeat.** Layer two to four wave patches of different sizes that don't divide evenly into each other, so no pattern shows from high up.
- **Sharp crests, wide troughs.** Push the waves sideways as well as up, but never so far that they fold through themselves.
- **Foam where waves break:** it appears on folding crests, stretches and fades slowly. Add more at shores, rocks and hulls.
- **Calmer near land.** Waves get lower and turn toward the beach in shallow water.
- **Boats float on the same waves the player sees.** Wave height is the same at every quality level and, in multiplayer, for everyone.
- **Ripples go on top.** The FFT makes the wind's waves. Hulls, swimmers, bullets and rain add their own rings and wakes to the same surface (see [16](#16-fluid-and-ripple-simulation)).
- **Light comes through the crests.** Thin wave tops glow green or blue against the sun, troughs are darker, and the sun leaves a broken path of glints, not one smooth streak.
- **Fit the size of the water.** A lake has short, low waves, because the wind has less room to build them. Only open sea has long swell, which can come from another direction than today's wind.
- **Weather changes it slowly.** Waves build and settle over minutes, with more foam and spray as the wind rises. None jumps to a new state.
- **It works at the waterline and below.** The camera crosses the surface cleanly, and from underneath the same waves bend the light.
- **Know the cost.** Waves are computed on the graphics card each frame, at 256 by 256 points per patch to start with, and 128 on weak devices. Where that is too much, add up a few dozen simple waves, or play a recorded loop, with the same wind and height.
- **Detail near the camera only.** The surface is finest close by and coarser with distance, with no visible seams or corners on the waves. Far water keeps the shine and color and drops the shape, with no shimmer at the horizon.

## 15. Ray-traced water

Ray tracing follows light as it bounces off the water and bends into it, including things off the screen.

- **An extra for fast hardware, never required.** The water looks right without it, using the fallback below.
- **Use it where water is a main part of the view:** a clear pool, a harbor, a flooded street at night.
- **Reflections and what is below.** At low angles the water mirrors the scene. Looking down, the player sees the bottom, bent and shifted.
- **Water colors with depth.** It takes away red first, so deep water turns blue or green, and mud or algae cloud it.
- **Light patterns on the bottom** (caustics) move with the waves, only in shallow, sunlit water.
- **No noise or trails** while the water or the camera moves.
- **Fall back in order:** a planar reflection for flat water, then screen reflections, then a probe or the sky. Use one method per surface, never two at once.

## 16. Fluid and ripple simulation

Water, smoke, fire and mud that flow and react, instead of playing the same animation.

- **Simulate only what the player touches or watches closely.** For the rest, record a simulation ahead of time and play it back.
- **Use the cheapest kind that works:**
  - Ripples, wakes and flooding: a flat grid of water heights.
  - Splashes and pouring: particles, or particles on top of the grid.
  - Smoke and fire up close: a small 3D grid around the source.
- **It reacts.** Water parts around legs and hulls and pushes light things along. Smoke swirls behind a moving car and blows with the wind.
- **It weighs what it should.** Water falls fast and splashes, mud and lava ooze. Big water moves slower than small water.
- **It keeps its amount.** Water doesn't vanish or grow, and doesn't leak through walls or the floor.
- **Keep it in a small area** near the player, with a fixed limit, and blend its edges into the simple water or smoke around it.
- **It never explodes.** It stays steady at low frame rates and with fast objects.
- If the flow affects play, everyone gets the same result at every quality level.

### Liquids pour, splash and flow

- **Falling water breaks up.** A stream leaves smooth, thins as it speeds up, then splits into ropes, drops and mist. A waterfall is mostly white by the bottom.
- **A splash has parts:** a thin crown or sheet, drops thrown from its rim, then rings, foam and bubbles. Its size and direction come from what hit, how fast and at what angle.
- **Liquid finds its level.** It runs downhill, fills hollows, spills over the lowest edge and settles flat. In a glass, tank or boat it tilts and sloshes as the container moves, and stays level when the container is still.
- **Thickness changes everything.** Water is quick and breaks into drops. Oil slides in a smooth sheet. Honey and lava fold and coil. Blood is a little thicker than water. Mud holds its shape until pushed.
- **It looks like one liquid.** Blend particles into a single smooth surface that reflects and bends light. Separate balls or blobs never show. Thin parts are clear, deep parts take on color, and broken water turns white with foam.
- **It wets what it touches.** Surfaces turn darker and shinier, drips run down and hang from edges, puddles stay in the low spots, and all of it dries slowly.
- **Flow goes around things.** Water piles up in front of a rock, leaves a calm patch behind it, and speeds up through a gap.
- **Hand over cleanly.** When simulated water lands in a pool or river, it becomes ripples and foam there, with no pop or visible border.
- **When the frame rate drops,** use fewer, larger particles and a smaller area, then a recorded simulation. The splash still happens every time.

### Ripples answer every touch

Anything that touches water sends out rings. It is the cheapest simulation here, and still water looks like glass without it.

- **Everything makes them:** feet, hands, wheels, boats, bullets, thrown things, falling leaves, fish and rain. Nothing enters, leaves or moves through water without a ripple.
- **The cause sets the size.** A raindrop makes small, quick rings. A heavy object makes a splash and a few tall waves. Something moving leaves a V-shaped wake, and something still makes none.
- **Simulate them on a flat grid of heights** that follows the player, 10 to 30 m across. Each frame, every point is pulled toward its neighbors and loses a little height, so rings spread, cross and fade by themselves.
- **They spread, cross and bounce.** Rings pass through each other, come back from walls, rocks and the shore, and go around what stands in the water.
- **They fade naturally,** within a few seconds in a puddle and longer in a calm pond. None stops at the edge of the grid: fade them out before it.
- **They bend what is seen.** Ripples change the reflection, the view of the bottom and the light patterns on it. Close up, they move the surface itself and wet the edge.
- **On top of the water's own waves.** Add them to the wind waves or current. In a stream they drift with the flow, and in rough water small ones disappear.
- **Same speed at every frame rate.** Step the simulation at a fixed rate, and limit its strength so it never grows out of control.
- **Rain and distant water** use a repeating ripple texture with varied timing. Only what the player is near is simulated.
- **When the frame rate drops,** use a coarser grid, then expanding ring textures where things touch. Water never stops reacting.

## 17. Ray-marched clouds

The engine steps through the sky and adds up how thick the cloud is, so clouds have real depth.

- **Use them when the sky changes or the player gets close:** flying, high mountains, moving weather or time of day. Otherwise the HDRI sky already has clouds.
- **Real shapes.** Flat bases, puffy tops and wispy edges, from large noise with finer noise eating into it. Clouds of the same kind sit at the same height.
- **The kind fits the weather.** Small separate heaps on a fair day, a flat gray sheet for drizzle, tall dark towers for a storm, thin streaks high up. A weather map says where each kind is and how thick, and changes slowly.
- **Uneven cover.** Clouds gather in groups and streets with open sky between them, in many sizes. No even pattern, and no repeat from high up.
- **Lit by the sun.** At each step through the cloud, take a few more steps toward the sun to see how much light is left. That gives bright tops, darker bases and shaded sides, with red and orange at sunset.
- **Light scatters forward.** Edges near the sun shine like silver. Light also bounces around inside, so thick clouds are gray, not black, and the sky and ground tint their undersides.
- **They belong to the sky.** Distant clouds fade into the haze and sink toward the horizon with the curve of the earth. They hide the sun, moon and stars, and the sun dims as one passes over.
- **They show elsewhere:** in water and other reflections, in the soft light on the scene and in god rays.
- **They change the ground.** Their shadows move over the land, and an overcast sky dims the sun and softens shadows.
- **They drift and slowly change shape** with the same wind as the trees and waves.
- **Flying through one** is white and close, with shreds passing by, and the view fades in and out smoothly. Mountains and aircraft go into clouds with no hard line.
- **Make them cheap.** Start with about 64 steps toward the horizon and fewer straight up, and stop once the cloud is solid. Draw them at a half or a quarter of the resolution, spread the work over several frames, and take long steps through empty air. They still show no noise, stripes, or trails when the camera turns.
- On devices that can't hold the frame rate, use an HDRI sky or flat cloud layers with the same weather.

## 18. Smoke has body

Smoke is a cloud with thickness, not a gray picture that faces the camera.

- **The source decides how it looks:**

| Source | Smoke |
|---|---|
| Burning oil, rubber, fuel | Thick, black, rolling |
| Wood, grass | Gray to white, thinner, drifting |
| Damp leaves, a fire just put out | Dense and white |
| Gunfire | A small pale puff, gone in a second or two |
| Tires | White, low, thrown backward |
| Explosion | A bright flash, a fireball for a moment, then dark smoke that rises and thins, with dust along the ground |

- **Steam isn't smoke.** It is white, starts just above the source and soon disappears.
- **It moves in stages.** It leaves fast and dense, rolls and curls, then slows, widens, thins out and bends with the wind. Hot smoke climbs. Cold smoke and dust sink and spread.
- **Detail at every size.** Large billows carry smaller curls, and the edges are torn and wispy. One soft round blob repeated isn't smoke.
- **Light goes into it.** The side toward the sun is bright and the far side dark, thin edges glow when lit from behind, and fire lights it orange from inside. Thick smoke casts a shadow.
- **It fills space.** It hides what is behind it by how thick it is, flows around walls and through doors, gathers under ceilings and leaves through openings. It never passes through a wall.
- **It reacts:** to wind, explosions, and things moving through it.
- **Use the cheapest kind that holds up.** Distant and small smoke: soft particles that play a recorded simulation, with normal maps or baked light directions so the light is right. Smoke the player walks through or looks at closely: a volume, or a small fluid simulation.
- **No tricks show.** No card edges, no hard line at the ground, no loop the eye can catch, no sudden end, and nothing turning with the camera.
- **Smoke that hides players** is equally thick for everyone at every quality level.

## 19. Particles

- **Everything has a cause.** Wheels throw up snow or dust, bullets chip stone, feet splash, fires send up embers, cold air shows breath. A few drift on their own, such as dust, pollen and falling snow.
- **Match the material:** splinters from wood, sparks from metal, powder from snow, clumps from mud.
- **Lit like the scene.** Smoke and dust get the scene's light and shadow. Only hot things glow.
- **They move like the real thing.** Sparks fall and bounce, heavy chips drop fast, dust hangs, snow drifts, and the wind carries all of it by its weight.
- **They hit things.** Sparks bounce off the floor, rain splashes where it lands and not under a roof, and nothing falls through the ground.
- **They leave something behind:** chips on the floor, a wet patch, dust on a surface, a scorch mark. Marks fade slowly, out of notice.
- **In layers.** One bullet hit is a flash, a few chips, a puff of dust and a mark, each with its own speed and lifetime.
- **Real size and number.** Dust in the air is barely visible and shows best against the light. A screen full of glowing specks looks like magic.
- **No two alike.** Vary size, turn, speed and lifetime. They fade in and out and never pop.
- **Soft edges.** No hard line where smoke meets the ground or a wall, and no visible flat squares, triangles or other polygons, also when an explosion fills the view.
- **Limit them.** Set a maximum, reuse them, and avoid many large see-through layers over each other, which cost the most. Fewer good ones beat many.

## 20. Motion blur

- **Like a camera's,** and short: about half a frame of movement, so 1/120 of a second at 60 fps.
- **Per object.** A spinning wheel or a passing car blurs along its own path. What the player follows or aims at stays sharp.
- **Never on** the UI, the crosshair, or the player's own hands and weapon. None after a camera cut or a teleport.
- **No smears** or halos around things that move in front of a sharp background.
- **The player can turn it off** in settings, since it makes some people sick.
- **First to go.** When the frame rate drops, blur is turned off before anything else. It never hides a low frame rate.

## 21. Camera aperture blur

A lens is sharp at one distance, and things nearer and farther blur little by little (depth of field). The wider the aperture, the stronger the blur.

- **Use it where a camera would be looking:** cutscenes, photo mode, menus with a 3D scene, kill cams and aiming down sights. In normal play everything stays sharp, or only the far distance and things touching the camera soften slightly. A player's eyes go anywhere on the screen, and the game can't know where.
- **Focus on what matters:** the speaker's eyes, the target, the thing being picked up. Focus moves smoothly, in about a quarter to half a second, and doesn't hunt back and forth.
- **Follow the lens.** Blur grows with a wider aperture (a lower f-number), a longer lens and a closer subject. A face in close-up has a soft background. A wide landscape is sharp throughout. Strong blur on a wide view makes the world look like a toy model.
- **Gradual.** Blur increases with distance from the focus, with no visible line where it starts.
- **Lights become soft round discs,** brighter than what is around them. Keep them round, without straight sides, and blur before tone mapping, so bright points stay bright.
- **Clean edges.** A sharp object has no blurry halo, and the background doesn't bleed over it. Something blurred close to the camera spreads softly over what is behind it. Hair, leaves, glass and smoke blur at their own distance.
- **Never blur** the UI, the crosshair, subtitles, or an enemy, hazard or path the player needs to see.
- **The player can turn it off,** separately from motion blur.
- **Cut early.** With motion blur, it goes first when the frame rate drops. It never hides poor models or an empty background.

## 22. Color grade

- **Last.** Get light, materials and exposure right first, then grade the whole picture. A grade can't fix bad lighting.
- **Tone map first,** so bright skies and lamps keep detail instead of turning flat white.
- **One look for the game,** chosen from its reference images, with small changes for place, time and weather. Blend between them, never jump.
- **Small moves.** Slight contrast, slightly cooler shadows or warmer light. Skin, snow, grass and sky still look natural. No heavy orange and teal, no crushed blacks.
- **Play comes first.** Enemies, hazards and team colors stay easy to tell apart, also for colorblind players. The UI isn't graded.
- **It stays at every quality level.** A grade kept in one small lookup texture costs almost nothing.

## 23. Keep it fast

All of this still holds the frame rate in the Frame rate rule (`game-frame-rate.md`), which sets what is cut first: motion blur and aperture blur, then volumetric lighting and real-time ambient occlusion, then ray tracing, then how often particles, fluids, clouds, the ocean and reflections are updated. Noise, normal and roughness maps, baked light and shade, the sky, the sun's shadow and the color grade stay.

- **Bake noise that never changes** into textures ahead of time or while loading. Compute it every frame only for what moves or changes, and measure it on the slowest device.
- **Fade fine detail with distance.** Grain, sparkle and fine normals are gone before they get smaller than a pixel, where they would flicker. Large shapes stay.
- **Share maps.** A few tileable noise and detail maps, at different sizes and offsets, cover many materials.
- **Smooth far-off shine.** Shiny surfaces with fine normals sparkle and flicker in the distance, so raise their roughness as the normals fade.
- **Pack maps together:** roughness, metalness and ambient occlusion fit in one texture.
- **Limit tracks.** Set a maximum number, reuse the oldest and join them into long strips instead of many separate stamps.
- **Never several heavy effects at full quality at once.** Set a time budget for each, and lower the others when one fills the view.
- Tracks that matter to play, such as ones the player follows, show at every quality level.

## 24. Check

- Turn off the color textures and look at the surface in plain gray with a low light from one side. Snow still reads as snow, and tracks still read as pressed in.
- Move the light to the other side. The dents still look like dents.
- Walk along a brick wall and a cobbled street, looking at a low angle. The gaps shift and hide behind the high parts, with no slices, swimming or visible line where the effect ends.
- Make every color the same gray and move the light. Ice, rubber and snow can still be told apart by how they shine.
- Stand under a tree and look up toward the sun, then walk around to the sunny side. Leaves glow with dark veins from below, show their normal color from the front, and distant trees match.
- Put the sun behind a leaf, an ear and a snow edge. They glow, and a rock beside them doesn't.
- Turn off the sun. Trees, rocks and walls still have soft shade where they meet the ground.
- Put a chrome ball and a plain gray ball in the scene. The chrome one shows the same sky as the background, and the gray one is brightest on the sun's side.
- Walk and turn slowly in low sun with long shadows, then color each shadow zone to see where they meet. With the colors off, no line, crawling edge or sudden change shows, and a character's shadow touches their feet.
- Compare an object's shadow near its base and far from it, and its reflection where it touches the surface.
- Turn off motion blur, aperture blur, volumetric lighting and the color grade. The scene still looks real without them.
- Walk past water, glass, a wet street and a car while turning the camera. Reflections stay in place, don't cut off at the screen edge, and show the room or street they are in.
- Stand by a mirror, a puddle and a car. Walk past, drive a vehicle by, switch a lamp off and change the time of day. Every change shows in all three.
- Wade, run, stop, throw a stone and fire into still water, next to a wall. Rings match each cause, bounce, bend the reflection and fade, with no square edge.
- Pour, spill and splash water onto a floor, down steps and into a pool. It breaks up, runs downhill, wets the surface and settles, with no blobs, leaks or sudden end.
- Watch smoke from its start until it is gone, with the sun in front and behind, and walk through it. It has a bright and a dark side, no flat cards and no visible loop.
- Pull focus from near to far on a scene with lights and hair. Edges stay clean, lights are round, and text stays sharp.
- Circle the nearest models with the light low. No gaps, paper-thin parts, shading smears or clean lines where they meet the ground.
- Look at the outlines of the nearest models against the sky. No corners show on round things.
- Record every explosion, impact and breaking object, and step through it frame by frame, up close and at the lowest quality level. No frame shows a polygonal shape.
- Turn off every direct light's own contribution and look at the bounced light alone. It is brightest near sunlit surfaces, carries their color, and fades into the corners.
- Walk a character from sun into a room and past a colored wall. The light on them changes smoothly to match.
- Look through trees at a low sun in mist, then turn until the sun is off screen. Shafts stay lined up with the gaps and the patches of light below, with no stripes, and disappear when the mist does.
- Stand in fog at night with a street light, a car's headlights and a fire. Each has its own shape and color, a person walking through cuts the beams, and nothing glows through a wall.
- Close a door on a lit room. The room beyond goes dark, with no light through the walls.
- Raise the wind from calm to storm, and put the camera at the waterline. Waves grow smoothly, a boat rides them, its wake shows on top, and crests glow against the sun.
- Watch the clouds speed through a day, from clear to storm, then look from below, from above and from inside one. Shapes stay natural, shadows cross the land with them, and no stripes, noise or repeats show.
- Look at the sea from high up and along the horizon: no repeats and no shimmer. A floating object sits on the waves.
- Generate many worlds by code and check that each can be finished. Look at a dozen from above and walk through a few: rivers run downhill, zones blend, and no rows, seams or repeats show.
- Run the heaviest scene on the slowest device with the cheaper versions on. It still looks real.
- Look at it up close, at normal play distance and from far above: no plain areas, repeats or flicker.
- Put it next to a photo of the real material.
- Hold it against "The expected level" in the Realism techniques rule, point by point, and against any game or picture the person named as their standard.
