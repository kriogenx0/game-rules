# Agent notes for this repo

This repo publishes general rules for agents building games. Keep them free of anything about a specific engine, studio, game or person.

- Each rule is one file in `rules/`, named `game-<topic>.md` (except the `games.md` overview), starting with a `# Title` that matches its `index.json` entry.
- Adding, renaming or removing a rule also updates `index.json`, the tables in `rules/games.md` and `README.md`.
- Rules link to each other by bare file name (`game-play.md`), so links work on GitHub, in a game repo's copy and on sites that render them.
- Every change adds a line under **Unreleased** in `CHANGELOG.md`. A release renames it to the new version and sets the same version in `index.json`.
- Run `python3 scripts/check.py` before committing.
