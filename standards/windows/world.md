# World

![Map page: the map of the character's area with the gems on Dereth, and the Position, Destination, Show and Waypoints column](../images/map.png)

The `World` section of the main menu window: a map of Dereth, a list of known places, and the character's house. One destination is shared by the three pages and the Compass.

## Layout

Frame and tab rows are the main menu window's ([main_menu_window.md](main_menu_window.md)). The page area under the tabs is 872 × 614 at the normal size, with 16 of padding. Values are green `#79D279`.

### Map

| Part | Place and size |
|---|---|
| `Dereth` heading | Top left; gems 28 square on the line, 100 of line after the last |
| Map | From 60 to the bottom padding, 20 left of the column: 500 × 538 at the normal size. Border 8 wide: a `#6A4A24` band between 1 px lines of `#161412`, a 3 px mark every 12 |
| Column | 320 wide at the right; keeps its width when the window grows |
| `Position`, `Destination` | Headings at 16 and 138 (`Destination` with one gem); value rows 28 high: `Coordinates`, `Date`, `Time` at 44, 72, 100; `Coordinates`, `Distance` at 166, 194 |
| `Show` | Heading at 232; `Filter Map by Name` at 262, 32 high; check boxes from 306, 28 apart, in columns at 8 and 160 |
| `Waypoints` | Heading at 426; list from 453 to the bottom padding, rows 29 high |

### Atlas

![Atlas page: search field, type list, Import Atlas button, and the table of places](../images/atlas.png)

- At 16, 32 high, 8 apart: `Search by Name` (500), type list (172; `All Types` first, up to 12 rows open), `Import Atlas...` (152). At 59, small muted text: the count (`5,066 of 5,066 Locations`) left, `Click a Location to Set It as the Destination` right.
- Table from 84 to 40 above the bottom padding, rows 29, fixed head row: `Name` from 2, `Type` from 462, `Location` right-aligned. Heads do not sort. 24 above the bottom padding: `Destination` (muted), the place's name in `#ECDE78`, its coordinates in green.

### House

![House page with no house owned: the House box says so, Next Purchase shows Now for both kinds, House Recall at the foot](../images/world_house.png)

Two boxes in the look of the `Information` page ([character.md](character.md)): widths 363 and 453 (1 : 1.25) with a 24 gap, from 16 to the bottom padding. Inside 10 of padding; a heading 20 high, rows 28 high and 2 apart, every second on black at 60%, 14 before the next group. Values bold at the right; a shortfall or an unpaid date yellow `#E6C85A`. `House Recall` (140 × 32) sits 16 in from the left box's foot.

| Box | Groups and rows |
|---|---|
| Left, house owned | `House`: `Type` (`Cottage`, `Villa`, `Mansion`, `Apartment`), `Location` (a coordinate link; none for an apartment), `Bought`. `Purchase Price`: a row per item |
| Left, no house | `House`: `You do not own a house.` |
| Right, house owned | `Maintenance`: a row per item, paid / required; `Status` (`Paid for This Period`, `Not Paid`, `Maintenance Free`); `Period Ends`; `Next Due` or `Pay By` (no dates when maintenance free). `Next Purchase` |
| Right, no house | `Next Purchase`: `Landscape House` and `Apartment`, each `Now` or a date |

## Pieces

| Family | Used for |
|---|---|
| `gem_sm` | Gems on `Dereth` and `Destination` |
| `sym_compass_sm`, `sym_wiki_sm`, `sym_zoom_in_sm`, `sym_zoom_out_sm`, `sym_center_on_character_sm`, `sym_clear_sm` | Signs on those gems |
| `heading_marker`, `heading_line`, `hairline` | Headings; `hairline` under the gems |
| `input` | `Filter Map by Name`, `Search by Name` |
| `check` | `Show` boxes |
| `drop`, `drop_list`, `drop_row` | Atlas type list |
| `button_red` | `Import Atlas...`, `House Recall` |
| `list_box` | `Waypoints` list, Atlas table, House boxes |
| `scroll_track`, `scroll_cap_up`, `scroll_cap_down`, `scroll_thumb`, `scroll_thumb_ridges` | Scrollbar, only when there is something to scroll |
| `tooltip` | Gem names |

The map, its border and its marks are drawn, not pieces. Rows follow [Lists and tables](../05_controls.md#lists-and-tables): under the pointer `#261E13`, selected `#41321A`, in the `Waypoints` list and the Atlas table.

## Behavior

- **Destination:** one, kept per character. Set by a click on the map, a `Waypoints` row, an Atlas row or the House page's `Location`; kept after arrival until the `Clear` gem (not available without one). Atlas and `Location` also center the Map page's view, without opening it.
- **Sizing:** only the Map page sizes, by the right and bottom edges, by the pixel, from the normal size up to the screen; the map takes the room, the `Waypoints` list gets longer. Size kept per computer ([Moving and sizing](../07_windows.md#moving-and-sizing)).
- **Map:** gems, left to right: `Compass` (shows or hides the Compass; lit while shown), `ACCPP Wiki` (only with `Self Hosted Wiki Page` on), `Zoom In`, `Zoom Out` (× 1.5), `Center on Character` (a toggle, lit while the map follows the character). Mouse wheel × 1.25 a notch, around the character while following, else at the pointer; 100 m across to the whole world, indoors with `Dungeon Layout` 30 to 2,000 m. A drag over 4 px moves the map and ends the follow. A click on a mark or an empty spot sets the destination; on a numbered dot lists its places under `Waypoints`.
- **Marks:** character a gold `#E8C45A` triangle along its facing; destination a green `#5ADC78` ring; towns and points of interest gold diamonds, portals purple `#AA6EE6`; places closer than 28 px one `#E5CE86` dot with a `#66CCFF` ring and a count; the character's house a gold house 12 wide, label `House`. Labels bold 12, `#F4EEDC` with a dark edge, never overlapping.
- **Show:** every option starts on, `Points of Interest` and `Fill Walkable Areas` too. Points of interest appear when the view's shorter side is 16,320 m or less, or the filter has text. Options and zoom kept per computer; the filter is not kept. `Waypoints` lists the places in view, nearest first, at most 30. Settings options `Map Impassable Terrain` (`#FF342C` at 40%) and `Map Contour Lines` (`#302110`, 55%, every fifth line 80%) draw outdoors in a view up to 4,000 m across.
- **Atlas and House:** search and type list filter at once. `Import Atlas...` adds places from a GoArrow or Crossroads of Dereth file. House asks the server for the house when it opens. `House Recall` is not available without a house.
- Feature pages: [Map and Atlas pages](../../guide/features/map_and_atlas.md), [Compass and Remote Arrow](../../guide/features/compass.md), [House, barber and chess](../../guide/features/house_barber_chess.md), [Wiki window](../../guide/features/wiki_window.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/world/`](../../layouts/windows/world/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `atlas` | [100%](../../layouts/windows/world/atlas.json), [80%](../../layouts/windows/world/atlas_80.json), [120%](../../layouts/windows/world/atlas_120.json) | [80%](../../layouts/windows/world/atlas_80.png), [100%](../../layouts/windows/world/atlas_100.png), [120%](../../layouts/windows/world/atlas_120.png) |
| `atlas_filled` | [100%](../../layouts/windows/world/atlas_filled.json), [80%](../../layouts/windows/world/atlas_filled_80.json), [120%](../../layouts/windows/world/atlas_filled_120.json) | [80%](../../layouts/windows/world/atlas_filled_80.png), [100%](../../layouts/windows/world/atlas_filled_100.png), [120%](../../layouts/windows/world/atlas_filled_120.png) |
| `house` | [100%](../../layouts/windows/world/house.json), [80%](../../layouts/windows/world/house_80.json), [120%](../../layouts/windows/world/house_120.json) | [80%](../../layouts/windows/world/house_80.png), [100%](../../layouts/windows/world/house_100.png), [120%](../../layouts/windows/world/house_120.png) |
| `house_filled` | [100%](../../layouts/windows/world/house_filled.json), [80%](../../layouts/windows/world/house_filled_80.json), [120%](../../layouts/windows/world/house_filled_120.json) | [80%](../../layouts/windows/world/house_filled_80.png), [100%](../../layouts/windows/world/house_filled_100.png), [120%](../../layouts/windows/world/house_filled_120.png) |
| `house_paid` | [100%](../../layouts/windows/world/house_paid.json), [80%](../../layouts/windows/world/house_paid_80.json), [120%](../../layouts/windows/world/house_paid_120.json) | [80%](../../layouts/windows/world/house_paid_80.png), [100%](../../layouts/windows/world/house_paid_100.png), [120%](../../layouts/windows/world/house_paid_120.png) |
| `map` | [100%](../../layouts/windows/world/map.json), [80%](../../layouts/windows/world/map_80.json), [120%](../../layouts/windows/world/map_120.json) | [80%](../../layouts/windows/world/map_80.png), [100%](../../layouts/windows/world/map_100.png), [120%](../../layouts/windows/world/map_120.png) |
| `map_filled` | [100%](../../layouts/windows/world/map_filled.json), [80%](../../layouts/windows/world/map_filled_80.json), [120%](../../layouts/windows/world/map_filled_120.json) | [80%](../../layouts/windows/world/map_filled_80.png), [100%](../../layouts/windows/world/map_filled_100.png), [120%](../../layouts/windows/world/map_filled_120.png) |

## From the game

Map pictures, dungeon outlines, the date and time ([Maps](../../guide/09_game_art.md#maps)); the list of places; the house's facts from the server.
