"""The sticky rice in the mortar of the Great Wall. Units are feet; the crystals have their own small world."""
import functools
import math

import numpy as np

from studio.cut import GOLD, GREEN, RED, SKY, WHITE, Art, Pen, cl, eo, mix, ss

ID = 'great-wall-rice'
TOPIC = 'Great Wall of China'
TITLE = 'The Great Wall of China Is Held Together With Rice'
ABOUT = ('Around 600 years ago, builders in Ming dynasty China boiled sticky rice and stirred it into lime to glue bricks together. '
         'This cutaway opens the Great Wall, zooms into the white joints and shows what chemists found in 2010: '
         'rice keeps the crystals tiny and tight. Not every part of the wall was built this way. The crystals are drawn simplified.')
TAGS = ['Great Wall of China', 'Ming Dynasty', 'Ancient Engineering', 'China History', 'How It Was Built']
SOURCES = [
    ('Sticky rice in the mortar of the Ming wall, oldest sections of rammed earth, 13,170 miles in all', 'https://www.smithsonianmag.com/history/sticky-rice-mortar-view-space-and-more-fun-facts-about-chinas-great-wall-180962197/'),
    ('Slaked lime mixed with sticky rice soup in Ming sections of the wall, tight crystals, little water gets through', 'https://ceramics.org/ceramic-tech-today/ming-dynasty-sticky-rice-mortar/'),
    ('Smaller crystals, water resistant, the tomb a bulldozer could not break, rice mortar used again on an 800-year-old bridge', 'https://www.nationalgeographic.com/history/article/100608-sticky-rice-mortar-china-science'),
    ('The 2010 study led by Bingjian Zhang and the role of the rice starch', 'https://www.eurekalert.org/news-releases/581654'),
    ('Brick walls about six to eight meters high with a core of rammed earth, stones and debris', 'https://link.springer.com/article/10.1186/s43238-022-00047-z'),
    ('Lime mortar and sticky rice between the bricks, older walls of rammed earth', 'https://www.travelchinaguide.com/china_great_wall/construction/material.htm'),
]
LINES = [
    ('The *Great Wall* of China|is held together with *rice.*', None, .30),
    ('Cut it open. *Brick* on the outside,|*earth and rubble* in the middle.', None, .28),
    ('But look at the *white stuff*|between the bricks.', None, .28),
    ('About *600 years ago,* builders|boiled *sticky rice* into a soup...', 'About six hundred years ago, builders boiled sticky rice into a soup...', .22),
    ('and stirred it|into *lime.*', None, .28),
    ('For centuries, nobody could say|why it held so *well.*', None, .28),
    ('Then, in *2010,* chemists|put it under a *microscope.*', 'Then, in twenty ten, chemists put it under a microscope.', .28),
    ('Plain lime grows|*big,* loose crystals.', None, .26),
    ('But rice keeps them *tiny...*|and packed in *tight.*', None, .28),
    ('So *water*|can hardly get in.', None, .28),
    ('One tomb made this way|even beat a *bulldozer.*', None, .30),
    ('The *oldest* walls, though,|are just packed *earth.*', None, .28),
    ('Add up every wall, and you get|more than *13,000 miles.*', 'Add up every wall, and you get more than thirteen thousand miles.', .28),
    ('And to fix an 800-year-old *bridge,*|experts cooked rice *again.*', 'And to fix an eight hundred year old bridge, experts cooked rice again.', .30),
    ('So, believe it or not...', None, .08),
]
BRICK = ('#8d8a86', '#7c7a78', '#98938c', '#86807a', '#a09a92')
MORTAR = '#fdfaf0'


def grain(p, x, y, turn, s=1., tone='#ffffff'):
    """One grain of cooked rice."""
    with p.at(x, y, turn, s):
        p.disc(0, 0, .30, '#cfc6ae', squash=.46)
        p.disc(-.01, .02, .27, tone, squash=.42)


def smooth(pts, n=60):
    q = np.array(pts, float)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
    s = np.linspace(0, d[-1], n)
    x, y = np.interp(s, d, q[:, 0]), np.interp(s, d, q[:, 1])
    for _ in range(5):
        x[1:-1], y[1:-1] = (x[:-2] + 2 * x[1:-1] + x[2:]) / 4, (y[:-2] + 2 * y[1:-1] + y[2:]) / 4
    return list(zip(x, y))


# --- the wall ------------------------------------------------------------------------------
OUT = lambda y: 10.6 - 2.0 * cl((y - 5) / 21)                   # half the width at a height
SECTION = [(-11.6, 0), (11.6, 0), (11.6, 5), (OUT(5), 5), (OUT(26), 26), (OUT(26), 30), (6.9, 30), (6.9, 27.2), (-6.9, 27.2), (-6.9, 33), (-OUT(26), 33), (-OUT(26), 26), (-OUT(5), 5), (-11.6, 5)]


def bricks(p, x0, x1, y0, y1, w=1.5, h=.58, seed=1, lean=None, joint=.13):
    """Courses of grey brick in white mortar."""
    r = np.random.default_rng(seed)
    y, k = y0, 0
    while y < y1 - .1:
        a, b = (x0, x1) if lean is None else lean(y)
        x = a - (w / 2 if k % 2 else 0)
        while x < b:
            lo, hi = max(a, x), min(b, x + w)
            if hi - lo > .22:
                p.box(lo + joint / 2, y + joint / 2, hi - joint / 2, min(y1, y + h) - joint / 2, BRICK[int(r.random() * 5)], r=.06)
            x += w
        y, k = y + h, k + 1


def rubble(p, x0, x1, y0, y1, n=230, seed=3):
    r = np.random.default_rng(seed)
    p.box(x0, y0, x1, y1, p.shade(0, y1, 0, y0, [(0, '#a5814f'), (1, '#7a5a34')]))
    for a, b, c in r.random((n * 2, 3)):
        p.disc(mix(x0, x1, a), mix(y0, y1, b), .06 + .12 * c, ('#c9a870', '#5e4426')[int(c * 2)], .7)
    for a, b, c in r.random((n, 3)):
        x, y, s = mix(x0 + .5, x1 - .5, a), mix(y0 + .4, y1 - .4, b), .25 + .85 * c * c
        q = [(x + s * (.8 + .3 * math.sin(k * 5 + 9 * c)) * math.cos(k * 1.05), y + s * .72 * (.8 + .3 * math.cos(k * 3 + 7 * a)) * math.sin(k * 1.05)) for k in range(6)]
        p.poly(q, ('#8f8a80', '#a79f8e', '#77716a', '#b5a88c')[int(c * 97) % 4], edge='#4a3a26', ew=.07)


