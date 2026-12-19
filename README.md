# Tower of Jen's Dishes

The Tower of Hanoi, but the disks are my dirty dishes :)

**[Play it here](https://jhli3.github.io/tower-of-jens-dishes/)**

![The game mid-round: a crane plate on a pasta plate on the Sink, a whale plate on a whale shark bowl on the Counter, and an empty Cupboard, each spot a strip of washi tape](screenshot.jpg)

Move the stack from the **Sink** to the **Cupboard**, one dish at a time, never putting a bigger dish on a smaller one. Drag a dish, or tap it and then tap where it goes.

Each round deals four of my 16 real plates, bowls and mugs. Finish a round and those dishes go into **Jen's Cupboard**, a little collection where each one comes with a handwritten note about it. Keep playing to find them all.

## Run it locally
It's plain HTML, CSS and JavaScript, with no build step. From the repo root:

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000.

## What's in here
- `index.html` the game itself, with `dishes/` (the stickers), `textures/` (the washi tape) and `fonts/` (my handwriting)
- `tuner/` little in-browser tools I used to tune dish sizes, type and colours
- `tools/` Python scripts that made the stickers and the font's numbers

Design notes and the tuned values live in [DESIGN.md](DESIGN.md).

## Credits
Dish photos and handwriting font by Jen Li. Built with Claude.
