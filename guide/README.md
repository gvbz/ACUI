# AC++ implementation guide

How to build AC++, the revamped interface developed for the AC:Unreal client (https://github.com/gvbz/ACE/blob/gvbz/.github/ACpp/README.md), or parts of it, into another Asheron's Call client. It does not depend on a game engine: everything here is pictures, numbers and rules.

Read the standards in `standards/` for what the interface looks like. This guide says how to get there.

| Page | Contents |
|---|---|
| [1. What ACUI is and is not](01_what_acui_is.md) | What you get, what you supply, the licenses |
| [2. Tokens and manifests](02_tokens_and_manifests.md) | Reading `tokens.json` and each set's `manifest.json` |
| [3. Drawing frames from their slices](03_drawing_slices.md) | Nine-slice boxes, padding, whole pieces, tiles |
| [4. Scaling and choosing a set](04_scaling.md) | Which set for which scale, rounding, resampling |
| [5. Text and the font](05_text.md) | Quattrocento, sizes, centering on capitals |
| [6. Controls and their states](06_controls.md) | Names, states, when each picture shows |
| [7. Building a window step by step](07_building_a_window.md) | From an empty frame to a working window |
| [8. Slots](08_slots.md) | The grid, the layers of a slot, what goes in them |
| [9. Game art a client must supply](09_game_art.md) | Every place the interface shows the game's own art |
| [10. Sounds](10_sounds.md) | The one sound in ACUI |
| [11. Check list for a finished window](11_check_list.md) | What to test before calling a window done |
| [12. Using the layouts](12_using_the_layouts.md) | Building a window from its layout file, scaling it, placing it |
| [Feature pages](features/README.md) | What each feature does and the rules a client follows to behave the same |
