"""A tiny pixel-art kit: draw with hard edges, then pack layers into one animated SVG.

GitHub shows README images without scripts, so everything that moves is a CSS animation
inside the SVG. Each picture is a stack of small PNG layers scaled up without blurring.
"""
import base64, io, math, pathlib
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).parent
BAYER = (np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) + .5) / 16
_fonts = {}
SIZES = {"tiny": 8}


def font(name, size=None):
    key = (name, size or SIZES[name])
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(str(HERE / "fonts" / f"{name}.ttf"), key[1])
    return _fonts[key]


# The classic 5x7 display font: five columns per letter, lowest bit at the top.
_F5 = """20 0000000000|21 00005F0000|25 2313086462|28 001C224100|29 0041221C00|2B 08083E0808|2C 0080703000|2D 0808080808|2E 0000606000|2F 2010080402
30 3E5149453E|31 00427F4000|32 7249494946|33 2141494D33|34 1814127F10|35 2745454539|36 3C4A494931|37 4121110907|38 3649494936|39 464949291E
3A 0000140000|3F 0201590906|40 3E415D594E|41 7C1211127C|42 7F49494936|43 3E41414122|44 7F4141413E|45 7F49494941|46 7F09090901|47 3E41415173
48 7F0808087F|49 00417F4100|4A 2040413F01|4B 7F08142241|4C 7F40404040|4D 7F021C027F|4E 7F0408107F|4F 3E4141413E|50 7F09090906|51 3E4151215E
52 7F09192946|53 2649494932|54 03017F0103|55 3F4040403F|56 1F2040201F|57 3F4038403F|58 6314081463|59 0304780403|5A 6159494D43|5B 007F414100
5D 0041417F00|5F 4040404040|61 2054547840|62 7F28444438|63 3844444428|64 384444287F|65 3854545418|66 00087E0902|67 18A4A49C78|68 7F08040478
69 00447D4000|6A 2040403D00|6B 7F10284400|6C 00417F4000|6D 7C04780478|6E 7C08040478|6F 3844444438|70 FC18242418|71 18242418FC|72 7C08040408
73 4854545424|74 04043F4424|75 3C4040207C|76 1C2040201C|77 3C4030403C|78 4428102844|79 4C9090907C|7A 4464544C44|7E 08082A1C08|60 1020100804"""
F5 = {chr(int(e[:2], 16)): [int(e[i:i + 2], 16) for i in range(3, 13, 2)] for ln in _F5.split("\n") for e in ln.split("|")}
# in this font ~ is an arrow and ` is a tick


def glyph(ch):
    g = F5[ch]
    if ch == " ":
        return [0, 0, 0]
    while g and not g[0]: g = g[1:]
    while g and not g[-1]: g = g[:-1]
    return g


def w5(txt, bold=False):
    return sum(len(glyph(c)) + 1 + bold for c in txt) - 1


def rgb(c, a=255):
    if isinstance(c, tuple):
        return c if len(c) == 4 else c + (a,)
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) + (int(c[6:8], 16) if len(c) == 8 else a,)


def mix(a, b, t):
    a, b = rgb(a), rgb(b)
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3)) + (255,)


