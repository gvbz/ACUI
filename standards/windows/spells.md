# Spells

![Spellbook page: the spell list, the Schools and Levels filters, the Spell Description box](../images/spellbook.png)

Two pages of the [main menu window](main_menu_window.md): `Spellbook` lists the character's spells with filters and a description; `Components` shows the spell components held and the amounts to keep. The window's frame and tabs are on the main menu window's page.

## Layout

Each page fills the page area under the two tab rows, 872 by 614, with 16 of padding on every side. Both pages split it into two halves, 408 wide, 24 apart (x 16 and x 448).

### Spellbook

| Part | Place and size |
|---|---|
| `Spells` heading, list | heading at y 16; list at x 16, y 44, 408 by 554; rows 32 high with a 28 icon |
| `Schools`, `Levels`, `Spell Description` headings | right half, y 16, 147 and 249 |
| Check boxes | four columns 84 wide, 16 apart, 12 in from each side; rows 21 high, 8 apart |
| `Spell Description` box | x 448, y 281, 408 wide, down to the bottom line |

Check boxes: `Creature`, `Item` over `Life`, `War` over `Void` on the first two columns; `Self` over `Other` on the third, `Harmful` over `Beneficial` on the fourth. `Levels`: `1` to `8`, four to a row, from y 179. A label longer than its column runs past it.

The box has 10 of padding at top and bottom and 12 at the sides: the spell's icon, 32, and its name in `#F6EAB3`; five rows 28 high (`School`, `Difficulty`, `Base Mana`, `Range`, `Base Duration`), the value bold in `#79D279` at the right, the first, third and fifth rows banded; the description in `#F9F9F3`; `Ingredients: ...` in `#A8A49A`. Long text scrolls inside the box.

### Components

![Components page: the Component, Held and Keep table, the Automatically Buy Spell Components toggle](../images/components.png)

| Part | Place and size |
|---|---|
| Table | x 16, y 16, 408 by 582; head row 29, rows 46 |
| Columns | `Component` from 0; `Held` from 214, right-aligned; `Keep` from 290, right-aligned |
| Icon, name | icon 32 at x 8, 4 down; name 10 after it |
| `Keep` field | 80 by 26, 8 from the right, 10 down |
| `Components` heading, toggle | right half, heading at y 16; toggle 40 by 22 at y 48, 12 in, label 8 after it |

Eleven rows, always in this order: the nine scarabs (`Lead Scarab` to `Mana Scarab`), `Prismatic Taper`, `Chorizite`. `Held` is in `#79D279`. The icon's slot has no piece: its bevel is drawn in lines around the game's icon. The table ground is `#070708`, its head text `#CAB06D`.

## Pieces

| Family | Used for |
|---|---|
| `heading_marker`, `hairline`, `heading_line` | Headings |
| `list_box` | Spell list, components table |
| `row` | Spell rows |
| `check` | Filters |
| `inset` | `Spell Description` box |
| `input` | `Keep` fields |
| `toggle`, `tooltip` | `Automatically Buy Spell Components` and its tooltip |
| `menu_frame`, `menu_row` | Spell menu |
| `scroll_track`, `scroll_cap_up`, `scroll_cap_down`, `scroll_thumb`, `scroll_thumb_ridges` | Scrollbars, shown only when there is more to scroll |

## Behavior

### Spellbook

- J opens `Spellbook`. Spells are in the game's spellbook order.
- Filters: a spell shows when its school and its level are checked; with no school and no level checked the list is empty. `Self` and `Other` narrow it by target, `Harmful` and `Beneficial` by effect: inside each pair the checked boxes add up, and a pair with nothing checked does not filter. Kept per character.
- A click selects a spell and shows it in the box. The first spell shown is selected when the page opens, or when the selected one is filtered out.
- A double click puts the spell in the first empty slot of the Shortcut Menu page shown: bottom row first, from the left. With none empty, the notice `No empty slots available.` (see [Notices](../08_menus_and_tooltips.md#notices)). Dragging a spell to a slot places it there.
- Right click: `Examine` (the spell's examine window), `Add to Shortcut Menu`, `Remove from Spellbook`. Remove asks `Remove <name> from the Spellbook?` (`Cancel`, `Remove`). See [Right-click menus](../08_menus_and_tooltips.md#right-click-menus).
- A newly learned spell that the filters admit opens `Spellbook` (or brings it to the front) with the spell selected and scrolled into view.

### Components

- `Keep`: digits only, 0 to 5,000 (`Prismatic Taper` 40,000). Enter or leaving the field sends a changed amount; Escape sends nothing.
- `Automatically Buy Spell Components`, kept per character, shows its name as a tooltip after half a second. While it is on, opening a vendor that sells a component held below its `Keep` asks `Buy Spell Components?` (`Yes`, `No`). `Yes` buys each shortfall up to `Keep`, as one series shown as `Buying Items: <n> of <total>`. `No` buys nothing and asks again only when a vendor is opened again.
- Feature pages: [Spells page](../../guide/features/spells.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/spells/`](../../layouts/windows/spells/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `components` | [100%](../../layouts/windows/spells/components.json), [80%](../../layouts/windows/spells/components_80.json), [120%](../../layouts/windows/spells/components_120.json) | [80%](../../layouts/windows/spells/components_80.png), [100%](../../layouts/windows/spells/components_100.png), [120%](../../layouts/windows/spells/components_120.png) |
| `components_filled` | [100%](../../layouts/windows/spells/components_filled.json), [80%](../../layouts/windows/spells/components_filled_80.json), [120%](../../layouts/windows/spells/components_filled_120.json) | [80%](../../layouts/windows/spells/components_filled_80.png), [100%](../../layouts/windows/spells/components_filled_100.png), [120%](../../layouts/windows/spells/components_filled_120.png) |
| `spellbook` | [100%](../../layouts/windows/spells/spellbook.json), [80%](../../layouts/windows/spells/spellbook_80.json), [120%](../../layouts/windows/spells/spellbook_120.json) | [80%](../../layouts/windows/spells/spellbook_80.png), [100%](../../layouts/windows/spells/spellbook_100.png), [120%](../../layouts/windows/spells/spellbook_120.png) |
| `spellbook_filled` | [100%](../../layouts/windows/spells/spellbook_filled.json), [80%](../../layouts/windows/spells/spellbook_filled_80.json), [120%](../../layouts/windows/spells/spellbook_filled_120.json) | [80%](../../layouts/windows/spells/spellbook_filled_80.png), [100%](../../layouts/windows/spells/spellbook_filled_100.png), [120%](../../layouts/windows/spells/spellbook_filled_120.png) |

## From the game

Spell names, icons, schools, levels and descriptions; the components' icons and their item grounds; the amounts held. See [Icons](../../guide/09_game_art.md#icons).
