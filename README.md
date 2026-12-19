# Tower of Jen's Dishes

A Tower of Hanoi game where the disks are photo stickers of Jen's own dishes. Plain HTML, CSS and JS, no build step.

## Run it
Open `public/index.html` through any local server (fonts and images load by relative path), for example:

    cd public && python3 -m http.server 8000

The size tuner is `tuner/index.html` (same way). It loads DialKit 2.3.0 from jsDelivr.

## Folders
- `public/` the game: `index.html`, `dishes/*.webp` (16 stickers with white border), `fonts/jen-hand-v3.woff2` (web font)
- `tuner/` the size and note-text tuner (DialKit panel, "Copy for Claude" export)
- `source/photos/` original cut-out photos, named by dish id
- `source/font/Jenli_handwriting-with-numbers.ttf` Jen's handwriting font with traced 0-9, tighter spaces, and the broken space kerning (GPOS) removed
- `tools/` Python scripts: `make_stickers.py <photos dir> <out dir>` rebuilds the stickers (Pillow), `trace_digits.py` and `add_digits_to_font.py` (Pillow, potracer, fontTools) built the digits

## Design decisions (settled with Jen, Dec 18-19 2026)
- Tilted view during play (dishes drawn from slightly above so the inside pattern shows).
- Winning fades the game out to an on-page "cupboard" of face-up stickers with a note under each (no modal), hover lifts and tilts a sticker, Play again below.
- Each round deals 4 random dishes, unfound first. Found dishes are kept in localStorage key `dish-hanoi-collected-v1`. Unfound ones show as faint silhouettes. Newly found get a black "New!" pill badge.
- Colors: Paper background `#f6f5f1`, ink `#1d1d1b`. Type: Instrument Serif headings, Inter body, Jen's handwriting for notes and the badge.
- Notes: no dish names, just Jen's memories. Commas not semicolons, every note ends in a period, each fits in about 4 lines.
- Ruled lines under the notes (rule at .73em inside each .96em line, rgba(29,29,27,.16)).

## Tuned values (from Jen, via the tuner)
    baseWidthPx 250, stackOverlap 0.74
    note text: 30px, line-height .96, letter-spacing -.045em, word-spacing .09em, stroke .15px, max-width 28ch

Size order biggest to smallest, with relative width (1 = pasta plate base):
pasta-plate 1.1, crane-plate 1.05, speckled-bowl .9, house-bowl .85, crackle-plate .82, whale-shark-bowl .77, lavender-flower-bowl .7, pebble-bowl .64, whale-plate .56, blue-ikea-bowl .5, leaf-bowl .48, crab-mug .46, bulb-mug .29, gingko-mug .37, shore-cup .24, sake-cup .2

The bulbous green mug is set smaller than the mugs ranked below it on purpose: it has no handle, so it looks bigger at the same width. The crab and gingko mugs have an `off` value so the cup body, not the handle, centres on the stack.

All of this lives in the `DISHES` array and CSS in `public/index.html`.

## Not yet checked
Everything was built and tested in a headless simulated browser. It has not been checked in a real browser: drag feel, animations, how the handwriting and ruled lines look.
