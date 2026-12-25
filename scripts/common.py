"""Palette and the little characters that live in the building."""
from px import *

INK = "#1c1a2e"
WHITE, CREAM, SAND = "#fff6dc", "#fbe9c0", "#e6c78e"
RED, RED2 = "#d8452f", "#a32f28"
ORANGE, YEL, YEL2 = "#ee7a35", "#f9c640", "#cf8f1f"
TEAL, TEAL2, TEAL3 = "#2f8f8b", "#24736f", "#185552"
MINT, MINT2, MINT3 = "#d5ecd2", "#aed3b8", "#7fae98"
BLUE, BLUE2 = "#57b0dd", "#2f6fa6"
GREEN, GREEN2 = "#79cf57", "#3a8a43"
PINK, PINK2 = "#ef9f97", "#c9706f"
WOOD, WOOD2, WOOD3, WOOD4 = "#b4743f", "#8c5430", "#673c27", "#472a20"
ST1, ST2, ST3, ST4 = "#d3dde0", "#9aacb3", "#687b84", "#43525c"
SLAB, SLAB2, SLAB3 = "#a79a98", "#83767b", "#5b5059"
W = 416
UP, SEND = 22, 320      # the two glass tubes that run through every floor


def robot(p, x, y, col, left=(-2, 4), right=(2, 4), blink=False, look=0, step=0, hat=None, mood=None):
    """12 wide, 17 tall; x,y is the top left. Arms are hand offsets from the shoulders."""
    dark = mix(col, INK, .4)
    for sx, (dx, dy), back in ((x + 1, left, True), (x + 10, right, False)):
        p.l(sx, y + 9, sx + dx, y + 9 + dy, INK, 3)
        p.l(sx, y + 9, sx + dx, y + 9 + dy, ST2 if not back else ST3)
        p.r(sx + dx - 1, y + 8 + dy, 3, 3, INK); p.p(sx + dx, y + 9 + dy, ST1)
    lift = (1 if step == 1 else 0, 1 if step == 2 else 0)
    for k, lx in enumerate((x + 2, x + 7)):
        p.r(lx, y + 13, 3, 4 - lift[k], INK); p.p(lx + 1, y + 13, ST3); p.p(lx + 1, y + 14, ST3)
    p.r(x + 1, y + 7, 10, 7, INK); p.r(x + 2, y + 8, 8, 5, col); p.r(x + 2, y + 11, 8, 2, dark)
    p.r(x + 2, y + 8, 8, 1, mix(col, WHITE, .45)); p.p(x + 7, y + 10, YEL)
    p.r(x + 1, y, 10, 8, INK); p.r(x + 2, y + 1, 8, 6, ST1); p.r(x + 2, y + 5, 8, 2, ST2); p.r(x + 2, y + 1, 8, 1, WHITE)
    p.r(x + 3, y + 2, 6, 3, INK)
    e = {"sad": RED, "ok": GREEN}.get(mood, "#8ff0ff")
    for ex in (x + 4 + look, x + 7 + look):
        if blink: p.p(ex, y + 4, e)
        else: p.r(ex, y + 2 + (1 if mood == "sad" else 0), 1, 2, e)
    if hat == "cap":
        p.r(x + 1, y - 2, 10, 3, INK); p.r(x + 2, y - 2, 8, 2, BLUE2); p.r(x + 2, y, 10, 1, INK); p.p(x + 6, y - 1, YEL)
    elif hat == "bun":
        p.r(x + 4, y - 3, 4, 3, INK); p.r(x + 5, y - 2, 2, 1, ORANGE)
    elif hat == "phones":
        p.r(x + 1, y - 1, 10, 1, INK); p.r(x, y + 2, 2, 4, RED); p.r(x + 10, y + 2, 2, 4, RED)
        p.l(x + 1, y + 5, x + 3, y + 7, INK)
    else:
        p.r(x + 6, y - 3, 1, 3, INK); p.r(x + 5, y - 4, 3, 2, RED)


CAT = {"k": INK, "o": "#e58b3a", "O": "#c0652a", "w": WHITE, "g": "#8fe05c"}
CAT_BODY = ["........k..k..", "........kkkk..", ".......kokkok.", ".......kgookgk"[:14], ".......koowok.", "......kkoowk..",
            ".....kookkk...", "....kooOowk...", "....kOooowk...", "....kooOowk...", "....kkkkkkk..."]


