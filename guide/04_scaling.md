# 4. Scaling and choosing a set

## One rule for sizes

`screen px = round(design px × scale / 100)`, a half rounded to the even number. Do it once per size, not per frame, and lay out in whole pixels. Never draw at a fraction of a pixel: lines blur.

## Which set

| Interface Scale | Nine-slice boxes and tiles | Whole pieces |
|---|---|---|
| 80% | set 80 | set 80 |
| 81 to 87% | set 80 | resampled from set 100 |
| 88 to 99% | set 100 | resampled from set 100 |
| 100% | set 100 | set 100 |
| 101 to 112% | set 100 | resampled from set 120 |
| 113 to 119% | set 120 | resampled from set 120 |
| 120% | set 120 | set 120 |

- **Nine-slice boxes and tiles are never resampled.** A frame is 3, 4 or 5 wide depending on the band, with corners at their own size. That is why the frame is drawn three times over instead of once.
- **Whole pieces between sets** are resampled once from the next larger set to the size the rule gives, then kept and drawn 1:1. Do it when the scale changes, not while drawing. `heading_line` is the exception: it comes from the nine-slices' set.

## The simplest correct client

Support only 80, 100 and 120%. Every piece then comes straight from its set and nothing is resampled. Add the steps between later.

## The Shortcut Menu's own scale

The Shortcut Menu multiplies the Interface Scale by its own setting, 80 to 200% in steps of 10, and rounds. Its pieces come from the nearest of the five sets, 80 to 160 (the percent rounded to 20, a half upward), and are stretched from that set to the menu's size, never resampled. Sets 140 and 160 exist for this.

## Screens

The interface was laid out at 3440x1440 and 100%. The default layouts for other screens change the scale (standards, section 1). A window's place is kept as a share of the free room on screen, so it lands sensibly after a scale or screen change; a window snapped to another follows it.
