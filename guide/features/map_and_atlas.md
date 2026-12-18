# Map and Atlas pages

The `Map` and `Atlas` pages of the `World` section show a map of Dereth with towns, portals and other places, and a searchable list of known places. A click on the map, a listed place or a coordinate link sets one destination, which the Map page, the Atlas page and the Compass share. Player's view: [Map, Compass and Find Target](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#map-compass-and-find-target), [Map page](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#map-page), [Atlas page](https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md#atlas-page).

## Rules

### Coordinates and the destination

- Map coordinates are east and north from the middle of the world: for a position, (landblock X × 192 + local X) ÷ 240 − 101.95 east, and the same with Y for north. Shown with two decimals, south and west without a sign: 42.10N, 33.60E.
- One destination per character: a point, an optional name, and the dungeon's landblock when the point is indoors. A point more than 102 from the middle on either axis is refused.
- Set by: a click on the map, a `Waypoints` row, an Atlas row, a coordinate link in chat or on the Contracts page, the House page's location link (named `House`), the wiki window, Find Target, the Compass's `Enter Coordinates`. It stays after arrival until the `Clear` gem (or `Enter Coordinates`) clears it.
- An Atlas row, a coordinate link, the House link and the wiki also center the Map page's view on the place and end its follow; the zoom stays and the Map page is not opened. A click on the map or a `Waypoints` row does not move the map.
- Distance: the straight map distance × 240, in whole meters with thousands separators (412 m). No distance when the destination is tied to another dungeon, or is outdoors while the character is indoors.

### Coordinate links

- In a chat line: a number of 1 to 3 digits with up to 6 decimals, N or S, a comma, semicolon or space (spaces allowed around it), a second such number, E or W. Case is ignored; the text must not touch a letter, digit, point, plus or minus on either side. A value over 102 is not a link. At most 64 links a line, looked for in its first 16,384 characters.
- A link is drawn in #76DDFF with a 1 px line under it, 3 design pixels above the line's foot; #B3EDFF under the pointer; #61C4E7 and 1 pixel lower while held. It acts on release over it. Links work only while AC++ is on.

### Opening