@functools.lru_cache(None)
def section():
    """The wall cut across: stone feet, brick skins, a core of earth and rubble."""
    def paint(p):
        p.poly(SECTION, MORTAR)
        with p.clip(SECTION):
            r = np.random.default_rng(5)
            for row in range(2):
                x = -11.6
                while x < 11.6:
                    w = 2.6 + 2.2 * r.random()
                    p.box(x + .10, row * 2.5 + .10, min(11.6, x + w) - .10, row * 2.5 + 2.40, p.shade(0, row * 2.5 + 2.5, 0, row * 2.5, [(0, '#b9b2a6'), (1, '#857e74')]), r=.2)
                    x += w
            with p.clip([(-OUT(5) + 3.2, 5), (OUT(5) - 3.2, 5), (OUT(26) - 3.0, 25.8), (-OUT(26) + 3.0, 25.8)]):
                rubble(p, -9, 9, 5, 26)
            bricks(p, 0, 0, 5, 26, seed=2, lean=lambda y: (-OUT(y) + .06, -OUT(y) + 3.2))
            bricks(p, 0, 0, 5, 26, seed=4, lean=lambda y: (OUT(y) - 3.2, OUT(y) - .06))
            bricks(p, -8.6, 8.6, 25.9, 27.2, 1.5, .62, 6)
            bricks(p, -8.6, -6.9, 27.2, 33, .85, .58, 7)
            bricks(p, 6.9, 8.6, 27.2, 30, .85, .58, 8)
            p.box(-8.7, 29.4, -6.8, 30.5, '#2a241e')
        p.poly(SECTION, None, edge='#3a332c', ew=.22)
    return Art(-12.5, -.3, 12.5, 33.6, 34, paint, grain=.10)


@functools.lru_cache(None)
def face():
    """The same stretch seen from the front, before it is cut."""
    def paint(p):
        p.box(-30, 0, 30, 27.2, MORTAR)
        r = np.random.default_rng(9)
        for row in range(2):
            x = -30
            while x < 30:
                w = 3 + 2.4 * r.random()
                p.box(x + .10, row * 2.5 + .10, min(30, x + w) - .10, row * 2.5 + 2.40, p.shade(0, row * 2.5 + 2.5, 0, row * 2.5, [(0, '#b9b2a6'), (1, '#857e74')]), r=.2)
                x += w
        bricks(p, -30, 30, 5, 27.2, seed=11)
        p.box(-30, 26.6, 30, 27.4, '#b9b2a6', edge='#4a433a', ew=.12)
        for k in range(-5, 5):
            x = k * 6.4
            p.box(x, 27.4, x + 4.4, 33, MORTAR)
            bricks(p, x, x + 4.4, 27.4, 33, 1.5, .58, 20 + k)
            p.box(x + 1.7, 29.2, x + 2.7, 30.6, '#1c1814')
            p.box(x, 27.4, x + 4.4, 33, None, edge='#3a332c', ew=.16)
        for a, b, c in r.random((50, 3)):
            p.disc(-30 + 60 * a, 1 + 26 * b, .3 + 1.6 * c, '#4a4a34', .10, squash=.8)
    return Art(-30, 0, 30, 33.2, 30, paint, grain=.12)


def ridge(k):
    """Heights of one mountain range, in its own units."""
    r = np.random.default_rng(40 + k)
    a, b = r.random(6) * 6.28, r.random(6)
    return lambda x: 26 - 11 * k + sum((13 - 1.6 * k) / (m + 1.2) * math.sin(x * (.028 + .024 * m) * (1 + .2 * b[m]) + a[m]) for m in range(6))


@functools.lru_cache(None)
def mountains(dry=False):
    """Green ranges with the wall running along them."""
    greens = (('#7fa58f', '#5f8a78'), ('#56886a', '#3a6a52'), ('#3a6b45', '#234a30'), ('#27502f', '#12301c')) if not dry else (
        ('#c9a884', '#b08a64'), ('#c29562', '#a07444'), ('#b07f48', '#8a5a2c'), ('#8f6234', '#5f3f20'))

    def paint(p):
        xs = np.linspace(-130, 130, 420)
        for k in range(4):
            h = ridge(k)
            p.poly([(x, h(x)) for x in xs] + [(130, -70), (-130, -70)], p.shade(0, 40 - 11 * k, 0, -14 - 11 * k, [(0, greens[k][0]), (1, greens[k][1])]))
            r = np.random.default_rng(k)
            for a, b, c in r.random((260, 3)):                    # trees
                x = -130 + 260 * a
                p.disc(x, h(x) - 1 - 26 * b, .4 + (.5 + .25 * k) * c, greens[k][int(c * 7) % 2], .55)
            if k in (1, 2) and not dry:
                s = 1. + .5 * (k - 1)
                p.poly([(x, h(x) + 2.3 * s) for x in xs] + [(x, h(x) - .8) for x in xs[::-1]], '#cdbf9e', edge='#5a5140', ew=.16)
                p.line([(x, h(x) + 1.0 * s) for x in xs], '#8f8468', .22)
                for x in np.arange(-129, 129, 1.7 * s):
                    p.box(x, h(x) + 2.2 * s, x + 1.0 * s, h(x) + 3.1 * s, '#cdbf9e', edge='#5a5140', ew=.10)
                for x in np.arange(-118 + 9 * k, 125, 31):
                    y = h(x)
                    p.box(x - 2.7 * s, y - 1.5, x + 2.7 * s, y + 6.2 * s, '#d6c8a6', edge='#5a5140', ew=.18)
                    for q in (-1.5, 0, 1.5):
                        p.box(x + (q - .35) * s, y + 2.9 * s, x + (q + .35) * s, y + 4.3 * s, '#3a3226')
                        p.box(x + (q * 1.2 - .5) * s, y + 6.2 * s, x + (q * 1.2 + .5) * s, y + 7.3 * s, '#d6c8a6', edge='#5a5140', ew=.12)
    return Art(-130, -70, 130, 50, 9, paint, grain=.12)


DAWN = [(-40, '#35614a'), (10, '#ffe2a8'), (34, '#f7b98a'), (62, '#9fb8c4'), (130, '#4f86a8')]


def land(f, x=0., z=11., y=22., mid=880, tone=None, sky=DAWN, dry=False):
    f.view(x, y, z, mid)
    f.sky(sky)
    f.puffs(x - 20, 44, 20, 6, 190, 13, '#ffffff', .28, .03, drift=16, seed=3)
    f.art(mountains(dry), 0, 0, tone=tone)


# --- people and pots --------------------------------------------------------------------------
def worker(p, x, y, h=5.6, kind=0, arms=.4, step=0., lean=0., face=1):
    tone = ('#4a6a8a', '#8a5a3c', '#6a7a4a', '#7a4a4a')[kind % 4]
    p.person(x, y, h, '#3a2c24', arms=arms, step=step, lean=lean, face=face)
    with p.at(x, y, lean, h, sx=h * face):
        p.poly([(-.12, .80), (.12, .80), (.16, .36), (-.16, .36)], tone)
        p.poly([(-.03, .80), (.03, .80), (.10, .36), (.02, .36)], '#efe6d0', .5)
        p.line([(-.14, .54), (.14, .54)], '#2a201a', .035)
        p.disc(0, .925, .078, '#dcae82')
        p.poly([(-.082, .935), (.082, .935), (.065, 1.0), (-.065, 1.0)], '#2a2a34')
        p.disc(0, 1.015, .032, '#2a2a34')


