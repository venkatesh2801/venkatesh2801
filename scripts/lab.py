"""Second floor: the Molecule Insight lab. The molecule is bisphenol A in its real 3D shape."""
import json, random
from common import *

H, FLOOR = 148, 125
T = 10                              # seconds: swap an atom, look, undo
SWAP, UNDO = 4.0, 9.0
TURN = 5.0                          # one rotation
N = 40                              # frames per rotation
MOL = json.loads((HERE / "molecule.json").read_text())
CX, CY, SC = 134, 81, 11.4          # where the molecule floats, pixels per angstrom
FIXED = 5.0                         # the leak is closed at this second
LOOK = {"C": ("#4fb8ae", 5), "O": ("#ee6a35", 6.5), "N": ("#6f8ff0", 6.5), "H": ("#f4f1e4", 3)}


def ball(p, x, y, r, c):
    p.o(x, y, r + 1, r + 1, INK); p.o(x, y, r, r, mix(c, INK, .32)); p.o(x - .6, y - .6, r - 1, r - 1, c)
    if r > 3: p.o(x - r * .35, y - r * .4, r * .32, r * .32, mix(c, WHITE, .6)); p.p(round(x - r * .45), round(y - r * .5), WHITE)
    else: p.p(round(x) - 1, round(y) - 1, WHITE)


def molecule(k, amine):
    """Frame k of one turn. White dots run along the bonds: messages passing between atoms."""
    p = Pix(144, 72); a = 2 * math.pi * k / N; tilt = .16
    pts = []
    for el, x, y, z in MOL["atoms"]:
        X, Z = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
        Y, Z = y * math.cos(tilt) - Z * math.sin(tilt), y * math.sin(tilt) + Z * math.cos(tilt)
        pts.append((72 + X * SC, 36 - Y * SC, Z, el))
    todo = []
    for i, (x, y, z, el) in enumerate(pts):
        if amine and i == 14: el = "N"
        c, r = LOOK[el]; r = r + (z > 1.6) - (z < -1.6)
        todo.append((z, 1, (x, y, r, mix(c, "#14263f", max(0, min(.45, -z * .11))))))
    for n, (i, j, order) in enumerate(MOL["bonds"]):
        (x0, y0, z0, _), (x1, y1, z1, _) = pts[i], pts[j]; z = min(z0, z1) - .05
        todo.append((z, 0, (x0, y0, x1, y1, order, n, z)))
    if amine:                       # the second hydrogen of NH2
        (nx, ny, nz, _), (hx, hy, _, _), (cx, cy, _, _) = pts[14], pts[18], pts[13]
        ux, uy = nx - cx, ny - cy; d = ((hx - nx), (hy - ny)); m = (d[0] * ux + d[1] * uy) / (ux * ux + uy * uy + 1e-6)
        ex, ey = nx + 2 * m * ux - d[0], ny + 2 * m * uy - d[1]
        todo.append((nz - .2, 0, (nx, ny, ex, ey, 1, 0, nz))); todo.append((nz - .1, 1, (ex, ey, 3, LOOK["H"][0])))
    for z, kind, q in sorted(todo, key=lambda t: (t[0], t[1])):
        if kind: ball(p, *q)
        else:
            x0, y0, x1, y1, order, n, zz = q; f = max(0, min(.5, -zz * .12))
            p.l(round(x0), round(y0), round(x1), round(y1), INK, 5); p.l(round(x0), round(y0), round(x1), round(y1), mix("#9fb6c4", "#14263f", f), 3)
            if order == 2: p.l(round(x0), round(y0), round(x1), round(y1), mix("#5d7a8d", "#14263f", f), 1)
            u = ((k + n * 3) % 8) / 8; p.r(round(x0 + (x1 - x0) * u) - 1, round(y0 + (y1 - y0) * u) - 1, 2, 2, WHITE)
    return p


