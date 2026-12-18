# Auxiliary Menu

![Auxiliary Menu: two rows of eight slots with key labels F1 to F8 and C+F1 to C+F8, items in all but the last slot of each row, counts at bottom right](../images/auxiliary_menu.png)

The server's own shortcut slots 1 to 16, for items only. They are kept by the server and do not change with the Shortcut Menu's page.

## Layout

On the [slot grid](../06_slots.md#the-grid), at 100%:

| Part | Size |
|---|---|
| Slots | 40 by 40, 2 apart both ways, two rows of 8 |
| Padding | 8 on every side; no head |
| Inside | 350 by 98: as wide as the target window and an 8-slot pack window |
| Window | 354 by 102 with the [thin border](../04_frames.md#the-thin-border) outside |

Slots 1 to 8 are the top row, 9 to 16 the bottom row. Key labels and counts are drawn as on the [Shortcut Menu](shortcut_menu.md). Its slots have no slot line.

## Pieces

| Family | Used for |
|---|---|
| `tile_stone`, `tile_grain` | Ground, under black at 75% |
| `slot_empty` | Blank slot: ready, hover, held |
| `slot_filled` | Filled slot: ready, hover, held |
| `mark_protected` | Protected item |
| `tooltip` | Tooltips |

## Behavior

- **Using a slot:** a click, or its key. Default keys: F1 to F8 for the top row, the same keys with C held for the bottom row.
- **Filling:** drop an owned item on a slot. Dragging a slot onto another moves it, and a displaced item moves on. Dragging a slot out clears it.
- **Slot menu** (right click): `Examine` for a carried item, `Set Key...`, `Clear Slot`. See [Right-click menus](../08_menus_and_tooltips.md#right-click-menus).
- **Size** follows [Interface Scale](../01_sizes_and_scale.md#interface-scale) only; the Shortcut Menu's own scale does not apply. Not sizable.
- **No head, pin or close button.** It moves from anywhere on it, under the rule in [Moving and sizing](../07_windows.md#moving-and-sizing), and [snaps](../07_windows.md#snapping).
- **Shown** while `Show Auxiliary Shortcut Menu` is on (Settings, Game Play, `Shortcut Menu Options`; on at first).
- **Ground opacity** follows `Shortcut Menu Opacity`.
- **Default place:** the bottom right corner. The [target window](target_window.md) sits on it.
- Feature pages: [Auxiliary Menu](../../guide/features/auxiliary_menu.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/auxiliary_menu/`](../../layouts/windows/auxiliary_menu/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `items` | [100%](../../layouts/windows/auxiliary_menu/items.json), [80%](../../layouts/windows/auxiliary_menu/items_80.json), [120%](../../layouts/windows/auxiliary_menu/items_120.json) | [80%](../../layouts/windows/auxiliary_menu/items_80.png), [100%](../../layouts/windows/auxiliary_menu/items_100.png), [120%](../../layouts/windows/auxiliary_menu/items_120.png) |

## From the game

Item icons and counts. The slots' contents come from the server. The rest: [../../guide/09_game_art.md](../../guide/09_game_art.md).
