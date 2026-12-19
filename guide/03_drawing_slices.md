# 3. Drawing frames from their slices

Every piece is drawn in one of three ways. The manifest's `draw` says which.

## Padding first

Many pieces have clear padding baked around the art, for a glow or a shadow. `design.pad` gives it in design pixels. The rule for all three ways of drawing:

- You lay out a **box**: the control's size from `tokens.json` or the standards.
- You draw the **picture** over that box grown by the padding on every side. The picture is larger than the box by twice the padding.

A 38 gem is laid out as a 38 box. Its picture in set 100 is 66 wide: 38 plus 14 of padding on each side. Draw it centered on the box, overhanging by 14.

Padding never takes part in layout. Two controls can sit closer than their pictures' edges; the glows overlap.

## Nine-slice

For frames and boxes that stretch. The picture is cut into nine parts by its four margins:

```
        left            right
      +------+--------+------+
 top  |  TL  |   T    |  TR  |
      +------+--------+------+
      |  L   | middle |  R   |
      +------+--------+------+
bottom|  BL  |   B    |  BR  |
      +------+--------+------+
```

1. Take the target rectangle: your box grown by the padding.
2. Draw the four corners at their own size, 1:1.
3. Stretch the top and bottom parts across, and the left and right parts down.
4. Stretch the middle both ways.

`margins` in the manifest are in the picture's own pixels and already include the padding, so use them as they are for the cut. A margin of 0 means that side has no fixed part: `titlebar` has fixed ends and stretches across its full height.

Do not scale the corners. If the target is smaller than the two margins together, the two fixed parts meet in the middle: each takes half the target.

Art that sits in a stretched middle is never stretched with the box. `menu_arrow` is its own piece, drawn in the row's right margin. The arrow of a drop-down face (`drop_ready` and its other looks) is in the picture: when the face is taller or shorter than the picture, add or take away rows above and below the arrow, never through it. `rule` and `slider_track` keep the height of their art, centered in their box, and stretch only along their length.

## Whole

Drawn as it is, 1:1, centered on its box grown by the padding. Gems, signs, check boxes, window buttons, slots, marks.

## Tile

Repeated across the area, 1:1, from the area's top left. `tile_stone`, `tile_grain` and `tile_cloud` make the main ground; the chain scrollbar's track is a tile too.

- A window's ground must not move when the window is pinned or its head is shown: start the tile from the same place in both states.
- The chain tile holds a whole number of links (`link` is the length of one), so repeating the whole tile keeps the chain unbroken.

## The window frame, worked through

At 100%, a window 400 by 300 outside:

1. Shadow: `shadow_panel` first, behind everything, as a nine-slice over the window's rectangle grown by 40 (its padding).
2. Ground: fill the inside with the `Background Color`, then `tile_stone` and `tile_grain` over the whole inside, from its top left.
3. Body: `tile_cloud` over the inside below the title bar, from that area's top left, then a dark fade from its top.
4. Title bar: `titlebar` as a nine-slice across the top of the inside, 40 high.
5. Content: the title text, 8 from the side, and `winbtn_close`, 8 from the frame; then the window's own content.
6. Frame: `frame_thin` last, over everything, as a nine-slice over the window's rectangle grown by 8 (its padding). In set 100 the picture is 224 with margins of 44: the frame's 36 plus the 8 of padding.
