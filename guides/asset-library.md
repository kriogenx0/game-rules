# Getting assets into a game

[Party Assets](https://partyassets.dancepartygames.com) is a free search site for game models, sounds, textures and more. A game can do two things from its own folder, with nothing to install but Node 22 and no GitHub access:

- **Search the whole catalog** (millions of free models, sounds, textures, fonts...) and **download** what it likes,
  with the credit recorded for it. See [Search and download anything](#search-and-download-anything).
- **Pull the shared library**, a small set of hand-picked, game-ready files, by path. See the sections after that.

Both use the same script, which the site publishes at [`/library/pull.mjs`](https://partyassets.dancepartygames.com/library/pull.mjs). Save it once:

```sh
curl -fsSL https://partyassets.dancepartygames.com/library/pull.mjs -o scripts/party-assets.mjs
```

## Search and download anything

```sh
node scripts/party-assets.mjs search wooden crate --format glb            # 3D models (the default section)
node scripts/party-assets.mjs search sounds pistol reload --game guns-reload
node scripts/party-assets.mjs search assets brick --type textures
node scripts/party-assets.mjs get polyhaven:wooden_crate_01               # an id from the search results
```

`search` prints one result per line: its id, title and license (game assets also their type), 20 at a time
(`--limit 50` for more). It only shows licenses that allow commercial use; add `--any-license` to see the rest. Every
other `--name value` is a filter of the search API (see [Filters](#filters)): `--format glb,gltf`,
`--style low-poly`, `--category weapons`, `--animated 1`, `--noattr 1` (no credit needed), `--direct 1`, `--type`,
`--game`, `--dur short`...

`get <id>` downloads the item into `party-assets/<section>/<id>/` (or `--dest DIR`), unpacks ZIP files, and adds a
credit line to `party-assets-credits.md` so the game's credits screen can be built from it. It refuses non-commercial
licenses unless you pass `--any-license`. `--res 2k` or `4k` picks bigger textures where the source offers them.

What `get` can fetch depends on where the item comes from:

| Source | What you get |
|---|---|
| Poly Haven | Models as glTF with their textures, textures as JPG maps (colour, normal, roughness, ARM, AO, displacement), HDRIs as `.hdr` |
| ambientCG | The texture's ZIP of JPG maps, unpacked |
| Icosa Gallery | The GLB, or the glTF and its files |
| Fontsource | The regular weight as TTF and WOFF2 |
| Freesound and the other sound sources | The playable MP3 (for Freesound, its high-quality preview) |
| Sketchfab | The GLB, with **your own** Sketchfab API token in `SKETCHFAB_API_TOKEN` (from sketchfab.com/settings/password) |
| Any item with a direct download (`--direct 1`) | That file: GitHub, Smithsonian, NASA, Amazon Berkeley Objects, game-icons.net, icon sets, Incompetech music... |

For anything else (Thingiverse, Printables, itch.io packs, BlenderKit...) `get` prints the page to download it from.
Programs can ask the same question directly: `GET /api/download?section=models&id=<id>` returns the files, license and
credit in JSON.

### Filters

The search filters are the search API's parameters: for models `category`, `format`, `style`, `animated`, `preview`,
`direct`; for sounds `game`, `category`, `dur`, `playable`; for game assets `type`; for all three `tag`, `license`,
`source`, `commercial`, `noattr`, `sort` and `offset`.

## The shared library

Party Assets keeps a small, hand-picked library of game-ready files that games share: rigged characters and
zombies, weapons, vehicles, environment props and trees, textures, and about 200 trimmed sound effects. A model added or
fixed there is picked up by every game that pulls it. They are pulled by path rather than searched.

The files sit on a public CDN. The site publishes three things that point at them:

| URL | What |
|---|---|
| [`/library/assets.json`](https://partyassets.dancepartygames.com/library/assets.json) | Every file: its path (such as `characters/survivor/Survivor.glb`), CDN URL, size and SHA-256 |
| [`/library/pull.mjs`](https://partyassets.dancepartygames.com/library/pull.mjs) | A script that downloads files by path, checks them and skips the ones already up to date |
| [`/library/ATTRIBUTIONS.md`](https://partyassets.dancepartygames.com/library/ATTRIBUTIONS.md) | Where each file came from and its license |

Paths stay stable: a file a game loads is never renamed or moved, so a path you pull today keeps working.

### See what is there

```sh
curl -fsSL https://partyassets.dancepartygames.com/library/pull.mjs | node --input-type=module - list
curl -fsSL https://partyassets.dancepartygames.com/library/pull.mjs | node --input-type=module - list weapons/polyhaven
```

Each line is a path and its size. The top-level folders are `characters/`, `zombies/`, `weapons/`, `vehicles/`,
`environment/`, `animals/`, `textures/` and `audio/`.

### Pull a few files once

Name folders or single files. They land under the current folder, or under `--dest`, at the same paths as in the library:

```sh
curl -fsSL https://partyassets.dancepartygames.com/library/pull.mjs \
  | node --input-type=module - pull --dest public/assets/party characters/survivor audio/weapons/shot-9mm-1.mp3
```

### Keep a project in sync (recommended)

For a game that uses the library for good, keep the list of what it uses in the project and pull it with one command.

1. Save the script as above, in `scripts/party-assets.mjs`.

2. Add `party-assets.txt` at the project root. It holds the same arguments as the command line, one or more per line,
   and `#` starts a comment:

   ```
   # Files this game loads from Party Assets.
   --dest public/assets/party
   characters/survivor/SurvivorClean.glb
   weapons/quaternius
   environment/polyhaven
   audio/weapons
   ```

3. Run it from the project root whenever you want the latest files. With no paths on the command line it reads
   `party-assets.txt`:

   ```sh
   node scripts/party-assets.mjs pull
   ```

   Hook it into the project's own setup, such as `make setup`, an npm `postinstall` or a `predev` script, so a fresh
   clone gets the files without anyone remembering to.

4. Decide whether the files go in git. Ignore the destination folder (`public/assets/party/` in `.gitignore`) and run
   the pull in the build, or commit the pulled files if the game's deploy should not depend on the CDN.

The script downloads only files that are missing or changed, checks each against its SHA-256, and stops with an error
if a path is not in the library. Without a path, `party-assets.txt` or `--all`, it refuses rather than downloading the
whole library (several hundred MB).

### Load files straight from the CDN

A web game can skip copying altogether: read `/library/assets.json` (it allows cross-origin requests), then load
`files["characters/survivor/Survivor.glb"].url`. Each URL names one version of a file and is cached for a year, so
read the manifest at build or start time to pick up updates.

## Give a character or computer a voice

The library has voices that can say any line a game needs, in `audio/voices/<name>/`. The first is `terminal`, a calm,
deep male computer voice, for a ship's computer, an announcer or a narrator. `sample.mp3` lets you hear it. It comes with
`garble-1` to `garble-12` (the voice breaking up into gibberish, for scrambled text or a failing link) and `static-1` to
`static-12` (bursts of radio static), which play as they are.

To record your own lines, pull the voice and the script that speaks with it:

```sh
node scripts/party-assets.mjs pull --dest public/assets/party audio/voices/terminal
curl -fsSL https://partyassets.dancepartygames.com/library/speak.py -o scripts/speak.py
```

Put the lines in a JSON file, clip name to words, and record them:

```sh
echo '{"door-locked": "This door is locked. Find another way."}' > lines.json
python3 scripts/speak.py lines.json public/voice --voice public/assets/party/audio/voices/terminal/voice.wav
```

- It writes one clip per line, and `clips.json` with each clip's length and text. Show the text as a caption.
- Run it again after changing lines: only new and changed ones are recorded.
- `--names names.json` (`{"Xylth": "Zilth"}`) says how to pronounce made-up names. `--dry-run` shows what would be recorded.
- It records on your computer, not in the game: it needs Python 3.11, ffmpeg and the packages named at the top of the
  script. Commit the finished clips, since players only download those.
- Listen to every clip before shipping, above all the ones it lists under "check by ear".
- Keep one voice per character, and don't give two characters in a game the same one.

## Formats and conventions

- `.glb` (or self-contained `.gltf`) for web, three.js and Swift/Metal games; `.fbx` for Unreal. Metres, Y-up.
- Sounds are mono MP3, trimmed and levelled. Numbered files (`footstep-dirt-1.mp3`, `-2`...) are interchangeable takes.
- The cars in `vehicles/cars/` are meshopt-compressed: three.js needs `MeshoptDecoder`; convert them with
  `npx @gltf-transform/cli@4 copy`, `dequantize` and `png` for other engines.

## Licenses

Everything in the library is free for commercial use. Most is CC0 and some is MIT. Some files are CC BY 4.0 and need a
credit players can see, such as a credits screen. Check
[`/library/ATTRIBUTIONS.md`](https://partyassets.dancepartygames.com/library/ATTRIBUTIONS.md) for the exact credit of every file you ship.

## Need something that is not in the library?

Use `search` and `get` above. When more than one game will use what you find, add it to the library so they can share it.
