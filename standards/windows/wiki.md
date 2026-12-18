# ACCPP Wiki

![The wiki window: the title line ACCPP Wiki with the Back, Forward, Reload and Home gems, Minimize and Close, and a wiki page in the box under it](../images/wiki.png)

Shows a wiki that the player hosts on the local network, inside the client, with a browser. Nothing of the browser loads until the window first opens.

## Layout

| Part | Size |
|---|---|
| Window | 1096 by 768 outside as the default layouts open it (1024 by 768 without one); at least 480 by 360, at most the screen |
| Head | 42 high, no title bar |
| Title line | `ACCPP Wiki`, 14 from the inside's left, its middle 19 below the inside's top; the four gems toward its right end, then 100 of line; it ends 9 before Minimize |
| Gems | Small gems (28): `Back`, `Forward`, `Reload`, `Home` |
| Minimize, Close | 24 square, 4 apart; Close 9 from the inside's right, both centered on the title line |
| Page box | From the head's foot to 12 above the bottom, 12 in from each side, inside a thin line 1 wide |

The title line follows [Gems on a title line](../05_controls.md#gems-on-a-title-line). The page fills the box.

## Pieces

| Family | Used for |
|---|---|
| `frame_thin`, `shadow_panel`, `tile_stone`, `tile_grain`, `tile_cloud` | Frame and ground ([The window frame](../04_frames.md#the-window-frame)) |
| `heading_marker`, `hairline`, `heading_line` | The title line: its marker, the line under the gems, the fading tail |
| `gem_sm` | The four gems; `disabled` for `Back` or `Forward` with nowhere to go |
| `sym_back_sm`, `sym_forward_sm`, `sym_reload_sm`, `sym_home_sm` | The gems' signs |
| `winbtn_minimize`, `winbtn_close` | Minimize and Close |
| `winbtn` | The minimized window's button |
| `tooltip` | The gems' tooltips (`Back`, `Forward`, `Reload`, `Home`) |
| `menu_frame`, `menu_row` | The right-click menu in the page |

## Behavior

- Turned on by `Self Hosted Wiki Page` (Settings, Game Play; on at first), with the wiki's address in the field under it. The address must be `http` or `https` on a private host (`10.x`, `172.16` to `172.31`, `192.168.x`, `localhost`, `127.x`); any other shows the notice `The wiki's address must be on the local network.`
- Opened and closed by the wiki gem on the Map page's `Dereth` line (shown only while the option is on, lit while the window is open or minimized) and by the key command `Wiki Window` (no key at first).
- Moved by its head; every edge and corner sizes it ([Moving and sizing](../07_windows.md#moving-and-sizing)); it snaps; place and size are saved per computer.
- `Home` opens the entered address. A gem's tooltip shows after half a second over it.
- Minimize turns the window into a small button lying where its Minimize button was. A click on it, the wiki gem or the key brings the window back at its place and size, on the same page.
- Only the wiki's own host opens: links to other sites do nothing. Downloads, printing and the browser's own menu are off.
- A right click in the page opens the client's menu: `Copy` when text is selected, `Add to Waypoint` on coordinates, which sets the destination and centers the Map page on it.
- While the page has the keyboard, no game key or interface key fires. Escape first leaves the page; a second Escape closes the window.
- Page size: Interface Scale times the page's own size, 125% at first. Ctrl and the wheel, Ctrl and plus or minus change it from 75 to 200%; Ctrl+0 sets it back. Saved per computer.
- Over the page the pointer stays the game's regular cursor.
- Feature pages: [Wiki window](../../guide/features/wiki_window.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/wiki/`](../../layouts/windows/wiki/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `window` | [100%](../../layouts/windows/wiki/window.json), [80%](../../layouts/windows/wiki/window_80.json), [120%](../../layouts/windows/wiki/window_120.json) | [80%](../../layouts/windows/wiki/window_80.png), [100%](../../layouts/windows/wiki/window_100.png), [120%](../../layouts/windows/wiki/window_120.png) |
