# Tooltip

![Tooltip of a Shortcut Menu slot just past the pointer: the title Element Changer: Fire in bold gold and the line Key: V+1](../images/element_changer_tooltip.png)

A small plate that names what the pointer rests on. One standard for every hover tooltip of AC++. Items and spells show the [hover card](hover_card.md) instead.

## Layout

| Part | Size |
|---|---|
| Frame | The `tooltip` piece, 2 wide |
| Padding | 9 at the sides, 3 above and below, inside the frame |
| Text | 13 regular on a 19 line, `#F9F9F3` |
| Width | Wrapped to the text; no minimum and no fixed width |

### One-line form

A name or a short text: a plate as wide as its text. A longer text wraps by words so the plate stays within 320.

### Titled form

- Title in bold 13 on a 19 line, gold (`#F6EAB3`).
- Then lines in 13: a label at the left and, where there is one, a value at the right, at least 9 from the label.
- A hairline between groups of lines, 4 above and below it.
- As wide as its widest line.

Shortcut Menu slots use the titled form: the slot's name, then `Key: <key>` or `No key`, then a line that says why the slot cannot act, or `Drag an item or a spell here.` on an empty slot.

## Pieces

| Family | Used for |
|---|---|
| `tooltip` | Frame and ground, stretched to the text |
| `hairline` | Line between groups |

## Behavior

- **Opens** after the pointer rests half a second on a part that has one. Not while a button is held.
- **Place:** the top left just past the lower right corner of the cursor's picture as drawn, 2 away, on both axes. It never lies under the cursor, at any cursor size or `Interface Scale`. Near the screen's right or bottom edge it moves in on that axis only. See [Tooltips](../08_menus_and_tooltips.md#tooltips).
- **Closes** when the pointer leaves the part, and on any press. It takes no clicks.
- **Progress text** at the pointer (`Moving Items: 4 of 23`) uses the same place and look; while it shows, no hover tooltip shows.
- Gems, status signs, slots and the marks on the [Compass](compass.md) use this tooltip.
- Feature pages: [Hover Descriptions](../../guide/features/hover_descriptions.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/tooltip/`](../../layouts/windows/tooltip/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `title` | [100%](../../layouts/windows/tooltip/title.json), [80%](../../layouts/windows/tooltip/title_80.json), [120%](../../layouts/windows/tooltip/title_120.json) | [80%](../../layouts/windows/tooltip/title_80.png), [100%](../../layouts/windows/tooltip/title_100.png), [120%](../../layouts/windows/tooltip/title_120.png) |
