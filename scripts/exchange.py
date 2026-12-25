"""Third floor: the Switchboard gateway as a letter-sorting machine. One beat moves every letter one stop."""
import random
from common import *

H, FLOOR, DY = 148, 125, 24        # DY: the machines are drawn this far down
BEAT = 2.4                 # every machine works to this beat
TRIP = 12                  # the breaker panel's own, longer loop
STOPS = [50, 108, 164, 220, 274, 320]
BELT = 82


def letter(kind):
    p = Pix(19, 13)
    p.r(0, 0, 19, 13, INK); p.r(1, 1, 17, 11, WHITE); p.r(1, 10, 17, 2, SAND)
    p.r(3, 3, 6, 1, ST3); p.r(3, 8, 9, 1, ST3); p.box(14, 2, 4, 5, ORANGE, RED2)
    if kind == "open": p.r(3, 5, 9, 2, BLUE2)
    else: p.r(2, 4, 11, 4, RED2); p.r(3, 5, 9, 2, RED)
    return p


def room():
    p = Pix(W, H)
    p.g(0, 0, W, FLOOR, ["#1d615f", TEAL2, TEAL, "#3aa097"])
    for x in range(0, W, 26):                      # tongue-and-groove panelling
        p.r(x, 84, 1, FLOOR - 84, TEAL2); p.r(x + 1, 84, 1, FLOOR - 84, "#46aca2")
    p.r(0, 82, W, 3, INK); p.r(0, 82, W, 2, "#e9c680")
    p.r(0, 0, W, 5, SLAB3); p.r(0, 4, W, 1, INK)
    p.g(0, FLOOR, W, H - 12 - FLOOR, ["#8e3a30", "#a94a3a"]); p.r(0, FLOOR, W, 1, INK); p.r(0, FLOOR + 1, W, 1, "#d0705a")
    for x in range(-10, W, 30): p.l(x, FLOOR + 2, x - 8, H - 13, "#762c28")
    slab(p, H - 12, 12, holes=(UP,))
    tube(p, SEND, 0, 72 + DY, 21); ringed(p, SEND, (10, 48, 66 + DY), 21)
    return p


def fixtures():
    p = Pix(W, H)
    for x, w in ((186, 56), (246, 54)):            # relay racks behind the machines
        p.r(x, 2, w, 64, INK); p.r(x + 1, 3, w - 2, 62, "#174846"); p.r(x + 1, 3, w - 2, 2, "#2b7470")
        for y in range(8, 62, 10):
            p.r(x + 3, y, w - 6, 7, "#0e2f30"); p.r(x + 3, y + 7, w - 6, 1, "#2b7470")
    rng = random.Random(3)
    for _ in range(9):                             # patch cords
        a, b = rng.randint(190, 296), rng.randint(190, 296); y = rng.randint(6, 40); c = rng.choice([RED, YEL, BLUE, ORANGE])
        for k in range(21):
            u = k / 20; p.r(round(a + (b - a) * u), round(y + 26 * (1 - (2 * u - 1) ** 2) * .5 + 4 * u), 2, 1, c)
    # tube coming up from the library and bending onto the belt
    for rad, c in ((19, INK), (18, "#5f97a8"), (15, "#a9dbe0"), (13, "#7fb8c4"), (8, "#477a8d"), (7, INK)):
        p.d.pieslice((UP + 13 - rad, 80 - rad, UP + 13 + rad, 80 + rad), 180, 270, fill=rgb(c))
    p.d.pieslice((UP + 13 - 6, 80 - 6, UP + 13 + 6, 80 + 6), 180, 270, fill=(0, 0, 0, 0))
    tube(p, UP, 80, H - 12 - DY); ringed(p, UP, (80, 94))
    p.r(UP + 12, 59, 6, 17, INK); p.r(UP + 13, 60, 4, 15, YEL2); p.r(UP + 13, 60, 4, 4, YEL); p.r(UP + 17, 57, 4, 21, INK); p.r(UP + 18, 58, 2, 19, ST2)
    # pegboard of keys, the operator's console, a glass of tea
    p.r(30, 13, 58, 34, INK); p.r(31, 14, 56, 32, "#c99a5b"); p.r(31, 14, 56, 2, "#e2b978"); p.r(31, 44, 56, 2, "#9a6d3a")
    for i, c in enumerate((YEL, ST1, RED, BLUE, YEL, ORANGE, ST1, GREEN)):
        x, y = 38 + i % 4 * 13, 18 + i // 4 * 13
        p.p(x, y, INK); p.ring(x, y + 3, 2, 2, INK); p.ring(x, y + 3, 1, 1, c); p.r(x, y + 5, 1, 6, c); p.r(x + 1, y + 8, 1, 1, c); p.r(x + 1, y + 10, 1, 1, c)
    p.r(107, 64, 5, 20, INK); p.r(108, 64, 3, 20, ST3)
    p.r(388, 84, 26, 18, INK); p.r(389, 85, 24, 16, WOOD2); p.r(386, 82, 30, 4, INK); p.r(387, 83, 28, 2, WOOD); p.r(392, 89, 18, 5, WOOD3); p.r(400, 91, 2, 1, YEL)
    p.r(394, 74, 6, 8, INK); p.r(395, 75, 4, 6, "#c77b45"); p.r(395, 75, 4, 1, "#f0d9b0")
    p.r(376, 60, 3, 6, INK); p.r(340, 64, 38, 3, INK); p.r(331, 64, 12, 3, INK); p.r(332, 65, 46, 1, YEL2)
    return p


