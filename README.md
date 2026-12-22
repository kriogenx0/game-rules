# Game rules

Rules for AI coding agents building games: how a game should play and feel, where the player may safely spawn, how 3D collision behaves, and what it takes for 3D to look and behave like the real world. They are written as plain Markdown so any agent (Claude Code, Codex, Cursor and others) can follow them, for any engine.

## The rules

Start with [games.md](rules/games.md), which says which rules apply to 2D and 3D games.

| Rule | Applies to |
|---|---|
| [Games](rules/games.md): which rules apply, art style | Every game |
| [Play and feel](rules/game-play.md): input, feedback, frame rate, saves, pause menu, accessibility | Every game |
| [Screen and touch](rules/game-screen.md): full screen, safe areas, controls that don't overlap, no browser gestures | Every game |
| [Safe spawning](rules/game-spawning.md): nothing can hurt the player where they spawn | Every game |
| [3D collision](rules/game-collision.md): no clipping, invisible barriers or passing through objects | 3D games |
| [Realistic 3D](rules/game-realistic-3d.md): lighting, geometry, materials, textures, environment | 3D games |
| [Realistic behavior](rules/game-realistic-behavior.md): physics, animation, camera, audio, characters, world | 3D games and realistic 2D games |

## Add them to a game

Copy a release's `rules/` folder into your game repo, so agents have the rules offline and pinned to a version:

```sh
mkdir -p docs/game-rules
curl -fsSL https://codeload.github.com/kriogenx0/game-rules/tar.gz/refs/tags/v1.1.0 \
  | tar -xz --strip-components=2 -C docs/game-rules game-rules-1.1.0/rules
```

Then point your agent at them from `AGENTS.md` (or `CLAUDE.md`):

```md
Follow the game rules in docs/game-rules/, starting with docs/game-rules/games.md.

@docs/game-rules/games.md
@docs/game-rules/game-play.md
@docs/game-rules/game-screen.md
@docs/game-rules/game-spawning.md
@docs/game-rules/game-collision.md
@docs/game-rules/game-realistic-3d.md
@docs/game-rules/game-realistic-behavior.md
```

The `@` lines make Claude Code load each file; other agents follow the first line. A 2D game can leave out the 3D-only files. To update, run the same command with a newer version and review the [changelog](CHANGELOG.md).

Say in your game's own docs whether it is 2D or 3D and, for 2D, whether it aims for a realistic look. Keep anything specific to your game there too, not in these files.

## Publish them on a site

[index.json](index.json) lists every rule with its `slug`, `title`, `description`, `path` and `applies` (`2d`, `2d-realistic`, `3d`), plus the release `version`. A site can render the rules from it:

1. Fetch `https://raw.githubusercontent.com/kriogenx0/game-rules/vX.Y.Z/index.json`, pinned to a release tag (or `main` for the latest).
2. Fetch each rule's Markdown from `https://raw.githubusercontent.com/kriogenx0/game-rules/vX.Y.Z/<path>`.
3. Rules link to each other by file name (`game-play.md`); rewrite those links to the site's page for that slug.

The latest release is at `https://api.github.com/repos/kriogenx0/game-rules/releases/latest` (its `tag_name`), and each release's tarball has everything at once.

## Contributing

Rules stay general: no engine, studio, game or person specifics. Each rule is one file in `rules/` with a `# Title` that matches its entry in `index.json`. Add what changed under **Unreleased** in [CHANGELOG.md](CHANGELOG.md), and run `python3 scripts/check.py` before opening a pull request; CI runs it too.

## License

[MIT](LICENSE)
