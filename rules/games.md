# Games

Rules for AI coding agents (and people) building games and the tools made alongside them. Read this file first: it says which of the other game rules apply.

## Which rules apply

| Rule | 2D game | 2D game with a realistic look | 3D game |
|---|---|---|---|
| [Backstory](game-backstory.md): why the levels or maps are the way they are, written before they are laid out | Yes | Yes | Yes |
| [Play and feel](game-play.md): input, feedback, how units turn, no invisible borders, saves, pause menu, accessibility | Yes | Yes | Yes |
| [Frame rate](game-frame-rate.md): above 60 fps, measuring, what to cut first and never, automatic quality | Yes | Yes | Yes |
| [Screen and touch](game-screen.md): full screen, safe areas, game UI, controls that don't overlap, no browser gestures | Yes | Yes | Yes |
| [Background loading](game-loading.md): what comes next loads out of sight while the player chooses, reads or watches | Yes | Yes | Yes |
| [Offline play](game-offline.md): single-player games can be downloaded and played with no connection, wherever possible | If it has a single-player mode | If it has a single-player mode | If it has a single-player mode |
| [Safe spawning](game-spawning.md): nothing can hurt the player where they spawn | Yes | Yes | Yes |
| [3D collision](game-collision.md): no clipping, invisible barriers or passing through objects | No | No | Yes |
| [Realistic 3D](game-realistic-3d.md): lighting, geometry, materials, textures, environment | No | No | Yes |
| [Realism techniques](game-realism-techniques.md): no visible polygons, meshes, procedural generation and modeling, PBR materials, noise, normal, parallax and roughness maps, light, bounced light, soft and cascaded shadows, leaf translucency, god rays, reflections, ocean, water, fluids, ripples, clouds, smoke, particles, motion and aperture blur, color grade | No | Yes | Only if the art style is realistic |
| [Realistic behavior](game-realistic-behavior.md): physics, animation, camera, audio, characters, world | No | Yes | Yes |

The game's own docs say whether it is 2D or 3D and its art style (see [Art style](#art-style)). If either isn't recorded there, ask before visual work; every game must have an answer.

## Agent rules

**Every game that uses these rules also applies [agent-rules](https://github.com/kriogenx0/agent-rules)**, the general rules for building software: code, tests, git, releases, docs and UI. These game rules add what is particular to games.

- If the game doesn't have agent-rules yet (its `docs/rules/` has no `conventions.md`), install it before other work. The steps are in the game-rules README under "Add them to a game". If you can't install it, tell the person and follow the rules from its repo meanwhile.
- List the game's platforms in its `docs/project/settings.md`: `game` plus where it runs, such as `frontend` for a browser game, `mac` or `iOS`. Only the rules for those platforms apply.
- Where the two disagree, the game rules win. These are the known differences:
  - **Selecting text:** nothing in a game can be selected, though agent-rules keeps headings and messages selectable.
  - **Zooming:** a browser game turns off the browser's zoom, which web accessibility guidelines ask for. It offers adjustable text size instead.
  - **Animation length:** the 150 to 300 ms limit is for UI such as menus and buttons. Characters, effects, cameras and cutscenes take the time they need.
  - **Light and dark mode, and icon color:** the game's art style decides the look, so the UI doesn't need both modes and icons don't have to be monochrome. They still share one style and are never emoji.
  - **Pointer and hover:** these apply to the UI. Things in the game world show they can be used in whatever way fits the game.

## Guides

The game-rules repo also has longer guides, which a game can copy next to these rules. Three add detail to a rule above and are requirements where they apply: `realistic-3d.md` for 3D games, `realism-techniques.md` for games with a realistic art style and `mobile-controls.md` for touch controls in a browser. The rest are ideas and how-tos: game design, settings, building components, city zones and getting assets.

## Art style

- **Every game must have an art style the person chose, recorded in the game's own docs.** If none is recorded, ask the person before any visual work. This holds for new games, for existing games, and for games that copied these rules earlier; check at the start of each piece of work.
- Ask one question, with realism first as the suggested answer, since most games aim for it (if the game already has a clear look, suggest that instead):
  - **Realistic** (suggested): looks like the real world, at the level set in [Realism techniques](game-realism-techniques.md) under "The expected level".
  - **Stylized**: painterly, toon-shaded or exaggerated shapes, still textured and lit.
  - **Pixel art, hand-drawn or another 2D style**: 2D games only.
  - Something else, in their own words.
- Write the answer in the game's own docs, not in these files: 2D or 3D, the art style, and any reference games or images they name.
- Never assume a style, not even realism, and never infer one from the existing assets, the genre or the engine. Until the person answers, do only work that doesn't depend on the look, such as logic, input, saves and tests, and ask again when visual work is next.
- Once chosen, the art style is strictly followed. Every model, texture, light, effect, animation, sound, font and piece of UI fits it, including placeholders that ship and assets found or bought elsewhere.
  - Don't mix styles or drift toward another one because an asset is easier to find or make. If nothing fits, adapt or make the asset, or ask; never ship one that breaks the style.
  - Check each visual change against the recorded style and its reference images, next to what is already in the game, and fix what doesn't match before calling the work done.
  - Only the person changes the style. When they do, update the game's docs and bring existing assets over to it.
- Every 3D game strictly follows [Realistic 3D](game-realistic-3d.md), whether it aims for photorealism or a stylized look. No 3D game is low poly as a style; simpler versions of background and distant models are fine for [frame rate](game-frame-rate.md), but in a realistic game the player never sees a polygonal shape, not even in an explosion.
- Every part of the game holds to one consistent look: models, textures, lighting, UI, effects, animation and sound all belong to the same world.
