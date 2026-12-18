# Vitals

Health, stamina and mana as three bars, always on screen while AC++ is on, in place of the game's own vitals windows. The bars sit in one row, stack, or stand upright, and their length and thickness can be changed. A click shows or hides the numbers on them. Player's view: [Vitals](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#vitals).

## Rules

### Forms

| Form | Bars | Text on each bar |
|---|---|---|
| Horizontal, one row | End to end: Health, Stamina, Mana from the left; each a third of the length | Current and maximum |
| Horizontal, stacked | Three full-length bars, Health on top | Current and maximum |
| Vertical, stacked | Three full-length bars side by side, Health at the left | Percentage |
| Vertical, one column | End to end: Mana on top, Health at the bottom; each a third of the length | Percentage |

- The vertical forms are the horizontal ones turned a quarter to the left: bars fill from the bottom up.
- All four forms share one place, one length and one bar height. A change of form keeps the length and the bar height; a form that would reach past a screen edge is moved in.
- A character with no saved form starts in one row.

### What each bar shows

1. **Fill:** current over maximum of that vital, re-read every frame. The fill is rounded to whole pixels, but is empty only at 0 and full only at the maximum. A maximum of 0 shows an empty bar.
2. **Numbers,** horizontal forms: current and maximum with a slash and no spaces, as 690/690.
3. **Percentage,** vertical forms: current over maximum, rounded, with a percent sign, as 100%. 100% only when full, 0% only at 0; anything between shows 1% to 99%.
4. **Colors:** each vital has its own bar picture: health red, stamina gold, mana blue. The empty part shows the black ground. The numbers are white, bold, with a dark edge, centered on their bar by their ink.
5. No warnings, flashes or buff marks on the bars.

### Buttons

Two buttons show only while the Quick-show key (Left Control by default) is held:

| Button | Does |
|---|---|
| `Change Orientation` | Horizontal to vertical, or back; keeps stacked or not |
| `Split` (in the stacked forms) | To one row, or one column |
| `Stack` (in the other two) | Back to stacked |

- Each acts on release with the pointer still on it.
- A press on a button never moves or sizes the vitals.
- Tooltips after half a second.

### Clicks, moving and sizing

1. **A click** (left button pressed and released on the vitals) shows or hides the numbers on all three bars. A double click counts as two clicks.
2. **With Quick-show held,** a press moves or sizes the vitals from anywhere and never toggles the numbers.
3. **With the interface unlocked,** a drag that starts on the bars moves them once it passes the drag threshold; released before that, it is a click.
4. **Sizing:** the short sides change the length, the long sides the bar height, in seven steps. No corners: one direction at a time. In the vertical forms the sides swap.

Sizes, steps and button places: [vitals page](../../standards/windows/vitals.md). Moving and snapping follow [Moving and sizing](../../standards/07_windows.md#moving-and-sizing) and [Snapping](../../standards/07_windows.md#snapping).

## What it needs from the client

- The character's current and maximum health, stamina and mana, as the server sends them.
- The game's own setting for showing vital numbers, which the game's vitals already toggle with a click.
- A way to hide the game's own vitals windows while AC++ is on.
- The current character's name, to keep the form, place and size per character.

## Options and saved state

- **Form, place, length and bar height:** saved per character, when changed.
- **Numbers shown or hidden:** the game's own setting, shared with the original interface; saved per computer. Hidden until first turned on.

## Edge cases

- **No vitals known yet,** or a maximum of 0: empty bars; with numbers on, 0/0 in the horizontal forms and 0% in the vertical ones.
- **A vital above its maximum:** the bar shows full.
- **Changing the form** while the window is open: it switches at once, in the same place.
- **A drag that goes off the vitals** and is released elsewhere: no click.
- The vitals have no close or pin button.

## Windows and pieces

- [Vitals page](../../standards/windows/vitals.md): frame, lengths, bar heights, numbers' sizes, button places.
- Layout data: [layouts/windows/vitals/](../../layouts/windows/vitals/). Default layouts: [layouts/defaults/](../../layouts/defaults/).
- Pieces: `vital_health_full_13` to `vital_health_full_25`, `vital_stamina_full_13` to `vital_stamina_full_25`, `vital_mana_full_13` to `vital_mana_full_25` (one picture per bar height, odd heights 13 to 25), `vitals_orient`, `vitals_split`, `vitals_stack`, `tooltip`.