def cauldron(p, x, y, s=1., turn=0., full=1.):
    """An iron pot, mouth at the top; (x, y) is the middle of its rim."""
    with p.at(x, y, turn, s):
        bowl = [(2.2 * math.cos(a), 2.3 * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 34)]
        p.poly(bowl, p.shade(-2.2, 0, 2.2, 0, [(0, '#1c2024'), (.3, '#6a737c'), (.6, '#3a4148'), (1, '#14171a')]), edge='#0c0e10', ew=.10)
        p.box(-2.4, -.12, 2.4, .22, '#59626b', edge='#0c0e10', ew=.08, r=.1)
        for q in (-1, 1):
            p.disc(q * 2.35, -.55, .32, None, edge='#59626b', ew=.14)
        if full:
            p.disc(0, .14, 2.08, '#efe8d4', squash=.16)
            for a, b, c in np.random.default_rng(4).random((46, 3)):
                q = 1.9 * b ** .5
                grain(p, q * math.cos(6.28 * a), .16 + .26 * q * math.sin(6.28 * a) * .5, 180 * c, .62)


def pour(f, pts, w=.55, n=130, seed=2, size=.55):
    """Rice soup running along a path: a white rope with grains in it."""
    q = smooth(pts, 40)
    with f.world() as p:
        p.line(q, '#d9d0b8', w * 1.25)
        p.line(q, '#fbf7ea', w)
        for a, b, c in np.random.default_rng(seed).random((n, 3)):
            u = (a + f.t * (.55 + .2 * b)) % 1 * (len(q) - 1)
            k = int(u)
            x, y = mix(q[k][0], q[min(len(q) - 1, k + 1)][0], u - k), mix(q[k][1], q[min(len(q) - 1, k + 1)][1], u - k)
            grain(p, x + (b - .5) * w * 1.1, y + (c - .5) * .3, 60 + 60 * c, size)


# --- crystals -----------------------------------------------------------------------------------
def rhomb(p, x, y, s, turn, light=1.):
    """A lime crystal: three faces."""
    if s < .01:
        return
    with p.at(x, y, turn, s):
        a, b, c, d = (-1, -.45), (.35, -.75), (1, .1), (-.3, .42)
        up = (.18, .52)
        t = lambda q: (q[0] + up[0], q[1] + up[1])
        k = lambda v: tuple(cl(q * light) for q in v)
        p.poly([a, b, t(b), t(a)], k((.72, .80, .86)), edge='#3a5a6a', ew=.04)
        p.poly([b, c, t(c), t(b)], k((.50, .62, .72)), edge='#3a5a6a', ew=.04)
        p.poly([t(a), t(b), t(c), t(d)], k((.93, .97, 1.)), edge='#3a5a6a', ew=.04)


def crystals(f, tiny, x0=-6, x1=6, y0=-7.5, y1=8.5, k=1.):
    """Plain lime on the left setting (big, with gaps) or rice lime (small, no gaps)."""
    with f.world() as p:
        r = np.random.default_rng(12)
        if not tiny:
            spots = []
            for a, b, c in r.random((900, 3)):
                s = .95 + .75 * c
                x, y = mix(x0, x1, a), mix(y0, y1, b)
                if all(math.hypot(x - u, y - v) > (s + w) * .80 for u, v, w, _ in spots):
                    spots.append((x, y, s, 360 * c * 7))
            for x, y, s, turn in sorted(spots, key=lambda q: -q[1]):
                g = eo(cl(k * 1.7 - .7 * abs(math.sin(x * 3 + y))))
                rhomb(p, x, y, s * g, turn + 2 * math.sin(f.t + x), 1)
        else:
            step = .46
            for row in range(int((y1 - y0) / (step * .78)) + 1):
                y = y1 - row * step * .78
                for q in range(int((x1 - x0) / step) + 2):
                    x = x0 + (q + .5 * (row % 2)) * step
                    h = math.sin(q * 12.9 + row * 78.2) * 43758.5 % 1
                    g = eo(cl(k * 1.8 - .8 * h))
                    if g > 0:
                        rhomb(p, x + .07 * (h - .5), y, .34 * g, 60 * h, .86 + .22 * h)
            for m in range(9):                                     # threads of rice starch run between them
                pts = [(x, mix(y0, y1, (m + .5) / 9) + .55 * math.sin(x * 1.1 + m * 2.2) + .25 * math.sin(x * 2.7 + m)) for x in np.linspace(x0, x1, 60)]
                n = int(60 * cl(k * 1.4 - .05 * m))
                if n > 1:
                    p.line(pts[:n], '#7a5a10', .17, .55)
                    p.line(pts[:n], '#ffd86a', .10, .95)


# --- pictures --------------------------------------------------------------------------------------
def hero(f, u=0., z=25.4, mid=900):
    land(f, 6 + 3 * u, 11.4, 25, mid - 40)
    f.view(1.6, 16.2, z + 1.0 * u, mid)
    with f.world() as p:
        p.box(-40, -60, 40, 0, p.shade(0, 0, 0, -22, [(0, '#4a7a3c'), (.08, '#6a5030'), (1, '#1c130c')]))
        for k in range(70):
            x = -18 + (k * 37 % 360) / 10
            p.line([(x, 0), (x + .3 * math.sin(k), .9 + .5 * (k % 3))], '#5f9a4a', .16)
        p.disc(1.4, -.1, 13, '#0c0806', .4, squash=.06)
    f.art(section(), 0, 0)
    with f.world() as p:
        for a, b, c in np.random.default_rng(7).random((150, 3)):    # grains show in the open joints
            left = a < .5
            y = 5.4 + 20 * b
            x = (-OUT(y) + 3.1 * c) if left else (OUT(y) - 3.1 * c)
            y = 5 + .58 * round((y - 5) / .58)
            grain(p, x, y, 25 * (c - .5), .50)
    pour(f, [(12.9, 39.8), (9.8, 41.0), (6.6, 40.2), (4.6, 37.6), (3.4, 33.2), (3.0, 28.6)], 2.1, 200, 3, 1.5)
    with f.world() as p:
        q = [(-5.6 + 1.0 * v + .1 * math.sin(v * 7 + f.t * 3), 27.2 + 3.4 * math.sin(math.pi * v / 12) ** .8) for v in np.linspace(0, 12, 40)]
        p.poly(q + [(6.4, 27.2), (-5.6, 27.2)], '#fbf7ea', edge='#d9d0b8', ew=.14)
        for a, b, c in np.random.default_rng(3).random((130, 3)):
            v = .4 + 11.2 * a
            grain(p, -5.6 + v, 27.4 + (3.0 * math.sin(math.pi * v / 12) ** .8) * b, 180 * c, 1.45)
        for a, b, c in np.random.default_rng(9).random((26, 3)):      # some of it runs over
            v = (a + f.t * .5) % 1
            grain(p, 5.0 + 1.5 * v + .4 * c, 30.4 - 2.6 * v * v, 200 * v + 90 * c, 1.3)
        cauldron(p, 13.0, 39.6, 2.3, 66 + 2 * math.sin(f.t * 2.4), 0)
        worker(p, -13.4, 0, 5.7, 0, arms=.9, face=1)
    f.puffs(9.4, 42, 16, 8, 5, 2.0, '#ffffff', .42, .4, seed=6)
    f.bloom(.3, 215)


