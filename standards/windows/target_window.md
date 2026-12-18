# Target window

![Target window in peace mode, its parts numbered: 1 stance picture (dove), 2 to 7 the six gems, 8 the hand, 9 the magnifying glass, 10 the pack](../images/target_window.png)

Always on screen, with or without a selection. Shows the selected target, switches the combat stance, and holds the gems that open the main menu window's sections.

## Layout

The window is one ground picture of 350 by 69 with the [thin border](../04_frames.md#the-thin-border) outside it: 354 by 73 in all. Not sizable. Places below are from the ground's top left.

| | Part | Place and size |
|---|---|---|
| 1 | Stance picture | The left 65, full height |
| 2 to 7 | Six gems | 26 by 26, 32 apart, from 77 across and 6 down |
| 8 | Hand | 23 by 31 at 65 across, 38 down |
| | Name | Line 157 wide and 16 high at 92 across. 36 down over a meter, 42 down alone |
| | Meter | 157 by 11 at 92 across, 52 down |
| 9 | Magnifying glass | 22 by 31 at 253 across, 36 down |
| 10 | Pack | Right of 275, full height |

The gems, left to right: Community, Spells, Character, Shortcut Menu, World, Settings.

- **Name:** bold serif 12/16 in #F9F9F3 with a 1 px black shadow below, centered, cut with an ellipsis. A carried stack shows its count first.
- **Meter:** health for a creature or a player; mana for an owned item with mana. None for other targets.
- **Ammunition count:** on the bow picture, centered, 5 above the ground's bottom, white (#FFFFFF) with a 1 px black shadow.
- The ground's two gold lines are 5 high, at the top and the bottom.

## Pieces

| Family | Used for |
|---|---|
| `toolbar_ground_peace` | Ground in peace mode: pack closed or open, stance pressed or not |
| `toolbar_ground_melee` | Ground in melee mode, the same four states |
| `toolbar_ground_missile` | Ground in missile mode, the same four states |
| `toolbar_ground_magic` | Ground in magic mode, the same four states |
| `toolbar_use` | Hand, ready or pressed |
| `toolbar_examine` | Magnifying glass, ready or pressed |
| `gem_xs` | Body of each gem |
| `sym_community_xs` | Community gem's sign |
| `sym_spells_xs` | Spells gem's sign |
| `sym_character_xs` | Character gem's sign |
| `sym_shortcut_menu_xs` | Shortcut Menu gem's sign |
| `sym_world_xs` | World gem's sign |
| `sym_settings_xs` | Settings gem's sign |
| `toolbar_meter_health` | Health meter, empty and full |
| `toolbar_meter_mana` | Mana meter, empty and full |
| `tooltip` | Tooltips |

The ground, stance picture and pack included, is never cut from parts or stretched. The meter draws its empty picture, then the full one cut at the share from the left.

## Behavior

- **Stance picture:** a click switches from peace to the mode of the held weapon and back. The pressed ground shows while it is held.
- **Section gems** (Community, Spells, Character, World, Settings): a click opens a main menu window on that section, on the page it last showed. A gem is lit (its sign green) while a window shows its section; a click on a lit gem closes that window. A section that is not available draws its gem disabled, at half color, and it does nothing. See [Gems](../05_controls.md#gems).
- **Shortcut Menu gem:** shows or hides the [Shortcut Menu](shortcut_menu.md). Lit while the menu shows.
- **Hand:** uses the selected target. **Magnifying glass:** examines it.
- **Pack:** opens or closes the main pack's window; the open ground shows while that window is open. An item dropped on the pack goes into the main pack. While an item is dragged over it, the game's drag-over picture shows at the pack's top right, 38 by 38.
- **Tooltips** after half a second: the gem's section name (`Shortcut Menu` for the fourth), `Use Selected Object`, `Examine Selected Object`, `Main Pack Window`.
- Always drawn at full opacity. No pin or close button. Moves under the rule in [Moving and sizing](../07_windows.md#moving-and-sizing).
- **Default place:** the right edge, 102 above the bottom: on the [Auxiliary Menu](auxiliary_menu.md).
- Feature pages: [Target window](../../guide/features/target_window.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/target_window/`](../../layouts/windows/target_window/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `magic` | [100%](../../layouts/windows/target_window/magic.json), [80%](../../layouts/windows/target_window/magic_80.json), [120%](../../layouts/windows/target_window/magic_120.json) | [80%](../../layouts/windows/target_window/magic_80.png), [100%](../../layouts/windows/target_window/magic_100.png), [120%](../../layouts/windows/target_window/magic_120.png) |
| `melee` | [100%](../../layouts/windows/target_window/melee.json), [80%](../../layouts/windows/target_window/melee_80.json), [120%](../../layouts/windows/target_window/melee_120.json) | [80%](../../layouts/windows/target_window/melee_80.png), [100%](../../layouts/windows/target_window/melee_100.png), [120%](../../layouts/windows/target_window/melee_120.png) |
| `missile` | [100%](../../layouts/windows/target_window/missile.json), [80%](../../layouts/windows/target_window/missile_80.json), [120%](../../layouts/windows/target_window/missile_120.json) | [80%](../../layouts/windows/target_window/missile_80.png), [100%](../../layouts/windows/target_window/missile_100.png), [120%](../../layouts/windows/target_window/missile_120.png) |
| `peace` | [100%](../../layouts/windows/target_window/peace.json), [80%](../../layouts/windows/target_window/peace_80.json), [120%](../../layouts/windows/target_window/peace_120.json) | [80%](../../layouts/windows/target_window/peace_80.png), [100%](../../layouts/windows/target_window/peace_100.png), [120%](../../layouts/windows/target_window/peace_120.png) |

## From the game

- The drag-over picture on the pack (the game's own, 0x060011F7).
- The selected target's name, health and mana, and the ammunition count. The rest: [../../guide/09_game_art.md](../../guide/09_game_art.md).
