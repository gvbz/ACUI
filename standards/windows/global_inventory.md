# Global Inventory

![The Global Inventory tab: the filter row, the category check boxes with Doubles and Worn, and the item table sorted by Character](../images/global_inventory.png)

Searches the saved items of every character on the current server, with their appraised details. The client keeps a store of each character's items as the character plays.

## Layout

1280 by 768 outside at first. Sized on every edge and corner, from 1120 by 500 up to the screen, at most 1720 wide; never narrower than the longest row of check boxes needs to end 16 from the right frame. No title bar: the folder tabs `Global Inventory`, `Characters`, `Settings` on the tab row (36), `Close` at its right. Content is 16 in from the sides and the bottom; the pieces follow a new size as it is dragged.

### Global Inventory tab

| Part | Top | Parts |
|---|---|---|
| Filter row | 52 | `Filter` field 300 at 16, `Reset` 90 at 324, `Export JSON` 130 at 422; the count right-aligned in grey (`#A8A49A`) |
| Categories | 96 | Check boxes `Weapons`, `Armor`, `Clothing`, `Jewelry`, `Cloaks`, `Summons`, `Aetheria`, `Salvage`, `Others`, then `Doubles` and `Worn` with their text in `#F0A046`; 22 high, 16 apart |
| Sub-filters | 126 | The ticked category's finer check boxes, one row per group, rows 30 apart |
| Item table | 12 under the last box row | To 16 above the bottom |

The item table: a 40 column for the item icons, then `Character` 150, `Item Name` 230, `Type` 130, `Effect` 110, `Info` 100, and `Details`, which takes the rest and grows with the window. Head 29, rows of 32. The table's ground is `#070708` inside a thin line; head labels are `#CAB06D`, with a small triangle (9 wide, 6 after the label) on the sorted column. A cut text ends with `...`.

![The Characters tab: the saved characters with their item counts and when they were updated, and Remove under the table](../images/global_inventory_characters.png)

### Characters tab

A table from 52 down to 16 above `Remove` (104 wide, 16 above the bottom): `Character` 300, `Items` 140 in green (`#79D279`), `Updated` in grey (`Now`, `Imported`, or an age such as `12 min ago`). Head 29 and rows of 32, as the item table's.

### Settings tab

Two check boxes at 57 and 91, `Appraise Items Automatically` and `Search Containers While Open`, then `Import VGI Database...` (210 by 32) at 128.

## Pieces

| Family | Used for |
|---|---|
| `frame_thin`, `shadow_panel`, `tile_stone`, `tile_grain`, `tile_cloud` | Frame and ground ([The window frame](../04_frames.md#the-window-frame)) |
| `tab_section`, `tab_line` | The three tabs and their row |
| `winbtn_close` | Close |
| `input` | `Filter` |
| `button_red` | `Reset`, `Export JSON`, `Remove`, `Import VGI Database...` |
| `check` | Categories, sub-filters, `Doubles`, `Worn` and the two options |
| `row` | Table rows: ready, hover, held, selected |
| `scroll_track`, `scroll_cap_up`, `scroll_cap_down`, `scroll_thumb`, `scroll_thumb_ridges` | The tables' scrollbar, only when the rows do not fit |

## Behavior

- Opened and closed by the pyreal gem on the Backpack page (lit while open) and the key command `Global Inventory` (no key at first). Moved by its tab row; it snaps; Escape closes it. Place, size and last tab are saved per computer.
- One category at a time; a check box takes a click on its box or its text. `Doubles` lists items with a doubled cantrip, `Worn` adds worn items.
- `Filter`: every word must match; `"quoted words"` match as a phrase; `word*2` needs the word twice. `Reset` clears the filter, the boxes and the sort. Filter, boxes and sort are saved per computer.
- Sorted by `Character`, A to Z, at first and after `Reset`. A click on a head sorts, again reverses; while weapons are listed, `Info` cycles its values.
- `Character` reads `<Name>`, `<Name> (worn)` or `<Name> (<storage>)`. A row without saved details is drawn in `#7D7A73`.
- Hovering a row shows the item's [hover card](../08_menus_and_tooltips.md#hover-card), for any character's item. A click on a row selects it and puts the item's description in chat; an item this character carries is also selected on the Backpack page and in the world.
- `Export JSON` writes the shown list to a file and names it in chat.
- `Remove` asks `Remove <Name>'s Saved Items?` with `Remove` and `Cancel` ([Question windows](../07_windows.md#question-windows)); it is not available for the character logged in.
- `Appraise Items Automatically` (on at first) appraises new items quietly to save their details. `Search Containers While Open` (on at first) also saves the character's own house storage while it is open. `Import VGI Database...` opens a file picker for a Virindi Global Inventory database and imports the current server's characters.
- `Enable Global Inventory` off (Settings, Game Play) closes the window and draws the gem not available.
- Feature pages: [Global Inventory](../../guide/features/global_inventory.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/global_inventory/`](../../layouts/windows/global_inventory/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `characters` | [100%](../../layouts/windows/global_inventory/characters.json), [80%](../../layouts/windows/global_inventory/characters_80.json), [120%](../../layouts/windows/global_inventory/characters_120.json) | [80%](../../layouts/windows/global_inventory/characters_80.png), [100%](../../layouts/windows/global_inventory/characters_100.png), [120%](../../layouts/windows/global_inventory/characters_120.png) |
| `characters_filled` | [100%](../../layouts/windows/global_inventory/characters_filled.json), [80%](../../layouts/windows/global_inventory/characters_filled_80.json), [120%](../../layouts/windows/global_inventory/characters_filled_120.json) | [80%](../../layouts/windows/global_inventory/characters_filled_80.png), [100%](../../layouts/windows/global_inventory/characters_filled_100.png), [120%](../../layouts/windows/global_inventory/characters_filled_120.png) |
| `inventory` | [100%](../../layouts/windows/global_inventory/inventory.json), [80%](../../layouts/windows/global_inventory/inventory_80.json), [120%](../../layouts/windows/global_inventory/inventory_120.json) | [80%](../../layouts/windows/global_inventory/inventory_80.png), [100%](../../layouts/windows/global_inventory/inventory_100.png), [120%](../../layouts/windows/global_inventory/inventory_120.png) |
| `inventory_filled` | [100%](../../layouts/windows/global_inventory/inventory_filled.json), [80%](../../layouts/windows/global_inventory/inventory_filled_80.json), [120%](../../layouts/windows/global_inventory/inventory_filled_120.json) | [80%](../../layouts/windows/global_inventory/inventory_filled_80.png), [100%](../../layouts/windows/global_inventory/inventory_filled_100.png), [120%](../../layouts/windows/global_inventory/inventory_filled_120.png) |
| `settings` | [100%](../../layouts/windows/global_inventory/settings.json), [80%](../../layouts/windows/global_inventory/settings_80.json), [120%](../../layouts/windows/global_inventory/settings_120.json) | [80%](../../layouts/windows/global_inventory/settings_80.png), [100%](../../layouts/windows/global_inventory/settings_100.png), [120%](../../layouts/windows/global_inventory/settings_120.png) |

## From the game

Item icons with their underlays and overlays, item names, and the appraisal data the texts are made from: [Icons](../../guide/09_game_art.md#icons).
