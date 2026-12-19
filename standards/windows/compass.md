# Compass

![Compass: a round map in a gold ring with N, E, S and W in green, the view cone and the gold character arrow in the middle, red impassable ground and contour lines on the map, three gems on the ring between W and N, and under the ring the Enter Coordinates gem, the character's and the destination's coordinates on two plates, the destination arrow and the distance](../images/compass.png)

A round map around the character with the creatures, players and objects nearby, and the way to the destination. It takes the place of the game's radar.

## Layout

| Part | Size |
|---|---|
| Ring | 248 to 500 across. First size from the [default layout](../01_sizes_and_scale.md#default-layouts-by-screen-size): 290 to 396 |
| Room around the ring | 12 |
| Ring band | 15 wide, gold; the map is the disc inside it |
| Graduations | `#302110`: every 5 degrees 3.2 by 1.1, every 15 degrees 5.5 by 1.4, at NE, SE, SW and NW 8.0 by 1.8; none at the letters |
| Letters | `N`, `E`, `S`, `W` in bold `#79D279` |
| Gems on the ring | Small gems (28) on the band's middle, 38 apart along it: `Remote Arrow` at NW, `Lock Interface` one step toward W, `Find Target` one step toward N |
| Plates | 132 by 28, 3 apart, the first 15 under the ring; ground `#020203`, 1 thin line, corners 4; bold 15 text |
| `Enter Coordinates` gem | Small gem, 8 left of the plates, level with the top plate |
| Character arrow | Gold `#FFB020`, edge `#281D0E`, in the middle along the facing |
| Destination arrow | Left half `#E2CB88`, right half `#966C30`, edge `#B48943`, 8 right of the plates, level with the top plate |
| Distance | One line of 19, 4 under the plates, `#BEBAAC` |
| Coordinates box | 132 by 32, in place of the lower plate |

Only the map changes with the ring's size. The ring, letters, plates, arrows and marks are drawn by the client, not pieces.

- **Top plate:** the character's coordinates with two decimals (`42.10N, 33.60E`), or `Dungeon` indoors. `#F9F9F3`; `#79D279` on arrival (within 3 m).
- **Lower plate:** the destination's coordinates in `#79D279`.
- **Detected targets** of Find Target: a red x, 7 across with lines 2, `#FF342C`, over each of the nearest 16; held just inside the edge for a target outside the disc.
- **Remote Arrow:** the destination arrow 3 times its size (126 long) as its own piece, with the distance under it in bold 18, `#E8DEC4`. No frame, no ground. First place centered across, its top at 12% of the screen's height.

## Pieces

| Family | Used for |
|---|---|
| `gem_sm` | The four gems |
| `sym_remote_arrow_sm` | `Remote Arrow` gem, lit while on |
| `sym_lock_interface_sm` | `Lock Interface` gem, lit while locked |
| `sym_find_target_sm` | `Find Target` gem, lit while its window is open |
| `sym_enter_coordinates_sm` | `Enter Coordinates` gem, lit while the box is open |
| `input` | Coordinates box |
| `tooltip` | Gem tooltips and mark names |

## Behavior

- **Show or hide:** N, or the Compass gem on the Map page. The game's radar stays hidden either way.
- **Move:** drag the Compass. **Size:** drag the ring. Both under the rule in [Moving and sizing](../07_windows.md#moving-and-sizing). It does not snap, sits behind windows and is not closed by Escape. Place, size and zoom are kept per character.
- **Zoom:** the wheel over the map, 100 m to 1,000 m across, 1.25 times a notch. First zoom about 195 m.
- **Marks:** a left click selects the object (the nearest mark within 6); a right click also examines it. An object selected here stays selected when it is far away ([Far selections](../../guide/features/target_window.md#far-selections)). A click on the map itself does nothing. The pointer resting half a second on a mark shows its name.
- **Top plate:** a left click copies the coordinates as shown, with the notice `Coordinates copied.`
- **`Enter Coordinates`:** opens the box. Enter sets the destination; Escape closes it. A click on the gem while the box is open closes it and clears the destination.
- **`Lock Interface`** locks and unlocks the windows. **`Find Target`** opens and closes the Find Target window.
- **`Remote Arrow`:** while on, the Compass shows no arrow and no distance. The large arrow stays while the Compass is hidden, moves only with Left Control (Quick-show) held, and does not size or snap. Its state and place are kept per character.
- **`Rotate Compass with Character`** (Settings): the map and letters turn with the character. Off: north stays up. The gems never turn.
- **Indoors:** the dungeon's outline instead of the land.
- **No destination:** no arrow, no distance. A destination that cannot be pointed to: the arrow drawn not available, no distance.
- Feature pages: [Compass and Remote Arrow](../../guide/features/compass.md), [Find Target](../../guide/features/find_target.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/compass/`](../../layouts/windows/compass/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `holtburg` | [100%](../../layouts/windows/compass/holtburg.json), [80%](../../layouts/windows/compass/holtburg_80.json), [120%](../../layouts/windows/compass/holtburg_120.json) | [80%](../../layouts/windows/compass/holtburg_80.png), [100%](../../layouts/windows/compass/holtburg_100.png), [120%](../../layouts/windows/compass/holtburg_120.png) |

## From the game

- **Marks:** every object the server gives a radar behavior (always, movement or attacking), in the radar's shapes and colors; an object 5 m or more above or below the character is drawn darker.
- **Map:** the land picture, dungeon outlines, impassable ground and contour lines. See [Maps](../../guide/09_game_art.md#maps).
