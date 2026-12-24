# 8. Menus and tooltips

## Right-click menus

`menu_frame` with rows 28 high: `menu_row_ready`, `menu_row_hover`, `menu_row_held`. `menu_green_frame` and the `menu_green_row` family are a green version; no menu uses it at present. `menu_arrow` marks a row with a submenu. It is a nine-slice over the whole row (28 high, as wide as the row): the arrow lies in its right part, 28 wide, which is never stretched.

- A row that does not apply is not shown.
- A submenu opens to the left when there is no room on the right. The arrow stays at the row's right end and is mirrored in its own place, so it points left.

What a right click does:

| On | Result |
|---|---|
| An item in a slot area | The item's menu |
| A pack | A menu with `Examine` and the pack's actions |
| A gem | Nothing. Gems take a left click only |
| A spell in the Spellbook | The spell's menu |
| A Shortcut or Auxiliary Menu slot | The slot's menu |
| An item in the vendor, trade or salvage window | A menu with only `Examine` |
| An object in the world | Examines it. With mouse look toggled on, it toggles mouse look and does not examine |

`Examine` is the first row of every menu that has it.

## Drop-down lists

See section 5. A list opens below its face, 3 apart, or above it when there is no room below.

## Tooltips

One standard for every tooltip:

- `tooltip` frame, 2 px. Text 13 / 19 regular. Padding 9 at the sides, 3 above and below.
- The frame wraps to the text. No minimum and no fixed width. A long text wraps at 320.
- A tooltip with several lines keeps its lines and is as wide as its widest. A title line is bold and gold. A `hairline` can separate lines.
- It opens after half a second of hover, just past the lower right corner of the cursor's picture, 2 away, so the cursor never covers it, at every cursor size and scale. Near a screen edge it moves in on that axis only.
- A progress text at the pointer (`Moving Items: 4 of 23`) uses the tooltip's place. No tooltip shows while it is up.

## Hover card

On items and spells, a card takes the tooltip's place when `Hover Descriptions` is on.

- 351 wide, with the thin border, not the tooltip frame.
- Sections with a line between them; values raised by an enchantment in green, lowered in red.
- Holding Shift keeps the card and opens a second window beside it: a spell's card, or the list of enchantments.

## Notices

Short messages centered at the top of the screen, newest on top, in bold 17. They take no input.

## Pop-ups and the screen

A menu, list, tooltip or hover card is placed and tested in the same space as the mouse: the desktop. A client whose window is not at the desktop's origin (a borderless window, a second monitor to the left) must convert between the window's own space and the desktop before it compares a press with a pop-up's place. If it does not, a press on a row counts as outside the list and closes it.
