# The 3D pictures of the Neural Bet guide

Our own robot, the digital dollar and the walking person of mtgtribe.com/neuralbet, drawn in code (a small ray marcher in `art.html`), never
Neural Bet's logo or pictures. `render.js` turns each one into a WebP sheet with a clear background:

```bash
node tools/neuralbet-art/render.js neuralbet/img bot coin walk
```

- `bot`: 9 pictures of 380 px (seven head turns from left to right, then eyes shut and eyes happy). `look()` in `neuralbet/_build/src/stage.js` picks one.
- `coin`: 16 turns of 128 px. `walk`: 12 steps of 220 x 396 px.
- A new pose: add a frame in `J` in `render.js`, draw the sheet again, then change the sheet's width in `src/nb.css` (`.bot`, `.coin`, `.wk`).
