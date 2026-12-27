"""Eight boxes around one king, cut open lengthwise. Units are feet, the head is on the left, y = 0 is the chamber floor."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, cl, eo, mix, ss

ID = 'tutankhamun'
TOPIC = 'Tutankhamun'
TITLE = 'King Tut Was Buried Inside 8 Boxes'
ABOUT = ('Four golden shrines, a stone sarcophagus and three coffins, one inside the other. This cutaway goes through every layer '
         'around Tutankhamun, down to 243 pounds of solid gold. Sizes of the inner shrines are approximate.')
TAGS = ['Tutankhamun', 'King Tut', 'Ancient Egypt', 'Howard Carter', 'Archaeology']
SOURCES = [
    ('Four gilded shrines, sarcophagus, three coffins, innermost solid gold, 242.9 lb', 'https://bac-lac.wayback.archive-it.org/web/20071116082331/http://www.warmuseum.ca/civil/egypt/egtut03e.html'),
    ('Outer shrine 502 x 334 cm at the base, 298 cm high', 'https://tutankhamun.griffith.ox.ac.uk/scientific-notes/taa-i324-first-outermost-sepulchral-shrine/taa-i3245'),
    ('Tomb robbed twice, seals of the second shrine unbroken, mummy reached on October 28, 1925', 'https://wikipedia.com/wiki/Tutankhamun%27s_mummy'),
    ('Mask 21 inches, 22 pounds', 'https://www.livescience.com/king-tut-treasures-ancient-egypt'),
    ('About 18 years old at death', 'https://tutankhamun.griffith.ox.ac.uk/sites/default/files/2026-03/Carter_The_Tomb_of_Tut.ankh_.amen_Volume_II.pdf'),
]
LINES = [
    ('King Tut was buried|inside *eight boxes.*', None, .30),
    ('Box one: a *golden* shrine,|over *sixteen feet* long.', None, .28),
    ('Inside it, *another one.*|And another. *And another.*', None, .30),
    ('Robbers got into the tomb *twice.*', None, .24),
    ('But they never broke *this seal.*', None, .30),
    ('Box five: *solid stone.*', None, .26),
    ('Six and seven:|*coffins* covered in gold.', None, .28),
    ('But number *eight...*|is gold *all the way through.*', None, .28),
    ('*Two hundred forty-three pounds* of it.', None, .28),
    ('And under the lid,|the most famous *mask* on Earth.', None, .30),
    ('Under all that:|a king who died at about *eighteen.*', None, .28),
    ('That is why...', None, .08),
]
# half length, height above the floor, wall, roof style; four shrines
SHRINES = [(8.23, 9.78, .22, 'double'), (6.2, 7.4, .20, 'slope'), (5.6, 6.9, .18, 'slope'), (4.95, 6.2, .16, 'round')]
STONE = (4.5, 4.86, .55)
COFFINS = [(3.67, 1.72, '#c9912e'), (3.34, 1.42, '#e0a83c'), (3.08, 1.14, '#ffc93a')]     # half length, half height
BASE = 2.62                                                    # axis of the coffins


def gold(p, x0, x1, k=1.):
    return p.shade(x0, 9, x1, 0, [(0, (.98 * k, .80 * k, .36 * k)), (.35, (.80 * k, .56 * k, .16 * k)), (.6, (1.0 * k, .86 * k, .46 * k)), (1, (.52 * k, .33 * k, .08 * k))])


def outline(n):
    a, h, w, style = SHRINES[n]
    if style == 'double':
        top = [(-a, h * .82), (-a, h * .92), (-a * .55, h), (0, h * .90), (a * .55, h), (a, h * .92), (a, h * .82)]
    elif style == 'slope':
        top = [(-a, h * .86), (-a * .92, h * .97), (-a * .70, h), (a, h * .86)]
    else:
        top = [(a * math.cos(t), h * .84 + h * .16 * math.sin(t)) for t in np.linspace(math.pi, 0, 20)]
    return [(-a, 0)] + top + [(a, 0)]


def inset(pts, w):
    return [(x - math.copysign(w, x) if abs(x) > w else x, max(w * .6, y - w)) if y > 0 else (x - math.copysign(w, x), w * .6) for x, y in pts]


def shrine(p, n, solid):
    pts, w = outline(n), SHRINES[n][2]
    a, h = SHRINES[n][:2]
    if solid:
        p.poly(pts, gold(p, -a, a), edge='#5a3a0c', ew=.05)
        with p.clip(pts):
            if n == 0:                                         # blue faience between gold knots
                for x in np.arange(-a + .5, a, .62):
                    for y in np.arange(.9, h * .74, .62):
                        p.box(x, y, x + .46, y + .46, '#1f6f9a' if int((x + 40) / .62 + y / .62) % 2 else '#2a86b0', r=.08)
                        p.line([(x + .23, y + .06), (x + .23, y + .40)], '#f6d474', .06)
            else:
                r = np.random.default_rng(n)
                for x in np.arange(-a + .3, a, .34):           # columns of small signs, invented, not a real text
                    p.line([(x, .3), (x, h * .8)], '#7a4f12', .018)
                    for y in np.arange(.4, h * .78, .30):
                        k = r.random()
                        if k < .35:
                            p.disc(x + .17, y + .12, .07, None, edge='#6a4410', ew=.03)
                        elif k < .7:
                            p.line([(x + .08, y + .1), (x + .26, y + .1)], '#6a4410', .035)
                        else:
                            p.poly([(x + .1, y), (x + .24, y), (x + .17, y + .2)], '#6a4410')
            p.box(-a, h * .80, a, h * .82, '#5a3a0c')
            p.box(-a, 0, a, .30, '#6a4410')
    else:
        p.poly(pts, gold(p, -a, a), edge='#5a3a0c', ew=.05)
        p.poly(inset(pts, w), '#1a120c')
        p.poly(inset(pts, w), None, edge='#8a6a34', ew=.05)


def coffin_outline(n, lid=True):
    a, b = COFFINS[n][:2]
    pts = []
    for t in np.linspace(0, 1, 60):                            # head left, feet right
        x = -a + 2 * a * t
        head = .62 * math.sqrt(max(0, 1 - ((t - .10) / .10) ** 2)) if t < .10 else .62
        neck = .62 + .12 * math.sin(cl((t - .16) / .10) * math.pi / 2) if t > .16 else head
        body = neck - .26 * cl((t - .35) / .55)
        foot = body + .30 * math.exp(-((t - .955) / .035) ** 2)
        k = foot * (1 if t < .985 else max(0, (1 - t) / .015) ** .5)
        pts.append((x, k))
    up = [(x, BASE + 1.25 * b * k) for x, k in pts]
    down = [(x, BASE - 1.15 * b * min(k, .66)) for x, k in pts[::-1]]
    return up + down


def coffin(p, n, solid):
    a, b, tone = COFFINS[n]
    pts = coffin_outline(n)
    if not solid:
        p.poly(pts, gold(p, -a, a, .95), edge='#5a3a0c', ew=.035)
        q = [(x * (1 - .11 / a * 1.2), BASE + (y - BASE) * (1 - .14 / b)) for x, y in pts]
        p.poly(q, '#1c120b')
        return
    p.poly(pts, gold(p, -a, a, 1.0 if n == 2 else .92), edge='#5a3a0c', ew=.035)
    with p.clip(pts):
        for x in np.arange(-a * .36, a * .9, .20):             # feather pattern
            for y in np.arange(BASE - b, BASE + b, .17):
                p.line([(x, y), (x + .12, y + .06), (x, y + .12)], ['#2a6f94', '#a8402c', '#7a4f12'][int((x * 5) % 3)] if n < 2 else '#a06a14', .032, .8)
        for x in np.arange(-a * .98, -a * .70, .11):           # striped headcloth
            p.line([(x, BASE - .1 * b), (x + .14, BASE + b)], '#24527a', .045)
        p.line([(-a * .36, BASE - b), (-a * .30, BASE + b)], '#24527a', .10)
    face(p, -a * .80, BASE + .60 * b, .26 * b / 1.1)
    p.line([(-a * .30, BASE + .62 * b), (-a * .10, BASE + .9 * b)], '#24527a', .10)      # crook and flail
    p.line([(-a * .30, BASE + .80 * b), (-a * .14, BASE + .98 * b)], '#a8402c', .08)


def face(p, x, y, r):
    """A face in profile, looking up."""
    p.disc(x, y, r * 1.2, '#ffd86a')
    p.poly([(x - .9 * r, y + .9 * r), (x - .5 * r, y + 1.35 * r), (x - .1 * r, y + 1.62 * r), (x + .12 * r, y + 1.2 * r), (x + .42 * r, y + 1.36 * r), (x + .66 * r, y + 1.1 * r), (x + .95 * r, y + 1.15 * r), (x + 1.0 * r, y + .5 * r)], '#ffd86a')
    p.line([(x - .42 * r, y + .88 * r), (x + .02 * r, y + .92 * r)], '#152a44', .16 * r)
    p.line([(x + 1.0 * r, y + 1.1 * r), (x + 2.0 * r, y + 1.5 * r)], '#24527a', .26 * r)


def stone(p, solid):
    a, h, w = STONE
    p.box(-a, .1, a, h - .75, p.shade(0, h, 0, 0, [(0, '#d9b98a'), (1, '#9a7648')]) if solid else '#c9a470', edge='#5e4526', ew=.05)
    p.poly([(-a - .08, h - .75), (a + .08, h - .75), (a * .97, h), (-a * .97, h - .1)], '#b98a78', edge='#5e3a30', ew=.05)
    if solid:
        for x in (-a * .78, a * .78):                          # a winged goddess on each corner, much simplified
            s = -1 if x > 0 else 1
            p.line([(x, .5), (x, 2.4)], '#8a6438', .22)
            p.disc(x, 2.7, .22, '#8a6438')
            for k in range(6):
                p.line([(x, 2.1 - k * .08), (x + s * 2.3, 2.8 - k * .34)], '#8a6438', .07)
        r = np.random.default_rng(2)
        for q in np.arange(-a + .3, a - .2, .3):
            for y in (3.35, 3.65):
                p.line([(q, y), (q + .16 * r.random() + .05, y + .16)], '#7a5630', .04)
    else:
        p.box(-a + w, .1 + w * .8, a - w, h - .75, '#170f0a')
        p.box(-3.3, .55, 3.3, .82, '#7a5230')                   # the low bier


def mummy(p):
    a = 2.78
    pts = []
    for t in np.linspace(0, 1, 40):
        k = .52 * math.sqrt(max(0, 1 - ((t - .1) / .1) ** 2)) if t < .1 else .52 + .1 * math.sin(cl((t - .16) / .1) * 1.57) if t < .4 else .62 - .24 * cl((t - .4) / .5)
        pts.append((-a + 2 * a * t, k * (1 if t < .97 else ((1 - t) / .03) ** .5)))
    p.poly([(x, BASE + .9 * k) for x, k in pts] + [(x, BASE - .75 * k) for x, k in pts[::-1]], p.shade(0, 3.3, 0, 2, [(0, '#efe2c4'), (1, '#a8916a')]), edge='#6a5636', ew=.025)
    for x in np.arange(-a * .55, a * .96, .17):
        p.line([(x, BASE - .5), (x + .12, BASE + .6)], '#8a7450', .02)


@functools.lru_cache(None)
def layer(n, solid):
    """n: 0-3 shrines, 4 stone, 5-7 coffins, 8 the mummy."""
    def paint(p):
        if n < 4:
            shrine(p, n, solid)
        elif n == 4:
            stone(p, solid)
        elif n < 8:
            coffin(p, n - 5, solid)
        else:
            mummy(p)
    x = [8.6, 6.5, 5.9, 5.2, 4.8, 3.9, 3.6, 3.3, 3.0][n]
    y0, y1 = (-.1, 10.1) if n < 4 else (0, 5.1) if n == 4 else (.4, 4.9)
    return Art(-x, y0, x, y1, [110, 130, 140, 150, 160, 190, 210, 230, 240][n], paint, grain=.035)


def room(f):
    f.sky([(-14, '#0a0705'), (0, '#1c130b'), (6, '#5a4423'), (12, '#2b1f10'), (22, '#0a0705')])
    with f.world() as p:
        p.box(-60, -40, 60, 0, p.shade(0, 0, 0, -9, [(0, '#3f2e1a'), (1, '#0c0805')]))
        p.box(-10.5, 0, 10.5, 12, p.shade(-10, 12, 10, 0, [(0, '#c8973c'), (1, '#8a6226')]))
        r = np.random.default_rng(5)
        for a, b, c in r.random((240, 3)):
            p.disc(-10.5 + 21 * a, 12 * b, .03 + .05 * c, '#5a3c14', .5)
        for k in range(9):                                     # painted wall figures, plain
            p.person(-9.6 + k * 2.4, 6.7, 4.2, ('#7a2f1c', '#f0e6cc', '#24527a')[k % 3], arms=.45)
        p.line([(-10.5, 6.5), (10.5, 6.5)], '#5a2a18', .10)
        p.box(-60, 12, 60, 40, '#1a120b')
        p.box(-60, 0, -10.5, 14, '#1a120b')
        p.box(10.5, 0, 60, 14, '#1a120b')


def nest(f, opened, half=None):
    """All layers. `opened` counts how many are already cut open; half=(layer, 0..1) is being opened now."""
    for n in range(9):
        if n < opened:
            f.art(layer(n, False), 0, 0)
        elif half and n == half[0] and half[1] < 1:
            f.art(layer(n, False), 0, 0)
            for m in range(n + 1, 9):
                f.art(layer(m, m < 8), 0, 0)
                break
            a = layer(n, True).box[2]
            f.art(layer(n, True), 0, 0, keep=(mix(-a, a, half[1]), None))
            return
        else:
            f.art(layer(n, True), 0, 0)
            return


def count(f, n):
    f.hud('BOX', f'{n} OF 8')


@functools.lru_cache(None)
def mask():
    """The famous mask, drawn from scratch in our own simple style. Units: inches, 21 high."""
    def paint(p):
        g = lambda k=1.: p.shade(-9, 20, 9, 0, [(0, (.99 * k, .82 * k, .38 * k)), (.45, (.93 * k, .69 * k, .22 * k)), (.6, (1 * k, .90 * k, .55 * k)), (1, (.62 * k, .42 * k, .12 * k))])
        cloth = [(-5.6, 18), (-3.4, 20.4), (0, 21), (3.4, 20.4), (5.6, 18), (7.4, 13), (8.6, 7), (8.2, 3.4), (5.4, 2.4), (-5.4, 2.4), (-8.2, 3.4), (-8.6, 7), (-7.4, 13)]
        p.poly(cloth, g(), edge='#5a3a0c', ew=.14)
        with p.clip(cloth):
            for k in range(30):                                # blue stripes fan out from the brow
                y = 21 - k * .74
                p.line([(-9.5, y - 5.4), (-4.6, y + .2), (0, y + 1.0), (4.6, y + .2), (9.5, y - 5.4)], '#1f4f86', .27)
        p.poly([(-6.2, 6.2), (6.2, 6.2), (8.0, 3.2), (6.4, .4), (0, -.4), (-6.4, .4), (-8.0, 3.2)], g(.95), edge='#5a3a0c', ew=.12)
        for k in range(7):                                     # broad collar
            y = 5.6 - k * .82
            p.line([(-6.6 - .16 * k, y - .8), (0, y - 1.7), (6.6 + .16 * k, y - .8)], ['#1f4f86', '#b5452c', '#2f8f9a'][k % 3], .40)
        f_ = [(-4.5, 14.8), (-3.6, 17), (0, 17.7), (3.6, 17), (4.5, 14.8), (4.4, 11), (3.2, 8), (1.4, 6.5), (0, 6.2), (-1.4, 6.5), (-3.2, 8), (-4.4, 11)]
        p.poly(f_, p.shade(-5, 17, 5, 6, [(0, '#ffe08a'), (.5, '#f4c04a'), (1, '#c98a24')]), edge='#7a4f12', ew=.10)
        for s in (-1, 1):
            p.disc(s * 4.9, 11.8, 1.0, '#f0bc48', edge='#7a4f12', ew=.1, squash=1.5)
            p.line([(s * .9, 14.2), (s * 2.2, 14.9), (s * 3.9, 14.2)], '#173a66', .36)
            p.poly([(s * .8, 12.7), (s * 2.0, 13.5), (s * 3.5, 12.9), (s * 2.1, 12.2)], '#f7f3ea', edge='#10233c', ew=.24)
            p.disc(s * 2.1, 12.85, .58, '#120c0a')
            p.line([(s * 3.4, 12.8), (s * 4.5, 12.5)], '#10233c', .28)
        p.line([(-.35, 13), (-.55, 10.7), (0, 10.3), (.55, 10.7), (.35, 13)], '#b57a20', .14)
        p.poly([(-1.5, 9.1), (-.5, 9.45), (0, 9.3), (.5, 9.45), (1.5, 9.1), (.5, 8.6), (-.5, 8.6)], '#d8952e', edge='#8a5a16', ew=.08)
        p.poly([(-.8, 6.6), (.8, 6.6), (1.05, 1.4), (0, .7), (-1.05, 1.4)], '#1f4f86', edge='#e8b84a', ew=.14)       # beard
        for y in np.arange(1.6, 6.4, .55):
            p.line([(-.8, y), (.8, y + .2)], '#e8b84a', .10)
        p.line([(.55, 17.4), (.7, 19.0), (.2, 20.2)], '#e8b84a', .6)       # cobra
        p.disc(.15, 20.4, .5, '#e8b84a')
        p.poly([(-1.2, 17.5), (-.2, 17.5), (-.5, 19.6), (-1.6, 19.2)], '#e8b84a', edge='#5a3a0c', ew=.08)             # vulture
    return Art(-10, -2, 10, 22.5, 62, paint, grain=.03)


def draw(f):
    i = f.i
    if i in (0, 11):
        f.view(0, 4.6, 60 + (3 * cl(f.t / 3) if i == 0 else 0))
        room(f)
        for n in range(9):
            f.art(layer(n, n == 8), 0, 0)
        with f.world() as p:
            p.lamp(0, 2.6, 7, (1, .78, .30), .35 + .08 * math.sin(f.t * 4))
            p.person(9.4, 0, 5.8, '#20160e', arms=.5, face=-1)
        f.bloom(.6, 175)
        if i == 0:
            f.big(0, '8 BOXES', 330, 230, WHITE, delay=-.3)
            f.big(0, '1 KING', 520, 190, GOLD, delay=-.3)
    elif i == 1:
        f.view(0, 5.0, mix(46, 60, f.k(1, 0, 2)))
        room(f)
        f.art(layer(0, True), 0, 0)
        with f.world() as p:
            p.person(9.45, 0, 5.8, '#20160e', arms=.7, face=-1)
        k = f.k(1, 1.1, .3)
        f.arrow((0, 10.7), (-8.2, 10.7), GOLD, 12, k)
        f.arrow((0, 10.7), (8.2, 10.7), GOLD, 12, k)
        f.label('16.5 FT', 0, 11.4, 150, GOLD, k)
        f.bloom(.5, 180)
        count(f, 1)
    elif i == 2:
        steps = [.15, .95, 1.55]
        k = [f.k(2, d, .55) for d in steps]
        n = sum(v > 0 for v in k)
        f.view(0, 4.2, mix(60, 88, f.k(2, .2, 2.4)))
        room(f)
        nest(f, max(0, n - 1), (max(0, n - 1), k[max(0, n - 1)]) if n else None)
        f.bloom(.5, 180)
        count(f, min(4, 1 + sum(v > .3 for v in k)))
    elif i in (3, 4):
        z = f.track([(3, (52,)), (4, (330,))], .9)[0]
        cx, cy = mix(0, .45, cl((z - 52) / 278)), mix(4.6, 3.4, cl((z - 52) / 278))
        f.view(cx, cy, z)
        room(f)
        f.art(layer(0, False), 0, 0)
        f.art(layer(1, True), 0, 0)
        with f.world() as p:
            p.line([(.45, .4), (.45, 5.9)], '#4a2f0a', .05)     # doors, bolts, rope and clay seal
            for s in (-.2, 1.1):
                p.disc(.45 + (s - .45) * .55, 3.9, .16, None, edge='#5a3a0c', ew=.07)
            for d in range(5):
                p.line([(.12, 3.86 + d * .05), (.78, 3.74 + d * .05)], '#b59a6a', .035)
            p.line([(.45, 3.75), (.40, 3.3)], '#b59a6a', .04)
            p.disc(.40, 3.05, .30, '#8a7a68', edge='#4a4036', ew=.03, squash=1.25)
            for q in range(3):
                p.line([(.26 + q * .13, 2.86), (.30 + q * .13, 3.02)], '#4a4036', .03)
            p.line([(.22, 3.18), (.58, 3.18)], '#4a4036', .04)
            p.disc(.62, 3.2, .04, '#4a4036')
            if i == 3:
                for n, u in enumerate((f.since(3) * 3.4, f.since(3) * 3.4 - 1.4)):
                    p.person(-13 + u, 0, 5.7, '#0c0806', step=math.sin(f.t * 8 + n), arms=.5)
                    p.lamp(-12 + u, 3.6, 5, (1, .7, .3), .8)
        f.bloom(.5, 180)
        f.big(3, 'ROBBED TWICE', 420, 150, RED)
        f.big(4, 'UNBROKEN', 420, 190, GOLD, delay=.5)
    elif i == 5:
        f.view(0, 2.6, mix(84, 104, f.k(5, 0, 1.5)))
        room(f)
        for n in range(4):
            f.art(layer(n, False), 0, 0)
        f.art(layer(4, True), 0, 0)
        f.bloom(.4, 190)
        count(f, 5)
    elif i == 6:
        a, b = f.k(6, .05, .5), f.k(6, 1.0, .5)
        f.view(0, 2.7, mix(104, 124, f.k(6, 0, 2)))
        room(f)
        for n in range(4):
            f.art(layer(n, False), 0, 0)
        if a < 1:
            f.art(layer(4, False), 0, 0)
            f.art(layer(5, True), 0, 0)
            f.art(layer(4, True), 0, 0, keep=(mix(-5, 5, a), None))
        else:
            f.art(layer(4, False), 0, 0)
            f.art(layer(5, b == 0), 0, 0)
            if b > 0:
                f.art(layer(6, True), 0, 0)
                f.art(layer(5, True), 0, 0, keep=(mix(-4, 4, b), None))
        f.bloom(.5, 178)
        count(f, 7 if b > .3 else 6)
    elif i in (7, 8):
        a = f.k(7, .55, .6)
        f.view(0, 2.75, mix(124, 146, f.k(7, .3, 1.4)) if i == 7 else 146)
        room(f)
        for n in range(6):
            f.art(layer(n, False), 0, 0)
        f.art(layer(6, False), 0, 0)
        f.art(layer(7, True), 0, 0, tone=(1, .90, .74))
        if a < 1:
            f.art(layer(6, True), 0, 0, keep=(mix(-3.7, 3.7, a), None))
        r = np.random.default_rng(4)
        x = f.s
        for p_, q, c in r.random((26, 3)):                     # glints
            k = max(0, math.sin(f.t * 3 + c * 20)) ** 12 * a
            sx, sy = f.px(-3 + 6 * p_, 1.8 + 1.7 * q)
            if k > .05:
                x.glow(sx, sy, 60 * k, (1, .95, .7), .9)
                x.dot(sx, sy, 7 * k, WHITE, 1)
        f.bloom(.5, 185)
        if i == 7:
            count(f, 8)
            f.big(7, 'SOLID GOLD', 560, 170, GOLD, delay=1.2)
        else:
            n = int(243 * eo(cl(f.since(8) / 1.3)))
            f.big(8, f'{n} LB', 540, 250, GOLD, 'OF SOLID GOLD')
    elif i == 9:
        k = f.k(9, .35, .6)
        f.view(0, 10.2, mix(26, 38, k) + 1.2 * f.since(9), 860)
        f.sky([(-30, '#060403'), (8, '#3a2508'), (30, '#060403')])
        with f.world() as p:
            for q in range(26):                                # light behind it
                an = q * 2 * math.pi / 26 + f.t * .12
                p.poly([(0, 10), (60 * math.cos(an), 10 + 60 * math.sin(an)), (60 * math.cos(an + .1), 10 + 60 * math.sin(an + .1))], '#ffc94a', .10 * k)
            p.lamp(0, 10, 19, (1, .78, .30), .7 * k)
        f.art(mask(), 0, 0, a=ss(f.since(9) / .3), flash=.6 * max(0, 1 - abs(f.since(9) - 1.6) * 3))
        f.bloom(.6, 178)
    else:
        f.view(0, 2.7, mix(146, 60, f.k(10, .7, 1.8)))
        room(f)
        for n in range(8):
            f.art(layer(n, False), 0, 0)
        f.art(layer(8, True), 0, 0)
        with f.world() as p:
            p.disc(-2.45, BASE + .1, .5, '#f0bc48', squash=.95)
        with f.world() as p:
            face(p, -2.42, BASE + .24, .26)
            if f.z < 110:
                p.person(9.4, 0, 5.8, '#20160e', arms=.3, face=-1)
        f.bloom(.5, 178)
        f.big(10, 'ABOUT 18', 440, 200, GOLD, 'YEARS OLD', delay=1.1)


def cover(f):
    f.view(.3, 4.2, 64, 1200)
    room(f)
    for n in range(9):
        f.art(layer(n, n == 8), 0, 0)
    with f.world() as p:
        p.lamp(0, 2.6, 7, (1, .78, .30), .45)
        face(p, -2.42, BASE + .24, .26)
    f.bloom(.6, 175)
    f.arrow((3.2, -5.0), (.6, 1.4), RED, 34)
    f.s.text('BURIED IN', 540, 300, 240, WHITE, outline=.07, fit=1000)
    f.s.text('8 BOXES', 540, 570, 290, GOLD, outline=.07, fit=1000)


def sound(m):
    m.score('desert')
    m.fx(m.boom(2), 0, .7)
    for n in range(8):
        m.fx(m.ping(62 + 2 * n, .6), .22 + n * .13, .3)
    m.fx(m.boom(1.6), m.at(1) + 1.1, .5)
    for d in (.15, .95, 1.55):
        m.fx(m.whoosh(.8, 250, 5000), m.at(2) + d, .5)
        m.fx(m.knock(90), m.at(2) + d + .5, .8)
    for k in range(6):
        m.fx(m.knock(70), m.at(3) + .2 + k * .28, .35, k / 3 - 1)
    m.fx(m.boom(1.8), m.at(4) + .5, .8)
    m.fx(m.groan(1.4, 70, 60), m.at(5), .9)
    m.fx(m.boom(1.8, 36), m.at(5) + .1, .9)
    m.fx(m.whoosh(.8), m.at(6) + .05, .5)
    m.fx(m.whoosh(.8), m.at(6) + 1.0, .5)
    m.fx(m.whoosh(.9, 300, 7000), m.at(7) + .55, .6)
    for n in range(5):
        m.fx(m.ping(74 + [0, 4, 7, 11, 14][n], 1.6), m.at(7) + 1.2 + n * .07, .3, n / 2.5 - 1)
    for n in range(12):
        m.fx(m.tick(1800 + 60 * n), m.at(8) + n * .1, .22)
    m.fx(m.whoosh(1.2, 200, 6000), m.at(9) + .1, .6)
    m.fx(m.ping(81, 2.6), m.at(9) + .9, .5)
    m.fx(m.boom(2.4, 36), m.at(9) + .5, .8)
    m.fx(m.whoosh(1.8, 200, 3000, False), m.at(10) + .7, .5)
