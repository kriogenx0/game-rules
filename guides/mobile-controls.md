# Mobile and Touch Controls

Requirements for games played with touch controls in a phone or tablet browser: the browser gestures to turn off so they
don't interrupt play, and how on-screen buttons should look. Native apps can skip the browser gestures and follow
[the buttons section](#4-on-screen-buttons).
This is the how-to for the Screen and touch rule (`game-screen.md`).

**How sure this is:** the methods come from browser documentation and the WebKit bug tracker. Only pinch zoom has been
tried here, in an emulated Android phone (Chromium), not on a real phone. Nothing here is confirmed on an iPhone, so
run [the checks](#5-check-on-a-real-phone) on one before calling a game done.

## Contents

1. [Gestures to turn off](#1-gestures-to-turn-off)
2. [Code to start from](#2-code-to-start-from)
3. [The iPhone text magnifier](#3-the-iphone-text-magnifier)
4. [On-screen buttons](#4-on-screen-buttons)
5. [Check on a real phone](#5-check-on-a-real-phone)

## 1. Gestures to turn off

Two thumbs on a stick and a fire button look like a pinch to the browser, and holding fire looks like a long press.
Turn all of these off while playing:

| Gesture | What the player sees | How to turn it off |
|---|---|---|
| Pinch zoom | The page zooms while both thumbs are down | `touch-action: none`. On iPhone also cancel Safari's `gesturestart` and `gesturechange` events. `user-scalable=no` in the viewport tag is not enough: Safari has ignored it since iOS 10 |
| Double-tap zoom | Tapping a button quickly zooms the page | `touch-action: none` on the play area, `touch-action: manipulation` on menu buttons |
| Pull-to-refresh | Dragging down reloads the page and loses the game | `overscroll-behavior: none` on `html` and `body`, a page that doesn't scroll, and `touch-action: none`. On iPhone `overscroll-behavior` needs iOS 16 and does nothing on an element with nothing to scroll, so don't rely on it alone |
| Long-press menu | Holding a button opens a menu to copy, share or save | Cancel the `contextmenu` event (Android). iPhone Safari doesn't send that event: use `-webkit-touch-callout: none` |
| Text selection | Holding or dragging highlights labels and shows copy handles | `user-select: none` with the `-webkit-` prefix, which older iPhones require |
| Text magnifier (iPhone) | Holding a finger down shows a magnifying glass | Not settled: see [section 3](#3-the-iphone-text-magnifier) |

Limit this to the game. Blocking zoom keeps people with low vision from enlarging text, so don't do it on ordinary
pages (a store page, help, credits), and make text in the game large enough to read without zooming.

## 2. Code to start from

Put the canvas and the touch controls inside one element, here `play_surface`. Keep menus, text fields and links outside
it, because cancelling `touchstart` also stops taps from becoming `click` events.

```css
html, body {
  margin: 0;
  height: 100%;
  overflow: hidden;
  overscroll-behavior: none;
  touch-action: none;
}

.play_surface {
  position: fixed;
  inset: 0;
  touch-action: none;
  -webkit-user-select: none;
  user-select: none;
  -webkit-touch-callout: none;
}

/* A menu that scrolls has to allow it again. */
.menu_scroll {
  overflow-y: auto;
  overscroll-behavior: contain;
  touch-action: pan-y;
}
```

```js
const surface = document.querySelector('.play_surface');

// passive: false is required, or preventDefault() is ignored.
surface.addEventListener('touchstart', (e) => { if (e.cancelable) e.preventDefault(); }, { passive: false });
surface.addEventListener('contextmenu', (e) => e.preventDefault());

// Safari only: pinch zoom, anywhere on the page.
for (const type of ['gesturestart', 'gesturechange']) {
  document.addEventListener(type, (e) => e.preventDefault(), { passive: false });
}
```

- Read the controls with pointer events (`pointerdown`, `pointermove`, `pointerup`), which still arrive when
  `touchstart` is cancelled. Don't use `click` inside the play area.
- Release the button or stick on `pointercancel` too. The browser sends it instead of `pointerup` when it takes over a
  touch, and without it the player keeps running or firing.

## 3. The iPhone text magnifier

**Open: no method here is proven.** What WebKit's bug tracker says:

- `-webkit-user-select: none` is meant to stop the magnifier on a plain long press
  ([bug 231161](https://bugs.webkit.org/show_bug.cgi?id=231161), fixed in iOS 15.2 and 15.3).
- It didn't stop it on a tap followed by a hold, which is how people play when they tap fire and then hold it
  ([bug 296492](https://bugs.webkit.org/show_bug.cgi?id=296492), reported on iOS 18). That was fixed in WebKit's code in
  November 2026; which iOS version has the fix isn't stated, and older iPhones won't get it.
- Cancelling `touchstart`, as the code above does, is the workaround given in the first report.

Use both, then test a hold and a tap-then-hold on a real iPhone.

## 4. On-screen buttons

- **Prefer icons to words.** A phone has little room and players glance rather than read: a bullet or crosshair for fire,
  an up arrow for jump, a circular arrow for reload, a gear for settings, two bars for pause.
- Use a word when no familiar icon exists, or when a wrong tap costs something ("Quit", "Delete save"). An icon people
  have to guess is worse than a short label.
- Use one icon style in one color that reads over the game's scenery. Don't use emoji: each phone draws them differently.
- Give every icon button a name for screen readers, such as `aria-label="Reload"`.
- Make the touch area at least 44 by 44 px, even when the icon is smaller.
- Keep controls away from the screen's edges, where the phone's own swipes (back, home) start. A page can't reliably turn
  those off.

Free icons: `GET https://partyassets.dancepartygames.com/api/assets/search?q=reload&type=icons&commercial=1`.

## 5. Check on a real phone

Desktop browsers' phone modes don't reproduce these gestures fully, so test on an iPhone in Safari and an Android phone in
Chrome. Do each one on the canvas and on every on-screen button:

1. Hold the stick and fire together, then spread and pinch both thumbs: the page doesn't zoom.
2. Tap one button quickly ten times: no zoom.
3. Drag down from the top of the play area: no reload.
4. Hold for three seconds: no menu, no highlighted text, no magnifier.
5. Tap, then immediately tap and hold: the same.
6. Open the menu: its buttons work, long lists scroll and text fields accept typing.
7. Every button's icon makes sense to someone who hasn't played.