def draw(f):
    i, n = f.i, f.q[f.i][1] - f.q[f.i][0]
    if i in (0, 14):
        hero(f, cl(f.t / 3) if i == 0 else 0)
        if i == 0:
            f.big(0, 'GLUED WITH RICE', 255, 170, WHITE, delay=-.3)
    elif i == 1:
        x, y, z = f.track([(1, (0, 15.5, 27)), ((1, .2 * n), (0, 15.2, 38))], 1.0)
        land(f, -20, 9.5, 18, 760)
        f.view(x, y, z, 900)
        peel = f.k(1, .16 * n, .55 * n)
        with f.world() as p:
            p.box(-60, -60, 60, 0, p.shade(0, 0, 0, -22, [(0, '#4a7a3c'), (.08, '#6a5030'), (1, '#1c130c')]))
        f.art(section(), 0, 0)
        if peel < 1:
            f.art(face(), 0, 0, keep=(mix(-31, 14, peel), None), rough=.6)
            with f.world() as p:
                e = mix(-31, 14, peel)
                p.line([(e, 0), (e, 33)], '#ffffff', .35, .8 * (peel > 0))
        with f.world() as p:
            worker(p, -14.2, 0, 5.7, 1, arms=.1)
        f.bloom(.25, 220)
        k = f.k(1, .38 * n, .25)
        f.tag('BRICK', -10.6, 21.5, WHITE, k, 60, 'c')
        f.tag('BRICK', 10.6, 21.5, WHITE, f.k(1, .72 * n, .2), 60, 'c')
        f.tag('EARTH + RUBBLE', 0, 13.2, GOLD, f.k(1, .66 * n, .25), 66, 'c')
    elif i == 2:
        x, y, z = f.track([(2, (-7.6, 15.2, 60)), ((2, .12 * n), (-8.05, 15.32, 330))], 1.0)
        f.view(x, y, z, 860)
        f.sky([(0, '#4a4034'), (30, '#5a5044')])
        with f.world() as p:                                         # sharp bricks for the close view
            p.box(-40, -20, 24, 50, MORTAR)
            r = np.random.default_rng(3)
            w, h, j = 1.5, .58, .15
            wide = z < 150
            for row in range(-34, 36) if wide else range(-10, 14):
                yy = 14.96 + row * h
                for q in range(-9, 10) if wide else range(-6, 7):
                    xx = -8.2 + q * w + (w / 2 if row % 2 else 0)
                    tone = BRICK[(q * 3 + row * 5) % 5]
                    p.box(xx + j / 2, yy + j / 2, xx + w - j / 2, yy + h - j / 2, tone, edge='#4a4540', ew=.012, r=.05)
                    for a, b, c in r.random((0 if wide else 7, 3)):
                        p.disc(xx + .15 + (w - .3) * a, yy + .13 + (h - .26) * b, .012 + .02 * c, '#5a5550', .6)
            if z > 120:
                for a, b, c in np.random.default_rng(6).random((420, 3)):
                    row = int(a * 9) - 4
                    grain(p, -10.2 + 4.3 * b, 14.96 + row * h + .035 * (c - .5), 40 * (c - .5), .27)
                for a, b, c in np.random.default_rng(8).random((150, 3)):
                    row, q = int(a * 9) - 4, int(b * 4) - 1
                    grain(p, -8.2 + q * w + (w / 2 if row % 2 else 0) + .03 * (c - .5), 14.96 + (row + c) * h, 90 + 30 * (c - .5), .27)
        f.bloom(.2, 230)
        k = f.k(2, .40 * n, .3)
        f.arrow((-7.0, 16.75), (-7.72, 15.66), RED, 24, k)
        f.big(2, 'LOOK CLOSER', 300, 180, GOLD, delay=.45 * n)
    elif i in (3, 4):
        x, y, z = f.track([(3, (0, 7.2, 52)), (4, (8.6, 5.4, 62))], .9)
        f.view(x, y, z, 900)
        f.sky([(-12, '#140d0a'), (0, '#5a3a2a'), (9, '#3a3450'), (24, '#141a38')], .6)
        with f.world() as p:
            p.poly([(-40, 0), (-40, 6), (-20, 10), (-6, 7), (12, 12), (34, 7), (34, 0)], '#20283a')
            p.line([(-40, 6.4), (-20, 10.4), (-6, 7.4), (12, 12.4), (34, 7.4)], '#4a5268', .7)
            for q in (-20, 12):
                p.box(q - 1.2, 9.6 if q < 0 else 11.6, q + 1.2, 13.4 if q < 0 else 15.4, '#4a5268')
            p.box(-50, -50, 50, 0, p.shade(0, 0, 0, -10, [(0, '#6a4a30'), (1, '#120c08')]))
            p.box(-8.6, 0, -5.4, 3.0, '#c9b07a', edge='#4a3a1e', ew=.12, r=.7)      # sacks of rice
            p.box(-7.4, 2.8, -4.6, 5.2, '#d9c088', edge='#4a3a1e', ew=.12, r=.7)
            for a, b, c in np.random.default_rng(5).random((60, 3)):
                grain(p, -5.6 + 2.6 * a, .12 + .6 * b * (1 - a), 180 * c, .7)
            for q in (-2.3, 0, 2.3):
                p.disc(q, .45, .75, '#59524c', edge='#1c1814', ew=.1, squash=.7)
        f.fire(0, .4, 40, 3.4, 4.4, 1.5, 1, seed=3)
        with f.world() as p:
            p.lamp(0, 1.5, 13, (1, .55, .2), .75 + .08 * math.sin(f.t * 12))
            cauldron(p, 0, 4.4, 1.25)
            s = math.sin(f.t * 3.2)
            p.line([(-3.4, 9.2), (.9 * s, 4.7)], '#8a5a34', .26)
            worker(p, -4.4, 0, 6.0, 0, arms=.72, lean=-4 + 2 * s)
            p.box(6.0, 0, 14.4, 1.0, '#7a5230', edge='#2a180e', ew=.12)       # the trough with lime
            p.poly([(5.6, 2.6), (14.8, 2.6), (14.2, .6), (6.2, .6)], '#8a5a34', edge='#2a180e', ew=.14)
            mixd = f.k(4, .15 * n, .6 * n) if i == 4 else 0
            q = [(v, 2.7 + .16 * math.sin(v * 3 + f.t * 4) + .5 * math.exp(-((v - 9) / 2) ** 2) * (1 - mixd)) for v in np.linspace(5.9, 14.5, 40)]
            p.poly(q + [(14.3, 2.2), (6.1, 2.2)], '#f7f7f4', edge='#c9c9c4', ew=.06)
            for a, b, c in np.random.default_rng(6).random((int(110 * mixd), 3)):
                grain(p, 6.3 + 7.8 * a, 2.62 + .22 * b, 180 * c + 30 * math.sin(f.t * 2 + 9 * a), .62)
            r = math.sin(f.t * 4)
            p.line([(14.6, 8.0), (10.8 + 1.8 * r, 2.8)], '#8a5a34', .22)
            p.poly([(10.3 + 1.8 * r, 3.0), (11.3 + 1.8 * r, 3.2), (11.0 + 1.8 * r, 2.2), (10.2 + 1.8 * r, 2.2)], '#59626b')
            worker(p, 16.0, 0, 6.0, 2, arms=.6, face=-1, lean=4 + 2 * r)
        if i == 4 and 0 < f.since(4, .05):
            k = f.k(4, .05, .3)
            with f.world() as p:
                worker(p, 4.4, 0, 6.0, 1, arms=.74, face=1)
                cauldron(p, 6.6, 6.4, .55, -58 * k, 0)
            if k > .6:
                pour(f, [(7.7, 6.1), (8.3, 5.8), (8.8, 4.6), (9.0, 2.9)], .42, 60, 5, .55)
        f.puffs(0, 5, 26, 9, 4.5, 1.5, '#f3ead8', .42, .4, seed=8)
        f.bloom(.45, 185)
        if i == 3:
            f.hud('MING DYNASTY', '1368-1644', 'BUILDING THE FAMOUS WALL')
        else:
            f.big(4, 'RICE + LIME', 290, 170, GOLD, delay=.3 * n)
    elif i == 5:
        u = cl(f.since(5) / n)
        year = int(mix(1450, 2010, ss(u * 1.05)))
        m = u * 4.2
        cold = max(0., math.sin(m * math.pi * .5)) ** 2
        mixc = lambda a, b, k: tuple(mix(int(a[q:q + 2], 16), int(b[q:q + 2], 16), k) / 255 for q in (1, 3, 5))
        f.view(-12 + 6 * u, 24, 15.5, 880)
        f.sky([(-40, mixc('#35614a', '#8fa0a8', cold)), (10, mixc('#ffe2a8', '#d9e0e6', cold)), (40, mixc('#f0b98a', '#9fb0bc', cold)), (100, mixc('#4f86a8', '#5a6a78', cold))])
        f.art(mountains(), 0, 0, tone=mixc('#ffffff', '#c2ccd6', cold))
        if cold > .1:
            f.rain(int(260 * cold), 14, .34, '#ffffff', 70, -20, -50, 30, .9, 5, .15)
        with f.world() as p:                                          # sun and moon race over
            for q in range(3):
                v = (m * 1.3 + q / 3) % 1
                p.disc(-12 + 6 * u - 40 + 80 * v, 36 + 17 * math.sin(math.pi * v), 3.0, '#fff2c0' if q % 2 == 0 else '#e6edf6', .9 * (1 - .6 * cold))
        f.bloom(.35, 205)
        f.hud('YEAR', str(year), 'STILL STANDING')
    elif i == 6:
        u = cl(f.since(6) / n)
        f.view(0, 4.6 - .3 * u, 118 + 8 * u, 930)
        f.sky([(-6, '#0a1418'), (0, '#1c3a44'), (6, '#2c5a66'), (14, '#0c1a22')])
        with f.world() as p:
            p.lamp(1.4, 6, 7, (.75, .95, 1), .45)
            p.box(-8, -8, 8, 1.2, p.shade(0, 1.2, 0, -3, [(0, '#d9dfe2'), (.12, '#8f9aa0'), (1, '#20282c')]))
            for x, h, tone in ((-3.6, 2.0, '#5fb0c4'), (-2.9, 2.6, '#7fd0a0')):         # glassware
                p.poly([(x - .5, 1.2), (x + .5, 1.2), (x + .16, 1.2 + h * .7), (x + .16, 1.2 + h), (x - .16, 1.2 + h), (x - .16, 1.2 + h * .7)], '#dff4f8', .35, edge='#ffffff', ew=.05)
                p.poly([(x - .47, 1.25), (x + .47, 1.25), (x + .30, 1.9), (x - .30, 1.9)], tone, .8)
            dark, steel = '#1c2428', p.shade(-1, 0, 2, 0, [(0, '#8f9aa0'), (.4, '#f4f8fa'), (1, '#59646a')])
            p.box(-1.6, 1.2, 2.4, 1.75, dark, r=.15)
            p.poly(smooth([(1.5, 1.6), (2.3, 2.6), (2.35, 4.4), (1.5, 5.9), (.7, 6.3), (.5, 5.8), (1.2, 5.3), (1.65, 4.3), (1.6, 3.0), (1.0, 1.7)], 60), dark)
            p.box(-1.5, 3.0, 1.7, 3.22, dark)
            p.box(-.9, 3.22, .9, 3.30, '#cfeef6')
            with p.at(0, 0, 0):
                p.poly([(-.45, 3.30), (-.2, 3.62), (.05, 3.52), (.32, 3.66), (.5, 3.30)], '#f7f4ea', edge='#b9b2a0', ew=.03)
            for a, b, c in np.random.default_rng(3).random((9, 3)):
                grain(p, -.32 + .66 * a, 3.36 + .12 * b, 180 * c, .20)
            p.lamp(0, 2.6, 1.7, (1, .95, .7), .9)
            p.box(-.35, 2.2, .35, 2.7, '#ffe9a8')
            p.poly([(-.22, 4.0), (.22, 4.0), (.34, 4.5), (.34, 5.0), (-.34, 5.0), (-.34, 4.5)], steel, edge='#1c2428', ew=.03)
            with p.at(.1, 5.0, 24):
                p.box(-.42, 0, .42, 2.5, steel, edge='#1c2428', ew=.04, r=.06)
                p.box(-.55, 2.5, .55, 2.9, dark, r=.08)
                p.box(-.42, .5, .42, .68, '#e8b84a')
            for q in (2.5, 3.6):
                p.disc(1.95, q, .34, '#59646a', edge='#0c1214', ew=.05)
        f.bloom(.35, 200)
        f.hud('THE STUDY', '2010', 'ZHEJIANG UNIVERSITY')
    elif i in (7, 8):
        f.view(0, .4, 92 + 5 * cl(f.since(i) / n), 900)
        f.sky([(-12, '#0a141c'), (0, '#16323e'), (12, '#0a141c')])
        crystals(f, i == 8, k=mix(.34, 1, f.k(i, 0, .55 * n)))
        if i == 7:
            with f.world() as p:                                      # the holes between them
                for q, (x, y) in enumerate(((-1.8, 1.6), (2.2, -1.0), (-2.6, -2.7))):
                    k = f.k(7, (.62 + .08 * q) * n, .2)
                    p.disc(x, y, .62 + .05 * math.sin(f.t * 6 + q), None, k, edge='#ff5c47', ew=.12)
        f.bloom(.22, 225)
        if i == 7:
            f.big(7, 'PLAIN LIME', 290, 180, WHITE, 'BIG CRYSTALS, BIG GAPS', .1, back=True)
        else:
            f.big(8, 'WITH RICE', 290, 190, GOLD, 'TINY CRYSTALS, NO GAPS', .1, back=True)
    elif i == 9:
        f.view(0, 3.0, 88, 900)
        f.sky([(-8, '#1c2a34'), (6, '#4a6474'), (13, '#22323e')])
        with f.world() as p:
            for s, rice in ((-1, False), (1, True)):
                a, b = sorted((s * .12, s * 6.6))
                p.box(a, -1.4, b, 5.0, '#e9e4d4' if not rice else MORTAR)
                for row in range(3):
                    for q in range(3):
                        x = s * .12 + s * (q * 3.0 + (1.0 if row % 2 else 0))
                        lo, hi = sorted((x + s * .12, x + s * 2.75))
                        if hi > .12 or not rice:
                            p.box(max(lo, a), -1.2 + row * 2.1, min(hi, b), .55 + row * 2.1, BRICK[(row * 2 + q) % 5], edge='#4a4540', ew=.05, r=.12)
            p.box(-7, -9, 7, -1.4, p.shade(0, -1.4, 0, -6, [(0, '#5a4a38'), (1, '#140f0b')]))
            leak = ss(f.since(9) / (.8 * n))
            for q, x in enumerate((-4.9, -2.0, -3.4)):                    # water finds the joints on the left
                deep = [5.0, 4.6, 2.9, 2.6, .8, -1.2][:max(2, int(6 * leak) + 1)]
                pts = [(x + .75 * math.sin(v * 1.3 + q), y) for v, y in enumerate(deep)]
                p.line(pts, '#3fa9e0', .24, .85)
                p.line(pts, '#cfeeff', .08, .9)
            p.disc(-3.4, -1.45, 2.6 * leak, '#3fa9e0', .75, squash=.10)
            p.box(-.10, -1.4, .10, 5.2, '#14202a')
            q = [(v, 5.12 + .08 * math.sin(v * 5 + f.t * 7)) for v in np.linspace(.12, 6.6, 40)]
            p.poly(q + [(6.6, 5.0), (.12, 5.0)], '#3fa9e0', .8)
            r = np.random.default_rng(6)
            for a, b, c in r.random((30, 3)):                               # and bounces off on the right
                v = (a + f.t * (1.4 + b)) % 1
                p.disc(.4 + 5.8 * c + .5 * v * (b - .5), 5.1 + 1.9 * v * (1 - v), .05 + .04 * b, '#dff4ff', 1 - v)
        f.rain(150, 22, .07, '#cfeeff', 13, 5.1, -6.4, 6.4, .85, 4)
        f.bloom(.25, 220)
        f.label('NO RICE', -3.0, 5.9, 84, WHITE, 1, fit=460)
        f.label('RICE', 3.0, 5.9, 84, GOLD, 1)
        f.big(9, 'WATERPROOF?', 260, 160, SKY, 'ALMOST', .3 * n)
    elif i == 10:
        push = f.k(10, .30 * n, .22 * n)
        hit = f.since(10, .52 * n)
        f.view(-1.5, 9, 29.5, 900)
        f.shake(9 * max(0, 1 - hit * 1.4) if hit > 0 else 2 * push)
        f.sky([(-30, '#1c1610'), (0, '#ffe2a8'), (20, '#8fc3d8'), (50, '#3f86b8')])
        with f.world() as p:
            p.poly([(-40, 0), (-40, 7), (-22, 12), (-4, 8), (14, 13), (40, 6), (40, 0)], '#8fae8a')
            p.box(-60, -60, 60, 0, p.shade(0, 0, 0, -16, [(0, '#8a6a42'), (1, '#1c130c')]))
            dome = [(6 + 12.4 * math.cos(a), 11.5 * math.sin(a)) for a in np.linspace(0, math.pi, 50)]
            p.poly(dome, '#6f9a52', edge='#3a5a2c', ew=.3)                      # the grave mound, cut open
            inner = [(6 + 10.6 * math.cos(a), 9.8 * math.sin(a)) for a in np.linspace(0, math.pi, 50)]
            p.poly(inner, MORTAR)
            for ring in range(3):
                rr = 10.4 - ring * 1.25
                for q in range(24 - 3 * ring):
                    a0, a1 = (q + .06) / (24 - 3 * ring) * math.pi, (q + .94) / (24 - 3 * ring) * math.pi
                    p.poly([(6 + rr * math.cos(a0), rr * .925 * math.sin(a0)), (6 + rr * math.cos(a1), rr * .925 * math.sin(a1)),
                            (6 + (rr - 1.1) * math.cos(a1), (rr - 1.1) * .925 * math.sin(a1)), (6 + (rr - 1.1) * math.cos(a0), (rr - 1.1) * .925 * math.sin(a0))], BRICK[(q + ring) % 5], edge='#4a4540', ew=.05)
            p.poly([(6 + 6.5 * math.cos(a), 6.1 * math.sin(a)) for a in np.linspace(0, math.pi, 40)], '#1c1612')
            p.box(3.0, 0, 9.4, 2.4, '#8a3a24', edge='#3a140c', ew=.14)
            p.box(2.6, 2.4, 9.8, 3.0, '#a04a2c', edge='#3a140c', ew=.14)
            p.lamp(6.2, 4.2, 6, (1, .8, .45), .4)
            x = mix(-24, -9.6, push) + (.25 * math.sin(f.t * 40) if hit > 0 else 0)
            dozer(p, x, 0, f.t if hit < 0 else f.t * 2.5, 3.5 * min(1, max(0, hit) * 2))
        if hit > 0:
            f.burst(-6.2, 3.0, f.q[10][0] + .52 * n, 60, 22, '#ffd27a', .22, 1.0, seed=3)
            f.puffs(-7, .5, 16, 8, 9, 2.2, '#c9a878', .5, .7, seed=6)
        f.puffs(mix(-24, -9.6, push) - 1.6, 12.4, 14, 9, 1.6, 1.0, '#2a2624', .6, .9, seed=5)
        f.bloom(.3, 210)
        f.big(10, 'NOPE', 330, 260, RED, delay=.56 * n)
    elif i == 11:
        u = cl(f.since(11) / n)
        land(f, -30 + 5 * u, 9, 20, 820, sky=[(-40, '#8a6234'), (6, '#ffe6b4'), (40, '#e9c08a'), (110, '#6f9ab4')], dry=True)
        f.view(-2 + 2 * u, 9.4, 40, 900)
        with f.world() as p:
            p.box(-60, -60, 60, 0, p.shade(0, 0, 0, -16, [(0, '#d0a468'), (1, '#4a3018')]))
            r = np.random.default_rng(5)
            top = lambda x: 15.4 + 1.6 * math.sin(x * .55) + .9 * math.sin(x * 1.7 + 1) - 5 * math.exp(-((x - 7.2) / 1.8) ** 2)
            xs = np.linspace(-26, 26, 160)
            body = [(x, top(x)) for x in xs] + [(27, 0), (-27, 0)]
            p.poly(body, p.shade(0, 17, 0, 0, [(0, '#d9ac70'), (1, '#a8763f')]), edge='#6a4420', ew=.2)
            with p.clip(body):
                for k in range(22):                                       # one layer stamped on the next
                    y = k * .78
                    p.line([(x, y + .10 * math.sin(x * 1.3 + k)) for x in xs], '#7a5228', .10, .8)
                    if k % 5 == 2:
                        for q in range(120):
                            x = -26 + q * .44
                            p.line([(x, y + .1), (x + .5, y + .22 + .1 * math.sin(q))], '#6a5a2c', .07)
                for a, b, c in r.random((300, 3)):
                    p.disc(-26 + 52 * a, 16 * b, .05 + .16 * c, ('#8a5f30', '#edc890')[int(c * 2)], .6)
            stamp = abs(math.sin(f.t * 4.2))
            worker(p, -9.2, 0, 5.8, 1, arms=.3 + .3 * stamp)
            p.line([(-7.4, .3 + 2.2 * stamp), (-7.4, 5.0 + 1.6 * stamp)], '#6a4526', .22)
            p.box(-8.0, .1 + 2.2 * stamp, -6.8, 1.3 + 2.2 * stamp, '#8f8a80', edge='#3a332c', ew=.1, r=.15)
            worker(p, 10.6, 0, 5.8, 3, arms=.3 + .3 * (1 - stamp), face=-1)
            p.line([(8.8, .3 + 2.2 * (1 - stamp)), (8.8, 5.0 + 1.6 * (1 - stamp))], '#6a4526', .22)
            p.box(8.2, .1 + 2.2 * (1 - stamp), 9.4, 1.3 + 2.2 * (1 - stamp), '#8f8a80', edge='#3a332c', ew=.1, r=.15)
        f.puffs(0, .4, 26, 5, 30, 1.8, '#e6c48c', .4, .3, drift=6, seed=4)
        f.bloom(.25, 220)
        f.hud('THE FIRST WALLS', '220 BC', 'NO BRICKS, NO RICE')
    elif i == 12:
        u = cl(f.since(12) / n)
        x = mix(-92, 88, ss(u) * .55 + u * .45)
        f.view(x, 21 + 2 * math.sin(u * 5), 17.5, 860)
        f.sky([(-40, '#35614a'), (8, '#ffd79a'), (34, '#e98a6a'), (70, '#7a5a92'), (130, '#2a2f62')], .3)
        f.art(mountains(), 0, 0, tone=(1.04, .90, .86))
        with f.world() as p:
            for k in range(6):                                            # clouds streak past
                cx = x - 40 + ((k * 19 - f.t * 26) % 90)
                p.line([(cx, 40 + k % 3 * 5), (cx + 13, 40 + k % 3 * 5)], '#ffffff', .8, .28)
        f.bloom(.35, 205)
        miles = int(13000 * ss(u * 1.12) / 10) * 10
        f.hud('ALL WALLS TOGETHER', f'{miles:,}' + ('+' if miles >= 13000 else ''), 'MILES')
    else:
        u = cl(f.since(13) / n)
        f.view(0, 11.5, 24 + 1.5 * u, 900)
        f.sky([(-30, '#1c4a4a'), (0, '#dff0e0'), (20, '#a8d4d8'), (52, '#4f96b8')])
        with f.world() as p:
            p.poly([(-40, 0), (-40, 16), (-24, 24), (-8, 15), (10, 26), (26, 17), (40, 22), (40, 0)], '#8fbfa4')
            p.poly([(-40, 0), (-40, 9), (-26, 13), (-10, 8), (14, 14), (40, 8), (40, 0)], '#5f9a78')
            arch = [(12.5 * math.cos(a), 10.6 * math.sin(a)) for a in np.linspace(math.pi, 0, 60)]
            deck = [(x, 14.4 - 11.0 * (abs(x) / 24) ** 1.8) for x in np.linspace(-24, 24, 60)]
            stone = [(-24, -4), *deck, (24, -4), (12.5, -4), *arch[::-1], (-12.5, -4)]
            p.poly(stone, MORTAR, edge='#4a4540', ew=.3)
            with p.clip(stone):
                for row in range(24):
                    for q in range(24):
                        a = -26 + q * 2.3 + (1.15 if row % 2 else 0)
                        p.box(a + .09, -4 + row * .98 + .09, a + 2.21, -3.02 + row * .98 - .05, ('#a8a294', '#b9b3a4', '#958f82', '#9fa28c')[(q * 3 + row) % 4], r=.1)
                for k in range(27):                                          # the arch ring
                    a0, a1 = (k + .05) / 27 * math.pi, (k + .95) / 27 * math.pi
                    p.poly([(12.5 * math.cos(a0), 10.6 * math.sin(a0)), (12.5 * math.cos(a1), 10.6 * math.sin(a1)), (14.5 * math.cos(a1), 12.4 * math.sin(a1)), (14.5 * math.cos(a0), 12.4 * math.sin(a0))], '#cfc9b8', edge='#5a554c', ew=.09)
            p.line([(x, y + .15) for x, y in deck], '#7a756a', .7)
            for x in np.linspace(-22, 22, 15):
                y = 14.4 - 11.0 * (abs(x) / 24) ** 1.8
                p.box(x - .25, y, x + .25, y + 2.2, '#b9b3a4', edge='#4a4540', ew=.08)
            p.line([(x, y + 1.9) for x, y in deck[2:-2]], '#b9b3a4', .35)
            w = [(x, -1.6 + .16 * math.sin(x * .9 + f.t * 2)) for x in np.linspace(-40, 40, 120)]
            p.poly(w + [(40, -50), (-40, -50)], p.shade(0, -1.6, 0, -14, [(0, '#3f9a94', .92), (1, '#0c2c30')]))
            p.poly([(12.2 * math.cos(a), -1.7 - 7.4 * math.sin(a)) for a in np.linspace(0, math.pi, 40)], '#a8d4d0', .22)
            p.poly([(-7.4, -1.9), (6.4, -1.9), (5.2, -3.4), (-6.2, -3.4)], '#7a5230', edge='#2a180e', ew=.14)     # a work boat with a pot of rice
            cauldron(p, 2.6, .6, .72)
            worker(p, -1.4, -1.9, 5.7, 0, arms=.62)
            for s, x in enumerate((-4.6,)):
                worker(p, x, -1.9, 5.7, 2, arms=.95)
                p.line([(x + 1.6, 3.6), (x + 2.6, 7.2)], '#8a5a34', .2)
                p.poly([(x + 2.2, 7.0), (x + 3.4, 7.3), (x + 2.9, 8.4)], '#c9d0d6')
            k = f.k(13, .45 * n, .3 * n)
            for q in range(int(26 * k)):
                a = math.pi * (.36 + .28 * q / 26)
                grain(p, 13.4 * math.cos(a), 11.45 * math.sin(a), 90 * math.sin(q * 5), 1.1)
        f.puffs(2.6, .9, 14, 5, 1.8, .7, '#ffffff', .45, .5, seed=5)
        f.bloom(.25, 220)
        f.big(13, 'RICE IS BACK', 300, 170, GOLD, delay=.5 * n)


