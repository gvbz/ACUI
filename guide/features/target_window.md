# Target window

The target window is always on screen while AC++ is on. It shows the selected object with its name and a health or mana meter, switches between peace and combat, and holds the gems that open the main menu window's sections, the Shortcut Menu gem, use and examine buttons, and the main pack. It takes the place of the game's toolbar. Player's view: [Main windows](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#main-windows), [Target window](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#target-window).

## Rules

### Parts

| Part | Click | Tooltip |
|---|---|---|
| Stance picture | Switches peace to the held weapon's combat mode, or a combat mode back to peace, as the game's stance button does | None |
| Community, Spells, Character, World, Settings gems | Open or close a main menu window on that section | The section's name |
| Shortcut Menu gem | Shows or hides the Shortcut Menu | `Shortcut Menu` |
| Hand | Uses the selected object | `Use Selected Object` |
| Magnifying glass | Examines the selected object | `Examine Selected Object` |
| Pack | Opens or closes the main pack's window | `Main Pack Window` |

- Every part acts on release, only if the pointer is still on the same part. A held part shows its pressed look.
- A double click counts as two clicks. The right button does nothing.
- Tooltips open after the pointer rests 0.5 s on a part, not while a part is held or the window is moved.

### Stance picture

- The picture follows the combat mode: a dove in peace, the held weapon's picture in melee, a bow in missile, a spell picture in magic. The window's whole ground is one picture per mode, pack closed or open, pressed or not.
- **Ammunition count,** in missile mode only, on the bow picture: the stack size of the wielded thrown weapons when they stack (largest stack above 1), else of the readied ammunition; at least 1, in white with a 1 px black shadow. Nothing when neither is equipped.

### Section gems

- **Not lit:** a new main menu window opens on that section, on the page the section last showed in this session (its key page the first time), near the front main menu window. Windows already open are left as they are. That window becomes the gem's window.
- **Lit** (a window shows the section): the press closes the gem's own window if it still shows the section, else the front window that shows it.
- A gem is lit while any open main menu window shows its section.
- The section keys never change the gem's window.
- A gem whose section is not available is drawn disabled and does nothing.

### Shortcut Menu gem

Always available. Lit while the Shortcut Menu is shown; a click shows or hides it. Its shown state is kept per character ([Shortcut Menu](shortcut_menu.md)).

### Hand and magnifying glass

- **Hand:** the game's use of the selected object. With nothing selected, the game's use cursor.
- **Magnifying glass:** the game's examine of the selected object. While the examine window already shows the selected object, a click closes it. With nothing selected, the game's examine cursor.

### Pack

- A click opens the main pack's window at its kept place, size and state, or closes it when it is open. The pack picture is open exactly while that window is open.
- **Drop:** an item dropped on the pack goes into the main pack, at its first place. Several selected items follow the Backpack's own rules. An item that is in the trade window is not moved; the notice `Remove that item from the trade before moving it.` shows instead.
- While an item is dragged over the pack, the game's drag-over picture shows on it.

### Selection

- **Name:** the selected object's name as the game's selection bar writes it. For an object the character carries, the text of its tooltip, so a stack shows its count first. Centered, cut with an ellipsis when too long.
- **Meter:** health, when the server has sent the target's health (a creature or a player); else mana, when the server has sent an owned item's mana; else none. A share from 0 to 1. Without a meter the name sits lower, alone on its line.
- **Nothing selected:** no name and no meter. The window stays.

### Far selections

- A selected object in the world is dropped within about a second once it is both far away and out of the camera's view. Far is more than 75 m while the character is outdoors, 25 m while indoors, measured flat between the two positions. The open loot container, the open vendor and the trade partner are never dropped this way, and nothing is while the client's 3D world is hidden.
- An object picked on the [Compass](compass.md) or on a `Nearby` or `Detected` row of [Find Target](find_target.md) is not dropped by that rule. The pick ends when something else, or nothing, is selected.
- Every selected object, picked or not, is dropped when it is gone, at a teleport, at a logout, and once it is more than 192 m away in a straight line.

### Moving

- With the Quick-show key held, a press anywhere on the window moves it, its parts included.
- With the interface unlocked and the key not held, a drag on any place that is not a usable part moves it; a press on a part is that part's.
- Locked and the key not held, it does not move.
- It snaps by the windows' rule (Shift skips it), and other windows snap to it, but nothing stays snapped to it.
- With `Keep UI Windows on Screen` on it stays whole on screen; off, at least 48 of its width stays on screen and it never leaves the top or bottom edge.
- No `Pin`, no `Close`, no sizing; Escape never closes it. It is drawn under every window and a press on it does not bring other windows in front.
- The first time: the default layout's place, at the right edge, on the Auxiliary Menu ([screen](../../standards/windows/screen.md)).

## What it needs from the client

- The selected object: its id, name, place, whether it is in the camera's view, and the health or item mana share the server sent for it; the objects the character carries with their tooltip text.
- The combat mode, the click step of the game's stance button, the wielded and readied missile items with their stack sizes.
- The game's use and examine steps for the selection, with their cursors when nothing is selected.
- The step that moves an item into the main pack, and the list of items in the trade window.
- The main menu window and the main pack's window, to open and close them.

## Options and saved state

- No option of its own. It is always drawn fully solid; `Main Window Opacity` does not change it.
- Its place is kept per computer, as a share of the free room on screen, written once when a drag ends.
- The page each section last showed is kept for the session only.

## Edge cases

- **No selection:** the hand and glass still act (the game's cursors).
- **A section not yet available:** its gem is disabled; no window opens.
- **A screen or scale change:** the window keeps its share of the free room and stays on screen.

## Windows and pieces

- [target_window](../../standards/windows/target_window.md), layout data in [layouts/windows/target_window](../../layouts/windows/target_window/).
- Ground per mode: `toolbar_ground_peace_closed`, `toolbar_ground_peace_open`, `toolbar_ground_peace_pressed_closed`, `toolbar_ground_peace_pressed_open`, and the same four for melee, missile and magic (for example `toolbar_ground_missile_open`).
- Buttons: `toolbar_use`, `toolbar_use_pressed`, `toolbar_examine`, `toolbar_examine_pressed`. Meters: `toolbar_meter_health_empty`, `toolbar_meter_health_full`, `toolbar_meter_mana_empty`, `toolbar_meter_mana_full`. Gems: `gem_xs_off`, `gem_xs_on`, `gem_xs_disabled` and their hover and held looks.
- Opened from it: [main_menu_window](../../standards/windows/main_menu_window.md), [main_pack_window](../../standards/windows/main_pack_window.md), [shortcut_menu](../../standards/windows/shortcut_menu.md), [examine](../../standards/windows/examine.md).
