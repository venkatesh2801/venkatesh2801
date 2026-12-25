"""The rooftop: a storm takes out one provider and the dish turns to the other."""
import random
from common import *

T = 18                      # seconds in the whole story
STORM, HIT, TURN, DONE, CLEAR, BACK = 4.6, 6.2, 6.9, 7.9, 13.2, 15.4
H, GX, OX, TOP = 208, 266, 379, 40          # height, Groq tower, OpenRouter tower, tower tops
DISH = (SEND, 136)
DAY = ["#4f78ae", "#7299c1", "#a9b6c8", "#ecc0a2", "#fbd08d", "#ffe5a3"]
WET = ["#141d38", "#1c2c4a", "#27405c", "#36556c", "#48697a", "#5c7f88"]


def sky(storm):
    p = Pix(W, 150)
    p.g(0, 0, W, 113, WET if storm else DAY)
    if not storm:
        for r, c in ((25, "#ffe7ac"), (20, "#fff0c0"), (15, "#fffbe6")):
            p.o(SEND, 108, r, r, c)
    p.g(0, 112, W, 38, ["#2a4a5c", "#1c3448"] if storm else ["#6fb0b5", "#3f8a9a"])
    p.r(0, 112, W, 1, "#41647a" if storm else "#d8e6c4")
    rng = random.Random(4)
    for _ in range(60):
        x, y = rng.randrange(222, W), rng.randrange(114, 126)
        p.r(x, y, rng.randrange(3, 9), 1, "#34566a" if storm else "#8cc5c2")
    return p


def shimmer():
    out, rng = [], random.Random(7)
    for k in range(4):
        p = Pix(W, 132)
        for y in range(113, 128, 2):
            w = 5 + (y - 113) * 2
            for _ in range(4):
                x = SEND + rng.randint(-w, w)
                p.r(x, y, rng.randint(2, 7), 1, rng.choice(["#fff3c4", "#ffd889", "#ffc061"]))
        out.append(p)
    return out


def cloud(w, seed, cols):
    rng = random.Random(seed)
    m = Image.new("1", (w, 30)); d = ImageDraw.Draw(m)
    for i in range(9):
        r = rng.randint(4, 9); x = int(w * (i + .7) / 10) ; r = int(r * (1 - abs(i - 4) / 7)) + 2
        d.ellipse((x - r * 1.5, 24 - r * 1.7, x + r * 1.5, 24 + 3), fill=1)
    d.rectangle((0, 25, w, 30), fill=0)
    b = m.getbbox(); p = Pix(w, 30)
    p.g(b[0], b[1], b[2] - b[0], b[3] - b[1], cols, mask=m.convert("L"))
    return p