def dozer(p, x, y, t, tilt=0.):
    """A plain yellow bulldozer, blade to the right."""
    with p.at(x, y, tilt):
        p.box(-7.2, .1, 3.6, 3.6, '#1c1a18', r=1.7)
        for k in range(16):
            u = (k / 16 + t * .06) % 1
            p.box(-6.2 + 9.0 * u, -.02, -5.8 + 9.0 * u, .36, '#59524c')
        for q in (-5.4, -3.2, -1.0, 1.8):
            p.disc(q, 1.6, 1.0, '#59524c', edge='#0c0a08', ew=.12)
            p.disc(q, 1.6, .35, '#e8b02c')
        p.poly([(-6.4, 3.8), (3.2, 3.8), (3.2, 7.0), (-1.2, 7.4), (-6.4, 7.0)], '#f2b22c', edge='#5a3a08', ew=.18)
        for q in (.4, 1.2, 2.0):
            p.box(q, 4.5, q + .4, 6.4, '#5a3a08')
        p.poly([(-6.0, 7.0), (-1.4, 7.2), (-1.8, 12.0), (-5.6, 12.0)], '#f2b22c', edge='#5a3a08', ew=.18)
        p.poly([(-5.3, 7.8), (-2.1, 7.9), (-2.4, 11.2), (-5.0, 11.2)], '#bfe6ee', edge='#5a3a08', ew=.12)
        p.disc(-3.8, 9.5, .55, '#dcae82')
        p.box(-4.5, 7.6, -3.1, 9.0, '#c9502e', r=.3)
        p.box(-4.4, 9.8, -3.2, 10.2, '#f7f7f4', r=.1)
        p.box(.6, 7.2, 1.1, 10.4, '#3a332c')
        p.line([(-1.0, 2.2), (5.0, 1.6)], '#c98a1c', .7)
        p.line([(3.0, 5.2), (5.0, 3.6)], '#c9d0d6', .4)
        p.poly([(5.0, .1), (6.4, .0), (5.7, 1.6), (5.6, 3.4), (6.2, 5.2), (5.0, 5.0), (4.7, 2.6)], '#c9d0d6', edge='#3a332c', ew=.16)


