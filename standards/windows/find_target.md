# Find Target

![The Find Target window on its Nearby tab: the filter, the order, the kind boxes and the list of nearby objects with their icons and distances](../images/find_target_nearby.png)

Lists the named objects around the character, watches for names from a list, and alerts when a watched name comes within range. A click on a listed object selects it and makes its place the destination.

## Layout

460 by 476 outside, not sizable. No title bar: the folder tabs `Nearby`, `Detected`, `Watch List`, `Options` on the tab row (36), `Close` at its right. Content is 16 in from the sides and the bottom (420 wide). List rows are 32 high; distances are whole meters (`38 m`) in green (`#79D279`) at the row's right.

### Nearby

Tops are from the inside's top, lefts from its left. `Filter by Name` (420 by 32) at 54; the order drop-down (188 wide) at 96, with `Expand All` on its row 248 from the left; the check boxes `Players`, `Monsters`, `Other` at 138, 16, 146 and 286 from the left; the list from 172 to the bottom. A row: the object's icon (24), its name, its distance. A group row reads `<Group> (<count>)` and has a gold triangle (`#CAB06D`, 10 by 7, pointing down when open). While the list has groups, every row keeps an 18 space before its icon, where a group's triangle sits.

![The Detected tab: the filter and the detected objects, nearest first, with the scrollbar](../images/find_target_detected.png)

### Detected

`Filter by Name` at 54, the list from 96 to the bottom: every object in range whose name matches a watched name that is on, nearest first, with its distance.

![The Watch List tab: the Name field with Exact Name, the watched names, and the three buttons, Add Name and Add Selected Target not available](../images/find_target_watch_list.png)

### Watch List

The `Name` field at 54, from 16 to 12 left of the check box `Exact Name`, which ends at the content's right. The list from 96 to 12 above the buttons. A row: its own check box in the icon's place (20), the name, and `Exact` or `Contains` in grey at the right. Under the list, on the bottom line: `Add Name`, `Add Selected Target`, `Remove`, each as wide as its text needs, 12 apart.

![The Options tab: the Detection and Alerts groups](../images/find_target_options.png)

### Options

| Top | Row |
|---|---|
| 59 | Heading `Detection` |
| 94, 126 | `Watch for Targets`, `Mark Targets in the World` |
| 160.5 | `Detection Range`: its label, the slider (236) under it, the value 12 right of the slider |
| 227 | Heading `Alerts` |
| 258 | `Chat Alert`, its drop-down (188) ending at the content's right |
| 307 | `Sound Alert`, the sound's name in green at the right |
| 345 | `Choose Sound...`, `Use Default`, `Test`, sharing the content's width, 12 apart |
| 388.5 | `Alert Volume`: its label and slider, as `Detection Range` |

## Pieces