class Pix:
    def __init__(s, w, h, bg=None):
        s.w, s.h = w, h
        s.im = Image.new("RGBA", (w, h), rgb(bg) if bg else (0, 0, 0, 0))
        s._d()

    def _d(s):
        s.d = ImageDraw.Draw(s.im)
        s.d.fontmode = "1"

    def copy(s):
        n = Pix(s.w, s.h); n.im = s.im.copy(); n._d(); return n

    def r(s, x, y, w, h, c):
        if w > 0 and h > 0:
            s.d.rectangle((x, y, x + w - 1, y + h - 1), fill=rgb(c))

    def box(s, x, y, w, h, c, o):
        s.r(x, y, w, h, o); s.r(x + 1, y + 1, w - 2, h - 2, c)

    def p(s, x, y, c):
        if 0 <= x < s.w and 0 <= y < s.h:
            s.im.putpixel((int(x), int(y)), rgb(c))

    def l(s, x0, y0, x1, y1, c, w=1):
        s.d.line((x0, y0, x1, y1), fill=rgb(c), width=w)

    def o(s, cx, cy, rx, ry, c):
        s.d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=rgb(c))

    def ring(s, cx, cy, rx, ry, c, w=1):
        s.d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=rgb(c), width=w)

    def poly(s, pts, c):
        s.d.polygon([tuple(p) for p in pts], fill=rgb(c))

    def g(s, x, y, w, h, cols, across=False, mask=None):
        """Dithered gradient through a list of colours, optionally only where mask is set."""
        cols = [rgb(c) for c in cols]
        yy, xx = np.mgrid[y:y + h, x:x + w]
        v = ((xx - x) / max(w - 1, 1) if across else (yy - y) / max(h - 1, 1)) * (len(cols) - 1)
        i = np.minimum(v.astype(int), len(cols) - 2) if len(cols) > 1 else np.zeros_like(xx)
        up = (v - i) > BAYER[yy % 4, xx % 4]
        a = np.array(cols, np.uint8)[np.minimum(i + up, len(cols) - 1)]
        tile = Image.fromarray(a, "RGBA")
        if mask is not None:
            s.im.paste(tile, (x, y), mask.crop((x, y, x + w, y + h)))
        else:
            s.im.paste(tile, (x, y))
        s._d()

    def speckle(s, x, y, w, h, c, amount, seed=1):
        rng = np.random.default_rng(seed)
        for xx, yy in zip(rng.integers(x, x + w, int(w * h * amount)), rng.integers(y, y + h, int(w * h * amount))):
            s.p(xx, yy, c)

    def t(s, x, y, txt, c, f="tiny", anchor="l", size=None):
        ft = font(f, size)
        if anchor != "l":
            w = s.d.textlength(txt, font=ft)
            x = x - w if anchor == "r" else x - w / 2
        s.d.text((round(x), y), txt, font=ft, fill=rgb(c))

    def t5(s, x, y, txt, c, bold=False, anchor="l"):
        w = w5(txt, bold); x = round(x - (w if anchor == "r" else w / 2 if anchor == "c" else 0))
        for ch in txt:
            g = glyph(ch)
            for i, col in enumerate(g):
                for b in range(8):
                    if col >> b & 1:
                        s.p(x + i, y + b, c)
                        if bold: s.p(x + i + 1, y + b, c)
            x += len(g) + 1 + bold

    def spr(s, x, y, rows, pal, flip=False):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row[::-1] if flip else row):
                if ch in pal:
                    s.p(x + i, y + j, pal[ch])

    def put(s, other, x=0, y=0):
        s.im.alpha_composite(other.im, (x, y)) if x >= 0 and y >= 0 else s.im.paste(other.im, (x, y), other.im)
        s._d()

    def flip(s):
        n = Pix(s.w, s.h); n.im = s.im.transpose(Image.FLIP_LEFT_RIGHT); n._d(); return n


def _shift(m, dx, dy):
    out = Image.new("L", m.size)
    out.paste(m, (dx, dy))
    return out


def lettering(txt, size, fill, side, ink, depth=3, pad=6):
    """Painted-sign letters: dithered fill, a solid side and a dark outline."""
    f = font("sign", size)
    probe = ImageDraw.Draw(Image.new("1", (1, 1)))
    x0, y0, x1, y1 = probe.textbbox((0, 0), txt, font=f)
    w, h = int(x1 - x0 + 2 * pad), int(y1 - y0 + 2 * pad)
    m = Image.new("1", (w, h))
    ImageDraw.Draw(m).text((pad - x0 - 1, pad - y0 - 1), txt, font=f, fill=1)
    m = m.convert("L")
    out = m
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            out = ImageChops.lighter(out, _shift(m, dx, dy))
    shadow, body = out, m
    for k in range(1, depth + 1):
        shadow = ImageChops.lighter(shadow, _shift(out, k, k))
        body = ImageChops.lighter(body, _shift(m, k, k))
    p = Pix(w, h)
    p.im.paste(rgb(ink), (0, 0), shadow)
    p.im.paste(rgb(side), (0, 0), body)
    b = m.getbbox()
    p.g(b[0], b[1], b[2] - b[0], b[3] - b[1], fill, mask=m)
    p.mask = m
    return p


def data_uri(im):
    a = np.array(im.convert("RGBA"))
    a[a[..., 3] == 0] = 0
    flat = a.reshape(-1, 4)
    keys = flat.astype(np.uint32) @ np.array([1 << 24, 1 << 16, 1 << 8, 1], np.uint32)
    uniq, idx = np.unique(keys, return_inverse=True)
    b = io.BytesIO()
    if len(uniq) <= 256:
        pal = np.stack([(uniq >> 24) & 255, (uniq >> 16) & 255, (uniq >> 8) & 255, uniq & 255], 1).astype(np.uint8)
        q = Image.fromarray(idx.reshape(a.shape[:2]).astype(np.uint8), "P")
        q.putpalette(pal[:, :3].tobytes())
        q.save(b, "PNG", transparency=pal[:, 3].tobytes(), compress_level=9)
    else:
        Image.fromarray(a, "RGBA").save(b, "PNG", compress_level=9)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


