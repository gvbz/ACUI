# Chat windows

![Main chat window: chat lines with times, Minimize and the expand button at the top right, the chain scrollbar at the right, and the input row with the Chat box, the input and Send](../images/chat_main.png)

The main chat window shows the chat and sends text. Chat windows 1 to 4 show the kinds of lines set for each on Settings, Chat.

## Layout

| Part | Size |
|---|---|
| Frame | The [thin border](../04_frames.md#the-thin-border): 1 dark edge and 1 thin line, outside the ground |
| Ground | `#0B0A09`, faded by `Inactive Opacity` and `Active Opacity` |
| Smallest size | Main window 264 by 100; chat windows 1 to 4, 264 by 125 |
| Input row | 32 high, 2 from the frame and 2 between its parts: the Chat box (as wide as its caption and arrow), the input (the rest), `Send` |
| Lines | 4 in from the sides, 2 from the top, 2 above the input row |
| Scrollbar | The chain bar, 14 wide, at the right with 1 thin line beside it; only when there is something to scroll |
| Window buttons | 24; expand at the lines' top right, 2 in; Minimize 4 to its left |
| Jump button | 24, at the lines' bottom right: a gold down arrow, shown when new lines arrive while scrolled up |

- **Text:** the game's chat font at `Chat Font Size`, drawn pixel for pixel. It does not follow `Interface Scale`; the frame, buttons and input row do.
- **Chat box:** the input's frame with the destination's short name (`Chat`, `Fell`, `Alg`, `Gen`, `Trade`, `LFG`, `Tell` and others) and a gold arrow pointing right (`#E0C77E`).

### Chat windows 1 to 4

- A title bar 24 high inside the frame, `Chat Window: <n>` centered in bold 16 on a 21 line, gold. Close in the top right corner against the frame. The frame's 1 line under the bar.
- No Chat box, no expand button, no Minimize. Otherwise the same frame, ground, lines, scrollbar, input and `Send` as the main window.
- `Hide Chat Window Inputs` (on by default): no input row; the lines and scrollbar reach the bottom.

### Minimized

A frame of 32 by 32 with one window button (`#E0C77E` sign, `#3CC850` when new text arrived), at the bottom left of the main window's place.

## Pieces

| Family | Used for |
|---|---|
| `input` | Chat box and input |
| `button_red` | `Send` |
| `winbtn_minimize` | Minimize |
| `winbtn_expand` | Expand |
| `winbtn_close` | Close on chat windows 1 to 4 |
| `winbtn` | Jump button; the minimized frame's button |
| `scroll_chain_cap_up`, `scroll_chain_cap_down`, `scroll_chain_thumb`, `scroll_chain_track_tile` | Scrollbar |
| `menu_frame` | Destination list, chat window list, line menu |
| `menu_row` | Line menu rows |
| `check` | Rows of the two lists |
| `hairline` | Divider in the chat window list |

## Behavior

- **Enter** puts the keyboard in the input. Enter or `Send` sends. Escape leaves the input and keeps the text. Up and Down recall sent lines.
- **Left click on the Chat box:** the 14 destinations as check boxes in two columns of seven, the one in use checked, those not available gray. A click picks one and closes the list.
- **Right click on the Chat box:** `Chat Window 1` to `Chat Window 4`, a divider, `Hide Chat Window Inputs`. A click opens or closes that window at once; the list stays open until a click outside or Escape.
- **Expand:** the window grows by half the screen's height: down when in the screen's top half, up otherwise, kept on screen. A second press restores height and place.
- **Minimize** hides every chat window. The button, the chat window keys and anything that opens the main input (Enter, a tell) bring them back.
- **Lines:** a click on a sender's name starts a tell. Coordinates are links that set the destination. A drag across lines selects text. A right click opens `Copy Selection` (only with a selection), `Copy Message`, `Copy Chat Window`.
- **Moving and sizing** only with Left Control (Quick-show) held, from any side; without it, clicks go to the text. The windows [snap](../07_windows.md#snapping), sit behind other windows and are not closed by Escape.
- **Kept:** places and sizes per computer; which chat windows are open, and the minimized state, per character.
- Feature pages: [Chat windows and filters](../../guide/features/chat.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/chat/`](../../layouts/windows/chat/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `main` | [100%](../../layouts/windows/chat/main.json), [80%](../../layouts/windows/chat/main_80.json), [120%](../../layouts/windows/chat/main_120.json) | [80%](../../layouts/windows/chat/main_80.png), [100%](../../layouts/windows/chat/main_100.png), [120%](../../layouts/windows/chat/main_120.png) |
| `main_filled` | [100%](../../layouts/windows/chat/main_filled.json), [80%](../../layouts/windows/chat/main_filled_80.json), [120%](../../layouts/windows/chat/main_filled_120.json) | [80%](../../layouts/windows/chat/main_filled_80.png), [100%](../../layouts/windows/chat/main_filled_100.png), [120%](../../layouts/windows/chat/main_filled_120.png) |
| `window_1` | [100%](../../layouts/windows/chat/window_1.json), [80%](../../layouts/windows/chat/window_1_80.json), [120%](../../layouts/windows/chat/window_1_120.json) | [80%](../../layouts/windows/chat/window_1_80.png), [100%](../../layouts/windows/chat/window_1_100.png), [120%](../../layouts/windows/chat/window_1_120.png) |
| `window_1_filled` | [100%](../../layouts/windows/chat/window_1_filled.json), [80%](../../layouts/windows/chat/window_1_filled_80.json), [120%](../../layouts/windows/chat/window_1_filled_120.json) | [80%](../../layouts/windows/chat/window_1_filled_80.png), [100%](../../layouts/windows/chat/window_1_filled_100.png), [120%](../../layouts/windows/chat/window_1_filled_120.png) |
| `window_2` | [100%](../../layouts/windows/chat/window_2.json), [80%](../../layouts/windows/chat/window_2_80.json), [120%](../../layouts/windows/chat/window_2_120.json) | [80%](../../layouts/windows/chat/window_2_80.png), [100%](../../layouts/windows/chat/window_2_100.png), [120%](../../layouts/windows/chat/window_2_120.png) |
| `window_2_filled` | [100%](../../layouts/windows/chat/window_2_filled.json), [80%](../../layouts/windows/chat/window_2_filled_80.json), [120%](../../layouts/windows/chat/window_2_filled_120.json) | [80%](../../layouts/windows/chat/window_2_filled_80.png), [100%](../../layouts/windows/chat/window_2_filled_100.png), [120%](../../layouts/windows/chat/window_2_filled_120.png) |
| `window_3` | [100%](../../layouts/windows/chat/window_3.json), [80%](../../layouts/windows/chat/window_3_80.json), [120%](../../layouts/windows/chat/window_3_120.json) | [80%](../../layouts/windows/chat/window_3_80.png), [100%](../../layouts/windows/chat/window_3_100.png), [120%](../../layouts/windows/chat/window_3_120.png) |
| `window_3_filled` | [100%](../../layouts/windows/chat/window_3_filled.json), [80%](../../layouts/windows/chat/window_3_filled_80.json), [120%](../../layouts/windows/chat/window_3_filled_120.json) | [80%](../../layouts/windows/chat/window_3_filled_80.png), [100%](../../layouts/windows/chat/window_3_filled_100.png), [120%](../../layouts/windows/chat/window_3_filled_120.png) |
| `window_4` | [100%](../../layouts/windows/chat/window_4.json), [80%](../../layouts/windows/chat/window_4_80.json), [120%](../../layouts/windows/chat/window_4_120.json) | [80%](../../layouts/windows/chat/window_4_80.png), [100%](../../layouts/windows/chat/window_4_100.png), [120%](../../layouts/windows/chat/window_4_120.png) |
| `window_4_filled` | [100%](../../layouts/windows/chat/window_4_filled.json), [80%](../../layouts/windows/chat/window_4_filled_80.json), [120%](../../layouts/windows/chat/window_4_filled_120.json) | [80%](../../layouts/windows/chat/window_4_filled_80.png), [100%](../../layouts/windows/chat/window_4_filled_100.png), [120%](../../layouts/windows/chat/window_4_filled_120.png) |

## From the game

The chat font, the line colors and the routing of lines to windows are the game's. See [Text](../../guide/09_game_art.md#text).
