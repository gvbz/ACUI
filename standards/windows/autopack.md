# Autopack

![The Autopack window: the rule table, the buttons under it, the Rule editor with one condition, and the bottom row](../images/autopack.png)

Rules that move items into chosen packs. Each rule names a pack and up to 8 conditions; `Autopack` runs the rules over the carried items.

## Layout

882 by 700 outside, not sizable. No title bar: one folder tab `Autopack` on the tab row (36) and `Close` at its right, in the main menu window's place. Content is 16 in from every inside edge (842 wide); every piece's left and right edge is on those two lines.

| Part | Top | Size and parts |
|---|---|---|
| Rule table | 52 | 842 by 255: head 29, seven rows of 32 |
| Buttons | 321 | `New Rule` 112, `Delete Rule` 118, `Add Selected Item` 168, `Move Up` 102, `Move Down` 118, 10 apart; `Import` 100 at the right end |
| Heading `Rule` | 369 | Across the content |
| Name row | 403 | Name field 400 at the left; `Backpack` label and its drop-down (150) at the right, 12 apart |
| Conditions box | 443 | Down to 8 above the bottom row (193 high) |
| Bottom row | 644 | `Add Condition` 148 at the left; `Clear All` 118 and `Autopack` 118 at the right, 12 apart |

Table columns, from the table's left: an on/off check box at 10, `#` from 36 to 84 (right-aligned, room for three digits), `Rule` from 92 to 262, `Matches` from 262 to 720, `Backpack` from 720 to the end. Cells keep 8 from their column's edges. The head is drawn in `#070708` with its labels in `#CAB06D` and does not sort. `#` and `Matches` are grey (`#A8A49A`), `Backpack` green (`#79D279`); the name of a rule that is off is `#7D7A73`.

A condition line in the box: the field drop-down (168) at 7, the test drop-down (130) at 185, the value from 323, and `Remove` (94) 9 from the box's right. The value is a field (`Name`, `Inscription`, `Value`), a drop-down (`Object Class`, `Material`), or check boxes in three columns 136 apart and 26 down (`Coverage`, `Equip Slot`). Lines are 8 apart; the box scrolls when they do not fit.

## Pieces

| Family | Used for |
|---|---|
| `frame_thin`, `shadow_panel`, `tile_stone`, `tile_grain`, `tile_cloud` | Frame and ground ([The window frame](../04_frames.md#the-window-frame)) |
| `tab_section`, `tab_line` | The `Autopack` tab and its row |
| `winbtn_close` | Close |
| `list_box` | The table box and the conditions box |
| `scroll_track`, `scroll_cap_up`, `scroll_cap_down`, `scroll_thumb`, `scroll_thumb_ridges` | Their scrollbars, only when needed |
| `row` | Table rows (selected: the rule in the editor) |
| `check` | The on/off boxes and the body part and slot boxes |
| `button_red` | Every button |
| `heading_marker`, `heading_line` | The `Rule` heading |
| `input` | The name field and the value fields |
| `drop`, `drop_list`, `drop_row` | `Backpack`, field, test and value drop-downs |
| `tooltip` | A rule's whole `Matches` text |

## Behavior

- Opened and closed by the `Autopack` gem on the Backpack page and by the key command `Autopack` (no key at first). Moved by its tab row; it snaps; Escape closes it ([Moving and sizing](../07_windows.md#moving-and-sizing)). Its place is saved per computer.
- Rules are checked from the top; the first rule that is on and matches decides the pack. All of a rule's conditions must match; a rule with none matches nothing. Up to 256 rules, one list per character.
- Packs: `Main Pack` and `Pack 1` to `Pack 8`, counted down the packs column, foci not counted.
- Tests: `Name` and `Inscription` `matches` (case kept, `|` between choices, `^` and `$` hold a choice to the start or end); `Object Class` and `Material` `is`; `Coverage` and `Equip Slot` `is` or `includes`; `Value` `at least` or `at most`.
- A click on a row puts its rule in the editor. Hovering `Matches` shows the whole text in a tooltip.
- `Delete Rule` asks nothing. `Clear All` asks `Clear all rules?` with `Clear All` and `Cancel` ([Question windows](../07_windows.md#question-windows)). Each button is drawn not available when it cannot act.
- `Add Selected Item` makes a rule from the selected item: its exact name (`^<name>$`), its class, its coverage, slot and material when it has them, and the pack it is in.
- `Autopack` moves each item of the main pack and the side packs to its rule's pack. Worn items, packs, foci, protected items and items in a protected pack stay; an item already in its rule's pack stays; a full or missing pack leaves the item. Progress shows at the pointer (`Moving Items: 4 of 23`); Escape stops it. Not available while a series of moves runs or with no rule on.
- `Import` opens a file picker for `.utl` loot profiles and adds their `Keep #` rules after the existing ones. One chat line tells what was added and skipped.
- `Enable Autopack` off (Settings, Game Play) closes the window and turns the gem and the key off.
- Feature pages: [Autopack](../../guide/features/autopack.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/autopack/`](../../layouts/windows/autopack/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `no_rules` | [100%](../../layouts/windows/autopack/no_rules.json), [80%](../../layouts/windows/autopack/no_rules_80.json), [120%](../../layouts/windows/autopack/no_rules_120.json) | [80%](../../layouts/windows/autopack/no_rules_80.png), [100%](../../layouts/windows/autopack/no_rules_100.png), [120%](../../layouts/windows/autopack/no_rules_120.png) |
| `rule_selected` | [100%](../../layouts/windows/autopack/rule_selected.json), [80%](../../layouts/windows/autopack/rule_selected_80.json), [120%](../../layouts/windows/autopack/rule_selected_120.json) | [80%](../../layouts/windows/autopack/rule_selected_80.png), [100%](../../layouts/windows/autopack/rule_selected_100.png), [120%](../../layouts/windows/autopack/rule_selected_120.png) |
| `rules_filled` | [100%](../../layouts/windows/autopack/rules_filled.json), [80%](../../layouts/windows/autopack/rules_filled_80.json), [120%](../../layouts/windows/autopack/rules_filled_120.json) | [80%](../../layouts/windows/autopack/rules_filled_80.png), [100%](../../layouts/windows/autopack/rules_filled_100.png), [120%](../../layouts/windows/autopack/rules_filled_120.png) |

## From the game

The client supplies the item names, object classes, materials, body parts and equip slots for the drop-downs and check boxes, the pack names, and an item's inscription from its appraisal. See [Text](../../guide/09_game_art.md#text).
