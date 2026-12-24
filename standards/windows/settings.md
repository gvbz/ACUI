# Settings

![The Settings section on its Game Play page: six menu buttons at the left, the interface options in a scroll box at the right](../images/settings_game_play.png)

The `Settings` section of the [main menu window](main_menu_window.md) holds the client's options on five pages: `Game Play`, `Character`, `Chat`, `Config` and `Keybinds`. Every option takes effect at once; there is no `Apply` button.

## Layout

The section fills the main menu window: 880 by 700 outside, the section tab row (42) and the page tab row (36) at the top. Each page's content area is 840 by 582, 16 in from the body's edges ([Page layout](../05_controls.md#page-layout)). On `Game Play` and `Config` a slider row is 47, a drop-down or field row 32, a check row 21 (a toggle row 22), with 10 between rows, 20 between groups, and a heading 20 with 10 under it.

### Game Play

The content area is split into two halves of 412, 16 apart. Left: `Leave World`, `Quit`, `Help`, `Keybinds`, `Plugin Manager`, `Reset Graphics`, menu buttons of 276 by 32, 42 apart, centered in the half. Right: one scroll box, 412 by 582, with the group `User Interface Options` (`Chat Font`, `Chat Font Size`, `Lua Plugin Text Scale`, `Interface Scale`, `Background Color`, `Main Window Opacity`, `Pack Window Opacity`, toggles such as `Snap Windows`, check boxes such as `Self Hosted Wiki Page` with the wiki's address under it, and `Enable Autopack`, `Enable Global Inventory`, `Enable Find Target`) and the group `Shortcut Menu Options`. Game Play has no `Defaults`.

![The Character page: check boxes in groups over two columns](../images/settings_character.png)

### Character

One scroll box, 840 by 538, over two columns of check boxes: `UI Behavior`, `UI Display` and `Grouping` at the left, `Other Players`, `Character Behavior` and `Chat` at the right. Rows 28 apart, 16 between groups. `Defaults` sits on the bottom line at the right.

![The Chat page: the channel table with its chat filter rows, and the two opacity sliders](../images/chat_filters.png)

### Chat

Left: a table 516 wide that fills the content area's height. Its head (two rows of 29) stays in place while the rows scroll. Columns: `Channel` 219, `Main` 92.73, and under `Chat Window` the columns `1` to `4`, 51.05 each. Rows of 29: the 15 channels, then the chat filters, 32 rows under 7 group headings in the head's gold. A heading row has no boxes and a thin line under it. Right, from 24 past the table: the heading `General Options` and the sliders `Inactive Opacity` and `Active Opacity` (0 to 100%). `Defaults` at the bottom right.

![The Config page: option groups in two columns, Defaults at the bottom right](../images/settings_config.png)

### Config

One scroll box, 840 by 538, two columns: 378.14 wide from 10, and the rest from 412.14. Left: `Sound Options`, `Camera Options`, `Rendering Quality Options`, `Input Options`. Right: `Graphics Options`, `Screenshots`. `Defaults` at the bottom right. Among the check boxes of `Graphics Options`: `Terrain Shadows`, `Sky Visibility` and `Far Lights`, one under the other, all on by default.

![The Keybinds page: the group list, the key table, the key file row and Defaults](../images/settings_keybinds.png)

### Keybinds

| Part | Size |
|---|---|
| Group list | 190 wide, rows of 32: `Main Menu`, `Movement`, `Camera`, `Combat`, `UI`, `Emotes`, `Shortcut Menu` |
| Key table | From 24 right of the list to the content's right, 494 high; head 29, rows 30 |
| Columns | `Command` 260.8, `Key 1` 117.06, `Key 2` 117.06, `Gamepad` 117.08 |
| Key cell | A low red button, 24 high, 4 in from its column's sides |
| File row | 12 under the table: `Load File...` (108.98) at the left, the key file's name centered in grey, `Save As...` (98.83) at the right |

## Pieces

| Family | Used for |
|---|---|
| `frame_thin`, `shadow_panel`, `tile_stone`, `tile_grain`, `tile_cloud` | The main menu window's frame and ground |
| `tab_section`, `tab`, `tab_line`, `winbtn_close` | The section row, the page row and Close |
| `button_menu` | Game Play's six buttons |
| `button_red` | `Defaults`, `Load File...`, `Save As...`, and Config's `Browse...` and `Import` |
| `button_red_low` | Keybinds' key cells |
| `list_box` | Every scroll box, the table box and the Keybinds group list |
| `scroll_track`, `scroll_cap_up`, `scroll_cap_down`, `scroll_thumb`, `scroll_thumb_ridges` | The scroll boxes' scrollbar |
| `heading_marker`, `heading_line` | Group headings |
| `check`, `toggle` | Check boxes and toggles |
| `slider_track`, `slider_handle` | Sliders |
| `drop`, `drop_list`, `drop_row` | Drop-downs |
| `input` | The wiki address and the Config folder fields |
| `row` | The Keybinds group list |

## Behavior

- The section's key opens `Game Play`; O opens `Config`; the `Keybinds` button on `Game Play` opens the `Keybinds` page. A Shift-click on a page tab opens the page in another main menu window.
- A slider follows the drag; `Interface Scale` applies when the handle is let go or an arrow key moves it.
- `Defaults` asks `Set every option on this page to its default?` with `Defaults` and `Cancel` ([Question windows](../07_windows.md#question-windows)), then resets only that page.
- Of the Settings pages only `Config` makes the window taller, by its bottom edge; its scroll box grows and `Defaults` stays on the bottom line.
- `Character` options are kept by the server per character, sent at the click. Every other page is saved per computer.
- Keybinds: a click on a key cell shows `Press a Key` in the cell's held look and takes the next key; Escape cancels, Backspace clears. A key already in use asks whether to move it. A click on a row selects it (ground `#41321A`); rows have no hover look. Game keys and clicks in the world do nothing while the page is shown. `Load File...` and `Save As...` ask in a question window with a drop-down or a field.
- Feature pages: [Settings and keys](../../guide/features/settings_and_keys.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/settings/`](../../layouts/windows/settings/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `character` | [100%](../../layouts/windows/settings/character.json), [80%](../../layouts/windows/settings/character_80.json), [120%](../../layouts/windows/settings/character_120.json) | [80%](../../layouts/windows/settings/character_80.png), [100%](../../layouts/windows/settings/character_100.png), [120%](../../layouts/windows/settings/character_120.png) |
| `chat` | [100%](../../layouts/windows/settings/chat.json), [80%](../../layouts/windows/settings/chat_80.json), [120%](../../layouts/windows/settings/chat_120.json) | [80%](../../layouts/windows/settings/chat_80.png), [100%](../../layouts/windows/settings/chat_100.png), [120%](../../layouts/windows/settings/chat_120.png) |
| `config` | [100%](../../layouts/windows/settings/config.json), [80%](../../layouts/windows/settings/config_80.json), [120%](../../layouts/windows/settings/config_120.json) | [80%](../../layouts/windows/settings/config_80.png), [100%](../../layouts/windows/settings/config_100.png), [120%](../../layouts/windows/settings/config_120.png) |
| `game_play` | [100%](../../layouts/windows/settings/game_play.json), [80%](../../layouts/windows/settings/game_play_80.json), [120%](../../layouts/windows/settings/game_play_120.json) | [80%](../../layouts/windows/settings/game_play_80.png), [100%](../../layouts/windows/settings/game_play_100.png), [120%](../../layouts/windows/settings/game_play_120.png) |
| `keybinds` | [100%](../../layouts/windows/settings/keybinds.json), [80%](../../layouts/windows/settings/keybinds_80.json), [120%](../../layouts/windows/settings/keybinds_120.json) | [80%](../../layouts/windows/settings/keybinds_80.png), [100%](../../layouts/windows/settings/keybinds_100.png), [120%](../../layouts/windows/settings/keybinds_120.png) |
