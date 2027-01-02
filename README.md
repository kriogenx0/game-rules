# Game rules

Rules for AI coding agents building games: how a game should play and feel, where the player may safely spawn, how 3D collision behaves, and what it takes for 3D to look and behave like the real world. They are written as plain Markdown so any agent (Claude Code, Codex, Cursor and others) can follow them, for any engine.

## The rules

Start with [games.md](rules/games.md), which says which rules apply to 2D and 3D games.

| Rule | Applies to |
|---|---|
| [Games](rules/games.md): which rules apply, agent-rules, art style | Every game |
| [Backstory](rules/game-backstory.md): why the levels or maps are the way they are, written before they are laid out | Every game |
| [Play and feel](rules/game-play.md): input, feedback, how units turn, no invisible borders, saves, pause menu, accessibility | Every game |
| [Frame rate](rules/game-frame-rate.md): above 60 fps, measuring, what to cut first and never, automatic quality | Every game |
| [Screen and touch](rules/game-screen.md): full screen, safe areas, game UI, controls that don't overlap, no browser gestures | Every game |
| [Background loading](rules/game-loading.md): what comes next loads out of sight while the player chooses, reads or watches | Every game |
| [Offline play](rules/game-offline.md): single-player games can be downloaded and played with no connection, wherever possible | Every game with a single-player mode |
| [Safe spawning](rules/game-spawning.md): nothing can hurt the player where they spawn | Every game |
| [3D collision](rules/game-collision.md): no clipping, invisible barriers or passing through objects | 3D games |
| [Realistic 3D](rules/game-realistic-3d.md): lighting, geometry, materials, textures, environment | 3D games |
| [Realism techniques](rules/game-realism-techniques.md): no visible polygons, meshes, procedural generation and modeling, PBR materials, noise, normal, parallax and roughness maps, light, bounced light, soft and cascaded shadows, leaf translucency, god rays, reflections, ocean, water, fluids, ripples, clouds, smoke, particles, motion and aperture blur, color grade | 3D and 2D games with a realistic look |
| [Realistic behavior](rules/game-realistic-behavior.md): physics, animation, camera, audio, characters, world | 3D games and realistic 2D games |

## The guides

Longer companions to the rules, in [guides/](guides). The rules win where the two disagree.

