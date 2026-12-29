"""Alfred Beach's pneumatic subway of 1870, built in secret under Broadway. Units are feet, the street is y = 0."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, cl, eo, mix, ss

ID = 'secret-subway'
TOPIC = "New York's secret pneumatic subway"
TITLE = "New York's First Subway Was a Secret"
ABOUT = ('In 1870 Alfred Beach opened a subway under Broadway that nobody had allowed him to build. One round car was pushed through a brick tube by a giant fan. '
         'This cutaway follows it from the secret digging to its rediscovery in 1912. The rooms are drawn from written descriptions, and their order is simplified.')
TAGS = ['New York City', 'Subway', 'Alfred Beach', '1870', 'Hidden Places']
SOURCES = [
    ('Mail tube charter, clothing store basement, 58 nights, muffled wheels, reversing fan, car still on its rails in 1912',
     'https://www.americanheritage.com/alfred-ely-beach-and-his-wonderful-pneumatic-underground-railway?page=4'),
    ('Boss Tweed, grand piano, goldfish fountain, 400,000 riders at 25 cents, found in 1912', 'https://www.pbs.org/wgbh/amex/technology/nyunderground/secret.html'),
    ('21 feet below Broadway, about 300 feet long, 1.5 inches between car and wall',
     'https://www.scientificamerican.com/article/the-first-subway-in-new-york-city-was-a-cylindrical-car-pushed-by-air/'),
    ('Permit for mail tubes only, about one block long', 'https://www.mentalfloss.com/transportation/trains/new-york-citys-other-subway'),
]
LINES = [
    ("New York's *first subway*|was a *secret.*", None, .30),
    ('Inventor *Alfred Beach* wanted|to run trains *under* Broadway.', None, .28),
    ("But the city's boss stood in the way.|So he asked for a *mail tube* instead.", None, .28),
    ('In *1868,* his men started digging|under a *clothing store.*', 'In eighteen sixty-eight, his men started digging under a clothing store.', .28),
    ('They dug for *58 nights...*', 'They dug for fifty-eight nights.', .20),
    ('and hauled the dirt away|on wagons with *muffled* wheels.', None, .28),
    ('Inside went one round *car.*|It fit the tunnel like a *cork.*', None, .28),
    ('No engine. A giant *fan*|blew it down the track.', None, .28),
    ('At the far end, the fan *reversed...*|and sucked it back.', None, .28),
    ('And the waiting room?|A *grand piano,* and a *goldfish* fountain.', None, .28),
    ('In one year, *400,000 people*|paid a quarter to ride.', 'In one year, four hundred thousand people paid a quarter to ride.', .28),
    ('But it never got *past one block.*|They sealed it, and people *forgot.*', None, .32),
    ('*1912.* Workers digging a new subway|break through a wall.', 'Nineteen twelve. Workers digging a new subway break through a wall.', .28),
    ('And the little car is still there,|on its *rails.*', None, .32),
    ('They had just found...', None, .10),
]
AX, RT = -21., 4.5                                         # axis and inner radius of the tube
NIGHT = [(-60, '#0c0907'), (0, '#3a2c3c'), (40, '#28284a'), (110, '#141833'), (220, '#080b1c')]
DAY = [(-60, '#0c0907'), (0, '#e9d3b0'), (50, '#c7d0d2'), (160, '#7fa3bd')]
COATS = ('#1d2233', '#3a2430', '#27352f', '#40301f', '#2a2a30')


# --- the street -------------------------------------------------------------------
def facade(p, x, w, floors, tone, r, lit):
    h = 14 + floors * 11
    p.box(x, 0, x + w, h, p.shade(x, h, x + w, 0, [(0, tone), (1, tuple(v * .72 for v in rgb(tone)))]))
    for k in range(floors):
        y = 14 + k * 11
        p.box(x, y - .9, x + w, y - .2, tuple(v * 1.25 for v in rgb(tone)))
        n = int(w // 6)
        for j in range(n):
            a = x + (j + .5) * w / n
            on = r.random() < .42
            p.box(a - 1.7, y + 1.6, a + 1.7, y + 8.4, tuple(v * .5 for v in rgb(tone)))
            p.box(a - 1.35, y + 1.9, a + 1.35, y + 8.0, '#ffd27a' if on and lit else ('#20243a' if lit else '#5d7080'))
            p.box(a - .1, y + 1.9, a + .1, y + 8.0, tuple(v * .6 for v in rgb(tone)))
            p.box(a - 1.35, y + 4.9, a + 1.35, y + 5.2, tuple(v * .6 for v in rgb(tone)))
            p.box(a - 2.0, y + 8.4, a + 2.0, y + 9.1, tuple(v * 1.3 for v in rgb(tone)))
    p.box(x - .8, h - .4, x + w + .8, h + 2.2, tuple(v * 1.15 for v in rgb(tone)))
    for a in np.arange(x, x + w, 2.2):
        p.box(a, h - 1.4, a + 1.0, h - .4, tuple(v * .8 for v in rgb(tone)))
    p.box(x + .6, 0, x + w - .6, 12, tuple(v * .45 for v in rgb(tone)))
    for a in np.arange(x + 1.4, x + w - 6, 8.2):              # shop windows
        p.box(a, 1.6, a + 6.4, 9.4, '#ffcf80' if lit else '#7f959c')
        p.box(a, 9.8, a + 6.4, 11.6, ('#7a2f2a', '#2f5a4a', '#2f3f6a')[int(a) % 3])


def rgb(c):
    return tuple(int(c[k:k + 2], 16) / 255 for k in (1, 3, 5))


@functools.lru_cache(None)
def street(lit=True):
    def paint(p):
        r = np.random.default_rng(12)
        x = -140.
        tones = ('#7a4636', '#8d7a62', '#5f4a44', '#9a8a74', '#6a3a30', '#74685c')
        k = 0
        while x < 340:
            w = 24 + 14 * r.random()
            facade(p, x, w, 3 + int(r.random() * 3), tones[k % 6], r, lit)
            x, k = x + w + .4, k + 1
    return Art(-140, 0, 372, 84, 9, paint, grain=.05)


def lamp_post(p, x, lit=True):
    p.box(x - .55, 0, x + .55, 1.4, '#14161c')
    p.line([(x, 0), (x, 11)], '#14161c', .4)
    p.line([(x - 1.2, 10.2), (x + 1.2, 10.2)], '#14161c', .25)
    p.poly([(x - .7, 11), (x + .7, 11), (x + 1.05, 13), (x - 1.05, 13)], '#ffe2a0' if lit else '#aebcc0', edge='#14161c', ew=.18)
    p.poly([(x - 1.2, 13), (x + 1.2, 13), (x, 14.2)], '#14161c')


def horse(p, x, y, face=1, step=0., tone='#3a2618', s=1.):
    with p.at(x, y, 0, s, sx=s * face):
        for a, b, k in ((-2.7, -1, 1), (-2.2, 1, .8), (2.2, 1, 1), (2.7, -1, .8)):
            q = step * b
            p.line([(a, 3.6), (a + .7 * q, 1.8), (a + 1.3 * q - .2, .1)], tone, .62)
        p.disc(0, 4.5, 3.4, tone, squash=.43)
        p.poly([(1.8, 5.4), (3.1, 3.6), (5.0, 7.2), (4.2, 8.2)], tone)
        p.poly([(4.0, 8.4), (4.7, 8.9), (6.7, 6.9), (6.2, 6.1), (4.7, 6.8)], tone)
        p.line([(4.3, 8.5), (4.2, 9.2)], tone, .35)
        p.line([(4.0, 8.2), (2.3, 5.8)], '#140d08', .5)
        p.line([(-3.2, 5.2), (-4.2, 4.2), (-4.1, 2.2)], '#140d08', .55)
        p.line([(-5.5, 3.9), (3.0, 4.2)], '#a8854a', .16)


def wheel_(p, x, y, r, turn, tone='#a8743c', soft=False):
    if soft:
        p.disc(x, y, r + .35, '#cfc4ac', edge='#6f6552', ew=.12)
    p.disc(x, y, r, None, edge=tone, ew=.34)
    for k in range(6):
        a = math.radians(turn + 60 * k)
        p.line([(x, y), (x + r * math.cos(a), y + r * math.sin(a))], tone, .17)
    p.disc(x, y, .34, tone)


def carriage(p, x, face, t, tone='#3f2030', lit=True):
    turn = -t * 170 * face
    with p.at(x, 0, 0, 1, sx=face):
        p.poly([(-4.6, 2.6), (3.0, 2.6), (3.6, 5.2), (3.0, 8.0), (-4.2, 8.0), (-5.0, 5.2)], tone, edge='#120a10', ew=.2)
        p.box(-3.2, 5.0, 1.8, 7.2, '#ffd890' if lit else '#9fb4bc', r=.3)
        p.box(-.9, 5.0, -.6, 7.2, tone)
        p.box(3.0, 5.4, 5.0, 5.9, '#120a10')
        p.person(4.2, 4.3, 5.0, '#15141c', arms=.45)
        p.box(3.75, 9.1, 4.65, 10.2, '#0d0c12')
        wheel_(p, -3.0, 2.1, 2.1, turn * face)
        wheel_(p, 2.6, 1.6, 1.6, turn * face)
    horse(p, x + 11 * face, 0, face, .8 * math.sin(t * 7 + x), s=.95)


def dressed(p, x, y, n=0, h=5.6, face=1, step=0., arms=.05):
    """People of 1870: top hats and long skirts, plain shapes."""
    tone = COATS[n % 5]
    if n % 3 == 1:
        p.poly([(x - 1.75, y), (x + 1.75, y), (x + .5, y + h * .62), (x - .5, y + h * .62)], ('#7a3a4a', '#3f5a72', '#6a5a34')[n // 3 % 3])
        p.person(x, y, h * .97, ('#7a3a4a', '#3f5a72', '#6a5a34')[n // 3 % 3], arms=arms, face=face)
        p.disc(x, y + h * .93, .62, '#d9b48a')
        p.poly([(x - .8, y + h * .96), (x + .85, y + h * .96), (x + .4, y + h * 1.07), (x - .5, y + h * 1.07)], '#e6d3b0')
    else:
        p.person(x, y, h, tone, step=step, arms=arms, face=face)
        p.disc(x, y + h * .925, .44, '#d9b48a')
        p.box(x - .78, y + h * .975, x + .78, y + h * 1.0, '#0c0c12')
        p.box(x - .48, y + h * .98, x + .48, y + h * 1.16, '#0c0c12')


# --- under the street ---------------------------------------------------------------
ROOM = (-66, -1.0, -25.6, -8.4)                            # waiting room: x0, x1, floor, ceiling


@functools.lru_cache(None)
def earth(stage=2):
    """0 is untouched ground with only the store cellar, 2 is the finished subway."""
    def paint(p):
        for y0, y1, a, b in ((-1.1, 0, '#6a6560', '#4f4a46'), (-5, -1.1, '#5a4330', '#4a3626'), (-15, -5, '#7a5a3a', '#6a4c30'), (-32, -15, '#8a6a42', '#6f5234'), (-64, -32, '#5f4a36', '#2f241b')):
            p.box(-140, y0, 372, y1, p.shade(0, y1, 0, y0, [(0, a), (1, b)]))
        for x in np.arange(-140, 372, 1.6):
            p.box(x + .1, -.9, x + 1.5, 0, '#8a857c', r=.3)
        r = np.random.default_rng(5)
        for u, v, w, g in r.random((900, 4)):
            p.disc(mix(-140, 372, u), mix(-62, -2, v ** .8), .15 + .6 * w * w, '#a98a5e' if g > .5 else '#3a2a1c', .55, squash=.7)
        for x in (24, 118, 214):                              # water and gas mains
            p.disc(x, -5.4, 1.3, '#3f4a50', edge='#8a979c', ew=.3)
        # the store cellar
        p.box(-66, -12, -30, 0, '#2a2018') if stage == 0 else None
        if stage == 2:
            x0, x1, y0, y1 = ROOM
            p.box(-104, y0 - 1.6, -66, y1 + 1.6, '#4a4038')            # blower room
            p.box(-102.6, y0, -67.6, y1, p.shade(0, y1, 0, y0, [(0, '#3f3a38'), (1, '#262220')]))
            p.box(x0 - 1.4, y0 - 1.4, 1.4, y1 + 1.4, '#7a4a38')
            p.box(-68, -31, 4, -27.4, '#1d1916', edge='#6a4a3a', ew=.5)     # air duct under the floor
            p.poly([(-86, -31), (-68, -31), (-68, -27.4), (-86, -25.6)], '#1d1916', edge='#6a4a3a', ew=.5)
            p.box(x0, y0, x1, y1, p.shade(0, y1, 0, y0, [(0, '#8a4a3c'), (.55, '#a8604a'), (1, '#5a2c26')]))
            p.box(x0, y0, x1, y0 + 3.4, '#4a2a1c')
            for x in np.arange(x0 + 1, x1 - 4, 4.6):
                p.box(x, y0 + .5, x + 3.8, y0 + 3.0, '#6a3e28')
            p.box(x0, y0 - .5, x1, y0, '#c9a86a')
            p.box(x0, y1 - 1.0, x1, y1, '#e6cf9a')
            for x in (-60, -20, -8.6):                                     # paintings
                p.box(x - 2.6, -17.4, x + 2.6, -12.6, '#d9a84a')
                p.box(x - 2.1, -16.9, x + 2.1, -13.1, ('#4a7a8a', '#7a8a4a', '#8a5a6a')[int(-x) % 3])
                p.poly([(x - 2.1, -16.9), (x - .6, -14.6), (x + .4, -15.6), (x + 1.2, -14.4), (x + 2.1, -16.9)], '#2f4a3a')
            for x in (-52, -14):
                p.lamp(x, -12.6, 13, (1, .84, .5), .75)
            ring_ = '#a8523c'
            p.box(0, AX - RT - .9, 312, AX + RT + .9, ring_)               # the brick tube
            for x in np.arange(0, 312, 1.1):
                for y in (AX - RT - .9, AX + RT + .05):
                    p.line([(x, y), (x, y + .85)], '#6a2e22', .09)
            p.box(0, AX - RT, 312, AX + RT, p.shade(0, AX + RT, 0, AX - RT, [(0, '#2f2624'), (.25, '#f1e7d6'), (.6, '#cfc0a8'), (1, '#4a3d34')]))
            for y in np.arange(AX - RT + .8, AX + RT, .95):
                p.line([(0, y), (312, y)], '#8f8070', .06, .7)
            for n, x in enumerate(np.arange(0, 312, 2.1)):
                p.line([(x, AX - RT), (x, AX + RT)], '#8f8070', .05, .4)
            p.box(0, AX - RT + .35, 312, AX - RT + .75, '#3a4046')           # rails
            for x in np.arange(1, 312, 2.4):
                p.box(x, AX - RT, x + 1.1, AX - RT + .36, '#5a3a22')
            for x in np.arange(12, 312, 26):
                p.lamp(x, AX + 3.4, 7, (1, .86, .55), .5)
                p.disc(x, AX + 3.8, .26, '#fff2c8')
            p.box(312, AX - RT - .9, 313.4, AX + RT + .9, ring_)
    return Art(-140, -64, 372, 0, 14 if stage == 2 else 8, paint, grain=.07)


def fan(p, t, a=1.):
    """The blower: two lobes turning in an iron drum."""
    x, y = -85, -17.6
    p.box(-97, -25.6, -73, -24.6, '#1c1a19')
    p.disc(x, y, 7.4, '#5a626a', edge='#1e2226', ew=.5)
    p.disc(x, y, 6.5, '#15171a')
    for s in (1, -1):
        with p.at(x, y + s * 2.4, s * t * 260):
            p.poly([(r_ * math.cos(b), r_ * math.sin(b)) for b in np.linspace(0, 2 * math.pi, 40) for r_ in (1.5 + 1.75 * math.cos(b) ** 2,)], '#c98a3c', edge='#5a3a14', ew=.2)
            p.disc(0, 0, .55, '#f0dcb0')
    for k in range(12):
        b = k * math.pi / 6
        p.disc(x + 6.95 * math.cos(b), y + 6.95 * math.sin(b), .22, '#c3ccd1')
    p.line([(-100, -24.6), (-100, -14), (-92.5, -14)], '#7a5a34', .6)


def car(p, x, y=AX, t=0., open_=True, dust=0.):
    """One round car, 18 feet long, cut open. Its middle is at x."""
    def shell(k):
        return [(x - 9 + 9 * (1 - math.cos(a)) * .14, y + k * 3.95 * math.sin(a)) for a in np.linspace(-math.pi / 2, math.pi / 2, 9)]
    q = [(x - 8.4, y - 3.95), (x + 8.4, y - 3.95), (x + 9, y - 2.2), (x + 9, y + 2.2), (x + 8.4, y + 3.95), (x - 8.4, y + 3.95), (x - 9, y + 2.2), (x - 9, y - 2.2)]
    red, gold = ('#8f2a2a', '#e6b450') if not dust else ('#8a4034', '#d0ac60')
    p.poly(q, red, edge=gold, ew=.3)
    p.poly([(x - 8, y - 2.6), (x + 8, y - 2.6), (x + 8, y + 2.6), (x - 8, y + 2.6)], '#ffdf9a' if not dust else '#2a241f')
    if not dust:
        p.lamp(x, y + 1.6, 8, (1, .92, .66), .8)
    p.box(x - 7.6, y - 2.6, x + 7.6, y - 1.5, '#5a1f2a' if not dust else '#3a2a26', r=.4)
    p.box(x - 7.6, y - 1.5, x + 7.6, y + .3, '#8a3444' if not dust else '#463430', r=.4)
    if not dust:
        for n in range(7):
            a = x - 6.4 + n * 2.13
            with p.clip([(x - 8, y - 2.6), (x + 8, y - 2.6), (x + 8, y + 2.6), (x - 8, y + 2.6)]):
                dressed(p, a, y - 4.1, n + 1, 5.3, 1 if n % 2 else -1, arms=.1 + .15 * max(0, math.sin(t * 3 + n * 2)))
    for a in (-8, -4, 0, 4, 8):
        p.box(x + a - .2, y - 2.6, x + a + .2, y + 2.6, gold)
    p.box(x - 8, y - .1, x + 8, y + .1, gold, .0)
    p.box(x - 8, y - 3.5, x + 8, y - 3.1, gold)
    for a in (-6, 6):
        p.disc(x + a, y - 3.75, .72, '#22262a', edge='#8a979c', ew=.16)
    if dust:
        for k in range(5):                                    # cobwebs
            p.line([(x - 9 + k * 4, y + 3.9), (x - 7.4 + k * 4, y + 3.0), (x - 5.6 + k * 4, y + 3.9)], '#cfc6b4', .05, .7)


def wind(f, x0, x1, way=1, n=26, a=.7, y=AX, spread=3.6):
    r = np.random.default_rng(3)
    with f.world() as p:
        for b, d, e in r.random((n, 3)):
            u = (b + f.t * (.7 + .5 * d) * way) % 1
            x = mix(x0, x1, u)
            h = y + (d - .5) * 2 * spread
            k = min(1, 5 * u, 5 * (1 - u))
            p.line([(x, h), (x - way * (3 + 4 * e), h + .25 * math.sin(f.t * 6 + b * 9))], '#e9f6ff', .16, a * k)


def town(f, lit=True, crowd=True, cars=((-22, 1), (52, -1)), move=9.):
    f.sky(NIGHT if lit else DAY, .8 if lit else 0)
    f.art(street(lit), 0, 0, tone=(.72, .70, .86) if lit else (1.05, 1, .95))
    with f.world() as p:
        x0, x1 = f.cx - 560 / f.z, f.cx + 560 / f.z
        for n in range(-3, 9):
            x = n * 34 + 6
            if x0 - 5 < x < x1 + 5:
                lamp_post(p, x, lit)
                if lit:
                    p.lamp(x, 12, 15, (1, .82, .46), .55)
        if crowd:
            for n in range(-14, 38):
                way = 1 if n % 2 else -1
                x = n * 9 + 3 * math.sin(n * 5) + way * f.t * 2.4
                if x0 - 4 < x < x1 + 4:
                    dressed(p, x, 0, n + 20, 5.5, way, .7 * math.sin(f.t * 6 + n))
        for x, way in cars:
            carriage(p, x + way * f.t * move, way, f.t, ('#3f2030', '#24344a')[way > 0], lit)


def hero(f, t):
    f.view(150, -14.7, 30)
    town(f, True, True, ((143, 1),), 1.2)
    f.art(earth(), 0, 0)
    with f.world() as p:
        car(p, 150 + .5 * math.sin(t * 1.4), t=t)
    wind(f, 120, 146, 1, 18, .8)


def draw(f):
    i = f.i
    if i in (0, 14):
        now = f.t
        if i == 14:
            f.t = now - f.total                                    # runs into the first frame without a jump
        hero(f, f.t)
        f.bloom(.5, 180)
        f.t = now
        if i == 0:
            f.big(0, 'SECRET SUBWAY', 790, 175, GOLD, 'NEW YORK, 1870', delay=-.3)
    elif i == 1:
        u = f.since(1)
        cy, z = f.track([(1, (8.5, 40)), ((1, 1.0), (-7, 20))], 1.0)
        f.view(60, cy, z)
        town(f, False, True, ((38, 1), (92, -1), (12, 1)), 5)
        f.art(earth(0), 0, 0)
        with f.world() as p:
            dressed(p, 60, 0, 0, 7.6, 1, 0, .45 * f.k(1, .2, .3))
            k = f.k(1, 1.3, .7)
            if k > 0:
                n = int(26 * k)
                for j in range(n):
                    for s in (-1, 1):
                        p.line([(33 + j * 2.1, AX + s * 4.5), (34.2 + j * 2.1, AX + s * 4.5)], GOLD, .32)
        f.bloom(.3, 205)
        f.label('ALFRED BEACH', 60, 10.6, 110, GOLD, f.k(1, .02, .1) * (1 - f.k(1, 1.1, .3)))
        f.arrow((60, -3), (60, -14.5), GOLD, 18, f.k(1, 1.3, .4))
        f.label('SUBWAY?', 60, AX - 1.4, 120, GOLD, f.k(1, 1.6, .3))
    elif i == 2:
        f.view(0, 0, 60)
        f.sky([(-20, '#1c120c'), (0, '#4a2f1c'), (18, '#22150d')])
        k = eo(f.k(2, 1.25, .45))
        with f.world() as p:
            p.lamp(2, 5, 15, (1, .82, .5), .5)
            wag = .10 * math.sin(f.t * 12)
            p.poly([(-6.8, -9), (-6.2, -1), (-3.6, 2.6), (3.6, 2.6), (6.2, -1), (6.8, -9)], '#15131a')         # the boss, a plain shape behind his desk
            p.disc(0, -2.2, 5.6, '#15131a', squash=.92)
            p.poly([(-1.5, 2.4), (1.5, 2.4), (.5, -1.2), (-.5, -1.2)], '#e9e2d2')
            p.poly([(-.5, 2.2), (.5, 2.2), (.3, -.6), (0, -1.2), (-.3, -.6)], '#8a2a24')
            p.disc(0, 4.3, 2.0, '#c99a72')
            p.disc(0, 3.2, 1.75, '#4a3020', squash=.72)
            p.disc(0, 4.5, 1.72, '#c99a72', squash=.8)
            p.box(-2.9, 5.5, 2.9, 5.95, '#0b0a0e')
            p.poly([(-1.9, 5.9), (1.9, 5.9), (2.1, 9.0), (-2.1, 9.0)], '#0b0a0e')
            p.box(-1.95, 5.9, 1.95, 6.5, '#8a2a24')
            p.line([(5.2, .4), (7.0, 2.2 + wag), (6.6, 4.9 + wag)], '#15131a', 1.9)
            p.disc(6.6, 5.9 + wag, 1.0, '#c99a72')
            for a in (-.55, -.18, .18, .55):
                p.line([(6.6 + a, 6.4 + wag), (6.6 + a * 1.5, 7.7 + wag)], '#c99a72', .33)
            p.box(-9.2, -9.0, 9.2, -5.6, '#5a3218', edge='#2a160a', ew=.2)
            p.box(-9.4, -5.8, 9.4, -5.1, '#7a4a26')
            p.box(-9.2, -20, 9.2, -9, '#42240f')
            with p.at(0, mix(-36, 1.0, k), -2.5):                 # the permit
                p.box(-7.4, -8.6, 7.8, 9.0, '#0a0604', .5)
                p.box(-7.6, -8.4, 7.6, 9.2, '#f0e2c0', edge='#8a6a3a', ew=.12)
                p.box(-7.0, -7.8, 7.0, 8.6, None, edge='#8a6a3a', ew=.08)
                for y in (3.6, 2.8, -4.6, -5.4, -6.2):
                    p.line([(-5.6, y), (5.4 - (y * 7 % 3), y)], '#8a7a5a', .14)
                p.disc(-2.9, -1.2, 1.0, None, edge='#3a4a6a', ew=.3)           # small tube with a letter in it
                p.box(-3.4, -1.55, -2.4, -.85, '#ffffff', edge='#7a3a2a', ew=.07)
                p.line([(-3.4, -.85), (-2.9, -1.25), (-2.4, -.85)], '#7a3a2a', .07)
                p.box(-1.0, -2.2, 5.8, -.2, '#cfd6da', edge='#3a4a6a', ew=.14)
                for x in np.arange(-.4, 5.6, 1.5):
                    p.box(x + f.t * .0, -1.5, x + .8, -.9, '#ffffff', edge='#7a3a2a', ew=.05)
        f.bloom(.2, 235)
        f.big(2, 'NO', 330, 260, RED, delay=.15) if f.since(2) < 1.3 else None
        a = f.k(2, 1.5, .15)
        f.s.text('PERMIT', 545, f.px(0, 5.0)[1], 190, (.36, .16, .10), a, outline=0, shadow=False)
        f.s.text('MAIL TUBE', 545, f.px(0, 1.25)[1], 96, (.20, .28, .42), a, outline=0, shadow=False)
        q = f.k(2, 2.6, .16)
        if q > 0:
            c = f.s.c
            c.save()
            c.translate(760, 1190)
            c.rotate(-.22)
            c.scale(2.2 - 1.2 * q, 2.2 - 1.2 * q)
            c.set_source_rgba(.76, .12, .10, q)
            c.set_line_width(12)
            c.rectangle(-230, -84, 460, 150)
            c.stroke()
            c.restore()
            c.save()
            c.translate(760, 1190)
            c.rotate(-.22)
            f.s.text('APPROVED', 0, 40, 104, (.80, .13, .10), q, outline=0, shadow=False, fit=420)
            c.restore()
    elif i == 3:
        cy, z = f.track([(3, (6, 24)), ((3, .9), (-7, 27))], 1.0)
        f.view(-46, cy, z)
        town(f, True, False, (), 0)
        f.art(earth(0), 0, 0)
        with f.world() as p:                                      # the store, cut open, and its cellar
            p.box(-66, 0, -30, 14, '#5a4030', edge='#2a1a10', ew=.5)
            p.box(-65, .4, -31, 13, p.shade(0, 13, 0, 0, [(0, '#a8764a'), (1, '#6a4428')]))
            for x in (-61, -56, -40, -35):                         # coats on stands
                p.line([(x, .4), (x, 6)], '#2a1a10', .22)
                p.poly([(x - 1.7, 2.2), (x + 1.7, 2.2), (x + 1.1, 6.6), (x + .3, 7.2), (x - .3, 7.2), (x - 1.1, 6.6)], ('#3f5a72', '#7a3a4a', '#2f4a3a', '#5a4a6a')[int(-x) % 4])
            p.box(-52, .4, -44, 3.6, '#3a2416')
            for n in range(5):
                p.box(-51.6 + n * 1.5, 3.6, -50.5 + n * 1.5, 4.1 + .3 * (n % 3), ('#c9a86a', '#7a3a4a', '#3f5a72')[n % 3])
            p.lamp(-48, 10, 15, (1, .84, .5), .7)
            p.box(-66, -12.6, -30, -1, '#3a3028', edge='#7a4a38', ew=.8)
            p.lamp(-40, -5, 15, (1, .74, .36), .8)
            p.disc(-42, -3.6, .5, '#fff0c0')
            hole = 14 * f.k(3, .8, 2.2)
            p.poly([(-30.6, -12.2), (-30.6, -3.0), (-30 + hole * .7, -4.2), (-30 + hole, -8), (-30 + hole * .8, -12.2)], '#241a12')
            p.lamp(-30 + hole * .7, -8, 9, (1, .74, .36), .55)
            for n, x in enumerate((-30.5 + hole * .55, -36, -44, -52)):
                p.person(x, -12.2, 5.4, ('#6a5230', '#3f4a5a', '#7a4a34', '#4a4a44')[n], arms=.45 + .4 * math.sin(f.t * 8 + n), lean=-8, face=1 if n % 2 == 0 else -1)
                if n == 0:
                    b = .8 * math.sin(f.t * 8)
                    p.line([(x + 1.2, -8.6), (x + 2.8, -7.4 + b)], '#a8743c', .2)
            for n in range(9):
                p.disc(-63 + (n % 5) * 1.7, -11.5 + (n // 5) * 1.2, 1.0, '#7a5a3a', edge='#4a3622', ew=.1)
        f.burst(-29 + 12 * f.k(3, .8, 2.2), -9, f.q[3][0] + 1.2 + int(max(0, f.since(3) - 1.2) / .75) * .75, 26, 12, '#a98a5e', .28, .7, gravity=30, seed=3)
        f.bloom(.4, 190)
        f.hud('YEAR', '1868', "DEVLIN'S CLOTHING STORE")
    elif i in (4, 5):
        u = f.since(4)
        end = max(1., f.q[4][1] - f.q[4][0] + .1)
        night = 1 + 57 * cl(u / end / .9)
        face_ = mix(24, 92, cl(u / end)) if i == 4 else 92
        if i == 4:
            f.view(face_ - 8, -12.5, 25)
        else:
            f.view(*f.track([(4, (84, -12.5, 25)), (5, (76, 2.5, 27))], .9))
        town(f, True, False, (), 0)
        f.art(earth(0), 0, 0)
        f.art(earth(2), 0, 0, keep=(None, face_))
        with f.world() as p:
            p.box(face_ - .5, AX - RT - .9, face_ + 60, AX + RT + .9, '#7a5a3a', .0)
            p.box(face_ - 5, AX - RT - .75, face_ + 1.2, AX + RT + .75, '#4a565e', edge='#1a2024', ew=.3)      # the shield
            p.box(face_ - 5, AX - RT + .2, face_ + .4, AX + RT - .2, '#1d1a18')
            for y in (AX - 1.5, AX + 1.5):
                p.box(face_ - 5, y - .15, face_ + 1.2, y + .15, '#8a979c')
            p.poly([(face_ + 1.2, AX - RT - .9), (face_ + 2.4, AX - RT - .4), (face_ + 1.2, AX - RT + .4)], '#c3ccd1')
            p.poly([(face_ + 1.2, AX + RT + .9), (face_ + 2.4, AX + RT + .4), (face_ + 1.2, AX + RT - .4)], '#c3ccd1')
            p.lamp(face_ - 6, AX + 1, 13, (1, .78, .4), .8)
            for n, x in enumerate((face_ - 2.6, face_ - 9, face_ - 15, face_ - 21)):
                p.person(x, AX - RT + (.75 if n else .2), 5.4, ('#6a5230', '#3f4a5a', '#7a4a34', '#4a4a44')[n], arms=.45 + .4 * math.sin(f.t * 10 + n), lean=-6)
            if i == 4:
                mx, my = f.cx - 14 + 28 * ((night / 7) % 1), 34 + 3 * math.sin(math.pi * ((night / 7) % 1))
                p.lamp(mx, my, 10, (.9, .92, 1), .5)
                p.disc(mx, my, 2.4, '#f4f2e6')
            if i == 5:                                             # the dirt wagon leaves on wrapped wheels
                x = 66 + 5.2 * f.since(5)
                with p.at(x, 0):
                    p.poly([(-7, 3.4), (5, 3.4), (6, 7.4), (-8, 7.4)], '#5a3a22', edge='#2a1a0e', ew=.2)
                    p.poly([(-7.6, 7.4), (5.6, 7.4), (3, 9.8), (-1, 10.6), (-5, 9.6)], '#7a5a3a')
                    for a in (-4.8, 3.2):
                        wheel_(p, a, 2.4, 2.1, -f.t * 120, '#8a5a30', True)
                    p.person(7.2, 4.2, 5.0, '#15141c', arms=.45)
                horse(p, x + 15, 0, 1, .7 * math.sin(f.t * 6), '#241810')
                p.person(x - 11, 0, 5.6, '#15141c', arms=.95 if f.since(5) % 1 < .6 else .75)
        f.bloom(.45, 185)
        if i == 4:
            f.hud('NIGHT', str(int(night)), 'NOBODY ABOVE KNOWS')
        else:
            f.big(5, 'SHHH...', 330, 200, WHITE, delay=.2)
            k = f.k(5, 1.3, .3)
            f.arrow((x - 4.8 - 7, 13), (x - 5.4, 5.4), GOLD, 14, k)
            f.label('WRAPPED WHEELS', x - 6, 14.4, 62, GOLD, k)
    elif i == 6:
        k = eo(f.k(6, .1, 1.1))
        f.view(0, 0, 74)
        f.sky([(-14, '#2f2219'), (0, '#6a4c30'), (13, '#3f2c1c')])
        with f.world() as p:
            r = np.random.default_rng(6)
            for u, v, w in r.random((120, 3)):
                p.disc(mix(-8, 8, u), mix(-13, 13, v), .1 + .4 * w, '#a98a5e' if w > .5 else '#2a1d12', .4, squash=.7)
            p.disc(0, 0, 5.5, '#a8523c')
            for n in range(44):
                a = n / 44 * 2 * math.pi
                p.line([(4.6 * math.cos(a), 4.6 * math.sin(a)), (5.5 * math.cos(a), 5.5 * math.sin(a))], '#5a2418', .08)
            p.disc(0, 0, 5.05, None, edge='#5a2418', ew=.07)
            p.disc(0, 0, 4.55, '#f1e7d6')
            g = p.c
            p.disc(0, 0, 4.4, p.shade(0, 4, 0, -4, [(0, '#3a322c'), (1, '#15110e')]))
            for n in range(6, 0, -1):
                p.disc(0, .05 * n, 4.4 * .72 ** (7 - n) if False else 4.4 * (n / 6), None, edge='#4a4038', ew=.05)
            s_ = mix(.12, 1, k)
            with p.at(0, .0, 0, s_):
                p.disc(0, 0, 4.16, '#8f2a2a', edge='#e6b450', ew=.18)
                p.disc(0, 0, 3.55, '#ffdf9a')
                with p.clip([(3.5 * math.cos(a), 3.5 * math.sin(a)) for a in np.linspace(0, 6.283, 50)]):
                    p.box(-4, -4, 4, -1.9, '#6a2a34')
                    p.box(-3.6, -1.9, -2.2, .6, '#8a3444', r=.3)
                    p.box(2.2, -1.9, 3.6, .6, '#8a3444', r=.3)
                    dressed(p, -1.9, -2.9, 0, 5.0, 1, 0, .1)
                    dressed(p, 1.9, -2.9, 1, 5.0, -1, 0, .1)
                    p.lamp(0, 2.6, 3.4, (1, .95, .7), .8)
                p.disc(0, 2.7, .34, '#fffbe6')
                p.line([(0, -3.5), (0, 3.55)], '#e6b450', .10)
                p.disc(0, 0, 3.55, None, edge='#e6b450', ew=.14)
                for x in (-1.6, 1.6):
                    p.disc(x, -3.95, .42, '#22262a', edge='#8a979c', ew=.1)
        f.bloom(.35, 200)
        q = f.k(6, 1.7, .3)
        f.arrow((6.9, 4.6), (3.35, 2.75), RED, 18, q)
        f.big(6, '1.5 INCHES', 300, 170, GOLD, 'BETWEEN CAR AND WALL', 1.6)
    elif i in (7, 8):
        if i == 7:
            go = ss(cl(f.since(7, 1.5) / 1.9))
            f.view(*f.track([(7, (-80, -15.5, 34)), ((7, 1.5), (26, -15.5, 22))], .9))
            x = mix(13, 54, go)
        else:
            back = ss(cl(f.since(8, 1.1) / 1.6))
            f.view(*f.track([(7, (290, -15.5, 27)), (8, (292, -15.5, 27)), ((8, 1.25), (262, -15.5, 25))], .8))
            x = mix(272, 300.5, eo(cl(f.since(8, -.1) / .8))) - 46 * back
        town(f, True, True, ((-60, 1), (30, 1), (292, -1), (244, 1)), 3)
        f.art(earth(), 0, 0)
        with f.world() as p:
            fan(p, f.t)
            car(p, x, t=f.t)
            if i == 8:                                             # the trip wire
                p.line([(303, AX - 2), (309, AX - 2)], '#ff5a3a', .3, .5 + .5 * (f.since(8) > .85))
                p.disc(309.6, AX - 2, .8, '#ff5a3a' if f.since(8) > .85 else '#7a3a2a')
        if i == 7:
            wind(f, -66, 6, 1, 30, .8, -29.2, 1.1)
            wind(f, 4, x - 8, 1, 26, .9)
        else:
            wind(f, x - 60, x - 8, -1 if f.since(8) > 1.0 else 1, 34, .9)
        f.bloom(.4, 190)
        f.shake(2 * (i == 7))
        if i == 7:
            f.big(7, 'GIANT FAN', 330, 190, GOLD, delay=.75)
        else:
            f.big(8, 'REVERSE', 330, 200, SKY, delay=1.0)
            f.arrow((f.cx + 13, AX + 8.4), (f.cx - 13, AX + 8.4), SKY, 26, f.k(8, 1.1, .3))
    elif i == 9:
        cx, z = f.track([(9, (-50, 40)), ((9, 1.3), (-27, 40))], 1.2)
        f.view(cx, -16.6, z)
        town(f, True, True, (), 0)
        f.art(earth(), 0, 0)
        x0, x1, y0, y1 = ROOM
        with f.world() as p:
            for x in (-46, -27):                                   # chandeliers
                p.line([(x, y1 - 1), (x, y1 - 3)], '#e6b450', .16)
                p.line([(x - 2.2, y1 - 3.2), (x + 2.2, y1 - 3.2)], '#e6b450', .2)
                for a in (-2.2, -1.1, 0, 1.1, 2.2):
                    p.disc(x + a, y1 - 2.8, .26, '#fff6d0')
                    p.lamp(x + a, y1 - 2.8, 2.2, (1, .9, .6), .5)
                p.lamp(x, y1 - 3, 11, (1, .86, .5), .5)
            # grand piano
            gx = -54
            p.poly([(gx - 1, y0 + 2.6), (gx + 8.6, y0 + 2.6), (gx + 8.6, y0 + 4.0), (gx - 1, y0 + 4.0)], '#15100e', edge='#5a4030', ew=.12)
            p.poly([(gx + 1.2, y0 + 4.0), (gx + 8.6, y0 + 4.0), (gx + 7.4, y0 + 8.2)], '#1d1613', edge='#7a5a40', ew=.12)
            p.line([(gx + 7.4, y0 + 4.0), (gx + 6.4, y0 + 7.0)], '#c9a86a', .12)
            p.box(gx - 1.9, y0 + 2.9, gx - .6, y0 + 3.3, '#f4efe2')
            for x in (gx - .2, gx + 7.6):
                p.line([(x, y0), (x, y0 + 2.6)], '#15100e', .42)
            p.box(gx - 5.2, y0 + 1.4, gx - 3.0, y0 + 1.8, '#7a2f2a')
            p.line([(gx - 4.1, y0), (gx - 4.1, y0 + 1.4)], '#15100e', .3)
            dressed(p, gx - 3.9, y0 + .4, 0, 5.0, 1, .5, .42 + .10 * math.sin(f.t * 11))
            # fountain with goldfish
            fx = -27
            p.poly([(fx - 1, y0), (fx + 1, y0), (fx + .7, y0 + 1.6), (fx - .7, y0 + 1.6)], '#d9d3c6')
            p.poly([(fx - 4.6, y0 + 4.2), (fx + 4.6, y0 + 4.2), (fx + 3.6, y0 + 1.6), (fx - 3.6, y0 + 1.6)], '#bfe4ee', .85, edge='#efe9dc', ew=.3)
            for n in range(5):
                a = f.t * (.7 + .1 * n) + n * 1.9
                gx_, gy = fx + 2.7 * math.sin(a), y0 + 2.5 + .7 * math.sin(a * 1.7 + n) * .8 + .2
                d = 1 if math.cos(a) > 0 else -1
                p.disc(gx_, gy, .46, '#ff8a2a', squash=.55)
                p.poly([(gx_ - d * .35, gy), (gx_ - d * .95, gy + .32), (gx_ - d * .95, gy - .32)], '#ffb04a')
            p.line([(fx, y0 + 4.2), (fx, y0 + 6.6)], '#efe9dc', .5)
            for n in range(26):
                u = (n / 26 + f.t * .9) % 1
                s_ = (-1 if n % 2 else 1) * (.4 + .6 * ((n * 7) % 10) / 10)
                p.disc(fx + 3.4 * s_ * u, y0 + 6.7 + 7.4 * u * (1 - u) * 1.1 - 2.5 * u, .16, '#e9fbff', .95)
            for n, x in enumerate((-60.5, -41.5, -36.5, -18.5, -13.6, -6.5)):
                dressed(p, x, y0, n + 3, 5.6, 1 if n % 2 else -1, .1, .08 + .2 * max(0, math.sin(f.t * 2 + n)))
        for n in range(7):                                         # notes
            u = (n / 7 + f.t * .28) % 1
            if cx < -30:
                q = f.px(-54 + 9 * u + math.sin(u * 9 + n), y0 + 8 + 7 * u)
                f.s.dot(q[0], q[1], 9, (.1, .06, .05), 1 - u)
                f.s.poly([(q[0] + 6, q[1]), (q[0] + 9, q[1]), (q[0] + 9, q[1] - 40), (q[0] + 6, q[1] - 40)], (.1, .06, .05), 1 - u)
        f.bloom(.45, 195)
        f.big(9, 'WAITING ROOM', 290, 150, GOLD, 'UNDER THE STREET', .15)
    elif i == 10:
        u = f.since(10)
        f.view(30 - 1.2 * u, -7.5, 24)
        town(f, False, False, ((58, -1),), 4)
        f.art(earth(), 0, 0)
        with f.world() as p:
            p.poly([(6.6, 0), (15.5, 0), (27.6, -9.5), (27.6, AX + RT + .8), (24, AX + RT + .8)], '#4a3a30', edge='#a8523c', ew=.4)
            for n in range(14):                                     # a stairway from the street
                p.box(8 + n * 1.4, -n * 1.05 - 1.2, 9.4 + n * 1.4, -n * 1.05, '#cfc6b4', edge='#6a5a48', ew=.08)

            for n in range(24):
                q = (n * 1.9 - f.t * 2.2) % 45.6
                x = 52 - q
                if x > 27.6:
                    dressed(p, x - 0, 0, n, 5.5, -1, .5 * math.sin(f.t * 6 + n))
                elif x > 8:
                    dressed(p, x, 0, n, 5.5, -1, .5 * math.sin(f.t * 6 + n))
            car(p, 13 + 34 * ((f.t * .22) % 1), t=f.t)
            for n in range(5):                                      # quarters
                v = (n / 5 + f.t * .5) % 1
                x, y = 10 + 10 * n, 7.5 + 6.5 * v
                p.disc(x, y, 1.9, '#d3d8dc', 1 - v ** 3, edge='#7a848a', ew=.3)
        for n in range(5):
            v = (n / 5 + f.t * .5) % 1
            q = f.px(10 + 10 * n, 7.5 + 6.5 * v)
            f.s.text('25', q[0], q[1] + 16, 44, (.20, .23, .26), 1 - v ** 3, outline=0, shadow=False)
        f.bloom(.3, 210)
        f.hud('RIDERS IN ONE YEAR', f'{int(400000 * eo(cl(u / 2.2))):,}', '25 CENTS EACH')
    elif i == 11:
        u = f.since(11)
        cut_ = f.k(11, 1.75, .5)
        if cut_ < .5:                                               # a plan of the city from above
            f.view(0, 0, 40)
            f.sky([(-26, '#1c3a4a'), (24, '#2a5266')])
            with f.world() as p:
                isle = [(-6.5, 24), (-7.4, 8), (-6.6, -8), (-3.4, -14.6), (.6, -16.4), (4.2, -12.2), (7.8, -5), (6.6, 6), (6.2, 24)]
                p.poly(isle, '#d9c9a0', edge='#f4ead0', ew=.3)
                with p.clip(isle):
                    for x in np.arange(-9, 9, 1.35):
                        p.line([(x - 1, -18), (x + 1.4, 25)], '#b8a478', .10)
                    for y in np.arange(-17, 25, 1.0):
                        p.line([(-10, y), (10, y + 1.6)], '#b8a478', .10)
                    p.poly([(-2.8, 13.4), (2.4, 14.0), (3.4, 24), (-1.8, 24)], '#6f9a58')
                a, b = (.4, -9.6), (-.6, 13.2)
                k = f.k(11, .1, .7)
                p.line([a, (mix(a[0], b[0], k), mix(a[1], b[1], k))], '#7a3a2a', .34, dash=[.7, .7])
                p.disc(*a, .7 + .12 * math.sin(f.t * 7), None, edge=RED, ew=.22)
                p.line([a, (.36, -8.7)], '#ff3b2e', .6)
            f.tag('PLAN: 5 MILES', 0, 4.4, WHITE, f.k(11, .02, .1), 84, 'c')
            f.label('CENTRAL PARK', .5, 17.6, 60, WHITE)
            f.tag('BUILT: ONE BLOCK', .6, -6.6, RED, f.k(11, .6, .2), 84, 'c')
        else:
            f.view(0, -14, 27)
            town(f, False, True, ((-14, 1),), 5)
            f.art(earth(), 0, 0, tone=(.42, .40, .46))
            n = int(66 * cl(f.since(11, 2.0) / 1.2))
            with f.world() as p:                                     # bricks close the tunnel
                p.box(-1, AX - RT, 1.6, AX + RT, '#0b0908')
                for j in range(n):
                    y = AX - RT + (j // 3) * (2 * RT / 22)
                    p.box(-1.4 + (j % 3) * 1.05 + .4 * ((j // 3) % 2), y, -.5 + (j % 3) * 1.05 + .4 * ((j // 3) % 2), y + .36, '#b05a40', edge='#5a2418', ew=.04)
                p.person(-6, ROOM[2], 5.6, '#3f4a5a', arms=.5 + .2 * math.sin(f.t * 9))
                p.box(2, AX - RT, 40, AX + RT, '#05040a', .72 * cl(n / 60))
            f.big(11, 'SEALED', 330, 210, RED, delay=2.2)
        f.veil('#0a0806', .9 * max(0, 1 - abs(cut_ - .5) * 5) * (0 < cut_ < 1))
        f.bloom(.3, 205)
    else:
        broke = f.k(12, 1.5, .3)
        cx, z = f.track([(12, (290, 29)), (13, (267, 34))], .8)
        f.view(cx, mix(-16.5, -18.5, f.k(13, 0, .8)), z)
        town(f, False, False, (), 0)
        f.art(earth(), 0, 0, tone=(.34, .31, .33))
        x = 262
        with f.world() as p:
            p.box(296, -31, 372, -9, '#3a2c20')                        # the new dig
            p.box(297.5, -29.6, 372, -10.6, '#5f4a34')
            for a in range(300, 372, 9):
                p.box(a, -29.6, a + 1, -10.6, '#8a6236')
                p.box(a - 1.6, -11.8, a + 2.6, -10.6, '#8a6236')
            p.lamp(306, -15, 17, (1, .84, .5), .8)
            p.disc(306, -12.6, .6, '#fff0c0')
            # the wall, then the hole
            p.box(294, AX - RT - .9, 297.6, AX + RT + .9, '#a8523c')
            for y in np.arange(AX - RT - .9, AX + RT + .9, .62):
                p.line([(294, y), (297.6, y)], '#5a2418', .08)
            if broke:
                h = 3.6 * broke
                p.poly([(293.8, AX - h * 1.1), (297.8, AX - h * 1.2), (297.8, AX + h * .9), (293.8, AX + h)], '#ffdc96')
                p.poly([(294, AX + 2.6 * broke), (294, AX - 3.2 * broke), (236, AX - 4.2), (236, AX + 4.2)],
                       p.shade(294, 0, 236, 0, [(0, '#ffe2a0', .62 * broke), (1, '#ffe2a0', 0)]))
            car(p, x, dust=1)
            if i == 12:
                for n, (a, fc) in enumerate(((300.4, -1), (305, -1), (311, 1))):
                    p.person(a, -29.6 + (3.9 if n < 2 else 0), 5.7, ('#2f4a6a', '#7a4a34', '#4a4a44')[n], arms=.55 + .4 * math.sin(f.t * 9 + n * 2) * (1 - broke), face=fc, lean=6 * (fc < 0))
                    if n < 2:
                        b = 1.2 * math.sin(f.t * 9 + n * 2) * (1 - broke)
                        p.line([(a - 1.2, -22 + b), (a - 3.0, -20.6 + b)], '#a8743c', .24)
                        p.line([(a - 3.6, -21.4 + b), (a - 2.6, -19.9 + b)], '#c3ccd1', .3)
                p.box(298, -26.6, 308, -25.7, '#8a6236')
            else:
                k = f.k(13, .1, 1.4)
                p.person(mix(290, 280.5, k), AX - RT + .75, 5.7, '#2f4a6a', step=.6 * math.sin(f.t * 7) * (k < 1), arms=.55, face=-1)
                lx = mix(290, 280.5, k) - 2
                p.lamp(lx, AX, 15, (1, .84, .5), .85)
                p.box(lx - .4, AX - .6, lx + .4, AX + .5, '#ffe9b0', edge='#3a2a18', ew=.14)
        f.puffs(284, AX - 1, 24, 3, 40, 1.4, '#d9c8a4', .28, .10, seed=4)
        if i == 12:
            t0 = f.q[12][0] + 1.55
            f.burst(294, AX, t0, 60, 26, '#b05a40', .5, 1.2, seed=3, up=False, gravity=40)
            f.puffs(293, AX, 14, 4, 6, 2.6, '#d9c8a4', .5 * broke, .5, seed=8)
        f.bloom(.5, 180)
        if i == 12:
            f.hud('YEAR', '1912', 'NEW SUBWAY, OLD WALL')
        else:
            f.big(13, 'STILL WAITING', 330, 165, GOLD, 'SINCE 1870', .5)


def cover(f):
    f.t = .8
    f.view(151, -21, 36, 1330)
    town(f, True, False, ((143.6, 1),), 0)
    f.art(earth(), 0, 0)
    with f.world() as p:
        dressed(p, 137.6, 0, 1, 5.8)
        dressed(p, 163.8, 0, 3, 5.8, -1)
        car(p, 151, t=.8)
    wind(f, 124, 142, 1, 18, .9)
    f.bloom(.5, 180)
    f.s.text('SECRET', 540, 850, 230, GOLD, outline=.07, fit=960)
    f.s.text('SUBWAY', 540, 1090, 230, WHITE, outline=.07, fit=960)


def sound(m):
    m.score('time', 0, m.at(3), .8)
    m.score('night', m.at(3), m.at(6), .5)
    m.score('machine', m.at(6), m.at(9), 1)
    m.score('earth', m.at(9), m.at(11), .7)
    m.score('night', m.at(11), m.at(13), .3)
    m.score('time', m.at(13), m.seconds, .5)
    m.fx(m.rush(2.4, 300, 2200), 0, .5)
    m.fx(m.boom(1.6, 42), .05, .7)
    hoof = lambda t, n, g=.3: [m.fx(m.knock(420 + 80 * (k % 2)), t + k * .19, g, -.5 + k / n) for k in range(n)]
    hoof(.6, 8, .22)
    hoof(m.at(1), 7, .3)
    m.fx(m.whoosh(.9, 200, 2600, False), m.at(1) + 1.2, .5)
    m.fx(m.boom(1.2, 44), m.at(2) + .15, .8)
    m.fx(m.whoosh(.5, 700, 5000), m.at(2) + 1.25, .5)
    m.fx(m.boom(1.0, 60), m.at(2) + 2.66, .9)
    m.fx(m.knock(150), m.at(2) + 2.66, .9)
    for n in range(5):
        m.fx(m.rush(.28, 800, 4200), m.at(3) + .9 + n * .5, .4, n / 4 - .5)
        m.fx(m.knock(130), m.at(3) + 1.0 + n * .5, .4, n / 4 - .5)
    for n in range(10):
        m.fx(m.tick(1200 + 60 * n), m.at(4) + .05 + n * .15, .5)
    m.fx(m.groan(1.5, 60, 72), m.at(4), .6)
    for n in range(6):
        m.fx(m.knock(90), m.at(5) + .2 + n * .4, .28, n / 5 - .5)
    m.fx(m.whoosh(1.0, 300, 2400), m.at(6) + .1, .5)
    m.fx(m.boom(1.2, 58), m.at(6) + 1.1, .8)
    m.fx(m.ping(76), m.at(6) + 1.65, .4)
    m.fx(m.rumble(m.at(9) - m.at(7), 130), m.at(7), .8)
    m.fx(m.boom(1.2, 48), m.at(7) + .75, .7)
    m.fx(m.whoosh(2.0, 160, 3800), m.at(7) + 1.4, .9)
    m.fx(m.bell(.9, 1100), m.at(8) + .85, .6)
    m.fx(m.whoosh(2.0, 160, 3800, False), m.at(8) + 1.0, .9, -.3)
    for n, k in enumerate((72, 76, 79, 84, 79, 76, 81, 77)):
        m.fx(m.ping(k, .7), m.at(9) + .2 + n * .2, .4, -.4)
    m.fx(m.rush(2.0, 1800, 7000), m.at(9) + 1.4, .22, .4)
    for n in range(9):
        m.fx(m.ping(88 + n % 3 * 3, .3), m.at(10) + .1 + n * .22, .3, n / 5 - .8)
    m.fx(m.crowd(2.6), m.at(10), .4)
    m.fx(m.whoosh(.8, 300, 2400), m.at(11) + .1, .4)
    for n in range(6):
        m.fx(m.knock(210 - 12 * n), m.at(11) + 2.0 + n * .19, .6)
    m.fx(m.boom(2.2, 34), m.at(11) + 2.25, .9)
    for n in range(3):
        m.fx(m.clank(300), m.at(12) + .2 + n * .42, .5, .3)
    m.fx(m.crack(), m.at(12) + 1.55, 1.0)
    m.fx(m.explosion(1.8), m.at(12) + 1.55, .5)
    m.fx(m.ping(74, 2.4), m.at(13) + .5, .5)
