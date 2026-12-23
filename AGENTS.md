# Agent notes for this repo

This repo publishes general rules for agents building games. Keep them free of anything about a specific engine, studio, game or person.

- Each rule is one file in `rules/`, named `game-<topic>.md` (except the `games.md` overview), starting with a `# Title` that matches its `index.json` entry.
- Guides are longer companions in `guides/`, named by their `index.json` slug. They hold ideas, how-tos and detailed requirements; a rule wins if a guide disagrees with it. They follow the same "nothing specific" rule, except that they may use Party Assets (the public asset search) as the place to find assets.
- Adding, renaming or removing a rule also updates `index.json`, the tables in `rules/games.md` and `README.md`. For a guide, update `index.json` and the README table.
- Rules link to each other by bare file name (`game-play.md`), and so do guides, so links work on GitHub, in a game repo's copy and on sites that render them.
- Guides and rules name each other in plain text instead of linking, because games copy the two folders to different places.
- Games apply these rules together with [agent-rules](https://github.com/kriogenx0/agent-rules). Don't repeat its rules here, and when a game rule has to differ from it, add the difference to the list under Agent rules in `rules/games.md`.
- Every change adds a line under **Unreleased** in `CHANGELOG.md`. A release renames it to the new version and sets the same version in `index.json` and `package.json`.
- Run `python3 scripts/check.py` before committing.
