"""The Terracotta Army and the tomb behind it. Units are feet. Soldier scenes: y = 0 is the floor. Tomb scenes: y = 0 is the plain around the hill.

What stands in the burial chamber is drawn from the ancient description, nobody has seen it.
"""
import functools
import math

import cv2
import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, cl, col, eo, mix, ss

ID = 'terracotta-army'
TOPIC = 'Terracotta Army'
TITLE = '8,000 Clay Soldiers Guard a Tomb Nobody Will Open'
ABOUT = ("About 8,000 life-size clay soldiers were buried near the tomb of China's First Emperor more than 2,200 years ago. "
         'The tomb itself has never been excavated. This cutaway shows why. The inside of the chamber is drawn from an ancient text, because nobody has seen it.')
TAGS = ['Terracotta Army', 'Ancient China', 'First Emperor', 'Archaeology', 'Lost Tombs']
SOURCES = [
    ('Found in March 1974 by people digging a well, an estimated 8,000 soldiers, tomb never excavated, current methods could not protect the finds',
     'https://www.smithsonianmag.com/history/terra-cotta-soldiers-on-the-march-30942673/'),
    ('Paint starts to curl after 15 seconds and flakes off in four minutes, red, green, purple, yellow, pink faces', 'https://www.nationalgeographic.com/magazine/article/terra-cotta-warriors'),
    ('Mound about 165 feet high, chamber about 260 by 160 feet with its ceiling 100 feet down, army about 2 km away, rivers of mercury in the old text',
     'https://pmc.ncbi.nlm.nih.gov/articles/PMC7319949'),
    ('250 parts per billion of mercury in the soil above the chamber against 30 outside, water or air could damage the contents', 'https://www.chemistryworld.com/features/flowing-rivers-of-mercury/8122.article'),
    ('Text about crossbows that shoot by themselves', 'https://www.discovermagazine.com/the-booby-traps-of-qin-shi-huangs-tomb-fact-fiction-or-something-even-better-44580'),
]
LINES = [
    ('*Eight thousand* clay soldiers|guard a tomb *nobody* will open.', None, .30),
    ('China, 1974.|Farmers are digging a *well...*', 'China, nineteen seventy-four. Farmers are digging a well.', .16),
    ('and they hit a *clay soldier.*|As big as a *real* one.', None, .28),
    ('Then another. Then *thousands,*|lined up for battle.', None, .28),
    ('Today they are bare *clay.* But once|they were *pink, red, and green.*', None, .28),
    ('When the *air* reached them,|the paint curled in *15 seconds.*', None, .24),
    ('Four *minutes* later,|it was falling off.', None, .30),
    ('And they are only the *guards.*|A mile away is this *hill.*', None, .28),
    ("Under it lies|China's *First Emperor.*", None, .28),
    ('An old text gives him a palace|with *rivers of mercury.*', None, .28),
    ('A legend? The soil above holds|*eight times* the normal mercury.', None, .30),
    ('The text also warns of *crossbows*|that shoot by themselves.', None, .28),
    ("But that isn't why|it stays *closed.*", None, .28),
    ('Open it, and the *air* could|ruin it all. Just like the paint.', None, .30),
    ('So to this day...', None, .08),
]
CLAY = dict(skin='#b9936c', hair='#8a6a4c', coat='#a8825c', armor='#94714f', plate='#c9a47c', scarf='#b48d66', legs='#9c7752', boot='#7d5f42', line='#5d442d')
PAINTS = [dict(skin='#f0b8a0', hair='#241d1c', coat='#2f8f5a', armor='#7a3a78', plate='#e9d9a8', scarf='#d8412f', legs='#3a6fb8', boot='#2a2320', line='#2a1a18'),
          dict(skin='#f2bfa8', hair='#241d1c', coat='#c83a2e', armor='#2f5f8a', plate='#f0e2b0', scarf='#58b070', legs='#7a4a9a', boot='#2a2320', line='#2a1a18'),
          dict(skin='#eeb49c', hair='#241d1c', coat='#7a4a9a', armor='#8a3a2e', plate='#f0dca0', scarf='#e0b03a', legs='#3f9a5f', boot='#2a2320', line='#2a1a18')]
DUST = [(-60, '#2a1c12'), (0, '#e9c48c'), (60, '#c98f64'), (200, '#6d5a70'), (520, '#26304e')]
NOON = [(-60, '#3a2a1c'), (0, '#efe2c4'), (60, '#a9cbd8'), (300, '#4f8fc0'), (900, '#2a5f94')]


