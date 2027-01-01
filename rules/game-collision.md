# 3D collision

Applies to every 3D game, realistic or stylized.

## No clipping

- Characters, objects and the camera never pass partly into walls, floors, ceilings, terrain or each other.
- Collision shapes match the visible geometry closely enough that nothing visibly sinks in or floats above a surface. Feet rest on the ground, held items stay in hands, and objects resting on a table sit on its top.
- Animations, equipment and clothing don't poke through a character's own body or through what it touches. Long items (weapons, capes, hair) collide with or are shaped to avoid the body and nearby walls.
- The camera never shows the inside of a wall or a character. It pulls in, slides along the obstacle or fades what's in the way instead.
- Fast-moving objects use continuous collision detection so they can't tunnel through thin walls between frames.

## No invisible barriers

**No invisible borders, walls or barriers, with no exceptions.** [Play and feel](game-play.md) has the full rule; in 3D it also means:

- Anything that blocks movement looks like it would: a wall, fence, cliff, tall rocks, railing, a closed door, or foliage too dense to push through.
- A region the player can see but can't enter is bounded by something visible and believable, such as tall rocks or a cliff, never an invisible wall in open space.
- Collision covers what's visible and nothing more. A small rock, a low step or a gap that looks passable is passable; a doorway that looks open is open. A simplified collision shape stays within what it stands for and never blocks the space around or above it.
- Level edges are hidden by the world itself (terrain, buildings, water), never by an unexplained stop. Water is an edge only if something visible in it stops the player, such as a current that sweeps them back or cliffs on the far side.
- Before shipping, walk, jump, climb, swim and drive along the whole edge of every level, and into every gap. Every place the player is stopped shows what stopped them.

## No traveling through objects

- Characters, projectiles, vehicles and physics objects never pass through solid objects, including thin ones such as doors, fences and floors.
- Passing through is allowed only when the design intends it, such as a ghost, a portal or a scripted transition, and then it is shown clearly as intended.
- Spawning, teleporting and respawning never place anything inside another object. If a spot is blocked, move to the nearest clear spot.
- Physics objects that end up overlapping are pushed apart smoothly, never launched or left stuck.
- Tests cover collision at the edges where it usually fails: corners, slopes, stairs, moving platforms, high speeds and low frame rates.
