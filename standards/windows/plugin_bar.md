# Plugin bar

![Plugin bar, vertical and pinned: three plugin icons in slots](../images/plugin_bar.png)

The client's plugins as icons. A click opens or closes a plugin's window.

## Layout

At 100%, on the [slot grid](../06_slots.md#the-grid):

| Part | Size |
|---|---|
| Slots | 40 by 40, 2 apart, in one line |
| Icons | 32 by 32, centered in the slot |
| Padding | 8 on both sides of the slots and before the first one |
| Buttons | `Minimize` and `Pin`, 24 by 24, 2 apart, 4 after the last slot, 3 from the end |
| Across | 56 inside the border: the larger of a slot with 8 on both sides and the two buttons with 3 on both sides |
| Frame | The [thin border](../04_frames.md#the-thin-border) outside, the stone ground inside at full strength |

Vertical: the buttons side by side at the bottom, `Minimize` first. Horizontal: `Minimize` above `Pin` at the right end. With three icons the vertical bar is 60 by 167.

- **Slot line:** as on the [Shortcut Menu](shortcut_menu.md): 1 px #907854, corners rounded at 2.
- **Open plugin:** a 2 px outline in #E0C77E just inside the slot line while that plugin's window, or the Plugin Manager, is open.

## Pieces

| Family | Used for |
|---|---|
| `tile_stone`, `tile_grain` | Ground, under black at 75% |
| `slot_filled` | Each slot: ready, hover, held |
| `winbtn_minimize` | `Minimize` |
| `winbtn_pin`, `winbtn_pin_on` | `Pin`, off and on |
| `tooltip` | Tooltips |

## Behavior

- **Entries:** the Plugin Manager and each enabled plugin, in the Plugin Manager's order. Each icon is the plugin's own picture; a plugin without one gets a stock emblem from the client (a gear for the Plugin Manager).
- **Click:** opens or closes that plugin's window (the Plugin Manager's slot opens the Plugin Manager). The icon sits 1 lower while held.
- **Drag** an icon to change the order. It needs Left Control held or an unlocked interface, as in [Moving and sizing](../07_windows.md#moving-and-sizing).
- **Right click:** does nothing.
- **Tooltip:** the plugin's name only, after half a second.
- **`Minimize`:** hides the slots; the bar keeps its buttons. **`Pin`:** hides the border, ground and buttons; the slots stay and still take clicks. Minimized and pinned together, `Minimize` stays visible alone, so the bar comes back without Left Control. See [Pinning](../07_windows.md#pinning).
- **No close button.** `Show plugin bar` and `Horizontal plugin bar` in the Plugin Manager show or hide the bar and set its direction.
- Not sizable. It follows [Interface Scale](../01_sizes_and_scale.md#interface-scale), [snaps](../07_windows.md#snapping), and its place and pin are kept per computer.
- Feature pages: [Status bar](../../guide/features/status_bar.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/plugin_bar/`](../../layouts/windows/plugin_bar/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `horizontal` | [100%](../../layouts/windows/plugin_bar/horizontal.json), [80%](../../layouts/windows/plugin_bar/horizontal_80.json), [120%](../../layouts/windows/plugin_bar/horizontal_120.json) | [80%](../../layouts/windows/plugin_bar/horizontal_80.png), [100%](../../layouts/windows/plugin_bar/horizontal_100.png), [120%](../../layouts/windows/plugin_bar/horizontal_120.png) |
| `vertical` | [100%](../../layouts/windows/plugin_bar/vertical.json), [80%](../../layouts/windows/plugin_bar/vertical_80.json), [120%](../../layouts/windows/plugin_bar/vertical_120.json) | [80%](../../layouts/windows/plugin_bar/vertical_80.png), [100%](../../layouts/windows/plugin_bar/vertical_100.png), [120%](../../layouts/windows/plugin_bar/vertical_120.png) |
