# Layouts

Every window of AC++ as data: what the client draws for it, element by element, and where. Use these files to build the same windows in another client, or to check one you have built. The guide's [Using the layouts](../guide/12_using_the_layouts.md) builds the target window from its file step by step; [`tools/draw_layout.py`](../tools/README.md) draws any window from its file.

The files were written by the client itself while it drew each window, so nothing in them is described from memory: each element is something the client drew, at the place it drew it.

## What is here

| Path | Contents |
|---|---|
| `windows/<window>/<state>.json` | One window in one state at 100% `Interface Scale`: every element it draws, bottom first. `<window>` is the window's page in [`standards/windows/`](../standards/windows/README.md). |
| `windows/<window>/<state>_80.json`, `<state>_120.json` | The same at 80% and 120%. |
| `windows/<window>/<state>_80.png`, `_100.png`, `_120.png` | The window as the client draws it, alone on a clear ground, cut to what it draws (its shadow included). |
| `defaults/default_<width>x<height>.json` | The four default layouts: the options each sets and where each window starts. |
| `defaults/default_<width>x<height>.png` | A plan of each default layout, drawn from its file. |

The windows show test data: made-up names, items and numbers. Game art (icons, the character, maps) shows as plain colored squares or is missing where the test had none; see `game_art` below.

## A window's file

```json
{
  "window": "target_window",
  "state": "peace",
  "scale": 100,
  "size": [354, 73],
  "picture": [0, 0, 354, 73],
  "elements": [ ... ]
}
```

| Field | Meaning |
|---|---|
| `window` | The window's page name. |
| `state` | What the window shows (a page, a tab, a stance, pinned and so on). |
| `scale` | The `Interface Scale` in percent. Every size and position in the file is in pixels at that scale: in the 100% file they are design pixels. |
| `size` | The window's width and height: its outer edge, without its shadow. |
| `picture` | Where the PNG lies, from the window's top left: x, y, width, height. A window with a shadow has a picture that starts above and left of it (negative x and y). |
| `elements` | What the window draws, in drawing order: the first element is at the bottom, each later one is drawn over the ones before it. |

All positions are from the window's top left corner. A rectangle (`rect`, `box`, `clip`) is `[x, y, width, height]`. Positions can have two decimals: the client places some pieces on fractions of a pixel and the drawing rounds them. Colors are sRGB hex, `#RRGGBB`, or `#RRGGBBAA` with an alpha below 255.

## Elements

Every element has a `kind`.

### `piece`

A picture from [`assets/`](../assets).

