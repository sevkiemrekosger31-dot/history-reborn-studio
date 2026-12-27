"""Pompeii, hour by hour, in one house cut open. Units are feet, the street is y = 0."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, cl, eo, mix, ss

ID = 'pompeii'
TOPIC = 'Pompeii'
TITLE = "Lava Didn't Kill Pompeii. This Did."
ABOUT = ('Most of us picture rivers of lava. But Pompeii was first buried by stones that fell for about 18 hours, and then hit by something much worse. '
         'Watch it happen to one house, cut open from the street to the roof.')
TAGS = ['Pompeii', 'Vesuvius', 'Ancient Rome', 'Volcano', 'Roman History']
SOURCES = [
    ('1 p.m., 18 hours of pumice up to 9 feet deep, collapsing roofs, the lull, about 15 minutes, about 2,000 dead', 'https://www.history.com/articles/pompeii-eruption-volcano-earthquakes'),
    ('100-miles-per-hour pyroclastic flow, rediscovered in 1748', 'https://www.history.com/topics/ancient-history/pompeii'),
    ('It had nothing to do with lava', 'https://www.scientificamerican.com/blog/rosetta-stones/how-pompeii-perished/'),
]
LINES = [
    ("*Lava* didn't kill Pompeii.|*This* did.", None, .30),
    ('Around *1 p.m.,*|the mountain blows.', 'Around one p m, the mountain blows.', .26),
    ("But it doesn't rain fire.|It rains *stones.*", None, .28),
    ('Light ones, full of *bubbles.*|They just never *stop.*', None, .28),
    ('Hour after hour,|the streets *disappear.*', None, .28),
    ("After *18 hours...*|it's up to *nine feet* deep.", None, .28),
    ('Roofs *cave in*|under the weight.', None, .34),
    ('Then... *silence.*|Some people step back outside.', None, .34),
    ("And that's when *it* comes.|A wall of *burning* ash and gas.", None, .26),
    ('*100 miles an hour.*|Nobody outruns that.', None, .28),
    ("It's over|in about *15 minutes.*", None, .28),
    ('And the city stays buried|for almost *1,700 years.*', None, .28),
    ('So remember...', None, .08),
]
STONE, TILE, PLASTER = '#cbb491', '#b4552f', '#a33524'
OPEN = [(-80, -50), (-9, 9), (40, 80)]                       # street, atrium, garden: open to the sky
ROOFS = [(-51, -29, 25), (-30, -8, 15.5), (8, 41, 15.5)]     # left, right, height of the eaves
FALL_AT = (.10, .55, .95)


def wide(f, dusk=0.):
    """Bay, mountain and town from far away. Here one unit is about 40 feet."""
    f.sky([(-60, '#1c3a4a'), (-1, '#2d6072'), (0, tuple(mix(a, b, dusk) for a, b in zip((.98, .84, .62), (.42, .20, .14)))),
           (120, tuple(mix(a, b, dusk) for a, b in zip((.55, .72, .84), (.16, .10, .11)))), (520, tuple(mix(a, b, dusk) for a, b in zip((.16, .38, .66), (.05, .04, .07))))])
    k = 1 - .6 * dusk
    with f.world() as p:
        p.poly([(-420, 0), (-230, 60), (-90, 150), (-62, 158), (-40, 190), (-20, 184), (0, 192), (22, 186), (60, 130), (200, 44), (420, 0)],
               p.shade(-200, 200, 200, 0, [(0, (.42 * k, .47 * k, .42 * k)), (1, (.16 * k, .22 * k, .20 * k))]))
        for n in range(70):
            x = -330 + n * 9.6
            y = 150 * max(0, 1 - abs(x + 8) / 330) ** 1.4 * (.2 + .7 * ((n * 37) % 17) / 17)
            p.disc(x, y, 5 + n % 4, (.13 * k, .26 * k, .15 * k), .6, squash=.6)


def town(f, y=0., lit=0.):
    with f.world() as p:
        r = np.random.default_rng(5)
        for row in range(4):
            tone = .95 - .22 * row
            for n in range(26):
                x = -190 + n * 15 + 7 * (row % 2) + 4 * r.random()
                h, w = 8 + 9 * r.random(), 11 + 5 * r.random()
                b = y - row * 11
                shade = (.80 * tone * (1 - .55 * lit), .66 * tone * (1 - .62 * lit), .48 * tone * (1 - .68 * lit))
                p.box(x, b - 14, x + w, b + h, shade)
                p.poly([(x - 1, b + h), (x + w + 1, b + h), (x + w / 2, b + h + 4)], (.66 * tone * (1 - .5 * lit), .29 * tone * (1 - .6 * lit), .17 * tone * (1 - .6 * lit)))
                p.box(x + w * .4, b, x + w * .4 + 2, b + 4, '#2a1a14' if r.random() < .6 or not lit else '#ffb45a')
        p.box(-600, y - 900, 600, y - 44, p.shade(0, y - 44, 0, y - 190, [(0, '#3a2c20'), (1, '#120d0a')]))


def column(f, u, seed=2):
    """The eruption column with its umbrella top; u is 0 before, 1 fully grown."""
    r = np.random.default_rng(seed)
    balls = []
    for n, (a, b, c) in enumerate(r.random((150, 3))):
        h = (a + f.t * .06 * (1 + c)) % 1
        if h > u:
            continue
        y = 185 + 430 * h
        w = 14 + 34 * h + 230 * max(0, h - .62) ** 1.25
        balls.append((-8 + (b - .5) * 2 * w, y + 9 * math.sin(n), (13 + 26 * h) * (.7 + .7 * c)))
    f.cloud(sorted(balls, key=lambda q: -abs(q[0] + 8)), '#a99b8f', '#3b322f')
    f.fire(-8, 186, 34, 70 * min(1, u * 3), 22, 11, .95 * min(1, u * 3), seed=5)


def surge(f, front, seed=7, y0=0., slope=True, h=105., scale=1.):
    """The boiling front. Everything left of `front` is inside it; in the wide view it runs down the slope."""
    r = np.random.default_rng(seed)
    balls = []
    for n, (a, b, c) in enumerate(r.random((190, 3))):
        d = a ** 1.5 * 520 * scale
        top = h * (1 - math.exp(-(d + 12 * scale) / (70 * scale)))
        roll = f.t * (1.4 + c) + n
        x = front - d + 7 * scale * math.cos(roll)
        y = y0 + b ** .8 * top + 7 * scale * math.sin(roll)
        balls.append((x, y, (15 + 24 * c + .035 * d / scale) * scale, d))
    balls.sort(key=lambda q: -q[3])
    f.cloud([q[:3] for q in balls], '#a8968a', '#241b19')


@functools.lru_cache(None)
def house():
    def paint(p):
        def room(x0, x1, y0, y1, wall, kind):
            p.box(x0, y0, x1, y1, p.shade(0, y1, 0, y0, [(0, wall), (1, tuple(v * .62 for v in _rgb(wall)))]))
            p.box(x0, y0 + 3.2, x1, y0 + 3.6, '#f0d9a8', .7)
            p.box(x0, y0, x1, y0 + 3.2, '#3a1c16', .45)
            for x in np.arange(x0 + 4, x1 - 3, 7):
                p.line([(x, y0 + 3.6), (x, y1)], '#f0d9a8', .2, .45)
            m = (x0 + x1) / 2
            p.lamp(m, y1 - 3.2, 9, a=.55)
            p.disc(m, y1 - 3.4, .5, '#ffe9b0')
            if kind == 'shop':
                p.box(x0 + 2, y0, x1 - 6, y0 + 3.4, '#d8c4a0')
                for x in np.arange(x0 + 4, x1 - 7, 3.4):
                    p.disc(x, y0 + 3.4, 1.1, '#5a2a18', squash=.5)
                for x in np.arange(x0 + 2, x1 - 2, 3):
                    p.poly([(x, y1 - 5), (x + 1.8, y1 - 5), (x + 1.4, y1 - 2.4), (x + .4, y1 - 2.4)], '#c07a48')
                p.line([(x0 + 1, y1 - 5.1), (x1 - 1, y1 - 5.1)], '#5a3a22', .35)
            elif kind == 'bed':
                p.box(x0 + 2, y0, x0 + 9, y0 + 2, '#6a4326')
                p.box(x0 + 2, y0 + 2, x0 + 9, y0 + 2.9, '#e9dcc0')
            elif kind == 'dine':
                for x in (x0 + 2.5, x1 - 9):
                    p.poly([(x, y0), (x + 6.5, y0), (x + 6.5, y0 + 1.6), (x, y0 + 2.6)], '#7c4a2a')
                p.box(m - 2, y0 + 2.1, m + 2, y0 + 2.6, '#c9a56a')
                p.box(m - .3, y0, m + .3, y0 + 2.1, '#c9a56a')
            elif kind == 'kitchen':
                p.box(x0 + 1.5, y0, x0 + 11, y0 + 3.2, '#8d7a64')
                p.disc(x0 + 5, y0 + 4, 1.2, '#2a2422')
                p.poly([(x1 - 5, y0), (x1 - 2, y0), (x1 - 2.6, y0 + 4), (x1 - 4.4, y0 + 4)], '#b06a3c')

        room(-49, -31, 0, 12, '#c98a4a', 'shop')
        room(-49, -31, 12.8, 24.5, '#8d6a4a', 'bed')
        room(-29, -9, 0, 14.5, PLASTER, 'dine')
        room(9, 25, 0, 14.5, '#2f6a62', 'bed')
        room(26, 40, 0, 14.5, '#b98a3a', 'kitchen')
        p.box(-31, 12, -29, 14.5, STONE)
        p.box(-50, 12, -30, 12.8, '#6a4326')
        for x, h in ((-51, 25), (-31, 25), (-10.2, 15), (8, 15), (24.8, 14.5), (39.6, 15)):
            p.box(x, -1, x + 2.2, h, STONE, edge='#7d6a4c', ew=.15)
            for y in np.arange(.6, h, 1.7):
                p.line([(x, y), (x + 2.2, y)], '#7d6a4c', .12, .7)
        p.box(-80, -40, 80, 0, p.shade(0, 0, 0, -40, [(0, '#6b5138'), (1, '#2b1f17')]))
        p.box(-6, -1.2, 6, 0, '#3f88a8')                       # rainwater pool
        p.box(-80, -.9, -51, 0, '#5a5650')                     # street with stepping stones
        for x in (-70, -64, -58):
            p.box(x, 0, x + 3.4, 1.1, '#8a847a', r=.4)
        for x in (-7.6, 6.4):                                  # columns
            p.box(x, 0, x + 1.4, 14.5, '#e2d3b4')
        for x in (48, 57, 66):
            p.box(x - .3, 0, x + .3, 5, '#5a3a22')
            p.disc(x, 7, 3.4, '#4f7a3c')
            p.disc(x + 1.4, 8.4, 2.2, '#6a9a4c')
        r = np.random.default_rng(2)
        for x, y, s in r.random((60, 3)):
            p.disc(-78 + 156 * x, -2 - 34 * y, .5 + 1.1 * s, '#8a6c4c', .4)
    return Art(-80, -40, 80, 30, 14, paint, grain=.05)


def _rgb(c):
    return tuple(int(c[k:k + 2], 16) / 255 for k in (1, 3, 5))


@functools.lru_cache(None)
def roof(n):
    a, b, y = ROOFS[n]
    w = b - a

    def paint(p):
        up = 4.2 if n == 0 else 0
        top = [(-1.2, 0), (w / 2, 5)] + [(w + 1.2, 0)] if n == 0 else [(-1.2, 3.6 if n == 1 else 0), (w + 1.2, 0 if n == 1 else 3.6)]
        low = [(x, h - 1.1) for x, h in top[::-1]]
        p.poly(top + low, TILE, edge='#5e2a18', ew=.2)
        xs = np.arange(-1, w + 1, 1.5)
        for x in xs:
            h = float(np.interp(x, [q[0] for q in top], [q[1] for q in top]))
            p.disc(x + .7, h + .1, .75, '#c96a40', squash=.6)
        for x in np.arange(1, w, 4):
            h = float(np.interp(x, [q[0] for q in top], [q[1] for q in top]))
            p.box(x, h - 2.3, x + .8, h - 1, '#5a3a22')
    return Art(-3, -4, w + 3, 8, 14, paint)


def hours(f):
    q = f.q
    return float(np.interp(f.t, [q[2][0], q[3][0], q[4][0], q[5][0], q[5][1] - .3], [0, 1.5, 5, 12, 18]))


def depth(f):
    return 9 * (hours(f) / 18) ** .9


def pumice(f, level, extra=0.):
    """Fallen stones in the open places, on the roofs, and inside once the roofs are gone."""
    broken = [f.k(6, d, .3) for d in FALL_AT] if f.i >= 6 else [0, 0, 0]
    r = np.random.default_rng(9)
    with f.world() as p:
        def heap(x0, x1, y0, y1, slump=.5):
            if y1 - y0 < .05:
                return
            top = [(x, y1 + slump * math.sin(x * .9) * .4 + slump * .25 * math.sin(x * 2.3)) for x in np.linspace(x0, x1, 16)]
            p.poly([(x0, y0)] + top + [(x1, y0)], p.shade(0, y1, 0, y0, [(0, '#e8e2d6'), (.3, '#c4bbac'), (1, '#8f8678')]))
            n = int((x1 - x0) * (y1 - y0) * .8)
            for a, b, c in r.random((min(170, n), 3)):
                p.disc(x0 + (x1 - x0) * a, y0 + (y1 - y0) * b, .16 + .26 * c, ['#f4efe4', '#8c8274', '#b0a696'][int(c * 3)], .8)
        for a, b in OPEN:
            heap(a, b, 0, level)
        for n, (a, b, y) in enumerate(ROOFS):
            inner = {0: (-49, -31, 12.8), 1: (-29, -9, 0), 2: (10, 39.6, 0)}[n]
            if broken[n]:
                heap(inner[0], inner[1], inner[2], inner[2] + mix(0, 7.5 if n else 4.5, broken[n]) + extra)
        if extra:
            heap(-49, -31, 0, min(12, extra * .8))
    for n, (a, b, y) in enumerate(ROOFS):
        drop = f.since(6, FALL_AT[n]) if f.i >= 6 else -1
        w = b - a
        if drop <= 0:
            f.art(roof(n), a, y)
            with f.world() as p:                               # load on the tiles
                load = level * .55
                top = [(-1, 0), (w / 2, 5), (w + 1, 0)] if n == 0 else [(-1, 3.6), (w + 1, 0)] if n == 1 else [(-1, 0), (w + 1, 3.6)]
                xs = np.linspace(-1, w + 1, 18)
                hs = np.interp(xs, [t[0] for t in top], [t[1] for t in top])
                bow = [load * math.sin(math.pi * k / 17) ** .4 for k in range(18)]
                if load > .2:
                    p.poly([(a + x, y + h) for x, h in zip(xs, hs)] + [(a + x, y + h + k) for x, h, k in zip(xs[::-1], hs[::-1], bow[::-1])], '#cfc7b8')
        else:
            floor = (13.4, .6, .6)[n]
            fall_to = y - floor - w * .5 * math.sin(math.radians(46)) - 1
            for s in (0, 1):                                   # the roof breaks in the middle and both halves fold in
                fall = min(16 * drop * drop * 1.6, fall_to)
                g = 46 * ss(drop / .45)
                with f.world() as p:
                    x = a + (1 if s == 0 else w - 1)
                    with p.at(x, y - fall, -g if s == 0 else g):
                        q = (0, w * .5) if s == 0 else (-w * .5, 0)
                        p.box(q[0], -1.1, q[1], .6, TILE, edge='#5e2a18', ew=.2)
                        for t in np.arange(q[0], q[1], 1.6):
                            p.disc(t + .8, .7, .7, '#c96a40', squash=.6)


def people(f, mode):
    with f.world() as p:
        dark = '#2a1a18'
        if mode == 'normal':
            p.person(-62, 0, 5.4, dark, step=math.sin(f.t * 7), arms=.2)
            p.person(-36, 0, 5.4, '#5a2a22', arms=.4, face=-1)
            p.person(-17, 0, 5.3, '#e9dcc0', arms=.3)
            p.person(18, 0, 5.4, '#3a2a4a', arms=.1)
            p.person(54, 0, 5.3, dark, arms=.3)
        elif mode == 'shelter':
            p.person(-39, 0, 5.4, '#5a2a22', arms=.9, face=-1)
            p.person(-22, 0, 5.3, '#e9dcc0', arms=.6 + .3 * math.sin(f.t * 5))
            p.person(-17, 0, 4, '#c98a4a', arms=.5)
            p.person(20, 0, 5.4, '#3a2a4a', arms=.8)
            p.person(33, 0, 5.4, '#5a3a22', arms=.5, face=-1)


def closeup(f, sky_dark):
    d = sky_dark
    f.sky([(-60, '#1a120e'), (0, (mix(.95, .16, d), mix(.78, .12, d), mix(.52, .11, d))), (30, (mix(.62, .11, d), mix(.72, .09, d), mix(.78, .10, d))),
           (90, (mix(.28, .05, d), mix(.48, .045, d), mix(.70, .06, d)))])
    with f.world() as p:
        p.box(-300, -300, 300, -39, '#1d1510')


def draw(f):
    i = f.i
    if i in (0, 12, 8, 9):
        late = i in (8, 9)
        if late:
            u = f.since(8)
            f.view(0, mix(118, 66, cl(u / 5)), mix(1.9, 2.7, ss(u / 5)))
            front = -150 + 46 * u
        else:
            f.view(8, 92, 2.35 + (.12 * cl(f.t / 3) if i == 0 else 0))
            front = 24 + (20 * f.t if i == 0 else 0)
        f.shake(4 if front > -60 else 1.5)
        wide(f, 1.)
        column(f, .9)
        r = np.random.default_rng(1)
        surge(f, front, h=150)
        if int(f.t * 7) % 9 == 0:                              # lightning in the cloud
            with f.world() as p:
                x = front - 120 + 60 * r.random()
                p.line([(x, 150), (x + 9, 118), (x - 3, 92), (x + 10, 60)], '#fff1d0', 1.6, .9)
            f.veil('#ffe6c0', .10)
        with f.world() as p:
            p.lamp(front - 60, 10, 150, (1, .36, .10), .40)
        town(f, 0, .55)
        f.bloom(.7, 160)
        if i == 0:
            f.big(0, 'NOT LAVA', 330, 200, RED, delay=-.3)
            f.arrow((70, 165), (30, 118), GOLD, 26, f.k(0, 1.15, .2))
            f.big(0, 'THIS', 500, 190, GOLD, delay=1.15)
        elif late:
            f.hud('NEXT MORNING', '100 MPH', 'ASH AND SUPERHEATED GAS', (1, .62, .22))
    elif i == 1:
        u = cl(f.since(1, .25) / 2.2)
        f.view(-4, mix(110, 220, ss(u)), mix(2.5, 1.35, ss(u)))
        f.shake(5 * u * (1 - .6 * u))
        wide(f, .45 * u)
        column(f, eo(u) if f.since(1, .25) > 0 else 0)
        town(f, 0, .25 * u)
        f.burst(-8, 188, f.q[1][0] + .25, 60, 260, '#ffb067', 3.4, 1.6, gravity=130)
        f.bloom(.5, 180)
        f.hud('MOUNT VESUVIUS, AD 79', '1:00 PM')
    elif i in range(2, 8):
        cx, cy, z = f.track([(2, (-22, 12, 13)), (3, (-54, 9, 22)), (4, (-26, 11, 11.5)), (5, (-53, 6, 21)), (6, (-4, 12, 11)), (7, (-40, 13, 17))], 1.1)
        f.view(cx, cy, z)
        level = depth(f)
        if i == 6:
            f.shake(6 * sum(max(0, 1 - abs(f.since(6, d + .45)) * 3) for d in FALL_AT))
        dark = f.k(2, .2, 2) * .92
        closeup(f, dark)
        if i < 7:
            f.rain(260 if i < 6 else 160, 34, .30, '#e8e0d0', 62, level - 1, -84, 84, .95, slant=-.06)
        f.art(house(), 0, 0, tone=(1 - .30 * dark, 1 - .34 * dark, 1 - .36 * dark))
        if i < 7:
            f.rain(90, 34, .30, '#f4eee0', 62, level, -74, -51, .95, seed=4)
            f.rain(60, 34, .30, '#f4eee0', 62, level, -8, 8, .95, seed=5)
            f.rain(80, 34, .30, '#f4eee0', 62, level, 42, 74, .95, seed=6)
        people(f, 'normal' if i == 2 and f.since(2) < 1 else 'shelter' if i < 7 else '')
        pumice(f, level)
        if i == 6:
            for n, (a, b, y) in enumerate(ROOFS):
                f.puffs((a + b) / 2, 4, 14, 14, b - a, 5, '#b9ac98', .55 * f.k(6, FALL_AT[n] + .2, .2), .7, seed=n + 2)
        if i == 7:
            f.puffs(-30, 8, 26, 16, 90, 7, '#8f8475', .22, .12, seed=3)
            with f.world() as p:                               # out over the stones, lamps in hand
                for n, x in enumerate((-70, -63, -57)):
                    x += 1.6 * f.since(7)
                    y = level + .1
                    p.person(x, y, (5.4, 5.2, 3.6)[n], ('#5a2a22', '#e9dcc0', '#c98a4a')[n], step=.7 * math.sin(f.t * 4 + n), arms=.45)
                    if n < 2:
                        p.lamp(x + 1.9, y + 4, 8, a=.7)
                        p.disc(x + 1.9, y + 4, .35, '#fff0c0')
        f.bloom(.35, 190)
        if i == 3:                                             # one stone, enlarged
            k = f.k(3, .15, .25)
            sx, sy, r = 540, 620, 175 * k
            if k > 0:
                f.s.pill(sx - r * 1.16, sy - r * 1.16, r * 2.32, r * 2.32, (.02, .02, .04), .6, r * 1.16)
                g = np.random.default_rng(4)
                pts = [(sx + r * (.86 + .14 * math.sin(a * 5) * math.cos(a * 3)) * math.cos(a), sy + r * (.80 + .1 * math.sin(a * 4)) * math.sin(a)) for a in np.linspace(0, 6.28, 40)]
                f.s.poly(pts, (.90, .87, .80))
                for a, b, c in g.random((60, 3)):
                    q = r * .72 * b ** .5
                    f.s.dot(sx + q * math.cos(a * 6.3), sy + q * .9 * math.sin(a * 6.3), r * (.03 + .09 * c), (.56, .51, .44), .9)
                f.s.text('PUMICE', sx, sy + r * 1.16 + 70, 74, GOLD, k)
        if i in (4, 5):
            k = f.k(5, .2, .3)
            f.arrow((-54, .2), (-54, level), GOLD, 12, k)
            f.label('9 FT', -53, 4, 120, GOLD, k * (i == 5), 'l', dx=16)
        if i in (3, 4, 5) and i != 3:
            f.hud('HOURS OF FALLING STONES', f'{hours(f):.0f}')
        elif i == 2:
            f.hud('MOUNT VESUVIUS, AD 79', '1:00 PM')
        elif i == 7:
            f.hud('NEXT MORNING', 'SILENCE', colour=SKY)
    elif i == 10:
        u = f.since(10)
        f.view(-20, 14, 10.5)
        f.shake(7 * max(0, 1 - u / 2.5))
        closeup(f, .95)
        f.art(house(), 0, 0, tone=(.55, .44, .40))
        pumice(f, 9)
        surge(f, -120 + 230 * u, h=62, scale=.42, y0=6)
        f.veil((.10, .07, .06), .92 * ss((u - 1.1) / .8))
        f.big(10, '15 MINUTES', 560, 190, RED, delay=.7)
    else:
        u = f.since(11)
        f.view(2, 14, 11)
        f.sky([(18, '#cfe6ef'), (40, '#7fbbe0'), (100, '#2f78b8')])
        with f.world() as p:
            p.box(-100, -300, 100, 0, '#2b1f17')
        f.art(house(), 0, 0, tone=(.62, .56, .50))
        pumice(f, 9)
        with f.world() as p:                                   # ash over everything, then soil and vines
            for a, b in OPEN:
                p.box(a, 9, b, 21, p.shade(0, 21, 0, 9, [(0, '#8a8078'), (1, '#6f665f')]))
            for a, b, y0 in ((-49, -31, 17), (-29, -9, 7.5), (10, 39.6, 7.5)):
                p.box(a, y0, b, 21, p.shade(0, 21, 0, 9, [(0, '#8a8078'), (1, '#6f665f')]), .9)
            p.box(-100, 20.5, 100, 24, '#5a4126')
            p.box(-100, 24, 100, 24.8, '#5f8a3c')
            for x in range(-72, 80, 9):
                p.line([(x, 24.6), (x, 29)], '#5a3a22', .4)
                p.disc(x, 29.4, 2, '#4f8a3c', squash=.7)
            k = f.k(11, 1.5, .3)
            p.poly([(18, 25.5), (30, 25.5), (27, 13), (21, 13)], '#cfe6ef', k)
            if k > 0:
                p.person(24, 13, 5.4 * k, '#2a3a5a', arms=.4 + .4 * math.sin(f.t * 8))
                p.person(33, 24.8, 5.4 * k, '#5a2a22', arms=.6, face=-1)
        f.bloom(.3, 210)
        year = int(np.interp(u, [.2, 1.7], [79, 1748]))
        f.hud('YEAR', str(year), 'FOUND AGAIN IN 1748' if year == 1748 else '')


def cover(f):
    f.view(6, 100, 2.75, 1190)
    wide(f, 1.)
    column(f, .9)
    surge(f, 40, h=160)
    with f.world() as p:
        p.lamp(-20, 10, 150, (1, .36, .10), .5)
    town(f, 0, .45)
    f.bloom(.7, 160)
    f.s.text('NOT LAVA', 540, 330, 250, RED, outline=.07, fit=1000)
    f.s.text('WORSE', 540, 590, 280, GOLD, outline=.07, fit=1000)


def sound(m):
    m.score('deep', 0, m.at(7))
    m.score('night', m.at(7), m.at(8), 0)
    m.score('fire', m.at(8), m.at(11))
    m.score('time', m.at(11), m.seconds, .5)
    m.fx(m.rumble(m.at(1) + .4, 110), 0, 1.4)
    m.fx(m.boom(1.6), m.at(0) + 1.15, .7)
    m.fx(m.explosion(4), m.at(1) + .25, 1.1)
    m.fx(m.rumble(m.at(2) - m.at(1), 120), m.at(1) + .3, 1.2)
    rain = m.at(7) - m.at(2) - .2
    m.fx(m.rush(rain, 1800, 7000), m.at(2) + .1, .16)
    for n in range(int(rain * 9)):
        m.fx(m.tick(900 + 90 * (n * 7 % 11)), m.at(2) + .2 + n / 9 + .03 * (n % 3), .10, (n * 5 % 9) / 4.5 - 1)
    m.fx(m.ping(76), m.at(3) + .2, .3)
    m.fx(m.boom(1.6), m.at(5) + .2, .6)
    for d in FALL_AT:
        m.fx(m.crack(), m.at(6) + d, .8)
        m.fx(m.boom(2, 40), m.at(6) + d + .4, .9)
    m.fx(m.rush(m.at(8) - m.at(7), 150, 500), m.at(7), .05)
    m.fx(m.rumble(m.at(10) - m.at(8) + 1.4, 130), m.at(8), 1.9)
    m.fx(m.whoosh(2.6, 120, 1600), m.at(8) + .3, .7)
    m.fx(m.rush(2.4, 200, 2600), m.at(10), .5)
    m.fx(m.boom(3, 30), m.at(10) + .7, 1.1)
    m.fx(m.whoosh(1.4, 300, 3000), m.at(11), .3)
    m.fx(m.ping(81, 1.6), m.at(11) + 1.6, .4)
