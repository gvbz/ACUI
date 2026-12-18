# Link Status

![Link Status window: a line on the link indicator, three colored dots with Good, No Packets for 5 Seconds and No Packets for 20 Seconds, a muted note on the connection closing, a line, then Packet Loss, Last 10 Seconds at 0.00% and Round Trip Ping at 90 ms](../images/link_status.png)

Explains the status bar's link sign and shows the connection's packet loss and ping.

## Layout

Title `Link Status`, Close only. Inside 330 by 291 (outside 338 by 339). Not sized.

| Part | Place | Size |
|---|---|---|
| First text | 14, 12 | Wrapped at 302: `The link indicator shows the connection to the game server.` |
| Dots | 18, from 72, one every 27 | 10 by 10 |
| Dot labels | 36, centered on their dot | `Good`, `No Packets for 5 Seconds`, `No Packets for 20 Seconds` |
| Note | 14, 153 | Wrapped at 302, muted: `After about 40 seconds without a packet, the connection is closed.` |
| Line | 0, 207, across the inside | 2 high |
| Value rows | 14, from 221, one every 28 | 302 by 28; label 8 in from the left, value 8 in from the right |

- Rows: `Packet Loss, Last 10 Seconds` and `Round Trip Ping`.
- Labels in the body text (15 on a 21 line). Values bold 15 in `#79D279`, right-aligned.
- Loss with two decimals (`0.00%`). Ping in whole milliseconds (`90 ms`); `????` before the first answer.

## Pieces

| Family | Used for |
|---|---|
| `shadow_panel`, `frame_thin`, `titlebar` | [Window frame](../04_frames.md#the-window-frame) |
| `tile_stone`, `tile_grain`, `tile_cloud` | Ground |
| `winbtn_close` | Close |
| `dot` | The three dots: `green`, `yellow`, `red` |
| `hairline` | Line above the value rows |

## Behavior

- **Opens and closes** from the status bar's link sign, or the game's key for the link status.
- **While open,** the client asks the server for a ping at once and then every 5 seconds. Loss and ping update as answers come.
- The link sign's colors and their limits: [Status bar](status_bar.md).
- No Pin. It [snaps](../07_windows.md#snapping). Opens at the right edge of the screen, halfway down. Escape closes it ([Stacking and Escape](../07_windows.md#stacking-and-escape)).
- Feature pages: [Status bar](../../guide/features/status_bar.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/link_status/`](../../layouts/windows/link_status/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `window` | [100%](../../layouts/windows/link_status/window.json), [80%](../../layouts/windows/link_status/window_80.json), [120%](../../layouts/windows/link_status/window_120.json) | [80%](../../layouts/windows/link_status/window_80.png), [100%](../../layouts/windows/link_status/window_100.png), [120%](../../layouts/windows/link_status/window_120.png) |