- M (the `World` section's `Map` command), the World gem in the target window, and the game's own World panel commands open the section on `Map`; if a window already shows the section, it comes to the front instead. The game's house panel command opens `House`.

### The map

- **Picture:** outdoors, a far picture of the whole land (2,048 by 2,048, one texel per 24 m cell corner, baked from the terrain), with close-up tiles built from the landblocks while the view is at most 4,000 m across on its longer side. Indoors with `Dungeon Layout` on: the dungeon's outlines from the cells' shapes; floors within 4 m of the character's height bright, the others dim; `Fill Walkable Areas` fills the floors.
- **Zoom:** in meters across the map's width. Outdoors 100 m to the point where the whole world (48,960 m) fits the map's shorter side; first about 215 m. Indoors with `Dungeon Layout` a zoom of its own, 30 to 2,000 m, first 192 m. `Zoom In` and `Zoom Out` change it by 1.5 around the map's middle; the wheel by 1.25 a notch.
- **Follow:** at the start of a session the view follows the character, and `Center on Character` is lit. The gem turns follow off (the view stays) or on (back to the character). While following, the wheel zooms around the character and follow stays on; otherwise the point under the pointer stays put.
- **Mouse:** a left press that moves more than 4 design pixels drags the map and ends the follow; the view's middle is kept inside the world. A press and release without a drag is a click where it is released: a numbered dot (within 16 design pixels) lists its places under `Waypoints`; else the nearest mark within 9 design pixels becomes the destination with its name; else the spot itself, carrying the dungeon's landblock indoors.
- **Gems on `Dereth`:** `Compass` shows or hides the Compass, lit while shown. `ACCPP Wiki`, second, only while `Self Hosted Wiki Page` is on: opens or closes the wiki window, lit while it is open or minimized. Gem names show as a tooltip after 0.5 s over the gem.

### Marks

| Mark | From | Shown |
|---|---|---|
| Towns | 57 towns built into the client, three island names, and atlas places of type Town (one replaces a built-in town of the same name) | `Towns` on, outdoors |
| Portals | Atlas places whose type contains Portal or is Dungeon; portal objects the client knows, looked at once a second | `Portals` on; outdoors only outdoor portals, indoors only portals in this dungeon |
| Points of interest | Every other atlas place | `Points of Interest` on, outdoors, and the view's shorter side at most 16,320 m or the filter has text |
| House | The character's own landscape house | Outdoors, with no box of its own |
| Route | The route a route-following tool is running: gold #ECC454, its current leg green #5ADC78 | `Active Route` on |
| Destination | A green ring | On the outdoor map for an outdoor point; on its own dungeon's outline for an indoor one |

- `Filter Map by Name` keeps the marks whose name contains its text, case ignored, ends trimmed. It acts on every key.
- Places closer than 28 design pixels form one numbered dot: in the marks' order, each joins the nearest group within 28 of that group's first place, else starts a group.
- `Labels`: a single mark's name, without a leading "Portal to ". House first, then towns, portals, other places, then by name. Each label tries right of the mark (16 away), left, below, above; the first that stays 2 px inside the map and clear by 2 px of other labels, dots, the character and the destination is used, else none.
- Marks, groups and labels are worked out again when a Show option, the filter, the atlas, the dungeon, the zoom or the live objects change.

### The column

- `Position`: `Coordinates` of the character, then `Date` and `Time` from the game's calendar (Frostfell 29, 122 P.Y. and Midsong), looked at once a second.
- `Destination`: `Coordinates` and `Distance`; the `Clear` gem, not available without a destination.
- `Waypoints`: the places in view, nearest the character first, at most 30; while the view slides or the character moves, worked out at most every 0.5 s. A numbered dot's places stay listed, nearest first, until the map moves or zooms or the marks change. The row of the destination is selected. A click sets that place as destination.
- `Map Impassable Terrain` and `Map Contour Lines` (Settings) draw outdoors while the view is at most 4,000 m across on its longer side. Impassable: ground triangles too steep to walk on, and landblocks whose corners are all water. Contour step by the view's width: 5 m up to 200 m, 10 up to 500, 25 up to 1,000, 50 up to 2,000, 100 up to 4,000.

### Atlas page

- 5,066 bundled places, each a name, a type and coordinates, plus the player's imported ones. Sorted by name (case ignored), then type, then north to south, then west to east.
- `Search by Name` (trimmed, contained, case ignored) and the type list (`All Types`, then every type by name) filter at once. The count reads "<shown> of <all> Locations" with thousands separators.
- A row click: that place becomes the destination and the Map page's view centers on it.
- The line under the table shows the destination's name only when it is an atlas place (same name and coordinates), and its coordinates.
- `Import Atlas...` opens a file picker for a GoArrow or Crossroads of Dereth locations file, up to 16 MB. Places with the same name, type and coordinates as one already known are skipped. A notice says "Atlas: <n> new locations imported." or that the file could not be imported, with the reason.

## What it needs from the client

- The character's position (cell and local position), indoors when the cell's low 16 bits are 0x100 or more; its height for dungeon floors.
- The game's date and time from the server's game time.
- The terrain heights and types of every landblock, and the indoor cells' shapes, from the cell file.
- The objects the client knows, with their kind (portal) and name.
- The character's house location, from the server's house information.
- The list of places: the GoArrow locations list (5,066 places) and the 57 town names with coordinates, both shipped with this client. Another client ships the same lists.
- A file picker and a parser for the GoArrow and Crossroads of Dereth formats.
- This client also takes destinations set by its Lua plugins (looked at ten times a second: a new point becomes the destination, a plugin's clear clears it), draws their map marks and their running route. Another client without plugins leaves those out.

## Options and saved state

| Option | Default | Kept |
|---|---|---|
| `Towns`, `Portals`, `Points of Interest`, `Labels`, `Active Route`, `Dungeon Layout`, `Fill Walkable Areas` | All on | Per computer |
| Outdoor zoom, dungeon zoom | About 215 m, 192 m | Per computer |
| `Map Impassable Terrain` | Off | Per computer |
| `Map Contour Lines` | On | Per computer |
| `Filter Map by Name` | Empty | Not kept |

- Per character: the destination and whether the Compass is shown.
- Per computer: the imported places, in a file of their own beside the bundled list.
- The follow state, the Atlas search and the type are not kept.

## Edge cases

- No character in the world: the view keeps its last middle; `Waypoints` measures from the view's middle; values are empty.
- Indoors with `Dungeon Layout` off: the outdoor map, with no terrain layer.
- The atlas loads in the background: the Atlas page is empty and towns are the built-in ones until it is done; an import before then fails with `The atlas is still loading.`
- A setting changed while the page is open acts at once; the portals are looked at again at once.
- A destination tied to another dungeon: no mark on this map and no distance.

## Windows and pieces

- Window page: [World](../../standards/windows/world.md); layout data: [layouts/windows/world/](../../layouts/windows/world/); default layouts: [layouts/defaults/](../../layouts/defaults/).
- [Compass](compass.md) and [Find Target](find_target.md) share the destination; the terrain options are on [Settings](../../standards/windows/settings.md).
- Pieces: `gem_sm_on`, `gem_sm_off`, `gem_sm_disabled` with `sym_compass_sm_on`, `sym_zoom_in_sm_on`, `sym_zoom_out_sm_on`, `sym_center_on_character_sm_on`, `sym_clear_sm_on`, `sym_wiki_sm_on` and their off looks; `input`; `list_box`; `drop_list`; `button_red`; `tooltip`. The map, its border and its marks are drawn. Map sources: [Maps](../09_game_art.md#maps).