| Field | Meaning |
|---|---|
| `piece` | The piece's key in a manifest (`assets/<set>/manifest.json`, or the `unused` or `game` manifests). |
| `set` | The set the client drew it from (80, 100, 120, 140 or 160). The Shortcut Menu draws at its own scale, so its pieces can be from another set than the window's scale. |
| `draw` | `nine-slice` (corners kept, edges and middle stretched), `whole` (the picture as it is, scaled to `rect`) or `tile` (repeated from the top left of `rect`). See the [manifests](../guide/02_tokens_and_manifests.md). |
| `rect` | Where the picture is drawn, its clear padding included. |
| `box` | The same less the padding: the piece's own box, the one the standards measure. |
| `margins` | `nine-slice` only: left, top, right and bottom in pixels of the picture, padding included (as `margins` in the manifest). |
| `border_only` | `nine-slice` only, when present: the middle is not drawn. |
| `tint` | When present: the picture is multiplied by this color, alpha included (a window's opacity shows here). |
| `clip` | When present: only this part of `rect` is drawn. A meter draws its full picture cut at its share this way. |
| `rotate` | When present: the picture is turned by this many degrees (negative: to the left) about the center of `rect`, which is its box before the turn. |
| `source` | With `rotate`, when present: only this part of the picture (its pixels: x, y, width, height) is drawn into `rect`. |
| `part` | When present: a picture the client makes from the piece. `frame`: the tab's frame only, its pixels where red is above blue by more than 4, all else clear. `face_mask`: black, with the alpha of the face's pixels (all that is not frame), clear on the frame. `sign_whole`: a drop-down's face drawn taller than its picture, the rows of its arrow kept whole and the plain rows beside them repeated. |

### `text`

| Field | Meaning |
|---|---|
| `text` | The text as drawn. |
| `font` | `Quattrocento-Regular` or `Quattrocento-Bold` ([`fonts/`](../fonts)), or `chat`: the chat's own font, the game's, set by the `Chat Font` and `Chat Font Size` options. |
| `size` | The font size in pixels, not the line's height: `rect` gives that. |
| `size_from` | `line height` when present: the size is the line's height, for the chat font. |
| `color` | The text's color as drawn. On a control that is not available its alpha is lower: `#F9F9F373` is `#F9F9F3` at 45%, on a button's label and its `shadow`. `colors`, when present: every color in the line (a chat line can show the sender in another color). |
| `shadow` | When present: the same text drawn first in `color`, moved by `offset` (x, y). |
| `outline` | Chat font only, when present: the color of the glyphs' outline drawn under them. |
| `rect` | The line's box. A text wrapped over several lines is one element per line. With `align` `left`, the text starts at the box's left; `center`, it is centered in the box; `right`, it ends at the box's right. Its glyphs are centered on the box's height. |
| `ink` | Chat font only: the box the glyphs cover. |
| `ellipsis` | When present: a text too long for its box is cut and ends with an ellipsis. |
| `clip` | When present: only this part is drawn, as in a table's cell narrower than its text. |
| `rotate` | When present: as for pieces; `rect` is the box before the turn. |
| `sample` | `false`: a fixed label of the interface, drawn as written. `true`: data the client fills in (a name, a number, a line of chat, a key); the file shows test data there. |

### `fill`

A plain rectangle: `color`, `rect`, and `clip` when cut. With `radius` (top left, top right, bottom right, bottom left), its corners are rounded; with `outline` (`color`, `width`), a line is drawn inside its edge. The fill's color can be clear with only the outline drawn.

### `line`

A painted line or border: `color`, `width`, and `points`, the line's points in order (x, y). The client smooths its edges.

### `game_art`

A picture from the game's own files: `what` says which, `rect` where. The client supplies these itself (see the guide's [game art](../guide/09_game_art.md)).

| `what` | What goes there |
|---|---|
| `item icon` | An item's icon with its underlay. |
| `spell icon` | A spell's icon. |
| `chess piece` | A chess piece. |
| `game interface picture` | One of the game's own interface pictures (the barber's arrows and color swatches). |
| `creature`, `character` | Scrolling Combat Text's scene only: where a creature and the character stand under their anchors (the top of each one's selection sphere). Not drawn by the client; they show what the numbers are placed against. |

`tint`, when present, multiplies the picture. `effect` `disabled`, when present: the client draws it greyed and darker, as not available.

### `drawn`

A shape the client paints itself.

| `what` | Fields |
|---|---|
| `vertical gradient`, `horizontal gradient` | `stops`: positions in pixels from the box's top (vertical) or left (horizontal) and the color there; between two stops the color changes evenly. `colors`: the stops' colors. |
| `slot line` | A slot's outline: the pixels whose center is inside `rect` with its corners rounded by `radius`, and outside `rect` inset by `width` with its corners rounded by `radius` less `width`. `colors` holds its color. |
| `shape` | A filled shape of the client's own (a plugin's emblem, a mark on the Compass). `colors`: its colors. |
| `map` | Part of the Compass's round map (`textured`: filled with the map's picture). |

`rect` is the shape's bounds and `clip` its cut, as for the other elements.

## The default layouts

`defaults/default_<width>x<height>.json`: the default layout for that screen, at its own `Interface Scale`.

