# 1. What ACUI is and is not

ACUI holds the assets, standards and implementation guide for AC++, the revamped interface developed for the AC:Unreal client (https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md).

## What you get

- **Textures** in `assets/`, in five sets (80, 100, 120, 140, 160), each with a `manifest.json` that says how every piece is drawn.
- **Design values** in `assets/tokens.json`: sizes, text styles, colors, spacings.
- **Unused pieces** in `assets/unused/`: drawn for the interface, not used by it at present, free to use.
- **A font** in `fonts/`: Quattrocento, under the SIL Open Font License.
- **A sound** in `sounds/`.
- **The standards** in `standards/`: the rules, and a page for each window.
- **The feature pages** in `guide/features/`: what each feature does, and the exact rules a client follows to behave the same.

## What you do not get

- **No code.** The interface's own code is written for Unreal Engine and lives in the fork: https://github.com/gvbz/ACE. Read it for reference; this guide does not assume it.
- **No game art.** No item icons, spell icons, character models, maps or cursors. A client reads those from the user's own game files. Section 9 lists every place.
- **No game data.** Names, descriptions, spell lists and coordinates come from the game files and the server.

## The few game pictures in ACUI

`assets/game/` holds a small number of pictures that come from the game's own files: the target window's ground with the stance pictures, the use and examine buttons, the attack slot pictures, the spirit mark and the main pack's icon. They are there so the interface is complete. They are not under the MIT license. A client can use them as they are or read the same pictures from the user's game files.

## Licenses

| What | License |
|---|---|
| Everything not listed below | MIT (`LICENSE`) |
| `fonts/` | SIL Open Font License 1.1 (`fonts/OFL.txt`) |
| `assets/game/` | The game's own pictures; not covered by the MIT license |

## How much to take

The pieces work on their own. A client can take only the frame and buttons, follow the standards for one window, or build the whole interface. Nothing requires the rest.
