# Interface layout

AC++ is a set of windows over the game world: standing pieces that are always on screen, and windows the player opens. The interface starts locked, so nothing moves by accident; the Quick-show key (Left Control) or the `Lock Interface` gem on the Compass frees it. Windows snap to each other and to the screen edges, and every place, size and pin is kept. At the first start a default layout is chosen for the screen size. Player's view: [Interface layout](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#interface-layout), [Moving and arranging windows](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#moving-and-arranging-windows), [How to enable or disable](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#how-to-enable-or-disable).

## Rules

### Standing pieces

Always on screen while AC++ is on: Compass, main chat window, plugin bar, Shortcut Menu, status bar, vitals, target window and Auxiliary Menu ([screen](../../standards/windows/screen.md)). The combat bar and jump meter show in melee and missile combat ([Combat bar and jump meter](combat_bar_and_jump_meter.md)). Standing pieces and the chat windows are never closed by Escape and stay behind the other windows: a press on one does not bring it in front of them, and the target window is drawn under every window.

### Moving and sizing

A window moves or sizes only when one of these holds:

| State | Moves and sizes |
|---|---|
| Quick-show key held | Yes, every window |
| Interface unlocked, key not held | Yes, by a plain drag; not a pinned window, not a chat window |
| Interface locked (the default), key not held | No; no move or size pointer shows |

- **Where to grab:** the title bar and the frame line above it. A window with no title bar moves by a band along the top of its body, as tall as a title bar, under the top resize band; content there keeps its own presses. Pieces with no head move by their free parts; the vitals move from anywhere.
- **Resize band:** the frame plus 3 inside it, on the edges the window allows (its window page says which). The corners reach 16 along each edge. Over a title bar the top edge sizes only on the frame line.
- **Chat windows:** only with the Quick-show key, locked or not. With it, a drag starting within 16 of an edge sizes from that edge (both edges in a corner); anywhere else it moves. Without it every press is the chat's.
- **Limits:** each window has a least and a largest inside. A window made of slots sizes in whole slots, so no slot is cut.
- `Keep UI Windows on Screen` on (the default): a window stays whole on screen and an edge being dragged stops at the screen edge. Off: at least 48 of the window's width stays on screen, its top never goes above the screen, and its title bar (or move band) never goes below the bottom edge.
- A press brings a window to the front (a standing piece stays behind). AC++ windows and the client's plugin windows share one order: the one pressed last is in front.
- The `Lock Interface` gem on the Compass ring switches the lock; it is lit while locked. This is the client's own lock, also used by its plugin windows.

### Snapping

- Within 8 of a screen edge or of another snapping window's edge, a moved window jumps so the frames meet, with no gap and no overlap. Once beside a window, its other edges line up with that window's within the same 8.
- A sized edge snaps the same way: to a screen edge, to the near edge of a window beside it, or in line with the edge of a window above or below. A window made of slots does not snap while it is sized.
- Hold Shift while dragging to skip snapping. `Snap Windows` off turns it off.
- While dragging, a guide line 2 wide in #6DD1FF, with a soft glow, marks each edge that meets a screen edge or another window.
- The Compass, the Remote Arrow and the minimized chat frame do not snap. The target window snaps by the same rule and windows snap to it.
- On release the window remembers, per axis, the window it was snapped to and how (before, after, edges lined up). After a change of screen size or `Interface Scale`, it moves so they still meet.
- Dragging or sizing a window does not take the windows snapped to it along: they stay where they are and are no longer snapped to it.

### Pinning

