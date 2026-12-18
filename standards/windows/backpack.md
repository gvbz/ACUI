# Backpack

![Backpack page with its parts numbered: model, equipment, Ratings, the two Ratings gems, the target row, the large gems, burden, packs column, a pack heading and its slots](../images/backpack.png)

The whole inventory in one page of the [main menu window](main_menu_window.md): the character as worn, worn items, ratings, burden, and every open pack under its own heading.

## Layout

The page is 872 by 650 at its normal size, measured from its top left. All parts keep these places when the window grows; only the pack list gets taller.

| Part | Left, top | Size |
|---|---|---|
| Character model | 16, 16 | 190 by 245 |
| Equipment places | from 222, 16 | 24 places, each a 40 slot |
| `Ratings` heading, with two small gems | 508, 16 | 250 wide |
| Four rating rows | 508, 44 | 250 by 28 each |
| `Select Target`, small gem | 508, 164 | 28 |
| Target name box | 544, 165 | 198 by 26 |
| Five large gems | 562, 223 | 38 each, one every 48 |
| Burden meter | 774, 25 | 18 by 158 |
| Packs column | 806.5, 16 | 40 slots, one every 46, up to 13 |
| Pack list | 16, 275 | 776 wide, down to 16 above the page's foot |

Equipment places, offsets from the equipment area's top left (left, top). The left column on screen holds the right wrist and ring: the character faces the viewer.

| Left | Places (top) |
|---|---|
| 0 | neck (0), trinket (45), right wrist (90), right ring (136), shield (205) |
| 50 | upper arm (70), lower arm (115), hand (160) |
| 95 | head (26), chest (70), abdomen (115) |
| 140 | upper leg (115), lower leg (160), foot (205) |
| 185 | left wrist (90), left ring (136), weapon (205) |
| 228 to 230 | cloak (230, 45), shirt (230, 90), pants (230, 136), ammunition (228, 205) |
| top row | sigils 1, 2 and 3 at left 148, 188 and 228, top 0; shown once their Aetheria is unlocked |

- **Ratings rows:** `Damage`, `Damage Resist`, `Critical Damage`, `Critical Damage Resist`. Name 8 in from the left; value bold `#79D279`, 8 in from the right. The first and third rows have black at 28% behind them. The heading's gems are `Auto Combine` and `Recharge Equipment`.
- **Target name box:** black at 45% in a thin line, the name in `#FFFF00`, 8 in from each side; `Target Player` until a player is set.
- **Large gems**, left to right: `Autopack`, `Global Inventory`, `Give Selected`, `Give All`, `Show Protected Items`.
- **Burden meter:** drawn, no piece. Its full height is 300%, in thirds: `#2E8B3D` to 100%, `#D9A520` to 200%, `#BC1C03` above. The percentage, rounded down, sits 5 under it, its right end on the meter's right edge.
- **Packs column:** the main pack, then one place per side pack the character can carry. Beside each pack, 3 to its right, a 6-wide meter of how full it is (`#D9A520`).
- **Pack list:** 10 in from its left, 12 from its top. Each open pack: its heading (742 wide), 10, its slots, 17 to a row with 2 between, then 10 to the next heading.

## Pieces

| Family | Used for |
|---|---|
| `slot_equip` | Equipment places |
| `slot_filled`, `slot_empty` | Pack slots, packs column places |
| `slot_selected` | Selected items; an open pack in the column |
| `slot_drop` | Where a drag will land |
| `mark_protected` | Protected item or pack, while `Show Protected Items` is on |
| `gem_sm` with `sym_auto_combine_sm`, `sym_recharge_equipment_sm`, `sym_select_target_sm` | `Ratings` gems and `Select Target` |
| `gem` with `sym_autopack`, `sym_sell_all`, `sym_give_selected`, `sym_give_all`, `sym_show_protected_items` | Large gems (`sym_sell_all` is `Global Inventory`) |
| `heading_marker`, `heading_line`, `hairline` | `Ratings` and pack headings; `hairline` under the `Ratings` gems |
| `list_box`, `scroll_track`, `scroll_cap_up`, `scroll_cap_down`, `scroll_thumb`, `scroll_thumb_ridges` | Pack list box and its scrollbar |
| `menu_frame`, `menu_row`, `menu_arrow` | Item, pack and heading menus |
| `tooltip` | Tooltips |

