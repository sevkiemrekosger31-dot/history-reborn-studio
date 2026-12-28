"""Boston, January 15, 1919: a steel tank, two million gallons of molasses, one cold noon. Units are feet, y = 0 is the street.

The steel close-ups (lines 6 and 7) are drawn in inches."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, cl, col, eo, mix, ss

ID = 'molasses-flood'
TOPIC = 'Great Molasses Flood'
TITLE = 'A 35 MPH Wave of Molasses Once Hit Boston'
ABOUT = ('On January 15, 1919, a 50-foot steel tank in Boston burst and sent more than two million gallons of molasses through the North End. '
         'This cutaway shows how leaks, thin steel and cold weather led to it. Reports of the height of the wave differ, from 15 to 30 feet. We drew it at about 20.')
TAGS = ['Great Molasses Flood', 'Boston', '1919', 'American History', 'How It Happened']
SOURCES = [
    ('About 1 p.m., 50-foot tank, 35 mph, 21 dead and 150 hurt, train off its tracks, buildings off their foundations, salt water, brown paint',
     'https://www.boston.gov/news/100-years-ago-today-molasses-crashes-through-bostons-north-end'),
    ('Steel 0.67 inch at the bottom and 0.31 at the top, brittle below 59 F, about 40 F that day, 90 feet across, more than two million gallons',
     'https://www.history.com/articles/great-molasses-flood-science'),
    ('Leaked from day one, children with pails, painted brown, wave given as 30 feet', 'https://www.npr.org/2019/01/15/685154620/a-deadly-tsunami-of-molasses-in-bostons-north-end'),
    ('Wave given as up to 15 feet, molasses gets much thicker as it cools', 'https://www.popsci.com/science/great-molasses-flood-boston/'),
]
LINES = [
    ('A wave of *molasses*|once smashed through *Boston.*', None, .30),
    ('It came from *this* tank.|*Fifty feet* tall.', None, .28),
    ('Inside: more than|*two million gallons* of syrup.', None, .28),
    ('It leaked from *day one.*|Kids filled their *pails* with it.', None, .28),
    ("The company's fix?|Paint the tank *brown.*", None, .30),
    ('But the steel was only|*two thirds of an inch* thick.', None, .28),
    ('And in the *cold,*|it turned *brittle.*', None, .30),
    ('January 15, *1919.* Lunchtime.|A low *rumble...*', 'January fifteenth, nineteen nineteen. Lunchtime. A low rumble.', .30),
    ('and the whole tank|*bursts open.*', None, .30),
    ('The syrup comes out|at *35 miles an hour.*', None, .28),
    ('It knocks a *train* off its tracks|and *buildings* off their foundations.', None, .28),
    ('Then it cools and *thickens.*|People are *trapped.*', None, .30),
    ('*Twenty-one* never came home.', None, .34),
    ('What finally washed it away?|*Salt water* from the harbor.', None, .30),
    ("And that's how...", None, .08),
]
R, TALL = 45, 50
COLD = [(-40, '#4a5058'), (0, '#d9dfe2'), (40, '#b3c3cf'), (150, '#7f9ab0'), (400, '#51708c')]
GLOOM = [(-40, '#2a221e'), (0, '#e3c08c'), (30, '#a88f80'), (110, '#5c6675'), (300, '#2b3547')]
SYRUP, GLOW, DEEP = '#6b3110', '#f2a54a', '#2a1006'
BRICK = ['#8d4b3a', '#7b4035', '#9b6a4b', '#6d463d', '#a35b42', '#86604a']


@functools.lru_cache(None)
def houses():
    """A row of North End fronts, 300 feet long, that fits onto itself."""
    def paint(p):
        r = np.random.default_rng(3)
        x = 0
        while x < 299:
            w = min(300 - x, 20 + 12 * r.random())
            if 300 - x - w < 12:
                w = 300 - x
            h = 36 + 14 * r.random()
            tone = BRICK[int(r.random() * 6)]
            p.box(x, -2, x + w, h, p.shade(0, h, 0, 0, [(0, tone), (1, tuple(v * .62 for v in col(tone)[:3]))]))
            for y in np.arange(.8, h, .9):
                p.line([(x, y), (x + w, y)], '#2a1512', .08, .35)
            p.box(x - .5, h - 1.4, x + w + .5, h + .8, '#c8b79f')
            p.box(x - .5, h + .8, x + w + .5, h + 1.5, '#f2f5f8')                  # snow
            n = max(2, int(w // 7))
            for f_ in range(1, int(h // 11)):
                for k in range(n):
                    a = x + (k + .5) * w / n - 1.6
                    y = f_ * 10.6 + 2.4
                    p.box(a - .4, y - .5, a + 3.6, y + 6.6, '#d5c8b3')
                    p.box(a, y, a + 3.2, y + 6.2, '#ffd98a' if r.random() < .3 else '#26303c')
                    p.line([(a, y + 3.1), (a + 3.2, y + 3.1)], '#d5c8b3', .3)
                    p.box(a - .6, y - .9, a + 3.8, y - .4, '#f2f5f8')
            p.box(x + 1.5, 0, x + w - 1.5, 8.2, '#2c2320')
            p.box(x + 2.2, 1.6, x + w * .6, 7.2, '#e9b765', .8)
            p.box(x + w * .68, 0, x + w * .68 + 3.4, 7.4, '#4f6a58' if r.random() < .5 else '#6a2f28')
            tone = ['#b5473a', '#2f5f56', '#c79a3e'][int(r.random() * 3)]
            p.poly([(x + 1, 10), (x + w - 1, 10), (x + w - .2, 7.6), (x + .2, 7.6)], tone)
            x += w
    return Art(0, -2, 300, 54, 9, paint, grain=.05)


def town(f, stops, shift=0., tone=None):
    f.sky(stops)
    k = 1. if tone is None else tone[0]
    with f.world() as p:
        q = lambda c: tuple(v * k for v in col(c)[:3])
        x = 27                                                       # a steeple of the old North End, far off
        p.box(x - 4, 0, x + 4, 50, q('#77564c'))
        p.box(x - 3, 50, x + 3, 60, q('#dfe3e6'))
        p.poly([(x - 3.3, 60), (x + 3.3, 60), (x, 80)], q('#cfd5d9'))
        for n in range(16):
            a = -340 + n * 44 + shift * .4
            p.box(a, 0, a + 40, 52 + 9 * math.sin(n * 2.3), q('#8b8f98'), .75)
    for n in range(-3, 2):
        f.art(houses(), n * 300 + shift % 300 - 40, 0, tone=tone)


def street(f, dirty=0.):
    with f.world() as p:
        p.box(-900, -300, 900, 0, p.shade(0, 0, 0, -60, [(0, '#6d6a68'), (.12, '#4d4a49'), (1, '#1c1a1b')]))
        p.box(-900, -1.4, 900, 0, '#8d8a86')
        for x in range(-600, 600, 9):
            p.line([(x, -1.4), (x + 2, -4.6)], '#393635', .22, .7)
        for x in range(-600, 600, 47):
            p.disc(x, -.4, 7, '#eef2f5', squash=.13)


def elevated(p, x0, x1, tone='#3f4a4c'):
    p.box(x0, 17, x1, 19.4, tone)
    p.box(x0, 19.4, x1, 20, '#8a7a66')
    for x in np.arange(x0 + 4, x1, 5.5):
        p.line([(x, 17), (x + 2.75, 19.4), (x + 5.5, 17)], '#6f7c7e', .3)
    for x in np.arange(x0 + 10, x1, 26):
        p.box(x - .9, 0, x + .9, 17, tone)
        p.line([(x - 4, 17), (x, 12.6), (x + 4, 17)], tone, .8)


def car(p, lit=True):
    """One elevated car, 46 feet long, its wheels at y = 0."""
    for x in (-17, -11, 11, 17):
        p.disc(x, 1.4, 1.5, '#1b1a1c', edge='#7c7f86', ew=.3)
    p.box(-23, 2.4, 23, 11.2, p.shade(0, 11, 0, 2, [(0, '#7fa08c'), (1, '#33564a')]), edge='#152a24', ew=.3, r=.8)
    p.box(-23.6, 11.2, 23.6, 12.8, '#4b3a33', r=.7)
    for x in np.arange(-20.4, 20, 4.6):
        p.box(x, 6, x + 3.4, 9.8, '#ffe2a0' if lit else '#2a3038')
    p.line([(-23, 5), (23, 5)], '#f2e6c0', .35)


def syrup(p, pts, y0, y1):
    p.poly(pts, p.shade(0, y1, 0, y0, [(0, '#b5601f'), (.16, SYRUP), (.6, '#451c0a'), (1, DEEP)]))


def smooth(pts, n=9):
    """A soft curve through the points."""
    q, out = [pts[0], *pts, pts[-1]], []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]):
        for k in np.arange(n) / n:
            out.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * k + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * k ** 2 + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * k ** 3) for j in (0, 1)))
    return out + [pts[-1]]


def wave(f, front, high=21, debris=True):
    """The brown front, moving left. Its lip hangs over. Lengths are shares of the height."""
    t, h = f.t, high
    sway = lambda x: .022 * math.sin(x * 4.2 - t * 5) + .016 * math.sin(x * 2.3 + t * 3.1)
    lip = .03 * math.sin(t * 4)
    face = [(0, -.02), (-.07, .06), (-.02, .22), (.05, .40), (.02, .56), (-.12, .69), (-.32, .75 + lip), (-.47, .70 + lip), (-.53, .76 + lip), (-.45, .90 + lip), (-.22, 1.02), (.12, 1.07)]
    back = [(x, 1.05 - .22 * (1 - math.exp(-(x - .3) / .9)) + sway(x)) for x in np.arange(.45, 13, .32)]
    line = smooth(face + back)
    k0 = 9 * 8                                                          # the point where the lip turns up
    at = lambda q, k=1., dx=0.: [(front + (x * k + (1 - k) * .42 + dx) * h, y * k * h) for x, y in q]
    with f.world() as p:
        body = at(line) + [(front + 13 * h, -.4)]
        p.poly(body, p.shade(0, h * 1.05, 0, 0, [(0, '#c06a26'), (.14, '#84400f'), (.45, '#54230b'), (1, DEEP)]))
        with p.clip(body):
            p.poly(at(line[9:k0]) + at(line[9:k0], 1, .30)[::-1], '#1c0a04', .55)      # shadow under the lip
            for n, k in enumerate((.86, .85, .84, .64, .63)):            # soft light on the folds
                p.line(at(line[k0 - 12 + 3 * n:], k), GLOW, (.13, .08, .035, .10, .05)[n] * h, (.12, .15, .22, .07, .09)[n])
            r = np.random.default_rng(8)
            for a, b, c in r.random((26, 3)):
                p.disc(front + (.3 + 7 * a) * h, (.12 + .72 * b) * h, (.008 + .02 * c) * h, '#e08a3c', .4)
        p.line([(x, y - .022 * h) for x, y in at(line[k0 + 4:k0 + 60])], '#ffe3ac', .042 * h, .92)              # wet shine along the crest
        p.line([(x, y - .026 * h) for x, y in at(line[k0 + 66:])], '#ffd08a', .02 * h, .7)
        for n in range(4):                                               # strings of syrup from the lip
            x, k = -.50 + n * .075, .5 + .5 * math.sin(t * 5 + n * 2.1)
            y0, y1 = .74 + lip, .66 - (.12, .20, .09, .15)[n] * (.5 + k)
            p.poly([(front + (x + a) * h, y * h) for a, y in ((-.022, y0), (.022, y0), (.007, y1), (-.007, y1))], '#7a3a12')
            p.disc(front + x * h, y1 * h, .017 * h, '#a9561c')
        if debris:
            for n, (a, b, c) in enumerate(r.random((9, 3))):
                d = (.35 + 5 * a) * h
                with p.at(front + d, h * (.93 - .16 * (a > .15)) + .4 * math.sin(t * 5 + n), 150 * c - 75 + 14 * math.sin(t * 3 + n)):
                    if n % 3 == 0:
                        p.box(-1.7, -2.2, 1.7, 2.2, '#a06c38', edge='#2c1a10', ew=.25, r=.7)
                        p.line([(-1.7, 1), (1.7, 1)], '#2c1a10', .3)
                        p.line([(-1.7, -1), (1.7, -1)], '#2c1a10', .3)
                    else:
                        p.box(-5, -.5, 5, .5, ['#d6ac74', '#b98a55'][n % 2], edge='#4a2c18', ew=.15)


def runner(p, x, t, tone, h=5.7, face=-1):
    p.person(x, 0, h, tone, step=math.sin(t * 13 + x), arms=.42 + .25 * math.sin(t * 13 + x), lean=-11 * face, face=face)


@functools.lru_cache(None)
def shell(brown=False):
    base = '#7c5230' if brown else '#8e979f'

    def paint(p):
        light = tuple(min(1, v * 1.45) for v in col(base)[:3])
        dark = tuple(v * .45 for v in col(base)[:3])
        p.box(-R, 0, R, TALL, p.shade(-R, 0, R, 0, [(0, dark), (.27, light), (.5, base), (1, dark)]))
        for k in range(1, 7):                                          # seven rings of plates
            y = k * TALL / 7
            p.line([(-R, y), (R, y)], dark, .35)
            for a in np.linspace(-1.5, 1.5, 84):
                p.disc(R * math.sin(a), y + .55, .2, light, .9)
                p.disc(R * math.sin(a), y - .55, .2, light, .9)
        for k in range(7):
            for a in np.linspace(-1.35, 1.35, 8):
                x = R * math.sin(a + (k % 2) * .19)
                p.line([(x, k * TALL / 7), (x, (k + 1) * TALL / 7)], dark, .3)
        p.poly([(-R - 1, TALL), (R + 1, TALL), (0, TALL + 6.5)], p.shade(-R, 0, R, 0, [(0, dark), (.3, light), (1, dark)]))
        p.box(-R - 1, TALL - .6, R + 1, TALL + .8, light)
        for x in (31, 33):
            p.line([(x, 0), (x, TALL + 2)], '#2f3236', .3)
        for y in np.arange(1, TALL, 1.6):
            p.line([(31, y), (33, y)], '#2f3236', .22)
    return Art(-R - 2, -1, R + 2, TALL + 8, 13, paint, grain=.05)


@functools.lru_cache(None)
def leaks():
    def paint(p):
        r = np.random.default_rng(5)
        for a, b, c in r.random((58, 3)):
            x, y = R * math.sin(2.7 * (a - .5)), (1 + int(b * 6)) * TALL / 7
            d = min(y, 3 + 9 * c)
            p.poly([(x - .22, y), (x + .22, y), (x + .12, y - d), (x - .12, y - d)], '#4a1f0a')
            p.disc(x, y - d, .3, '#5c2a0e')
    return Art(-R - 2, -1, R + 2, TALL + 8, 13, paint)


def yard(f, stops=COLD):
    town(f, stops, -30, (.86, .88, .92))
    with f.world() as p:
        p.box(70, -300, 900, -1, '#2f5a70')                            # the harbor
        p.box(-900, -300, 72, 0, p.shade(0, 0, 0, -40, [(0, '#8b857c'), (.2, '#5d5751'), (1, '#1d1b1b')]))
        for x in range(-240, 72, 22):
            p.disc(x, -.2, 7, '#eef2f5', squash=.12)
        p.box(-R - 4, -3, R + 4, 0, '#a9a49b')


def steel(f, chill=0., crack=0.):
    """A slice through the wall, in inches: molasses on the right, Boston on the left."""
    w = .67
    f.sky([(-4, '#b6b0a6'), (0, '#cfcac0'), (4, '#dcd9d2')] if chill <= 0 else
          [(-4, tuple(mix(a, b, chill) for a, b in zip((.71, .69, .65), (.30, .46, .62)))), (4, tuple(mix(a, b, chill) for a, b in zip((.86, .85, .82), (.62, .78, .90))))])
    with f.world() as p:
        p.box(w, -9, 9, 9, p.shade(w, 0, 3.2, 0, [(0, '#8a4416'), (.4, SYRUP), (1, DEEP)]))
        for n in range(9):
            y = -3.4 + n * .85 + .06 * math.sin(f.t * 2 + n)
            p.line([(w + .1 + .12 * math.sin(k * .8 + n + f.t), y + .09 * k) for k in range(9)], GLOW, .035, .35)
        warm, cold = ('#5f666e', '#c9ced4', '#7b828a'), ('#3f6382', '#cfeaff', '#5a86a8')
        a, b, c = (tuple(mix(u, v, chill) for u, v in zip(col(x)[:3], col(y)[:3])) for x, y in zip(warm, cold))
        p.box(0, -9, w, 9, p.shade(0, 0, w, 0, [(0, a), (.35, b), (1, c)]), edge='#2c3036', ew=.03)
        r = np.random.default_rng(2)
        for u, v, q in r.random((420, 3)):                             # the grain of the metal
            p.line([(u * w * .94 + .02, -4 + 8 * v), (min(w, u * w * .94 + .02 + .1 * q), -4 + 8 * v + .03)], '#ffffff' if q > .5 else '#2c3036', .012, .35)
        if crack > 0:
            for y0, seed in ((.35, 3), (-1.15, 7), (1.65, 5)):
                g = np.random.default_rng(seed)
                pts = [(w, y0)]
                while pts[-1][0] > .02 and w - pts[-1][0] < w * crack:
                    pts.append((pts[-1][0] - .07 - .05 * g.random(), pts[-1][1] + .26 * (g.random() - .5)))
                p.line(pts, '#0d1318', .055)
                p.line([(x - .012, y + .02) for x, y in pts], '#ffffff', .012, .7)
                for x, y in pts[1::2]:
                    p.line([(x, y), (x - .06, y + .16 * (g.random() - .3))], '#0d1318', .026)
        if chill > .3:
            for u, v, q in r.random((150, 3)):                         # frost
                x, y, s = -.02 - .30 * u * u, -3.4 + 6.6 * v, .03 + .06 * q
                for a in (0, 60, 120):
                    c_, s_ = s * math.cos(math.radians(a)), s * math.sin(math.radians(a))
                    p.line([(x - c_, y - s_), (x + c_, y + s_)], '#ffffff', .012, chill)


def draw(f):
    i, x = f.i, None
    if i in (0, 14):
        f.view(-6, 23, 15 + (.6 * cl(f.t / 3) if i == 0 else 0))
        f.shake(3.5)
        town(f, GLOOM, 20, (1, .86, .76))
        street(f)
        u = f.t if i == 0 else 0
        front = 5 - 5.5 * u
        with f.world() as p:
            elevated(p, -120, front + 6)
            for n in range(3):                                         # what is left of the line, over the wave
                with p.at(front + 15 + n * 20, 25 - n * 2, -16 + 7 * n):
                    p.box(-9, -1.2, 9, 1.2, '#3f4a4c', edge='#8a9496', ew=.2)
            with p.at(front - 9, 25.5 + 1.6 * math.sin(u * 2), 17 + 4 * u):
                car(p)
            for n, (x, t) in enumerate(((-36, '#5f86c4'), (-28, '#e0604a'), (-19.5, '#f0d7a8'))):
                runner(p, x - 4.4 * u, f.t + n, t, (6.4, 5.8, 6.4)[n])
        wave(f, front, 25)
        f.bloom(.4, 190)
        if i == 0:
            f.big(0, 'MOLASSES', 300, 210, GOLD, delay=-.3)
            f.big(0, 'AT 35 MPH', 455, 150, WHITE, delay=-.3)
    elif i in (1, 2):
        cy, z = f.track([(1, (24, 10.2)), (2, (25, 11.2))], 1.0)
        f.view(0, cy, z)
        yard(f)
        level = 47 * ss(f.since(2, .25) / 1.9) if i == 2 else 0
        peel = f.k(2, .05, .7)
        if i == 2:
            with f.world() as p:
                p.box(-R, 0, R, TALL, '#231c1a')
                for k in range(1, 7):
                    p.line([(-R, k * TALL / 7), (R, k * TALL / 7)], '#4b4440', .4)
                p.poly([(-R - 1, TALL), (R + 1, TALL), (0, TALL + 6.5)], '#4b4f55')
                if level > .2:
                    top = [(q, level + .5 * math.sin(q * .2 + f.t * 4)) for q in np.linspace(-R, R, 50)]
                    syrup(p, [(-R, 0)] + top + [(R, 0)], 0, max(12, level))
                    p.line(top, '#ffd896', .8, .8)
                    p.line([(q, y * .86) for q, y in top], GLOW, .4, .35)
                    for n in range(30):
                        v = (n * .137 + f.t * .16) % 1
                        p.disc(-42 + (n * 37) % 84, level * v, .4 + .5 * (n % 3), '#d98a3c', .5 * (1 - v))
                p.line([(18, TALL + 9), (18, level)], '#8a4416', 1.6, .95 * (1 - f.k(2, 1.9, .3)))
                p.line([(70, 14), (52, TALL + 10), (18, TALL + 9)], '#5a5f66', 1.7)
                p.box(-R - .8, 0, -R, TALL, '#aeb6bd')
                p.box(R, 0, R + .8, TALL, '#aeb6bd')
        if peel < 1:
            f.art(shell(), 0, 0, keep=(mix(-50, 50, peel) if peel > 0 else None, None))
        with f.world() as p:
            for n, (x, t) in enumerate(((-54, '#2b3140'), (-50.5, '#5a2a22'), (51, '#3a3324'))):
                p.person(x, 0, 5.7, t, arms=.75 if n == 0 else .1, face=1 if x < 0 else -1)
        f.bloom(.35, 200)
        k = f.k(1, .9, .3)
        if i == 1:
            f.arrow((-50, 25), (-50, 50), GOLD, 13, k)
            f.arrow((-50, 25), (-50, 0), GOLD, 13, k)
            f.big(1, '50 FEET', 430, 200, GOLD, delay=.9)
        else:
            f.hud('GALLONS OF MOLASSES', f'{2300000 * level / 47:,.0f}')
    elif i == 3:
        u = f.since(3)
        f.view(-38.6, 7.6, mix(47, 51, ss(u / 3)))
        yard(f)
        f.art(shell(), 0, 0)
        f.art(leaks(), 0, 0)
        with f.world() as p:
            for n, (x, top) in enumerate(((-43, 14.3), (-40.4, 14.3), (-36.6, 14.3), (-33.4, 7.1), (-30.8, 14.3))):
                p.poly([(x - .32, top), (x + .32, top), (x + .16, .1), (x - .16, .1)], p.shade(x - .3, 0, x + .3, 0, [(0, '#3a1608'), (.4, '#c06c26'), (1, '#4a1f0a')]))
                for m in range(3):
                    v = (f.t * .7 + m / 3 + n * .21) % 1
                    p.disc(x, top * (1 - v * v), .30 + .1 * (m % 2), '#8a4416')
                p.disc(x, .1, 1.5 + .25 * n % 1, SYRUP, squash=.18)
            for n, (x, h, t) in enumerate(((-44.6, 4.0, '#a33a2e'), (-38.4, 4.4, '#2f5f7a'), (-34.9, 3.7, '#3f6a4a'))):
                p.person(x, 0, h, t, arms=.40 + .05 * math.sin(f.t * 5 + n), face=1)
                p.poly([(x - .62, h * 1.0), (x + .62, h * 1.0), (x + .34, h * 1.10), (x - .34, h * 1.10)], '#4b3a30')
                px = x + 1.75
                y = h * .30
                p.line([(px - .55, y + 1.2), (px, y + 2.1), (px + .55, y + 1.2)], '#d5dbe0', .08)
                p.poly([(px - .62, y + 1.2), (px + .62, y + 1.2), (px + .45, y), (px - .45, y)], p.shade(px - .6, 0, px + .6, 0, [(0, '#8a939b'), (.4, '#eef2f5'), (1, '#6d757c')]))
                k = cl((u - .4) / 1.6)
                p.disc(px, y + 1.2, .6, '#5a2a10', k, squash=.25)
        f.bloom(.3, 205)
        f.big(3, 'FREE MOLASSES', 430, 150, GOLD, delay=1.3)
    elif i == 4:
        u = f.since(4)
        f.view(0, 25, 10.9)
        yard(f)
        edge = mix(-48, 49, ss((u - .25) / 2.0))
        f.art(shell(), 0, 0)
        f.art(leaks(), 0, 0)
        f.art(shell(True), 0, 0, keep=(None, edge), rough=2.4)
        with f.world() as p:
            for n, y in enumerate((4, 17, 30, 42)):
                x = edge + 1.5 * math.sin(n * 2)
                if x < 47:
                    p.box(x - 5, y - .8, x + 3, y, '#c9a06a')
                    p.line([(x - 4.6, y), (x - 4.6, TALL + 1)], '#d9cfc0', .16)
                    p.line([(x + 2.6, y), (x + 2.6, TALL + 1)], '#d9cfc0', .16)
                    p.person(x - 1.5, y, 5.8, '#e9e4d8', arms=.62 + .22 * math.sin(f.t * 9 + n))
                    p.line([(x + .2, y + 4.8), (x + 2.2, y + 6 + 1.2 * math.sin(f.t * 9 + n))], '#5a3a22', .3)
                    p.box(x + 1.4, y + 5.6 + 1.2 * math.sin(f.t * 9 + n), x + 3.2, y + 6.6 + 1.2 * math.sin(f.t * 9 + n), '#4a2a16')
        f.bloom(.3, 205)
        f.big(4, 'PROBLEM HIDDEN', 430, 140, GOLD, delay=1.7)
    elif i == 5:
        u = f.since(5)
        z = math.exp(mix(math.log(120), math.log(330), ss(u / 1.0)))
        f.view(.30, .55, z)
        steel(f)
        k = f.k(5, 1.0, .3)
        with f.world() as p:
            for n in range(4):                                         # the push of the syrup
                y = -.75 + n * .85
                v = (f.t * .9 + n * .3) % 1
                p.line([(2.05 - .5 * v, y), (.95 - .12 * v, y)], '#ffd896', .07, .8)
                p.poly([(.75 - .1 * v, y), (1.0 - .1 * v, y + .14), (1.0 - .1 * v, y - .14)], '#ffd896', .8)
            q = f.k(5, 1.5, .35)                                       # a quarter, same scale
            if q > 0:
                x, y, r = -.66, .62, .4775
                p.disc(x + .03, y - .03, r * q, '#4a4a48', .5)
                p.disc(x, y, r * q, p.shade(x - r, y + r, x + r, y - r, [(0, '#f4f5f6'), (.5, '#b3b8bd'), (1, '#7c8187')]), edge='#5b6066', ew=.02)
                p.disc(x, y, r * .86 * q, None, edge='#6d7278', ew=.012)
        f.label('A QUARTER', -.66, .575, 56, WHITE, f.k(5, 1.7, .2))
        f.arrow((-.40, -.12), (-.01, -.12), RED, 16, k)
        f.arrow((1.10, -.12), (.68, -.12), RED, 16, k)
        f.big(5, 'TWO THIRDS OF AN INCH', 430, 130, GOLD, delay=1.0)
        f.bloom(.2, 225)
    elif i == 6:
        u = f.since(6)
        f.view(.24, .35, mix(340, 420, ss(u / 2.4)))
        c = ss(u / .8)
        f.shake(1.5 * f.k(6, .7, .1))
        steel(f, c, f.k(6, .62, .65))
        f.rain(90, .5, .02, '#ffffff', 3.4, -3.2, -2.2, -.05, .9)
        f.bloom(.25, 225)
        f.hud('COLD STEEL', f'{mix(68, 40, c):.0f}\u00b0F', 'BRITTLE BELOW 59\u00b0F', SKY)
    elif i in (7, 8):
        t0 = f.q[8][0] + .30
        u = (f.t - t0) * .62
        cx, cy, z = f.track([(7, (-34, 21, 12.6)), (8, (-10, 25, 8.8))], .5)
        f.view(cx, cy, z)
        f.shake(2.2 * f.k(7, 2.0, .6) + (12 * max(0, 1 - u / 1.2) if u > 0 else 0))
        yard(f, COLD if u < 0 else GLOOM)
        with f.world() as p:
            elevated(p, -220, -56 if u < .9 else -70)
        wob = .35 * math.sin(f.t * 47) * f.k(7, 2.0, .6)
        if u <= 0:
            f.art(shell(True), wob, 0)
        else:
            h = 48 / (1 + 1.5 * u)                                     # the column collapses and spreads
            w = 45 + 62 * u
            with f.world() as p:
                top = [(q, h * (1 - abs(q / w) ** 2.6) + 1.1 * math.sin(q * .3 + f.t * 11)) for q in np.linspace(-w, w, 70)]
                syrup(p, [(-w, -1)] + top + [(w, -1)], 0, h)
                p.line(top[4:-4], '#ffd896', 1.1, .8)
                p.line([(q, y * .8) for q, y in top[8:-8]], GLOW, .6, .4)
            for s in (-1, 1):                                          # the wall tears open and folds out
                f.art(shell(True), s * (3 + 46 * u), -7 * u * u, -s * (14 * u + 26 * u * u), keep=(None, -8) if s < 0 else (8, None), rough=5)
            with f.world() as p:
                with p.at(6 + 12 * u, 52 + 26 * u - 20 * u * u, 40 * u):
                    p.poly([(-38, 0), (38, 0), (0, 7)], '#8a6a50', edge='#3a2416', ew=.5)
            f.burst(0, 30, t0, 120, 92, '#8a4416', 2.6, 2.2, seed=6, gravity=60, up=False)
            f.burst(0, 34, t0, 60, 110, '#e8c08a', .9, 1.6, seed=9, gravity=60, up=False)
            with f.world() as p:                                       # the street hides what falls behind it
                p.box(-900, -300, 900, -1, p.shade(0, 0, 0, -40, [(0, '#8b857c'), (.2, '#5d5751'), (1, '#1d1b1b')]))
        with f.world() as p:
            for n, (x, t) in enumerate(((-66, '#5f86c4'), (-60, '#e0604a'), (-54.5, '#f0d7a8'))):
                if u < .1:
                    p.box(x - 1.2, 0, x + 1.2, 1.7, '#7a5230')
                    p.person(x, 0, 5.7, t, arms=.35 + .1 * math.sin(f.t * 3 + n), face=(1, -1, -1)[n])
                    p.box(x + (.8, -2.0, -2.0)[n], 3.3, x + (2.0, -.8, -.8)[n], 3.9, '#e9dcc0')
                else:
                    runner(p, x - 16 * u, f.t + n, t)
        if i == 7:                                                     # rivets fly just before it goes
            for n in range(5):
                f.burst(-44 + n * 18, 7 + 7 * (n % 4), f.q[8][0] - .75 + n * .12, 9, 40, '#ffe2a0', .5, .5, seed=n)
        f.bloom(.4, 190)
        if i == 7:
            f.hud('JANUARY 15, 1919', 'ABOUT 1 PM', 'NORTH END, BOSTON')
        else:
            f.big(8, 'BOOM', 400, 260, RED, delay=.25)
    elif i == 9:
        u = f.since(9)
        run = 51 * u                                                   # 35 mph is 51 feet a second
        f.view(-9, 17, 17)
        f.shake(3)
        town(f, GLOOM, run, (1, .86, .76))
        with f.world() as p:
            p.box(-900, -300, 900, 0, p.shade(0, 0, 0, -60, [(0, '#6d6a68'), (.12, '#4d4a49'), (1, '#1c1a1b')]))
            for n in range(-12, 12):
                x = n * 14 + run % 14
                p.line([(x, -1), (x - 3, -5)], '#393635', .5)
                p.line([(x, -9), (x + 9, -9)], '#8d8a86', .35, .5)
        front = mix(22, 3, ss(u / 2.4))
        with f.world() as p:
            for n, (x, t) in enumerate(((-37, '#5f86c4'), (-29, '#e0604a'), (-20, '#f0d7a8'))):
                runner(p, x + 2.2 * u, f.t + n, t, 6.4)
        wave(f, front, 21)
        for n in range(16):
            sy = 420 + (n * 61) % 640
            v = (f.t * 2.1 + n * .37) % 1
            f.s.c.set_source_rgba(1, 1, 1, .22 * (1 - v))
            f.s.c.rectangle(-300 + 1700 * v, sy, 190, 4)
            f.s.c.fill()
        f.bloom(.4, 190)
        f.hud('SPEED', f'{35 * cl(u / 1.4):.0f} MPH', '', RED)
    elif i == 10:
        u = f.since(10)
        front = mix(44, -58, cl(u / 3.6))
        f.view(-6, 25, mix(11.5, 10.6, cl(u / 3)))
        f.shake(4)
        town(f, GLOOM, 20, (1, .86, .76))
        street(f)
        fall = ss((u - .7) / 1.1)
        slip = ss((u - 2.2) / 1.3)
        with f.world() as p:
            elevated(p, -140, min(front + 4, 60) if u > .3 else 60)
            if front < 40:
                for n in range(int(cl((44 - front) / 100) * 6) + 1):
                    with p.at(front + 14 + n * 17, 15 - 2 * n % 5, -26 + 9 * n):
                        p.box(-8, -1.2, 8, 1.2, '#3f4a4c', edge='#8a9496', ew=.2)
            with p.at(12 - 12 * fall, mix(20, 6.5, fall), 31 * fall):
                car(p, fall < .5)
            x, h = -36 - 13 * slip, 27                                  # the firehouse leaves its foundation
            p.box(-50, 0, -22, 1.6, '#8a857c')
            with p.at(x, 1.6 + 1.2 * math.sin(slip * 3), 11 * slip):
                p.box(-13, 0, 13, h, p.shade(0, h, 0, 0, [(0, '#c0583f'), (1, '#7d3527')]), edge='#4a1f16', ew=.3)
                p.poly([(-14.5, h), (14.5, h), (0, h + 8)], '#4a4f57')
                p.box(-9, 0, -1, 10, '#2a1d18')
                p.box(1, 0, 9, 10, '#2a1d18')
                for a in (-9, -1.8, 5.4):
                    p.box(a, 15, a + 4, 22, '#ffe2a0', edge='#e6d6bd', ew=.4)
                p.box(-9, 11, 9, 13.4, '#e9dcc0')
        wave(f, front, 20)
        with f.world() as p:
            if fall > .2:                                              # the car rides in front of the wave
                with p.at(12 - 12 * fall, mix(20, 6.5, fall), 31 * fall):
                    car(p, fall < .5)
            for n, x in enumerate((-60, -54)):
                runner(p, x - 9 * u, f.t + n, ('#5f86c4', '#e0604a')[n])
        f.bloom(.4, 190)
        f.big(10, 'OFF THE TRACKS', 400, 140, RED, delay=.9)
    elif i == 11:
        u = f.since(11)
        f.view(-1.5, 4.6, mix(37, 42, ss(u / 4)))
        town(f, [(-40, '#1a1412'), (0, '#a8805c'), (24, '#5a4a4a'), (90, '#2a2f40')], 20, (.62, .52, .50))
        with f.world() as p:
            p.box(-900, -300, 900, 0, DEEP)
            for n, (x, t, a) in enumerate(((-4.6, '#f0d7a8', .60), (3.6, '#e0604a', .85), (9.4, '#7fa2d8', .9))):
                p.person(x, -.4, 6.2, t, arms=a + .08 * math.sin(f.t * 3 + n), lean=4 * math.sin(f.t * 1.6 + n))
            p.box(-22, 2.5, -6.0, 3.1, '#d6ac74', edge='#4a2c18', ew=.1)                      # a plank and two firemen
            for x, face in ((-12.6, 1), (-8.2, 1)):
                p.person(x, 3.1, 6.2, '#3f5f9a', arms=.46 + .07 * math.sin(f.t * 4 + x), lean=-6, face=face)
                p.poly([(x - .3, 8.8), (x + 1.5, 8.8), (x + .9, 9.6), (x + .1, 9.6)], '#e23b2e')
            top = [(x, 2.2 + .28 * math.sin(x * .35 + f.t * .8) + .16 * math.sin(x * .9 - f.t * .6)) for x in np.linspace(-34, 34, 90)]
            syrup(p, [(-34, -40)] + top + [(34, -40)], -8, 2.6)
            p.line(top, '#ffd896', .26, .9)
            for k in range(1, 7):
                p.line([(x, y - k * 1.0 + .2 * math.sin(x * .6 + k + f.t * .5)) for x, y in top], GLOW, .12, .42 / k)
            for n in range(7):                                         # it pulls strings
                x = (-4.4, -5.2, 3.3, 4.2, 9.1, 10, -3.8)[n]
                k = .5 + .5 * math.sin(f.t * 2 + n)
                p.line([(x, 1.8), (x + .2, 3 + .7 * k)], '#7a3a14', .32)
        f.puffs(0, 2, 12, 9, 50, 3, '#d9c2a8', .16, .12, seed=5)
        f.bloom(.35, 195)
        f.big(11, 'LIKE GLUE', 430, 190, GOLD, delay=1.0)
    elif i == 12:
        u = f.since(12)
        f.view(0, -7.6, 26)
        f.sky([(-40, '#050a12'), (0, '#1a2a40'), (10, '#22304a'), (60, '#080d1a')], .9)
        with f.world() as p:
            for n in range(26):                                        # the dark town across the water
                x, h = -30 + n * 2.4, 2 + 2.2 * abs(math.sin(n * 1.7))
                p.box(x, 0, x + 2.2, h + 1, '#0e1522')
            p.box(4.4, 0, 6.2, 9, '#0e1522')
            p.poly([(4.4, 9), (6.2, 9), (5.3, 14)], '#0e1522')
            p.box(-60, -60, 60, 0, p.shade(0, 0, 0, -30, [(0, '#1c2f47'), (1, '#04070d')]))
        for n in range(21):                                            # one light for each of them
            k = f.k(12, .04 * n, .3)
            row = n // 7
            x = -15.6 + (n % 7) * 5.2 + 1.2 * math.sin(n * 2.2) + .2 * math.sin(f.t + n)
            y = -4.6 - row * 6.0 + .12 * math.sin(f.t * 1.7 + n)
            s = 1.15 + .4 * row
            with f.world() as p:
                p.lamp(x, y + .9 * s, 3.4 * s, (1, .70, .32), .62 * k)
                p.box(x - .55 * s, y, x + .55 * s, y + 1.5 * s, '#ffca74', k, r=.18)
                p.box(x - .75 * s, y - .16, x + .75 * s, y + .08, '#5a3a22', k)
                p.line([(x, y - .4), (x, y - 1.8 * s)], '#ffb45a', .5, .25 * k)
        f.bloom(.8, 150)
        f.big(12, '21 LIVES', 430, 180, WHITE, '150 MORE WERE HURT', delay=.5)
    else:
        u = f.since(13)
        f.view(12, 17, mix(12.2, 13, ss(u / 4)))
        town(f, [(-40, '#4a5058'), (0, '#eaf2f4'), (40, '#a9cfe4'), (150, '#5f9ccb'), (400, '#3a78b0')], 20, (1, .98, .96))
        clean = mix(14, -24, ss((u - .8) / 1.8))
        with f.world() as p:
            p.box(-900, -300, 18, 0, p.shade(0, 0, 0, -50, [(0, '#8b857c'), (.2, '#5d5751'), (1, '#1d1b1b')]))
            top = [(x, 4.2 + .4 * math.sin(x * .3 + f.t * 2)) for x in np.linspace(-90, clean, 60)]
            syrup(p, [(-90, -.4)] + top + [(clean + 2, 2.6), (clean + 6, -.4)], -2, 4.4)
            p.line(top, '#ffd896', .4, .8)
            q = [(x, -3 + .5 * math.sin(x * .4 + f.t * 3)) for x in np.linspace(16, 90, 40)]
            bx, by = 38, -4.2 + .4 * math.sin(f.t * 2)                 # the fireboat
            p.poly([(bx - 20, by + 8), (bx - 17, by - 2), (bx + 20, by - 2), (bx + 22, by + 7)], '#a3322a', edge='#4a1410', ew=.3)
            p.box(bx - 19.6, by + 6.6, bx + 21.8, by + 7.8, '#f2ede0')
            p.box(bx - 6, by + 7.8, bx + 12, by + 15, '#f2ede0', edge='#8a857c', ew=.2)
            for a in (-3, 2, 7):
                p.box(bx + a, by + 10, bx + a + 3, by + 13, '#2a3f55')
            p.box(bx + 1, by + 15, bx + 7, by + 25, '#c79a3e')
            p.box(bx + 1, by + 23, bx + 7, by + 25.6, '#1d1b1b')
            p.person(bx - 12, by + 7.8, 6, '#1f2c44', arms=.6, face=-1)
            p.line([(bx - 14, by + 11), (bx - 19, by + 14)], '#c9a44a', .8)
            p.poly(q + [(90, -90), (16, -90)], p.shade(0, -3, 0, -40, [(0, '#2f86ad', .95), (1, '#0b2c40')]))
            p.line(q, '#e6f7ff', .4, .8)
            for n in range(3):                                         # three jets of harbor water
                x0, y0, x1 = bx - 19, by + 14, clean + 3 - n * 5
                arc = [(mix(x0, x1, k), y0 * (1 - k) + (26 + 7 * n) * 4 * k * (1 - k) * .72) for k in np.linspace(0, 1, 34)]
                k = cl(u / .6)
                part = arc[:max(2, int(34 * k))]
                p.line(part, '#bfe6fa', 1.9 - .3 * n, .55)
                p.line(part, '#ffffff', .8, .85)
                for m in range(14):
                    v = (f.t * 1.7 + m / 14 + n * .1) % 1
                    if v < k:
                        a = arc[int(v * 33)]
                        p.disc(a[0] + math.sin(m * 9), a[1] + math.cos(m * 7), .5, '#ffffff', .7)
        f.puffs(clean, 1, 26, 8, 16, 3.4, '#eaf7ff', .6 * cl(u - .5), .9, seed=4)
        f.puffs(38 + 4, 20, 10, 24, 5, 4, '#5a5a60', .5, .3, drift=14, seed=7)
        f.bloom(.3, 215)
        f.big(13, 'SALT WATER', 420, 180, SKY, delay=1.9)


def cover(f):
    f.view(-7, 24, 16.4, 1090)
    town(f, GLOOM, 20, (1, .86, .76))
    street(f)
    with f.world() as p:
        elevated(p, -120, 10)
        with p.at(-7, 27.6, 19):
            car(p)
        for n, (x, t) in enumerate(((-36, '#5f86c4'), (-28, '#e0604a'), (-19.4, '#f0d7a8'))):
            runner(p, x, .4 + n, t, 6.6)
    wave(f, 5, 26)
    f.bloom(.4, 190)
    f.s.text('MOLASSES', 540, 375, 250, GOLD, outline=.07, fit=1000)
    f.s.text('AT 35 MPH', 540, 1705, 230, WHITE, outline=.07, fit=1000)


def sound(m):
    m.score('time', 0, m.at(7), .8)
    m.score('night', m.at(7), m.at(8), .2)
    m.score('deep', m.at(8), m.at(12))
    m.score('time', m.at(12), m.seconds, 0)
    m.fx(m.rush(m.at(1) + .4, 90, 900), 0, 1.0)
    m.fx(m.rumble(m.at(1) + .4, 110), 0, 1.2)
    m.fx(m.groan(1.6, 90, 60), .2, .9)
    m.fx(m.whoosh(1, 250, 4000), m.at(1), .4)
    m.fx(m.boom(1.6), m.at(1) + .9, .7)
    m.fx(m.rush(2.0, 120, 700), m.at(2) + .2, .7)
    for n in range(12):
        m.fx(m.knock(600 + 90 * (n % 4)), m.at(3) + .1 + n * .24, .16, (n % 5 - 2) * .3)
    m.fx(m.ping(79), m.at(3) + 1.3, .4)
    for n in range(5):
        m.fx(m.whoosh(.45, 900, 3000, n % 2 == 0), m.at(4) + .3 + n * .42, .35, n / 3 - .6)
    m.fx(m.whoosh(1, 200, 5000), m.at(5) + .05, .5)
    m.fx(m.clank(300), m.at(5) + 1.0, .5)
    m.fx(m.ping(83, .8), m.at(5) + 1.55, .35)
    m.fx(m.rush(1.6, 1500, 7000), m.at(6), .16)
    for d in (.65, .82, 1.0, 1.2):
        m.fx(m.crack(), m.at(6) + d, .5)
    m.fx(m.rumble(m.at(8) - m.at(7) + .3, 80), m.at(7) + .8, 1.8)
    for n in range(7):
        m.fx(m.tick(900 + 120 * n), m.at(8) - .85 + n * .12, 1.0, n / 4 - .8)
    m.fx(m.explosion(3.4), m.at(8) + .22, 1.3)
    m.fx(m.groan(1.8, 110, 50), m.at(8) + .25, 1.2)
    m.fx(m.rush(m.at(11) - m.at(8), 80, 800), m.at(8) + .3, 1.0)
    m.fx(m.whoosh(1.2, 150, 2500), m.at(9), .6)
    m.fx(m.clank(160), m.at(10) + .8, .8)
    m.fx(m.groan(1.8, 80, 46), m.at(10) + .8, 1.1)
    m.fx(m.explosion(2.4), m.at(10) + 1.7, .7)
    m.fx(m.crack(), m.at(10) + 2.5, .7)
    m.fx(m.rush(2, 80, 300), m.at(11), .6)
    m.fx(m.bell(2.6, 330), m.at(12) + .1, .8)
    m.fx(m.rush(m.at(14) - m.at(13), 700, 6000), m.at(13), .45)
    m.fx(m.horn(1.4, 146), m.at(13) + .2, .35)
    m.fx(m.ping(76), m.at(13) + 1.9, .4)
