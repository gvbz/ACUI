# Chess

![Chess window at the start of a game: the board with green pieces at the top and white pieces at the bottom, files and ranks around it, Resign and Stalemate under it](../images/chess_new_game.png)

Plays a chess game started at a chessboard in the world. The window plays as the game's own chess does: click a piece, then a square.

## Layout

Title `Chess`, Close only. Not sized. Two heights: in a game, and not in one.

| Part | In a game | Not in a game |
|---|---|---|
| Inside | 440 by 526 | 440 by 442 |
| Board frame | 18, 40; 404 by 400 | 18, 20; 404 by 400 |
| Squares | 8 by 8 of 44, from 44 across and 66 down | from 44 across and 44 down |
| `Resign` | 14, 480; 96 by 32 | none |
| `Stalemate` or `Retract` | 319.5, 480; 106.5 by 32 | none |

- Board frame: fill `#1F170D` with a 2 line in `#764615`.
- Squares: light `#D0C4A8`, dark `#816D4F`; not in a game, dimmed to `#88806E` and `#544734`.
- Files above and under the board and ranks at both sides (14 wide at 26 and 400 across), in 11, `#E0C77E`. The board is turned so the player's own color is at the bottom, and the files and ranks follow it.
- Not in a game, the board shows no pieces and, over its middle, wrapped at 260 and centered: `Double-click a chessboard in the world to join a game. Board pieces will appear here once joined.`
- No player names, no line for whose move it is, no mark on the last move.

## Pieces

| Family | Used for |
|---|---|
| `shadow_panel` | Shadow around the window |
| `frame_thin` | Window frame |
| `titlebar` | Title bar |
| `tile_stone`, `tile_grain`, `tile_cloud` | Ground |
| `winbtn_close` | Close |
| `button_red` | `Resign`, `Stalemate` or `Retract` |

## Behavior

- Opens when the player joins a game at a chessboard. Opens right of the middle of the screen. It snaps.
- Click a piece to select it (the game's selection frame on its square), then click a square to move it. The game's rules and messages apply.
- `Resign` asks first ([Question windows](../07_windows.md#question-windows)).
- `Stalemate` offers a draw; while the offer stands the button reads `Retract` and takes it back.
- Close or Escape closes the window; the game goes on. The status bar's `Chess` sign, lit during a game, opens it again.
- Feature pages: [House, barber and chess](../../guide/features/house_barber_chess.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/chess/`](../../layouts/windows/chess/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `new_game` | [100%](../../layouts/windows/chess/new_game.json), [80%](../../layouts/windows/chess/new_game_80.json), [120%](../../layouts/windows/chess/new_game_120.json) | [80%](../../layouts/windows/chess/new_game_80.png), [100%](../../layouts/windows/chess/new_game_100.png), [120%](../../layouts/windows/chess/new_game_120.png) |
| `not_in_game` | [100%](../../layouts/windows/chess/not_in_game.json), [80%](../../layouts/windows/chess/not_in_game_80.json), [120%](../../layouts/windows/chess/not_in_game_120.json) | [80%](../../layouts/windows/chess/not_in_game_80.png), [100%](../../layouts/windows/chess/not_in_game_100.png), [120%](../../layouts/windows/chess/not_in_game_120.png) |

## From the game

- The twelve piece pictures and the selection frame are the game's own art. See [Whole windows of game art](../../guide/09_game_art.md#whole-windows-of-game-art).
