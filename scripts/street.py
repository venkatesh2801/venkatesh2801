"""Street level: filter coffee, traffic and a letterbox."""
import random
from common import *

H, KERB, ROAD = 112, 82, 90


def facade():
    p = Pix(W, H)
    p.g(0, 0, W, KERB, ["#f4b0a6", PINK, "#e58d86"])
    p.r(0, 0, W, 4, CREAM); p.r(0, 4, W, 1, PINK2); p.r(0, 5, W, 1, INK)
    p.r(0, KERB - 12, W, 12, "#b0525a"); p.r(0, KERB - 13, W, 1, INK)
    rng = random.Random(4)
    for _ in range(26):
        x, y = rng.randrange(W), rng.randrange(10, KERB - 16); p.r(x, y, rng.randrange(4, 12), 1, "#f7c3b8")
    # footpath and road, wet from the last shower
    p.r(0, KERB, W, 8, INK); p.r(0, KERB + 1, W, 5, "#c9bdb2"); p.r(0, KERB + 1, W, 1, "#e6dccf")
    for x in range(0, W, 18): p.r(x, KERB + 1, 1, 5, "#9c9088"); p.r(x, KERB + 6, 9, 2, YEL)
    p.g(0, ROAD, W, H - ROAD, ["#4a4a5c", "#3c3c4e", "#32323f"])
    p.speckle(0, ROAD, W, H - ROAD, "#5c5c70", .05, 3)
    for x in range(6, W, 40): p.r(x, ROAD + 11, 20, 2, "#d8d2c0")
    # coffee stall
    p.r(12, 24, 104, 59, INK); p.g(13, 25, 102, 57, ["#5a3a2c", "#7a4e36"])
    for y in (34,): p.r(14, y + 10, 100, 2, WOOD)
    for i, c in enumerate((RED, YEL, GREEN, ORANGE, BLUE, YEL, RED)):
        x = 60 + i * 7; p.r(x, 35, 6, 9, INK); p.r(x + 1, 36, 4, 7, "#dcecec"); p.r(x + 1, 38, 4, 5, c); p.r(x + 1, 35, 4, 1, ST1)
    p.r(10, 60, 108, 23, INK); p.r(11, 61, 106, 3, "#6fc3b8"); p.r(11, 64, 106, 18, "#3f9a94")
    for x in range(14, 116, 13): p.r(x, 67, 10, 12, "#56b0a8")
    # letterbox
    p.r(322, 44, 22, 40, INK); p.g(323, 46, 20, 36, ["#f0705a", RED, RED2], across=True); p.o(333, 44, 11, 4, INK); p.o(333, 43, 10, 3, RED); p.r(323, 78, 20, 5, "#26263a")
    p.r(326, 51, 14, 4, INK); p.r(327, 52, 12, 1, "#5a1c20"); p.r(326, 59, 14, 10, INK); p.r(327, 60, 12, 8, WHITE); p.l(327, 60, 332, 64, SAND); p.l(333, 64, 338, 60, SAND); p.r(332, 64, 2, 2, RED)
    # tree in a round bed
    p.r(372, 34, 11, 50, INK); p.r(373, 34, 9, 49, WOOD2); p.r(373, 34, 3, 49, WOOD); p.l(374, 48, 364, 34, INK, 4); p.l(374, 48, 364, 34, WOOD2, 2); p.l(380, 44, 392, 30, INK, 4); p.l(380, 44, 392, 30, WOOD2, 2)
    p.r(360, 78, 36, 6, INK); p.r(361, 79, 34, 4, WHITE); p.r(361, 79, 34, 2, RED)
    return p


def leaves(k):
    p = Pix(80, 52); rng = random.Random(9)
    pts = [(rng.gauss(40, 12), rng.gauss(26, 6), rng.randint(6, 10)) for _ in range(20)]
    sway = lambda x, y: round(1.2 * math.sin(k * math.pi / 4 + x / 9))
    for x, y, r in pts: p.o(x + sway(x, y), y, r + 1, r, INK)
    for x, y, r in pts: p.o(x + sway(x, y), y, r, r - 1, GREEN2)
    for x, y, r in pts: p.o(x + sway(x, y) - 1, y - 2, r - 3, r - 4, "#54a84c")
    for x, y, r in pts[::2]: p.o(x + sway(x, y) - 2, y - 4, r - 6, max(1, r - 7), GREEN)
    return p


