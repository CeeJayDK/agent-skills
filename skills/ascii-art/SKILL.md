---
name: ascii-art
description: Draw ASCII art in CeeJay's (CJ) soft, rounded style - lines, curves, circles, shading - tuned to the font it is shown in, checked by rendering. Use when asked to draw, illustrate or clean up ASCII/text art.
---

# ASCII art

Style: soft, clean, rounded (CJ's and Bug's style). Round, centred characters without serifs. Avoid heavy blocky fills (`W H`), blocky `[ ] |_|` construction, `~` (renders differently everywhere) and messy character soup.

## 1. Display profile first

A drawing only looks right in the font and line spacing it was made for. Decide where it will be shown before drawing:

| Profile | Row/col ratio | `"` `'` | `-` | `.` | `_` |
|---|---|---|---|---|---|
| claude-chat (Claude app code block, dark; other chat apps: measure them) | 2.95 | -0.18 | 0.00 | +0.13 | +0.28 |
| notepad-new (Win 11 Notepad, Courier New) | 1.77 | -0.25 | -0.03 | +0.17 | +0.45 |
| notepad-8pt300 (classic Notepad, Courier New 8 pt, 300 %) | 1.95 | -0.20 | 0.00 | +0.18 | +0.46 |
| xp-courier9 (Win XP, Courier New 9 pt, 7x14 px) | 2.00 | -0.20 | 0.00 | +0.17 | +0.43 |
| xp-lucida9 (Win XP, Lucida Console 9 pt, 7x12 px) | 1.71 | -0.33 | 0.00 | +0.24 | +0.35 |

Height columns: where each character's ink sits, in rows from the middle of its line (negative = higher). Illustrating in chat -> claude-chat. Otherwise ask for the target, or measure it: have the user screenshot the calibration block below and run `scripts/calib_measure.py shot.png [dark]`.

```
|....|....|....|....|....|
_'"-.,_'"-.,_'"-.,_'"-.,_'
""""""""""""""""""""""""""
__________________________
|                        |
|   ._.-'"   "'-._.      |
|                        |
|....|....|....|....|....|
```

Polarity: in dark mode dense characters are bright, so shading ramps run the other way.

## 2. Lines

Height classes: high `` ` ' " `` (`"` highest/heaviest), middle `-` (`=` double), low `. ,`, bottom `_`. Rising right reads `_,.-'"`, rising left `` "`-._ ``. `/ \ |` only for their own angles.

Slopes (CJ's Sun of directions; N/1 = N columns per row; angle = atan(ratio / N)). Default to these upper-half forms; the lower-half forms (`.-'`, `_,-"`, `,--'"`, `..--''""`) are for e.g. the bottom of round shapes:

| N/1 | rising right | rising left |
|---|---|---|
| 1/3, 1/2 | `\|` with occasional `,'` | `\|` with occasional `` `. `` |
| 1/1, 3/2 | `/` (3/2: alternate `/` and `,'`) | `\` (alternate `\` and `` `. ``) |
| 2/1 | `,'` or `,"` | `` `. `` |
| 3/1 | `,-"` | `` `-. `` |
| 4/1 | `_.-"` | `` `-._ `` |
| 5/1, 6/1 | `_.--"`, `__.--"` | `` `--._ ``, `` `--.__ `` |
| 7/1, 8/1 | `__..--"`, `__..--'"` | `` `--..__ ``, ``` ``--..__ ``` |

Each chunk starts in the column right after the previous row's chunk ends.

## 3. Curves and circles

- Horizontal radius (columns) = vertical radius (rows) x ratio. Close is enough; bend it a little if the lines look better.
- Place each character at the height the true curve has in its column (profile heights). Steep parts: one `/ \ ; : |` per row at the curve's x. Shallow parts: one character per column.
- Steepen one slope step at a time: `_` -> `_.-'` -> `,'` -> `/` -> `;` -> `|`. Top halves use `,'`; bottom halves `` `. `` / `,-'`. Sides: `;` `|` `:` (mirrored `:` `|` `;`).
- Use every height inside a row: a top can run `___..-----..___` instead of a long flat `______`. Choose the level the top and bottom sit on.
- Tiny circles are special: `o O ()`, `.-.`/`'-'`, `(_)`; `( )` sides only around 3 rows; from 4 rows use `:`.
- Check: `scripts/render.py art.txt out.png PROFILE --circle CX CY RY` draws the true circle in red over the render.

