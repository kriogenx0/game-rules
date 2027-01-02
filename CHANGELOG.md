# Changelog

What changed in each release of the game rules, newest first. Releases follow semantic versioning:

- **Major:** a rule changes or drops behavior that games built to the old rules rely on.
- **Minor:** a new rule or guide, or a new requirement in an existing one.
- **Patch:** wording and clarifications that don't change what to do.

To release, rename **Unreleased** to `## vX.Y.Z (YYYY-MM-DD)`, set the same version in `index.json` and `package.json`, and push to main. The release workflow tags it and creates the GitHub Release.

## Unreleased

- New guide: Realism techniques in detail (`realism-techniques.md`), required for games with a realistic look. The Realism techniques rule is now short: it lists what must be true of each technique, and the guide holds how to do it and how to check it. Games that copy guides by name add this one.
- Changed: Realism techniques: two new techniques, smoke (color by source, how it moves, light inside it, filling rooms) and camera aperture blur (when to use it, focus, round lights, clean edges, a setting to turn it off). Planar reflections becomes Reflections, which covers every kind and when to use each, and requires them to be dynamic: moving things, lights, time and weather show in them. Meshes and particles say more: real parts and thickness, clean shading, joined to the ground; particles that hit things, leave marks and come in layers. Procedural generation now gives the order to build a world in (land, erosion, water, climate, ground, plants, people, wear), and covers procedural modeling: building objects such as trees, rocks and buildings from rules. Normal maps now cover parallax occlusion mapping. Subsurface scattering now covers leaf translucency. Soft shadows now cover cascaded shadow maps. FFT ocean becomes FFT water, and covers lakes, ripples on top, light through crests, changing weather and cheaper versions. Ray-marched clouds say more: kinds for each weather, light inside them, haze, reflections, flying through and cost. Fluid simulation now covers ripples and how liquids pour, splash, flow and wet things. Volumetric lighting now covers god rays and every kind of light in fog, dust and smoke. Bounced light says more: needed outdoors too, its color, how it fades, glowing things, and light on moving characters. Later techniques are renumbered.
- Changed: Realistic behavior: depth of field is slight or off in normal play, and used fully for aiming, cutscenes and photo mode.

## v1.24.0 (2027-01-01)

- Changed: Realism techniques: a new section, "The expected level", says how good every realistic game must look, in a browser too: detail that holds up close, light that makes the scene, full and varied places, depth, water, a world that answers and a steady picture. Games reach it in one small place first, and compare with any game or picture the person names as their standard.

## v1.23.0 (2027-01-01)

- New rule: Background loading (`game-loading.md`), for every game: what the player will probably need next loads out of sight while they are busy, such as the map while they pick other options. Covers when to load, what to load first, keeping it unnoticed, wrong guesses, smaller loads, browser techniques and the checks before shipping. Screen and touch and Frame rate link to it. Games that load each rule file by name add this one to their list.

## v1.22.0 (2027-01-01)

- Changed: Play and feel: no invisible borders in any game, 2D or 3D, with no exceptions. Covers map edges, mission areas, turn-back countdowns and the edge of a 2D screen. 3D collision follows it, no longer counts deep water as a barrier by itself, and adds a check along every level edge.

## v1.21.0 (2026-12-31)

- Changed: Realism techniques: in a realistic game, no polygonal shape is ever visible, with no exceptions: explosions, smoke, debris, shadows, distant models, placeholders and the lowest quality level included. Says what to use instead and how to check it. Realistic 3D, Frame rate, Games and the Realistic 3D in detail guide follow it.
- New rule: Backstory (`game-backstory.md`), for every game: a recorded backstory explains why the levels or maps are the way they are, and is agreed with the person before new levels are laid out. Covers what it must answer, giving every level a reason, showing it through the place instead of text, existing games, and the checks before shipping. Games that load each rule file by name add this one to their list.

## v1.20.0 (2026-12-30)

- New rule: Offline play (`game-offline.md`), for every game with a single-player mode: wherever possible, the player can download the game and play it with no connection. Covers when it isn't possible, what must work offline, downloads, updates, browser storage and the checks before shipping. Games that load each rule file by name add this one to their list.
- Changed: Screen and touch: the strict loading rules cover anything the player does and expects a reaction to, not only button presses (`game-screen.md`).

## v1.19.0 (2026-12-29)

- Changed: Screen and touch: loading adds a hard limit. No button press may go 1 second without a loader, on any device or connection (`game-screen.md`).

## v1.18.0 (2026-12-29)

