# Macro window

![Macro window on the Function tab with Auto Buff chosen: the Function Type row of fourteen cells, Casting Items with one caster marked Default and one not carried, and Additional Spells and Items with spells and an item](../images/macro_auto_buff.png)

Sets what a [Shortcut Menu](shortcut_menu.md) slot does: a macro of chat commands, or one of fourteen functions with its options.

## Layout

Outside 612 by 647 (inside 604 by 639), one size on both tabs. No title bar: the tab row (36 high) is the window's head, with the section tabs `Macro` and `Function` and Close at its right. Content 16 in from the sides, 572 wide. `Save` and `Cancel`, 96 by 32 and 8 apart, at the bottom right, 16 from the bottom, on both tabs.

### Macro tab

| Part | Place (from the inside's top left) | Size |
|---|---|---|
| `Macro Name` input | 16, 73 | 410 by 32 |
| `Hotkey`: the slot's key as text, bold green | 438, 73 | 150 wide |
| `Icon`: the chosen icon, radios `All Icons` and `Your Items and Spells` | 16, 115 | icon 40 |
| Search, hint `Find an Item, a Known Spell or an Icon ID` | 16, 165 | 572 by 32 |
| Icon grid | 16, 207 | 14 by 3 cells of 40, rows 42 apart |
| Pager: `<`, page text (`1 / 7 · 293 Icons`, muted), `>` | 16, 341 | buttons 36 wide |
| `Commands, One per Line` area | 16, 404 | 572 by 104; lines 21, 10 in at the sides, 8 at top and bottom |
| Error line, red | 16, 512 | 21 high |
| `Extra Delay Between Commands (ms)` input | 478, 543 | 110 by 32 |

### Function tab

Heading `Function Type` at 50; 14 cells of 40 at 80 across the 572; the chosen function's name at 124; heading `Function Options` at 155, then the options from 183. Cells, in order: `Melee High`, `Melee Medium`, `Melee Low`, `Missile High`, `Missile Medium`, `Missile Low`, `Target Self`, `Wand Spell`, `Element Changer`, `Auto Buff`, `Health Recovery`, `Stamina Recovery`, `Mana Recovery`, `Summon`.

**Item list** (used by the options): a box of three 32 rows (icon 24, name; `Default` in green at the top row's right), the standard scrollbar past three. Under it, 8 below, three buttons in equal columns 6 apart: `Add Selected Item`, `Set as Default`, `Remove`.

- **`Auto Buff`:** `Casting Items` (casters only). `Additional Spells and Items`, 16 under the buttons: rows end in `Spell`, `Item` or `Not Carried`; buttons `Add Selected Item`, `Add Selected Spell`, `Remove`.
- **Recovery:** sliders 196 apart, tracks 140, label above and the value in green at the right: `Combat Threshold`, `Non-Combat Threshold` (5 to 95%, steps of 5) and on `Health Recovery` `Emergency Below` (0 to 95%; 0 is off). `Recovery Priority` at 60 below: a box of five 32 rows, 376 wide (`On` in green or `Off` in grey at a row's right), with `Move Up`, `Move Down`, `Turn On or Off` (189 wide, 7 from the box) at its right; on `Health Recovery` the radios `Normal` and `Emergency` beside the label. `Recovery Items`: a box of three rows with `Add Selected Item` and `Remove` at its right.

![Function tab with Stamina Recovery chosen: the two threshold sliders, Recovery Priority with three methods and its buttons, and an empty Recovery Items box](../images/macro_recovery.png)

- **`Summon`:** `Essences` (essences only); the check box `Autofill Spirit` 20 under the buttons; `Autofill Spirit Below` 40 under that, a 140 slider from 1 to 49 (10 at first).

![Function tab with Summon chosen: Essences with one essence marked Default and one not carried, Autofill Spirit off and Autofill Spirit Below at 10](../images/macro_summon.png)

## Pieces

| Family | Used for |
|---|---|
| `shadow_panel`, `frame_thin`, `tile_stone`, `tile_grain`, `tile_cloud` | [Window frame](../04_frames.md#the-window-frame) and ground |
| `tab_section`, `tab_line` | Tab row |
| `winbtn_close` | Close |
| `input` | Text inputs, the commands area, the search |
| `radio`, `check` | Radio buttons, `Autofill Spirit` |
| `slot_filled`, `slot_selected` | Icon grid, function cells, the chosen one's outline |
| `button_red`, `button_red_low` | Buttons; the pager's `<` and `>` |
| `heading_marker`, `hairline`, `heading_line` | Headings |
| `list_box`, `row` | Item lists and `Recovery Priority` |
| `scroll_track`, `scroll_cap_up`, `scroll_cap_down`, `scroll_thumb`, `scroll_thumb_ridges` | List scrollbars |
| `slider_track`, `slider_handle` | Sliders |
| `tooltip` | Names of icons and functions |

## Behavior

- **Opens** from a slot's menu: `Add Macro...`, or `Edit Macro...` on a slot that has one. On `Function` for a function slot, else on `Macro`.
- **One choice:** a macro or a function, never both. Choosing a function empties the `Macro` tab; choosing an icon or typing there clears the function. `Save` saves the one chosen, whatever tab shows.
- **Macro limits:** name up to 80 characters; up to 8,192 characters and 128 commands and waits; `/wait` from 0 to 3,600,000 ms. The error line says why a macro cannot be saved.
- **`Element Changer`:** `Save` asks `Replace slots 1 to 7 of the top row on this page?`
- **Buttons not available** when they cannot act. `Add Selected Item` takes the one item selected in the Backpack; `Add Selected Spell`, the spell selected in the Spellbook.
- An ordinary window: blocks nothing, moved by its tab row, not sized, no Pin, [snaps](../07_windows.md#snapping). Escape or Close is `Cancel`. Its place is kept.
- **Page lock:** while it is open the Shortcut Menu's page cannot change; `Save` writes to the slot it was opened for.
- Feature pages: [Macros and functions](../../guide/features/macros_and_functions.md), [Auto Buff](../../guide/features/auto_buff.md), [Recovery](../../guide/features/recovery.md), [Summon](../../guide/features/summon.md), [Element Changer](../../guide/features/element_changer.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/macro_window/`](../../layouts/windows/macro_window/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `attack` | [100%](../../layouts/windows/macro_window/attack.json), [80%](../../layouts/windows/macro_window/attack_80.json), [120%](../../layouts/windows/macro_window/attack_120.json) | [80%](../../layouts/windows/macro_window/attack_80.png), [100%](../../layouts/windows/macro_window/attack_100.png), [120%](../../layouts/windows/macro_window/attack_120.png) |
| `auto_buff` | [100%](../../layouts/windows/macro_window/auto_buff.json), [80%](../../layouts/windows/macro_window/auto_buff_80.json), [120%](../../layouts/windows/macro_window/auto_buff_120.json) | [80%](../../layouts/windows/macro_window/auto_buff_80.png), [100%](../../layouts/windows/macro_window/auto_buff_100.png), [120%](../../layouts/windows/macro_window/auto_buff_120.png) |
| `auto_buff_filled` | [100%](../../layouts/windows/macro_window/auto_buff_filled.json), [80%](../../layouts/windows/macro_window/auto_buff_filled_80.json), [120%](../../layouts/windows/macro_window/auto_buff_filled_120.json) | [80%](../../layouts/windows/macro_window/auto_buff_filled_80.png), [100%](../../layouts/windows/macro_window/auto_buff_filled_100.png), [120%](../../layouts/windows/macro_window/auto_buff_filled_120.png) |
| `health_recovery` | [100%](../../layouts/windows/macro_window/health_recovery.json), [80%](../../layouts/windows/macro_window/health_recovery_80.json), [120%](../../layouts/windows/macro_window/health_recovery_120.json) | [80%](../../layouts/windows/macro_window/health_recovery_80.png), [100%](../../layouts/windows/macro_window/health_recovery_100.png), [120%](../../layouts/windows/macro_window/health_recovery_120.png) |
| `health_recovery_filled` | [100%](../../layouts/windows/macro_window/health_recovery_filled.json), [80%](../../layouts/windows/macro_window/health_recovery_filled_80.json), [120%](../../layouts/windows/macro_window/health_recovery_filled_120.json) | [80%](../../layouts/windows/macro_window/health_recovery_filled_80.png), [100%](../../layouts/windows/macro_window/health_recovery_filled_100.png), [120%](../../layouts/windows/macro_window/health_recovery_filled_120.png) |
| `macro` | [100%](../../layouts/windows/macro_window/macro.json), [80%](../../layouts/windows/macro_window/macro_80.json), [120%](../../layouts/windows/macro_window/macro_120.json) | [80%](../../layouts/windows/macro_window/macro_80.png), [100%](../../layouts/windows/macro_window/macro_100.png), [120%](../../layouts/windows/macro_window/macro_120.png) |
| `macro_filled` | [100%](../../layouts/windows/macro_window/macro_filled.json), [80%](../../layouts/windows/macro_window/macro_filled_80.json), [120%](../../layouts/windows/macro_window/macro_filled_120.json) | [80%](../../layouts/windows/macro_window/macro_filled_80.png), [100%](../../layouts/windows/macro_window/macro_filled_100.png), [120%](../../layouts/windows/macro_window/macro_filled_120.png) |
| `mana_recovery` | [100%](../../layouts/windows/macro_window/mana_recovery.json), [80%](../../layouts/windows/macro_window/mana_recovery_80.json), [120%](../../layouts/windows/macro_window/mana_recovery_120.json) | [80%](../../layouts/windows/macro_window/mana_recovery_80.png), [100%](../../layouts/windows/macro_window/mana_recovery_100.png), [120%](../../layouts/windows/macro_window/mana_recovery_120.png) |
| `stamina_recovery` | [100%](../../layouts/windows/macro_window/stamina_recovery.json), [80%](../../layouts/windows/macro_window/stamina_recovery_80.json), [120%](../../layouts/windows/macro_window/stamina_recovery_120.json) | [80%](../../layouts/windows/macro_window/stamina_recovery_80.png), [100%](../../layouts/windows/macro_window/stamina_recovery_100.png), [120%](../../layouts/windows/macro_window/stamina_recovery_120.png) |
| `summon` | [100%](../../layouts/windows/macro_window/summon.json), [80%](../../layouts/windows/macro_window/summon_80.json), [120%](../../layouts/windows/macro_window/summon_120.json) | [80%](../../layouts/windows/macro_window/summon_80.png), [100%](../../layouts/windows/macro_window/summon_100.png), [120%](../../layouts/windows/macro_window/summon_120.png) |
| `summon_filled` | [100%](../../layouts/windows/macro_window/summon_filled.json), [80%](../../layouts/windows/macro_window/summon_filled_80.json), [120%](../../layouts/windows/macro_window/summon_filled_120.json) | [80%](../../layouts/windows/macro_window/summon_filled_80.png), [100%](../../layouts/windows/macro_window/summon_filled_100.png), [120%](../../layouts/windows/macro_window/summon_filled_120.png) |

## From the game

Every icon of the game's data for the grid, the icons of carried items and known spells, the attack pictures, skill and vital icons for the function cells. See [Icons](../../guide/09_game_art.md#icons).