def auto(k):
    """A yellow three-wheeler."""
    p = Pix(52, 38); b = (0, 0, 1, 0)[k]
    p.poly([(6, 6 + b), (32, 6 + b), (41, 18 + b), (45, 20 + b), (47, 30 + b), (3, 30 + b), (3, 12 + b)], INK)
    p.poly([(7, 7 + b), (31, 7 + b), (36, 13 + b), (4, 13 + b)], "#2c2c3a"); p.r(6, 8 + b, 24, 1, "#55556a")
    p.poly([(4, 19 + b), (45, 21 + b), (46, 29 + b), (4, 29 + b)], YEL); p.r(4, 26 + b, 42, 3, YEL2); p.r(4, 23 + b, 41, 1, GREEN2)
    p.poly([(32, 9 + b), (39, 18 + b), (32, 18 + b)], "#bfe6ec"); p.r(6, 14 + b, 8, 5, YEL); p.r(16, 13 + b, 13, 12, "#3a2a34")
    q = Pix(12, 17); robot(q, 0, 0, RED); p.im.paste(q.im.crop((0, 0, 12, 12)), (18, 12 + b), q.im.crop((0, 0, 12, 12))); p._d()
    p.r(29, 18 + b, 6, 1, INK); p.r(44, 23 + b, 3, 3, "#fff3b0")
    for x in (11, 39):
        p.o(x, 31, 5, 5, INK); p.o(x, 31, 2, 2, ST1); a = k * math.pi / 4
        p.p(round(x + 3 * math.cos(a)), round(31 + 3 * math.sin(a)), ST2); p.p(round(x - 3 * math.cos(a)), round(31 - 3 * math.sin(a)), ST2)
    if k % 2: p.o(1, 28, 2, 2, (220, 220, 230, 130))
    return p


def scooter(k):
    p = Pix(36, 38); b = (0, 1, 0, 0)[k]
    q = Pix(20, 24); robot(q, 4, 5, "#9b7fd0", left=(4, 3), right=(4, 1), look=1, hat="cap"); p.im.alpha_composite(q.im, (8, 0 + b)); p._d()
    p.poly([(3, 20 + b), (17, 20 + b), (19, 26 + b), (27, 26 + b), (28, 12 + b), (31, 12 + b), (32, 30 + b), (5, 31 + b)], INK)
    p.poly([(4, 21 + b), (16, 21 + b), (18, 27 + b), (28, 27 + b), (29, 14 + b), (30, 14 + b), (31, 29 + b), (6, 30 + b)], "#e85f8a"); p.r(4, 19 + b, 13, 2, INK); p.r(25, 11 + b, 8, 2, INK); p.r(31, 15 + b, 2, 3, "#fff3b0")
    for x in (8, 29):
        p.o(x, 32, 4, 4, INK); p.o(x, 32, 1, 1, ST1); a = k * math.pi / 4; p.p(round(x + 3 * math.cos(a)), round(32 + 3 * math.sin(a)), ST2)
    return p


def bus(k):
    """City bus, heading left."""
    p = Pix(128, 60); b = (0, 0, 1, 0)[k]
    p.r(3, 4 + b, 122, 46, INK); p.r(4, 5 + b, 120, 44, "#d9563f"); p.r(4, 5 + b, 120, 4, WHITE); p.r(4, 34 + b, 120, 4, WHITE); p.r(4, 44 + b, 120, 5, "#9c3529")
    p.r(8, 12 + b, 14, 18, INK); p.r(9, 13 + b, 12, 16, "#bfe6ec"); p.r(6, 38 + b, 4, 4, "#fff3b0")
    for i in range(6):
        x = 38 + i * 14; p.r(x, 12 + b, 12, 14, INK); p.r(x + 1, 13 + b, 10, 12, "#9ad3de"); p.r(x + 1, 13 + b, 10, 3, "#d5f1f4")
        if i in (0, 2, 3, 5):
            q = Pix(12, 17); robot(q, 0, 0, (BLUE, 0, YEL, GREEN2, 0, PINK)[i]); c = q.im.crop((1, 0, 11, 9)); p.im.paste(c, (x + 1, 17 + b), c); p._d()
    p.r(24, 12 + b, 12, 36, INK); p.r(25, 13 + b, 5, 34, "#9ad3de"); p.r(31, 13 + b, 4, 34, "#9ad3de")
    for x in (30, 100):
        p.o(x, 50, 9, 9, INK); p.o(x, 50, 4, 4, ST2); a = -k * math.pi / 4
        for s in (0, 1, 2, 3): p.p(round(x + 6 * math.cos(a + s * math.pi / 2)), round(50 + 6 * math.sin(a + s * math.pi / 2)), ST3)
    return p


