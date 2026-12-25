# 2. Colors

Colors are sRGB. Most of the look comes from the textures; these are the colors a client sets itself.

## Text

| Name | Color | Used for |
|---|---|---|
| `ink` | `#F9F9F3` | Regular text, button text |
| `ink_muted` | `#A8A49A` | Captions, secondary text |
| `ink_disabled` | `#7D7A73` | Text of a control that is not available, buttons apart |
| button label, not available | `#F9F9F3` at 45% | The label of a button that is not available or waits for an entry; its shadow at 45% too |
| `gold` | `#F6EAB3` | Window titles, tooltip titles |
| name in text | `#FFFF00` | A name inside a line of text |
| `focus` | `#6DD1FF` | The ground of selected text in an input (at 35%); the guide line shown while a window snaps |

Window titles and button text carry a shadow.

## Lines

| Name | Color | Used for |
|---|---|---|
| `thin_line` | `#907854` | Every thin line: lists, scroll boxes, insets, table head lines, the thin border |
| `thin_line_edge` | black at 85% | The dark edge outside the thin border's line |

## Row grounds

Rows drawn without a piece: the tables of the Quests and Community pages, the Map page's `Waypoints` list, the Atlas table and the Fellowship blocks.

| Row | Color |
|---|---|
| Under the pointer | `#261E13` |
| Selected | `#41321A` |

The selected command on `Keybinds` has the selected color; its rows have no hover look.

## Ground colors

The player picks one `Background Color`. It sits under the stone and grain textures of the main menu window, and under the shaded stone of the pack windows and both shortcut menus.

| Name | Color |
|---|---|
| Umber | `#19140E` |
| Grey | `#151517` |
| Slate Blue | `#0F141B` |
| Oxblood (default) | `#1A0F0E` |
| Moss | `#101610` |
| Violet Dusk | `#15111B` |

## Hover card

| Use | Color |
|---|---|
| A value raised by an enchantment | `#76CC70` |
| A value lowered | `#E26054` |
| Spell name | `#82B0FF` |
| Mana bar, and its track | `#5696EC`, `#221E1A` |
| Line under the head | `#907854` |
| Line between sections | `#544836` |
| Tag plate | `#282118` |
| Figure cell, and its edge | `#1E1913`, `#3C3224` |
| Band shown while Shift is held | `rgba(255,236,180,0.13)` |

## Rules

- A red button stays red wherever it is used, as long as it can be pressed.
- A piece that is not available is drawn dimmed and stays in place. Gem signs and page arrows are drawn at half strength; a check box, radio button or toggle uses its own not-available picture, and so do `button_red`, `button_grey`, `button_red_low`, `button_grey_low` and `targetbar_split`: grey, not a darker red. `button_menu` has none and shows its pressed picture ([Buttons](05_controls.md#buttons)).
- Game icons keep the game's own colors.