def soldier(p, c, spear=True, seed=0):
    """One warrior, six feet tall, seen from the front. The face is only hinted at."""
    line = c['line']
    if spear:
        p.line([(1.42, .1), (1.42, 7.5)], '#6a4a2c', .12)
        p.poly([(1.42, 8.5), (1.24, 7.7), (1.42, 7.3), (1.60, 7.7)], '#8fa08a', edge='#4f5a48', ew=.03)
    p.box(-1.0, 0, 1.0, .16, c['boot'] if c is CLAY else '#a8825c')
    for s in (-1, 1):
        p.poly([(s * .12, .16), (s * .80, .16), (s * .78, .62), (s * .20, .62)], c['boot'], edge=line, ew=.03)
        p.poly([(s * .10, .55), (s * .72, .55), (s * .82, 2.0), (s * .02, 2.0)], c['legs'], edge=line, ew=.03)
    p.poly([(-1.08, 1.55), (1.08, 1.55), (.90, 3.2), (-.90, 3.2)], c['coat'], edge=line, ew=.04)
    for x in (-.7, -.35, 0, .35, .7):
        p.line([(x, 1.6), (x * .86, 2.2)], line, .03, .6)
    p.poly([(-.94, 4.45), (-1.34, 3.55), (-1.42, 2.65), (-1.10, 2.55), (-.86, 3.5)], c['coat'], edge=line, ew=.04)
    p.poly([(.94, 4.45), (1.36, 3.75), (1.52, 3.05), (1.22, 2.92), (.84, 3.6)], c['coat'], edge=line, ew=.04)
    p.disc(-1.27, 2.45, .17, c['skin'], edge=line, ew=.03)
    p.disc(1.42, 2.92, .19, c['skin'], edge=line, ew=.03)
    body = [(-.94, 2.15), (.94, 2.15), (1.02, 4.25), (.62, 4.78), (-.62, 4.78), (-1.02, 4.25)]
    p.poly(body, c['armor'], edge=line, ew=.05)
    with p.clip(body):
        for y in np.arange(2.3, 4.7, .34):                             # sewn plates
            p.line([(-1.1, y), (1.1, y)], line, .035, .8)
            for x in np.arange(-.9, 1.0, .30):
                p.line([(x, y), (x, y + .34)], line, .025, .7)
                p.disc(x + .15, y + .17, .042, c['plate'])
        p.poly([(.18, 2.1), (1.1, 2.1), (1.1, 4.8), (.45, 4.8)], '#000000', .16)
    for s in (-1, 1):
        p.poly([(s * .56, 4.80), (s * 1.10, 4.40), (s * 1.24, 3.86), (s * .92, 3.78), (s * .82, 4.30)], c['armor'], edge=line, ew=.04)
    p.poly([(-.44, 4.62), (.44, 4.62), (.32, 5.08), (-.32, 5.08)], c['scarf'], edge=line, ew=.03)
    k = (-.03, .0, .03)[seed % 3]
    p.poly([(-.43, 5.55), (-.40, 5.14), (-.20, 4.93), (.20, 4.93), (.40, 5.14), (.43, 5.55), (.36, 5.98), (-.36, 5.98)], c['skin'], edge=line, ew=.03)
    p.poly([(-.46, 5.50), (-.44, 5.92), (-.22, 6.18), (.22, 6.18), (.44, 5.92), (.46, 5.50), (.36, 5.86), (0, 5.93), (-.36, 5.86)], c['hair'], edge=line, ew=.02)
    p.disc(.17 if seed % 2 else -.17, 6.26, .19, c['hair'], edge=line, ew=.02)
    for s in (-1, 1):
        p.line([(s * .09, 5.62 + k), (s * .28, 5.66 - k)], line, .045)
        p.line([(s * .11, 5.52), (s * .25, 5.52)], line, .035)
        p.line([(0, 5.24), (s * .20, 5.20 + k)], line, .04)
    p.line([(0, 5.56), (-.05, 5.34), (.05, 5.34)], line, .03)
    p.line([(-.10, 5.11), (.10, 5.11)], line, .03)
    p.poly([(.06, 4.95), (.40, 5.14), (.43, 5.55), (.36, 5.9), (.16, 5.9)], '#000000', .13)


@functools.lru_cache(None)
def one(kind):
    return Art(-2.1, -.05, 2.1, 8.6, 150, lambda p: soldier(p, CLAY if kind < 0 else PAINTS[kind], seed=1), grain=.10 if kind < 0 else .04)


@functools.lru_cache(None)
def army(painted=False):
    """Rows of soldiers in their trenches, seen from ten feet above the floor of the first row."""
    def paint(p):
        r = np.random.default_rng(3)
        eye, rows = 10.5, 24
        size = lambda k: 1 / (1 + .17 * k)
        ground = lambda s: eye * (1 - s)
        p.poly([(-40, -6), (40, -6), (40, eye), (-40, eye)], p.shade(0, eye, 0, -4, [(0, '#8d6d4a'), (.4, '#7a5c3d'), (1, '#4a3524')]))
        for k in range(rows - 1, -1, -1):
            s, s2 = size(k), size(k + 1)
            fog = .55 * k / rows
            reach = int(20 / s / 13.4) + 1
            for m in range(-reach, reach + 1):                         # earth walls between the trenches
                x = (m + .5) * 13.4
                a = [(x - 1.6) * s, (x + 1.6) * s, (x + 1.6) * s2, (x - 1.6) * s2]
                y0, y1 = ground(s), ground(s2)
                tone = tuple(mix(u, v, fog) for u, v in zip(col('#b98f5e')[:3], col('#cfa878')[:3]))
                h = 3.6
                side = a[0] if x > 0 else a[1]
                side2 = a[3] if x > 0 else a[2]
                p.poly([(side, y0), (side, y0 + h * s), (side2, y1 + h * s2), (side2, y1)], tuple(v * .52 for v in tone))
                p.poly([(a[0], y0 + h * s), (a[1], y0 + h * s), (a[2], y1 + h * s2), (a[3], y1 + h * s2)], tone)
                if k == 0:
                    p.poly([(a[0], y0 - 4), (a[1], y0 - 4), (a[1], y0 + h * s), (a[0], y0 + h * s)], tuple(v * .72 for v in tone))
                for q in (-3.9, -1.3, 1.3, 3.9):
                    x_ = (m * 13.4 + q) * s
                    if abs(x_) < 21:
                        p.disc(x_, ground(s) + .05, 1.1 * s, '#2a1c12', .5, squash=.22)
                        n = int(r.random() * 9)
                        with p.at(x_, ground(s), 0, s * (.97 + .06 * r.random())):
                            soldier(p, PAINTS[n % 3] if painted else {**CLAY, 'coat': ('#a8825c', '#b08a66', '#9a7552')[n % 3]}, spear=n % 3 == 0, seed=n)
            if fog > .03:                                              # dust between the rows
                p.box(-40, ground(s2) - .2, 40, ground(s2) + 9 * s2, '#d9a878', .035)
    return Art(-20, -4, 20, 14.5, 62, paint, grain=.05)


# --- the tomb ----------------------------------------------------------------------
def slope(x):
    """The hill: once a stepped pyramid of earth, now about 165 feet high."""
    x = abs(x)
    return 165 * (1 if x < 60 else max(0, 1 - ((x - 60) / 560)) ** 1.25)


