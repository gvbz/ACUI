# Tools

## `draw_layout.py`

Draws a window from its layout file with the pieces and fonts of this repository. It is the worked example of how to use the files in [`layouts/`](../layouts/README.md): plain Python 3 and Pillow, no code from any client, commented for a reader who wants to port it.

```
pip install pillow
python tools/draw_layout.py layouts/windows/target_window/peace.json target_window.png
```

`--acui <folder>` names the repository's folder when the script is not in its `tools/`.

What it draws, element by element in the file's order:

| Element | How |
|---|---|
| `piece` | The piece's picture from its set's manifest: nine-slice (corners kept), whole (scaled to `rect`) or tiled; tinted, cut to `clip`, turned by `rotate`; the parts the client makes from a tab's picture (`frame`, `face_mask`). |
| `text` | Quattrocento at the size, centered on the box's height and placed by `align`, its shadow first, cut with an ellipsis when marked. The chat font is drawn with Quattrocento Regular as a stand-in. |
| `fill` | A rectangle, with rounded corners and an outline when the file gives them. |
| `line` | Through its points, at its width, with smooth edges. |
| `drawn` | Gradients from their stops; a slot's line by its rule. Other shapes as a grey box. |
| `game_art` | A grey box (`#606060`) where the client draws the game's own picture. |

The result has the size of the layout's `picture` and lines up with `<state>_100.png` pixel for pixel. Text edges differ a little: Pillow and the client draw glyphs differently.
