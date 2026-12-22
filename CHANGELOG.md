# Changelog

What changed in each release of the game rules, newest first. Releases follow semantic versioning:

- **Major:** a rule changes or drops behavior that games built to the old rules rely on.
- **Minor:** a new rule, or a new requirement in an existing one.
- **Patch:** wording and clarifications that don't change what to do.

To release, rename **Unreleased** to `## vX.Y.Z (YYYY-MM-DD)`, set the same version in `index.json`, and push to main. The release workflow tags it and creates the GitHub Release.

## Unreleased

## v1.1.0 (2026-12-22)

- New: Screen and touch (game-screen.md): games run full screen with everything the player needs inside the safe area (notches, status bars, space some devices leave at the top or bottom), on-screen controls never overlap, and browser zoom, pinch, double tap, swipe, scrolling, text selection and context menus are turned off.
- New: Play and feel: every game has a pause menu (Escape, Start or an on-screen button). Single-player games pause; multiplayer games show the menu while the game keeps running.

## v1.0.0 (2026-12-22)

- First release: Games (which rules apply, art style), Play and feel, Safe spawning, 3D collision, Realistic 3D and Realistic behavior.
