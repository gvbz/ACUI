# Question windows

![A question window with the title bar Log Off, its text centered, and the buttons Ok and Cancel](../images/confirm_log_off.png)

A small window in the middle of the screen that asks before an action, or passes on a question or a message from the server. Nothing else on the screen takes a click until it is answered.

## Layout

| Part | Size |
|---|---|
| Inside width | 400, inside the thin frame |
| Title bar | 40, with `Close`, only when the question has a title |
| Body padding | 16 above the text and under the buttons, 18 at the sides |
| Text | Body text (15 on 21 lines), centered, wrapped at 364; the window grows with its lines |
| Drop-down or field | Optional, under the text, as wide as the text box; 16 above it |
| Buttons | 16 under the text (or the field), 32 high, 12 apart, the row centered |
| Button width | Its label plus 16 and the 3 frame at each side, at least 96 |

The window sits in the middle of the screen at the current [Interface Scale](../01_sizes_and_scale.md#interface-scale), on whole pixels.

## Pieces

| Family | Used for |
|---|---|
| `frame_thin`, `shadow_panel`, `tile_stone`, `tile_grain`, `tile_cloud` | Frame and ground ([The window frame](../04_frames.md#the-window-frame)) |
| `titlebar`, `winbtn_close` | Title bar and Close, when there is a title |
| `button_red` | Every answer button |
| `drop`, `drop_list`, `drop_row` | The optional drop-down (choosing a key file) |
| `input` | The optional field (naming a key file) |

## Behavior

- Accepting button at the left, canceling one at the right, whatever order the action gives them ([Question windows](../07_windows.md#question-windows)).
- Escape and `Close` answer the canceling button (`Cancel`, `No`, or `OK` when it is the only one).
- While it is open a layer covers the whole screen: no click reaches the windows behind it, and the world shows no hover highlight. Outside the window the camera's mouse buttons still reach the game.
- One question at a time. A question from the server waits until the client's own open question is answered.
- Questions with a title, among others: `Log Off` (`Ok`, `Cancel`), `Give All` (`Give`, `Cancel`), `Drop Items` (`Drop Multiple Items?`, `Drop`, `Cancel`), `Train Skill`, `Abandon Contract`, `Delete Page`, `Remove Spell`.
- Questions without a title: `Defaults` on a Settings page (`Set every option on this page to its default?`, `Defaults` and `Cancel`), Autopack `Clear All` (`Clear all rules?`, `Clear All` and `Cancel`), Global Inventory `Remove` (`Remove <Name>'s Saved Items?`, `Remove` and `Cancel`), and the server's confirmations (`Yes` and `No`) and messages (`OK`).
- A name in the text is drawn in the name color ([Text](../02_colors.md#text)).
- Feature pages: [Vendor, trade, salvage, loot and examine](../../guide/features/vendor_trade_loot.md), [House, barber and chess](../../guide/features/house_barber_chess.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/question/`](../../layouts/windows/question/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `buy_house` | [100%](../../layouts/windows/question/buy_house.json), [80%](../../layouts/windows/question/buy_house_80.json), [120%](../../layouts/windows/question/buy_house_120.json) | [80%](../../layouts/windows/question/buy_house_80.png), [100%](../../layouts/windows/question/buy_house_100.png), [120%](../../layouts/windows/question/buy_house_120.png) |

## From the game

The server's questions and messages come as text; the client shows them as they are. See [Text](../../guide/09_game_art.md#text).
