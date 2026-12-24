# 7. Building a window step by step

A framed window with a title, a list and two buttons, at 100%.

Every window of AC++ also has a layout file with each element in place: [12. Using the layouts](12_using_the_layouts.md).

## 1. The rectangle

Decide the inside size. The outside is the inside plus the frame, 4 on every side. Narrow list windows are 368 outside.

## 2. Ground

Fill the inside with the player's `Background Color`. Tile `tile_stone`, then `tile_grain` over it, from the inside's top left. Tile `tile_cloud` over the inside below the title bar, from that area's top left. Multiply the ground's alpha by the window's opacity setting. Nothing else in the window fades.

## 3. Frame and shadow

`shadow_panel` behind everything, `frame_thin` over everything, the content included, both as nine-slices (section 3).

## 4. Title bar

`titlebar` across the top, 40 high. The title in `window_title` style, gold, with its shadow, 8 from the side. `winbtn_close` at the right, 24, 8 from the frame.

## 5. Content area

Inside the body, leave 16 on all four sides. Lay everything out in whole pixels.

## 6. The list

`list_box` as a nine-slice for the box. Rows are `row_ready`, `row_hover`, `row_held` and `row_selected`, 32 high, with `body` text centered on its capitals. Add the scrollbar only when the rows do not fit.

## 7. The buttons

`button_red`, 32 high, at least 96 wide, 16 of padding at each side of the text. Buttons 12 apart; 16 between the content above and the buttons. On a question, the accepting button is at the left.

## 8. Behavior

- **Front:** a press brings the window to the front.
- **Move:** by the title bar. With the interface locked, only while the Quick-show key is held.
- **Snap:** to other windows and screen edges within 8; Shift skips it.
- **Close:** `Close` hides the window and keeps its state. Escape closes the window opened last.
- **Save:** keep its place and size per computer.

## 9. Scale

Run every size through the rule of section 4 and pick the set. Check the window at 80, 100 and 120%.

## Variations

- **Thin-border window** (chat, pack window, target window): no frame and no title bar. Draw the 1 px line in `thin_line` with a 1 px dark edge outside it, and round the outer corners at 2 px. `tokens.json` gives the mix for the corner pixels under `frame.thin_border.corner_mix`.
- **Tabs in the title line:** `tab_section_ready`, `tab_section_hover`, `tab_section_held` and `tab_section_selected` in place of the title, placed as on the main menu window.
- **Pinned** (the Shortcut Menu and the plugin bar only): hide the head and buttons and leave the content where it was. Do not move the ground.
- **Sizable:** only on the edges the window's page in the standards allows. Slot windows size by whole slots.
