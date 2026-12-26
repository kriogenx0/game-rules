# Frame rate

Applies to every game. The parts about models, polygons and shadows are for 3D games; the rest holds for 2D games too.

**The game stays above 60 fps**, with no stutters during play, on the slowest device it supports. On a screen that caps the rate at 60, each frame takes less than 16 ms to make.

## Measure first

- Find out what is slow before changing anything: the graphics card, the game code or memory. Use the engine's or browser's profiler rather than guessing.
- Measure on the weakest device the game supports, in the busiest scenes, after a few minutes of play. Measure again after adding models, effects or units.
- Change one thing at a time and measure after each. Undo a change that costs looks and gains nothing.

## Build for speed from the start

These cost little or nothing in looks, so every game does them where they apply, before the frame rate drops.

- **Draw repeats together.** Grass, trees, rocks and other repeated objects are drawn as instances (sprites in a batch), so thousands cost about as much as a few.
- **Skip what can't be seen.** Don't draw objects that are off screen, behind walls or fully hidden by distance fog. Nothing visibly pops in or out, and an object just off screen still casts the shadow the player can see.
- **Shrink textures.** Compress them for the graphics card, use mipmaps, and use smaller sizes for small or distant objects.
- **Avoid stutters.** Reuse bullets, effects and other short-lived objects instead of creating new ones during play. Load areas in the background before the player reaches them.
- **Update distant things less often.** Animation, physics and AI of faraway units run at a lower rate, and return to the full rate before the player could notice. Anything that can affect the player keeps the full rate, and results don't change with frame rate.

## When the frame rate drops

Take these steps in order, and stop once the frame rate holds. Steps 3 to 5 are for 3D games.

1. **Turn off screen effects**, one at a time, in this order. They are quick to turn off and missed less than anything in the world itself:
   1. Blur: motion blur, depth of field and blurred backgrounds behind menus.
   2. Film grain, lens flare, color fringing (chromatic aberration) and darkened corners (vignette).
   3. Screen-space reflections. Render them at a lower resolution first, then turn them off. Shiny surfaces and water keep a simpler reflection, such as an environment map.
   4. Volumetric fog and light shafts. Plain distance fog stays, so depth still reads and the edge of the world stays hidden.
   5. Real-time ambient occlusion. The shading baked into materials and levels stays.
   6. Glow around bright lights (bloom): lower its resolution first, and turn it off last.
2. **Render smoke, fire, water and reflections less.** Reduce them before removing any:
   - Render them less often. Mirror and water reflections, and the animation of smoke, fire and waves, can update every second to fourth frame, less often when far away. Spread the updates out so they don't all land on the same frame.
   - Use fewer, smaller see-through layers and fewer particles, especially on phones. Layered leaves count too.
   - Render them at a lower resolution, and leave small or distant objects out of reflections.
   - They still move smoothly and stay in place as the camera turns. If one visibly stutters or lags, update it more often and cut its layers or resolution instead.
3. **Make low polygon versions of low priority models.** These are the ones the player rarely looks at closely and that appear in large numbers: usually grass, trees, bushes, rocks and small clutter.
4. **Shrink the high polygon area.** Bring in the distance around the camera within which models use their full detail.
5. **Make lower polygon versions of distant models**, with fewer polygons the farther away they are. The most distant trees and buildings become flat images of themselves.

If that isn't enough, or measuring shows polygons aren't the main cost, continue with these, starting with the one that matches what is slow:

6. **Lower the render resolution** slightly, and cap it on phones with very sharp screens. Text and UI stay at full resolution.
7. **Cut shadows.** Only nearby objects cast real-time shadows, shadow maps get smaller, and things that never move use baked shadows. Objects still look like they rest on the ground.

If the game code is the slow part, none of these help: fix the code, and update distant things less often.

## Keep the look

- Keep full detail on what the player looks at most: their own character and what they hold, nearby characters, and anything they aim at or use.
- A simpler version keeps the model's outline, textures and colors, and the switch between versions isn't noticeable. These versions keep a detailed game fast; they don't make low poly an art style.
- Lower quality never changes how the game plays. Enemies, hazards and cover are as visible, and collisions the same, at every setting.

## Adjust automatically

- When the frame rate stays low for a few seconds, the game steps quality down one level by itself, following the order above.
- It steps back up slowly, only after the frame rate has held with room to spare, so quality doesn't flicker between two levels.
- The player can choose the quality in the settings, and the game doesn't override that choice.
