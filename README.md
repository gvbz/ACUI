# ACUI

ACUI holds the assets, standards and implementation guide for AC++, the revamped interface developed for the AC:Unreal client (https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md). It is shared here so other client makers can use the art, follow the same rules, or build the whole interface into their own client as they see fit. Over 250 hours of effort went into this project along with the help of real artists, so we wanted to share that with the community.

![The AC++ interface at 3440x1440](images/screen.jpg)

## What is here

| Folder | Contents |
|---|---|
| `assets/` | The interface's textures in five sizes (80, 100, 120, 140 and 160 percent), each with a `manifest.json` that says how every piece is drawn, and `tokens.json` with the colors, text sizes and spacings. |
| `assets/unused/` | Pieces drawn for the interface that it does not use at present. |
| `assets/game/` | A few pictures taken from the game's own files. See the note in that folder. |
| `fonts/` | Quattrocento, with its license. |
| `sounds/` | The `Find Target` chime. |
| `standards/` | The rules of the interface: sizes, colors, text, frames, controls, windows, and a page for each window with its picture. |
| `guide/` | How to build it: drawing frames from their slices, scaling, building a window step by step, and what a client must supply itself; and the feature pages in `guide/features/`, which say what each feature does and the rules a client follows to behave the same. |
| `layouts/` | Every window as data: what the client draws for it, element by element, with its pictures at 80, 100 and 120%; and the four default layouts. |
| `tools/` | A small script that draws a window from its layout file. |
| `images/` | Pictures for this page. |

## The assets at a glance

Every piece in set 100, by family. Names are the files in `assets/100/`.

![Frames and grounds](images/assets_frames.png)
![Buttons, tabs and rows](images/assets_buttons.png)
![Controls and scrollbars](images/assets_controls.png)
![Gems and signs](images/assets_gems.png)
![Slots, marks and meters](images/assets_slots_meters.png)
![Game pictures and unused pieces](images/assets_game_unused.png)

## Built windows

Windows from the client, with the pieces each one is drawn from. More in `standards/windows/`.

![Backpack and Character](images/examples_1.png)
![Standing pieces, packs, loot and vendor](images/examples_2.png)
![Small windows](images/examples_3.png)

## Windows

Every window of AC++, with its page in the standards and its layout data: what the client draws for it, as data, with its pictures at 80, 100 and 120% (see [`layouts/`](layouts/README.md)).

