# Offline play

Applies to every game with a single-player mode, wherever it is possible. A multiplayer game's solo modes, such as a campaign or practice against bots, count too.

**The player can download the game and play it with no connection.** Plan for it from the start; it is hard to add once play depends on a server.

## When it isn't possible

- Offline play is left out only when the game can't work without a connection: other people are part of play, the world is too large to store and has to stream, or a license or platform forbids it. Being extra work is not a reason.
- If only part of the game needs a connection, the rest still works offline.
- Record the reason, and what does work offline, in the game's own docs. If it isn't clear whether the game should work offline, ask the person.

## Playing offline

- **Starting, playing, saving, loading and quitting never wait for the network.** Game logic runs on the device, and everything it needs is in the download: code, levels, models, textures, sounds, fonts and text. Nothing needed to play loads from another site.
- No sign-in, license check or update is required to start a downloaded game. If the game is paid, check the purchase when it is downloaded or while online, not at each launch.
- Online extras (leaderboards, cloud saves, news, sharing) are optional. Offline they are hidden or say "You're offline", and never show an error, block a menu or hold up play while they retry.
- Losing or regaining the connection during play changes nothing the player can feel.
- Progress saves on the device first. If the game also has cloud saves or scores, they sync when the connection returns. When two saves conflict, ask the player which to keep, showing the date and progress of each; never overwrite one silently.

## Downloading

- A native game is complete once installed. If it needs more files after that, it downloads them all in one step before play, not in the middle of it.
- A browser game can be installed as an app, and has a **Download to play offline** button on the title screen or in settings. Where the browser allows no install button, show the short steps for that browser instead.
- Show the size before the download starts and the real progress during it. It can be canceled, and it resumes after a lost connection without starting over.
- Say **Ready to play offline** only once every file is stored and checked. Until then, the game says it still needs a connection.
- If there isn't enough space, say how much is needed. Keep downloads small: compress assets, and make large optional parts, such as extra languages, separate.
- The player can see the space used and remove the download. Removing it keeps their saves.

## Updating

- Updates download in the background while online and apply at the next start, never during play. The old version stays playable until the new one is complete, so files from two versions never mix.
- Saves from older versions still load after an update.

## In a browser

- Serve the game over HTTPS with a web app manifest, and use a service worker that stores the files and answers from storage first. Give stored files a version, and delete old versions only after the new one is in use.
- Browsers can delete a site's stored data when space is low or the site hasn't been used for a while (Safari can after seven days of browser use without a visit). Ask for persistent storage (`navigator.storage.persist()`), and check at each start while online that every file is still there. Fetch any that are missing, and stop saying the game is ready offline until they are back.
- Saves are in the same storage and can be deleted with it, so let the player export and import a save, or offer cloud saves.
- An installed app may not share storage with the browser it was installed from. Check the download inside the installed app too, and offer it there if it is missing.
- Handle a full disk: a failed write shows a message and never damages the existing save or download.

## Check before shipping

Test the released build, not a development server, on each platform the game supports:

1. Download the game, turn the network off (airplane mode on a phone), close the game fully and start it again.
2. Play through every level and mode that should work offline. Nothing is missing, silent or stuck loading, and the log shows no failed request that play depended on.
3. Save, quit and restart while still offline. Progress is there.
4. Turn the network off and on during play, and during the download.
5. Publish an update, then go offline halfway through downloading it. The old version still plays.

Automate the first and third checks where the game has browser or device tests.