@functools.lru_cache(None)
def hill():
    def paint(p):
        r = np.random.default_rng(4)
        top = [(x, slope(x) + 2.4 * math.sin(x * .05) + 1.5 * math.sin(x * .13)) for x in range(-900, 901, 8)]
        p.poly(top + [(900, -420), (-900, -420)], p.shade(0, 160, 0, -420, [(0, '#b98d58'), (.28, '#a67b4a'), (.5, '#7d5a38'), (1, '#33241a')]))
        for y in range(-400, 160, 13):                                 # rammed earth in layers
            pts = [(x, y + 1.4 * math.sin(x * .02 + y)) for x in range(-900, 901, 20) if y < slope(x) - 4]
            left, right = [q for q in pts if q[0] < 0], [q for q in pts if q[0] >= 0]
            for part in (left, right):
                if len(part) > 1:
                    p.line(part, '#e0b87e' if y > 0 else '#5d432c', .8, .22)
        for a, b, q in r.random((1500, 3)):
            x, y = -900 + 1800 * a, -410 + 560 * b
            if y < slope(x) - 5:
                p.disc(x, y, .8 + 2.6 * q * q, ['#d9b27c', '#5a4029', '#8f6c46'][int(q * 3)], .45)
        p.line(top, '#6f8f42', 7)
        p.line([(x, y + 2) for x, y in top], '#8fb052', 3)
        for a, b in r.random((190, 2)):                                # trees on the slopes
            x = -880 + 1760 * a
            q = 5 + 5 * b
            p.disc(x, slope(x) + q * .8, q, ['#4f7a34', '#5f8f3e', '#416a2c'][int(b * 3)])
        for s in (-1, 1):                                              # walls of the underground palace
            p.box(s * 230 - 9, -166, s * 230 + 9, -60, '#c9a06a', edge='#5a4029', ew=1.4)
        p.box(-239, -176, 239, -164, '#c9a06a', edge='#5a4029', ew=1.4)
        p.box(-136, -156, 136, -94, '#d9c9a8', edge='#5a4029', ew=1.6)
        p.box(-130, -150, 130, -100, '#1c120c')
    return Art(-900, -420, 900, 190, 3.2, paint, grain=.05)


RIVERS = [[(-116, -146), (-96, -141), (-74, -144), (-50, -139.5), (-30, -142), (-16, -138), (0, -140.5)], [(116, -145), (92, -140), (70, -143.5), (46, -139), (26, -141.5), (12, -138), (0, -140.5)],
          [(-62, -149), (-40, -146), (-12, -148.5), (16, -145), (44, -148), (72, -146)], [(-104, -137.5), (-82, -135.8), (-60, -137.6), (-38, -135.6)], [(40, -135.4), (62, -137.4), (84, -135.6), (106, -137.4)]]


