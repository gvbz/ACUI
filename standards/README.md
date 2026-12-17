# AC++ interface standards

The rules of AC++, the revamped interface developed for the AC:Unreal client (https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md). They say how the interface looks and behaves, so another client can draw the same windows from the pieces in `assets/`.

Sizes are in design pixels: pixels at 100% Interface Scale. `assets/tokens.json` holds the same values for code. Piece names such as `frame_thin` are files in `assets/<set>/`, described in that folder's `manifest.json`.

| Page | Contents |
|---|---|
| [1. Sizes and scale](01_sizes_and_scale.md) | Interface Scale, the texture sets, rounding, the default layouts by screen size |
| [2. Colors](02_colors.md) | Text colors, lines, the six ground colors |
| [3. Text](03_text.md) | The font, sizes by use, centering, wording |
| [4. Frames](04_frames.md) | The window frame, the thin border, lines, grounds, opacity |
| [5. Controls](05_controls.md) | Buttons, gems, tabs, check boxes, drop-downs, inputs, sliders, scrollbars, tables |
| [6. Slots](06_slots.md) | The slot grid, slot states, marks, selection, what goes in a slot |
| [7. Windows](07_windows.md) | Title line, window buttons, moving, sizing, pinning, snapping, stacking, question windows |
| [8. Menus and tooltips](08_menus_and_tooltips.md) | Right-click menus, drop-down lists, tooltips, the hover card, pop-ups on screen |
| [9. Windows, one by one](windows/README.md) | A page for each window with its picture |
| [10. Pieces](10_pieces.md) | Every piece by name, with its size and states |

Pictures are from the client at 3440x1440 and 100% Interface Scale unless a page says otherwise.