def belt():
    p = Pix(W, H)
    p.r(40, BELT, 298, 9, INK); p.r(41, BELT + 1, 296, 7, "#3a3a4c"); p.r(41, BELT + 1, 296, 2, "#62627a")
    for x in range(56, 336, 54):
        p.r(x - 3, BELT + 9, 7, 13, INK); p.r(x - 2, BELT + 9, 5, 12, ST3); p.r(x - 2, BELT + 9, 2, 12, ST2)
    return p


def plate(p, x, y, txt, col=CREAM):
    w = w5(txt) + 7
    p.r(x - w // 2, y, w, 11, INK); p.r(x - w // 2 + 1, y + 1, w - 2, 9, col); p.t5(x + 1, y + 2, txt, INK, anchor="c")


def lamp(col, r=3):
    p = Pix(4 * r + 1, 4 * r + 1); c = 2 * r
    p.o(c, c, 2 * r, 2 * r, rgb(col, 60)); p.o(c, c, r, r, INK); p.o(c, c, r - 1, r - 1, col); p.p(c - 1, c - 1, WHITE)
    return p


def build(still=False, at=1.7):
    s = Scene(W, H, still, at); base = room()
    beat = lambda frames, x, y, st, od: s.strip(frames, x, y, BEAT, st, od)
    hold = lambda frag, a, b: s.fade(frag, BEAT, [(0, 0), (a, 1), (b, 0)] if a else [(0, 1), (b, 0)])
    # --- fixed bodies of the machines
    m = Pix(W, H)
    m.r(97, 36, 25, 30, INK); m.r(98, 37, 23, 28, ST2); m.r(98, 37, 23, 3, ST1); m.r(100, 42, 19, 11, INK)            # key reader
    m.r(142, 26, 6, 57, INK); m.r(143, 27, 4, 55, YEL2); m.r(143, 27, 1, 55, YEL); m.r(181, 26, 6, 57, INK); m.r(182, 27, 4, 55, YEL2); m.r(182, 27, 1, 55, YEL)
    m.r(139, 22, 51, 14, INK); m.r(140, 23, 49, 12, ORANGE); m.r(140, 23, 49, 3, "#ffae6b"); m.r(140, 32, 49, 3, RED2)   # press head
    m.r(196, 24, 48, 42, INK); m.r(197, 25, 46, 40, WOOD2); m.r(197, 25, 46, 2, WOOD)                                    # pigeonholes
    rng = random.Random(6)
    for i in range(6):
        for j in range(4):
            x, y = 199 + i * 7 + i // 3, 28 + j * 9
            m.r(x, y, 6, 7, INK)
            if rng.random() < .7: m.r(x + 1, y + 2, 4, 5, rng.choice([WHITE, CREAM, SAND])); m.p(x + 3, y + 4, RED)
    m.r(256, 24, 36, 42, INK); m.r(257, 25, 34, 40, "#3d6f86"); m.r(257, 25, 34, 3, "#7fb8c4")                            # budget meter
    m.o(274, 45, 13, 13, INK); m.o(274, 45, 12, 12, WHITE)
    for a in range(200, -21, -20):
        q = math.radians(a); m.l(274 + round(math.cos(q) * 11), 47 - round(math.sin(q) * 11), 274 + round(math.cos(q) * 9), 47 - round(math.sin(q) * 9), RED if a < 40 else INK)
    s.add(s.img(base))
    low = lambda *f: s.add(f'<g transform="translate(0 {DY})">', *f, "</g>")
    low(s.img(fixtures()))
    # rack lights blink on their own clocks
    for i, (d, sd) in enumerate(((1.7, 1), (2.9, 2), (.8, 3))):
        fr = []
        for k in range(6):
            r2 = random.Random(sd * 50 + k); p = Pix(W, H)
            for x0, w in ((186, 56), (246, 54)):
                for y in range(10, 62, 10):
                    for x in range(x0 + 5, x0 + w - 5, 4):
                        if (x * 7 + y * 3) % 3 == i and r2.random() < .5: p.r(x, y, 2, 2, r2.choice([GREEN, GREEN, YEL, RED, "#8ff0ff"]))
            fr.append(p)
        low(s.strip(fr, 0, 0, d))
    s.add(s.strip(fan(), 212, 4, .36))
    low(s.img(m))
    # --- two clerks behind the belt
    guard = []
    for k in range(3):
        p = Pix(24, 28); robot(p, 6, 8, "#c8a24a", left=(-2, 3), right=[(3, 2), (4, -4), (5, -1)][k], hat="cap", look=1 if k else 0, mood="ok" if k == 2 else None); guard.append(p)
    low(beat(guard, 70, 59, [0, .8, 1.2, 1.7], [0, 1, 2, 0]))
    clerk = []
    for k in range(4):
        p = Pix(24, 26); robot(p, 6, 6, MINT3, left=[(-3, 2), (-2, -5), (-4, 0), (-3, 2)][k], right=(2, 3), look=(-1, 0, 1, 0)[k], hat="bun", blink=k == 3); clerk.append(p)
    low(beat(clerk, 236, 57, [0, .75, 1.1, 1.45, 1.8, 2.1], [0, 1, 2, 1, 3, 0]))
    low(s.img(belt()))
    # --- belt treads
    tr = []
    for k in range(4):
        p = Pix(296, 9)
        for x in range(-8 + k * 2, 296, 8): p.r(x, 3, 3, 2, "#8a8aa6")
        for x in range(4, 296, 12):
            p.o(x, 6, 2, 2, ST3); p.p(x + (0, 1, 0, -1)[k], 6 + (-1, 0, 1, 0)[k], WHITE)
        p.im = p.im.crop((0, 0, 296, 9)); p._d(); tr.append(p)
    n = 12; low(beat(tr, 41, BELT, [i * .7 / n for i in range(n)], [i % 4 for i in range(n)]))
    # --- letters: each covers one gap per beat, then waits
    def ride(kind, a, b, until=BEAT, start=0):
        return s.fade(s.move(s.img(letter(kind)), BEAT, [(0, STOPS[a] - 9, BELT - 12, 26), (.7, STOPS[b] - 9, BELT - 12, "hold")]), BEAT, [(0, 1), (until, 0)] if until < BEAT else [(0, 1)])
    low(ride("open", 0, 1), ride("open", 1, 2, 1.12))
    low(hold(s.img(letter("shut"), STOPS[2] - 9, BELT - 12), 1.12, BEAT - .001) if not still else s.img(letter("shut"), STOPS[2] - 9, BELT - 12))
    low(ride("shut", 2, 3), ride("shut", 3, 4), ride("shut", 4, 5, 1.0))
    # next letter drops out of the tube
    low(hold(s.img(letter("open"), STOPS[0] - 9, BELT - 12), 1.75, BEAT - .001))
    low(f'<svg x="{UP - 6}" y="70" width="13" height="{H - 70}" viewBox="0 0 13 {H - 70}">' + s.move(s.img(capsule(BLUE, 12)), BEAT, [(0, 2, 60, "hold"), (.6, 2, 60, 22), (1.6, 2, -14)]) + "</svg>")
    puff = []
    for k in range(5):
        p = Pix(24, 20)
        if k < 4:
            for a in range(-60, 61, 30):
                q = math.radians(a); p.o(4 + math.cos(q) * (4 + k * 4), 10 + math.sin(q) * (3 + k * 3), 3 - k * .8, 3 - k * .8, (255, 246, 220, 220 - k * 45))
        puff.append(p)
    low(beat(puff, UP + 20, 62, [0, 1.62, 1.72, 1.84, 1.96, 2.1], [4, 0, 1, 2, 3, 4]))
    # --- key check
    scr = []
    for k in range(3):
        p = Pix(19, 11); p.r(1, 1, 17, 9, ("#4a2030", "#7a5a1c", "#1f5a34")[k]); c = (RED, YEL, GREEN)[k]
        if k < 2: p.ring(5, 5, 2, 2, c); p.r(8, 5, 7, 1, c); p.r(12, 5, 1, 3, c); p.r(14, 5, 1, 2, c)
        else: p.l(5, 5, 8, 8, c, 2); p.l(8, 8, 14, 2, c, 2)
        scr.append(p)
    low(beat(scr, 100, 42, [0, .55, .9, 1.0, 1.1, 1.2], [2, 0, 1, 0, 1, 2]))
    gate = []
    for a in (0, 25, 50, 75):
        p = Pix(32, 34); q = math.radians(a); x1, y1 = 3 + math.cos(q) * 24, 28 - math.sin(q) * 24
        p.l(3, 28, round(x1), round(y1), INK, 5)
        for k in range(8):
            u, v = k / 8, (k + 1) / 8
            p.l(round(3 + (x1 - 3) * u), round(28 + (y1 - 28) * u), round(3 + (x1 - 3) * v), round(28 + (y1 - 28) * v), RED if k % 2 else WHITE, 3)
        p.box(0, 24, 8, 10, ST3, INK); gate.append(p)
    low(beat(gate, 122, 48, [0, .5, .56, .62, 1.25, 1.31, 1.37], [3, 2, 1, 0, 1, 2, 3]))
    # --- press: down hard, up slowly
    head = Pix(40, 62); head.r(16, 0, 8, 44, INK); head.r(17, 0, 6, 43, ST2); head.r(18, 0, 2, 43, WHITE)
    head.r(5, 38, 30, 11, INK); head.r(6, 39, 28, 9, RED); head.r(6, 39, 28, 2, "#f08a70"); head.r(6, 46, 28, 2, RED2)
    low('<svg x="144" y="36" width="40" height="48" viewBox="0 0 40 48">' + s.move(s.img(head), BEAT, [(0, 0, -34, "hold"), (.85, 0, -38, 3), (1.05, 0, -15, "hold"), (1.45, 0, -15, 10), (1.95, 0, -34, "hold")]) + "</svg>")
    slam = []
    for k in range(4):
        p = Pix(60, 14)
        if k < 3:
            for q in (-1, 1): p.r(30 + q * (16 + k * 5) - 1, 9 - k * 2, 3 - k // 2, 3 - k // 2, WHITE); p.r(30 + q * (19 + k * 4) - 1, 5 - k, 2, 2, YEL)
        slam.append(p)
    low(beat(slam, 134, 70, [0, 1.05, 1.14, 1.23, 1.32], [3, 0, 1, 2, 3]))
    def screen(txt, c, bg):
        p = Pix(104, 15); p.r(0, 0, 104, 15, INK); p.r(1, 1, 102, 13, "#0f3034"); p.r(2, 2, 100, 11, bg); p.t5(52, 4, txt, c, anchor="c"); return p
    low(beat([screen("ravi@example.com", "#9df3ff", "#123b40"), screen("[EMAIL_1]", WHITE, RED2)], 95, 7, [0, 1.05], [0, 1]))
    # --- cache: a light walks the pigeonholes
    fr = []
    for k in range(8):
        p = Pix(W, H); i, j = (0, 2, 4, 5, 3, 1, 0, 3)[k], (0, 1, 0, 2, 3, 2, 3, 1)[k]; x, y = 199 + i * 7 + i // 3, 28 + j * 9
        p.d.rectangle((x - 1, y - 1, x + 6, y + 7), outline=rgb(YEL)); p.r(x, y, 6, 1, YEL); fr.append(p)
    fr.append(Pix(W, H))
    low(beat(fr, 0, 0, [0] + [.75 + .13 * i for i in range(8)] + [1.85], [8] + list(range(8)) + [8]))
    # --- budget: hold coins, then hand back the change
    ang = [200, 150, 110, 70, 95, 120, 150, 180]; nd = []
    for a in ang:
        p = Pix(27, 27); q = math.radians(a); p.l(13, 15, 13 + round(math.cos(q) * 9), 15 - round(math.sin(q) * 9), RED, 2); p.r(12, 14, 3, 3, INK); nd.append(p)
    low(beat(nd, 261, 32, [0, .85, 1.0, 1.15, 1.6, 1.7, 1.8, 2.0], list(range(8))))
    coin = Pix(7, 7); coin.o(3, 3, 3, 3, INK); coin.o(3, 3, 2, 2, YEL); coin.p(2, 2, WHITE); coin.p(4, 4, YEL2)
    slot = lambda f: f'<svg x="256" y="58" width="60" height="26" viewBox="0 0 60 26">{f}</svg>'
    fly = ""
    for i in range(3):
        t0 = .8 + i * .14
        fly += s.fade(s.move(s.img(coin), BEAT, [(0, 12, 12, "hold"), (t0, 12 + i * 2, 12, 5), (t0 + .22, 12 + i * 4, -8, "hold")]), BEAT, [(0, 0), (t0, 1), (t0 + .24, 0)])
    low(slot(fly))
    low(s.fade(s.move(s.img(coin), BEAT, [(0, 286, 56, "hold"), (1.62, 286, 56, 4), (1.8, 293, 48, 4), (2.02, 299, 62, 2), (2.1, 302, 58, 2), (2.2, 304, 75, "hold")]), BEAT, [(0, 0), (1.62, 1), (2.38, 0)]))
    # --- sent: sucked up the tube
    s.add(f'<svg x="{SEND - 10}" y="0" width="21" height="108" viewBox="0 0 21 108">' + s.move(s.img(capsule(RED, 14)), BEAT, [(0, 6, -20, "hold"), (1.0, 6, 90, 24), (1.7, 6, -18, "hold")]) + "</svg>")
    # plates
    lab = Pix(W, H)
    plate(lab, 109, 54, "key"); plate(lab, 165, 24, "hide"); plate(lab, 218, 12, "cache"); plate(lab, 274, 12, "budget"); plate(lab, 362, 8, "breaker")
    # --- the breaker: five misses, then it switches over
    b = Pix(W, H)
    b.r(342, 20, 68, 40, INK); b.r(343, 21, 66, 38, "#34505c"); b.r(343, 21, 66, 2, ST3); b.r(343, 57, 66, 2, "#24383f")
    for i in range(5): b.o(352 + i * 12, 28, 4, 4, INK); b.o(352 + i * 12, 28, 3, 3, "#5a2a2e")
    b.t(346, 48, "Groq", WHITE); b.t(407, 48, "backup", WHITE, anchor="r"); b.r(366, 44, 20, 6, INK); b.r(367, 45, 18, 4, ST2)
    low(s.img(b), s.img(lab))
    miss = [Pix(68, 14) for _ in range(6)]
    for k in range(6):
        for i in range(k): miss[k].put(lamp(RED), 4 + i * 12, 2)
    low(s.strip(miss, 342, 20, TRIP, [0, 1.0, 1.9, 2.8, 3.7, 4.6, 9.6], [0, 1, 2, 3, 4, 5, 0]))
    lev = []
    for a in (145, 120, 90, 60, 35):
        p = Pix(44, 24); q = math.radians(a); x1, y1 = 22 + math.cos(q) * 14, 20 - math.sin(q) * 14
        p.l(22, 20, round(x1), round(y1), INK, 5); p.l(22, 20, round(x1), round(y1), ST1, 2); p.o(x1, y1, 4, 4, INK); p.o(x1, y1, 3, 3, RED if a > 90 else GREEN); p.p(round(x1) - 1, round(y1) - 1, WHITE); lev.append(p)
    low(s.strip(lev, 354, 26, TRIP, [0, 4.8, 4.86, 4.92, 4.98, 9.6, 9.7, 9.8, 9.9], [0, 1, 2, 3, 4, 3, 2, 1, 0]))
    ops = []
    for k in range(5):
        p = Pix(34, 34)
        robot(p, 11, 12, BLUE, left=[(-3, 3), (-3, 3), (-3, -6), (-2, -8), (-3, 3)][k], right=[(2, 4), (2, 4), (3, -6), (2, -8), (3, 1)][k], blink=k == 1, hat="phones", mood="sad" if k == 2 else "ok" if k == 3 else None); ops.append(p)
    low(s.strip(ops, 360, 73, TRIP, [0, .7, .85, 2.4, 2.55, 4.4, 4.8, 6.4, 7.6, 7.75, 9.4, 10, 11.2, 11.35], [0, 1, 0, 1, 0, 2, 3, 0, 1, 0, 4, 0, 1, 0]))
    hands = []
    for k in range(12):
        p = Pix(25, 25); p.o(12, 12, 11, 11, INK); p.o(12, 12, 10, 10, YEL2); p.o(12, 12, 8, 8, WHITE)
        for a in range(0, 360, 30): q = math.radians(a); p.p(round(12 + 7 * math.cos(q)), round(12 + 7 * math.sin(q)), INK)
        p.l(12, 12, 12, 7, INK); p.l(12, 12, 15, 13, INK); q = math.radians(k * 30 - 90); p.l(12, 12, round(12 + 6 * math.cos(q)), round(12 + 6 * math.sin(q)), RED); p.p(12, 12, INK); hands.append(p)
    s.add(s.strip(hands, 382, 6, 12))
    steam = []
    for k in range(6):
        p = Pix(12, 14)
        for y in range(12): 
            if (y + k * 2) % 12 < 8: p.p(6 + round(1.6 * math.sin((y + k * 2) / 2)), y, (255, 246, 220, 60 + y * 12))
        steam.append(p)
    low(s.strip(steam, 391, 60, 1.2))
    # floor plate
    s.add(s.img(sign("Switchboard", "#c8402f", "3", 21), 4, 6))
    return s


ALT = ("Third floor, Switchboard: letters ride a belt through the gateway. One machine checks the key, a press covers the email address, "
       "a clerk looks for a saved reply, a meter holds the budget, and a tube sends the letter up. A breaker flips to the backup after five misses.")