def chamber_art(p):
    p.box(-130, -150, 130, -100, p.shade(0, -100, 0, -150, [(0, '#1a1020'), (.45, '#4a2a22'), (1, '#6a3f24')]))
    for x in range(-126, 127, 6):                                      # painted beams
        p.box(x - 2.4, -104.4, x + 2.4, -101.2, ['#c83a2e', '#2f8f5a', '#e0b03a'][(x // 6) % 3])
    p.box(-130, -106, 130, -104.4, '#d9a83c')
    for x in (-118, -92, -66, 66, 92, 118):                            # columns
        p.box(x - 3, -134, x + 3, -106, p.shade(x - 3, 0, x + 3, 0, [(0, '#7a1f1a'), (.35, '#e0503c'), (1, '#5a1512')]))
        p.box(x - 4.4, -108, x + 4.4, -105.6, '#d9a83c')
        p.box(x - 4.4, -135.4, x + 4.4, -133.4, '#d9c9a8')
        p.lamp(x, -118, 15, (1, .70, .32), .42)
    for x, w in ((-79, 17), (79, 17), (-105, 13), (105, 13)):         # small palaces
        for k in range(2):
            y, q = -134 + k * 7, w * (1 - .28 * k) / 2
            p.box(x - q * .8, y, x + q * .8, y + 4.6, '#b8402e')
            p.poly([(x - q * 1.25, y + 4.2), (x + q * 1.25, y + 4.2), (x + q * .7, y + 7.6), (x - q * .7, y + 7.6)], '#2f7a5a', edge='#e0b03a', ew=.4)
            for a in np.linspace(-.6, .6, 4):
                p.box(x + a * q - .7, y + .4, x + a * q + .7, y + 3.6, '#ffdf9a')
    p.poly([(-130, -134), (130, -134), (130, -150), (-130, -150)], p.shade(0, -134, 0, -150, [(0, '#4a6a3a'), (.5, '#7d8a48'), (1, '#a08a50')]))            # the land in miniature
    r = np.random.default_rng(7)
    for a, b, q in r.random((110, 3)):
        x, y = -126 + 252 * a, -135.6 - 12 * b
        h = 1.6 + 3.6 * q
        p.poly([(x - h * 1.1, y), (x + h * 1.1, y), (x + .3, y + h)], ['#5f7a40', '#8f9a58', '#4a5f34'][int(q * 3)], edge='#33452a', ew=.15)
    for k in range(3):                                                 # the platform
        p.box(-34 + k * 5, -140 + k * 2.6, 34 - k * 5, -137.4 + k * 2.6, ['#a89878', '#c2b28e', '#dccba6'][k], edge='#5a4a34', ew=.3)
    p.box(-19, -132.2, 19, -121, p.shade(0, -121, 0, -132, [(0, '#3a1a16'), (1, '#1a0c0a')]), edge='#e0b03a', ew=.9, r=1.2)      # coffin
    p.poly([(-20.5, -121), (20.5, -121), (17, -116.6), (-17, -116.6)], '#4a201a', edge='#e0b03a', ew=.8)
    for x in range(-15, 16, 6):
        p.disc(x, -126.6, 1.7, None, edge='#e0b03a', ew=.5)
    p.lamp(0, -124, 40, (1, .78, .38), .40)


@functools.lru_cache(None)
def chamber(dead=False):
    a = Art(-130, -150, 130, -100, 13, chamber_art, grain=.03)
    if dead:                                                           # the same room, all colour gone
        full = a.levels[0]
        grey = cv2.cvtColor(full[:, :, :3], cv2.COLOR_BGR2GRAY).astype(np.float32)
        out = full.copy()
        for n, k in enumerate((.42, .50, .56)):
            out[:, :, n] = np.clip(grey * k + 14, 0, 255).astype(np.uint8)
        a.levels = Art._pyramid(out)
    return a


def mercury(f, a=1., width=2.2):
    """Living silver in the little rivers."""
    if a <= 0:
        return
    with f.world() as p:
        for n, pts in enumerate(RIVERS):
            q = np.array(pts, float)
            xs = np.linspace(q[0, 0], q[-1, 0], 46) if q[0, 0] < q[-1, 0] else np.linspace(q[-1, 0], q[0, 0], 46)
            order = np.argsort(q[:, 0])
            ys = np.interp(xs, q[order, 0], q[order, 1]) + .35 * np.sin(xs * .3 + n)
            line = list(zip(xs, ys))
            w = width * (1.25 if n == 2 else .8 if n > 2 else 1)
            p.line(line, '#3f4c5c', w * 1.35, a)
            p.line(line, '#b9c9da', w, a)
            for k in range(7):
                u = (f.t * .16 + k / 7 + n * .13) % 1
                m = int(u * 40)
                p.line(line[m:m + 5], '#ffffff', w * .5, a * math.sin(math.pi * u))


def tomb(f, stops, tone=None, inside=1., silver=1., dead=None):
    f.sky(stops)
    f.puffs(-200, 330, 10, 20, 1500, 110, '#fff4e0', .28, .03, drift=160, seed=4)
    f.art(hill(), 0, 0, tone=tone)
    with f.world() as p:
        p.box(-3000, -4000, 3000, -418, tuple(v * w for v, w in zip(col('#33241a')[:3], tone or (1, 1, 1))))
    if inside > 0:
        if dead is None:
            f.art(chamber(), 0, 0, a=inside)
        else:
            f.art(chamber(), 0, 0, keep=(None, dead), rough=16)
            f.art(chamber(True), 0, 0, keep=(dead, None), rough=16)
        mercury(f, inside * silver)


def field(f):
    """Loess soil with a clay soldier waiting in it."""
    f.sky([(-40, '#3a2a1c'), (0, '#f0dcae'), (9, '#a9cbd8'), (40, '#4f8fc0')])
    with f.world() as p:
        p.poly([(-40, 0)] + [(x, 1.6 + 1.0 * math.sin(x * .16) + .5 * math.sin(x * .4)) for x in range(-40, 41, 2)] + [(40, 0)], '#a8b070')
        for x in (-10.4, -7.8, 9.4, 12.2):                             # bare fruit trees
            p.line([(x, 0), (x + .1, 3)], '#5a3f28', .34)
            for k in range(5):
                a = .5 + k * .52
                p.line([(x + .1, 2.6 + .1 * k), (x + 1.7 * math.cos(a), 3.4 + 1.8 * math.sin(a))], '#5a3f28', .14)
                p.disc(x + 1.7 * math.cos(a), 3.4 + 1.8 * math.sin(a), .26, '#e07a2e')


def soil(p):
    p.box(-40, -60, 40, 0, p.shade(0, 0, 0, -34, [(0, '#b98f5e'), (.35, '#a67b4a'), (.7, '#7d5a38'), (1, '#4a3524')]))
    r = np.random.default_rng(5)
    for a, b, q in r.random((520, 3)):
        p.disc(-20 + 40 * a, -.6 - 32 * b, .05 + .20 * q * q, ['#d9b27c', '#5a4029', '#8f6c46'][int(q * 3)], .6)
    for y in (-4.4, -9.5, -13.6, -23):
        p.line([(x, y + .3 * math.sin(x * .5 + y)) for x in range(-40, 41, 2)], '#d9b27c', .14, .4)
    p.box(-40, -.3, 40, .14, '#6f8f42')


BOTTOM = -20.6                                                        # floor of the buried trench


def well(f, depth, k=0.):
    field(f)
    with f.world() as p:
        soil(p)
        p.box(-9, BOTTOM - .5, 9, BOTTOM, '#8f7a5c')                   # old brick floor, fallen beams
        for x in (-7.6, -3.4, 4.6, 8.0):
            p.line([(x - 1.6, BOTTOM + 7.4 + .4 * math.sin(x)), (x + 2.2, BOTTOM + 6.7)], '#5a4029', .5, .8)
        for x, a in ((-6.3, .34), (-3.2, .42), (3.4, .42), (6.6, .34)):       # neighbours, still hidden
            with p.at(x, BOTTOM):
                p.c.push_group()
                soldier(p, CLAY, False, int(x * 3))
                p.c.pop_group_to_source()
                p.c.paint_with_alpha(a)
        p.box(-1.9, -depth, 1.9, .1, '#2c1e14')
        for y in np.arange(-.8, -depth + .4, -1.1):
            p.line([(-1.9, y), (-1.75, y - .5)], '#8f6c46', .12)
            p.line([(1.9, y), (1.75, y - .5)], '#8f6c46', .12)
    with f.world() as p:
        p.lamp(0, -depth + 1, 5, (1, .86, .58), .35)


def digger(p, x, y, t, tone, face=1, down=True):
    a = .5 + .5 * math.sin(t)
    p.person(x, y, 5.4, tone, arms=.18 + .26 * a, lean=-9 - 7 * a, face=face)
    hx, hy = x + face * 1.6, y + 2.7 + .9 * a
    p.line([(hx - face * .5, hy + 1.2), (hx + face * .7, hy - 2.1)], '#7a5230', .16)
    p.poly([(hx + face * .5, hy - 1.9), (hx + face * 1.05, hy - 2.1), (hx + face * 1.05, hy - 2.9), (hx + face * .7, hy - 3.1), (hx + face * .45, hy - 2.7)], '#7d858e')


def flakes(f, a, seed=3):
    """Paint coming off in chips."""
    r = np.random.default_rng(seed)
    with f.world() as p:
        for b, d, e, g in r.random((170, 4)):
            u = (b + f.t * (.30 + .25 * e)) % 1
            x = -1.7 + 3.4 * d + .35 * math.sin(f.t * 2.4 + b * 20)
            y = 6 * (.25 + .75 * g) * (1 - u) + .1
            q = .03 + .055 * e
            with p.at(x, y, 400 * u + 90 * b):
                p.poly([(-q, -q * .6), (q * .7, -q), (q, q * .6), (-q * .5, q)], ['#d8412f', '#2f8f5a', '#7a3a78', '#f0b8a0', '#3a6fb8'][int(g * 5)], a * min(1, 5 * u) * min(1, 5 * (1 - u)))


def studio_light(f, tone='#8a5a34'):
    dark = tuple(v * .18 for v in col(tone)[:3])
    f.sky([(-3, dark), (1, tuple(v * .42 for v in col(tone)[:3])), (9, dark)])
    with f.world() as p:
        p.lamp(0, 3.6, 6.4, (1, .80, .52), .40)
        p.box(-30, -20, 30, 0, p.shade(0, 0, 0, -4, [(0, '#5a4029'), (1, '#120c08')]))
        p.disc(0, .02, 1.9, '#120c08', .55, squash=.14)


def draw(f):
    i = f.i
    if i in (0, 14):
        k = cl(f.t / 3) if i == 0 else 0
        opening(f, k)
        if i == 0:
            f.big(0, '8,000 SOLDIERS', 262, 160, GOLD, delay=-.3)
            f.big(0, '1 SEALED TOMB', 398, 130, WHITE, delay=-.3)
    elif i in (1, 2):
        a, b = f.q[1][0] + .1, f.q[2][0] + .15
        depth = mix(4.6, 14.1, ss((f.t - a) / (b - a)))
        cy, z = f.track([(1, (-5.5, 42)), (2, (-12.6, 62)), ((2, 1.0), (-16.4, 102))], 1.2)
        f.view(0, cy, z)
        hit = f.since(2, .15)
        f.shake(7 * max(0, 1 - hit * 3) if hit > 0 else 0)
        well(f, depth)
        show = ss((hit - .1) / 1.0)                                    # the earth around him falls away
        with f.world() as p:
            if hit > 0:
                w = mix(1.9, 2.7, show)
                wide = mix(1.9, 5.2, ss(hit / .7))
                p.box(-wide, -14.1, wide, 0, '#4a3322')                # the farmers widen the shaft
                p.box(-wide, -14.35, wide, -14.0, '#8f6c46')
                p.box(-w, mix(-14.1, BOTTOM, show), w, -14.0, '#2c1e14')
                p.lamp(0, -16.5, 6, (1, .86, .58), .45 * show)
        f.art(one(-1), 0, BOTTOM, scale=1.0, tone=(1.1, 1.05, 1.0) if show > 0 else (.8, .74, .66), a=1 if show > 0 else .55)
        with f.world() as p:
            if show < 1:
                y1 = mix(-14.1, BOTTOM, show)
                if show > 0:
                    p.box(-1.9, BOTTOM, 1.9, y1, '#8a643f', .85 * (1 - show))
            t = f.t * 9
            if i == 1:
                digger(p, -.5, -depth, t, '#3a5f8a')
                digger(p, 5.4, 0, t + 2, '#c0392b', -1)
                p.line([(-6, 0), (-1.2, 6.6), (3.4, 0)], '#7a5230', .3)     # a tripod for the bucket
                y = -depth + 6 + 1.5 * math.sin(f.t * 1.5)
                p.line([(-1.2, 6.6), (-1.2, y + 1)], '#d9c9a8', .1)
                p.poly([(-1.7, y + 1), (-.7, y + 1), (-.85, y), (-1.55, y)], '#7d858e')
            else:
                for x, tone, face in ((-3.1, '#3a5f8a', 1), (3.6, '#c0392b', -1)):
                    p.person(x, -14.0, 5.4 * ss((hit - .35) / .3), tone, arms=.55 + .1 * math.sin(f.t * 5 + x), face=face)
        if hit > 0:
            f.burst(0, -14.3, f.q[2][0] + .15, 40, 12, '#e0b87e', .22, .9, seed=4, gravity=14)
        f.bloom(.35, 200)
        if i == 1:
            f.hud('MARCH 1974', f'{depth:.0f} FEET', "NEAR XI'AN, CHINA")
        else:
            f.big(2, 'LIFE-SIZE', 330, 180, GOLD, delay=1.0)
    elif i == 3:
        u = f.since(3)
        end = f.q[3][1] - f.q[3][0]
        k = ss((u - .35) / max(1.2, end - .7))
        z = math.exp(mix(math.log(175), math.log(57), k))
        f.view(mix(1.3, 0, k), mix(3.2, 3.9, k), z)
        f.sky([(8, '#5a4029'), (11, '#d9a878'), (24, '#7a5a4a')])
        f.art(army(), 0, 0)
        f.puffs(0, 8, 16, 4, 46, 5, '#e9c89a', .16, .10, drift=6, seed=3)
        f.bloom(.35, 200)
        f.hud('CLAY SOLDIERS', f'{int(round(math.exp(mix(0, math.log(8000), k)), -2 if k > .8 else 0)):,}', 'ESTIMATED TOTAL' if k > .98 else '')
    elif i in (4, 5, 6):
        u = f.since(4)
        cx, cy, z = f.track([(4, (0, 3.4, 138)), (5, (.05, 4.5, 215)), (6, (0, 3.5, 146))], .9)
        f.view(cx, cy, z)
        studio_light(f, '#8a5a34' if i < 5 else '#5a4a54')
        start = (f.q[4][1] - f.q[4][0]) * .42
        wipe = mix(-2.6, 2.6, ss((f.since(4) - start) / .9))
        five, six = f.since(5, .5), f.since(6)
        gone = mix(-3.2, .2, ss(five / 2.2)) if i == 5 else mix(.2, 3.4, ss(six / 1.7)) if i == 6 else -9
        f.art(one(-1), 0, 0)
        if i == 4:
            f.art(one(0), 0, 0, keep=(None, wipe), rough=.35)
        else:
            f.art(one(0), 0, 0, keep=(gone, None), rough=2.6)
            flakes(f, cl(five / .6) if i == 5 else 1 - .6 * ss((six - 1.6) / .8))
        f.bloom(.35, 200)
        if i == 4:
            for n, (word, tone, y) in enumerate((('PINK', '#ffb8a0', 5.5), ('RED', '#ff6a55', 4.75), ('GREEN', '#7fe0a0', 3.0))):
                f.label(word, 2.35, y, 92, tone, f.k(4, start + .55 + .28 * n, .2), dy=30, align='c')
        elif i == 5:
            s = 15 * cl(five / max(.8, f.q[5][1] - f.q[5][0] - .8))
            f.hud('AFTER IT MEETS THE AIR', f'{s:.0f} SEC', 'THE PAINT CURLS', RED if s > 14.5 else GOLD)
        else:
            m = 15 + 225 * ss(six / 1.5)
            f.hud('AFTER IT MEETS THE AIR', f'{int(m // 60)}:{int(m % 60):02d}', 'THE PAINT FALLS OFF', RED)
    elif i == 7:
        u = f.since(7)
        k = ss((u - .5) / 1.8)
        f.view(0, 0, 1)
        f.sky([(-2000, '#3a2a1c'), (190, '#e9cfa0'), (420, '#a9cbd8'), (900, '#4f8fc0')])
        z = mix(1, 1.18, k)
        with f.world() as p:                                           # the plain between the pits and the hill
            p.poly([(-560, 150), (560, 150), (900, -1000), (-900, -1000)], p.shade(0, 150, 0, -900, [(0, '#b9a868'), (.4, '#a68f56'), (1, '#6a5636')]))
            for n in range(26):
                y = 140 - 560 * (n / 26) ** 1.7
                w = .15 + .85 * (n / 26)
                for q in range(-6, 7):
                    p.disc(q * 190 * w + 60 * math.sin(n * 2.3 + q), y, 15 * w, ['#6f8f42', '#5f7f38'][n % 2], .8, squash=.5)
            hx, hs = 60, 1.0 * z
            pts = [(hx + x * .80 * hs, 146 + slope(x) * 1.75 * hs) for x in range(-640, 641, 16)]
            p.poly(pts, p.shade(hx - 200, 300, hx + 260, 140, [(0, '#8fae52'), (1, '#48692f')]))
            r = np.random.default_rng(3)
            for a, b in r.random((150, 2)):
                x = -600 + 1200 * a
                p.disc(hx + x * .80 * hs, 146 + (slope(x) * b) * 1.75 * hs + 3, 6 + 5 * b, ['#4f7a34', '#5f8f3e', '#3f6429'][int(b * 3)])
            path = [(-60, -420), (-120, -250), (20, -100), (10, 30), (58, 146)]
            q = np.array(path, float)
            ts = np.linspace(0, len(path) - 1, 60)
            way = [(float(np.interp(a, range(len(path)), q[:, 0])), float(np.interp(a, range(len(path)), q[:, 1]))) for a in ts]
            n = int(60 * k)
            for m in range(0, n, 2):
                p.disc(*way[m], 9 * (1 - .62 * m / 60), GOLD, squash=.6)
        f.view(0, mix(17.2, 18.4, k), 62)                              # the guards in front
        f.art(army(), 0, 0)
        f.view(0, 0, 1)
        f.bloom(.3, 210)
        f.label('1 MILE', 150, 20, 130, GOLD, f.k(7, 1.5, .25))
        f.arrow((60, 640), (60, 505), RED, 26, f.k(7, 1.7, .25))
    elif i in (8, 9):
        cx, cy, z = f.track([(8, (0, 10, .98)), ((8, .5), (0, -50, 2.3)), (9, (0, -112, 3.7)), ((9, 1.0), (-34, -124, 7.4))], 1.5)
        f.view(cx, cy, z)
        tomb(f, NOON, inside=f.k(8, .35, .5))
        with f.world() as p:
            p.lamp(0, -125, 190, (1, .72, .34), .30 * f.k(8, .4, .5))
        f.bloom(.55, 180)
        if i == 8:
            f.label('165 FT HIGH', 0, 196, 74, WHITE, f.k(8, .05, .15) * (1 - f.k(8, .5, .2)))
            f.big(8, 'THE FIRST EMPEROR', 330, 130, GOLD, delay=.55)
        else:
            f.big(9, 'RIVERS OF MERCURY', 330, 130, (.80, .90, 1), 'AS THE OLD TEXT DESCRIBES IT', delay=1.0)
    elif i == 10:
        u = f.since(10)
        f.view(0, mix(20, 6, cl(u / 3)), mix(1.5, 1.62, cl(u / 3)))
        tomb(f, NOON, tone=(.80, .78, .82))
        k = f.k(10, .7, .6)
        with f.world() as p:
            for n in range(9):                                         # probes in the soil
                x = -176 + n * 44
                y = slope(x)
                p.line([(x, y + 34), (x, y - 26 * f.k(10, .25 + .05 * n, .3))], '#eef2f6', 3)
                p.disc(x, y + 34, 5, RED)
        r = np.random.default_rng(6)
        with f.world() as p:
            for b, d, e in r.random((170, 3)):                         # mercury seeping up
                v = (b + f.t * .10 * (.6 + e)) % 1
                y = mix(-98, 160, v)
                x = (d - .5) * mix(230, 330, v) + 6 * math.sin(f.t * 2 + b * 30)
                if y < slope(x) + 20:
                    p.disc(x, y, 2.2 + 2.6 * e, '#dbe8f5', .85 * k * math.sin(math.pi * v) ** .6)
        f.bloom(.5, 185)
        ppb = mix(30, 250, ss((u - .8) / 1.3))
        f.hud('MERCURY IN THE SOIL', f'{ppb:.0f}', 'PARTS PER BILLION. NORMAL HERE: 30', RED if ppb > 200 else GOLD)
    elif i == 11:
        crossbows(f)
    elif i == 12:
        u = f.since(12)
        f.view(0, 46, mix(1.06, 1.18, ss(u / 2.5)))
        tomb(f, DUST, tone=(.86, .72, .66), inside=.0)
        with f.world() as p:
            p.box(-130, -150, 130, -100, '#120c08')
            p.box(-130, -150, 130, -100, GOLD, .10 + .06 * math.sin(f.t * 4))
        f.bloom(.4, 190)
        k = eo(f.since(12, .45) / .25)
        if k > 0:                                                      # a seal, stamped shut
            x, y = f.px(0, -125)
            s = 1.5 - .5 * k
            f.s.pill(x - 250 * s, y - 92 * s, 500 * s, 184 * s, (.66, .10, .08), k, 24)
            f.s.text('SEALED', x, y + 52 * s, 150 * s, WHITE, k, outline=0, shadow=False)
        f.hud('CLOSED FOR', f'{2200 * cl(u / 1.1):,.0f}', 'YEARS', GOLD)
    else:
        u = f.since(13)
        long = max(1.6, f.q[13][1] - f.q[13][0])
        cx, cy, z = f.track([(13, (40, -90, 3.0)), ((13, .3), (10, -122, 4.15))], 1.2)
        f.view(cx, cy, z)
        front = mix(150, -150, ss((u - .55) / (long - .7)))
        tomb(f, NOON, tone=(.84, .82, .86), dead=front, silver=1)
        with f.world() as p:                                           # a shaft lets the air in
            k = f.k(13, .05, .4)
            p.poly([(118, 170), (134, 170), (128, -118), (114, -118)], '#dff0fa', .85 * k)
            p.lamp(118, -122, 60, (.85, .95, 1), .55 * k)
        f.puffs(front + 12, -126, 30, 14, 60, 15, '#d9dde2', .5 * cl(u * 2 - .6), .9, drift=-30, seed=4)
        r = np.random.default_rng(5)
        with f.world() as p:
            for b, d, e in r.random((120, 3)):                         # colour turning to dust
                x = -126 + 252 * d
                if x > front:
                    v = (b + f.t * .5) % 1
                    p.disc(x + 5 * math.sin(f.t * 2 + b * 9), -108 - 38 * v, .5 + .8 * e, ['#d8412f', '#2f8f5a', '#e0b03a', '#9aa0a6'][int(e * 4)], .8 * math.sin(math.pi * v))
        f.bloom(.4, 195)
        f.big(13, 'AIR', 400, 260, SKY, delay=.25)


def crossbows(f):
    """The trap from the old text: nobody knows whether it is there."""
    u = f.since(11)
    f.view(mix(-1.2, .6, cl(u / 3)), 7.2, mix(42, 46, ss(u / 2.6)))
    f.sky([(-20, '#0d0806'), (0, '#3a2418'), (16, '#1c110c')])
    with f.world() as p:
        for n in range(9):                                             # a stone corridor
            x = -20 + n * 5.2
            p.box(x, 0, x + 5, 15.4, ('#6a5038', '#5f4732', '#735840')[n % 3], edge='#2a1a10', ew=.12)
            for y in (3.8, 7.7, 11.6):
                p.line([(x, y + (n % 2) * .6), (x + 5, y + (n % 2) * .6)], '#2a1a10', .12)
        p.box(-40, 15.4, 40, 40, p.shade(0, 15.4, 0, 30, [(0, '#4a3524'), (1, '#1c120c')]))
        p.box(-40, -40, 40, 0, p.shade(0, 0, 0, -12, [(0, '#7d5f42'), (1, '#1c120c')]))
        p.box(-40, 14.6, 40, 15.6, '#c9a06a')
        p.lamp(-6.5, 6, 11, (1, .74, .40), .65)
    fire = f.q[11][0] + (f.q[11][1] - f.q[11][0]) * .55
    v = f.t - fire
    with f.world() as p:
        x = mix(-12, -5.4, ss(u / max(.6, fire - f.q[11][0])))         # a lamp, a figure, one step too far
        p.person(x, 0 if v < 0 else -.0, 5.8 if v < .15 else mix(5.8, 3.6, ss((v - .15) / .2)), '#d9b48a', step=.7 * math.sin(f.t * 8) if v < 0 else .5, arms=.5 if v < .15 else .9, lean=0 if v < .15 else 12)
        p.disc(x + 1.9, 4.2 if v < .15 else 2.6, .34, '#ffe9b0')
        p.line([(-4.6, .7), (8, .7)], '#e9d9b8', .07, 1 if v < 0 else 0)
    for n, y in enumerate((3.2, 6.6, 10.0)):
        with f.world() as p:
            bow(p, 8.4, y, 0 if v < .06 * n else 1)
            if v > .06 * n:                                            # bolts fly past, into the wall behind
                x = max(-10.6 - n * .5, 6.6 - 62 * (v - .06 * n))
                y_ = y if n else 6.9
                p.line([(x, y_), (x + 2.6, y_)], '#d9c9a8', .13)
                p.poly([(x - .55, y_), (x + .1, y_ + .22), (x + .1, y_ - .22)], '#a9c0a4')
                p.poly([(x + 2.2, y_), (x + 2.9, y_ + .3), (x + 2.6, y_), (x + 2.9, y_ - .3)], '#c0392b')
    f.shake(5 * max(0, 1 - v * 4) if v > 0 else 0)
    f.bloom(.5, 185)
    f.big(11, 'TRUE? NOBODY KNOWS', 330, 130, GOLD, delay=(f.q[11][1] - f.q[11][0]) * .62)


def bow(p, x, y, shot):
    """A bronze crossbow on a stand, aimed left."""
    p.box(x + .8, 0, x + 1.3, y, '#4a3020')
    p.box(x - 1.8, y - .22, x + 2.6, y + .22, '#8a5c32', edge='#2a1a10', ew=.06)
    p.box(x + 1.2, y - .7, x + 1.8, y - .1, '#7f9a80')
    tip = [(x - 1.2, y + 2.3), (x - 1.9, y + 1.1), (x - 2.0, y), (x - 1.9, y - 1.1), (x - 1.2, y - 2.3)]
    p.line(tip, '#6a3f22', .34)
    p.line([tip[0], (x - 1.3 if shot else x + 1.2, y), tip[-1]], '#f0e4c4', .08)
    if not shot:
        p.line([(x - 2.4, y + .28), (x + 1.2, y + .28)], '#d9c9a8', .13)


def opening(f, k, z=None, mid=930):
    """The hill with its open heart on top, the army in front."""
    f.view(0, 0, 1, mid)
    f.sky([(-2000, '#2a1c12'), (200, '#f0b87c'), (420, '#a86a6a'), (900, '#2a2f54')])
    s = (z or 1.02) + .05 * k
    f.view(0, -mid * 0 + 0, s, mid - 250)                              # the plain lies 250 pixels above the middle
    f.art(hill(), 0, 0, tone=(1, .84, .74))
    f.art(chamber(), 0, 0)
    mercury(f, 1, 3.4)
    with f.world() as p:
        p.lamp(0, -125, 210, (1, .74, .34), .50 + .06 * math.sin(f.t * 5))
        for n in range(3):
            v = (f.t * .5 + n / 3) % 1
            p.box(-136 - 26 * v, -156 - 26 * v, 136 + 26 * v, -94 + 26 * v, None, (1 - v) * .8, edge=GOLD, ew=2.4)
    f.view(0, 0, 1, mid)
    with f.world() as p:                                               # dust where the pit begins
        p.box(-540, -mid * 2, 540, 32, p.shade(0, 32, 0, -90, [(0, '#8d6d4a', 0), (.35, '#8d6d4a', 1), (1, '#7a5c3d', 1)]))
    f.view(0, 10.5 + .35 + 0 * k, 60 + 3 * k, mid + 40)
    f.art(army(), 0, 0)
    f.puffs(0, 10, 12, 2.4, 22, 2.4, '#f0c896', .20, .10, drift=3, seed=3)
    f.bloom(.5, 180)
    f.view(0, 0, 1, mid)


def cover(f):
    opening(f, 0, 1.32, 1010)
    f.arrow((250, 470), (60, 150), RED, 30)
    f.s.text('NEVER OPENED', 540, 372, 210, WHITE, outline=.07, fit=1000)
    f.s.text('8,000 GUARDS', 540, 1715, 230, GOLD, outline=.07, fit=1000)


def sound(m):
    m.score('desert', 0, m.at(5), .8)
    m.score('night', m.at(5), m.at(7), .4)
    m.score('desert', m.at(7), m.at(12))
    m.score('deep', m.at(12), m.seconds, .8)
    m.fx(m.boom(2.2, 36), 0, 1.1)
    m.fx(m.bell(2.4, 196), .05, .7)
    for n in range(5):
        m.fx(m.kick(), .3 + .42 * n, .8)
    for n in range(7):
        m.fx(m.knock(150 + 20 * (n % 2)), m.at(1) + .2 + n * .34, .5, (n % 3 - 1) * .4)
    m.fx(m.clank(300), m.at(2) + .15, .9)
    m.fx(m.rush(1.2, 300, 2400), m.at(2) + .25, .4)
    m.fx(m.boom(1.8), m.at(2) + 1.0, .8)
    for n in range(16):
        m.fx(m.knock(100 + 5 * n), m.at(3) + .4 + n * .12, .35, n / 8 - 1)
    m.fx(m.whoosh(1.8, 150, 3000), m.at(3) + .3, .5)
    for n in range(3):
        m.fx(m.ping(74 + 4 * n, 1.), m.at(4) + (m.q[4][1] - m.q[4][0]) * .42 + .55 + .28 * n, .45, n - 1)
    m.fx(m.rush(m.at(7) - m.at(5), 1800, 8000), m.at(5) + .3, .22)
    for n in range(14):
        m.fx(m.tick(1500), m.at(5) + .5 + n * .16, .6)
    for n in range(10):
        m.fx(m.crack(), m.at(6) + .1 + n * .17, .08, n / 5 - 1)
    m.fx(m.boom(1.6), m.at(6) + 1.4, .8)
    m.fx(m.whoosh(1.6, 150, 2600), m.at(7) + .4, .5)
    m.fx(m.horn(2.2, 98), m.at(8) + .2, .5)
    m.fx(m.whoosh(1.5, 120, 1800, False), m.at(8) + .4, .5)
    m.fx(m.rush(m.at(10) - m.at(9), 500, 2600), m.at(9) + .3, .25)
    m.fx(m.ping(83, 2), m.at(9) + 1.0, .4)
    for n in range(12):
        m.fx(m.ping(84 + (n * 5) % 9, .3), m.at(10) + .5 + n * .15, .20, (n % 5 - 2) * .4)
    m.fx(m.alarm(.4, 247), m.at(10) + 2.0, .7)
    t = m.at(11) + (m.q[11][1] - m.q[11][0]) * .55
    for n in range(3):
        m.fx(m.knock(420), t + .06 * n, 1.1, .5)
        m.fx(m.whoosh(.35, 900, 7000, False), t + .06 * n, .7, .3 - .4 * n)
        m.fx(m.knock(180), t + .38 + .06 * n, .9, -.7)
    m.fx(m.boom(2, 34), m.at(12) + .45, 1.2)
    m.fx(m.clank(90), m.at(12) + .45, .6)
    m.fx(m.crack(), m.at(13) + .05, .5)
    m.fx(m.rush(2.6, 300, 5000), m.at(13) + .1, .5)
    m.fx(m.groan(1.8, 80, 52), m.at(13) + .7, .6)
