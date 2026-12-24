"""Draw an AC++ window from its layout file.

    python draw_layout.py <layout.json> <out.png> [--acui <repository folder>]

The layout file lists everything the client draws for one window, bottom
first (see layouts/README.md). This script draws those elements in order with
the pieces in assets/ and the fonts in fonts/. Game art (item icons, the
character model, maps and so on) is not in the repository: it is drawn as a
grey box at its place.

It is meant as a worked example for a reader who wants to port the drawing to
another language or engine. It uses only Python 3 and Pillow.
"""

import argparse
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

GAME_ART_GREY = (96, 96, 96, 255)


# --- Colors ---------------------------------------------------------------

def color(hex_text):
    """'#RRGGBB' or '#RRGGBBAA' to an (r, g, b, a) tuple."""
    h = hex_text.lstrip('#')
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    a = int(h[6:8], 16) if len(h) >= 8 else 255
    return (r, g, b, a)


def tinted(picture, tint):
    """The picture multiplied by a color, channel by channel (alpha too)."""
    if tint is None:
        return picture
    r, g, b, a = color(tint)
    if (r, g, b, a) == (255, 255, 255, 255):
        return picture
    channels = picture.split()
    out = [channels[0].point(lambda v: v * r // 255),
           channels[1].point(lambda v: v * g // 255),
           channels[2].point(lambda v: v * b // 255),
           channels[3].point(lambda v: v * a // 255)]
    return Image.merge('RGBA', out)


# --- Pieces ---------------------------------------------------------------

class Pieces:
    """The repository's pieces: every set's manifests (assets, unused, game)."""

    def __init__(self, root):
        self.root = root
        self.cache = {}
        self.manifests = {}

    def _manifest(self, group, set_):
        key = (group, set_)
        if key not in self.manifests:
            folder = os.path.join(self.root, 'assets', *([group] if group else []), str(set_))
            path = os.path.join(folder, 'manifest.json')
            if os.path.exists(path):
                with open(path, encoding='utf-8') as f:
                    self.manifests[key] = (folder, json.load(f)['pieces'])
            else:
                self.manifests[key] = (folder, {})
        return self.manifests[key]

    def find(self, name, set_):
        """The piece's manifest entry and its picture, from the set it was drawn from."""
        key = (name, set_)
        if key in self.cache:
            return self.cache[key]
        for group in ('', 'unused', 'game'):
            folder, pieces = self._manifest(group, set_)
            if name in pieces:
                entry = pieces[name]
                picture = Image.open(os.path.join(folder, entry['file'])).convert('RGBA')
                self.cache[key] = (entry, picture)
                return self.cache[key]
        raise KeyError('piece %s is in no manifest of set %s' % (name, set_))


def part_of(picture, part):
    """Pictures the client makes from a piece's picture.

    A tab is split so Main Window Opacity can fade its face while its frame
    stays solid. A pixel belongs to the frame when it is warm: red above blue
    by more than 4 (the gold frame and its blends with the face).
    - frame: the frame's pixels as they are, everything else clear;
    - face: the face's pixels, everything else black and opaque;
    - face_mask: black with the face pixels' own alpha, clear on the frame.
    """
    if part in (None, '', 'sign_whole'):
        return picture
    out = Image.new('RGBA', picture.size, (0, 0, 0, 0))
    src = picture.load()
    dst = out.load()
    for y in range(picture.size[1]):
        for x in range(picture.size[0]):
            r, g, b, a = src[x, y]
            frame = a > 0 and r > b + 4
            if part == 'frame':
                dst[x, y] = (r, g, b, a) if frame else (0, 0, 0, 0)
            elif part == 'face':
                dst[x, y] = (0, 0, 0, 255) if frame or a == 0 else (r, g, b, a)
            elif part == 'face_mask':
                dst[x, y] = (0, 0, 0, 0) if frame else (0, 0, 0, a)
    return out


def nine_slice(picture, size, margins, border_only=False):
    """Stretch a picture to size, keeping its four corners (margins: left, top, right, bottom, in its own pixels)."""
    w, h = size
    pw, ph = picture.size
    l, t, r, b = [int(round(m)) for m in margins]
    out = Image.new('RGBA', (max(1, w), max(1, h)), (0, 0, 0, 0))
    # Source and target edges, per axis.
    xs_src, xs_dst = [0, l, pw - r, pw], [0, l, w - r, w]
    ys_src, ys_dst = [0, t, ph - b, ph], [0, t, h - b, h]
    for j in range(3):
        for i in range(3):
            if border_only and i == 1 and j == 1:
                continue
            sx0, sx1, sy0, sy1 = xs_src[i], xs_src[i + 1], ys_src[j], ys_src[j + 1]
            dx0, dx1, dy0, dy1 = xs_dst[i], xs_dst[i + 1], ys_dst[j], ys_dst[j + 1]
            if sx1 <= sx0 or sy1 <= sy0 or dx1 <= dx0 or dy1 <= dy0:
                continue
            cell = picture.crop((sx0, sy0, sx1, sy1)).resize((dx1 - dx0, dy1 - dy0), Image.BILINEAR)
            out.alpha_composite(cell, (dx0, dy0))
    return out


def tiled(picture, size):
    """The picture repeated from the top left over size."""
    w, h = size
    out = Image.new('RGBA', (max(1, w), max(1, h)), (0, 0, 0, 0))
    for y in range(0, h, picture.size[1]):
        for x in range(0, w, picture.size[0]):
            out.alpha_composite(picture, (x, y))
    return out


# --- The canvas -----------------------------------------------------------

class Canvas:
    """The picture being drawn. Element positions are from the window's top
    left; the picture may start above and left of it (the shadow), so every
    position is moved by the picture's origin."""

    def __init__(self, layout):
        px, py, pw, ph = layout['picture']
        self.origin = (-px, -py)
        self.image = Image.new('RGBA', (int(pw), int(ph)), (0, 0, 0, 0))

    def box(self, rect):
        """A layout rectangle [x, y, w, h] as whole pixels of the picture."""
        x, y, w, h = rect
        x0 = int(math.floor(x + self.origin[0] + 0.5))
        y0 = int(math.floor(y + self.origin[1] + 0.5))
        x1 = int(math.floor(x + w + self.origin[0] + 0.5))
        y1 = int(math.floor(y + h + self.origin[1] + 0.5))
        return x0, y0, x1, y1

    def paste(self, picture, rect, clip=None):
        """Composite a picture over the canvas at rect, cut to clip if given."""
        x0, y0, x1, y1 = self.box(rect)
        if picture.size != (x1 - x0, y1 - y0) and x1 > x0 and y1 > y0:
            picture = picture.resize((x1 - x0, y1 - y0), Image.BILINEAR)
        layer = Image.new('RGBA', self.image.size, (0, 0, 0, 0))
        layer.paste(picture, (x0, y0))
        if clip is not None:
            cx0, cy0, cx1, cy1 = self.box(clip)
            mask = Image.new('L', self.image.size, 0)
            ImageDraw.Draw(mask).rectangle((cx0, cy0, cx1 - 1, cy1 - 1), fill=255)
            cut = Image.new('RGBA', self.image.size, (0, 0, 0, 0))
            cut.paste(layer, (0, 0), mask)
            layer = cut
        self.image.alpha_composite(layer)


# --- Elements -------------------------------------------------------------

def draw_piece(canvas, pieces, e):
    entry, picture = pieces.find(e['piece'], e.get('set', 100))
    picture = part_of(picture, e.get('part'))
    if 'source' in e:
        # Only this part of the picture is drawn (its pixels: x, y, w, h), in the element's own box.
        sx, sy, sw, sh = e['source']
        picture = picture.crop((int(round(sx)), int(round(sy)), int(round(sx + sw)), int(round(sy + sh))))
    x0, y0, x1, y1 = canvas.box(e['rect'])
    size = (x1 - x0, y1 - y0)
    if size[0] <= 0 or size[1] <= 0:
        return
    if e['draw'] == 'nine-slice':
        drawn = nine_slice(picture, size, e.get('margins', entry.get('margins', [0, 0, 0, 0])), e.get('border_only', False))
    elif e['draw'] == 'tile':
        drawn = tiled(picture, size)
    else:
        drawn = picture.resize(size, Image.BILINEAR) if picture.size != size else picture
    drawn = tinted(drawn, e.get('tint'))
    if e.get('rotate'):
        paste_turned(canvas, drawn, e['rect'], e['rotate'], e.get('clip'))
        return
    canvas.paste(drawn, e['rect'], e.get('clip'))


def paste_turned(canvas, picture, rect, degrees, clip=None):
    """A picture drawn in its own box (rect, before the turn), turned by degrees (clockwise on screen) about the box's center."""
    turned = picture.rotate(-degrees, expand=True, resample=Image.NEAREST)
    x, y, w, h = rect
    cx, cy = x + w / 2.0, y + h / 2.0
    canvas.paste(turned, [cx - turned.size[0] / 2.0, cy - turned.size[1] / 2.0, turned.size[0], turned.size[1]], clip)


def draw_fill(canvas, e):
    """A plain rectangle; with radius, its corners rounded (top left, top right, bottom right, bottom left); with outline, a line inside its edge."""
    x0, y0, x1, y1 = canvas.box(e['rect'])
    if x1 <= x0 or y1 <= y0:
        return
    if 'radius' not in e and 'outline' not in e:
        block = Image.new('RGBA', (x1 - x0, y1 - y0), color(e['color']))
    else:
        # Drawn 4 times larger and scaled down, for smooth corners.
        k = 4
        w, h = (x1 - x0) * k, (y1 - y0) * k
        big = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        radius = int(round(max(e.get('radius', [0])) * k))
        outline = e.get('outline')
        draw = ImageDraw.Draw(big)
        draw.rounded_rectangle((0, 0, w - 1, h - 1), radius=radius, fill=color(e['color']),
                               outline=color(outline['color']) if outline else None,
                               width=int(round(outline['width'] * k)) if outline else 0)
        block = big.resize((x1 - x0, y1 - y0), Image.LANCZOS)
    canvas.paste(block, e['rect'], e.get('clip'))


def draw_slot_line(canvas, e):
    """A slot's line: the pixels whose center is inside the box with rounded corners (radius) and outside the box inset by width
    (its corners rounded by radius less width), in the line's color."""
    x0, y0, x1, y1 = canvas.box(e['rect'])
    size, width, radius = x1 - x0, int(e['width']), int(e['radius'])
    if size <= 0:
        return

    def inside(px, py, lo, hi, r):
        if px < lo or py < lo or px > hi or py > hi:
            return False
        cx = min(max(px, lo + r), hi - r)
        cy = min(max(py, lo + r), hi - r)
        return (px - cx) ** 2 + (py - cy) ** 2 <= r * r

    picture = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    ink = color(e['colors'][0]) if e.get('colors') else (255, 255, 255, 255)
    for y in range(size):
        for x in range(size):
            px, py = x + 0.5, y + 0.5
            if inside(px, py, 0, size, radius) and not inside(px, py, width, size - width, max(0, radius - width)):
                picture.putpixel((x, y), ink)
    canvas.paste(picture, e['rect'], e.get('clip'))


def draw_line(canvas, e):
    """A line through its points, width pixels wide, with smooth edges (drawn 4 times larger and scaled down)."""
    k = 4
    w, h = canvas.image.size
    layer = Image.new('RGBA', (w * k, h * k), (0, 0, 0, 0))
    points = [((p[0] + canvas.origin[0]) * k, (p[1] + canvas.origin[1]) * k) for p in e['points']]
    ImageDraw.Draw(layer).line(points, fill=color(e['color']), width=max(1, int(round(e['width'] * k))), joint='curve')
    canvas.image.alpha_composite(layer.resize((w, h), Image.LANCZOS))


def draw_gradient(canvas, e):
    """A gradient down the box ('vertical gradient') or across it, between its stops (position in pixels from the box's start, color)."""
    x0, y0, x1, y1 = canvas.box(e['rect'])
    w, h = x1 - x0, y1 - y0
    if w <= 0 or h <= 0:
        return
    stops = [(s[0], color(s[1])) for s in e['stops']]
    down = e['what'] == 'vertical gradient'
    length = h if down else w
    strip = Image.new('RGBA', (1, length) if down else (length, 1))
    for i in range(length):
        at = i + 0.5
        c = stops[-1][1]
        for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
            if p0 <= at <= p1:
                f = 0 if p1 == p0 else (at - p0) / (p1 - p0)
                c = tuple(int(round(a + (b - a) * f)) for a, b in zip(c0, c1))
                break
        else:
            if stops and at < stops[0][0]:
                c = stops[0][1]
        strip.putpixel((0, i) if down else (i, 0), c)
    canvas.paste(strip.resize((w, h)), e['rect'], e.get('clip'))


class Fonts:
    """The repository's Quattrocento at any pixel size (the chat font, the
    game's own, is drawn with Quattrocento Regular as a stand-in)."""

    def __init__(self, root):
        self.root = root
        self.cache = {}

    def get(self, name, size):
        file = 'Quattrocento-Bold.ttf' if name == 'Quattrocento-Bold' else 'Quattrocento-Regular.ttf'
        key = (file, size)
        if key not in self.cache:
            self.cache[key] = ImageFont.truetype(os.path.join(self.root, 'fonts', file), size)
        return self.cache[key]


def text_size(fonts, e):
    """The font size in pixels. A size taken from the line's height (size_from: the game's own chat font, drawn here with a stand-in) is
    brought down until the stand-in's line is as high as the client's and its text no wider than the client's glyphs (ink)."""
    size = max(1, int(round(e['size'])))
    if e.get('size_from') != 'line height':
        return size
    name = e.get('font', 'Quattrocento-Regular')
    width = e['ink'][2] if e.get('ink') else None
    while size > 1:
        font = fonts.get(name, size)
        if sum(font.getmetrics()) <= e['size'] + 0.5 and (width is None or font.getlength(e['text']) <= width + 0.5):
            break
        size -= 1
    return size


def ink(size, at, text, font, fill):
    """A picture with a text's glyphs in one color; the color's own alpha (a text that is not available) scales their cover."""
    cover = Image.new('L', size, 0)
    ImageDraw.Draw(cover).text(at, text, font=font, fill=255, anchor='ls')
    r, g, b, a = color(fill)
    out = Image.new('RGBA', size, (r, g, b, 0))
    out.putalpha(cover.point(lambda v: v * a // 255))
    return out


def draw_text(canvas, fonts, e):
    """A line of text in its box: placed by its alignment, centered on the box's height, cut with an ellipsis when marked and too long,
    and cut to its clip (a list's cell). A wrapped text is one element per line."""
    font = fonts.get(e.get('font', 'Quattrocento-Regular'), text_size(fonts, e))
    text = e['text']
    x0, y0, x1, y1 = canvas.box(e['rect'])
    width = x1 - x0
    if e.get('ellipsis') and font.getlength(text) > width + 0.5:
        while text and font.getlength(text + '…') > width:
            text = text[:-1]
        text = text + '…'
    ascent, descent = font.getmetrics()
    baseline = y0 + ((y1 - y0) - (ascent + descent)) / 2.0 + ascent
    length = font.getlength(text)
    align = e.get('align', 'left')
    x = x0 if align == 'left' else (x1 - length if align == 'right' else x0 + (width - length) / 2.0)
    # The shadow first, then the text, each over what is there.
    runs = [(0, 0, e['color'])]
    if e.get('shadow'):
        dx, dy = e['shadow']['offset']
        runs.insert(0, (dx, dy, e['shadow']['color']))
    if e.get('rotate'):
        # Drawn in its own box, then turned about the box's center.
        size = (max(1, x1 - x0), max(1, y1 - y0))
        box = Image.new('RGBA', size, (0, 0, 0, 0))
        for dx, dy, fill in runs:
            box.alpha_composite(ink(size, (x - x0 + dx, baseline - y0 + dy), text, font, fill))
        paste_turned(canvas, box, e['rect'], e['rotate'], e.get('clip'))
        return
    whole = [-canvas.origin[0], -canvas.origin[1], canvas.image.size[0], canvas.image.size[1]]
    for dx, dy, fill in runs:
        canvas.paste(ink(canvas.image.size, (x + dx, baseline + dy), text, font, fill), whole, e.get('clip'))


def draw_game_art(canvas, e, art=None):
    """Game art: a grey box, or (art given) the same place copied from another picture of the window."""
    x0, y0, x1, y1 = canvas.box(e['rect'])
    if x1 <= x0 or y1 <= y0:
        return
    if art is not None:
        canvas.paste(art.crop((x0, y0, x1, y1)), e['rect'], e.get('clip'))
    else:
        canvas.paste(Image.new('RGBA', (x1 - x0, y1 - y0), GAME_ART_GREY), e['rect'], e.get('clip'))


def draw(layout, root, art=None):
    """Every element of a layout file, bottom first. art: a picture of the window to copy game art and drawn shapes from (None: grey boxes)."""
    pieces, fonts = Pieces(root), Fonts(root)
    canvas = Canvas(layout)
    for e in layout['elements']:
        kind = e['kind']
        if kind == 'piece':
            draw_piece(canvas, pieces, e)
        elif kind == 'fill':
            draw_fill(canvas, e)
        elif kind == 'line':
            draw_line(canvas, e)
        elif kind == 'text':
            if e.get('font') == 'chat' and art is not None:
                draw_game_art(canvas, e, art)
            else:
                draw_text(canvas, fonts, e)
        elif kind == 'drawn' and e['what'].endswith('gradient'):
            draw_gradient(canvas, e)
        elif kind == 'drawn' and e['what'] == 'slot line':
            draw_slot_line(canvas, e)
        elif kind in ('game_art', 'drawn'):
            draw_game_art(canvas, e, art)
    return canvas.image


def main():
    parser = argparse.ArgumentParser(description='Draw an AC++ window from its layout file.')
    parser.add_argument('layout')
    parser.add_argument('out')
    parser.add_argument('--acui', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'),
                        help='the repository folder (default: the one this script is in)')
    args = parser.parse_args()
    with open(args.layout, encoding='utf-8') as f:
        layout = json.load(f)
    draw(layout, args.acui).save(args.out)
    return 0


if __name__ == '__main__':
    sys.exit(main())