- `Pin` is on the Shortcut Menu and the plugin bar only. The main menu window has none, so its tabs and `Settings` are always in reach. Pinned, the window hides its frame, head and buttons; its content stays exactly where it was.
- A pinned window cannot be moved or sized, and Escape does not close it. Holding the Quick-show key shows its frame and buttons again around the unmoved content; then it can be moved, sized, unpinned or closed.
- The default layouts start with both pinned, so the Quick-show key must always work: it is never without a key ([Settings and keys](settings_and_keys.md#keybinds)).

### Escape

Escape first cancels a pending use, then closes the front small popup (an open menu or list, a selection, a text being written), then the window opened last, then the one before. It never closes a pinned window, a standing piece or a pack window. With nothing left, the game's own Escape runs (it clears the selection, then opens Settings on `Game Play`).

### What is saved

- **Each window:** its place as a share of the free room on screen (0 at the left or top edge, 1 at the right or bottom), its size in design pixels (or in slots across and down), pinned or not, its snapped place, and for some windows their own scale, shown or not, minimized or not.
- Because a saved place is a share, a window keeps the same share of the free room when the screen size or `Interface Scale` changes, so it stays near the same edge.
- The file is written only when its content changed, and a drag writes it once, at its end.

### Opacity and color

`Main Window Opacity` and `Pack Window Opacity` set how solid the ground of the main menu window and of the pack windows is. Only the ground changes: frames, lines, text, icons and slots stay solid. The target window and question windows are always solid. `Background Color` tints the ground of the main menu window, question windows, pack windows, Shortcut Menu and Auxiliary Menu. Values: [Settings and keys](settings_and_keys.md#user-interface-options).

### Default layouts

There are four, one per screen size, each with its own `Interface Scale`, `Chat Font Size`, Shortcut Menu scale and Compass size. The numbers and every window's place are data: [layouts/defaults](../../layouts/defaults/), described in [the layouts README](../../layouts/README.md#the-default-layouts).

1. **Choice.** At the first start the client takes the size of the game picture: the exact size if it is one of the four; else a picture 2.1 or more times as wide as it is high gets 3440x1440; else by height: up to 1200 gets 1920x1080, up to 1600 gets 2560x1440, taller gets 3840x2160.
2. It is chosen once and kept, so a later change of screen moves nothing. A reset of the saved places chooses again for the screen of that moment.
3. **What it gives:** the `Interface Scale` (saved at once), and `Chat Font` Arial with the layout's `Chat Font Size` where the player has none saved. Every window with nothing saved starts at the layout's place, size, pin, snapped place and own scale.
4. **A saved place always wins.** The layout gives only the start.
5. **Keeping its shape:** each place is a distance in design pixels from the nearest screen edge, or from the centered place, so it fits other screens and every `Interface Scale`.
6. **Narrower screens:** the vitals, status bar and Shortcut Menu are kept across between the main chat window with the plugin bar and the Auxiliary Menu, pushed into that room, and centered in it when it is too narrow. The vitals, while they have no saved size, are no longer than that room.
7. Changing the layout moves open windows that have nothing saved to the new layout's places.

## What it needs from the client

- The game picture's size, updated when it changes, and the client's own interface lock (kept per computer).
- Pointer presses, moves and releases with Shift held or not, and the state of the Quick-show key.
- A store for the windows' states per computer and for the standing pieces per character (server and character name).

## Options and saved state

| Option | Default | Range |
|---|---|---|
| `Snap Windows` | On | On, off |
| `Keep UI Windows on Screen` (Settings, `Config`) | On | On, off |
| `Interface Scale` | By layout | 80% to 120% |
| `Main Window Opacity` | 100% | 20% to 100% |
| `Pack Window Opacity` | 75% | 20% to 100% |
| Interface lock | Locked | Locked, unlocked |

- **Per computer:** the windows' states (main menu windows, chat windows' places, plugin bar, target window, Find Target, Autopack, Global Inventory and the others), the lock, the options above, the chosen layout.
- **Per character:** the places of the vitals, status bar, effects and `Link Status` windows, combat bar, jump meter, Shortcut Menu, Auxiliary Menu and Compass; the vitals' form; which chat windows are open; the pack windows.

## Edge cases

- **Screen or scale changes:** every place is worked out again: free windows by their share, snapped ones by the window they follow, default ones by their edge distance.
- **The window followed is closed:** a snapped window falls back to its saved share (or its default place) until that window opens again.
- **A drag cut off** (Hide UI, the pointer taken by something else): the window keeps the place or size it had at that moment, as at a normal release.
- **A window larger than the screen** with `Keep UI Windows on Screen` on sits at the top left edge.

## Windows and pieces

- [screen](../../standards/windows/screen.md), with the four layouts in [layouts/defaults](../../layouts/defaults/).
- Pinnable windows: [main menu window](../../standards/windows/main_menu_window.md), [Shortcut Menu](../../standards/windows/shortcut_menu.md), [plugin bar](../../standards/windows/plugin_bar.md).
- Moving rules of special pieces: [vitals](../../standards/windows/vitals.md), [chat](../../standards/windows/chat.md), [target window](../../standards/windows/target_window.md).
- Sizes and scale: [../04_scaling.md](../04_scaling.md).
