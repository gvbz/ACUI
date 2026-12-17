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
| `guide/` | How to build it: drawing frames from their slices, scaling, building a window step by step, and what a client must supply itself. |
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

## What a client supplies itself

ACUI has no item icons, spell icons, character pictures, maps or other game art. A client reads those from the user's own game files (`portal.dat` and the others), as the fork does. The guide lists every place where the interface shows game art and what it needs there.

## The code

ACUI has no client code. The interface's Unreal Engine code is in the fork, under the fork's license: https://github.com/gvbz/ACE

## License

- Everything in this repository is under the MIT license (`LICENSE`), with the exceptions below.
- `fonts/`: Quattrocento is under the SIL Open Font License 1.1 (`fonts/OFL.txt`).
- `assets/game/`: these pictures come from the game's files and are not covered by the MIT license.

## Credits

- The wiki sign uses the logo of the AC Community Preservation Project (ACCPP). Massive thank you for all their efforts with preserving information about the game, and for creating the self-hosted wiki.
- Quattrocento by Pablo Impallari.