def room():
    p = Pix(W, H)
    p.g(0, 0, W, 60, ["#9fcfbf", MINT2, MINT]); p.r(0, 56, W, 3, INK); p.r(0, 56, W, 2, "#e9796b")
    p.g(0, 59, W, FLOOR - 59, ["#f3f7e6", "#dcebd6"])
    for y in range(59, FLOOR, 9):
        p.r(0, y, W, 1, "#b9d6c4")
        for x in range((y // 9 % 2) * 7, W, 14): p.r(x, y, 1, 9, "#b9d6c4")
    p.r(0, 0, W, 5, SLAB3); p.r(0, 4, W, 1, INK)
    for x in range(0, W, 12):
        for i, (y, h) in enumerate(((FLOOR, 3), (FLOOR + 3, 4), (FLOOR + 7, 5))): p.r(x, y, 12, h, "#4d7f8e" if (x // 12 + i) % 2 else "#e6efe6")
    p.r(0, FLOOR, W, 1, INK)
    slab(p, H - 12, 12, holes=(UP,))
    tube(p, UP, 0, H); ringed(p, UP, (16, 70, 122))
    # the viewing screen
    p.r(46, 38, 176, 84, INK); p.r(47, 39, 174, 82, ST3); p.r(47, 39, 174, 3, ST1); p.r(51, 43, 166, 75, INK); p.g(52, 44, 164, 73, ["#1c3a58", "#14263f", "#0f1c33"])
    for y in range(48, 114, 8):
        for x in range(56, 214, 8): p.p(x, y, "#2f5273")
    for x in (60, 206): p.r(x - 4, 122, 9, 3, INK)
    # numbers panel
    p.r(229, 8, 101, 54, INK); p.r(230, 9, 99, 52, "#24405c"); p.r(230, 9, 99, 2, "#4f7ea3")
    for i, n in enumerate(("solubility", "lipophilicity", "hydration", "toxicity")):
        p.r(232, 12 + i * 12, 95, 11, "#182c44"); p.t5(234, 14 + i * 12, n, "#a9c9dd")
    # bench
    p.r(226, 106, 102, 6, INK); p.r(227, 107, 100, 3, CREAM); p.r(227, 110, 100, 1, SAND)
    p.r(229, 112, 96, 13, INK); p.r(230, 112, 94, 12, "#5f9fae")
    for x in (230, 261, 292): p.r(x + 1, 114, 29, 9, "#4d8797"); p.r(x + 13, 117, 6, 2, YEL)
    # tanks
    p.r(352, 40, 54, 25, INK); p.r(353, 41, 52, 23, "#d8eef2"); p.r(350, 37, 58, 4, INK); p.r(351, 38, 56, 2, ST2)
    p.r(375, 65, 8, 17, INK); p.r(376, 65, 6, 16, ST2); p.r(377, 65, 2, 16, ST1)
    for a, b in ((350, 372), (386, 411)): p.r(a, 88, b - a, 3, INK)
    p.r(350, 90, 61, 30, INK); p.r(351, 91, 59, 28, "#f6efd6"); p.r(373, 88, 12, 3, "#f6efd6"); p.r(352, 120, 6, 5, INK); p.r(403, 120, 6, 5, INK)
    return p


def liquid(w, h, c, n, seed, level=.75, fr=8):
    """Sloshing tank with little molecules drifting in it."""
    out, rng = [], random.Random(seed); dots = [(rng.uniform(4, w - 5), rng.uniform(h * (1 - level) + 5, h - 5), rng.random() * 6.3) for _ in range(n)]
    for k in range(fr):
        p = Pix(w, h); q = 2 * math.pi * k / fr
        for x in range(w):
            top = round(h * (1 - level) + 1.2 * math.sin(x / 6 + q)); p.r(x, top, 1, h - top, c); p.r(x, top, 1, 1, mix(c, WHITE, .6)); p.r(x, h - 3, 1, 3, mix(c, INK, .18))
        for x, y, ph in dots:
            X, Y = round(x + 1.5 * math.sin(q + ph)), round(y + 1.2 * math.cos(q + ph))
            p.r(X, Y, 2, 2, INK); p.r(X + 3, Y + 1, 2, 2, INK); p.p(X + 2, Y + 1, INK); p.p(X, Y, WHITE)
        out.append(p)
    return out


def build(still=False, at=2.0):
    s = Scene(W, H, still, at); s.add(s.img(room()))
    # --- rotating molecule, with an oxygen swapped for a nitrogen half way
    f0, f1 = [molecule(k, False) for k in range(N)], [molecule(k, True) for k in range(N)]
    step = TURN / N; st, od = [], []
    for i in range(int(T / step)):
        t = i * step; st.append(t); od.append((i - 32) % N + (N if SWAP <= t + 1e-6 < UNDO else 0))
    s.add(s.strip(f0 + f1, CX - 72, CY - 36, T, st, od))
    scan = Pix(164, 3); scan.r(0, 1, 164, 1, (140, 220, 240, 70)); scan.r(0, 0, 164, 1, (140, 220, 240, 30))
    s.add('<svg x="52" y="44" width="164" height="73" viewBox="0 0 164 73">' + s.move(s.img(scan), 3.2, [(0, 0, 72, 36), (3.2, 0, -3)]) + "</svg>")
    # --- the claw
    oxygen = MOL["atoms"][14]
    ox, oy = round(CX + oxygen[1] * SC), round(CY - oxygen[2] * SC * math.cos(.16))
    def claw(open_):
        p = Pix(30, 130); p.r(12, 0, 6, 108, INK); p.r(13, 0, 4, 108, ST2); p.r(14, 0, 1, 108, WHITE)
        for y in range(10, 104, 12): p.r(13, y, 4, 1, ST4)
        p.r(8, 104, 14, 8, INK); p.r(9, 105, 12, 6, YEL); p.r(9, 105, 12, 2, WHITE); w = 9 if open_ else 6
        for q in (-1, 1):
            p.l(15 + q * 5, 111, 15 + q * w, 117, INK, 4); p.l(15 + q * 5, 111, 15 + q * w, 117, ST1, 2); p.l(15 + q * w, 117, 15 + q * (w - 4), 123, INK, 4); p.l(15 + q * w, 117, 15 + q * (w - 4), 123, ST1, 2)
        return p
    y1 = oy - 118; up = -106
    st = [0, SWAP - .25, SWAP + .3, UNDO - .25, UNDO + .3]
    s.add(f'<svg x="0" y="9" width="{W}" height="{H - 9}" viewBox="0 9 {W} {H - 9}">' + s.move(s.strip([claw(True), claw(False)], 0, 0, T, st, [0, 1, 0, 1, 0]), T,
          [(0, 160, up, "hold"), (SWAP - 1.6, 160, up, 6), (SWAP - 1.2, ox - 15, up, 14), (SWAP - .4, ox - 15, y1, "hold"), (SWAP + .4, ox - 15, y1, 14), (SWAP + 1.1, ox - 15, up, 6), (SWAP + 1.5, 118, up, "hold"),
           (UNDO - 1.6, 118, up, 10), (UNDO - 1.1, ox - 15, up, 14), (UNDO - .4, ox - 15, y1, "hold"), (UNDO + .3, ox - 15, y1, 10), (UNDO + .75, ox - 15, up, 4), (T - .05, 160, up, "hold")]) + "</svg>")
    pop = []
    for k in range(5):
        p = Pix(50, 50)
        if k < 4:
            for a in range(0, 360, 45):
                q = math.radians(a + 20); r0, r1 = 7 + k * 4, 10 + k * 4
                p.l(round(25 + math.cos(q) * r0), round(25 + math.sin(q) * r0), round(25 + math.cos(q) * r1), round(25 + math.sin(q) * r1), (WHITE, YEL, YEL, ORANGE)[k], 2)
        pop.append(p)
    s.add(s.strip(pop, ox - 25, oy - 25, T, [0, SWAP, SWAP + .08, SWAP + .16, SWAP + .24, SWAP + .32, UNDO, UNDO + .08, UNDO + .16, UNDO + .24, UNDO + .32], [4, 0, 1, 2, 3, 4, 0, 1, 2, 3, 4]))
    # --- the four answers, as the app gives them for these two molecules
    def nums(v, c):
        p = Pix(W, H)
        for i, n in enumerate(v): p.t5(325, 14 + i * 12, n, c[i], anchor="r")
        return p
    A, B = ("-3.68", "3.41", "-7.3", "3/12"), ("-4.15", "3.07", "-6.9", "3/12"); y4, hot = [YEL] * 4, [WHITE] * 3 + [YEL]
    s.add(s.strip([nums(A, y4), nums(B, y4), nums(A, hot), nums(B, hot)], 0, 0, T,
                  [0, SWAP, SWAP + .15, SWAP + .3, SWAP + .45, SWAP + .6, UNDO, UNDO + .15, UNDO + .3, UNDO + .45], [0, 3, 1, 3, 1, 1, 2, 0, 2, 0]))
    flash = Pix(97, 36)
    for i in range(3): flash.d.rectangle((0, i * 12, 95, i * 12 + 11), outline=rgb(ORANGE))
    s.add(s.fade(s.img(flash, 231, 11), T, [(0, 0), (SWAP, 1), (SWAP + 1.1, 0), (UNDO, 1), (UNDO + .8, 0)]))
    # --- glassware
    glass = []
    for k in range(8):
        p = Pix(122, 44); q = 2 * math.pi * k / 8
        # conical flask
        p.poly([(16, 14), (22, 14), (22, 22), (33, 41), (5, 41), (16, 22)], INK); p.poly([(17, 15), (21, 15), (21, 23), (31, 40), (7, 40), (17, 23)], "#e4f5f2")
        for x in range(8, 31):
            top = 30 + round(1.1 * math.sin(x / 3 + q)); hw = (40 - 23) and (top - 23) / 17 * 12 + 2
            if abs(x - 19) <= hw + 6: 
                lo = max(top, 23 + round((abs(x - 19) - 2) * 17 / 12)); p.r(x, lo, 1, 40 - lo + 1, ORANGE); p.p(x, lo, "#ffc58a")
        for i in range(3): p.p(15 + i * 4, 38 - (k + i * 3) % 8, WHITE)
        p.r(14, 12, 10, 3, INK); p.r(15, 13, 8, 1, WHITE)
        # round flask over a flame
        p.r(47, 6, 6, 14, INK); p.r(48, 7, 4, 13, "#e4f5f2"); p.r(45, 4, 10, 3, INK); p.r(46, 5, 8, 1, WHITE)
        p.o(50, 25, 10, 9, INK); p.o(50, 25, 9, 8, "#e4f5f2"); p.d.chord((41, 17, 59, 33), 8, 172, fill=rgb("#8d6fd1")); p.r(43, 26, 15, 1, "#c3adf2")
        for i in range(4): p.p(45 + (i * 5 + k) % 12, 31 - (k * 2 + i * 3) % 7, WHITE)
        p.r(41, 34, 2, 8, INK); p.r(58, 34, 2, 8, INK); p.r(40, 34, 21, 1, INK)
        fh = 3 + (k * 5 % 3); p.poly([(47, 41), (50, 41 - fh - 1), (53, 41)], ORANGE); p.p(50, 40, YEL); p.p(50, 39, YEL)
        # test tubes
        p.r(70, 30, 30, 3, INK); p.r(71, 31, 28, 1, WOOD); p.r(70, 40, 30, 2, INK); p.r(70, 30, 2, 12, INK); p.r(98, 30, 2, 12, INK)
        for i, c in enumerate((RED, GREEN, BLUE2, YEL2)):
            x = 74 + i * 6; lv = 31 + round(1.5 * math.sin(q + i * 1.6)); p.r(x, 22, 5, 18, INK); p.r(x + 1, 22, 3, 17, "#e4f5f2"); p.r(x + 1, lv, 3, 39 - lv, c); p.r(x + 1, lv, 3, 1, mix(c, WHITE, .5))
        glass.append(p)
    s.add(s.strip(glass, 226, 65, 1.0))
    # --- test data leaking into the training data
    s.add(s.strip(liquid(52, 23, "#63bfe0", 7, 2, .78), 353, 41, 1.6), s.strip(liquid(59, 28, "#f3bf3f", 6, 5, .7), 351, 91, 1.9))
    lab = Pix(W, H)
    for x, y, n in ((379, 48, "test"), (380, 104, "train")): w = w5(n, True) + 8; lab.r(x - w // 2, y, w, 12, INK); lab.r(x - w // 2 + 1, y + 1, w - 2, 10, WHITE); lab.t5(x + 1, y + 2, n, INK, True, "c")
    s.add(s.img(lab))
    lab = Pix(W, H); s.add(s.img(lab))
    drip = Pix(4, 6); drip.poly([(1, 0), (3, 3), (2, 5), (0, 5), (0, 3)], "#2f8fb8"); drip.p(1, 3, WHITE)
    fall = "".join(s.move(s.img(drip), .7, [(0, 377, 82, 5), (.5, 377, 96, "hold"), (.7, 377, 200, "hold")], delay=-i * .35) for i in range(2))
    s.add(s.fade(fall, T, [(0, 1), (FIXED, 0), (T - .3, 1)]))
    ripple = []
    for k in range(4):
        p = Pix(22, 5)
        if k < 3: p.r(9 - k * 3, 2, 3, 1, "#fff0b8"); p.r(12 + k * 3, 2, 3, 1, "#fff0b8")
        ripple.append(p)
    s.add(s.fade(s.strip(ripple, 368, 98, .35), T, [(0, 1), (FIXED, 0), (T - .3, 1)]))
    wheel = []
    for k in range(4):
        p = Pix(19, 19); p.o(9, 9, 8, 8, INK); p.o(9, 9, 7, 7, RED); p.o(9, 9, 4, 4, INK)
        for a in range(3): q = math.radians(a * 60 + k * 15); p.l(round(9 - 7 * math.cos(q)), round(9 - 7 * math.sin(q)), round(9 + 7 * math.cos(q)), round(9 + 7 * math.sin(q)), RED2)
        p.o(9, 9, 2, 2, YEL); wheel.append(p)
    spin = [0] + [FIXED - .9 + i * .1 for i in range(9)] + [T - .5 + i * .1 for i in range(4)]
    s.add(s.strip(wheel, 370, 63, T, spin, [0, 1, 2, 3, 0, 1, 2, 3, 0, 1, 0, 3, 2, 1]))
    fixer = []
    for k in range(5):
        p = Pix(34, 30); robot(p, 8, 8, "#e79c9c", left=(-2, 4), right=[(4, 1), (5, -3), (5, 2), (3, -7), (4, 1)][k], blink=k == 4, look=1, mood="ok" if k == 3 else None)
        if k < 3: p.l(8 + 10 + (4, 5, 5)[k], 17 + (1, -3, 2)[k], 8 + 10 + (4, 5, 5)[k] + 7, 17 + (1, -3, 2)[k] - 1, INK, 3); p.l(8 + 10 + (4, 5, 5)[k], 17 + (1, -3, 2)[k], 8 + 10 + (4, 5, 5)[k] + 7, 17 + (1, -3, 2)[k] - 1, ST1)
        fixer.append(p)
    ladder = Pix(W, H); ladder.r(331, 80, 2, 45, INK); ladder.r(346, 80, 2, 45, INK)
    for y in range(80, 124, 8): ladder.r(331, y, 17, 3, INK); ladder.r(332, y + 1, 15, 1, WOOD)
    s.add(s.img(ladder)); st = [0, 1.6, 1.75, 3.1] + [FIXED - .9 + i * .15 for i in range(6)] + [FIXED, FIXED + 1.4, 8, 8.15]
    s.add(s.strip(fixer, 325, 55, T, st, [0, 4, 0, 0, 1, 2, 1, 2, 1, 2, 3, 0, 4, 0]))
    def err(v, note, c, bg):
        p = Pix(82, 26); p.r(0, 0, 82, 26, INK); p.r(1, 1, 80, 24, "#2a1620"); p.r(2, 2, 78, 22, bg); p.t5(41, 4, "error " + v, c, True, "c"); p.t5(41, 14, note, WHITE, anchor="c"); return p
    s.add(s.strip([err("0.53", "with a leak", "#ffb743", "#2a1620"), err("0.67", "honest", "#9df08a", "#1d3a2a"), err("0.67", "honest", WHITE, GREEN2)], 333, 8, T,
                  [0, FIXED, FIXED + .15, FIXED + .3, FIXED + .45, T - .3], [0, 2, 1, 2, 1, 0]))
    # --- capsule going up, floor plate, the operator
    s.add(f'<svg x="{UP - 6}" y="0" width="13" height="{H}" viewBox="0 0 13 {H}">' + s.move(s.img(capsule(BLUE, 12)), 2.4, [(0, 2, H, 44), (1.5, 2, -14, "hold")]) + "</svg>")
    boss = []
    for k in range(4):
        p = Pix(30, 34); q = (0, -1, 1, 0)[k]
        robot(p, 8, 13, "#8d6fd1", left=(2, 3 + (q > 0)), right=(-2, 3 + (q < 0)), blink=k == 3, look=-1, hat="bun")
        p.r(9, 23, 10, 6, INK); p.r(10, 24, 8, 4, ST2); p.r(10, 24, 8, 1, ST1); p.r((12, 11, 15, 12)[k], 25, 2, 2, RED); p.p(16, 26, GREEN); p.r(18, 17, 1, 7, INK); p.p(18, 16, YEL)
        boss.append(p)
    st = [0, 1.2, 1.35] + [SWAP - 1.6 + i * .2 for i in range(9)] + [SWAP + .5, 6.4, 6.55] + [UNDO - 1.6 + i * .2 for i in range(8)]
    od = [0, 3, 0] + [1, 2, 1, 0, 2, 1, 2, 0, 1] + [0, 3, 0] + [2, 1, 0, 1, 2, 0, 1, 2]
    s.add(s.strip(boss, 200, 91, T, st, od))
    s.add(s.img(sign("Molecule Insight", "#2f6fa6", "2", 21), 31, 6))
    return s


ALT = ("Second floor, Molecule Insight: a lab where bisphenol A turns in 3D while messages run along its bonds. A claw swaps an OH for NH2 and the four predictions change. "
       "Next to it, test data leaks into the training tank; when a robot closes the valve, the error goes from 0.53 to an honest 0.67.")
