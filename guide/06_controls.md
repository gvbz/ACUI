# 6. Controls and their states

## The state machine

Every clickable control has the same three looks and one rule:

| State | When |
|---|---|
| `ready` | Nothing is happening |
| `hover` | The pointer is on it |
| `held` (or `pressed`) | The button is down on it |

The control acts on release, and only if the pointer is still on it. Dragging off and letting go does nothing.

A control that cannot be used shows `disabled` where the family has one. A button family without one (`button_red_low`, `button_grey_low`, `button_menu`) shows `pressed`; other controls draw their plain picture at half strength. It stays in place. A button's label is then drawn at 45%, and a button that waits for an entry looks the same as one that is not available.

## Controls that are on or off

Gems, check boxes, radio buttons and toggles have two sets of looks: `off`, `off_hover`, `off_held`, and `on`, `on_hover`, `on_held`. Check boxes, radio buttons and toggles add `disabled_off` and `disabled_on`. Gems have one `held` picture for the off side and one `disabled`.

A gem's sign is a second picture on top: `sym_<name>_off` while the gem is off, `sym_<name>_on` while it is on.

## By family

| Family | Draw | States |
|---|---|---|
| `button_red`, `button_grey` | nine-slice | ready, hover, pressed, disabled |
| `button_red_low`, `button_grey_low`, `button_menu` | nine-slice | ready, hover, pressed |
| `winbtn`, `winbtn_close`, `winbtn_pin`, `winbtn_pin_on`, `winbtn_minimize`, `winbtn_expand` | whole | ready, hover, held |
| `winbtn_clear` | whole | ready, hover, held, disabled |
| `gem`, `gem_sm`, `gem_xs` | whole | off, off_hover, held, on, on_hover, on_held, disabled |
| `check`, `radio`, `toggle` | whole | off, off_hover, off_held, on, on_hover, on_held, disabled_off, disabled_on |
| `tab`, `tab_section` | nine-slice | ready, hover, held, selected |
| `drop`, `drop_green` | nine-slice | ready, hover, held, open |
| `drop_row`, `drop_green_row`, `row` | nine-slice | ready, hover, held, selected |
| `menu_row`, `menu_green_row` | nine-slice | ready, hover, held |
| `slider_handle`, `scroll_thumb`, scrollbar caps | whole or nine-slice | ready, hover, held |
| `slot_empty`, `slot_filled`, `slot_equip` | whole | ready, hover, held |

Read the manifest for the full list; group by `family`.

## Scrollbars

A scrollbar is a track, a handle and two caps. Show it only when the content is taller than the box, and give the rows the full width when it is hidden. Draw `scroll_thumb_ridges` whole in the middle of the handle; do not stretch it with the handle.

## Drop-downs and menus

The list is a separate pop-up: `drop_list` or `menu_frame` as a nine-slice, rows inside it. A press anywhere outside closes it. Compare that press with the list's place in the same space; see "Pop-ups and the screen" in the standards, section 8.

## Tooltips

`tooltip` as a nine-slice wrapped to the text: 9 padding at the sides, 3 above and below, wrap at 320. Place it past the lower right of the cursor's picture and move it in at a screen edge.
