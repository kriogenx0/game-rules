# Background loading

Applies to every game. Its aim is that the player rarely sees a loading screen. When a wait can't be avoided, the strict loading rules in [Screen and touch](game-screen.md) say how to show it.

**The game loads what the player will probably need next, out of sight, while they are busy with something else.** As soon as a choice makes the next step likely, loading starts. It doesn't wait for the last button press.

For example, the player picks a map, then a character, a difficulty and a loadout. The map starts loading the moment it is picked, so by the time they press Start it is ready, or nearly.

## When to load

Use every moment the player is reading, choosing or watching:

| While the player | Load |
|---|---|
| Looks at the title screen or main menu | What Continue needs: the last save's level. In a new game, the first level |
| Highlights or browses maps, before picking one | Only the small, shared parts: preview images, and models and sounds most maps use |
| Has picked a map and is setting other options | That map, in the order below |
| Picks a character, vehicle or loadout | That choice's full model, animations, effects and sounds, behind the preview |
| Waits in a lobby, for a match or through a countdown | The chosen map, or the one leading the vote, then the other players' characters |
| Watches an intro, cutscene, briefing or results screen | The next level. Skipping still works at once, with a loader if it isn't ready |
| Nears the end of a level, or an exit, door, elevator or vehicle | What is on the other side |
| Moves through a large world | The areas ahead, by direction and speed. Faster travel loads farther ahead |
| Might fail and retry | Nothing new: keep the level in memory, so a retry only resets it and starts at once |

Order the setup screens so the biggest thing to load is chosen first, where that still makes sense to the player.

## What to load first

1. What the player needs to start: the ground and its collision, the area around the spawn point, their own character and the controls.
2. What they see first from there, and anything that can affect play.
3. The rest of the level, nearest first.
4. Extras, such as music variations, distant detail and rare effects.

- Play can start once the first two are ready, if the rest arrives before the player can reach or see it. Nothing visibly pops in, no placeholder breaks the art style, and nobody falls through ground that hasn't loaded.
- Loading isn't only reading files. Unpack, build the level, send textures to the graphics card and prepare shaders in the background too, so the first look around, shot or explosion doesn't stutter.

## Keep it subtle

- **The player doesn't notice it.** Menus stay smooth and instant, with the same frame rate as without loading (see [Frame rate](game-frame-rate.md)). Work runs off the main thread, or in small steps with a time limit per frame, and slows down when a frame runs long.
- No loading screen, pop-up or progress bar appears for background work. At most, a small indicator sits by the Start button or map name.
- **What the player asks for now always comes first.** It jumps ahead of anything loaded on a guess.
- A level loaded ahead stays asleep: no sound, no enemies moving, no timers and no damage until the player is in it and can act.
- If Start is pressed early, keep the progress made and load only what is left. Never start over. Show the loader with real progress, counting what is already done.
- Never make the player wait to hide loading. No forced cutscenes, slow doors or longer menus; the moments above exist anyway. When the level is ready, go straight in, with no minimum time on a loading screen.

## When the guess is wrong

- If the player picks another map, cancel the old one right away and start the new one. Keep the parts both share.
- Load on a guess only when it is likely, and one big guess at a time. Two maps loaded at once can run a phone out of memory.
- Set a memory limit that the slowest supported device can hold. When it is near, drop guessed content first, and never anything in use.
- A failed background load is silent. Try again quietly, and show a message only if the player gets there and it still isn't ready.
- Respect the player's data and battery. On a metered connection or with data saving on, download only what they have chosen. Loading from the device is always fine.

## Make the loading itself smaller

Background loading hides a wait; these shorten it, and help when there is no time to hide it.

- Compress files, and split the game into parts, so a level loads only what it uses.
- Load shared content, such as the player, common props and UI sounds, once and keep it.
- Keep what was downloaded, so it comes from the device next time. Where the game can be played offline, [Offline play](game-offline.md) says how, and then background loading only reads from the device.
- Prepare at build time what doesn't change, such as baked light and packed textures, instead of on the player's device.

## In a browser

- Fetch ahead with low priority (`fetch(url, { priority: 'low' })`). Hold guessed files in a queue of your own, so one the player now needs can move to the front at normal priority. Priority is only a hint, so also limit how many guessed downloads run at once.
- Cancel with an `AbortController`.
- Unpack and decode in a worker, and decode images with `createImageBitmap`, not on the main thread.
- Compile shaders ahead, without blocking where the browser allows it (`KHR_parallel_shader_compile` in WebGL, `createRenderPipelineAsync` in WebGPU), and upload large textures over several frames.
- Check `navigator.connection.saveData` where it exists. Without it, don't assume the connection is free.

## Check before shipping

Test a released build on the slowest supported device, with nothing cached and a slow connection, then again with everything cached:

1. Pick a map and spend a normal amount of time on the other options. Measure from pressing Start to being able to play, and compare it with background loading turned off. Record both, and aim for under 1 second on a typical device.
2. Watch the frame rate in the menus while a map loads. It holds, and every press reacts at once.
3. Press Start immediately after picking the map. A loader shows and the progress carries on from where it was.
4. Switch maps quickly, ten times. The last one loads, the others stop, and memory returns to normal.
5. Turn the network off while a map downloads in the background, then on again. Nothing breaks and it finishes.
6. Play the first minute. Nothing pops in, stutters or makes a sound before the player is there.
