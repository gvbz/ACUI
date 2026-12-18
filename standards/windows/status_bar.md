# Status bar

![Status bar: seven square buttons with the link, beneficial spells, harmful spells, vitae, burden, chess and log off signs](../images/status_bar.png)

Seven signs that show the character's state at a glance. A click on a sign opens what it stands for.

## Layout

| Part | Size |
|---|---|
| Window | 242 by 38, not sizable |
| Buttons | 32 by 32, 2 apart, 3 in from every side |
| Ground | Black (#000000) at 45% |
| Frame | The [thin border](../04_frames.md#the-thin-border), outside the window |

Signs, left to right:

| Sign | Tooltip | States | Click |
|---|---|---|---|
| Link | `Link Status` | Green. Yellow from 5 seconds without packets, 2% packet loss or 300 ms ping. Red from 20 seconds, 10% loss, 1000 ms ping, or no connection | Opens or closes the `Link Status` window |
| Beneficial spells | `Beneficial Spells in Effect` | Blue while one is active, else off | Opens or closes the effects window on beneficial spells |
| Harmful spells | `Harmful Spells in Effect` | Red while one is active, else off | Opens or closes the effects window on harmful spells |
| Vitae | `Vitae` | Rose while the character has vitae, else off | Opens or closes the vitae page |
| Burden | `Character Information` | Green under 100% of capacity, yellow from 100%, red from 200% | Opens the Character section on the page it last showed; a second click closes it |
| Chess | `Chess` | On during a game, else off | Opens or closes the chess page |
| Log off | `Log Off` | Always gold | Asks first, then logs off |

Spells that count: not vitae and not cooldowns. Capacity is buffed Strength times (150 + 30 per carrying capacity augmentation, up to five augmentations).

### Windows it opens

- **Effects window:** titled `Beneficial Spells in Effect` or `Harmful Spells in Effect`. Inside 360 wide, 576 high at first, at least 224. Sized from its bottom edge only. The strongest spell of each kind, with time left.
- **`Link Status` window:** inside 330 by 291.

## Pieces

| Family | Used for |
|---|---|
| `status_btn` | Each button's face |
| `status_sym_link` | Link sign, in green, yellow or red |
| `status_sym_beneficial` | Beneficial spells sign, blue or off |
| `status_sym_harmful` | Harmful spells sign, red or off |
| `status_sym_vitae` | Vitae sign, rose or off |
| `status_sym_burden` | Burden sign, in green, yellow or red |
| `status_sym_chess` | Chess sign, on or off |
| `status_sym_logoff_gold` | Log off sign |
| `tooltip` | Tooltips |

The sign is centered on its button.

## Behavior

- **Log off** asks with a [question window](../07_windows.md#question-windows): title `Log Off`, text `This will exit your character from the game world.`, buttons `Ok` and `Cancel`.
- **Tooltips** after half a second over a button, not while it is held.
- **Moving:** with Left Control (Quick-show) held, a drag anywhere moves the bar, its buttons included. Otherwise as in [Moving and sizing](../07_windows.md#moving-and-sizing).
- No close or pin button. The bar [snaps](../07_windows.md#snapping). Its place is kept per character.
- The two effects windows and the `Link Status` window close by their own close button or by Escape, as in [Stacking and Escape](../07_windows.md#stacking-and-escape).
- Feature pages: [Status bar](../../guide/features/status_bar.md).

## Layout data

What the client draws for this window, element by element, in [`layouts/windows/status_bar/`](../../layouts/windows/status_bar/). [How to read the files](../../layouts/README.md); [building a window from them](../../guide/12_using_the_layouts.md).

| State | Layout files | Pictures |
|---|---|---|
| `alarm` | [100%](../../layouts/windows/status_bar/alarm.json), [80%](../../layouts/windows/status_bar/alarm_80.json), [120%](../../layouts/windows/status_bar/alarm_120.json) | [80%](../../layouts/windows/status_bar/alarm_80.png), [100%](../../layouts/windows/status_bar/alarm_100.png), [120%](../../layouts/windows/status_bar/alarm_120.png) |
| `usual` | [100%](../../layouts/windows/status_bar/usual.json), [80%](../../layouts/windows/status_bar/usual_80.json), [120%](../../layouts/windows/status_bar/usual_120.json) | [80%](../../layouts/windows/status_bar/usual_80.png), [100%](../../layouts/windows/status_bar/usual_100.png), [120%](../../layouts/windows/status_bar/usual_120.png) |
| `warnings` | [100%](../../layouts/windows/status_bar/warnings.json), [80%](../../layouts/windows/status_bar/warnings_80.json), [120%](../../layouts/windows/status_bar/warnings_120.json) | [80%](../../layouts/windows/status_bar/warnings_80.png), [100%](../../layouts/windows/status_bar/warnings_100.png), [120%](../../layouts/windows/status_bar/warnings_120.png) |
