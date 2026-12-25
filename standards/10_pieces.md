# 10. Pieces

Every piece family of `assets/`, from the manifests. Sizes are at 100% (set 100): the picture with its padding, and the box it is laid out in without the padding. Margins are a nine-slice's fixed parts in design pixels, left, top, right, bottom, without the padding. Each state is a picture of its own; the manifest gives its file. Sets 80, 120, 140 and 160 have the same pieces at their own sizes.

- Where a state's picture has another size, the table names it. The hover picture of a button and the hover and held pictures of a window button and of `raise` have more clear padding, for their glow: 14 in place of 12, and 14 in place of 8. The box without padding stays the same, so read the padding (`design.pad`) from the entry of the picture being drawn, not from the ready one.
- Some pictures are RGB files with no alpha channel, among them `titlebar`, and in some sets the `row` and `menu_row` families and the vitals' bars. Read them as opaque.

## Main

In `assets/<set>/`. Signs are in [Signs](#signs).

| Family | States | Drawn | With padding | Without padding | Margins | Used for |
|---|---|---|---|---|---|---|
| `frame_thin` | - | nine-slice | 224 x 224 | 208 x 208 | 36, 36, 36, 36 | Frame of every framed window |
| `shadow_panel` | - | nine-slice | 280 x 280 | 200 x 200 | 48, 48, 48, 48 | Soft shadow behind a framed window |
| `titlebar` | - | nine-slice | 300 x 40 | 300 x 40 | 12, 0, 12, 0 | Title bar of a framed window |
| `tile_stone` | - | tile | 420 x 420 | 420 x 420 | - | Stone ground |
| `tile_grain` | - | tile | 160 x 160 | 160 x 160 | - | Grain over the stone ground |
| `tile_cloud` | - | tile | 600 x 600 | 600 x 600 | - | Clouding over a framed window's body |
| `button_red` | ready, pressed, hover, disabled | nine-slice | 144 x 56; hover 148 x 60 | 120 x 32 | 8, 6, 8, 6 | The usual button |
| `button_red_low` | ready, pressed, hover, disabled | nine-slice | 144 x 56; hover 148 x 60 | 120 x 32 | 8, 6, 8, 6 | Button with a 2 px frame; the Keybinds page's key cells |
| `button_grey` | ready, pressed, disabled, hover | nine-slice | 144 x 56; hover 148 x 60 | 120 x 32 | 8, 6, 8, 6 | Grey button; no window uses it at present |
| `button_menu` | ready, pressed, hover | nine-slice | 224 x 56; hover 228 x 60 | 200 x 32 | 8, 6, 8, 6 | The `Game Play` page's menu buttons |
| `winbtn` | ready, hover, held | whole | 40 x 40; hover, held 52 x 52 | 24 x 24 | - | Plain window button: the Shortcut Menu's `Smaller` and `Larger`, the chat windows' jump button |
| `winbtn_close` | ready, hover, held | whole | 40 x 40; hover, held 52 x 52 | 24 x 24 | - | `Close` |
| `winbtn_minimize` | ready, hover, held | whole | 40 x 40; hover, held 52 x 52 | 24 x 24 | - | `Minimize` on the main chat window and the plugin bar |
| `button_grey_low` | ready, pressed, hover, disabled | nine-slice | 144 x 56; hover 148 x 60 | 120 x 32 | 8, 6, 8, 6 | Grey button with a 2 px frame; no window uses it at present |
| `winbtn_expand` | ready, hover, held | whole | 40 x 40; hover, held 52 x 52 | 24 x 24 | - | Expand button of the main chat window |
| `winbtn_pin` | ready, hover, held | whole | 40 x 40; hover, held 52 x 52 | 24 x 24 | - | `Pin`, off |
| `winbtn_pin_on` | ready, hover, held | whole | 40 x 40; hover, held 52 x 52 | 24 x 24 | - | `Pin`, on |
| `gem` | off, off_hover, held, on, on_hover, on_held, disabled | whole | 66 x 66 | 38 x 38 | - | Large gems on the Backpack page |
| `gem_sm` | off, off_hover, held, on, on_hover, on_held, disabled | whole | 56 x 56 | 28 x 28 | - | Small gems: title lines, the Compass, the combat bar's switches, the Journal page |
| `check` | off, off_hover, off_held, on, on_hover, on_held, disabled_off, disabled_on | whole | 44 x 44 | 20 x 20 | - | Check box |
| `radio` | off, off_hover, off_held, on, on_hover, on_held, disabled_off, disabled_on | whole | 44 x 44 | 20 x 20 | - | Radio button |
| `toggle` | off, off_hover, off_held, on, on_hover, on_held, disabled_off, disabled_on | whole | 64 x 46 | 40 x 22 | - | Toggle |
| `drop` | ready, hover, held, open | nine-slice | 224 x 56 | 200 x 32 | 8, 8, 32, 8 | Drop-down face, with its arrow drawn in |
| `drop_green` | ready, hover, held, open | nine-slice | 224 x 56 | 200 x 32 | 8, 8, 32, 8 | Green drop-down face: the Books page, the vendor's category list |
| `input` | - | nine-slice | 208 x 40 | 200 x 32 | 8, 8, 8, 8 | Text input, 32 high |
| `input_low` | - | nine-slice | 208 x 32 | 200 x 24 | 8, 6, 8, 6 | Text input, 24 high: the split box's number field |
| `slider_track` | - | nine-slice | 252 x 34 | 240 x 22 | 6, 0, 6, 0 | Slider track |
| `slider_handle` | ready, hover, held | whole | 46 x 54 | 14 x 22 | - | Slider handle |
| `scroll_track` | - | nine-slice | 14 x 120 | 14 x 120 | 0, 4, 0, 4 | Standard scrollbar's track |
| `scroll_cap_up` | ready, hover, held | whole | 34 x 34 | 14 x 14 | - | Standard scrollbar's up arrow |
| `scroll_cap_down` | ready, hover, held | whole | 34 x 34 | 14 x 14 | - | Standard scrollbar's down arrow |
| `scroll_thumb` | ready, hover, held | nine-slice | 42 x 88 | 14 x 60 | 2, 6, 2, 6 | Standard scrollbar's handle |
| `scroll_chain_cap_up` | ready, hover, held | whole | 34 x 34 | 14 x 14 | - | Chain scrollbar's up arrow |
| `scroll_chain_cap_down` | ready, hover, held | whole | 34 x 34 | 14 x 14 | - | Chain scrollbar's down arrow |
| `scroll_chain_thumb` | ready, hover, held | nine-slice | 42 x 88 | 14 x 60 | 2, 6, 2, 6 | Chain scrollbar's handle |
| `scroll_thumb_ridges` | - | whole | 14 x 16 | 14 x 16 | - | Ridges on the middle of a standard handle |
| `hscroll_track` | - | nine-slice | 120 x 14 | 120 x 14 | 4, 0, 4, 0 | Standard scrollbar, lying: track |
| `hscroll_cap_left` | ready, hover, held | whole | 34 x 34 | 14 x 14 | - | Standard scrollbar, lying: left arrow |
| `hscroll_cap_right` | ready, hover, held | whole | 34 x 34 | 14 x 14 | - | Standard scrollbar, lying: right arrow |
| `hscroll_thumb` | ready, hover, held | nine-slice | 88 x 42 | 60 x 14 | 6, 2, 6, 2 | Standard scrollbar, lying: handle |
| `hscroll_chain_cap_left` | ready, hover, held | whole | 34 x 34 | 14 x 14 | - | Chain scrollbar, lying: left arrow |
| `hscroll_chain_cap_right` | ready, hover, held | whole | 34 x 34 | 14 x 14 | - | Chain scrollbar, lying: right arrow |
| `hscroll_chain_thumb` | ready, hover, held | nine-slice | 88 x 42 | 60 x 14 | 6, 2, 6, 2 | Chain scrollbar, lying: handle |
| `hscroll_thumb_ridges` | - | whole | 16 x 14 | 16 x 14 | - | Ridges on the middle of a lying handle |
| `tab` | ready, hover, held, selected | nine-slice | 140 x 34; selected 140 x 35 | 140 x 34; selected 140 x 35 | 16, 16, 16, 6 | Page tab |
| `tab_section` | ready, hover, held, selected | nine-slice | 140 x 34; selected 140 x 35 | 140 x 34; selected 140 x 35 | 16, 16, 16, 6 | Section tab, and tabs in a title line |
| `tab_line` | - | nine-slice | 120 x 4 | 120 x 4 | 2, 0, 2, 0 | Line at the foot of a tab row |
| `row` | ready, hover, held, selected | nine-slice | 400 x 32 | 400 x 32 | 8, 4, 8, 4 | List row |
| `menu_frame` | - | nine-slice | 260 x 156 | 204 x 100 | 8, 8, 8, 8 | Right-click menu's frame |
| `menu_green_frame` | - | nine-slice | 264 x 160 | 208 x 104 | 8, 8, 8, 8 | Green menu frame; no menu uses it at present |
| `slot_empty` | ready, hover, held | whole | 68 x 68 | 40 x 40 | - | Slot with nothing in it |
| `slot_filled` | ready, hover, held | whole | 68 x 68 | 40 x 40 | - | Slot with an item |
| `slot_equip` | ready, hover, held | whole | 68 x 68 | 40 x 40 | - | Equipment place |
| `slot_selected` | - | whole | 68 x 68 | 40 x 40 | - | In place of the slot piece: a selected slot |
| `slot_drop` | - | whole | 68 x 68 | 40 x 40 | - | In place of the slot piece: where a dragged item would land |
| `list_box` | - | nine-slice | 208 x 128 | 200 x 120 | 16, 16, 16, 16 | Box of a list or table |
| `tooltip` | - | nine-slice | 310 x 132 | 278 x 100 | 10, 10, 10, 10 | Tooltip frame; the hover card's ground |
| `rule` | - | nine-slice | 212 x 18 | 200 x 6 | 4, 0, 4, 0 | Double rule on a page |
| `rule_gem` | - | whole | 36 x 30 | 12 x 6 | - | Gem in the middle of the double rule |
| `heading_marker` | - | whole | 19 x 32 | 7 x 20 | - | Diamond before a heading |
| `heading_line` | - | whole | 300 x 2 | 300 x 2 | - | Line after a heading, fading out |
| `hairline` | - | nine-slice | 200 x 2 | 200 x 2 | 4, 0, 4, 0 | Single fine line |
| `drop_list` | - | nine-slice | 248 x 148 | 200 x 100 | 8, 8, 8, 8 | Drop-down list's frame |
| `drop_green_list` | - | nine-slice | 248 x 152 | 200 x 104 | 8, 8, 8, 8 | Green drop-down list's frame |
| `menu_arrow` | - | nine-slice | 200 x 28 | 200 x 28 | 8, 4, 28, 4 | Arrow of a menu row with a submenu |
| `scroll_chain_track_tile` | - | tile | 14 x 96 | 14 x 96 | - | Chain scrollbar's track, repeated |
| `hscroll_chain_track_tile` | - | tile | 96 x 14 | 96 x 14 | - | Chain scrollbar, lying: track, repeated |
| `drop_row` | ready, hover, held, selected | nine-slice | 200 x 28 | 200 x 28 | 6, 4, 6, 4 | Drop-down list row |
| `drop_green_row` | ready, hover, held, selected | nine-slice | 200 x 28 | 200 x 28 | 6, 4, 6, 4 | Green drop-down list row |
| `menu_row` | ready, hover, held | nine-slice | 300 x 28 | 300 x 28 | 6, 4, 6, 4 | Right-click menu row |
| `menu_green_row` | ready, hover, held | nine-slice | 300 x 28 | 300 x 28 | 6, 4, 6, 4 | Green menu row; no menu uses it at present |
| `targetbar_frame` | - | nine-slice | 224 x 60 | 204 x 40 | 6, 6, 6, 6 | Frame of the split box |
| `targetbar_split` | ready, hover, pressed, disabled | nine-slice | 84 x 44 | 60 x 20 | 8, 6, 8, 6 | The split box's `Split` button |
| `targetbar_close` | ready, hover, held | whole | 44 x 44 | 20 x 20 | - | The split box's close box |
| `raise` | ready, hover, held, disabled | whole | 46 x 42; hover, held 58 x 54 | 30 x 26 | - | Raise arrows on the Character pages |
| `inset` | - | nine-slice | 208 x 128 | 200 x 120 | 20, 20, 20, 20 | Sunk area: the Spell Description box, the raise box |
| `meter_xp` | empty, full | whole | 284 x 32 | 276 x 24 | - | Level bar on the Character pages |
| `meter_raise` | empty, full | whole | 438 x 38 | 430 x 30 | - | `XP to Raise` bar |
| `meter_vital_sm_health` | empty, full | whole | 154 x 28 | 146 x 20 | - | Fellow's health bar |
| `meter_vital_sm_stamina` | empty, full | whole | 154 x 28 | 146 x 20 | - | Fellow's stamina bar |
| `meter_vital_sm_mana` | empty, full | whole | 154 x 28 | 146 x 20 | - | Fellow's mana bar |
| `worldbar_health` | empty, full | whole | 66 x 10 | 64 x 8 | - | Health bar above a monster |
| `gem_xs` | off, off_hover, held, on, on_hover, on_held, disabled | whole | 54 x 54 | 26 x 26 | - | The target window's gems |
| `status_btn` | ready, hover, held | whole | 48 x 48 | 32 x 32 | - | Status bar button |
| `status_sym_link` | green, yellow, red | whole | 44 x 44 | 32 x 32 | - | Status bar: link sign |
| `status_sym_beneficial` | blue, off | whole | 44 x 44 | 32 x 32 | - | Status bar: beneficial spells sign |
| `status_sym_harmful` | off, red | whole | 44 x 44 | 32 x 32 | - | Status bar: harmful spells sign |
| `status_sym_vitae` | off, rose | whole | 44 x 44 | 32 x 32 | - | Status bar: vitae sign |
| `status_sym_burden` | green, yellow, red | whole | 44 x 44 | 32 x 32 | - | Status bar: burden sign |
| `status_sym_chess` | off, on | whole | 44 x 44 | 32 x 32 | - | Status bar: chess sign |
| `status_sym_logoff_gold` | - | whole | 44 x 44 | 32 x 32 | - | Status bar: log off sign |
| `power_marker` | - | whole | 22 x 26 | 14 x 18 | - | Mark on the power bar |
| `height_btn` | ready, hover, held, current, current_hover | whole | 108 x 38 | 96 x 26 | - | Combat bar's height buttons |
| `dot` | green, yellow, red | whole | 22 x 22 | 10 x 10 | - | Link Status dots |
| `page_arrow_up` | ready, hover | whole | 17 x 20 | 11 x 14 | - | Shortcut Menu page arrow |
| `page_arrow_down` | ready, hover | whole | 17 x 20 | 11 x 14 | - | Shortcut Menu page arrow |
| `page_arrow_left` | ready, hover | whole | 16 x 20 | 10 x 14 | - | Shortcut Menu page arrow, one row |
| `page_arrow_right` | ready, hover | whole | 16 x 20 | 10 x 14 | - | Shortcut Menu page arrow, one row |
| `toolbar_meter_health` | empty, full | whole | 157 x 11 | 157 x 11 | - | Target window's health meter |
| `toolbar_meter_mana` | empty, full | whole | 157 x 11 | 157 x 11 | - | Target window's mana meter |
| `vital_health_full` | 13, 15, 17, 19, 21, 23, 25 | whole | 600 x the state | 600 x the state | - | Vitals: health bar, one picture per bar height, 13 to 25: the state is the height |
| `vital_stamina_full` | 13, 15, 17, 19, 21, 23, 25 | whole | 600 x the state | 600 x the state | - | Vitals: stamina bar, one picture per bar height, 13 to 25: the state is the height |
| `vital_mana_full` | 13, 15, 17, 19, 21, 23, 25 | whole | 600 x the state | 600 x the state | - | Vitals: mana bar, one picture per bar height, 13 to 25: the state is the height |
| `jump_bar` | full, empty | whole | 1158 x 26 | 1150 x 18 | - | Jump meter's bar |
| `power_bar` | full, empty | whole | 1158 x 26 | 1150 x 18 | - | Combat bar's power bar |
| `mark_protected` | - | whole | 12 x 12 | 12 x 12 | - | Protected item |
| `mark_buff_idle` | - | whole | 9 x 14 | 9 x 14 | - | Shortcut Menu slot with `Buff While Idle` |
| `mark_autocast` | - | whole | 12 x 12 | 12 x 12; 16 in set 140, 18 in set 160 | - | Shortcut Menu slot with `Autocast` on |
| `mark_autocast_paused` | - | whole | 12 x 12 | 12 x 12; 16 in set 140, 18 in set 160 | - | Shortcut Menu slot with `Autocast` waiting |
| `vitals_orient` | ready, hover, held | whole | 18 x 18 | 18 x 18 | - | Vitals: `Change Orientation` |
| `vitals_split` | ready, hover, held | whole | 18 x 18 | 18 x 18 | - | Vitals: `Split` |
| `vitals_stack` | ready, hover, held | whole | 18 x 18 | 18 x 18 | - | Vitals: `Stack` |
| `winbtn_clear` | ready, hover, held, disabled | whole | 40 x 40; hover, held 52 x 52 | 24 x 24 | - | The Shortcut Menu's `Clear Page` |

## Unused

In `assets/unused/<set>/`. Drawn for the interface and not used by it at present. Signs are in [Signs](#signs).

| Family | States | Drawn | With padding | Without padding | Margins | Used for |
|---|---|---|---|---|---|---|
| `frame_full` | - | nine-slice | 228 x 228 | 212 x 212 | 48, 48, 48, 48 | not used |
| `drop_arrow` | down, up | nine-slice | 200 x 32 | 200 x 32 | 8, 8, 32, 8 | not used |
| `slot_protected` | - | whole | 68 x 68 | 40 x 40 | - | not used |
| `targetbar_vial_health` | - | whole | 200 x 13 | 200 x 13 | - | not used |
| `vitals_frame` | - | nine-slice | 180 x 62 | 164 x 46 | 8, 8, 8, 8 | not used |
| `mark_blocked` | - | whole | 26 x 26 | 26 x 26 | - | not used |

## Game

In `assets/game/<set>/`. Pictures from the game's own files; see `assets/game/README.md`.

| Family | States | Drawn | With padding | Without padding | Margins | Used for |
|---|---|---|---|---|---|---|
| `toolbar_use` | ready, pressed | whole | 23 x 31 | 23 x 31 | - | Target window's hand (use) |
| `toolbar_examine` | ready, pressed | whole | 22 x 31 | 22 x 31 | - | Target window's magnifying glass (examine) |
| `toolbar_ground_peace` | closed, open, pressed_closed, pressed_open | whole | 350 x 69 | 350 x 69 | - | Target window's ground in peace mode |
| `toolbar_ground_melee` | closed, open, pressed_closed, pressed_open | whole | 350 x 69 | 350 x 69 | - | Target window's ground in melee mode |
| `toolbar_ground_missile` | closed, open, pressed_closed, pressed_open | whole | 350 x 69 | 350 x 69 | - | Target window's ground in missile mode |
| `toolbar_ground_magic` | closed, open, pressed_closed, pressed_open | whole | 350 x 69 | 350 x 69 | - | Target window's ground in magic mode |
| `mark_spirit` | - | whole | 14 x 14 | 14 x 14 | - | `Summon` slot with `Autofill Spirit` |
| `attack_melee` | - | whole | 37 x 34 | 37 x 34 | - | Melee attack slots |
| `attack_missile` | - | whole | 37 x 34 | 37 x 34 | - | Missile attack slots |

## Signs

The signs drawn on gems, `sym_<name>` for a large gem, `sym_<name>_sm` for a small one, `sym_<name>_xs` for the target window's. A sign is drawn over the same box as its gem ([Gems](05_controls.md#gems)).

| Sign | Group | Gem | States | With padding | Without padding | Used for |
|---|---|---|---|---|---|---|
| `sym_recharge_equipment_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | `Recharge Equipment` on the Backpack page's `Ratings` line |
| `sym_lock_interface_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Compass: `Lock Interface` |
| `sym_enter_coordinates_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Compass: `Enter Coordinates` |
| `sym_sell_all` | main | `gem` | off, on | 46 x 46 | 38 x 38 | `Global Inventory` gem |
| `sym_recharge_equipment` | main | `gem` | off, on | 46 x 46 | 38 x 38 | Large version; the interface draws the small one |
| `sym_zoom_in_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Map page: `Zoom In` |
| `sym_zoom_out_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Map page: `Zoom Out` |
| `sym_center_on_character_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Map page: `Center on Character` |
| `sym_move_page_up_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Journal page: move a page up |
| `sym_move_page_down_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Journal page: move a page down |
| `sym_auto_combine_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | `Auto Combine` on the Backpack page's `Ratings` line |
| `sym_select_target_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Backpack page: `Select Target` |
| `sym_give_selected` | main | `gem` | off, on | 46 x 46 | 38 x 38 | `Give Selected` gem |
| `sym_autopack` | main | `gem` | off, on | 46 x 46 | 38 x 38 | `Autopack` gem |
| `sym_give_all` | main | `gem` | off, on | 46 x 46 | 38 x 38 | `Give All` gem |
| `sym_show_protected_items` | main | `gem` | off, on | 46 x 46 | 38 x 38 | `Show Protected Items` gem |
| `sym_sell_all_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Small version; not drawn at present |
| `sym_community_xs` | main | `gem_xs` | off, on | 34 x 34 | 26 x 26 | Target window: Community |
| `sym_spells_xs` | main | `gem_xs` | off, on | 34 x 34 | 26 x 26 | Target window: Spells |
| `sym_shortcut_menu_xs` | main | `gem_xs` | off, on | 34 x 34 | 26 x 26 | Target window: Shortcut Menu |
| `sym_world_xs` | main | `gem_xs` | off, on | 34 x 34 | 26 x 26 | Target window: World |
| `sym_settings_xs` | main | `gem_xs` | off, on | 34 x 34 | 26 x 26 | Target window: Settings |
| `sym_character_xs` | main | `gem_xs` | off, on | 34 x 34 | 26 x 26 | Target window: Character |
| `sym_autorepeat_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Combat bar: `Auto Repeat` |
| `sym_autotarget_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Combat bar: `Auto Target` |
| `sym_viewcombat_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Combat bar: `View Combat` |
| `sym_clear_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Map page: `Clear` the destination |
| `sym_compass_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Map page: `Compass` |
| `sym_back_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Wiki window: back |
| `sym_forward_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Wiki window: forward |
| `sym_reload_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Wiki window: reload |
| `sym_wiki_sm` | main | `gem_sm` | off, off_hover, on, held, on_hover, on_held | 36 x 36 | 28 x 28 | Map page: the wiki gem |
| `sym_home_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Wiki window: home |
| `sym_remote_arrow_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Compass: `Remote Arrow` |
| `sym_find_target_sm` | main | `gem_sm` | off, on | 36 x 36 | 28 x 28 | Compass: `Find Target` |
| `sym_sort_by_item_type_sm` | unused | `gem_sm` | off, on | 36 x 36 | 28 x 28 | not used |
| `sym_auto_repeat_sm` | unused | `gem_sm` | off, on | 36 x 36 | 28 x 28 | not used |
| `sym_auto_target_sm` | unused | `gem_sm` | off, on | 36 x 36 | 28 x 28 | not used |
| `sym_view_combat_sm` | unused | `gem_sm` | off, on | 36 x 36 | 28 x 28 | not used |
| `sym_move_window_sm` | unused | `gem_sm` | off, on | 36 x 36 | 28 x 28 | not used |
| `sym_resize_window_sm` | unused | `gem_sm` | off, on | 36 x 36 | 28 x 28 | not used |
| `sym_sort_by_item_type` | unused | `gem` | off, on | 46 x 46 | 38 x 38 | not used |
| `sym_sort_by_weight` | unused | `gem` | off, on | 46 x 46 | 38 x 38 | not used |
| `sym_auto_combine` | unused | `gem` | off, on | 46 x 46 | 38 x 38 | not used |
| `sym_sort_by_weight_sm` | unused | `gem_sm` | off, on | 36 x 36 | 28 x 28 | not used |
| `sym_protect_pack_sm` | unused | `gem_sm` | off, on | 36 x 36 | 28 x 28 | not used |
| `sym_pack_window_sm` | unused | `gem_sm` | off, on | 36 x 36 | 28 x 28 | not used |
| `sym_give_all_sm` | unused | `gem_sm` | off, on | 36 x 36 | 28 x 28 | not used |
| `sym_give_selected_sm` | unused | `gem_sm` | off, on | 36 x 36 | 28 x 28 | not used |
| `sym_show_protected_items_sm` | unused | `gem_sm` | off, on | 36 x 36 | 28 x 28 | not used |
| `sym_quests_xs` | unused | `gem_xs` | off, on | 34 x 34 | 26 x 26 | not used |
