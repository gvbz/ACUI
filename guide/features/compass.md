# Compass and Remote Arrow

The Compass is a round map that follows the character, with the creatures, players and objects the game's radar would show, and under it the character's coordinates, the destination's coordinates, an arrow to the destination and the distance. It takes the place of the game's radar. The Remote Arrow moves the destination arrow off the Compass and draws it three times larger anywhere on screen. Player's view: [Compass](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#compass).

## Rules

### Showing

- The game's radar is hidden whenever AC++ is on, whether the Compass shows or not. When AC++ is turned off, the radar comes back.
- The Compass shows when its shown state is on and a character is in the world. The state starts on.
- The key command `Compass` (N in the default keys) and the `Compass` gem on the Map page turn the state on and off. The gem is lit while the Compass shows.
- The Compass is a standing piece: it sits behind windows, is never closed by Escape and does not snap.

### The round map

- Always centered on the character. North is up, or, with `Rotate Compass with Character` on, the character's facing is up. The map, the letters `N`, `E`, `S`, `W` and the graduations turn together; the gems on the ring never turn.
- Zoom is the width of the map in meters: 100 to 1,000. The first zoom is 100 × 1.25³, about 195 m. Each wheel notch over the map divides the width by 1.25 (wheel up) or multiplies it (wheel down), around the character. The wheel over the ring does nothing and never reaches the camera.
- Outdoors: the land picture. Indoors: the outline of the dungeon the character's cell belongs to; with the Map page's `Fill Walkable Areas` on, its floors are shaded as on the Map page.
- Outdoors only, two terrain layers:
  - `Compass Impassable Terrain`: red #FF342C at 40% over ground too steep to walk (a ground triangle whose surface normal has an upward part below 0.6641741, the game's walkable limit) and over open sea (a landblock whose 81 corners are all water terrain types 16 to 20).
  - `Compass Contour Lines`: lines #302110 at 55%, every fifth at 80%. The spacing follows the zoom: 5 m up to 200 m across, 10 m up to 500 m, 25 m up to 1,000 m.
- A view cone: white at 36 of 255, 24 degrees each side of the facing, reaching 93% of the map's radius. The character's arrow in the middle points along the facing.

### Marks

- The list of marked objects is made again every 0.1 seconds; each mark's place follows its object every frame.
- An object is marked by the game's radar rule: not the character, not dying, with a known place, not inside a container, not wielded and not attached to another object; not hidden, cloaked or marked hidden from the interface; and with a radar behavior from the server: "always", "movement" or "attacking". An object whose behavior is "never", or that has none, is not marked, whatever it is.
- There is no range limit and no cap; a mark is drawn only while it lies inside the disc (4 design pixels in from its edge).
- Shape, as the game's radar: fellowship leader, other fellowship member, same monarch, a player who shares the character's player killer or PK-lite status, everyone else; in that order of preference. The selected object uses the selected form of its shape. Colors are the radar's.
- An object 5 m or more above or below the character is drawn at 65% of each sRGB value.
- The destination, when it can be pointed to and lies inside the disc (8 design pixels in from its edge): a green #5ADC78 ring 14 across with a 4 dot in its middle.
- Find Target's detected targets: a red x over each of the nearest 16. See [Find Target](find_target.md).

### Mouse on the Compass

| Action | Result |
|---|---|
| Left click on a mark | Selects the object: the nearest mark within 6 design pixels, among those drawn and still known. Its name shows at once |
| Right click on a mark | Selects the object and asks the server to examine it |
| Click on the map with no mark near | Nothing. It never sets a destination and never reaches the world |
| Pointer resting 0.5 seconds on a mark | The object's name, as the target window shows it, in a one-line tooltip |
| Pointer resting 0.5 seconds on a gem | The gem's name |
| Left click on the top plate | Copies the coordinates as shown and shows the notice `Coordinates copied.` Nothing is copied while it reads `Dungeon` or is empty |
| Drag on the ring's band | Sizes the Compass, when it may be moved now (see below) |
| Drag anywhere else | Moves the Compass, when it may be moved now |

