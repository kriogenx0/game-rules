# Realism techniques

Applies to games whose recorded art style is realistic, 3D or 2D. Other styles use only what fits their look. The HDRI sky, planar reflections and volumetric light are for 3D games.

**A plain surface never ships, and nothing looks pasted onto the scene.** A flat white plane looks like a sheet of paper. Add noise and it becomes snow.

| Technique | What it does |
|---|---|
| 1. Noise | Turns a flat color into a material: white paper becomes snow |
| 2. Normal maps | Give flat surfaces depth: tire tracks look pressed in |
| 3. Roughness maps | Decide what shines: ice does, rubber doesn't |
| 4. Subsurface scattering | Lets light into skin, snow, leaves and wax, so they glow softly instead of looking like plastic |
| 5. Ambient occlusion | Darkens what the open sky can't reach: shade under trees |
| 6. HDRI sky | Lights the scene and gives shiny things something to reflect |
| 7. Soft shadows | Blur with distance, the way real ones do |
| 8. Planar reflections | Show the scene in still water, ice and mirrors |
| 9. Volumetric light | Makes light visible in mist, dust and smoke |
| 10. Particles | Fill the air and answer what happens: dust, snow, sparks |
| 11. Motion blur | Smooths fast movement |
| 12. Color grade | Ties the whole picture together |

Get them right in this order. Later ones can't hide what earlier ones lack.

## 1. Noise turns a color into a material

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

## 2. Normal maps give it depth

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

## 3. Roughness maps decide what shines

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

## 4. Subsurface scattering lets light in

Light goes a little way into some materials, spreads, and comes out again nearby.

- **Use it on** skin, snow, ice, leaves, wax, marble, milk, fruit and thin cloth. Never on metal, brick, dry wood or rubber.
- **Thin parts glow when lit from behind:** ears and fingers turn red, leaves turn a brighter yellow-green, snow edges and ice turn blue. A map of thickness says where; thick parts don't glow.
- **It softens the light, not the surface.** The line between light and shade blurs, with a hint of red on skin. Pores, grain and highlights stay sharp.
- **Real distances.** Light spreads millimetres in skin and centimetres in snow and ice. Too far and everything looks like wax.
- **It needs light.** Nothing glows in the dark or in full shadow.
- **Pay for it where it shows.** Faces and hands close to the camera get the full version. Leaves, snow and distant characters get a cheap one: a softer light falloff and a glow from behind. When the frame rate drops, use the cheap one everywhere before turning it off.

## 5. Ambient occlusion shades what is covered

Light comes from the whole sky, not only the sun. Where something blocks the sky, it is darker, even on a cloudy day.

- **Shade under trees.** The ground is darkest around the trunk and under the thickest leaves, and fades out softly past the edge of the branches. Leaves deep inside the tree are darker than the outer ones.
- **Shade where things meet.** Under bushes, rocks, cars and eaves, in corners, and where a wall meets the ground. Without it, things look like they float.
- **It isn't the shadow.** The sun's shadow points away from the sun and has a shape. This shade stays under the object and has no clear edge. A tree in sunlight has both.
- **It darkens sky and bounced light only,** not direct sunlight or things that glow. Don't paint it into the color texture.
- **Keep it soft.** No black outlines or dark halos around objects.
- **Build it in.** Bake it for things that don't move, and into each tree's own model. Put a soft dark patch on the ground under trees and moving objects. These cost almost nothing, so they stay when real-time ambient occlusion is turned off for the frame rate, and the shade under trees never disappears.

## 6. An HDRI sky lights the scene

An HDRI is a photo of a whole sky that keeps how bright each part really is.

- **One sky does three jobs:** the background, the soft light on everything, and what shiny things reflect. Never show one sky and light with another.
- **Add a separate light for the sun,** because the sky alone doesn't cast sharp shadows. Match its direction, color and strength to the sun in the picture.
- **Count the sun once.** Use a sky with the sun removed or its brightness limited for the soft light, or everything is lit twice.
- **Use a true HDR file** (`.hdr` or `.exr`), loaded as linear data and shown with tone mapping. A normal photo loses the bright sun, so the light comes out flat and gray.
- **Fit the place:** the right weather, time and season, a level horizon, and no buildings or trees in the picture that don't belong. Hide its lower half with real ground.
- **Sharp to look at, small to light with.** The visible sky shows no blur or blocks. The copy used for lighting can be tiny, with blurrier versions made for rougher surfaces.
- **Change it with the world.** If time or weather changes, blend between skies, or use a computed sky, and move the sun with it.
- **Indoors** the sky lights only through openings. Rooms use their own reflection probes, so a closed room never reflects open sky.

## 7. Soft shadows

- **Sharp where they touch, softer farther away.** A trunk's shadow is crisp at its base, and the shadow of high branches is blurred. In clear sun the blurred edge grows about 1 cm for each metre between the object and the ground.
- **The light sets the softness.** Clear sun gives fairly sharp shadows, a hazy sun or a large lamp softer ones, and an overcast sky almost none, only ambient occlusion.
- **Never black.** Sky light fills them, so outdoors they are a little blue and still show the ground's detail.
- **Leaves let light through.** Shadows under trees have gaps and patches of sun, and move with the branches.
- **No flaws:** no jagged or crawling edges, stripes on lit surfaces, gaps between an object and its shadow, or visible line where shadow quality changes.
- **When only one softness is affordable,** use a small, even blur and keep the dark patch where things touch the ground.

## 8. Planar reflections

A planar reflection draws the scene again, mirrored, so a flat surface shows exactly what is above it.

