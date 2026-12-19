# Tower of Jen's Dishes

A Tower of Hanoi game where the disks are photo stickers of Jen's own dishes. Plain HTML, CSS and JS, no build step.

## Run it
Open `public/index.html` through any local server (fonts and images load by relative path), for example:

    cd public && python3 -m http.server 8000

The size tuner is `tuner/index.html` (same way). It loads DialKit 2.3.0 from jsDelivr.

The type and colour tuner is `tuner/style.html`. It shows the live game in a frame and sets its CSS variables, so serve the repo root (not `public/`) so both share one origin:

    python3 -m http.server 8002    # then open http://localhost:8002/tuner/style.html

## Folders
- `public/` the game: `index.html`, favicons (`favicon-32.png`, `favicon-64.png`, `apple-touch-icon.png`, all the MoMA house bowl sticker), `dishes/*.webp` (16 stickers with white border), `textures/*.webp` (washi tape), `fonts/jen-hand-v3.woff2` (web font)
- `tuner/` the size and note-text tuner (DialKit panel, "Copy for Claude" export)
- `source/photos/` and `source/textures/` full-size originals (photos named by dish id). Kept locally and left out of the repo by `.gitignore`; the game only uses the web-ready copies in `public/`. Back them up separately.
- `source/font/Jenli_handwriting-with-numbers.ttf` Jen's handwriting font with traced 0-9, tighter spaces, and the broken space kerning (GPOS) removed
- `tools/` Python scripts: `make_stickers.py <photos dir> <out dir>` rebuilds the stickers (Pillow), `trace_digits.py` and `add_digits_to_font.py` (Pillow, potracer, fontTools) built the digits

## Design decisions (settled with Jen, Dec 18-19 2026)
- Tilted view during play (dishes drawn from slightly above so the inside pattern shows).
- Winning fades the game out to an on-page "cupboard" of face-up stickers with a note under each (no modal), hover lifts and tilts a sticker. A toggle in its top right switches between grid and list (small dish beside its note); the choice is remembered. Continue / Play again and Start over float at the bottom centre.
- Each round deals 4 random dishes, unfound first. Found dishes are kept in localStorage key `tower-of-jens-dishes-collected-v1` (the other saved keys use the same `tower-of-jens-dishes-` prefix; older `dish-hanoi-` keys are moved over on load). Unfound ones show as faint silhouettes. Newly found get a coral ! sticker.
- Colors (tuned by Jen in `tuner/style.html`, Dec 19): paper `#f5f5f2`, deep navy ink `#15203d` for buttons and numbers, secondary text `#56607a`, borders `#c3cad8`. Jen's handwriting is navy `#1f2d52` (lighter `#858ca0` for "Not found yet"), on ruled lines of `#15203d` at 12%. Tags (spot labels, found count) are `#e3e2da` rounded rectangles, a darker shade of the paper (8px corners, white edge), with navy text and no shadow. Coral `#f4a68c` marks anything new: a dot on the cupboard button while found dishes are unseen, and a burst sticker with a small navy ! on those dishes (a coral dot in list view) in the cupboard (it replaced the New! tag). Buttons are pills, icon buttons are circles.
- Type: Space Grotesk for the UI (14px, 400/600, letter spacing .01em, score numbers 20px), Jen's handwriting for the notes, rules and badges. The page title is visually hidden.
- Notes: no dish names, just Jen's memories. Commas not semicolons, every note ends in a period, each fits in about 4 lines.
- Ruled lines under the notes (rule at .73em inside each .96em line, rgba(29,29,27,.16)).
- The three spots are Sink, Counter and Cupboard, each shown as a strip of washi tape (zigzag torn ends, slight tilt) under the stack. Tape textures are Jen's photos: blue speckle (sink), marble (counter), woodgrain turned so the grain runs lengthwise (cupboard). They're 800x100 crops in `public/textures/`, originals in `source/textures/`. Spot labels are black pills in Jen's handwriting with a white edge, matching the New! badge.

## Tuned values (from Jen, via the tuner)
    baseWidthPx 250, stackOverlap 0.74
    note text: 30px, line-height .96, letter-spacing -.045em, word-spacing .09em, stroke .15px, max-width 28ch

Size order biggest to smallest, with relative width (1 = pasta plate base):
pasta-plate 1.1, crane-plate 1.05, speckled-bowl .9, house-bowl .85, crackle-plate .82, whale-shark-bowl .77, lavender-flower-bowl .7, pebble-bowl .64, whale-plate .56, blue-ikea-bowl .5, leaf-bowl .48, crab-mug .46, bulb-mug .29, gingko-mug .37, shore-cup .24, sake-cup .2

The bulbous green mug is set smaller than the mugs ranked below it on purpose: it has no handle, so it looks bigger at the same width. The crab and gingko mugs have an `off` value so the cup body, not the handle, centres on the stack.

All of this lives in the `DISHES` array and CSS in `public/index.html`.

## Not yet checked
Everything was built and tested in a headless simulated browser. It has not been checked in a real browser: drag feel, animations, how the handwriting and ruled lines look.