## Behavior

- **Packs column.** A click opens or closes that pack's block; open packs show `slot_selected`. The first time only the main pack is open; open packs are kept per character. Tooltip `Main Pack`, or `<name> (<items>/<slots> items)`. Empty places show the game's empty-pack symbol, no tooltip. Drag a pack up or down to reorder; onto a slot of another pack to move its contents; to the ground to drop it. Right click: `Examine` (not on the main pack), then `Protect Pack` or `Unprotect Pack` (not on a focus, not while a series of moves runs). A focus holds nothing.
- **Pack heading.** A right click on the name opens `Rename Pack`. The name becomes a 162 by 24 field, text `#F6EAB3`, name selected. Enter keeps it; Escape or a click elsewhere keeps the old one; an empty name goes back to the default. At most 24 characters. Kept per character, on the client only.
- **Item menu:** `Examine` (one item), `Select All` (one item, not worn or protected, with more of its kind), `Split Stack` (one stack of 2 or more, not worn), `Move to Pack` (list of packs, main pack first, no foci), `Sort Pack` (the clicked item's pack; list `Item Type`, `Weight`, `Value`; not available on a protected pack; the menu does not open during a series), `Protect Items`, `Unprotect Items`. See [Right-click menus](../08_menus_and_tooltips.md#right-click-menus).
- **Selection and the model.** Selection and dragging follow [Selection](../06_slots.md#selection) and [Dragging](../06_slots.md#dragging); one selection covers this page and the [main pack's window](main_pack_window.md). A worn item is picked by the body part under the pointer (the outermost where items overlap) and acts as on its equipment place; a click on it blinks it once on the model, about 0.4 s. Weapons, shields, casters, jewelry, cloak, trinket and ammunition are not picked. A drop on the model wears the item; one that cannot be worn shows `That item cannot be equipped there.`
- **Ratings** show the server's totals, from an appraisal of oneself that opens no window, asked for when the page opens and when worn items or enchantments change. An en dash shows before the first answer; a total the server does not send is `0`.
- **Gems and sizing.** `Auto Combine` and `Recharge Equipment` are toggles, off at first, kept per character; `Show Protected Items` is on at first. The bottom edge makes the page and its pack list taller ([Sized pages](main_menu_window.md#sized-pages)). The wheel over the list scrolls it.
- Feature pages: [Inventory](../../guide/features/inventory.md), [Packs](../../guide/features/packs.md), [Sort Pack](../../guide/features/sort_pack.md), [Protected items and packs](../../guide/features/protected_items.md), [Give Selected and Give All](../../guide/features/give_selected_and_give_all.md), [Auto Combine and Recharge Equipment](../../guide/features/auto_combine_and_recharge.md), [Autopack](../../guide/features/autopack.md), [Global Inventory](../../guide/features/global_inventory.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/backpack/`](../../layouts/windows/backpack/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `page` | [100%](../../layouts/windows/backpack/page.json), [80%](../../layouts/windows/backpack/page_80.json), [120%](../../layouts/windows/backpack/page_120.json) | [80%](../../layouts/windows/backpack/page_80.png), [100%](../../layouts/windows/backpack/page_100.png), [120%](../../layouts/windows/backpack/page_120.png) |

## From the game

Item icons with their underlays, the empty-slot symbol of each equipment place, the empty-pack symbol, the side packs' icons, and the character's live model. See [Icons](../../guide/09_game_art.md#icons).