def cover(f):
    f.t = 1.0
    hero(f, 0, 23.4, 1030)
    f.s.text('GREAT WALL', 540, 345, 190, WHITE, outline=.07, fit=980)
    f.s.text('MADE WITH RICE?', 540, 1710, 215, GOLD, outline=.07, fit=1000)


def sound(m):
    n = lambda k: m.q[k][1] - m.q[k][0]
    m.score('desert', 0, m.at(3), .8)
    m.score('earth', m.at(3), m.at(6), .7)
    m.score('space', m.at(6), m.at(9), .5)
    m.score('desert', m.at(9), m.seconds, 1)
    m.fx(m.rush(m.at(1), 500, 3500), 0, .45)
    m.fx(m.boom(1.6), .08, .8)
    m.fx(m.ping(76, 1.6), .2, .4)
    m.fx(m.whoosh(1.2, 200, 4200), m.at(1) + .16 * n(1), .6)
    m.fx(m.groan(1.4, 90, 70), m.at(1) + .2 * n(1), .5)
    m.fx(m.knock(150), m.at(1) + .38 * n(1), .7, -.6)
    m.fx(m.knock(150), m.at(1) + .72 * n(1), .7, .6)
    m.fx(m.whoosh(.9, 300, 6000), m.at(2) + .1 * n(2), .6)
    m.fx(m.ping(83, 1.4), m.at(2) + .42 * n(2), .5)
    m.fx(m.flames(m.at(5) - m.at(3)), m.at(3), .45)
    for k in range(5):
        m.fx(m.rush(.4, 300, 1800), m.at(3) + .2 + .55 * k, .25, k / 3 - .6)
    m.fx(m.rush(1.2, 500, 4500), m.at(4) + .3, .4)
    m.fx(m.boom(1.4), m.at(4) + .3 * n(4), .7)
    m.fx(m.rush(m.at(6) - m.at(5), 250, 2600), m.at(5), .30)
    for k in range(10):
        m.fx(m.tick(900 + 60 * k), m.at(5) + n(5) * k / 10, .4, k / 5 - 1)
    for k in range(3):
        m.fx(m.ping(79 + 4 * k, .8), m.at(6) + .15 + .22 * k, .35)
    m.fx(m.clank(700), m.at(6) + .55 * n(6), .25)
    for k in range(6):
        m.fx(m.crack(), m.at(7) + .08 + .16 * k, .16, k / 3 - 1)
    m.fx(m.boom(1.2, 60), m.at(7) + .62 * n(7), .5)
    for k in range(16):
        m.fx(m.tick(2000 + 90 * (k % 5)), m.at(8) + .05 + .07 * k, .35, k / 8 - 1)
    m.fx(m.ping(88, 1.5), m.at(8) + .7 * n(8), .5)
    m.fx(m.rush(m.at(10) - m.at(9), 900, 8000), m.at(9), .40)
    m.fx(m.rumble(.52 * n(10), 130), m.at(10), 1.2)
    m.fx(m.boom(2), m.at(10) + .52 * n(10), 1.2)
    m.fx(m.clank(170), m.at(10) + .52 * n(10), .9)
    m.fx(m.groan(1.3, 110, 160), m.at(10) + .6 * n(10), .9)
    for k in range(5):
        m.fx(m.knock(80), m.at(11) + .2 + .37 * k, .9, (-1) ** k * .5)
    m.fx(m.whoosh(n(12), 200, 3200), m.at(12), .5)
    for k in range(14):
        m.fx(m.tick(1200 + 50 * k), m.at(12) + n(12) * k / 15, .4, k / 7 - 1)
    m.fx(m.ping(81, 1.6), m.at(12) + .9 * n(12), .5)
    m.fx(m.rush(2.2, 200, 1500), m.at(13), .3)
    m.fx(m.bell(2.6, 440), m.at(13) + .5 * n(13), .45)
