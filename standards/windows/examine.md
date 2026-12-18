# Examine

![Examine window showing a creature: name in the title bar, kind and level box at the top, nine stat rows over the creature's 3D model](../images/examine_creature.png)

One window shows the details of an item, a spell, a player or a creature. The title bar holds the name of what is examined.

## Layout

All kinds share one width and one height. The text keeps 12 from the frame at the left and 12 before the scrollbar's place at the right; the scrollbar's place is kept free when no bar shows, so text does not move.

| Part | Size |
|---|---|
| Inside width | 360 (368 with the frame) |
| Inside height, as it opens | 1059 in the default layouts, at most the screen's height; 412 without a default layout |
| Least inside height | 240 |
| Value row | 28 high, label left, value right |
| Text line | 21 high; 8 between paragraphs |
| Scrollbar | 14 wide, chain style, shown only while the content does not fit |

### Item

![Examine window showing an item: Value, Burden and Workmanship rows, the item's text, and the empty inscription area at the bottom](../images/examine_item.png)

- `Value`, `Burden` and `Workmanship` rows from 16 under the title bar, then the item's text on the window's ground, with no inner box.
- An item that can be inscribed has the inscription area fixed at the window's bottom: a 2 line (the title bar's foot line) from frame to frame, then the writing area, 122 high, with its own chain scrollbar, always shown. Everything above the line scrolls.
- With a signature, the writing area is 104 high and the signature sits at the right on a line 16 high, 3 under it; the whole block is 18 taller.

### Spell

![Examine window showing a spell: school and icon at the top, a line, then Difficulty, Base Mana, Range and Base Duration rows, the description and the ingredients](../images/examine_spell.png)

- School name with the spell's 32 icon 12 to its right, at the top.
- A line (the title bar's foot line) across the inside at 60, then the value rows from 74.
- Description 10 under the rows; ingredients under it in muted text (`#A8A49A`).

### Player and creature

![Examine window showing a player: heritage, title and killer status beside the level box, stat rows, then Allegiance Name, Armor Level and Ratings groups](../images/examine_player.png)

- Head lines centered at the left (from 12 to 222); at the right a level box 114 wide, at least 59 high, ringed by a 1 thin line (`#907854`). Its caption `Character Level` is small and muted; the level is bold 28 in gold (`#F6EAB3`).
- A 2 line (the title bar's foot line) 8 under the head block; the nine stat rows start 10 under it.
- A player then shows groups under gold, centered headings 21 high: 12 above a heading, 8 under it.
- The 3D model of the player or creature fills the inside's width from under the head block's line to the bottom of the window as it opens, drawn whole and faded behind the rows. It does not scroll. A taller window keeps its size; a shorter one shrinks it to fit.

## Pieces

| Family | Used for |
|---|---|
| `shadow_panel` | Shadow around the window |
| `frame_thin` | Window frame |
| `titlebar` | Title bar; its foot line also under the head block of a spell, player or creature and above an item's inscription area |
| `tile_stone`, `tile_grain`, `tile_cloud` | Ground |
| `winbtn_close` | Close button |
| `scroll_chain_track_tile`, `scroll_chain_cap_up`, `scroll_chain_cap_down`, `scroll_chain_thumb` | Window's scrollbar and the inscription's scrollbar |

## Behavior

- Opens on `Examine` in any right-click menu, on the target window's magnifying glass, or on the `Examine Selected Object` key. The glass or the key again, with the same object selected, closes it.
- While open it follows the selection: a new selection shows a waiting line, then the server's details. A click elsewhere in the world that clears the selection leaves it open and showing what it showed.
- Only the bottom edge sizes it. The height is kept for every kind and saved. Close button only, no pin. It snaps ([Moving and sizing](../07_windows.md#moving-and-sizing), [Snapping](../07_windows.md#snapping)).
- First opens at the right of the screen.
- Inscription: a click in the area starts writing, up to 300 characters. Enter starts a new line. Ctrl+Enter, Tab or a click elsewhere saves; Escape cancels and puts the old text back. `<Inscribe Here>` shows in an empty area the player may write in.
- Feature pages: [Vendor, trade, salvage, loot and examine](../../guide/features/vendor_trade_loot.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/examine/`](../../layouts/windows/examine/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `creature` | [100%](../../layouts/windows/examine/creature.json), [80%](../../layouts/windows/examine/creature_80.json), [120%](../../layouts/windows/examine/creature_120.json) | [80%](../../layouts/windows/examine/creature_80.png), [100%](../../layouts/windows/examine/creature_100.png), [120%](../../layouts/windows/examine/creature_120.png) |
| `item` | [100%](../../layouts/windows/examine/item.json), [80%](../../layouts/windows/examine/item_80.json), [120%](../../layouts/windows/examine/item_120.json) | [80%](../../layouts/windows/examine/item_80.png), [100%](../../layouts/windows/examine/item_100.png), [120%](../../layouts/windows/examine/item_120.png) |
| `player` | [100%](../../layouts/windows/examine/player.json), [80%](../../layouts/windows/examine/player_80.json), [120%](../../layouts/windows/examine/player_120.json) | [80%](../../layouts/windows/examine/player_80.png), [100%](../../layouts/windows/examine/player_100.png), [120%](../../layouts/windows/examine/player_120.png) |
| `spell` | [100%](../../layouts/windows/examine/spell.json), [80%](../../layouts/windows/examine/spell_80.json), [120%](../../layouts/windows/examine/spell_120.json) | [80%](../../layouts/windows/examine/spell_80.png), [100%](../../layouts/windows/examine/spell_100.png), [120%](../../layouts/windows/examine/spell_120.png) |

## From the game

- Every line of an item's appraisal, in the game's order and colors (green or red for a changed value).
- Spell school, icon, description and ingredients from the game's data.
- 3D model of the player or creature, and a player's heritage, title, killer status, allegiance, armor and ratings.
- Icons as in [Icons](../../guide/09_game_art.md#icons).
