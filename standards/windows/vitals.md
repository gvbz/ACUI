# Vitals

![Vitals in one row: red health, gold stamina and blue mana bars end to end, each with its numbers](../images/vitals.png)

Health, stamina and mana as three bars, always on screen. The bars sit in a row, stack, or stand upright.

## Layout

| Part | Size |
|---|---|
| Frame | 2 on each side: the [thin border](../04_frames.md#the-thin-border), then a black ground (#000000) |
| Length along the bars | 160 to 1200 for the whole run. In one row or one column each bar is a third of it, end to end with no gap |
| Bar height | Seven steps: 13, 15, 17, 19, 21, 23, 25 |
| Across, stacked | Three bars and 1.5 above and below: 42 to 78 |
| Across, one row | One bar and 1.5 above and below: 16 to 28 |
| Numbers | Bold, centered on each bar, #F9F9F3 with a 1 px black edge. 10 at bar height 13, one more per step, 16 at 25 |

A window with nothing set starts at length 210 and bar height 17. The default layouts start the vitals in one row; see [screen.md](screen.md).

Each bar picture is 600 long. A longer bar repeats the picture's middle every 30, starting 70 in, and keeps the picture's right end whole. A bar is never stretched. The empty part shows the black ground.

### Forms

![Vitals stacked: three full-length bars one under another, Health on top, the two buttons at the bottom left](../images/vitals_stacked.png)

| Form | Layout |
|---|---|
| Horizontal, one row | Health, Stamina, Mana from left to right |
| Horizontal, stacked | One under another, Health on top |
| Vertical, stacked | Side by side, Health at the left |
| Vertical, one column | Mana at the top, Stamina, Health at the bottom |

![Vitals vertical and stacked: three upright bars showing percentages, the two buttons at the bottom right](../images/vitals_vertical.png)

Horizontal bars show current and maximum: `690/690`. Vertical bars show a percentage: `100%`.

### Buttons

| Button | Tooltip | Does |
|---|---|---|
| ![Change Orientation button](../images/vitals_orientation_button.png) | `Change Orientation` | Switches between horizontal and vertical |
| ![Split button](../images/vitals_split_button.png) | `Split` in the stacked forms, `Stack` in the others | `Split` puts the bars end to end. `Stack` puts three full-length bars together |

Each button is 18 by 18, 2 apart, 2 in from the frame's edges. Horizontal: side by side at the bottom left. Vertical stacked: side by side at the bottom right. One column: one above the other at the bottom right.

## Pieces

| Family | Used for |
|---|---|
| `vital_health_full` | Health bar, one picture per bar height |
| `vital_stamina_full` | Stamina bar, one picture per bar height |
| `vital_mana_full` | Mana bar, one picture per bar height |
| `vitals_orient` | `Change Orientation` button |
| `vitals_split` | `Split` button, in the stacked forms |
| `vitals_stack` | `Stack` button, in the row and column forms |
| `tooltip` | Button tooltips |

## Behavior

- **Numbers:** a click on the vitals shows or hides them. Not while Left Control (Quick-show) is held.
- **Buttons** show only while Quick-show is held. A press on a button never moves or sizes the vitals. Tooltips after half a second.
- **Moving:** from anywhere on the vitals, under the rule in [Moving and sizing](../07_windows.md#moving-and-sizing). With the interface unlocked, a drag that starts on the bars moves them; a click there still toggles the numbers.
- **Sizing:** the short sides change the length, the long sides change the bar height in its seven steps. No corners: one direction at a time. In the vertical forms the sides swap.
- **Form, place, length and bar height** are kept per character. All four forms share one place and one size.
- No close or pin button. The vitals [snap](../07_windows.md#snapping).
- Feature pages: [Vitals](../../guide/features/vitals.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/vitals/`](../../layouts/windows/vitals/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `horizontal` | [100%](../../layouts/windows/vitals/horizontal.json), [80%](../../layouts/windows/vitals/horizontal_80.json), [120%](../../layouts/windows/vitals/horizontal_120.json) | [80%](../../layouts/windows/vitals/horizontal_80.png), [100%](../../layouts/windows/vitals/horizontal_100.png), [120%](../../layouts/windows/vitals/horizontal_120.png) |
| `one_column` | [100%](../../layouts/windows/vitals/one_column.json), [80%](../../layouts/windows/vitals/one_column_80.json), [120%](../../layouts/windows/vitals/one_column_120.json) | [80%](../../layouts/windows/vitals/one_column_80.png), [100%](../../layouts/windows/vitals/one_column_100.png), [120%](../../layouts/windows/vitals/one_column_120.png) |
| `one_row` | [100%](../../layouts/windows/vitals/one_row.json), [80%](../../layouts/windows/vitals/one_row_80.json), [120%](../../layouts/windows/vitals/one_row_120.json) | [80%](../../layouts/windows/vitals/one_row_80.png), [100%](../../layouts/windows/vitals/one_row_100.png), [120%](../../layouts/windows/vitals/one_row_120.png) |
| `vertical` | [100%](../../layouts/windows/vitals/vertical.json), [80%](../../layouts/windows/vitals/vertical_80.json), [120%](../../layouts/windows/vitals/vertical_120.json) | [80%](../../layouts/windows/vitals/vertical_80.png), [100%](../../layouts/windows/vitals/vertical_100.png), [120%](../../layouts/windows/vitals/vertical_120.png) |
