# Frame rate

Applies to every game. Steps about models, shadows and lights are for 3D games.

**The game stays above 60 fps, with no stutters, on the slowest device it supports.** Each frame has 16.7 ms for everything: game code, physics and drawing. Aim for 14 ms, so a busy moment doesn't go over.

## 1. Measure

- Profile before changing anything, to learn what is slow: the graphics card, the game code or memory. Fix that; cutting graphics doesn't help slow code.
- Measure the busiest scenes on the weakest supported device, and again after adding models, effects or units. On a phone, play for at least 10 minutes, since phones slow down as they heat up.
- Look at the slowest frames, not only the average. One long frame is a stutter.
- Change one thing at a time. Undo a change that costs looks and gains nothing.

## 2. Build it fast

Every game does these from the start, because the player can't see a difference.

- **Draw repeats together:** grass, trees, rocks and other copies are drawn as instances, or as batched sprites in 2D.
- **Draw in fewer calls:** merge objects that never move, and share materials and texture atlases.
- **Skip what can't be seen:** anything off screen, behind walls or fully hidden by fog. Nothing visibly pops in, and shadows cast into view stay.
- **Shrink textures:** compress them for the graphics card, use mipmaps, and match their size to how large they appear.
- **Bake light:** lights and shadows that never change are baked. Only a few lights near the player are real-time.
- **Keep physics simple:** collide with simple shapes that still match what is visible, and let objects at rest sleep.
- **Update distant things less often:** animation, physics and AI of faraway units, except anything that can affect the player.
- **Avoid stutters:** reuse bullets and effects instead of creating them during play, and load areas in the background (see [Background loading](game-loading.md)).
- **Cap what is active at once:** set a limit on units, loose objects and effects that the slowest device can hold. The limit on units is the same at every quality level.
- **Don't draw more than the screen shows:** never render faster than its refresh rate, and render less in menus and while paused. This saves heat and battery.

## 3. When the frame rate drops

Work down this list and stop once the frame rate holds. What players miss least goes first.

1. **Turn off screen effects**, in this order:
   1. Blur: motion blur, depth of field and blurred menu backgrounds.
   2. Film grain, lens flare, color fringing and dark corners.
   3. Screen-space reflections. A simpler one stays, such as an environment map.
   4. Volumetric fog and light shafts. Plain distance fog stays.
   5. Real-time ambient occlusion. Baked shading stays.
   6. Bloom: lower its resolution before turning it off.
2. **Render smoke, fire, water, clouds and reflections less**, before removing any. First swap ray-traced water, reflections and shadows for the simpler kind. Then update them every second to fourth frame, not all on the same one, with fewer particles and see-through layers and at a lower resolution. They still look smooth and stay in place as the camera turns.
3. **Use low polygon versions of low priority models:** grass, trees, bushes, rocks and small clutter.
4. **Shrink the high polygon area:** bring in the distance around the camera within which models have full detail.
5. **Use lower polygon versions of distant models**, simpler the farther away they are. The farthest trees and buildings become flat images.
6. **Cut shadows and lights:** baked bounced light instead of live, fewer real-time lights, smaller shadow maps, and shadows only from nearby objects. The sun's shadow stays, and objects still look like they rest on the ground.
7. **Lower the render resolution** a little at a time. Text and UI stay sharp. On phones with very sharp screens, cap it from the start.

## 4. Never cut

- **Anything that affects play.** Enemies, hazards, cover, hit feedback and collisions are the same at every quality level.
- **What the player looks at most:** their own character, what they hold, characters nearby and anything they aim at or use.
- **The look.** A simpler model keeps its outline, textures and colors, and the player doesn't notice the switch. Low polygon versions are for speed; they aren't an art style. In a realistic game, no version ever shows visible polygons, at any quality level (see [Realism techniques](game-realism-techniques.md)); if one would, cut something else.

## 5. Adjust automatically

- If the frame rate stays low for a few seconds, the game moves one step down the list by itself.
- It moves back up slowly, only after the frame rate has held with time to spare, so quality doesn't flicker.
- The settings have a quality choice, with automatic as the default. The game never overrides a level the player picked.