def cat(p, x, y, tail=0, puff=False, blink=False):
    pal = dict(CAT, g=INK) if blink else CAT
    if puff:
        rows = ["........k..k..", ".......kkkkkk.", "..k.k.kkoooookk"[:14], ".kokok.kgookg.", "kooooOkkoowok.", ".kOoooooooook.",
                "kooOooOooowk..", ".kooooooooowk.", ".kokkok.kokok.", ".kwk.kwk.kwkwk"[:14], "..............", ]
        p.spr(x, y, rows, pal); return
    p.spr(x, y, CAT_BODY, pal)
    for i, (dx, dy) in enumerate({0: [(3, 9), (2, 9), (1, 8), (0, 7), (0, 6), (1, 5)], 1: [(3, 9), (2, 9), (1, 9), (0, 8), (-1, 7), (-1, 6)],
                                  2: [(3, 9), (2, 8), (2, 7), (1, 6), (1, 5), (2, 4)]}[tail]):
        p.p(x + dx, y + dy, "#e58b3a" if i % 2 else "#c0652a")


def tube(p, x, y0, y1, w=13):
    """Glass tube, centred on x."""
    a = x - w // 2
    p.r(a, y0, w, y1 - y0, INK); p.r(a + 1, y0, w - 2, y1 - y0, "#5f97a8")
    p.r(a + 2, y0, 2, y1 - y0, "#a9dbe0"); p.r(a + 4, y0, 1, y1 - y0, "#7fb8c4"); p.r(a + w - 3, y0, 1, y1 - y0, "#477a8d")


def ringed(p, x, ys, w=13):
    a = x - w // 2
    for y in ys:
        p.r(a - 1, y, w + 2, 4, INK); p.r(a, y + 1, w, 2, YEL2); p.r(a, y + 1, w, 1, YEL)


def capsule(col=RED, h=12):
    p = Pix(9, h)
    p.r(1, 0, 7, h, INK); p.r(0, 1, 9, h - 2, INK); p.r(1, 1, 7, h - 2, CREAM); p.r(1, 1, 7, 2, col); p.r(1, h - 3, 7, 2, col)
    p.r(2, 4, 1, h - 8, WHITE); p.r(6, 4, 1, h - 8, SAND)
    return p


def slab(p, y, h, w=W, holes=()):
    """The cut edge of a concrete floor."""
    p.r(0, y, w, h, INK); p.r(0, y + 1, w, h - 2, SLAB2); p.r(0, y + 1, w, 2, SLAB)
    p.speckle(0, y + 3, w, h - 4, SLAB3, .10, seed=y); p.speckle(0, y + 3, w, h - 4, SLAB, .06, seed=y + 9)
    for x in range(8, w, 23):
        p.r(x, y + h - 4, 3, 2, SLAB3); p.p(x, y + h - 4, "#c07a50")
    for x in holes:
        tube(p, x, y, y + h)


def sign(txt, col, num, size=22, dark=None):
    """Enamel floor plate: number in a disc, then the project name."""
    t = lettering(txt, size, [WHITE, "#ffe9b0", YEL], mix(col, INK, .65), INK, depth=2, pad=4)
    n = lettering(num, size, [WHITE, WHITE], RED2, INK, depth=1, pad=3)
    h = max(t.h, n.h) + 3; w = 2 * (h // 2 - 2) + 13 + t.w
    p = Pix(w, h)
    p.r(1, 0, w - 2, h, INK); p.r(0, 1, w, h - 2, INK); p.r(1, 1, w - 2, h - 2, mix(col, WHITE, .5)); p.r(2, 2, w - 4, h - 4, col)
    p.r(2, h - 4, w - 4, 2, dark or mix(col, INK, .3))
    for x, y in ((3, 3), (w - 4, 3), (3, h - 5), (w - 4, h - 5)):
        p.p(x, y, WHITE)
    r = h // 2 - 2
    p.o(r + 5, h // 2 - 1, r, r, INK); p.o(r + 5, h // 2 - 1, r - 1, r - 1, RED)
    b = n.im.getbbox()
    p.put(n, r + 5 - (b[2] + b[0]) // 2 + 1, h // 2 - (b[3] + b[1]) // 2)
    p.put(t, 2 * r + 9, (h - t.h) // 2)
    return p


def fan(n=6, w=62):
    """Ceiling fan seen from the side: blades sweep past."""
    out = []
    for k in range(n):
        p = Pix(w, 14); c = w // 2
        p.r(c - 1, 0, 2, 6, INK); p.box(c - 5, 5, 10, 6, ST1, INK); p.r(c - 4, 9, 8, 1, ST3)
        for b in range(3):
            a = 2 * math.pi * (k / n / 3 + b / 3)
            x = round(math.cos(a) * (w // 2 - 3)); d = math.sin(a)
            y = 8 + round(d * 2)
            p.l(c + (5 if x > 0 else -5), 8, c + x, y, INK, 3); p.l(c + (5 if x > 0 else -5), 8, c + x, y, WOOD if d > 0 else WOOD2)
        p.box(c - 5, 5, 10, 6, ST1, INK); p.r(c - 4, 9, 8, 1, ST3); p.r(c - 1, 11, 2, 2, YEL)
        out.append(p)
    return out