- New rule: Realism techniques (`game-realism-techniques.md`), for games with a realistic art style: noise (white paper becomes snow), normal maps (tire tracks pressed in), roughness maps (ice shines, rubber doesn't), subsurface scattering (skin, snow and leaves glow softly), ambient occlusion (shade under trees), HDRI sky, soft shadows, planar reflections, volumetric lighting, particles, motion blur, color grade, high poly geometry, procedural generation, PBR materials, global illumination, FFT ocean, ray-traced water, fluid simulation and ray-marched clouds. Games that load each rule file by name add this one to their list.
- Changed: Frame rate: ray-traced effects are swapped for simpler ones before anything is drawn less often, live bounced light falls back to baked light, and clouds are drawn less often along with smoke, fire and water.
- Changed: Realistic 3D in detail: snow and ice are in the material reference.

## v1.17.0 (2026-12-26)

- Changed: Frame rate: rewritten as one ordered list of what to cut when the frame rate drops: screen effects (blur first), then fewer renders of smoke, fire, water and reflections, low priority models, a smaller high polygon area, distant models, shadows and lights, and last the render resolution.
- New: Frame rate: a time budget for each frame, checking the slowest frames and a warm phone, fewer draw calls, baked light, simple physics, limits on what is active at once, no rendering beyond the screen's refresh rate, and a list of what is never cut.
- Changed: Realistic 3D in detail: follows the same order.

## v1.16.0 (2026-12-26)

- New rule: Frame rate (`game-frame-rate.md`), for every game: stay above 60 fps on the slowest supported device, measure first, build for speed, what to simplify when it drops (low priority models such as grass and trees, then a smaller high polygon area, then distant models, then resolution, shadows and effects), and step quality down and up automatically. Games that load each rule file by name add this one to their list.
- Changed: Play and feel: the 30 fps exception for cinematic games is gone.
- Changed: Games: "no 3D game is low poly" is about style, so simpler versions of background and distant models are allowed.
- Changed: Realistic 3D in detail: models are simplified before the quality tiers, and the tiers follow the Frame rate rule's order.

## v1.15.0 (2026-12-23)

- New: Play and feel: leaving a single-player game (switching tab, window or app, or locking the screen) pauses it and shows the pause menu, and it stays paused until the player resumes.

## v1.14.0 (2026-12-23)

- New: Play and feel: every unit (people, monsters, creatures) takes time to turn, even a fast one, at a turn speed set for its kind. Realistic behavior says how a body turns.

## v1.13.0 (2026-12-23)

- Changed: Open world maps that pull the player on (`open-world-maps.md`): new parts on things to do between goals, hidden places without markers and what places sound like, a rule for traffic lights, and two more audits.

## v1.12.0 (2026-12-23)

- Changed: Open world maps that pull the player on (`open-world-maps.md`): new parts on joining every road into one network, routes over, under and through, and traffic and street life, with audits for broken roads, simulated traffic and dead ends.

## v1.11.0 (2026-12-23)

- New: Games: every game that uses these rules also applies agent-rules, installed first if missing. The game rules win where the two disagree, and the known differences are listed.
- Changed: README: installing through agent-rules is now the recommended way to add the rules to a game.

## v1.10.0 (2026-12-23)

- New guide: Open world maps that pull the player on (`open-world-maps.md`): landmarks in three sizes, spacing in seconds, roads, districts, night, signs, finding places, and an audit to run on an existing map.

## v1.9.0 (2026-12-23)

- Changed: Screen and touch: loading is now a strict requirement. A button press never freezes the game without a loader, blocking work draws the loader first, and each button is tested under slow conditions.

## v1.8.1 (2026-12-23)

- Changed: Realistic 3D: the rule itself now names the required guide `realistic-3d.md` and says to read it before any visual work, so an agent reading only this rule finds it.

## v1.8.0 (2026-12-22)

- Changed: Games: every game must ask the person for its art style, including games that copied the rules earlier. No visual work starts without a recorded answer, and realism is no longer assumed while waiting for one.

## v1.7.0 (2026-12-22)

- New: Play and feel: the Controls button in the pause menu shows the controls for the device the player is using, and follows when they switch.

## v1.6.0 (2026-12-22)

- New: Screen and touch: touch controls prefer icons to words, with a word where no familiar icon exists or a wrong tap costs something.
- New: Screen and touch: messages to the player use as few words as possible.

## v1.5.0 (2026-12-22)

- New: Play and feel: the pause menu always lets the player quit the game, in single-player and multiplayer, without losing progress unexpectedly.
- New: Play and feel: the pause menu keeps the list of controls behind a Controls button.
- New: Screen and touch: buttons react at once and show a loader while the player waits, and a stuck wait times out with a way to retry or go back.

## v1.4.0 (2026-12-22)

- New: Realistic 3D in detail: a Ray tracing section on when it is worth using, what each platform supports, what to fall back on for slower devices and how to keep it free of noise. Ray tracing is optional, and the game must meet the guide with it off.
- New guide: Cities that don't follow a grid (organic-cities.md): how rivers, hills, coasts, canals and old walls shape streets and buildings, with maps and measurements of real cities, and steps to build one.
- New guide: Road design (road-design.md): road types and widths, curves, painted lines and what they mean (US and UK), crosswalks, intersections, and traffic light placement, timing and code.

## v1.3.0 (2026-12-22)

- New: Games: whoever adds the rules to a game asks which art style it has, suggesting realism first, and records the answer in the game's own docs.
- New: Games: the chosen art style is strictly followed by every asset, with no mixing or drifting, and only the person changes it.
- New: Screen and touch: game UI follows the UI rules in agent-rules; where the two differ, the game rules win.

## v1.2.0 (2026-12-22)

- New: a `guides/` folder, listed under `guides` in index.json: Game design inspiration, Game settings and their components, Building components, City zones and their models, Realistic 3D in detail (numbers, a material reference and a scene audit for the Realistic 3D rule), Mobile and touch controls (code and phone checks for the Screen and touch rule) and Getting assets into a game.
- New: package.json, so a site or tool can install a release with npm.

## v1.1.0 (2026-12-22)

- New: Screen and touch (game-screen.md): games run full screen with everything the player needs inside the safe area (notches, status bars, space some devices leave at the top or bottom), on-screen controls never overlap, and browser zoom, pinch, double tap, swipe, scrolling, text selection and context menus are turned off.
- New: Play and feel: every game has a pause menu (Escape, Start or an on-screen button). Single-player games pause; multiplayer games show the menu while the game keeps running.

## v1.0.0 (2026-12-22)

- First release: Games (which rules apply, art style), Play and feel, Safe spawning, 3D collision, Realistic 3D and Realistic behavior.
