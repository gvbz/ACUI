# Wiki window

A window inside the client that shows a wiki the player runs on the local network, such as a self-hosted copy of the AC Community Wiki. The player reads it next to the game, follows its links, and can send coordinates from a page to the map's destination. It never reaches the internet. Player's view: [Wiki window](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#wiki-window).

## Rules

### The address

- The option `Self Hosted Wiki Page` (Settings, `Game Play` page, group `User Interface Options`) turns the feature on. The address field under it cannot be used, and is drawn at 45% opacity, while the option is off.
- The address is taken when the field is left or Enter is pressed. Spaces at both ends are dropped. An empty field clears the address.
- An address is accepted only when all of these hold:
  - it starts with http:// or https:// (any case);
  - its host part runs to the first slash, question mark, number sign or backslash, has no user part (no at sign), and has an optional port of 1 to 5 digits, from 1 to 65,535;
  - the host is localhost, or four dotted decimal parts of 0 to 255 without leading zeros in 10.x.x.x, 127.x.x.x, 172.16.x.x to 172.31.x.x or 192.168.x.x;
  - no space, control character or backslash appears anywhere in it.
- A refused address shows the notice `The wiki's address must be on the local network.` and the address kept before stays. A saved address that breaks the rule (a hand-edited file) is read as empty.
- The wiki's host is the accepted address's host. Any port and any path on that host count as the wiki.

### Opening and closing

- The wiki gem on the Map page's `Dereth` title line shows only while the option is on. It is lit while the window is open or minimized. A click restores a minimized window, closes an open one, and opens a closed one.
- The key command `Wiki Window` (no key at first) does the same, and does nothing while the option is off.
- The window opens only while the option is on and AC++ is showing its windows. If it is already open it comes to the front.
- The first opening in a run of the client loads the saved address. Every later opening shows the page it was on; the page is kept, hidden, while the window is closed.
- Nothing of the browser is loaded or run until the window first opens.
- Turning the option off closes the window (a minimized one too), takes the gem away and releases the page.
- A new address opens at once in an open window; clearing the address releases the page.

### Navigation

- `Back` and `Forward` go through the page history and are drawn not available when there is nowhere to go.
- `Reload` loads the page again. With no page yet (the address was entered after the window opened), it loads the address.
- `Home` loads the saved address; with none it does nothing.
- A gem's tooltip (its name) shows after 0.5 seconds over it and goes when the pointer leaves or a mouse button goes down.
- The window looks nothing up by itself: the player starts at the address and follows the wiki's own links and search.

### Only the wiki

- A link, redirect or frame may load only http or https on the wiki's host, or the browser's own pages that have no network address (an empty page, a frame's inline document, the error page). Anything else is refused with no notice.
- A page that asks for a new window: an address on the wiki's host opens in this window; any other is refused. A second window is never made.
- Anything a page asks for from another host (pictures, scripts, frames, data requests, other schemes with a host) gets an empty answer. Inline data needs no network and is allowed.
- The browser's own right-click menu, its alert and question boxes, printing, file pickers, developer tools and the mouse's back and forward buttons are all off. The middle button does nothing.

### The right-click menu

- A right click in the page opens AC++'s own menu with:
  - `Copy`, when text is selected: the selection goes to the clipboard;
  - `Add to Waypoint`, when there are coordinates: the first pair in the selection when text is selected, otherwise the pair the pointer is on (the pointer must be on the text itself, not beside it).
- Coordinates are read by the same rule as chat's [coordinate links](map_and_atlas.md#coordinate-links).
- `Add to Waypoint` sets the destination, centers the Map page's view on it and sets its zoom to 300 m across. The Map page is not opened.
- With neither row there is no menu.

### Keyboard and pointer

- A click in the page gives it the keyboard. While it has the keyboard every key stops there: no game key and no interface key fires.
- Never passed to the page: F12; Ctrl with P, S, O, U, J, N or T; Ctrl+Shift with I or C.
- Escape takes the keyboard from the page and gives it back to the game. The next Escape closes the window by the usual rule. A click outside the page, or closing the window, also gives the keyboard back.
- Over the page the pointer is always the game's regular cursor, on links too (a link shows its own underline).
- The wheel scrolls the page and never moves the camera.

### Page size

- The page is drawn at `Interface Scale` times its own page size, sharp at that size and never stretched: one page pixel is (scale × size ÷ 10,000) screen pixels.
- The page size starts at 125% and runs from 75% to 200% in steps of 10: 75, 85 ... 195, and 200 as the last step up. One step down from 200 is 195.
- Ctrl and the wheel: one step a notch (the page does not scroll). Ctrl with plus or equals (main keys or keypad): one step up. Ctrl with minus (main keys or keypad): one step down. Ctrl+0 (main keys or keypad): back to 125%. With Alt held these keys go to the page.
- A new page size keeps the page, its history and its scroll place. A new `Interface Scale` step loads the page again at the new size, on the same page when it is on the wiki's host, else on the address.

### Minimize

- The window's Minimize button turns it into a small button placed where Minimize was. A click on that button, the wiki gem or the key brings the window back at its place and size, on the same page, without loading it again.
- While minimized the page takes no keys and no mouse, and Escape does nothing to it. Only an open window can be minimized.

## What it needs from the client

- An embedded web browser that draws off screen into a picture the client places in the window, takes mouse, wheel and key input passed to it, and lets the client approve or refuse each navigation, each new window and each resource request.
- A way to read the selection and the text under the pointer on a right click. This client puts a small script of its own into every page that reports them back.
- The coordinate parser used for chat's coordinate links, and the shared destination of the [Map and Atlas pages](map_and_atlas.md).
- The clipboard.
- A wiki to show. This client does not include one: the player runs it on the local network. Another client can point the same window at any wiki the player hosts. A client without an embedded browser can use its platform's web view control with the same request rules, or, as a lesser fallback, open the address in the system's browser (which loses the in-game menu and the keyboard rules).

## Options and saved state

| Option | Default | Range | Kept |
|---|---|---|---|
| `Self Hosted Wiki Page` | On | On, off | Per computer; acts at once |
| The address field | Empty (its hint shows an example address on 10.0.0.2) | An accepted address | Per computer; acts at once |
| Page size | 125% | 75% to 200% | Per computer |
| `Wiki Window` key | No key | Any key | With the other key commands |

The window's place, size and minimized state are kept per computer with the other windows' places.

## Edge cases

- No browser can be made (no rendering, the browser turned off): the page area stays the dark page ground and is not tried again in that run.
- The wiki does not answer: the browser's own error page shows; `Reload` tries again.
- The page area is always painted dark first, so it never flashes white while a page loads.
- A page's drop-down list is drawn by the client over the page at the list's place.
- A right click with nothing selected and no coordinates under the pointer opens nothing.
- The option is turned off while the window is minimized: the small button goes too.

## Windows and pieces

- Window page: [ACCPP Wiki](../../standards/windows/wiki.md); layout data: [layouts/windows/wiki/](../../layouts/windows/wiki/); default layouts: [layouts/defaults/](../../layouts/defaults/).
- The gem on the Map page: [World](../../standards/windows/world.md), [Map and Atlas pages](map_and_atlas.md). The option: [Settings](../../standards/windows/settings.md).
- Pieces: `gem_sm_on`, `gem_sm_off`, `gem_sm_disabled` with `sym_back_sm_on`, `sym_forward_sm_on`, `sym_reload_sm_on`, `sym_home_sm_on` and their off looks; `sym_wiki_sm_on`, `sym_wiki_sm_off` for the Map page's gem; `winbtn_minimize`, `winbtn_close`, `winbtn` for the minimized button; `menu_frame`, `menu_row_ready`, `menu_row_hover` for the right-click menu; `tooltip`.
