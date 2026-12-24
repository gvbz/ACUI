# 11. Check list for a finished window

## Look

- [ ] Every size is a whole pixel at 80, 100 and 120%.
- [ ] The frame's corners are not stretched and its lines are sharp.
- [ ] Text is Quattrocento, in the style its use calls for, centered on its capitals.
- [ ] The ground follows `Background Color` and fades with its opacity setting; text, icons and lines stay solid.
- [ ] No game art is missing and no placeholder is drawn.

## Controls

- [ ] Every clickable piece has its hover and held look.
- [ ] A control acts on release, and not after the pointer was dragged off it.
- [ ] A control that cannot be used looks not available and stays in place; a button that waits for an entry looks the same.
- [ ] A scrollbar shows only when there is something to scroll.
- [ ] Tooltips follow the one standard and never sit under the cursor.

## Behavior

- [ ] A press brings the window to the front.
- [ ] It moves by its head; with the interface locked, only while Quick-show is held.
- [ ] It snaps within 8 and Shift skips the snap.
- [ ] It sizes only on the edges it should.
- [ ] `Close` hides it and keeps its state; Escape closes it in the right order.
- [ ] Its place and size come back after a restart.
- [ ] Pinned (the Shortcut Menu and the plugin bar), nothing moves, the ground included.

## Pop-ups

- [ ] Menus, lists and tooltips work when the game window is not at the desktop's origin: borderless on a larger monitor, and on a second monitor.
- [ ] A submenu opens to the left when there is no room on the right.
- [ ] A press outside a list closes it; a press on a row acts.

## Scale and screens

- [ ] Checked at 1920x1080, 2560x1440, 3440x1440 and 3840x2160.
- [ ] After a scale change the window is still on screen and still snapped to what it was snapped to.

## Cost

- [ ] The window builds its contents once, not every frame and not while it is sized.
- [ ] A changed value updates its control in place.
