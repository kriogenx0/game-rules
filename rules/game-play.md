# Play and feel

Applies to every game.

- Input feels immediate. The game responds to an input on the next frame it can, and input-to-screen latency stays under 100ms. Never drop or queue inputs so the player acts late.
- Every action gives feedback the player can see or hear: a hit, a pickup, damage, a blocked move, a failed action.
- Controls can be remapped, and the game supports keyboard and mouse, game controllers and touch where its platforms have them. On-screen prompts match the device the player is using.
- The frame rate stays steady at the target (at least 60 fps on the target hardware, or 30 fps for a deliberately cinematic game) with no stutters during play. Loading, streaming and shader compilation happen out of the player's way.
- Simulation runs on a fixed timestep, so speed, physics and difficulty don't change with frame rate.
- **Every unit takes time to turn, even a fast one.** People, monsters, creatures, animals and anything else that moves by itself turn through the angles in between and never snap to a new direction.
  - Give each kind of unit its own turn speed, in degrees per second, so a bigger turn takes longer. Small and quick units turn fast; big and heavy ones turn slowly.
  - The turn is visible even at its fastest: several frames, not one. In a 2D game with drawn directions, show the frames in between, or a short turn frame when a sprite flips.
  - This holds in every state: chasing, aiming, attacking, fleeing, being hit and following a path. A unit doesn't attack toward a side it hasn't turned to yet.
  - The player's character turns quickly but still turns. The turn starts on the press, so input feels immediate, and in first person the view follows the player's aim directly while the body catches up.
  - Only spawning, teleporting and cuts in a cutscene may set a direction at once.
- **Later levels give the player much less time.** In a game with levels, waves or rounds, the time to act shrinks clearly from early levels to late ones: shorter time limits, less warning before an attack, shorter gaps between waves.
  - The drop is big enough to feel, not a few percent. The last levels allow a fraction of what the first ones do.
  - Early levels leave room to learn. Shorten the time step by step, and never cut it in the same level that introduces something new.
  - Every level can still be finished: a skilled player has beaten it at its real speed, on each input device the game supports.
  - Keep the times in one table per game, so the curve is easy to see and adjust. Assist options can give time back.
- Progress is never lost: the game saves automatically at sensible points, saves are written so a crash or power loss mid-save can't corrupt them, and quitting keeps the player's place.
- Every game has a pause menu, opened with Escape on a keyboard, the Start or Menu button on a controller, and an on-screen pause button on touch screens.
  - In a single-player game, pausing stops the game: everything that moves or can hurt the player stops until they resume.
  - In a multiplayer game, the pause menu opens but the game keeps running for everyone, including the player who opened it. Make that clear in the menu.
  - The pause menu always lets the player quit the game, in single-player and multiplayer. Quitting saves first; if anything would still be lost, or leaving a match has a penalty, the menu says so and asks to confirm.
  - In a multiplayer game, quitting leaves the match and everyone else keeps playing. If the player is the host and leaving ends the match, the menu says so first.
  - Where a game can't close itself, such as in a browser or on a phone, quitting goes to the title screen.
  - The pause menu has a Controls button, unless the controls are too simple to need explaining. It opens the full list, where the player can also remap them; the pause menu itself doesn't spell them out.
  - The controls shown are the ones for the device the player is using: touch gestures and on-screen buttons on a phone or tablet, keys and mouse on a computer, and that controller's own button names and icons on a gamepad. If the player switches device, the list and any on-screen prompts switch too.
- Settings for graphics, audio, controls, subtitles and accessibility are reachable from the pause menu.
- Accessibility: subtitles with speaker names, adjustable text size, colorblind-safe cues (never color alone), options to reduce camera shake, flashing and motion blur, and difficulty or assist options where the game has challenge.
- The player always knows what to do next and why they failed. Teach mechanics by play rather than walls of text.