def build(still=False, at=1.0):
    s = Scene(W, H, still, at); s.add(s.img(facade()))
    # painted wall
    w = Pix(W, H); w.r(134, 11, 172, 56, INK); w.r(135, 12, 170, 54, "#2a6f9e"); w.r(135, 12, 170, 3, "#5fa6cf"); w.r(135, 62, 170, 4, "#1d4f75")
    for i, x in enumerate(range(138, 302, 6)): w.p(x, 17, YEL if i % 2 else RED); w.p(x, 60, YEL if i % 2 else RED)
    t = lettering("Open to work", 25, [WHITE, "#ffe79a", "#fdc03f"], RED2, INK, depth=2, pad=4); w.put(t, 220 - t.w // 2, 17)
    w.t5(220, 48, "software + AI engineer", WHITE, True, "c"); s.add(s.img(w))
    # the coffee is cooled with a long pour from hand to hand
    brew = []
    for k in range(8):
        p = Pix(40, 46); up = [0, 4, 9, 13, 14, 13, 8, 3][k]
        hy = 26 - up; robot(p, 14, 16, WHITE, left=(-4, 5), right=(5, hy - 25 + 3), blink=k == 7, mood="ok" if k == 4 else None, hat="cap")
        lx, ly, rx, ry = 7, 31, 30, hy + 2
        if 1 <= k <= 6:
            for q in range(12):
                u = q / 11; x = rx - 2 + (lx - rx + 4) * u; y = ry + (ly - ry) * (u ** 1.8) - 4 * math.sin(u * math.pi) * (1 - up / 20); p.r(round(x), round(y), 2, 2, "#b5703c")
        p.r(lx - 3, ly, 7, 7, INK); p.r(lx - 2, ly, 5, 6, ST1); p.r(lx - 2, ly, 5, 1, "#b5703c")
        p.r(rx - 3, ry - 3, 7, 6, INK); p.r(rx - 2, ry - 2, 5, 4, ST1); brew.append(p)
    s.add(s.strip(brew, 26, 24, 1.8))
    c = Pix(W, H); c.r(10, 60, 108, 23, INK); c.r(11, 61, 106, 3, "#6fc3b8"); c.r(11, 64, 106, 18, "#3f9a94")
    for x in range(14, 114, 13): c.r(x, 67, 10, 12, "#56b0a8")
    c.r(14, 66, 100, 14, INK); c.r(15, 67, 98, 12, YEL); c.t5(64, 69, "filter coffee", INK, True, "c")
    # kettle and glasses on the counter
    c.r(82, 48, 20, 13, INK); c.r(83, 49, 18, 11, ST2); c.r(83, 49, 18, 3, ST1); c.r(88, 45, 8, 4, INK); c.r(89, 46, 6, 2, YEL2); c.l(101, 51, 108, 47, INK, 3); c.l(101, 51, 108, 47, ST1)
    for i in range(3): c.r(66 + i * 5, 55, 4, 6, INK); c.r(67 + i * 5, 56, 2, 4, "#c77b45"); c.p(67 + i * 5, 56, "#f0d9b0"); c.p(68 + i * 5, 56, "#f0d9b0")
    # awning
    for i, x in enumerate(range(8, 120, 8)):
        q = RED if i % 2 == 0 else WHITE; c.r(x, 15, 8, 14, q); c.r(x, 25, 8, 4, mix(q, INK, .22)); c.d.chord((x, 25, x + 7, 33), 0, 180, fill=rgb(mix(q, INK, .22)))
    c.r(7, 13, 114, 3, INK); c.r(7, 13, 1, 17, INK); c.r(120, 13, 1, 17, INK); s.add(s.img(c))
    st = []
    for k in range(6):
        p = Pix(26, 30)
        for q0 in (0, 11):
            for y in range(28):
                if (y + k * 4 + q0) % 24 < 15: p.r(9 + q0 // 2 + round(2.4 * math.sin((y + k * 4) / 4 + q0)), y, 2, 1, (255, 246, 230, min(190, 30 + y * 6)))
        st.append(p)
    s.add(s.strip(st, 82, 17, 1.2))
    # leaves, a falling one, and letters for the box
    s.add(s.strip([leaves(k) for k in range(8)], 337, 0, 3.2))
    lf = Pix(4, 3); lf.r(0, 1, 4, 1, GREEN2); lf.r(1, 0, 2, 2, GREEN)
    s.add(s.fade(s.move(s.img(lf), 6, [(0, 388, 34, 8), (1, 380, 44, 8), (2, 390, 54, 8), (3, 381, 65, 8), (4, 386, 80, "hold")]), 6, [(0, 1), (5, 0)]))
    env = Pix(13, 9); env.r(0, 0, 13, 9, INK); env.r(1, 1, 11, 7, WHITE); env.l(1, 1, 6, 5, SAND); env.l(6, 5, 11, 1, SAND); env.p(6, 5, RED)
    s.add('<svg x="290" y="0" width="60" height="54" viewBox="290 0 60 54">' + s.fade(s.move(s.img(env), 4.5, [(0, 296, 12, 10), (.8, 306, 20, 10), (1.6, 314, 16, 12), (2.5, 327, 36, 10), (3.1, 327, 54, "hold")]), 4.5, [(0, 1), (3.2, 0)]) + "</svg>")
    # a street dog
    dogs = []
    for k in range(4):
        p = Pix(30, 16); c0, c1 = "#d9a066", "#a86f3e"
        p.r(6, 5, 15, 6, INK); p.r(7, 6, 13, 4, c0); p.r(19, 2, 8, 7, INK); p.r(20, 3, 6, 5, c0); p.r(25, 5, 3, 3, INK); p.r(25, 5, 2, 2, c0); p.p(22, 4, INK); p.r(20, 1, 2, 3, INK); p.r(24, 1, 2, 2, INK)
        for x in (7, 10, 16, 19): p.r(x, 10, 2, 5, INK); p.p(x, 11, c1)
        tx = (0, 2, 4, 2)[k]; p.l(6, 6, 2 + tx, 1, INK, 2); p.p(2 + tx, 1, c0); dogs.append(p)
    s.add(s.strip(dogs, 268, 69, .5))
    # puddles
    rip = []
    for k in range(6):
        p = Pix(W, 24)
        for i, (x, y, rx) in enumerate(((66, 8, 20), (210, 17, 26), (352, 7, 18))):
            p.o(x, y, rx, 3, "#7fa3b8"); p.o(x, y, rx - 2, 2, "#a9cbd6"); q = (k + i * 2) % 6
            if q < 4: p.ring(x - 4, y, 2 + q * 3, q * .7, "#e4f4f6")
        rip.append(p)
    s.add(s.strip(rip, 0, 88, 1.5))
    # traffic
    s.add(s.move(s.strip([bus(k) for k in range(4)], 0, 0, .4), 17, [(0, 430, 44, "hold"), (8.5, 430, 44, 280), (15.5, -140, 44, "hold")], delay=-2))
    s.add(s.move(s.strip([auto(k) for k in range(4)], 0, 0, .3), 9, [(0, -56, 74, 250), (6.4, 424, 74, "hold")], delay=-2.6))
    s.add(s.move(s.strip([scooter(k) for k in range(4)], 0, 0, .3), 7.4, [(0, -40, 73, 190), (4.4, 424, 73, "hold")], delay=-6.4))
    return s


ALT = ("Street level: a robot pours filter coffee at a stall, letters drop into a red post box, and an auto-rickshaw, a scooter and a bus go by. "
       "The painted wall says: Open to work, software and AI engineer.")