def bank(w, h, seed, cols):
    """A long bank of storm cloud that tiles sideways."""
    rng = random.Random(seed); m = Image.new("L", (w, h)); d = ImageDraw.Draw(m)
    d.rectangle((0, 0, w, h * .45), fill=255)
    for _ in range(w // 9):
        x, r = rng.randrange(w), rng.randint(6, 13)
        for q in (x - w, x, x + w):
            d.ellipse((q - r * 1.6, h * .45 - r * .6, q + r * 1.6, h * .45 + r * .9), fill=255)
    p = Pix(w, h); p.g(0, 0, w, h, cols, mask=m)
    return p


def palm(p, x, y, h, lean=1):
    for k in range(h):
        p.r(x + round(lean * (k / h) ** 2 * 5), y - k, 2, 1, WOOD3 if k % 3 else WOOD2)
    cx, cy = x + lean * 5 + 1, y - h
    for a in range(-10, 191, 25):
        r = 10
        for s in range(r):
            q = math.radians(a); X = cx + math.cos(q) * s * 1.1; Y = cy - math.sin(q) * s * .8 + (s / r) ** 2 * 7
            p.r(round(X), round(Y), 2, 1, GREEN2 if s % 3 else "#59a84f")


def house(p, x, y, w, h, col, seed):
    rng = random.Random(seed); d = mix(col, INK, .28)
    p.r(x, y, w, h, INK); p.r(x + 1, y + 1, w - 2, h - 1, col); p.r(x + w - 4, y + 1, 3, h - 1, d); p.r(x + 1, y + 1, w - 2, 2, mix(col, WHITE, .5))
    wins = []
    for yy in range(y + 6, y + h - 5, 8):
        for xx in range(x + 4, x + w - 7, 8):
            if rng.random() < .82:
                p.r(xx, yy, 4, 5, INK); p.r(xx + 1, yy + 1, 2, 3, "#3f6f86"); wins.append((xx + 1, yy + 1))
                p.r(xx - 1, yy - 1, 6, 1, mix(col, WHITE, .35))
    if rng.random() < .6:
        q = x + rng.randint(3, max(4, w - 13)); p.r(q, y - 6, 9, 7, INK); p.r(q + 1, y - 5, 7, 5, "#30303f"); p.r(q + 1, y - 5, 2, 5, "#54546a")
    return wins


def gopuram(p, x, y):
    """Temple tower: shrinking tiers with a row of finials."""
    w = 34
    for k in range(7):
        ww, yy = w - k * 4, y - 6 * (k + 1)
        c = ["#e8b07a", "#d98f7a", "#8fbfa8", "#e6c778", "#d98f7a", "#93b7cf", "#e8b07a"][k]
        p.r(x - ww // 2 - 1, yy - 1, ww + 2, 8, INK); p.r(x - ww // 2, yy, ww, 6, c); p.r(x - ww // 2, yy + 4, ww, 2, mix(c, INK, .35))
        for q in range(x - ww // 2 + 2, x + ww // 2 - 2, 4):
            p.r(q, yy + 1, 2, 3, mix(c, INK, .5))
    p.r(x - 5, y - 47, 10, 5, INK); p.r(x - 4, y - 46, 8, 3, "#e6c778")
    for q in (-3, 0, 3): p.r(x + q, y - 50, 1, 4, YEL)


def lighthouse(p, x, y0, y1):
    for y in range(y0, y1):
        w = 5 + (y - y0) // 14
        p.r(x - w - 1, y, 2 * w + 2, 1, INK); p.r(x - w, y, 2 * w, 1, RED if (y - y0) // 9 % 2 == 0 else WHITE)
        p.r(x + w - 3, y, 3, 1, RED2 if (y - y0) // 9 % 2 == 0 else SAND)
    p.box(x - 7, y0 - 4, 14, 4, ST2, INK); p.box(x - 4, y0 - 11, 8, 8, YEL, INK); p.r(x - 5, y0 - 13, 10, 3, INK); p.r(x - 4, y0 - 12, 8, 1, RED)


def tower(p, x, name):
    y0, y1 = TOP + 6, 152
    for y in range(y0, y1):
        f = (y - y0) / (y1 - y0); w = round(3 + f * 10); c = RED if (y - y0) // 18 % 2 == 0 else WHITE
        for q in (x - w, x + w):
            p.r(q - 1, y, 3, 1, INK); p.p(q, y, c)
    prev = None
    for i, y in enumerate(range(y0, y1, 9)):
        f = (y - y0) / (y1 - y0); w = round(3 + f * 10)
        c = RED if (y - y0) // 18 % 2 == 0 else WHITE
        p.l(x - w, y, x + w, y, INK); 
        if prev:
            p.l(x - prev[0], prev[1], x + w, y, ST4); p.l(x + prev[0], prev[1], x - w, y, ST4)
        prev = (w, y)
    p.r(x - 1, TOP - 8, 3, 15, INK); p.r(x, TOP - 8, 1, 15, ST1)
    for s in (-1, 1):
        p.box(x + s * 7 - 3, TOP + 8, 7, 11, WHITE, INK); p.r(x + s * 7 - 2, TOP + 15, 5, 3, SAND)
    w = w5(name, True) + 11
    x0 = min(x - w // 2, W - w - 2)
    p.r(x0, 74, w, 17, INK); p.r(x0 + 1, 75, w - 2, 15, WHITE); p.r(x0 + 1, 87, w - 2, 3, SAND)
    p.t5(x0 + 6, 78, name, INK, True)


def front():
    """Everything in front of the sky."""
    p = Pix(W, H); wins = []
    gopuram(p, 236, 150)
    lighthouse(p, 406, 107, 150)
    for a in ((-6, 128, 30, 30, "#8fbfe0"), (30, 134, 34, 22, "#e7c27a"), (62, 124, 28, 32, "#b9a7d6"), (96, 132, 30, 24, PINK), (124, 127, 26, 30, "#9ad0c0"),
              (150, 135, 34, 22, "#f0b48a"), (182, 129, 32, 28, "#8fbfe0"), (214, 126, 22, 30, PINK), (246, 132, 30, 24, "#e7c27a"), (284, 134, 26, 22, "#9ad0c0"), (306, 128, 28, 28, "#b9a7d6"),
              (338, 134, 24, 22, "#f0b48a"), (356, 124, 30, 32, "#8fbfe0"), (386, 134, 30, 22, "#e79c9c")):
        wins += house(p, *a[:5], seed=a[0])
    palm(p, 92, 150, 20, -1); palm(p, 300, 150, 24, 1); palm(p, 344, 150, 20, -1)
    tower(p, GX, "Groq"); tower(p, OX, "OpenRouter")
    # parapet with pierced blocks, then the terrace
    p.r(0, 149, W, 18, INK); p.r(0, 150, W, 16, PINK); p.r(0, 150, W, 3, CREAM); p.r(0, 153, W, 1, PINK2); p.r(0, 163, W, 3, PINK2)
    for x in range(3, W, 11):
        p.r(x + 1, 155, 7, 7, PINK2); p.poly([(x + 4, 155), (x + 7, 158), (x + 4, 161), (x + 1, 158)], INK); p.p(x + 4, 158, PINK)
    p.g(0, 167, W, 30, ["#a9563b", "#c06a48", "#cf7c56"])
    for i, y in enumerate((167, 172, 178, 186)):
        p.r(0, y, W, 1, "#8f4530")
        for x in range(-40 + i * 9, W + 40, 18 + i * 4): p.l(x, y, x - 3 - i, y + (4, 5, 7, 10)[i], "#8f4530")
    slab(p, 196, 12); tube(p, SEND, 196, H, 21)
    # tank on a stand
    p.box(238, 158, 26, 12, SLAB, INK); p.r(239, 166, 24, 3, SLAB2)
    p.r(240, 128, 22, 31, INK); p.g(241, 130, 20, 28, ["#6a6a80", "#33334a", "#1f1f33"], across=True)
    p.r(243, 126, 16, 3, INK); p.r(248, 124, 6, 3, INK); p.r(249, 125, 4, 1, "#6a6a80")
    for y in (136, 143, 150): p.r(241, y, 20, 1, INK)
    p.l(262, 154, 272, 154, ST3, 2); p.l(272, 154, 272, 176, ST3, 2)
    # pots
    for x, c in ((395, ORANGE), (408, BLUE2)):
        p.r(x - 5, 172, 11, 10, INK); p.r(x - 4, 173, 9, 8, c); p.r(x - 4, 173, 9, 2, mix(c, WHITE, .4))
        for a in range(-60, 61, 20):
            q = math.radians(90 - a); p.l(x, 172, x + round(math.cos(q) * 9), 172 - round(math.sin(q) * 11), GREEN2 if a % 40 else GREEN)
    # tube up to the dish
    p.o(SEND, 186, 13, 4, INK); tube(p, SEND, 160, 187); p.r(SEND - 7, 187, 14, 2, INK); ringed(p, SEND, (182,))
    p.r(SEND - 11, 152, 23, 10, INK); p.r(SEND - 10, 153, 21, 8, ST2); p.r(SEND - 10, 153, 21, 2, ST1); p.r(SEND - 10, 159, 21, 2, ST3)
    for x in (-7, -3, 1, 5): p.r(SEND + x, 156, 2, 2, INK)
    p.r(SEND - 2, 142, 5, 11, INK); p.r(SEND - 1, 142, 3, 10, ST2)
    # lever box for the robot
    p.box(354, 164, 13, 16, RED, INK); p.r(355, 165, 11, 2, "#f08a70"); p.r(357, 169, 7, 5, INK)
    return p, wins


def dish(a):
    """Dish pointing at angle a (degrees, 90 is up)."""
    p = Pix(46, 40); cx, cy, r = 23, 26, 15
    q = math.radians(a); ux, uy = math.cos(q), -math.sin(q); vx, vy = -uy, ux
    pts = [(cx + ux * (6 - 9 * (1 - (k / 10) ** 2)) + vx * r * k / 10, cy + uy * (6 - 9 * (1 - (k / 10) ** 2)) + vy * r * k / 10) for k in range(-10, 11)]
    p.poly([(x, y) for x, y in pts], ST1)
    for k in range(20):
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        p.l(round(x0), round(y0), round(x1), round(y1), INK, 3)
    p.poly([(cx + ux * 6 + vx * r * k / 10, cy + uy * 6 + vy * r * k / 10) for k in (-9, 9)] + [(cx - ux * 1, cy - uy * 1)], WHITE)
    p.poly([(cx + ux * 5 + vx * r * k / 10, cy + uy * 5 + vy * r * k / 10) for k in (1, 8)] + [(cx - ux * 1, cy - uy * 1)], ST2)
    p.l(round(cx + ux * 6 - vx * r * .9), round(cy + uy * 6 - vy * r * .9), round(cx + ux * 6 + vx * r * .9), round(cy + uy * 6 + vy * r * .9), INK)
    fx, fy = cx + ux * 15, cy + uy * 15
    for k in (-8, 8): p.l(round(cx + ux * 5 + vx * k), round(cy + uy * 5 + vy * k), round(fx), round(fy), ST4)
    p.r(round(fx) - 1, round(fy) - 1, 3, 3, INK); p.p(round(fx), round(fy), RED)
    p.o(cx - ux * 4, cy - uy * 4, 3, 3, INK); p.p(round(cx - ux * 4), round(cy - uy * 4), ST2)
    return p


def rays(n=8, w=204, h=78):
    out = []
    for k in range(n):
        yy, xx = np.mgrid[0:h, 0:w]
        a = np.degrees(np.arctan2(h + 30 - yy, xx - w / 2)); on = ((a + k * 12 / n) % 12) < 6
        d = np.hypot(xx - w / 2, (h + 30 - yy)) / 150; b = BAYER[yy % 4, xx % 4]
        c = np.zeros((h, w, 4), np.uint8); c[:] = rgb("#1b6a6b")
        c[on] = rgb("#23807d"); c[on & (d < .62 + b * .25)] = rgb("#2f9a91"); c[~on & (d > .72 + b * .3)] = rgb("#15555a")
        p = Pix(w, h); p.im = Image.fromarray(c, "RGBA"); p._d(); out.append(p)
    return out


def bolt(seed):
    rng = random.Random(seed); p = Pix(60, 46); x, y = 30 + rng.randint(-14, 14), 0; pts = [(x, y)]
    while y < 38:
        y = min(38, y + rng.randint(4, 9)); x += rng.randint(-8, 8); x += round((30 - x) * y / 60); pts.append((x, y))
    pts[-1] = (30, 40)
    for c, w in (("#8fd3ff", 4), ("#ffffff", 2)):
        for a, b in zip(pts, pts[1:]): p.l(*a, *b, c, w)
    for i in (1, 3):
        if i < len(pts): a = pts[i]; p.l(*a, a[0] + rng.choice((-12, 12)), a[1] + 10, "#cfeeff")
    return p


def sparks():
    out, rng = [], random.Random(3)
    bits = [(rng.uniform(-3, 3), rng.uniform(-3.2, -.4), rng.choice(["#fff6c0", YEL, ORANGE])) for _ in range(16)]
    for k in range(9):
        p = Pix(56, 56)
        for vx, vy, c in bits:
            t = k * 1.0; x, y = 28 + vx * t * 1.4, 18 + vy * t * 1.4 + .35 * t * t
            if k < 8: p.r(round(x), round(y), 2 if k < 4 else 1, 2 if k < 4 else 1, c)
        out.append(p)
    return out


def rain(seed, n, c, ln):
    rng = random.Random(seed); p = Pix(96, 96)
    for _ in range(n):
        x, y = rng.randrange(96), rng.randrange(96)
        for k in range(ln): p.p((x - k // 3) % 96, (y + k) % 96, c)
    return p


def clothes(k):
    p = Pix(96, 34); s = lambda x: round(1.6 * math.sin(x / 9 + k * math.pi / 4))
    p.l(0, 3, 48, 6, ST4); p.l(48, 6, 95, 3, ST4)
    items = ((5, 15, 20, "#e9e3d2", "stripe"), (25, 13, 15, RED, "shirt"), (44, 18, 21, BLUE, "check"), (67, 11, 14, YEL, "shirt"), (82, 9, 18, "#9ad0c0", "plain"))
    for x, w, h, c, kind in items:
        top = 5 + round((1 - abs(x + w / 2 - 48) / 48) * 1.5)
        for yy in range(h):
            f = yy / h; dx = round(s(yy * 2 + x) * f * 1.4)
            col = c
            if kind == "check" and (yy % 5 == 0): col = BLUE2
            if kind == "stripe" and yy % 6 in (2, 3): col = ORANGE
            p.r(x + dx - 1, top + yy, w + 2, 1, INK); p.r(x + dx, top + yy, w, 1, col); p.r(x + dx + w - 3, top + yy, 3, 1, mix(col, INK, .25))
            if kind == "check":
                for q in (3, 8, 13): p.p(x + dx + q, top + yy, BLUE2)
        p.r(x + dx - 1, top + h, w + 2, 1, INK)
        if kind == "shirt":
            for sx in (x - 4, x + w):
                p.r(sx, top, 4, 6, INK); p.r(sx + (1 if sx < x else 0), top + 1, 3, 4, c)
            p.r(x + w // 2 - 1, top, 3, 2, INK)
        p.r(x + 2, top - 2, 1, 3, WOOD); p.r(x + w - 3, top - 2, 1, 3, WOOD)
    return p


def led(txt, lamp):
    p = Pix(196, 17)
    p.r(0, 0, 196, 17, INK); p.r(1, 1, 194, 15, "#2a1620")
    for x in range(2, 194, 2):
        for y in range(2, 15, 2): p.p(x, y, "#3a202c")
    p.t5(18, 5, txt, "#ffb743", True); p.o(9, 8, 3, 3, INK); p.o(9, 8, 2, 2, lamp)
    return p


def build(still=False, at=3):
    s = Scene(W, H, still, at); fg, wins = front()
    wet = lambda frag, soft=.9: s.fade(frag, T, [(0, 0), (STORM, 0), (STORM + soft, 1), (CLEAR, 1), (CLEAR + 1.6, 0), (T, 0)], smooth=True)
    dry = lambda frag: s.fade(frag, T, [(0, 1), (STORM, 1), (STORM + .8, 0), (CLEAR + .6, 0), (CLEAR + 1.8, 1), (T, 1)], smooth=True)
    s.add(s.img(sky(False)), dry(s.strip(shimmer(), 0, 0, .9)))
    for i, (w, y, d, sd) in enumerate(((78, 18, 60, 2), (56, 44, 44, 5), (96, 62, 80, 9))):
        c = cloud(w, sd, ["#fff7e0", "#ffe3bd", "#e9b7a6"])
        s.add(dry(s.move(s.img(c), d, [(0, W, y), (d, 200 - w, y)], delay=-d * (.25 + .3 * i))))
    s.add(wet(s.img(sky(True)), 1.3))
    for y, h, sd, d, cols in ((-6, 60, 5, 26, ["#1b2844", "#2b3d5b", "#3d5470"]), (-12, 44, 8, 15, ["#10182f", "#1a2742", "#2a3b58"])):
        b = bank(208, h, sd, cols); f = s.img(b)
        s.add(wet(s.move(f"{f}<g transform='translate(208 0)'>{f}</g><g transform='translate(416 0)'>{f}</g>", d, [(0, 0, y), (d, -208, y)])))
    bolts = [bolt(11), bolt(23)]
    s.add(s.fade(s.strip(bolts, GX - 30, -4, .5), T, [(0, 0), (HIT, 1), (HIT + .12, 0), (HIT + .3, 1), (HIT + .5, 0)]))
    # crows, a kite and a fishing boat
    crow = [Pix(11, 8) for _ in range(3)]
    for p, wing in zip(crow, ((1, 0), (3, 2), (6, 7))):
        p.r(3, 3, 5, 2, INK); p.r(7, 2, 2, 2, INK); p.p(9, 3, YEL2); p.l(5, 3, 1, wing[0], INK); p.l(5, 3, 8, wing[1], INK)
    for i, (y0, d, lag) in enumerate(((30, 9, 0), (38, 9, .35), (24, 11, 5))):
        s.add(dry(s.move(s.strip(crow, 0, 0, .45, order=[0, 1, 2, 1], delay=-.1 * i), d, [(0, 214, y0, int(d * 12)), (d, 430, y0 - 16)], delay=-lag)))
    kites = []
    for k in range(6):
        p = Pix(40, 60); w = round(2 * math.sin(k * math.pi / 3))
        p.poly([(20 + w, 2), (28 + w, 11), (20 + w, 20), (12 + w, 11)], INK); p.poly([(20 + w, 4), (26 + w, 11), (20 + w, 11)], YEL)
        p.poly([(20 + w, 4), (14 + w, 11), (20 + w, 11)], RED); p.poly([(20 + w, 18), (14 + w, 11), (20 + w, 11)], YEL); p.poly([(20 + w, 18), (26 + w, 11), (20 + w, 11)], RED)
        for q in range(20, 46, 1): p.p(20 + w + round(2.5 * math.sin(q / 3.2 + k)), q, INK if q % 8 < 5 else RED)
        kites.append(p)
    s.add(dry(s.move(s.strip(kites, 0, 0, .9), 7, [(0, 302, 6, 6), (1.8, 308, 2, 6), (3.6, 303, 8, 6), (5.2, 298, 4, 6), (7, 302, 6)])))
    boat = Pix(22, 14); boat.poly([(2, 9), (20, 9), (17, 13), (5, 13)], INK); boat.r(5, 10, 12, 2, BLUE2); boat.l(11, 1, 11, 9, INK); boat.poly([(12, 1), (18, 7), (12, 7)], WHITE)
    s.add(s.move(s.img(boat), 6, [(0, 296, 108, 2), (1.5, 297, 109, 2), (3, 298, 108, 2), (4.5, 297, 109, 2), (6, 296, 108)]))
    s.add(s.img(fg))
    # beacon on the lighthouse
    glow = Pix(60, 22)
    glow.poly([(56, 8), (56, 13), (0, 21), (0, 0)], (255, 236, 150, 90))
    s.add(s.fade(s.img(glow, 345, 91), 4, [(0, 0), (2.6, 1), (3.1, 0)]))
    # washing, cat, plants
    s.add(s.strip([clothes(k) for k in range(8)], 114, 129, 1.2))
    # the dish turns
    angles = [124, 116, 104, 90, 76, 64, 56]
    ds = [dish(a) for a in angles]
    st, od = [0], [0]
    for i in range(1, 7): st.append(TURN + i * (DONE - TURN) / 7); od.append(i)
    for i in range(1, 7): st.append(BACK - .9 + i * .13); od.append(6 - i)
    s.add(s.strip(ds, DISH[0] - 23, DISH[1] - 22, T, st, od))
    # letters ride up the tube
    s.add(f'<svg x="{SEND - 6}" y="161" width="13" height="47" viewBox="0 0 13 47">' + s.move(s.img(capsule(RED, 10)), 1.5, [(0, 2, 48), (.9, 2, -12, 20), (1.5, 2, -12)]) + "</svg>")
    # the robot at the lever
    bots = []
    for pose in range(6):
        b = Pix(34, 30)
        left = {0: (-3, 1), 1: (-3, 1), 2: (-4, -3), 3: (-4, 3), 4: (-1, -5), 5: (-3, 1)}[pose]
        lever = {2: (7, 5), 3: (4, 14)}.get(pose, (7, 5))
        b.l(6, 11, lever[0], lever[1], INK, 3); b.l(6, 11, lever[0], lever[1], ST1); b.r(lever[0] - 1, lever[1] - 2, 3, 3, RED if pose != 3 else GREEN)
        robot(b, 15, 8, BLUE, left=left, right=(2, 4) if pose != 4 else (2, -5), blink=pose == 1, hat="phones", mood="sad" if pose == 4 else None, look=-1 if pose in (2, 3) else 0)
        bots.append(b)
    st = [0, 1.4, 1.55, 3.4, 3.55, HIT, HIT + .45, TURN, DONE, DONE + .8, 10.4, 10.55, 12.4, 12.55, BACK - 1, BACK - .1, BACK + .2]
    od = [0, 1, 0, 1, 0, 4, 2, 3, 3, 0, 1, 0, 1, 0, 2, 0, 0]
    s.add(s.strip(bots, 353, 155, T, st, od))
    # the storm dims everything drawn so far, then windows light up
    s.add(wet(f'<rect y="104" width="{W}" height="104" fill="#101a44" opacity=".46"/>'))
    lit = Pix(W, H); rng = random.Random(5)
    for x, y in wins:
        if rng.random() < .7 and fg.im.getpixel((x, y)) == rgb("#3f6f86") and not (110 < x < 212 or 298 < x < 344): lit.r(x, y, 2, 3, "#ffe08a"); lit.p(x, y + 2, "#ffb84d")
    s.add(wet(s.img(lit)))
    # tower lamps
    lamp = lambda x, c, big: (lambda q: (q.o(8, 8, 7, 7, rgb(c, 50)), q.o(8, 8, 5, 5, rgb(c, 90)), q.o(8, 8, 3, 3, INK), q.o(8, 8, 2, 2, c), s.img(q, x - 8, TOP - 17))[-1])(Pix(17, 17))
    s.add(s.fade(lamp(GX, GREEN, 0), T, [(0, 1), (HIT, 0), (BACK, 1)]), s.fade(lamp(GX, RED, 0), T, [(0, 0), (HIT, 1), (HIT + .3, 0), (HIT + .6, 1), (HIT + .9, 0), (HIT + 1.2, 1), (BACK, 0)]))
    s.add(s.fade(lamp(OX, YEL, 0), T, [(0, 1), (TURN + .9, 0), (BACK, 1)]), s.fade(lamp(OX, GREEN, 0), T, [(0, 0), (TURN + .9, 1), (BACK, 0)]))
    s.add(s.fade(s.strip(sparks(), GX - 28, TOP - 18, 1.0), T, [(0, 0), (HIT, 1), (HIT + 2, 0)]))
    # calls out and answers back
    def beam(x1, windows):
        x0, y0, y1 = DISH[0] + (-8 if x1 < SEND else 9), DISH[1] - 14, TOP - 2
        out = Pix(7, 7); out.poly([(3, 0), (6, 3), (3, 6), (0, 3)], INK); out.r(2, 2, 3, 3, "#9df3ff"); out.p(3, 3, WHITE)
        back = Pix(7, 7); back.poly([(3, 0), (6, 3), (3, 6), (0, 3)], INK); back.r(2, 2, 3, 3, YEL); back.p(3, 3, WHITE)
        f = ""
        for i in range(4):
            f += s.move(s.img(out), 1.2, [(0, x0 - 3, y0 - 3, 14), (1.2, x1 - 3, y1 - 3)], delay=-i * .3)
        for i in range(3):
            f += s.move(s.img(back), 1.5, [(0, x1 + 3, y1 + 2, 18), (1.5, x0 + 3, y0 + 2)], delay=-i * .5)
        keys = [(0, 1 if windows[0][0] == 0 else 0)]
        for a, b in windows:
            if a: keys.append((a, 1))
            if b < T: keys.append((b, 0))
        return s.fade(f, T, keys)
    s.add(beam(GX, [(0, HIT), (BACK, T)]), beam(OX, [(DONE, BACK - .9)]))
    # rain and splashes
    r1, r2 = s.img(rain(1, 26, (190, 220, 240, 150), 7)), s.img(rain(2, 34, (150, 185, 215, 110), 5))
    tile = lambda f: "".join(f"<g transform='translate({x} {y})'>{f}</g>" for x in range(0, W + 96, 96) for y in range(-96, H, 96))
    shower = lambda frag: s.fade(frag, T, [(0, 0), (STORM + .5, 0), (STORM + 1.3, 1), (CLEAR - .3, 1), (CLEAR + .8, 0), (T, 0)], smooth=True)
    s.add(shower(s.move(tile(r2), .8, [(0, 0, 0, 12), (.8, -32, 96)]) + s.move(tile(r1), .55, [(0, 0, 0, 8), (.55, -32, 96)])))
    spl, rng = [], random.Random(8); spots = [(rng.randrange(6, W - 6), rng.randrange(170, 194), rng.randrange(6)) for _ in range(46)]
    for k in range(6):
        p = Pix(W, H)
        for x, y, ph in spots:
            q = (k + ph) % 6
            if q == 0: p.p(x, y, "#cfe8f4")
            elif q == 1: p.p(x - 1, y - 1, "#cfe8f4"); p.p(x + 1, y - 1, "#cfe8f4"); p.p(x, y, "#8fb8cc")
            elif q == 2: p.p(x - 2, y - 2, "#a9d0e0"); p.p(x + 2, y - 2, "#a9d0e0"); p.r(x - 1, y, 3, 1, "#8fb8cc")
            elif q == 3: p.r(x - 2, y, 5, 1, "#7ea6bb")
        spl.append(p)
    s.add(shower(s.strip(spl, 0, 0, .6)))
    # the hoarding, floodlit so the weather never dims it
    back = Pix(W, H)
    for x in (22, 68, 114, 160, 210):
        back.r(x, 100, 5, 78, INK); back.r(x + 1, 100, 3, 77, WOOD); back.r(x + 3, 100, 1, 77, WOOD2)
        for y in range(124, 176, 12): back.r(x, y, 5, 2, SAND)
    for a, b in ((22, 68), (160, 210)):
        back.l(a + 2, 130, b + 2, 174, INK, 4); back.l(a + 2, 130, b + 2, 174, WOOD2, 2); back.l(a + 2, 174, b + 2, 130, INK, 4); back.l(a + 2, 174, b + 2, 130, WOOD, 2)
    back.r(14, 17, 212, 86, INK); back.r(15, 18, 210, 84, YEL2); back.r(16, 19, 208, 82, RED2); back.r(17, 20, 206, 80, INK)
    cats = []
    for k in range(3):
        c = Pix(18, 14); cat(c, 2, 2, k); cats.append(c)
    c = Pix(18, 14); cat(c, 2, 2, 0, blink=True); cats.append(c); c = Pix(18, 14); cat(c, 2, 0, puff=True); cats.append(c)
    times, order, t = [], [], 0
    while t < T - .01:
        times.append(t); order.append(4 if HIT <= t < HIT + 1.4 else 3 if round(t / .3) % 11 == 5 else (0, 1, 0, 2)[round(t / .3) % 4]); t = round(t + .3, 3)
    s.add(s.move(s.strip(cats, 196, 4, T, times, order), T, [(0, 0, 0, "hold"), (HIT, 0, -4, "hold"), (HIT + .15, 0, -2, "hold"), (HIT + .3, 0, 0, "hold")]))
    s.add(s.img(back), s.strip(rays(), 18, 21, 2.4))
    name = lettering("Venkatesh B", 37, [WHITE, "#ffe79a", "#fdc03f", "#f08a35"], RED2, INK, depth=3)
    nx, ny = 119 - name.w // 2, 27
    s.add(s.img(name, nx, ny))
    glint = []
    for k in range(14):
        g = Pix(name.w, name.h); yy, xx = np.mgrid[0:name.h, 0:name.w]; m = np.array(name.mask) > 0
        band = np.abs(xx + yy * .6 - (k * 20 - 20)) < 5; a = np.zeros((name.h, name.w, 4), np.uint8); a[m & band] = (255, 255, 255, 255)
        g.im = Image.fromarray(a, "RGBA"); g._d(); glint.append(g)
    glint.append(Pix(name.w, name.h))
    s.add(s.strip(glint, nx, ny, 5, [.4 + i * .06 for i in range(15)], delay=0) if not still else "")
    sub = Pix(204, 18); [sub.t5(102 + dx, 4 + dy, SUB, c, True, "c") for dx, dy, c in ((1, 1, INK), (0, 1, INK), (1, 0, INK), (0, 0, WHITE))]
    s.add(s.img(sub, 18, 78))
    dots = [(x, y) for x in range(18, 224, 8) for y in (18, 100)] + [(x, y) for y in range(26, 100, 8) for x in (15, 223)]
    dots.sort(key=lambda q: math.atan2(q[1] - 59, q[0] - 119)); bulbs = []
    for k in range(3):
        p = Pix(W, 110)
        for i, (x, y) in enumerate(dots):
            on = i % 3 == k; p.r(x - 1, y - 1, 4, 4, INK); p.r(x, y, 2, 2, "#fff3b0" if on else "#c0702c")
            if on: p.p(x, y, WHITE)
        bulbs.append(p)
    s.add(s.strip(bulbs, 0, 0, .54))
    msgs = [led("Groq is answering", GREEN), led("Groq is down", RED), led("OpenRouter picked up", GREEN), led("Groq is back", GREEN), led("", RED)]
    s.add(s.strip(msgs, 22, 107, T, [0, HIT, HIT + .35, HIT + .5, DONE, BACK + .2], [0, 4, 1, 1, 2, 3]))
    # two flashes, dim and short
    s.add(s.fade(f'<rect width="{W}" height="{H}" fill="#e8f4ff" opacity=".26"/>', T, [(0, 0), (HIT, 1), (HIT + .08, 0), (HIT + .3, 1), (HIT + .38, 0)]) if not still else "")
    return s


SUB = "Final-year CSE (AI), Chennai"
ALT = ("Venkatesh B, final-year CSE (AI) student in Chennai. Pixel art of a rooftop by the sea: a storm knocks out the Groq tower, "
       "and the dish on the roof turns to the OpenRouter tower so calls keep getting answered.")
