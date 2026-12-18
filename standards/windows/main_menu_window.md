# Main menu window

![Main menu window on the Backpack section, with its section row, Pin and Close, and an empty page](../images/menu_backpack.png)

One window holds every game panel: a row of sections along the top, a row of page tabs under it, and the page. Several can be open at once.

## Layout

| Part | Size |
|---|---|
| Window, outside | 880 by 700 |
| Frame | thin, 4 |
| Inside | 872 by 692 |
| Section row | 42 high: 8 above the tabs, then 34-high tabs |
| Page tab row | 36 high: 2 above the tabs, then 34-high tabs |
| Row line | 4 high, at the foot of each row, across the whole width |
| Page | starts 42 below the inside's top on `Backpack`, 78 on every other section |
| `Pin` and `Close` | 24 square, 4 apart, at the right end of the section row; `Close` 9 from the inside's right, both 7 below the inside's top |

- No title bar. The section row takes its place.
- Sections, left to right: `Backpack`, `Community`, `Spells`, `Character`, `Quests`, `World`, `Settings`. `Backpack` has no pages and no page tab row.
- Tabs start at the inside's left and sit side by side with no gap. A section tab is its label's width plus 12 on each side; a page tab, plus 16 on each side. Labels are 18 bold with 0.04 em letter spacing (see [Tabs](../05_controls.md#tabs)).
- Pages, by section: `Community` has `Allegiance`, `Fellowship`, `Friends`, `Squelch`; `Spells` has `Spellbook`, `Components`; `Character` has `Attributes`, `Skills`, `Titles`, `Information`, `Cantrips`, `Luminance`; `Quests` has `Contracts`, `Journal`, `Books`; `World` has `Map`, `Atlas`, `House`; `Settings` has `Game Play`, `Character`, `Chat`, `Config`, `Keybinds`.

### Sized pages

Three pages make the window larger than 880 by 700, by the pixel, never smaller than that, and only up to the screen:

| Page | Edges that size it |
|---|---|
| `Backpack` | bottom |
| `Settings`, `Config` | bottom |
| `World`, `Map` | right and bottom |

Each of these pages keeps its own size, whichever window shows it, across page tabs, closing the window and logging out. A kept size that no longer fits the screen is cut to fit. Every other page shows at 880 by 700.

## Pieces

| Family | Used for |
|---|---|
| `frame_thin` | Window frame |
| `shadow_panel` | Shadow around the window |
| `tile_stone`, `tile_grain` | Ground over the whole inside, tab rows included |
| `tile_cloud` | Clouding over the page |
| `tab_section` | Section tabs (`ready`, `hover`, `held`, `selected`) |
| `tab` | Page tabs (`ready`, `hover`, `held`, `selected`) |
| `tab_line` | Line at the foot of each tab row |
| `winbtn_pin`, `winbtn_pin_on` | `Pin`, off and on |
| `winbtn_close` | `Close` |

- An unselected tab has the ground with an even black at 35% over its face. The selected tab shows the ground as it is, reaches 1 below its row and has no row line under it, so it stays open to the page.
- Tab labels are `#F6EAB3` when selected or under the pointer, `#A8A49A` otherwise.
- `Main Window Opacity` fades the ground and the tab faces together; the frame, the tab frames, the labels and the row lines stay solid. See [Opacity](../04_frames.md#opacity).

## Behavior

- **Opening.** A key, a page tab, or a section gem on the target window. None is open after logging in. The first opens centered on the screen, or at its saved place.
- **Tabs.** A click on a section tab shows that section on the page the window last showed there (its key page the first time). A click on a page tab changes the page. A click on the selected tab does nothing.
- **Shift and click** on a tab opens another window, 24 right and 24 down from the one clicked (kept on screen): a page tab on that page, a section tab on the section's key page.
- **One place per page.** No two windows show the same section and page. Whatever would make a window show what another already shows brings that other window to the front instead and changes nothing else.
- **Keys.** `Backpack` has a key (`B`). Every page of the other sections but `Keybinds` has its own key, set on `Settings`, `Keybinds`. Default keys: `L` opens `Fellowship`, `J` opens `Spellbook`, `K` opens `Skills`, `M` opens `Map`, `O` opens `Config`. The keys act on one window, the one the keys opened. A key whose page that window shows in front closes it; behind, it comes to the front. With no such window, one opens.
- **Section gems** on the target window (`Community`, `Spells`, `Character`, `World`, `Settings`) are lit while any open window shows their section. A press on an unlit gem opens a new window on the page that section last showed; a press on a lit gem closes the window showing it. The keys never change a gem's window.
- **Moving.** By the frame's top line and the empty part of the section row, by the rules of [Moving and sizing](../07_windows.md#moving-and-sizing). It snaps like the other windows ([Snapping](../07_windows.md#snapping)).
- **Pinning.** Pinned, the frame, the tab rows, `Pin` and `Close` are hidden; their room is kept, so the page does not move. A 1 thin border runs along the left, right and bottom outer edges and along the row just above the page, with the ground out to it. Holding `Quick-Show Pinned Windows (Hold)` (Left Control) shows the whole window again. See [Pinning](../07_windows.md#pinning).
- **Escape** closes a main menu window that is not pinned when it was opened last, after the small pop-ups; main menu windows count as any other window. See [Stacking and Escape](../07_windows.md#stacking-and-escape).
- **Saved:** each window's place and pin, and the kept size of the three sized pages.
- Feature pages: [Main menu window](../../guide/features/main_menu_window.md), [Inventory](../../guide/features/inventory.md), [Spells page](../../guide/features/spells.md), [Settings and keys](../../guide/features/settings_and_keys.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/main_menu_window/`](../../layouts/windows/main_menu_window/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `pinned` | [100%](../../layouts/windows/main_menu_window/pinned.json), [80%](../../layouts/windows/main_menu_window/pinned_80.json), [120%](../../layouts/windows/main_menu_window/pinned_120.json) | [80%](../../layouts/windows/main_menu_window/pinned_80.png), [100%](../../layouts/windows/main_menu_window/pinned_100.png), [120%](../../layouts/windows/main_menu_window/pinned_120.png) |
| `unpinned` | [100%](../../layouts/windows/main_menu_window/unpinned.json), [80%](../../layouts/windows/main_menu_window/unpinned_80.json), [120%](../../layouts/windows/main_menu_window/unpinned_120.json) | [80%](../../layouts/windows/main_menu_window/unpinned_80.png), [100%](../../layouts/windows/main_menu_window/unpinned_100.png), [120%](../../layouts/windows/main_menu_window/unpinned_120.png) |