| Window | Page | Layout data |
|---|---|---|
| **Standing pieces** | | |
| The whole screen | [screen.md](standards/windows/screen.md) | [`layouts/defaults/`](layouts/defaults/) |
| Vitals | [vitals.md](standards/windows/vitals.md) | [`layouts/windows/vitals/`](layouts/windows/vitals/) |
| Status bar | [status_bar.md](standards/windows/status_bar.md) | [`layouts/windows/status_bar/`](layouts/windows/status_bar/) |
| Target window | [target_window.md](standards/windows/target_window.md) | [`layouts/windows/target_window/`](layouts/windows/target_window/) |
| Shortcut Menu | [shortcut_menu.md](standards/windows/shortcut_menu.md) | [`layouts/windows/shortcut_menu/`](layouts/windows/shortcut_menu/) |
| Auxiliary Menu | [auxiliary_menu.md](standards/windows/auxiliary_menu.md) | [`layouts/windows/auxiliary_menu/`](layouts/windows/auxiliary_menu/) |
| Plugin bar | [plugin_bar.md](standards/windows/plugin_bar.md) | [`layouts/windows/plugin_bar/`](layouts/windows/plugin_bar/) |
| Combat bar and jump meter | [combat_bar.md](standards/windows/combat_bar.md) | [`layouts/windows/combat_bar/`](layouts/windows/combat_bar/) |
| Scrolling Combat Text and health bars | [combat_text.md](standards/windows/combat_text.md) | [`layouts/windows/combat_text/`](layouts/windows/combat_text/) |
| Compass | [compass.md](standards/windows/compass.md) | [`layouts/windows/compass/`](layouts/windows/compass/) |
| Chat windows | [chat.md](standards/windows/chat.md) | [`layouts/windows/chat/`](layouts/windows/chat/) |
| **Main menu window** | | |
| Main menu window | [main_menu_window.md](standards/windows/main_menu_window.md) | [`layouts/windows/main_menu_window/`](layouts/windows/main_menu_window/) |
| `Backpack` | [backpack.md](standards/windows/backpack.md) | [`layouts/windows/backpack/`](layouts/windows/backpack/) |
| `Community` | [community.md](standards/windows/community.md) | [`layouts/windows/community/`](layouts/windows/community/) |
| `Spells` | [spells.md](standards/windows/spells.md) | [`layouts/windows/spells/`](layouts/windows/spells/) |
| `Character` | [character.md](standards/windows/character.md) | [`layouts/windows/character/`](layouts/windows/character/) |
| `Quests` | [quests.md](standards/windows/quests.md) | [`layouts/windows/quests/`](layouts/windows/quests/) |
| `World` | [world.md](standards/windows/world.md) | [`layouts/windows/world/`](layouts/windows/world/) |
| `Settings` | [settings.md](standards/windows/settings.md) | [`layouts/windows/settings/`](layouts/windows/settings/) |
| **Windows** | | |
| Main pack's window | [main_pack_window.md](standards/windows/main_pack_window.md) | [`layouts/windows/main_pack_window/`](layouts/windows/main_pack_window/) |
| Effects window | [effects.md](standards/windows/effects.md) | [`layouts/windows/effects/`](layouts/windows/effects/) |
| `Link Status` | [link_status.md](standards/windows/link_status.md) | [`layouts/windows/link_status/`](layouts/windows/link_status/) |
| Macro window | [macro_window.md](standards/windows/macro_window.md) | [`layouts/windows/macro_window/`](layouts/windows/macro_window/) |
| `Autopack` | [autopack.md](standards/windows/autopack.md) | [`layouts/windows/autopack/`](layouts/windows/autopack/) |
| `Global Inventory` | [global_inventory.md](standards/windows/global_inventory.md) | [`layouts/windows/global_inventory/`](layouts/windows/global_inventory/) |
| Find Target | [find_target.md](standards/windows/find_target.md) | [`layouts/windows/find_target/`](layouts/windows/find_target/) |
| Wiki window | [wiki.md](standards/windows/wiki.md) | [`layouts/windows/wiki/`](layouts/windows/wiki/) |
| Examine | [examine.md](standards/windows/examine.md) | [`layouts/windows/examine/`](layouts/windows/examine/) |
| Loot | [loot.md](standards/windows/loot.md) | [`layouts/windows/loot/`](layouts/windows/loot/) |
| Vendor | [vendor.md](standards/windows/vendor.md) | [`layouts/windows/vendor/`](layouts/windows/vendor/) |
| `Salvage` | [salvage.md](standards/windows/salvage.md) | [`layouts/windows/salvage/`](layouts/windows/salvage/) |
| `Trade` | [trade.md](standards/windows/trade.md) | [`layouts/windows/trade/`](layouts/windows/trade/) |
| House window | [house.md](standards/windows/house.md) | [`layouts/windows/house/`](layouts/windows/house/) |
| `Barber` | [barber.md](standards/windows/barber.md) | [`layouts/windows/barber/`](layouts/windows/barber/) |
| `Chess` | [chess.md](standards/windows/chess.md) | [`layouts/windows/chess/`](layouts/windows/chess/) |
| **Pop-ups** | | |
| Question windows | [question.md](standards/windows/question.md) | [`layouts/windows/question/`](layouts/windows/question/) |
| Hover card | [hover_card.md](standards/windows/hover_card.md) | [`layouts/windows/hover_card/`](layouts/windows/hover_card/) |
| Right-click menus | [menus.md](standards/windows/menus.md) | [`layouts/windows/menus/`](layouts/windows/menus/) |
| Tooltip | [tooltip.md](standards/windows/tooltip.md) | [`layouts/windows/tooltip/`](layouts/windows/tooltip/) |

## What a client supplies itself

ACUI has no item icons, spell icons, character pictures, maps or other game art. A client reads those from the user's own game files (`portal.dat` and the others), as the fork does. The guide lists every place where the interface shows game art and what it needs there.

## The code

ACUI has no client code. The interface's Unreal Engine code is in the fork, under the fork's license: https://github.com/gvbz/ACE

`tools/` holds a small drawing script; the client's own code is in the fork.

## License

- Everything in this repository is under the MIT license (`LICENSE`), with the exceptions below.
- `fonts/`: Quattrocento is under the SIL Open Font License 1.1 (`fonts/OFL.txt`).
- `assets/game/`: these pictures come from the game's files and are not covered by the MIT license.

## Credits

- The wiki sign uses the logo of the AC Community Preservation Project (ACCPP). Massive thank you for all their efforts with preserving information about the game, and for creating the self-hosted wiki.
- Quattrocento by Pablo Impallari.