| Field | Meaning |
|---|---|
| `layout`, `screen` | The screen size the layout was made for. |
| `options` | What the layout sets: `Interface Scale`, `Shortcut Menu Scale`, `Shortcut Menu Rows`, `Shortcut Menu Opacity`, `Main Window Opacity`, `Pack Window Opacity`, `Chat Font`, `Chat Font Size` and `Compass Size` (the ring's diameter in design pixels). |
| `windows` | Every window the layout places. |
| `target_window` | The target window's place (it is placed by its own rule). |

Each window:

| Field | Meaning |
|---|---|
| `window` | Its page name; `chat_window_1` to `_4` are the chat windows 1 to 4, `main_menu_window_1` to `_5` the main menu windows in the order they open, `jump_meter` the combat bar's jump meter. |
| `rect` | Where it is on that screen, in screen pixels. |
| `shown` | `true`: on screen from the start. `false`: placed here when the player opens it. |
| `pinned` | Pinned from the start. |
| `own_scale` | The window's own scale in percent (the Shortcut Menu). |
| `anchor` | How it keeps its place on other screens: `across` is `left`, `right` or `center`, `down` is `top`, `bottom` or `center`, and `offset` is the distance in design pixels from that screen edge into the screen, or from the centered place right and down. |
| `snapped` | When present: on each `axis` it follows another `window`: `left of`, `right of`, `above`, `below`, or with its edges lined up with it. After a scale or screen change, a snapped window follows the one it is snapped to; it does not follow a drag. |
| `between` | When present: kept across between the main chat window (with the plugin bar) and the Auxiliary Menu on a narrower screen. |
| `shrink` | When present: and no wider than that room. |

**Which layout a screen gets:** its exact size when it is one of the four; else a screen 2.1 or more times as wide as it is high gets the 3440x1440 layout; else by its height: up to 1200 the 1920x1080 layout, up to 1600 the 2560x1440 layout, above that the 3840x2160 layout. The layout is chosen once, at the first start; places the player saves always win.

## Windows and states

| Window | States |
|---|---|
| [Vitals](../standards/windows/vitals.md) | [`horizontal`](windows/vitals/horizontal.json), [`one_column`](windows/vitals/one_column.json), [`one_row`](windows/vitals/one_row.json), [`vertical`](windows/vitals/vertical.json) |
| [Status bar](../standards/windows/status_bar.md) | [`alarm`](windows/status_bar/alarm.json), [`usual`](windows/status_bar/usual.json), [`warnings`](windows/status_bar/warnings.json) |
| [Target window](../standards/windows/target_window.md) | [`magic`](windows/target_window/magic.json), [`melee`](windows/target_window/melee.json), [`missile`](windows/target_window/missile.json), [`peace`](windows/target_window/peace.json) |
| [Shortcut Menu](../standards/windows/shortcut_menu.md) | [`1_row`](windows/shortcut_menu/1_row.json), [`1_row_pinned`](windows/shortcut_menu/1_row_pinned.json), [`2_rows`](windows/shortcut_menu/2_rows.json), [`2_rows_pinned`](windows/shortcut_menu/2_rows_pinned.json), [`3_rows`](windows/shortcut_menu/3_rows.json), [`3_rows_pinned`](windows/shortcut_menu/3_rows_pinned.json), [`4_rows`](windows/shortcut_menu/4_rows.json), [`4_rows_pinned`](windows/shortcut_menu/4_rows_pinned.json) |
| [Auxiliary Menu](../standards/windows/auxiliary_menu.md) | [`items`](windows/auxiliary_menu/items.json) |
| [Plugin bar](../standards/windows/plugin_bar.md) | [`horizontal`](windows/plugin_bar/horizontal.json), [`vertical`](windows/plugin_bar/vertical.json) |
| [Combat bar and jump meter](../standards/windows/combat_bar.md) | [`jump_meter`](windows/combat_bar/jump_meter.json), [`melee`](windows/combat_bar/melee.json), [`missile`](windows/combat_bar/missile.json) |
| [Scrolling Combat Text and health bars](../standards/windows/combat_text.md) | [`health_bars`](windows/combat_text/health_bars.json), [`numbers`](windows/combat_text/numbers.json) |
| [Compass](../standards/windows/compass.md) | [`holtburg`](windows/compass/holtburg.json) |
| [Chat windows](../standards/windows/chat.md) | [`main`](windows/chat/main.json), [`main_filled`](windows/chat/main_filled.json), [`window_1`](windows/chat/window_1.json), [`window_1_filled`](windows/chat/window_1_filled.json), [`window_2`](windows/chat/window_2.json), [`window_2_filled`](windows/chat/window_2_filled.json), [`window_3`](windows/chat/window_3.json), [`window_3_filled`](windows/chat/window_3_filled.json), [`window_4`](windows/chat/window_4.json), [`window_4_filled`](windows/chat/window_4_filled.json) |
| [Main menu window](../standards/windows/main_menu_window.md) | [`unpinned`](windows/main_menu_window/unpinned.json) |
| [Backpack](../standards/windows/backpack.md) | [`page`](windows/backpack/page.json) |
| [Community](../standards/windows/community.md) | [`allegiance`](windows/community/allegiance.json), [`allegiance_filled`](windows/community/allegiance_filled.json), [`fellowship`](windows/community/fellowship.json), [`fellowship_filled`](windows/community/fellowship_filled.json), [`friends`](windows/community/friends.json), [`friends_filled`](windows/community/friends_filled.json), [`squelch`](windows/community/squelch.json), [`squelch_filled`](windows/community/squelch_filled.json) |
| [Spells](../standards/windows/spells.md) | [`components`](windows/spells/components.json), [`components_filled`](windows/spells/components_filled.json), [`spellbook`](windows/spells/spellbook.json), [`spellbook_filled`](windows/spells/spellbook_filled.json) |
| [Character](../standards/windows/character.md) | [`attributes`](windows/character/attributes.json), [`attributes_filled`](windows/character/attributes_filled.json), [`cantrips`](windows/character/cantrips.json), [`cantrips_filled`](windows/character/cantrips_filled.json), [`information`](windows/character/information.json), [`information_filled`](windows/character/information_filled.json), [`luminance`](windows/character/luminance.json), [`luminance_filled`](windows/character/luminance_filled.json), [`skills`](windows/character/skills.json), [`skills_filled`](windows/character/skills_filled.json), [`titles`](windows/character/titles.json), [`titles_filled`](windows/character/titles_filled.json) |
| [Quests](../standards/windows/quests.md) | [`books`](windows/quests/books.json), [`books_filled`](windows/quests/books_filled.json), [`contracts`](windows/quests/contracts.json), [`contracts_filled`](windows/quests/contracts_filled.json), [`journal`](windows/quests/journal.json), [`journal_filled`](windows/quests/journal_filled.json) |
| [World](../standards/windows/world.md) | [`atlas`](windows/world/atlas.json), [`atlas_filled`](windows/world/atlas_filled.json), [`house`](windows/world/house.json), [`house_filled`](windows/world/house_filled.json), [`house_paid`](windows/world/house_paid.json), [`map`](windows/world/map.json), [`map_filled`](windows/world/map_filled.json) |
| [Settings](../standards/windows/settings.md) | [`character`](windows/settings/character.json), [`chat`](windows/settings/chat.json), [`config`](windows/settings/config.json), [`game_play`](windows/settings/game_play.json), [`keybinds`](windows/settings/keybinds.json) |
| [Main pack's window](../standards/windows/main_pack_window.md) | [`main_pack`](windows/main_pack_window/main_pack.json) |
| [Effects window](../standards/windows/effects.md) | [`harmful`](windows/effects/harmful.json), [`list`](windows/effects/list.json), [`list_filled`](windows/effects/list_filled.json), [`selected`](windows/effects/selected.json) |
| [Link Status](../standards/windows/link_status.md) | [`window`](windows/link_status/window.json) |
| [Macro window](../standards/windows/macro_window.md) | [`attack`](windows/macro_window/attack.json), [`auto_buff`](windows/macro_window/auto_buff.json), [`auto_buff_filled`](windows/macro_window/auto_buff_filled.json), [`health_recovery`](windows/macro_window/health_recovery.json), [`health_recovery_filled`](windows/macro_window/health_recovery_filled.json), [`macro`](windows/macro_window/macro.json), [`macro_filled`](windows/macro_window/macro_filled.json), [`mana_recovery`](windows/macro_window/mana_recovery.json), [`stamina_recovery`](windows/macro_window/stamina_recovery.json), [`summon`](windows/macro_window/summon.json), [`summon_filled`](windows/macro_window/summon_filled.json) |
| [Autopack](../standards/windows/autopack.md) | [`no_rules`](windows/autopack/no_rules.json), [`rule_selected`](windows/autopack/rule_selected.json), [`rules_filled`](windows/autopack/rules_filled.json) |
| [Global Inventory](../standards/windows/global_inventory.md) | [`characters`](windows/global_inventory/characters.json), [`characters_filled`](windows/global_inventory/characters_filled.json), [`inventory`](windows/global_inventory/inventory.json), [`inventory_filled`](windows/global_inventory/inventory_filled.json), [`settings`](windows/global_inventory/settings.json) |
| [Find Target](../standards/windows/find_target.md) | [`detected`](windows/find_target/detected.json), [`detected_filled`](windows/find_target/detected_filled.json), [`nearby`](windows/find_target/nearby.json), [`nearby_filled`](windows/find_target/nearby_filled.json), [`options`](windows/find_target/options.json), [`watch_list`](windows/find_target/watch_list.json), [`watch_list_filled`](windows/find_target/watch_list_filled.json) |
| [Wiki window](../standards/windows/wiki.md) | [`window`](windows/wiki/window.json) |
| [Examine](../standards/windows/examine.md) | [`creature`](windows/examine/creature.json), [`item`](windows/examine/item.json), [`player`](windows/examine/player.json), [`spell`](windows/examine/spell.json) |
| [Loot](../standards/windows/loot.md) | [`chest`](windows/loot/chest.json), [`chest_filled`](windows/loot/chest_filled.json) |
| [Vendor](../standards/windows/vendor.md) | [`buying`](windows/vendor/buying.json), [`buying_filled`](windows/vendor/buying_filled.json), [`items`](windows/vendor/items.json), [`items_filled`](windows/vendor/items_filled.json), [`selling`](windows/vendor/selling.json), [`selling_filled`](windows/vendor/selling_filled.json) |
| [Salvage](../standards/windows/salvage.md) | [`empty`](windows/salvage/empty.json), [`items`](windows/salvage/items.json), [`items_filled`](windows/salvage/items_filled.json) |
| [Trade](../standards/windows/trade.md) | [`items_filled`](windows/trade/items_filled.json), [`other_accepted`](windows/trade/other_accepted.json), [`you_accepted`](windows/trade/you_accepted.json) |
| [House window](../standards/windows/house.md) | [`buy`](windows/house/buy.json), [`buy_ready`](windows/house/buy_ready.json), [`maintenance`](windows/house/maintenance.json), [`maintenance_paid`](windows/house/maintenance_paid.json) |
| [Barber](../standards/windows/barber.md) | [`window`](windows/barber/window.json) |
| [Chess](../standards/windows/chess.md) | [`new_game`](windows/chess/new_game.json), [`not_in_game`](windows/chess/not_in_game.json) |
| [Question windows](../standards/windows/question.md) | [`buy_house`](windows/question/buy_house.json) |
| [Hover card](../standards/windows/hover_card.md) | [`item`](windows/hover_card/item.json), [`spell`](windows/hover_card/spell.json), [`spell_held`](windows/hover_card/spell_held.json) |
| [Right-click menus](../standards/windows/menus.md) | [`drop_down_open`](windows/menus/drop_down_open.json), [`item_menu_with_submenu`](windows/menus/item_menu_with_submenu.json) |
| [Tooltip](../standards/windows/tooltip.md) | [`title`](windows/tooltip/title.json) |