| Guide | Kind |
|---|---|
| [Realism techniques in detail](guides/realism-techniques.md): how to do each realism technique, from meshes and bounced light to smoke, ripples and god rays, what goes wrong and how to check it | Requirements for games with a realistic look |
| [Realistic 3D in detail](guides/realistic-3d.md): textures, real sizes, lighting, ray tracing, a scene audit and a screenshot review | Requirements for 3D games |
| [Mobile and touch controls](guides/mobile-controls.md): browser gestures to turn off, code, icon buttons, phone checks | Requirements for touch games |
| [Game design inspiration](guides/game-design.md): weapons, maps, styles, movement, mechanics, damage, weather | Ideas |
| [Game settings and their components](guides/game-settings.md): about 60 places and what fills each one | Ideas |
| [Building components](guides/building-components.md): the parts that make a building work | Ideas |
| [City zones and their models](guides/city-zones.md): laying out a city or regional map | Ideas |
| [Cities that don't follow a grid](guides/organic-cities.md): streets and buildings shaped by rivers, hills, coasts and old walls | Ideas |
| [Open world maps](guides/open-world-maps.md): landmarks, spacing, roads, districts, night, signs, finding places and a map audit | Ideas |
| [Road design](guides/road-design.md): road widths and curves, painted lines, intersections, traffic lights | How-to |
| [Getting assets into a game](guides/asset-library.md): searching and downloading from Party Assets | How-to |

## Add them to a game

Every game that uses these rules also applies [agent-rules](https://github.com/kriogenx0/agent-rules), the general rules for code, tests, git, releases, docs and UI. Where the two disagree, the game rules win.

### With agent-rules (recommended)

agent-rules installs both: its `game` platform includes a release of these rules. List `game` plus where the game runs (`frontend` for a browser, `mac`, `iOS`):

```sh
git clone https://github.com/kriogenx0/agent-rules /tmp/agent-rules
make -C /tmp/agent-rules install-repo REPO="$PWD" PLATFORMS="game, frontend"
```

Run it from the game's folder. Both sets land in `docs/rules/`, and `make rules AGENT_RULES=<path to your agent-rules checkout>` in the game updates them later. If the game already has an `AGENTS.md`, the installer leaves it alone and prints the lines to add to it. The rules it installs can be a release or two behind this repo, and the guides aren't included; to get them, run the first, second and last commands below.

### By copying a release

To choose the exact version yourself, install agent-rules as above but leave `game` out of `PLATFORMS`, so the game doesn't end up with two copies of these rules. Then copy a release's `rules/` and `guides/` folders into your game repo, so agents have them offline and pinned to a version:

```sh
mkdir -p docs/game-rules
curl -fsSL https://codeload.github.com/kriogenx0/game-rules/tar.gz/refs/tags/v1.18.0 -o /tmp/game-rules.tgz
tar -xzf /tmp/game-rules.tgz --strip-components=2 -C docs/game-rules game-rules-1.18.0/rules
tar -xzf /tmp/game-rules.tgz --strip-components=1 -C docs/game-rules game-rules-1.18.0/guides
```

The rules land in `docs/game-rules/` and the guides in `docs/game-rules/guides/`. Leave out the last line if you only want the rules.

Then point your agent at them from `AGENTS.md` (or `CLAUDE.md`):

```md
Follow the game rules in docs/game-rules/, starting with docs/game-rules/games.md.
Read the guides in docs/game-rules/guides/ when the work touches their topic.

@docs/game-rules/games.md
@docs/game-rules/game-backstory.md
@docs/game-rules/game-play.md
@docs/game-rules/game-frame-rate.md
@docs/game-rules/game-screen.md
@docs/game-rules/game-loading.md
@docs/game-rules/game-offline.md
@docs/game-rules/game-spawning.md
@docs/game-rules/game-collision.md
@docs/game-rules/game-realistic-3d.md
@docs/game-rules/game-realism-techniques.md
@docs/game-rules/game-realistic-behavior.md
```

The `@` lines make Claude Code load each file; other agents follow the first two lines. Don't add `@` lines for the guides: they are long, so agents should open them only when needed. A 2D game can leave out the 3D-only files. To update, run the same command with a newer version and review the [changelog](CHANGELOG.md).

### Record the art style

Every game must have a recorded art style. When you add or update the rules, ask the person which one the game has, unless its docs already record their choice. Most games aim for realism, so suggest that first; [games.md](rules/games.md#art-style) lists the other choices. An agent asks this itself, and does no visual work until it has an answer. The chosen style is then strictly followed. Record the answer in the game's own docs, for example:

```md
- **Dimensions:** 3D
- **Art style:** realistic
```

Keep anything specific to your game there too, not in these files.

## Publish them on a site

[index.json](index.json) lists every rule with its `slug`, `title`, `description`, `path` and `applies` (`2d`, `2d-realistic`, `3d`), plus the release `version`. Its `guides` list has the same fields and a `kind` (`requirements`, `ideas` or `how-to`). A site can render the rules from it:

1. Fetch `https://raw.githubusercontent.com/kriogenx0/game-rules/vX.Y.Z/index.json`, pinned to a release tag (or `main` for the latest).
2. Fetch each rule's Markdown from `https://raw.githubusercontent.com/kriogenx0/game-rules/vX.Y.Z/<path>`.
3. Rules link to each other by file name (`game-play.md`); rewrite those links to the site's page for that slug.

The latest release is at `https://api.github.com/repos/kriogenx0/game-rules/releases/latest` (its `tag_name`), and each release's tarball has everything at once.

A Node project can install a release instead of fetching files, with the tarball as a dependency in `package.json`; the files are then in `node_modules/game-rules/`:

```json
"game-rules": "https://codeload.github.com/kriogenx0/game-rules/tar.gz/refs/tags/v1.18.0"
```

## Contributing

Rules stay general: no engine, studio, game or person specifics. Each rule is one file in `rules/` with a `# Title` that matches its entry in `index.json`, and each guide one file in `guides/`, listed under `guides`. Add what changed under **Unreleased** in [CHANGELOG.md](CHANGELOG.md), and run `python3 scripts/check.py` before opening a pull request; CI runs it too.

## License

[MIT](LICENSE)
