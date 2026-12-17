# 12. Using the layouts

Every window of AC++ has layout files in [`layouts/windows/`](../layouts/README.md): what the client draws for it, element by element, in drawing order, with the places and sizes it drew them at. This page builds a window from its file, with the target window as the example: [`layouts/windows/target_window/peace.json`](../layouts/windows/target_window/peace.json).

[`tools/draw_layout.py`](../tools/README.md) does all of this in about 400 lines of Python; read it beside this page.

## 1. Read the file

```json
{ "window": "target_window", "state": "peace", "scale": 100, "size": [354, 73], "picture": [0, 0, 354, 73], "elements": [ ... ] }
```

The window is 354 by 73. Its picture starts at its top left (it has no shadow). The elements follow, bottom first. Every position is from the window's top left, in design pixels in the 100% file.

## 2. Draw the elements in order

Keep the order: each element is drawn over the ones before it.

1. **The thin border.** The first 28 elements are `fill`s of one pixel and one pixel wide lines: the dark edge (`#000000D9`), the brown line inside it (`#907854`) and the corner pixels that round it. Draw each as a filled rectangle with its alpha. See [the thin border](../standards/04_frames.md#the-thin-border).
2. **The ground.** `toolbar_ground_peace_closed`, `draw` `whole`, at `[2, 2, 350, 69]`: the picture from `assets/game/100/` as it is.
3. **The hand and the glass.** `toolbar_use` and `toolbar_examine`, whole pictures.
4. **The six gems.** Each gem is two pieces at the same `box`: `gem_xs_off` (`rect` 54 by 54: its picture has 14 clear pixels of padding around the 26 by 26 gem) and its sign, such as `sym_community_xs_off` (34 by 34 with 4 of padding). Draw the picture at `rect`; `box` is where the gem itself is.
5. **The meter.** `toolbar_meter_health_empty`, then `toolbar_meter_health_full` with `clip` `[94, 54, 97, 11]`: the full picture drawn at its `rect` but only its left 97 pixels shown, the target's health (62%).
6. **The name.** A `text`: `Young Mosswart`, `Quattrocento-Bold` 12, `#F9F9F3`, with a `#000000` shadow 1 below, in the box `[94, 40, 157, 14]`, `align` `center`, `ellipsis`. Draw the shadow first at the offset, then the text, centered in the box, cut with an ellipsis when it is wider. The box is the standards' name line (157 wide, 92 across from the ground's left).

## 3. Put the client's own data in

- **`sample` texts** are test data. The file shows a made-up name; draw the selected target's name there. A `sample` of `false` is a fixed label: draw it as written.
- **`game_art`** elements show where the client draws the game's own pictures: item icons, spell icons, the character, the maps. The file gives the place; the picture comes from the user's game files ([game art](09_game_art.md)).
- **States.** A window has a file for each state the pages describe: the target window has `peace`, `melee`, `missile` and `magic`, and `melee` shows the pack open, a lit gem and no target. Build each state from its file, or build one and change what the state changes (the ground picture, the gem's `_on` picture, the meter).

## 4. Scale it

Two ways:

- **Use the files at 80 and 120%** (`<state>_80.json`, `<state>_120.json`): every place and size is already at that scale, and `set` says which picture to draw.
- **Scale the 100% file** for any other step with the rule of [scaling](04_scaling.md): every size and place `round(value × scale / 100)`, a half to the even number, and the pieces from the set that rule picks. Compare with the 80 and 120% files: the client lays out its windows from these sizes, so a window scaled this way lands within a pixel of them.

The Shortcut Menu has its own scale on top: its file says `set` 140 at its default scale.

## 5. Place it

The default layout files, [`layouts/defaults/`](../layouts/README.md#the-default-layouts), say where each window starts on each of the four screens, and how it keeps its place on others:

```json
"target_window": {"rect": [3086, 1265, 354, 73], "shown": true, "anchor": {"across": "right", "down": "bottom", "offset": [0, 102]}}
```

The target window sits at the right edge, 102 above the bottom (on the Auxiliary Menu). For a window snapped to another, place the one it follows first, then this one beside it as `snapped` says.

## 6. Check it

Draw the window from its file and compare it with the file's picture, `<state>_100.png`, pixel by pixel. Pieces, fills and lines should match; text edges differ a little with another text renderer. [`tools/draw_layout.py`](../tools/README.md) draws a window this way to start from.