- **Far objects:** an object selected by a click on a mark stays selected past the distance where others are dropped. See [Far selections](target_window.md#far-selections).
- **May be moved now:** with the interface unlocked, a plain drag; locked, only while the Quick-show key (Left Control) is held. Same rule as other windows: [Moving and sizing](../../standards/07_windows.md#moving-and-sizing).
- **Sizing:** the band is the ring from the map's edge out to 2 design pixels past the ring. The ring's edge follows the pointer: its radius grows or shrinks by as much as the pointer's distance from the middle does, in whole pixels, held to 248 to 500 design pixels across. The ring's middle stays in place. The size is saved when the drag ends. If the key is let go or the interface is locked during the drag, it ends there.

### Plates and the destination arrow

- **Top plate:** the character's coordinates with two decimals (42.10N, 33.60E), or `Dungeon` indoors. It turns green on arrival: within 3 m of the destination.
- **Lower plate:** the destination's coordinates with two decimals; empty without a destination.
- **Distance:** the straight map distance (coordinate units × 240, height ignored) in whole meters with thousands separators, then a space and m (1,234 m). Empty without a destination or where it cannot be pointed to.
- **Can be pointed to:** a destination tied to a dungeon only from inside that dungeon's landblock; a destination outdoors only while the character is outdoors.
- **Destination arrow:** turned by the bearing from the character's facing to the destination, so straight up means straight ahead, whether the map turns or not. Its left half #E2CB88, right half #966C30, edge #B48943. Where the destination cannot be pointed to: each color made grey (the average of its three values) at half alpha, pointing up, with no distance. No destination: no arrow, no distance.

### Gems

| Gem | Click | Lit while |
|---|---|---|
| `Lock Interface` | Locks or unlocks every window ([Moving and sizing](../../standards/07_windows.md#moving-and-sizing)) | Locked |
| `Remote Arrow` | Turns the Remote Arrow on or off | On |
| `Find Target` | Opens or closes the Find Target window. Not available while `Enable Find Target` is off | The window is open |
| `Enter Coordinates` | Opens the coordinates box, empty. A click while the box is open closes it and clears the destination | The box is open |

**Coordinates box:**

- Enter: the text, trimmed, must be exactly one coordinate pair: 1 to 3 digits with up to 6 decimals, `N` or `S`, then a comma, semicolon or space, then the same with `E` or `W`, any case, spaces allowed around each part. A value over 102 is refused. Accepted: the destination is set and the box closes. Refused: the box stays open with the keyboard in it.
- Escape, or a click elsewhere: the box closes and nothing is set.

### Remote Arrow

- Off at first. While on, the Compass draws no destination arrow and no distance; nothing else on the Compass changes.
- A standing piece of its own: the destination arrow at 3 times the Compass's size, same shape, colors, turn and grey state, with the distance centered under it in bold 18, #E8DEC4, with a dark edge. No frame and no ground.
- Draws nothing without a destination; the grey arrow and no distance where the destination cannot be pointed to; it stays after arrival.
- It shows while it is on, whether the Compass shows or not. It is hidden while AC++ is off or no character is in the world.
- **Placing:** first place centered across the screen, its top at 12% of the screen's height. It moves only while the Quick-show key is held, locked or not: a drag anywhere on its box. While the key is held its box shows a thin line, also when nothing is drawn in it. Without the key every press goes through to the world. It does not size and does not snap. It is kept on screen after a scale or screen change.

## What it needs from the client

- The list of objects the client knows, each with its place (cell and position, including height), its radar behavior and radar color, its item type, player and creature flags, portal, lifestone and bind stone flags, hidden and cloaked flags, its container, wielder and parent, and whether it is dying.
- The character's place and facing, its monarch, its player killer flags, the fellowship's members and leader, and the selected object.
- Selecting an object, and sending the server's examine request.
- The game's radar shapes (plain and selected) and colors.
- The land picture, the dungeon outlines by cell, and the terrain heights and terrain types, for the map and the terrain layers ([Maps](../09_game_art.md#maps)).
- The one destination shared with the Map, Atlas and other pages: [Map and Atlas pages](map_and_atlas.md). In this client, a destination set by its Lua plugins is taken over as the AC++ destination (looked at 10 times a second), and a plugin's clear clears it; the plugins' own floating arrow never shows while AC++ is on. Another client without plugins needs only its own destination store.
- Find Target's list of detected targets, nearest first, for the red marks.
- The clipboard, and a way to show a short notice.

## Options and saved state

| Option | Where | Default | Saved |
|---|---|---|---|
| `Rotate Compass with Character` | Settings, `Game Play`, `User Interface Options` | Off | Per computer |
| `Compass Impassable Terrain` | Same | On | Per computer |
| `Compass Contour Lines` | Same | On | Per computer |

Saved per character: whether the Compass shows (on at first), its place, its ring size (first size from the [default layout](../../standards/01_sizes_and_scale.md#default-layouts-by-screen-size)), its zoom, the destination, whether the Remote Arrow is on, and the Remote Arrow's place. Options act at once.

## Edge cases

- **Before the character's place is first known:** no marks, no arrow, no distance, empty top plate.
- **An object leaves the client's list:** its mark stays until the next look at the list (at most 0.1 seconds) and cannot be clicked.
- **A detected target outside the disc:** its red x is held just inside the disc's edge, in its direction.
- **Destination in another dungeon, or outdoors while the character is indoors:** no destination mark, the grey arrow, no distance; the top plate cannot turn green.
- **Arrival:** the destination stays, until it is cleared.
- **Coordinates box open and the `Enter Coordinates` gem pressed:** the press closes the box; its click clears the destination.
- **The Compass hidden:** the Remote Arrow stays as it is.
- **`Enable Find Target` off:** the `Find Target` gem is drawn not available; the `Remote Arrow` gem is not affected.

## Windows and pieces

- Window page: [Compass](../../standards/windows/compass.md); layout data: [layouts/windows/compass/](../../layouts/windows/compass/); default layouts: [layouts/defaults/](../../layouts/defaults/).
- Related pages: [World](../../standards/windows/world.md) (the `Compass` gem), [Find Target](../../standards/windows/find_target.md), [Settings](../../standards/windows/settings.md).
- Pieces: `gem_sm_off`, `gem_sm_off_hover`, `gem_sm_held`, `gem_sm_on`, `gem_sm_on_hover`, `gem_sm_on_held`, `gem_sm_disabled`; the signs `sym_lock_interface_sm_off`, `sym_remote_arrow_sm_off`, `sym_find_target_sm_off`, `sym_enter_coordinates_sm_off` and their lit looks `sym_lock_interface_sm_on`, `sym_remote_arrow_sm_on`, `sym_find_target_sm_on`, `sym_enter_coordinates_sm_on`; `sym_compass_sm_off` and `sym_compass_sm_on` on the Map page; `input` for the coordinates box; `tooltip` for gem and mark names.
- The ring, letters, graduations, plates, arrows, marks and the Remote Arrow are drawn by the client, not pieces.