class Scene:
    """Collects layers. With still=True it freezes everything at time `at` and writes no animation."""

    def __init__(s, w, h, still=False, at=0):
        s.w, s.h, s.still, s.at = w, h, still, at
        s.body, s.css, s.n = [], [], 0

    def add(s, *frags):
        s.body += frags

    def img(s, p, x=0, y=0):
        """One still layer, cropped to the pixels it uses."""
        b = p.im.getbbox()
        if not b:
            return ""
        c = p.im.crop(b)
        return f'<image x="{x + b[0]}" y="{y + b[1]}" width="{c.width}" height="{c.height}" href="{data_uri(c)}"/>'

    def _cls(s, css, dur, delay):
        s.n += 1
        name = f"a{s.n}"
        s.css.append(f"@keyframes {name}{{{css}}}.{name}{{animation:{name} {dur:g}s {delay:g}s infinite step-end}}")
        return name

    def strip(s, frames, x, y, dur, starts=None, order=None, delay=0):
        """Flip-book. `order` lists frame numbers, `starts` the second each one appears."""
        order = order or list(range(len(frames)))
        starts = starts or [i * dur / len(order) for i in range(len(order))]
        if s.still:
            t = (s.at - delay) % dur
            k = max((i for i, v in enumerate(starts) if v <= t + 1e-6), default=len(order) - 1)
            return s.img(frames[order[k]], x, y)
        # crop to the shared bounding box and drop repeats
        boxes = [f.im.getbbox() for f in frames if f.im.getbbox()]
        b = (min(q[0] for q in boxes), min(q[1] for q in boxes), max(q[2] for q in boxes), max(q[3] for q in boxes))
        w, h = b[2] - b[0], b[3] - b[1]
        seen, slot, cells = {}, [], []
        for f in frames:
            c = f.im.crop(b); key = c.tobytes()
            if key not in seen:
                seen[key] = len(cells); cells.append(c)
            slot.append(seen[key])
        # stack in the direction that keeps the sheet closest to square
        sheet = Image.new("RGBA", (w, (h + 1) * len(cells)))
        for i, c in enumerate(cells):
            sheet.paste(c, (0, i * (h + 1)))
        kf, last = "", None
        for st, k in zip(starts, order):
            if slot[k] != last:
                kf += f"{100 * st / dur:.4g}%{{transform:translateY({-slot[k] * (h + 1)}px)}}"
                last = slot[k]
        name = s._cls(kf, dur, delay)
        return (f'<svg x="{x + b[0]}" y="{y + b[1]}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
                f'<image class="{name}" width="{w}" height="{sheet.height}" href="{data_uri(sheet)}"/></svg>')

    def move(s, frag, dur, keys, delay=0):
        """keys: (second, x, y[, how]) where how is 'hold', 'lin' or a number of jumps (default: one per pixel)."""
        keys = [k if len(k) == 4 else k + (None,) for k in keys]
        if s.still:
            t = (s.at - delay) % dur
            x, y = keys[-1][1:3]
            for a, b in zip(keys, keys[1:]):
                if a[0] <= t < b[0]:
                    u = 0 if a[3] == "hold" else (t - a[0]) / (b[0] - a[0])
                    x, y = round(a[1] + (b[1] - a[1]) * u), round(a[2] + (b[2] - a[2]) * u)
            return f'<g transform="translate({x} {y})">{frag}</g>'
        css = ""
        for i, (t, x, y, how) in enumerate(keys):
            nxt = keys[min(i + 1, len(keys) - 1)]
            jumps = max(abs(nxt[1] - x), abs(nxt[2] - y), 1)
            ease = "" if how == "hold" else "linear" if how == "lin" else f"steps({int(how or jumps)})"
            css += f"{100 * t / dur:.4g}%{{transform:translate({x}px,{y}px)" + (f";animation-timing-function:{ease}" if ease else "") + "}"
        return f'<g class="{s._cls(css, dur, delay)}">{frag}</g>'

    def fade(s, frag, dur, keys, delay=0, smooth=False):
        """keys: (second, opacity). Jumps unless smooth."""
        if s.still:
            t = (s.at - delay) % dur
            o = keys[-1][1]
            for a, b in zip(keys, keys[1:]):
                if a[0] <= t < b[0]:
                    o = a[1] + (b[1] - a[1]) * ((t - a[0]) / (b[0] - a[0]) if smooth else 0)
            return f'<g opacity="{o:.3g}">{frag}</g>' if o > 0 else ""
        css = "".join(f"{100 * t / dur:.4g}%{{opacity:{o:g}" + (";animation-timing-function:linear" if smooth else "") + "}" for t, o in keys)
        return f'<g class="{s._cls(css, dur, delay)}">{frag}</g>'

    def svg(s, alt, crop=None):
        x, y, w, h = crop or (0, 0, s.w, s.h)
        esc = alt.replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w * 2}" height="{h * 2}" role="img" aria-label="{esc}">'
                f'<title>{esc}</title><style>image{{image-rendering:pixelated}}{"".join(s.css)}</style>{"".join(s.body)}</svg>')
