# Effects window

![Effects window titled Beneficial Spells in Effect: a list of spells with their icons and time left, the chain scrollbar at its right, a line under it, and the description box showing Select a Spell](../images/effects.png)

Lists the spells in effect on the character, beneficial or harmful, with the time left, and describes the selected one. One window serves both lists.

## Layout

Title `Beneficial Spells in Effect` or `Harmful Spells in Effect`, Close only. Inside 360 by 693 as the default layouts open it (outside 368 by 741, as wide as the examine window); 360 by 576 without a default layout; at least 224 high.

| Part | Place | Size |
|---|---|---|
| List box | 12, 10 | 336 wide, down to 10 above the line |
| Rows | | 32 high; spell icon 26, name, time left at the right in the muted color |
| Scrollbar | Inside the list box, at its right | Chain bar, 14 wide, only when there is something to scroll |
| Line | Across the whole inside, 124 above the bottom | 2 high |
| Description box | 12, 10 under the line | 336 by 100 |

- **Description:** the spell's name, bold 15, gold, centered, on one line or two (the second cut with `…`); 6 under it the description, 15, centered. Three lines in all under a one-line name, two under a two-line name; the last is cut with `…`.
- **Nothing selected:** `Select a Spell` in the muted color, centered in the box. No spells: `There are no spells in effect.`
- **Time left** in whole minutes: `59 min`, `<1 min` in the last minute, `1h 12m` from one hour. None for a spell with no end.

## Pieces

| Family | Used for |
|---|---|
| `shadow_panel`, `frame_thin`, `titlebar` | [Window frame](../04_frames.md#the-window-frame) |
| `tile_stone`, `tile_grain`, `tile_cloud` | Ground |
| `winbtn_close` | Close |
| `list_box` | List box |
| `row` | List rows: ready, hover, held, selected |
| `scroll_chain_cap_up`, `scroll_chain_cap_down`, `scroll_chain_thumb`, `scroll_chain_track_tile` | Scrollbar |
| `hairline` | Line between the list and the description |
| `menu_frame`, `menu_row` | Row menu |

## Behavior

- **Opens** from the status bar's two spell signs or the game's keys for the two lists. The other list's sign or key switches the window to that list; the same one again closes it.
- **The list:** one spell of each kind, the strongest (on equal strength the one cast later), sorted by name. Times show only with the character option for spell durations on.
- **Click** a row to select it and show its description. **Right click** selects it and opens a menu with `Examine`.
- **Resting** on a row shows the spell's [hover card](hover_card.md).
- **Sizing:** from the bottom edge only. The list takes the extra height; the line and the description move with the bottom.
- No Pin. It [snaps](../07_windows.md#snapping). Opens at the right edge of the screen, halfway down. Escape closes it ([Stacking and Escape](../07_windows.md#stacking-and-escape)).
- Feature pages: [Status bar](../../guide/features/status_bar.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/effects/`](../../layouts/windows/effects/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `harmful` | [100%](../../layouts/windows/effects/harmful.json), [80%](../../layouts/windows/effects/harmful_80.json), [120%](../../layouts/windows/effects/harmful_120.json) | [80%](../../layouts/windows/effects/harmful_80.png), [100%](../../layouts/windows/effects/harmful_100.png), [120%](../../layouts/windows/effects/harmful_120.png) |
| `list` | [100%](../../layouts/windows/effects/list.json), [80%](../../layouts/windows/effects/list_80.json), [120%](../../layouts/windows/effects/list_120.json) | [80%](../../layouts/windows/effects/list_80.png), [100%](../../layouts/windows/effects/list_100.png), [120%](../../layouts/windows/effects/list_120.png) |
| `list_filled` | [100%](../../layouts/windows/effects/list_filled.json), [80%](../../layouts/windows/effects/list_filled_80.json), [120%](../../layouts/windows/effects/list_filled_120.json) | [80%](../../layouts/windows/effects/list_filled_80.png), [100%](../../layouts/windows/effects/list_filled_100.png), [120%](../../layouts/windows/effects/list_filled_120.png) |
| `selected` | [100%](../../layouts/windows/effects/selected.json), [80%](../../layouts/windows/effects/selected_80.json), [120%](../../layouts/windows/effects/selected_120.json) | [80%](../../layouts/windows/effects/selected_80.png), [100%](../../layouts/windows/effects/selected_100.png), [120%](../../layouts/windows/effects/selected_120.png) |

## From the game

The active enchantments with their spell, kind, strength, start and duration; each spell's name, icon and description. See [Icons](../../guide/09_game_art.md#icons).
