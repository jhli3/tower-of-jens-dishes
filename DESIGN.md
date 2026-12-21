# Design and development notes

Working notes for anyone changing the game. The visitor-facing overview is in [README.md](README.md).

## Running the tools
- Game: from the repo root, `python3 -m http.server 8000`, then open http://localhost:8000. It's published with GitHub Pages from the root of `main` at https://jhli3.github.io/tower-of-jens-dishes/ (`.nojekyll` makes Pages serve the files as they are).
- Size and note-text tuner: `tuner/index.html`, served the same way from `tuner/`. Loads DialKit 2.3.0 from jsDelivr.
- Type and colour tuner: `tuner/style.html`. It shows the live game in a frame and sets its CSS variables, so serve the repo root so both share one origin, for example the same server as the game: http://localhost:8000/tuner/style.html.
- Both tuners have a "Copy for Claude" button that exports the tuned values as text to paste back into a session.

## Folders
- Repo root: the game. `index.html`, favicons (the MoMA house bowl sticker), `dishes/*.webp` (16 stickers with white border), `textures/*.webp` (washi tape), `fonts/jen-hand-v3.woff2` (web font).
- `tuner/` the two tuners.
- `screenshot.jpg` the README screenshot.
- `source/font/Jenli_handwriting-with-numbers.ttf` Jen's handwriting font with traced 0-9, tighter spaces, and the broken space kerning (GPOS) removed.
- `source/photos/` and `source/textures/` full-size originals. Kept locally and left out of the repo by `.gitignore`; the game only uses the web-ready copies in `dishes/` and `textures/`. Back them up separately.
- `tools/` Python scripts: `make_stickers.py <photos dir> <out dir>` rebuilds the stickers (Pillow); `trace_digits.py` and `add_digits_to_font.py` (Pillow, potracer, fontTools) built the digits.

## Design decisions (settled with Jen, Dec 18-19 2026)
- Tilted view during play (dishes drawn from slightly above so the inside pattern shows).
- Game screen is one centred column: score and hint line, then the board, sized to fit the window and centred between the top of the page and the buttons when it hits its width cap. Reset, Solve it for me and the cupboard button float pinned at the bottom centre, in the same spot as the cupboard screen's Continue / Start over.
- Phones work turned sideways too: in landscape the buttons stay at the bottom centre, closer to the edge, and the top tightens so the board keeps as much height as it can.
- Jen's rules, in her handwriting on ruled lines, are a taped paper note that drops in on every page load (Dec 20). Closing it tucks the same sheet into the top right corner of the window, where its edge keeps peeking out with "How to play" on it; tapping that pulls it back. This replaced the bookmark ribbon, which didn't read as instructions.
- The three spots are Sink, Counter and Cupboard, each a strip of washi tape (zigzag torn ends, slight tilt) under the stack. Tape textures are Jen's photos: blue speckle (sink), marble (counter), woodgrain turned so the grain runs lengthwise (cupboard), as 800x100 crops in `textures/`.
- Winning fades the game out to an on-page "cupboard": a gallery of face-up stickers only, 4 x 4 on wide screens, 3 across on phones, 8 across sideways (Dec 20). Hover lifts and tilts a sticker; clicking one flies it onto a taped paper card with Jen's note underneath. A toggle in the top right switches to a list (small dish beside its note); the choice is remembered. Continue / Play again and Start over float at the bottom centre.
- Each round deals 4 random dishes, unfound first. Unfound ones show as faint silhouettes that give a small shake when tapped ("Not found yet" shows in list view and is read by screen readers).
- Saved data lives in localStorage under the `tower-of-jens-dishes-` prefix (`collected-v1`, `viewed-v1`, `cupboard-view-v1`). Older `dish-hanoi-` keys are moved over on load.
- Colours (tuned by Jen in `tuner/style.html`): paper `#f5f5f2`, deep navy ink `#15203d` for buttons and numbers, secondary text `#56607a`, borders `#c3cad8`. Handwriting is navy `#1f2d52` (lighter `#858ca0` for "Not found yet"), on ruled lines of `#15203d` at 12%.
- Tags (spot labels, found count) are `#e3e2da` rounded rectangles, a darker shade of the paper (8px corners, white edge), navy handwriting, no shadow.
- Coral `#f4a68c` marks anything new: a dot on the cupboard button while found dishes are unseen, and a burst sticker with a small navy ! on those dishes in the cupboard (a coral dot in list view).
- Buttons are pills, icon buttons are circles.
- Sound: a short ceramic clink when a dish lands (also during Solve it for me), synthesised with Web Audio in `clink()`; bigger dishes are a little lower. The clink is timed to touchdown, not to letting go.
- Motion (Dec 20): a held dish trails the finger slightly and leans into its movement, and on touch it sits above the fingertip. Drops accelerate, squash on landing and nudge the stack; refused moves shake the dish in the way; new rounds are dealt one dish at a time; a solved stack hops. Buttons and stickers give under a press, since touch has no hover. All scripted motion goes through `anim()` and `follow()`, which switch off for Reduce Motion; screens then only cross-fade.
- iOS: the script is wrapped in a function on purpose. In a bare `{ }` block, iOS 15 Safari can't see the block's `const`/`let` from functions declared in it and the whole game breaks. Stray iOS resizes are ignored unless the size really changed, so they can't cut an animation short.
- Type: Space Grotesk for the UI (14px, 400/600, letter spacing .01em, score numbers 20px); Jen's handwriting for the notes, rules and tags. The page title is visually hidden.
- Notes: no dish names, just Jen's memories. Commas not semicolons, every note ends in a period, each fits in about 4 lines.
- Ruled lines under handwriting: the rule sits at .73em inside each .96em line.

## Tuned values (from Jen, via the tuners)
    baseWidthPx 260 (her original tuned 250; 340 was tried and was too big), stackOverlap 0.74
    note text: 30px, line-height .96, letter-spacing -.045em, word-spacing .09em, stroke .15px, max-width 28ch

Size order biggest to smallest, with relative width (1 = pasta plate base):
pasta-plate 1.1, crane-plate 1.05, speckled-bowl .9, house-bowl .85, crackle-plate .82, whale-shark-bowl .77, lavender-flower-bowl .7, pebble-bowl .64, whale-plate .56, blue-ikea-bowl .5, leaf-bowl .48, crab-mug .46, bulb-mug .29, gingko-mug .37, shore-cup .24, sake-cup .2

The bulbous green mug is set smaller than the mugs ranked below it on purpose: it has no handle, so it looks bigger at the same width. The crab and gingko mugs have an `off` value so the cup body, not the handle, centres on the stack.

All of this lives in the `DISHES` array and the CSS variables in `index.html`.

## Testing status
Checked in Chromium at desktop, phone and sideways sizes, and in iOS 15.5 Safari in the iPhone 12 simulator (scripted touches). Not yet checked on a real phone: how dragging and the animations feel under a finger.
