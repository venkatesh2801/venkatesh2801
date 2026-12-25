"""First floor: the Legal Research library. There are exactly 481 books on the shelves, one per judgment."""
import random
from common import *

BRASS = "#e0b050"
H, FLOOR = 148, 125
T = 13.5                                   # three trips along the shelves, three checked citations
TRIP = 4.5
SX, SY, BAY, ROW = 40, 37, 47, 14          # shelves: 4 bays of 6 rows
BOOKS = 481
PICKS = [(1, 1), (0, 4), (2, 2)]           # bay, row visited on each trip
# old section, new section, short name: from the project's own IPC to BNS table
PAGES = [[("302", "103(1)", "murder"), ("304", "105", "homicide"), ("304A", "106(1)", "negligence"), ("301", "102", "wrong victim")],
         [("96", "34", "self-defence"), ("99", "37", "its limits"), ("100", "38", "if deadly"), ("103", "41", "property")]]


def room():
    p = Pix(W, H)
    p.g(0, 0, W, FLOOR, ["#6d2c3c", "#833848", "#9a4a53"])
    for y in range(8, 92, 12):
        for x in range((y // 12 % 2) * 8, W, 16):
            p.p(x, y - 1, "#c98a6a"); p.r(x - 1, y, 3, 1, "#b06a60"); p.p(x, y + 1, "#c98a6a")
    p.r(0, 92, W, FLOOR - 92, WOOD3); p.r(0, 91, W, 3, INK); p.r(0, 92, W, 2, WOOD)
    for x in range(4, W, 28): p.r(x, 97, 22, 23, INK); p.r(x + 1, 98, 20, 21, WOOD2); p.r(x + 1, 98, 20, 1, WOOD); p.r(x + 1, 118, 20, 1, WOOD4)
    p.r(0, 0, W, 5, SLAB3); p.r(0, 4, W, 1, INK)
    p.r(0, FLOOR, W, 12, "#a5673a"); p.r(0, FLOOR, W, 1, INK); p.r(0, FLOOR + 1, W, 1, "#d08f56")
    for i, y in enumerate((FLOOR + 5, FLOOR + 9)): p.r(0, y, W, 1, "#7d4a2a")
    rng = random.Random(2)
    for y in (FLOOR + 2, FLOOR + 6, FLOOR + 10):
        for x in range(rng.randrange(20), W, 34): p.r(x, y, 1, 3, "#7d4a2a")
    slab(p, H - 12, 12)
    tube(p, UP, 0, 98); ringed(p, UP, (16, 60, 92))
    # hopper where questions go in
    p.poly([(10, 98), (34, 98), (30, 108), (14, 108)], INK); p.poly([(12, 99), (32, 99), (29, 107), (15, 107)], YEL2); p.r(12, 99, 21, 2, YEL)
    p.r(9, 108, 26, 18, INK); p.r(10, 109, 24, 16, RED); p.r(10, 109, 24, 2, "#f08a70"); p.r(10, 121, 24, 4, RED2); p.r(15, 113, 14, 3, INK)
    return p


def shelves():
    p = Pix(W, H); w = BAY * 4 + 3
    p.r(SX - 2, SY - 2, w + 4, ROW * 6 + 7, INK); p.r(SX - 1, SY - 1, w + 2, ROW * 6 + 4, WOOD2); p.r(SX - 1, SY - 1, w + 2, 2, WOOD)
    rng = random.Random(12); cols = ["#b5423c", "#8d2f33", "#d9a441", "#3f7f7c", "#2d5f73", "#5b8a4a", "#7a5a94", "#c9743d", "#e0cfa2", "#a03f58"]
    n = 0; cells = 24
    for j in range(6):
        for i in range(4):
            x0, y0 = SX + 2 + i * BAY, SY + 1 + j * ROW
            p.r(x0, y0, BAY - 3, ROW - 2, WOOD4); p.r(x0, y0, BAY - 3, 2, INK)
            count = BOOKS // cells + (1 if j * 4 + i < BOOKS % cells else 0)
            x = x0 + 1 + rng.randint(0, 1); last = None
            for _ in range(count):
                c = rng.choice([q for q in cols if q != last]); last = c; h = rng.randint(7, 10)
                p.r(x, y0 + ROW - 2 - h, 2, h, c); p.r(x + 1, y0 + ROW - 2 - h, 1, h, mix(c, INK, .35)); p.p(x, y0 + ROW - 2 - h + 2, mix(c, WHITE, .55)); n += 1; x += 2
            p.r(x0 - 1, y0 + ROW - 2, BAY - 1, 2, WOOD); p.r(x0 - 1, y0 + ROW - 1, BAY - 1, 1, WOOD3)
    assert n == BOOKS, n
    p.r(SX - 2, SY - 4, w + 4, 1, INK); p.r(SX - 2, SY - 5, w + 4, 2, BRASS)
    return p



def flaps(txt, w, c=WHITE):
    """Split-flap cells, 7 by 10 each."""
    p = Pix(w * 7, 10)
    for i in range(w):
        ch = txt[i] if i < len(txt) else " "
        p.r(i * 7, 0, 6, 10, "#2b2b3a"); p.r(i * 7, 0, 6, 5, "#38384a")
        p.r(i * 7, 5, 6, 1, "#1f1f2c")
        if ch != " ":
            g = glyph(ch); off = (6 - len(g)) // 2
            for q, col in enumerate(g):
                for b in range(8):
                    if col >> b & 1: p.p(i * 7 + off + q, 1 + b, c)
    return p


def row_frames(old, new, name, seed):
    """Digits clatter past until the new section number lands."""
    rng = random.Random(seed); fr = []
    for k in range(9):
        q = Pix(23 * 7, 10)
        def scramble(t, delay=0):
            return "".join(ch if ch == " " or k - delay >= 3 + i * .4 else rng.choice("0123456789ABEF()") for i, ch in enumerate(t))
        a, b, c = old.rjust(4), new.ljust(6), name.ljust(12)
        q.put(flaps(a if k > 1 else scramble(a), 4, "#f2b9a0"), 0, 0); q.put(flaps("~", 1, YEL), 28, 0)
        q.put(flaps(scramble(b) if k < 8 else b, 6, "#9df3ff"), 35, 0); q.put(flaps(scramble(c, -2) if k < 6 else c, 12, WHITE), 77, 0); fr.append(q)
    return fr


def build(still=False, at=3.2):
    s = Scene(W, H, still, at); s.add(s.img(room()), s.img(shelves()))
    # --- departure board: old section, new section
    b = Pix(W, H); b.r(240, 6, 173, 62, INK); b.r(241, 7, 171, 60, "#4a4a5e"); b.r(241, 7, 171, 2, "#7c7c94"); b.r(244, 10, 165, 54, "#15151f")
    b.t5(262, 12, "IPC", "#f2b9a0", True, "c"); b.t5(300, 12, "BNS", "#9df3ff", True, "c")
    for x in (256, 396): b.r(x, 0, 2, 6, INK)
    s.add(s.img(b))
    half = T / 2
    for j in range(4):
        a, c = row_frames(*PAGES[0][j], seed=j), row_frames(*PAGES[1][j], seed=20 + j); t0 = .25 + j * .32
        st = [0] + [t0 + k * .075 for k in range(9)] + [half + t0 + k * .075 for k in range(9)]
        s.add(s.strip(a + c, 246, 21 + j * 11, T, st, [17] + list(range(9)) + [9 + k for k in range(9)]))
    lights = []
    for k in range(4):
        p = Pix(W, 72)
        for x in range(248, 410, 9): p.r(x, 64, 2, 2, YEL if (x // 9 + k) % 4 == 0 else "#6b4a2a")
        lights.append(p)
    s.add(s.strip(lights, 0, 0, .8))
    # --- desk, lamp, scales, cat, answer sheet
    d = Pix(W, H)
    d.r(244, 100, 92, 6, INK); d.r(245, 101, 90, 3, WOOD); d.r(245, 104, 90, 1, WOOD3)
    for x in (248, 304): d.r(x, 106, 28, 20, INK); d.r(x + 1, 106, 26, 19, WOOD2); d.r(x + 4, 109, 20, 6, WOOD3); d.r(x + 4, 117, 20, 6, WOOD3); d.r(x + 13, 111, 3, 2, YEL); d.r(x + 13, 119, 3, 2, YEL)
    d.r(276, 106, 28, 12, WOOD4)
    # banker's lamp
    d.r(320, 84, 3, 15, INK); d.r(321, 84, 1, 15, YEL); d.r(315, 98, 13, 3, INK); d.r(316, 98, 11, 2, YEL2)
    d.poly([(311, 86), (315, 78), (328, 78), (332, 86)], INK); d.poly([(313, 85), (316, 79), (327, 79), (330, 85)], GREEN2); d.r(317, 79, 9, 1, GREEN)
    # easel with the answer
    d.l(352, 122, 360, 74, INK, 4); d.l(406, 122, 398, 74, INK, 4); d.l(352, 122, 360, 74, WOOD, 2); d.l(406, 122, 398, 74, WOOD, 2)
    d.r(347, 73, 64, 44, INK); d.r(348, 74, 62, 42, WHITE); d.r(348, 114, 62, 2, SAND); d.r(350, 117, 58, 3, INK)
    d.t5(352, 77, "answer", INK, True)
    for i in range(3):
        y = 88 + i * 9; d.t5(352, y, f"[{i + 1}]", BLUE2); d.r(367, y + 1, (24, 20, 22)[i], 1, ST2); d.r(367, y + 4, (18, 23, 15)[i], 1, ST2)
    s.add(s.img(d))
    glow = Pix(W, H); glow.poly([(313, 87), (330, 87), (342, 100), (300, 100)], (255, 240, 160, 70)); s.add(s.fade(s.img(glow), 5, [(0, 1), (3.1, .5), (3.18, 1), (3.3, .6), (3.36, 1)]))
    sc = []
    for tip in (-3, -2, 0, 2, 3, 2, 0, -2):
        p = Pix(38, 34); p.r(18, 4, 3, 26, INK); p.r(19, 5, 1, 24, YEL); p.r(12, 29, 15, 4, INK); p.r(13, 30, 13, 2, YEL2); p.o(19, 4, 2, 2, INK); p.p(19, 4, YEL)
        p.l(5, 8 - tip, 33, 8 + tip, INK, 3); p.l(5, 8 - tip, 33, 8 + tip, YEL)
        for x, y in ((5, 8 - tip), (33, 8 + tip)):
            p.l(x, y, x - 4, y + 9, ST4); p.l(x, y, x + 4, y + 9, ST4); p.d.chord((x - 6, y + 3, x + 6, y + 14), 0, 180, fill=rgb(INK)); p.d.chord((x - 5, y + 4, x + 5, y + 13), 0, 180, fill=rgb(YEL2))
        sc.append(p)
    s.add(s.strip(sc, 246, 69, 2.6))
    # --- ticks land as each book arrives
    for i in range(3):
        t = Pix(16, 12); t.l(3, 5, 6, 9, INK, 4); t.l(6, 9, 13, 1, INK, 4); t.l(3, 5, 6, 9, GREEN, 2); t.l(6, 9, 13, 1, GREEN, 2)
        when = TRIP * i + 3.95
        s.add(s.fade(s.img(t, 394, 85 + i * 9), T, [(0, 0), (when, 1), (T - .05, 0)] if i < 2 else [(0, 1), (.5, 0), (when, 1)]) if i == 2 else s.fade(s.img(t, 394, 85 + i * 9), T, [(0, 1), (.5, 0), (when, 1)]))
    # --- books in flight from the ladder to the desk
    def book(k):
        p = Pix(14, 14)
        if k % 2: p.r(3, 2, 8, 10, INK); p.r(4, 3, 6, 8, RED); p.r(4, 3, 1, 8, RED2); p.r(6, 5, 3, 1, YEL)
        else: p.r(1, 4, 12, 6, INK); p.r(2, 5, 10, 4, RED); p.r(2, 8, 10, 1, WHITE)
        return p
    hop = [(0, 214, 96, "hold")]
    for i in range(3):
        t = TRIP * i + 3.2; pts = [(214, 96), (228, 84), (244, 78), (262, 80), (278, 90)]
        for k, (x, y) in enumerate(pts): hop.append((t + k * .1, x, y, "hold"))
    s.add(s.fade(s.move(s.strip([book(0), book(1)], 0, 0, .2), T, hop), T, [(0, 0)] + [q for i in range(3) for q in ((TRIP * i + 3.2, 1), (TRIP * i + 3.68, 0))]))
    pile = []
    for k in range(4):
        p = Pix(30, 20)
        for i in range(k): p.r(4 + i % 2 * 2, 14 - i * 5, 20, 6, INK); p.r(5 + i % 2 * 2, 15 - i * 5, 18, 4, (RED, TEAL, YEL2)[i]); p.r(5 + i % 2 * 2, 18 - i * 5, 18, 1, WHITE)
        pile.append(p)
    s.add(s.strip(pile, 278, 80, T, [0, .5] + [TRIP * i + 3.65 for i in range(3)], [3, 0, 1, 2, 3]))
    # --- the checker at the easel
    chk = []
    for k in range(4):
        p = Pix(34, 34); robot(p, 10, 14, "#e0b050", left=(-2, 4), right=[(3, 3), (4, -6), (6, -3), (3, 3)][k], blink=k == 3, look=1, mood="ok" if k == 2 else None)
        hx, hy = 10 + 10 + (3, 4, 6, 3)[k], 23 + (3, -6, -3, 3)[k]; p.r(hx - 1, hy - 5, 5, 3, INK); p.r(hx, hy - 3, 3, 3, WOOD); p.r(hx - 2, hy, 7, 3, INK); p.r(hx - 1, hy + 1, 5, 1, GREEN); chk.append(p)
    st, od = [0], [0]
    for i in range(3):
        t = TRIP * i; st += [t + 1.6, t + 1.75, t + 3.6, t + 3.95, t + 4.3]; od += [3, 0, 1, 2, 0]
    s.add(s.strip(chk, 326, 94, T, st, od))
    # --- the librarian on the rolling ladder
    lad = Pix(24, 96); lad.r(3, 0, 3, 94, INK); lad.r(17, 0, 3, 94, INK); lad.r(4, 0, 1, 93, BRASS); lad.r(18, 0, 1, 93, BRASS)
    for y in range(4, 90, 8): lad.r(3, y, 17, 3, INK); lad.r(4, y + 1, 15, 1, WOOD)
    for x in (4, 18): lad.o(x, 92, 3, 3, INK); lad.o(x, 92, 1, 1, ST1); lad.r(x - 1, 0, 3, 3, YEL)
    place = lambda b, r: (SX + 2 + b * BAY + 10, SY + r * ROW - 5)       # ladder x, robot y
    home, low = 196, FLOOR - 26
    lx, ry = [(0, home, 0)], [(0, 0, low)]
    for i, (bay, row) in enumerate(PICKS):
        t = TRIP * i; x, y = place(bay, row)
        lx += [(t + .1, lx[-1][1], 0), (t + 1.2, x, 0, "hold"), (t + 2.0, x, 0), (t + 2.9, home, 0, "hold")]
        ry += [(t + .3, 0, ry[-1][2]), (t + 1.3, 0, y, "hold"), (t + 1.9, 0, y), (t + 2.8, 0, low, "hold")]
    lx.append((T, home, 0)); ry.append((T, 0, low))
    bots = []
    for k in range(6):
        p = Pix(34, 34)
        robot(p, 11, 12, "#4f8fd0", left=[(-1, -3), (-1, 2), (-5, -2), (-1, -3), (-1, 2), (-3, 2)][k], right=[(1, 2), (1, -3), (2, 2), (3, 0), (3, 0), (5, -5)][k], step=[1, 2, 0, 1, 2, 0][k], look=-1 if k == 2 else 0)
        if k in (3, 4): p.r(22, 17, 8, 9, INK); p.r(23, 18, 6, 7, RED); p.r(25, 20, 3, 1, YEL)
        bots.append(p)
    st, od = [0], [0]
    for i in range(3):
        t = TRIP * i
        st += [t + .1 + k * .15 for k in range(8)] + [t + 1.3, t + 1.9] + [t + 2.05 + k * .15 for k in range(6)] + [t + 3.0, t + 3.2, t + 3.5]
        od += [k % 2 for k in range(8)] + [2, 3] + [4 - k % 2 for k in range(6)] + [3, 5, 0]
    s.add(s.move(s.img(lad, 0, 32) + s.move(s.strip(bots, -5, -12, T, st, od), T, ry), T, lx))
    # the chosen book glows
    for i, (bay, row) in enumerate(PICKS):
        x, y = SX + 2 + bay * BAY + 5, SY + 1 + row * ROW; g = Pix(W, H)
        g.d.rectangle((x - 2, y + 1, x + 3, y + ROW - 2), outline=rgb(YEL)); g.r(x - 1, y + 2, 4, ROW - 4, "#fff3b0")
        s.add(s.fade(s.img(g), T, [(0, 0), (TRIP * i + 1.0, 1), (TRIP * i + 1.9, 0)]))
    # --- a cat asleep under the desk
    nap = [Pix(30, 18), Pix(30, 18)]
    fur = {"k": INK, "p": "#9c97b8", "q": "#77729a", "w": WHITE, "n": PINK}
    rows = ["....k...k.............", "...kpk.kpk............", "...kppppppk..kkkkkkk..", "..kpppppppkkkpppppppk.", "..kpkkpkkppppqpppqpppk", "..kpppnpppppppqpppqppk",
            "...kpwwwppppppppppppqk", "....kkkkppppppppppkkpk", "......kkkkkkkkkkkkppqk", "..........kpqpqpqpppk.", "...........kkkkkkkkk.."]
    nap[0].spr(4, 6, rows, fur)
    nap[1].spr(4, 6, rows[:2] + [rows[2][:12] + ".........."] + rows[3:], fur); nap[1].spr(4, 5, [".............kkkkkkk.."], fur)
    nap[1].spr(4, 7, [".............kkkkkkk..", "............kpppppppk."], fur)
    s.add(s.strip(nap, 275, 107, 2.4))
    z = Pix(8, 8); z.r(0, 0, 5, 1, WHITE); z.p(3, 1, WHITE); z.p(2, 2, WHITE); z.p(1, 3, WHITE); z.r(0, 4, 5, 1, WHITE)
    for i in range(2):
        s.add(s.fade(s.move(s.img(z), 2.8, [(0, 282, 112, 9), (2.8, 290, 94)], delay=-1.4 * i), 2.8, [(0, 0), (.3, 1), (2.0, .5), (2.6, 0)], delay=-1.4 * i))
    # --- questions go up to the gateway
    s.add(f'<svg x="{UP - 6}" y="0" width="13" height="98" viewBox="0 0 13 98">' + s.move(s.img(capsule(BLUE, 12)), 2.4, [(0, 2, 98, 32), (1.4, 2, -14, "hold")]) + "</svg>")
    s.add(s.img(sign("Legal Research", "#2c7a55", "1", 21), 34, 4))
    return s


ALT = ("First floor, Legal Research: a library with 481 books, one for each Supreme Court judgment in the app. A robot on a rolling ladder fetches cases, each citation gets a tick, "
       "and a departure board turns old IPC section numbers into the new BNS ones, such as 302 to 103(1) for murder.")