- **Use one where the player will notice:** still water, smooth ice, a mirror, a polished floor. The surface must be flat and large in view.
- **Not for** rough, curved or small surfaces, or distant water. Those use the sky or a reflection probe.
- **One at a time.** It can cost as much as drawing the scene twice. If several are in view, the most noticeable gets it.
- **Break it up.** Ripples, scratches and roughness bend and blur it, frost and snow hide it, and only a true mirror is perfect.
- **Stronger at low angles.** Looking straight down, the player sees into water or ice. Looking across, they see the reflection.
- **It lines up.** Things meet their reflection where they touch the surface, and nothing below the surface shows in it.
- **Draw less in it:** a lower resolution, simpler models, and no small clutter, screen effects or other reflections. Draw nothing when the surface is out of view.
- **When the frame rate drops,** update it every second to fourth frame at a lower resolution before removing it, as the Frame rate rule says. Then fall back to a probe or the sky, never to a surface with no reflection. A mirror that matters to play always works.

## 9. Volumetric light

Beams through trees, windows and doors, and the glow around a street light in fog.

- **Only when the air holds something:** mist, dust, smoke, rain or underwater. Clear air shows no beams.
- **From real lights.** Beams line up with the sun or lamp, start at the opening, and are broken by whatever blocks the light.
- **Strongest looking toward the light,** faint from the side or behind.
- **Keep it subtle.** The player still sees enemies, hazards and the path through it.
- **Uneven and moving.** Noise varies the mist, which drifts slowly. No stripes, blocks or flicker.
- It is an early cut when the frame rate drops. Plain distance fog stays.

## 10. Particles

- **Everything has a cause.** Wheels throw up snow or dust, bullets chip stone, feet splash, fires send up embers, cold air shows breath. A few drift on their own, such as dust, pollen and falling snow.
- **Match the material:** splinters from wood, sparks from metal, powder from snow, clumps from mud.
- **Lit like the scene.** Smoke and dust get the scene's light and shadow. Only hot things glow.
- **They move like the real thing.** Sparks fall and bounce, smoke rises and spreads, snow drifts, and all of it follows the wind.
- **No two alike.** Vary size, turn, speed and lifetime. They fade in and out and never pop.
- **Soft edges.** No hard line where smoke meets the ground or a wall, and no visible flat squares.
- **Limit them.** Set a maximum, reuse them, and avoid many large see-through layers over each other, which cost the most. Fewer good ones beat many.

## 11. Motion blur

- **Like a camera's,** and short: about half a frame of movement, so 1/120 of a second at 60 fps.
- **Per object.** A spinning wheel or a passing car blurs along its own path. What the player follows or aims at stays sharp.
- **Never on** the UI, the crosshair, or the player's own hands and weapon. None after a camera cut or a teleport.
- **No smears** or halos around things that move in front of a sharp background.
- **The player can turn it off** in settings, since it makes some people sick.
- **First to go.** When the frame rate drops, blur is turned off before anything else. It never hides a low frame rate.

## 12. Color grade

- **Last.** Get light, materials and exposure right first, then grade the whole picture. A grade can't fix bad lighting.
- **Tone map first,** so bright skies and lamps keep detail instead of turning flat white.
- **One look for the game,** chosen from its reference images, with small changes for place, time and weather. Blend between them, never jump.
- **Small moves.** Slight contrast, slightly cooler shadows or warmer light. Skin, snow, grass and sky still look natural. No heavy orange and teal, no crushed blacks.
- **Play comes first.** Enemies, hazards and team colors stay easy to tell apart, also for colorblind players. The UI isn't graded.
- **It stays at every quality level.** A grade kept in one small lookup texture costs almost nothing.

## 13. Keep it fast

All of this still holds the frame rate in [Frame rate](game-frame-rate.md), which sets what is cut first: motion blur, then volumetric light and real-time ambient occlusion, then how often particles and reflections are drawn. Noise, normal and roughness maps, baked shade, the sky, the sun's shadow and the color grade stay.

- **Bake noise that never changes** into textures ahead of time or while loading. Compute it every frame only for what moves or changes, and measure it on the slowest device.
- **Fade fine detail with distance.** Grain, sparkle and fine normals are gone before they get smaller than a pixel, where they would flicker. Large shapes stay.
- **Share maps.** A few tileable noise and detail maps, at different sizes and offsets, cover many materials.
- **Smooth far-off shine.** Shiny surfaces with fine normals sparkle and flicker in the distance, so raise their roughness as the normals fade.
- **Pack maps together:** roughness, metalness and ambient occlusion fit in one texture.
- **Limit tracks.** Set a maximum number, reuse the oldest and join them into long strips instead of many separate stamps.
- Tracks that matter to play, such as ones the player follows, show at every quality level.

## 14. Check

- Turn off the color textures and look at the surface in plain gray with a low light from one side. Snow still reads as snow, and tracks still read as pressed in.
- Move the light to the other side. The dents still look like dents.
- Make every color the same gray and move the light. Ice, rubber and snow can still be told apart by how they shine.
- Put the sun behind a leaf, an ear and a snow edge. They glow, and a rock beside them doesn't.
- Turn off the sun. Trees, rocks and walls still have soft shade where they meet the ground.
- Put a chrome ball and a plain gray ball in the scene. The chrome one shows the same sky as the background, and the gray one is brightest on the sun's side.
- Compare an object's shadow near its base and far from it, and its reflection where it touches the surface.
- Turn off motion blur, volumetric light and the color grade. The scene still looks real without them.
- Look at it up close, at normal play distance and from far above: no plain areas, repeats or flicker.
- Put it next to a photo of the real material.
