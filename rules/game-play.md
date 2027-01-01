# Play and feel

Applies to every game.

- Input feels immediate. The game responds to an input on the next frame it can, and input-to-screen latency stays under 100ms. Never drop or queue inputs so the player acts late.
- Every action gives feedback the player can see or hear: a hit, a pickup, damage, a blocked move, a failed action.
- Controls can be remapped, and the game supports keyboard and mouse, game controllers and touch where its platforms have them. On-screen prompts match the device the player is using.
- The game stays above 60 fps with no stutters during play. [Frame rate](game-frame-rate.md) says how, and what to cut first when it drops. Loading, streaming and shader compilation happen out of the player's way.
- Simulation runs on a fixed timestep, so speed, physics and difficulty don't change with frame rate.
- **Every unit takes time to turn, even a fast one.** People, monsters, creatures, animals and anything else that moves by itself turn through the angles in between and never snap to a new direction.
  - Give each kind of unit its own turn speed, in degrees per second, so a bigger turn takes longer. Small and quick units turn fast; big and heavy ones turn slowly.
  - The turn is visible even at its fastest: several frames, not one. In a 2D game with drawn directions, show the frames in between, or a short turn frame when a sprite flips.
  - This holds in every state: chasing, aiming, attacking, fleeing, being hit and following a path. A unit doesn't attack toward a side it hasn't turned to yet.
  - The player's character turns quickly but still turns. The turn starts on the press, so input feels immediate, and in first person the view follows the player's aim directly while the body catches up.
  - Only spawning, teleporting and cuts in a cutscene may set a direction at once.
- **There are no invisible borders. None, in any game, with no exceptions.** Nothing stops, slows, pushes back, turns around, teleports, hurts or kills the player at a line they can't see.
  - Whatever limits where the player can go is a visible thing in the world that would really stop them: a cliff, tall rocks, a wall, a fence too high to climb, a locked door. If it looks like they could get past it, they can.
  - This holds everywhere: the edge of the map, unfinished areas, mission areas, boss fights, areas that open later, vehicles and flying. A message, a fade to black or a countdown to turn back doesn't make an invisible border allowed.
  - A level that ends in open ground isn't finished. Build the barrier, or let the player keep going.
  - In a 2D game, the edge of the screen is not a border by itself. Draw what stops the player there, or let them go on or wrap around.
- Progress is never lost: the game saves automatically at sensible points, saves are written so a crash or power loss mid-save can't corrupt them, and quitting keeps the player's place.
- Every game has a pause menu, opened with Escape on a keyboard, the Start or Menu button on a controller, and an on-screen pause button on touch screens.
  - In a single-player game, pausing stops the game: everything that moves or can hurt the player stops until they resume.
  - Leaving a single-player game opens the pause menu by itself: switching tab, window or app, locking the screen, or anything else that takes the game out of focus. Sound stops, held inputs are released and progress is saved, since the game may be closed while away. Coming back shows the pause menu, and play continues only when the player resumes.
  - In a multiplayer game, the pause menu opens but the game keeps running for everyone, including the player who opened it. Make that clear in the menu.
  - The pause menu always lets the player quit the game, in single-player and multiplayer. Quitting saves first; if anything would still be lost, or leaving a match has a penalty, the menu says so and asks to confirm.
  - In a multiplayer game, quitting leaves the match and everyone else keeps playing. If the player is the host and leaving ends the match, the menu says so first.
  - Where a game can't close itself, such as in a browser or on a phone, quitting goes to the title screen.
  - The pause menu has a Controls button, unless the controls are too simple to need explaining. It opens the full list, where the player can also remap them; the pause menu itself doesn't spell them out.
  - The controls shown are the ones for the device the player is using: touch gestures and on-screen buttons on a phone or tablet, keys and mouse on a computer, and that controller's own button names and icons on a gamepad. If the player switches device, the list and any on-screen prompts switch too.
- Settings for graphics, audio, controls, subtitles and accessibility are reachable from the pause menu.
- Accessibility: subtitles with speaker names, adjustable text size, colorblind-safe cues (never color alone), options to reduce camera shake, flashing and motion blur, and difficulty or assist options where the game has challenge.
- The player always knows what to do next and why they failed. Teach mechanics by play rather than walls of text.