| Family | Used for |
|---|---|
| `frame_thin`, `shadow_panel`, `tile_stone`, `tile_grain`, `tile_cloud` | Frame and ground ([The window frame](../04_frames.md#the-window-frame)) |
| `tab_section`, `tab_line` | The four tabs and their row |
| `winbtn_close` | Close |
| `input` | `Filter by Name` and `Name` |
| `list_box`, `row` | The three lists and their rows |
| `scroll_track`, `scroll_cap_up`, `scroll_cap_down`, `scroll_thumb`, `scroll_thumb_ridges` | The lists' scrollbar, only when needed |
| `check` | Kind boxes, `Expand All`, `Exact Name`, watch rows and the options |
| `drop`, `drop_list`, `drop_row` | The order and the chat window |
| `button_red` | Every button |
| `heading_marker`, `heading_line` | `Detection` and `Alerts` |
| `slider_track`, `slider_handle` | `Detection Range` and `Alert Volume` |

## Behavior

- Opened and closed by the key command `Find Target` (Ctrl+F at first) and the `Find Target` gem on the Compass. It opens on `Nearby` every time. Moved by its tab row; it snaps; Escape closes it; its place is saved per computer.
- A left click on a `Nearby` or `Detected` row selects the object in the world and sets its place then as the destination; the destination does not follow it. The object stays selected when it is far away ([Far selections](../../guide/features/target_window.md#far-selections)). No right-click menu.
- `Nearby` lists every named object within `Detection Range`, in groups: `Players`, `Fellow: <name>` for each fellowship member, `Portals`, `NPCs`, `Vendors`, `Corpses`, `Lifestones`, `Signs`, then by name. A group of one is a plain row. A click on the triangle opens or closes a group; `Expand All` shows one row per object. Orders: `Sort by Default`, `Sort by Distance`, `Sort by Name`, `Sort by Relevance` (chosen at first). `Other` is ticked at first, `Players` and `Monsters` are not. The list is made again about once a second, only while the tab is in front.
- Watch List: `Add Name` or Enter adds the field's text; `Exact Name` makes it match the whole name, else it matches anywhere. `Add Selected Target` adds the selected object's name. Up to 128 names, without case. A row's box turns the name off without removing it.
- Options act at once. `Detection Range`: 5 to 240 m by 5, 240 at first. `Alert Volume`: 0 to 100% by 5, 70% at first. `Watch for Targets`, `Chat Alert` (`Main Chat` at first) on; `Mark Targets in the World`, `Sound Alert` off. `Test` plays the sound with `Sound Alert` off too. The watch list and options are saved per character.
- A target is new when it was not detected in the last 30 seconds. New targets of one look share one green chat line, `Target Detected: <Name> (<n> m)`, nearest three, then `, +<k> More`.
- `Enable Find Target` off (Settings, Game Play) stops the watch, the alerts and the window.
- Feature pages: [Find Target](../../guide/features/find_target.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/find_target/`](../../layouts/windows/find_target/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `detected` | [100%](../../layouts/windows/find_target/detected.json), [80%](../../layouts/windows/find_target/detected_80.json), [120%](../../layouts/windows/find_target/detected_120.json) | [80%](../../layouts/windows/find_target/detected_80.png), [100%](../../layouts/windows/find_target/detected_100.png), [120%](../../layouts/windows/find_target/detected_120.png) |
| `detected_filled` | [100%](../../layouts/windows/find_target/detected_filled.json), [80%](../../layouts/windows/find_target/detected_filled_80.json), [120%](../../layouts/windows/find_target/detected_filled_120.json) | [80%](../../layouts/windows/find_target/detected_filled_80.png), [100%](../../layouts/windows/find_target/detected_filled_100.png), [120%](../../layouts/windows/find_target/detected_filled_120.png) |
| `nearby` | [100%](../../layouts/windows/find_target/nearby.json), [80%](../../layouts/windows/find_target/nearby_80.json), [120%](../../layouts/windows/find_target/nearby_120.json) | [80%](../../layouts/windows/find_target/nearby_80.png), [100%](../../layouts/windows/find_target/nearby_100.png), [120%](../../layouts/windows/find_target/nearby_120.png) |
| `nearby_filled` | [100%](../../layouts/windows/find_target/nearby_filled.json), [80%](../../layouts/windows/find_target/nearby_filled_80.json), [120%](../../layouts/windows/find_target/nearby_filled_120.json) | [80%](../../layouts/windows/find_target/nearby_filled_80.png), [100%](../../layouts/windows/find_target/nearby_filled_100.png), [120%](../../layouts/windows/find_target/nearby_filled_120.png) |
| `options` | [100%](../../layouts/windows/find_target/options.json), [80%](../../layouts/windows/find_target/options_80.json), [120%](../../layouts/windows/find_target/options_120.json) | [80%](../../layouts/windows/find_target/options_80.png), [100%](../../layouts/windows/find_target/options_100.png), [120%](../../layouts/windows/find_target/options_120.png) |
| `watch_list` | [100%](../../layouts/windows/find_target/watch_list.json), [80%](../../layouts/windows/find_target/watch_list_80.json), [120%](../../layouts/windows/find_target/watch_list_120.json) | [80%](../../layouts/windows/find_target/watch_list_80.png), [100%](../../layouts/windows/find_target/watch_list_100.png), [120%](../../layouts/windows/find_target/watch_list_120.png) |
| `watch_list_filled` | [100%](../../layouts/windows/find_target/watch_list_filled.json), [80%](../../layouts/windows/find_target/watch_list_filled_80.json), [120%](../../layouts/windows/find_target/watch_list_filled_120.json) | [80%](../../layouts/windows/find_target/watch_list_filled_80.png), [100%](../../layouts/windows/find_target/watch_list_filled_100.png), [120%](../../layouts/windows/find_target/watch_list_filled_120.png) |

## From the game

Object names and icons, the fellowship's members, and each object's kind (player, creature, vendor, portal, corpse, lifestone, sign): [Icons](../../guide/09_game_art.md#icons).