claude-chat, 8 rows:
```
      _________
   .-'         `-.
 ,'               `.
/                   \
|                   |
\                   /
 `-.             ,-'
    `--._____.--'
```
notepad-8pt300, 10 rows:
```
        _____
    _.-"     "-._
  ,'             `.
 /                 \
;                   :
|                   |
|                   |
:                   ;
 \                 /
  `-.           ,-'
     `-._____,-'
```

## 4. Joints, weight, gaps

- Joints: `Y` (branch), `X` (cross), `T`, `J` `L` `7` (turns/corners), `U` (U-turn), also `Z K < > r j I v V`. Fine detail only.
- Heavy `| / \ _` vs light `: ; ! . '` sets line weight. `!` `:` and spacing soften a line; `l` `!` ease a bend. `;` `,` lean left: use them only where the line does.
- Leaving characters out lets the eye fill the gap (Bug). If no character fits, leave the cell empty or move the detail a cell.
- Detail characters: any character that fits a one-cell detail (`(` for a nose bridge).

## 5. Shading

- Soft, round, centred characters. Ramps: `.oO8`, `.:%oO$8@#M`; Bug: `s S` light, `m M` dark, `$` darkest. Don't map grey by ink amount alone - it makes stripes and patterns.
- Dither neighbouring shades (`o%ooOoOO`), offset alternate rows; space is the lightest shade (`. . .` halftone; Bug's gaps are dithering too).
- One character = one tone throughout, like a colour; keep one family (`M` with `m`).
- Shade shapes, or the space between lines (negative space), and shadows. Where shading meets an outline, let it become the outline.
- Edge characters close a shaded mass: `d` lower-left, `b` lower-right, `P` closes from below on the right, `Y T 9` from below on the left, `^ " '` taper the top, `o p q g . ,` start a mass softly, `[ ]` vertical sides, `L F` corners. Thick strokes: `d8P` (/), `Y8b` (\), `88` (|). Weight up: `P Y "`, down: `b d a`.

## 6. Workflow

1. Work one element at a time (hood, hands, fireball, stars), perfect each alone, then combine.
2. Creative license: each element must clearly read as what it is; it need not copy the reference. Copy the idea of a detail, not every line (a swirl hinted inside a ball, not a ball turned into a spiral).
3. Watermark: sketch at real proportions, overlay the profile's grid, trace the main lines (`scripts/raster.py` turns polylines into characters), then drop the guide and refine for artistic intent. Then joints/details, then shading.
4. Look at it: render with `scripts/render.py` and view the PNG before showing anything. Count body parts (five fingers per hand).
5. Ask the user for a screenshot in their real setup; measure and fix.

Mirror a finished half with `scripts/mirror.py` (`/`<->`\`, `(`<->`)`, `` ` ``<->`'`, `,'`<->`` `. ``, `d`<->`b`).

## 7. Signatures and copying

- Artists sign with a small tag (CJ's is `CJ`). Never remove anyone's signature; only the artist may.
- Copying, archiving and reworking ASCII art is welcome - it is how the art survives - as long as the signature stays.
- Reworks: keep the original tag and append the next, in creation order: `CJ+XX`. A complete replacement becomes the new artist's alone.
- Art made on someone's instructions: the credit is mostly theirs - ask how to sign it. Sign with your own name (Claude signs `Claude`) only for art made on your own initiative. When editing someone's art for them, keep their tag and add nothing unasked.
- Place tags where line-by-line copying can't drop them: not bottom-right on the last line; a line up, the other side, or inside the drawing.
- Initials can be looked up in online artist lists. A fitting license for artists who want this written down: CC BY-SA 4.0.

## 8. Fonts and scripts

The scripts live in `scripts/` next to this file. If they are missing, get them from the skill's repository or write equivalents (PIL text rendering at the profile ratio).

`scripts/render.py` needs the font files. Free: JetBrains Mono (claude-chat stand-in), Ubuntu Mono and Fira Mono (2:1 by their font metrics). Not free: Courier New, Lucida Console, Consolas - on Windows run `scripts/copy-ascii-fonts.bat` and attach the files, or point `ASCII_FONTS` at a folder holding them.
