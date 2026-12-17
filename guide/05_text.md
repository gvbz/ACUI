# 5. Text and the font

## The font

`fonts/Quattrocento-Regular.ttf` and `Quattrocento-Bold.ttf`. Ship `OFL.txt` with them. Use it for every text except chat rows, which use the player's chosen chat font.

## Styles

`tokens.json` has one entry per style under `text`: size and line height in design pixels, weight, letter spacing in em, color, shadow. Scale the size with the rule of section 4.

The ones you need first:

| Style | Size / line | Weight |
|---|---|---|
| `body`, `button` | 15 / 21 | regular |
| `heading` | 18 / 20 | bold |
| `window_title` | 17 / 22 | bold |
| `tooltip` | 13 / 19 | regular |
| `count` | 12 / 13 | bold |

## Centering on capitals

Text engines center a line on its full height, ascenders and descenders included. With this font that looks low in a box. Center the capital letters instead:

1. The capitals are 0.66 em high (`font.cap_height_em`), taken of the font size in whole pixels at the scale in use.
2. Place the baseline so the capitals' middle is the box's middle: `baseline = round(box middle + cap height / 2)`.
3. Check with a word in capitals against the frame as drawn. It should be within half a pixel.

## Shadows

Window titles and button text carry a dark shadow. Regular text has none.

## Wording

Title case for labels, options, headings, buttons, column names and tooltips. Use the names in the standards' window pages exactly; players know them from the manual.
