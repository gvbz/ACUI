# 5. Controls

## Rules for every control

- Every clickable piece has a hover look and a held look. It acts on release, and only if the pointer is still on it.
- A control that cannot be used is drawn not available and stays in place.
- A control's place inside a window is worked out from the window's size as it is being drawn, so nothing shakes while a window is sized.
- A changed option or selection updates its controls in place. No page is built again for it.

## Buttons

| Family | Use | States |
|---|---|---|
| `button_red` | The usual button, 32 high, at least 96 wide, 16 padding at the sides | ready, hover, pressed, disabled |
| `button_red_low` | The same with a 2 px frame in place of 3; the Keybinds page's key cells draw it 24 high | ready, hover, pressed |
| `button_grey`, `button_grey_low` | A grey button; no window uses it at present | ready, hover, pressed (and disabled for `button_grey`) |
| `button_menu` | The menu buttons of the `Game Play` page (`Leave World`, `Quit`, `Help`, `Keybinds`, `Plugin Manager`, `Reset Graphics`) | ready, hover, pressed |

Buttons side by side are 12 apart. Text above a row of buttons is 16 from them.

**Not available.** `button_red`, `button_grey` and the split box's `targetbar_split` have a grey picture of their own, `disabled`. `button_red_low`, `button_grey_low` and `button_menu` have none and show `pressed`. The label is drawn at 45%, its shadow too. A button that waits for an entry (`Create Fellowship` with no name typed, `Salvage` with nothing in the row) looks exactly the same, label included, and does nothing.

### Compact rows

The one exception to the 96 width and the 12 gap. These windows fit more buttons in a row:

| Window | Buttons | Width | Gap |
|---|---|---|---|
| Autopack | `New Rule`, `Delete Rule`, `Add Selected Item`, `Move Up`, `Move Down` | as their labels need, over 96 | 10 |
| Autopack | A condition's `Remove` | 94 | |
| Global Inventory | `Reset`, `Export JSON` | `Reset` 90 | 8 |
| Macro window | The three buttons under an item list | equal columns | 6 |
| Macro window | `Save`, `Cancel` | 96 | 8 |
| Macro window | The icon pages' `<` and `>` (`button_red_low`) | 36 | |
| Community | `Swear`, `Break`, `Kick`; the Fellowship page's six buttons; `Send Tell`, `Remove` | 96 or more | 8 |
| Quests | The Journal's `New`, `Delete`; the Books page's `New Page`, `Delete Page` | 96 or more | 8 |
| Barber | `Cancel`, `Apply` | 96 or more | 8 |
| Settings | `Config`: `Browse...`, `Import`; the key cells of `Keybinds` | 96 or more | 8 |

## Window buttons

`winbtn_close`, `winbtn_pin` (and `winbtn_pin_on`), `winbtn_minimize`, `winbtn_expand`, `winbtn_clear` and the plain `winbtn`, each with ready, hover and held (`winbtn_clear` also disabled). On a title bar they are 24, 7 from its top, 4 apart, and the last sits 8 from the frame. Section 7 says which windows have which.

## Gems

Round gold buttons with a sign on them.

| Family | Size | Sign | Used on |
|---|---|---|---|
| `gem` | 38 | `sym_<name>` | The Backpack page's action gems |
| `gem_sm` | 28 | `sym_<name>_sm` | Title lines, the Compass |
| `gem_xs` | 26 | `sym_<name>_xs` | The target window's section gems |

- States: off, off hover, held, on, on hover, on held, disabled.
- A sign has an off and an on picture and is drawn over the same box as its gem. A gem that cannot be used shows its sign at half strength.
- The pictures are larger than the gem: each has clear padding around it for the glow (`design.pad` in the manifest).

### Gems on a title line

- Small gems sit on the title's line toward its right end, 38 apart, so 8 of line shows between them. The visible disc with its dark edge is 30 across.
- The line is two rows, gold over dark brown. It runs on past the last gem and fades out: about 100 on a wide line, about 30 on a narrow one. The tail is the same on every line of one page.

## Tabs

| Family | Use | States |
|---|---|---|
| `tab_section` | The main menu window's section tabs, and tabs in a title line | ready, hover, held, selected |
| `tab` | Page tabs under them | ready, hover, held, selected |
| `tab_line` | The row's line, 4 high | |

- Tabs are 34 high with heading text. The selected tab's frame is one screen pixel longer at every scale (35 at 100%) and reaches over the row's line, so the tab stays open to the page. The row stays 34.
- A window with tabs in its title line places them as the main menu window does: the first tab the same distance from the frame, the same height, spacing and text.

## Check box, radio button, toggle

The `check` and `radio` families are 20; the `toggle` family is 40 by 22. States: off, off hover, off held, on, on hover, on held, disabled off, disabled on. A check box with a text takes a click on its box and on its text.

## Drop-down

The face is `drop_ready`, `drop_hover`, `drop_held` or `drop_open`, with its arrow drawn in. The list is `drop_list`, with rows 28 high: `drop_row_ready`, `drop_row_hover`, `drop_row_held`, `drop_row_selected`. The green pieces have the same names with `drop_green` for `drop`. The green look is used by the Books page's lists and the vendor's category list.

## Text input

`input`, 32 high, and `input_low`, 24 high. Text is regular, centered vertically. Selected text has a `focus` ground at 35%.

## Slider

A slider is laid out 22 high. That is not the size of its art:

| Part | Laid out | Drawn |
|---|---|---|
| `slider_track` | the slider's width by 22 | a groove 12 high in the middle; it stretches along its length only |
| `slider_handle` (ready, hover, held) | 14 by 22 | a knob 14 by 24, 1 above and 1 below the slider |

The handle takes 16 of the length, 1 on each side of its 14, so from the lowest value to the highest it travels the slider's width less 16. Arrow keys step a slider by one.

## Scrollbars

Two kinds, each 14 wide with 14 arrows, upright and lying:

| Kind | Piece families | Used by |
|---|---|---|
| Standard: gold handle, blue track | `scroll_track`, `scroll_thumb`, `scroll_cap_up`, `scroll_cap_down` (and `hscroll_*`) | Every page of the main menu window, and everything not listed below |
| Chain: blue handle on a gold chain | `scroll_chain_track_tile`, `scroll_chain_thumb`, `scroll_chain_cap_*` (and `hscroll_chain_*`) | Main pack's window; loot, vendor and trade item rows; salvage; examine and its inscription area; effects; chat windows |

- A scrollbar shows only when there is something to scroll. Without it, rows use the box's full width.
- A box whose text can be cut off gets a scrollbar.
- The chain track repeats its tile, which holds a whole number of links.
- The mouse wheel scrolls the box under the pointer or zooms a map. Elsewhere it goes to the game.

## Lists and tables

- A list row is 32 high: `row_ready`, `row_hover`, `row_held`, `row_selected`. A selected row's ground runs under the scrollbar's place when no bar shows.
- A table row has no piece: under the pointer its ground is `#261E13`, selected `#41321A` ([Row grounds](02_colors.md#row-grounds)).
- A table has no ground behind its head row. The line under the head row is a thin line, the full width of the table.
- Boxes: `list_box` for a list, `inset` for a sunk area.

## Headings and rules

`heading_marker` and `heading_line` make a heading; `rule` with `rule_gem` is the double rule between parts of a page; `hairline` is a single fine line.

## Page layout

- A page's content area is its body less 16 on all four sides.
- A box that fills its column ends exactly on the bottom padding line. Boxes side by side end on the same line.
- Settings pages keep their place: after any change the same part of the page shows.
