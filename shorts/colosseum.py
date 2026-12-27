"""The lift under the Colosseum. Units are feet, y = 0 is the arena sand."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, cl, eo, mix, ss

ID = 'colosseum'
TOPIC = 'Colosseum'
TITLE = "The Colosseum's Hidden Lion Elevator"
ABOUT = ('Roman crowds saw wild animals appear in the arena as if by magic. The trick was hidden under the sand: two floors of tunnels and 60 man-powered winches. '
         'Here is one of them, cut open, from the cage to the trapdoor. Simplified from the reconstruction by archaeologist Heinz-Jurgen Beste.')
TAGS = ['Colosseum', 'Ancient Rome', 'Gladiators', 'Roman Engineering', 'How It Worked']
SOURCES = [
    ('60 capstans two stories tall, four men per level, 40 for cages and 20 for scenery, 50,000 spectators, 40 feet of earth', 'https://www.smithsonianmag.com/history/secrets-of-the-colosseum-75827047/'),
    ('Animals released through trapdoors in the sand-covered wooden floor, 50,000 fans', 'https://www.history.com/news/1500-years-later-killer-animal-elevator-returns-to-colosseum'),
    ('Rebuilt lift and trapdoor, 25 feet tall', 'https://www.smithsonianmag.com/travel/how-ancient-romans-got-wild-animals-colosseum-180955580/'),
]
LINES = [
    ('How did a *lion* appear here|out of *nowhere?*', None, .30),
    ("The Colosseum's floor|was just *wood* and *sand.*", None, .28),
    ('Underneath:|*two stories* of tunnels.', None, .28),
    ('Cages. Scenery.|And men working *in the dark.*', None, .28),
    ("Here's the trick.|*Eight men* push this giant wheel.", None, .28),
    ('The ropes pull tight...|and the *cage* goes up.', None, .28),
    ('A ramp opens.|And the lion walks out|into the *light.*', None, .30),
    ('They had *sixty*|of these machines.', None, .28),
    ('*Forty* for animals.|*Twenty* for moving scenery.', None, .28),
    ('*Fifty thousand* people|watched the show.', None, .28),
    ('Almost none of them saw *this.*', None, .28),
    ('So...', None, .08),
]
FLOOR, MIDDLE = -26, -13                                     # lower and upper tunnel floors
SHAFT = (6, 14)                                              # the lift
AXLE = -9                                                    # the capstan


def brick(p, x0, y0, x1, y1, k=1., seed=1):
    p.box(x0, y0, x1, y1, (.50 * k, .33 * k, .23 * k))
    r = np.random.default_rng(seed)
    for n, y in enumerate(np.arange(y0, y1, .62)):
        for x in np.arange(x0 - (n % 2) * .8, x1, 1.6):
            a, b = max(x, x0), min(x + 1.5, x1)
            if b > a:
                v = k * (.8 + .4 * r.random())
                p.box(a, y, b, min(y + .54, y1), (.60 * v, .38 * v, .25 * v))


@functools.lru_cache(None)
def under():
    def paint(p):
        p.box(-70, -44, 70, FLOOR, p.shade(0, FLOOR, 0, -44, [(0, '#4b3a2c'), (1, '#1a120d')]))
        p.box(-70, FLOOR, 70, -1.4, '#17100c')
        for x0, x1 in ((-70, -46), (-42, -22), (-18, 18), (22, 42), (46, 70)):     # vaulted rooms on two floors
            for y0, y1 in ((FLOOR, MIDDLE - 1), (MIDDLE, -2)):
                m = (x0 + x1) / 2
                if x0 == -18:
                    continue
                p.box(x0, y0, x1, y1, '#2a1d15')
                p.lamp(m - 4, y0 + 7.6, 12, (1, .62, .24), .75)
                p.line([(m - 4, y0 + 5.6), (m - 4, y0 + 7)], '#6a4326', .4)
                p.disc(m - 4, y0 + 7.6, .6, '#ffe0a0', squash=1.6)
        p.box(-18, FLOOR, 18, -2, '#241811')
        for y in (FLOOR + 8, MIDDLE + 8):
            for x in (-16, 16.4):
                p.lamp(x, y, 14, (1, .62, .24), .7)
                p.disc(x, y, .6, '#ffe0a0', squash=1.6)
        for x in (-46, -22, 18, 42):
            brick(p, x, FLOOR, x + 4, -1.4, seed=int(x + 60))
        for x0, x1 in ((-70, -46), (-42, -22), (22, 42), (46, 70)):
            brick(p, x0, MIDDLE - 1, x1, MIDDLE, .9)
        p.box(-18, MIDDLE - .7, 4, MIDDLE, '#6a4a2a')          # wooden middle floor beside the shaft
        for x in np.arange(-18, 4, 2.2):
            p.line([(x, MIDDLE - .7), (x, MIDDLE)], '#3a2716', .12)
        for x, y, k in ((-60, FLOOR, 0), (-33, FLOOR, 1), (33, FLOOR, 1), (58, FLOOR, 0), (-60, MIDDLE, 2), (-33, MIDDLE, 0), (33, MIDDLE, 2), (58, MIDDLE, 0)):
            if k < 2:
                bars(p, x - 5, y, 10, 6)
                (lion if k else bear)(p, x - 3.6 if k else x, y + .3, .86)
                bars(p, x - 5, y, 10, 6, front=True)
            else:                                              # painted scenery: a palm and a rock
                p.poly([(x - 6, y), (x + 4, y), (x + 1, y + 4.4), (x - 3, y + 5)], '#7a6a52')
                p.line([(x + 4, y), (x + 5, y + 7)], '#7a5230', .8)
                for a in np.linspace(-.5, 3.6, 7):
                    p.line([(x + 5, y + 7), (x + 5 + 3 * math.cos(a), y + 7 + 2 * math.sin(a))], '#4f8a3c', .7)
        for x in SHAFT:                                        # guide rails
            p.box(x - .35, FLOOR, x + .35, -1.4, '#8a6236')
    return Art(-70, -44, 70, 0, 15, paint, grain=.06)


def bars(p, x, y, w, h, front=False):
    if not front:
        p.box(x, y, x + w, y + h, '#0c0806', .55)
    p.box(x, y - .1, x + w, y + .45, '#7a5230')
    p.box(x, y + h - .45, x + w, y + h, '#7a5230')
    if front:
        for k in np.linspace(x + .3, x + w - .3, 9):
            p.line([(k, y), (k, y + h)], '#9a9a94', .24)


def lion(p, x, y, s=1., t=0., face=1, leap=0.):
    """A drawn lion about 8 feet long: walk phase t, leap 0 to 1."""
    fur, dark, mane = '#d79a45', '#a86e2a', '#7a4418'
    with p.at(x + 3.6 * s, y + 2.4 * s, 16 * leap, s, sx=s * face):
        for n, (hx, ph, far) in enumerate(((-2.1, 0, 1), (1.7, 2.2, 1), (-2.4, 3.1, 0), (1.4, 5.2, 0))):
            q = .75 * math.sin(t + ph) * (1 - leap) + leap * (-1.2 if hx < 0 else 1.3)
            up = -.2 + leap * .6
            p.line([(hx, .2), (hx + q * .5 + (.25 if hx < 0 else -.1), -1.1), (hx + q, -2.2 + max(0, math.cos(t + ph)) * .3 * (1 - leap) + up)], dark if far else fur, .62)
        p.line([(-2.8, .7), (-4.1, .4), (-4.7, 1.2 + .3 * math.sin(t))], fur, .24)
        p.disc(-4.7, 1.3 + .3 * math.sin(t), .3, mane)
        p.poly([(-2.9, .9), (-1.4, 1.25), (.6, 1.1), (2.0, 1.45), (2.4, .2), (1.4, -.7), (-.8, -.35), (-2.4, -.6), (-3.1, .1)], fur, edge=dark, ew=.1)
        p.disc(2.5, 1.3, 1.45, mane)
        for a in np.linspace(0, 6.28, 14):
            p.disc(2.5 + 1.3 * math.cos(a), 1.3 + 1.3 * math.sin(a), .42, '#8f5420')
        p.disc(3.0, 1.5, .85, fur)
        p.poly([(3.3, 1.7), (4.3, 1.4), (4.2, .95 - .2 * leap), (3.3, .9)], '#e6b468')
        p.disc(4.25, 1.38, .17, '#2a1810')
        p.disc(3.3, 1.8, .13, '#1a0f0a')
        p.disc(2.7, 2.35, .3, dark)


def bear(p, x, y, s=1.):
    with p.at(x, y, 0, s):
        for k in (-1.8, -1, 1, 1.9):
            p.line([(k, 1.6), (k, .2)], '#3a2618', .8)
        p.disc(0, 2.5, 2.7, '#4a3020', squash=.55)
        p.disc(2.7, 2.7, 1.05, '#523626')
        p.disc(3.6, 2.5, .5, '#7a5a40')
        p.disc(2.4, 3.6, .32, '#523626')


@functools.lru_cache(None)
def bowl():
    """The stands behind the arena, full of people."""
    def paint(p):
        p.box(-120, 0, 120, 12, '#c9b48a')
        for x in range(-120, 120, 10):
            p.box(x, 0, x + .6, 12, '#a8906a')
        p.box(-120, 11.4, 120, 13, '#e6d6b0')
        r = np.random.default_rng(6)
        for tier in range(4):
            y0 = 13 + tier * 17
            for row in range(7):
                y = y0 + row * 2.1
                p.box(-120, y, 120, y + 2.1, (.62 - .05 * tier, .53 - .05 * tier, .40 - .04 * tier))
                for x in np.arange(-120, 120, 1.7):
                    if r.random() < .93:
                        c = [(.86, .80, .70), (.70, .28, .20), (.90, .88, .82), (.45, .32, .24), (.80, .62, .34), (.36, .40, .52)][int(r.random() * 6)]
                        k = .92 - .10 * tier
                        q = x + .5 * r.random()
                        p.disc(q, y + 1.2, .62, tuple(v * k for v in c))
                        p.disc(q, y + 2.1, .36, (.68 * k, .48 * k, .35 * k))
            p.box(-120, y0 + 14.7, 120, y0 + 17, '#cdb98f')
            for x in range(-120, 120, 8):
                p.box(x + 2, y0 + 14.7, x + 6, y0 + 16.4, '#7a684c')
        for x in range(-120, 121, 12):                        # masts and the sun sail
            p.line([(x, 80), (x, 96)], '#6a4a2a', .5)
        for x in range(-120, 120, 12):
            p.poly([(x, 94), (x + 12, 94), (x + 11, 86), (x + 6, 84), (x + 1, 86)], '#e9d3a4' if (x // 12) % 2 else '#c0593a')
    return Art(-120, 0, 120, 98, 8, paint)


def sky(f):
    f.sky([(-60, '#120c08'), (-1, '#120c08'), (0, '#d9b77a'), (90, '#a9cbe0'), (170, '#4f93c8')])
    f.art(bowl(), 0, 0, tone=(1.0, .95, .88))


def sand(p, hatch=0., gone=0.):
    """Planks and sand, with a trapdoor over the shaft; hatch 0 shut, 1 open."""
    a, b = SHAFT
    for x0, x1 in ((-70, a - 1), (b + 1, 70)):
        p.box(x0, -1.5, x1, -.5, '#7a5230', 1 - gone)
        p.box(x0, -.55, x1, .12, '#e2c388', 1 - gone)
        for x in np.arange(x0, x1, 3.1):
            p.line([(x, -1.5), (x, -.55)], '#4a2f18', .14, 1 - gone)
    with p.at(a - 1, -1.0, 62 * hatch):
        p.box(0, -.4, b - a + 2, .3, '#8a5f38')
        p.box(0, .3, b - a + 2, .85, '#e2c388', 1 - hatch * .5)


def machine(f, turn, lift, crew=True):
    """Capstan, ropes and cage. turn is the wheel angle, lift 0 at the bottom, 1 under the sand."""
    y = mix(FLOOR + .2, -9.2, lift)
    with f.world() as p:
        rope = '#d8c08a'
        p.box(AXLE - .9, FLOOR, AXLE + .9, -2, '#7a5230', edge='#4a2f18', ew=.15)
        for y0 in (FLOOR + 9.4, MIDDLE + 8.6):                 # drums
            p.box(AXLE - 2, y0, AXLE + 2, y0 + 2, '#94683a', edge='#4a2f18', ew=.15)
            for k in np.arange(0, 2, .32):
                p.line([(AXLE - 2, y0 + k), (AXLE + 2, y0 + k + .1)], rope, .18)
        top = -2.6
        for x, d in ((SHAFT[0] + .6, FLOOR + 10.6), (SHAFT[1] - .6, MIDDLE + 9.8)):
            p.line([(AXLE + 2, d), (4.4, d), (4.4, top), (x, top), (x, y + 6.4)], rope, .26)
            p.disc(4.4, top, .55, '#5a3a22', edge='#c9a56a', ew=.12)
            p.disc(x, top, .55, '#5a3a22', edge='#c9a56a', ew=.12)
        for level, base in enumerate((FLOOR, MIDDLE)):         # four arms and four men on each floor
            ends = []
            for k in range(4):
                a = turn + k * math.pi / 2 + level * .5
                ends.append((math.sin(a), AXLE + 6.8 * math.cos(a), k))
            for depth, x, k in sorted(ends):
                tone = tuple(v * mix(.62, 1.1, (depth + 1) / 2) for v in (.58, .39, .22))
                p.line([(AXLE, base + 3.7), (x, base + 3.7)], tone, .5)
                if crew:
                    skin = tuple(v * mix(.55, 1.15, (depth + 1) / 2) for v in (.84, .74, .58))
                    p.person(x + (.9 if math.cos(turn + k) > 0 else -.9), base, 5.4, skin, step=.8 * math.sin(f.t * 8 + k), arms=.45, face=-1 if x > AXLE else 1, lean=8 if x > AXLE else -8)
    return y


def cage(f, y, beast=True, ramp=0., walk=0.):
    a, b = SHAFT[0] + .5, SHAFT[1] - .5
    with f.world() as p:
        p.box(a, y, b, y + 6.4, '#0c0806', .45)
        if beast:
            lion(p, a - .1, y + .4, .84, t=f.t * 2 + walk)
        p.box(a, y - .1, b, y + .5, '#8a5f38')
        p.box(a, y + 5.9, b, y + 6.4, '#8a5f38')
        for k in np.linspace(a + .2, b - .2, 9):
            p.line([(k, y), (k, y + 6)], '#b9b9b2', .2, 1 - .8 * ramp)


def gladiator(p, x, h=6., t=0., face=-1, scared=0.):
    with p.at(x, 0, 0, 1, sx=face):
        p.person(0, 0, h, '#5a3524', step=.25 + .1 * math.sin(t * 3), arms=.35 + .2 * scared, lean=-6 * scared)
        p.poly([(-.9, 2.4), (.9, 2.4), (1.1, 3.6), (-.9, 3.6)], '#b23a26')
        p.disc(0, h * .93, .62, '#c9a24a')
        p.poly([(-.7, h * .97), (.8, h * .97), (.2, h * 1.16), (-.9, h * 1.08)], '#c22f22')
        p.poly([(1.2, 2.2), (2.6, 2.2), (2.6, 5), (1.9, 5.4), (1.2, 5)], '#9a2f22', edge='#e2b65a', ew=.16)
        p.line([(1.1, 4.0), (3.4, 5.5)], '#dfe5ea', .2)


def draw(f):
    i = f.i
    if i in (0, 11):
        u = (f.t if i == 0 else 0)
        f.view(14, 1.2, 25 + 1.0 * cl(f.t / 3) * (i == 0))
        sky(f)
        f.art(under(), 0, 0)
        y = machine(f, .4 + 1.1 * u, .93)
        cage(f, y, False, 1)
        f.puffs(11, 1, 22, 9, 15, 2.6, '#f4e2ba', .55, .7, seed=4)
        with f.world() as p:
            sand(p, 1)
            lion(p, 9.4 + 1.0 * u, 1.2 + 3.0 * math.sin(min(1, .35 + .45 * u) * math.pi), 1.5, t=f.t * 6, leap=.9)
            gladiator(p, 30.5, 7, f.t, -1, 1)
        f.bloom(.45, 185)
        if i == 0:
            f.big(0, 'OUT OF NOWHERE', 300, 160, WHITE, delay=-.3)
            f.big(0, 'HOW?', 480, 210, GOLD, delay=-.3)
    elif i == 1:
        f.view(0, 9, 9.6)
        sky(f)
        f.art(under(), 0, 0)
        with f.world() as p:
            p.box(-90, -200, 90, -.6, '#2a1c12', 1 - f.k(1, 1.5, .6))
            sand(p)
            gladiator(p, -16, 6.2, f.t, 1)
            gladiator(p, 14, 6.2, f.t + 1, -1)
        f.label('SAND', -34, 3.4, 90, GOLD, f.k(1, .9, .2))
        f.label('WOOD', 34, -5.4, 90, GOLD, f.k(1, 1.1, .2))
        f.bloom(.3, 200)
    elif i in (2, 3):
        cx, cy, z = f.track([(2, (0, 2, 9.6)), ((2, .1), (0, -14, 12)), (3, (-34, -14, 21)), ((3, 1.0), (33, -14, 21))], 1.3 if i == 2 else 1.7)
        f.view(cx, cy, z)
        sky(f)
        f.art(under(), 0, 0)
        machine(f, .4, 0)
        cage(f, FLOOR + .2)
        with f.world() as p:
            sand(p)
            for x, y, s in ((-54, FLOOR, 1), (-27, FLOOR, -1), (-52, MIDDLE, 1), (-26, MIDDLE, -1), (27, FLOOR, 1), (40, MIDDLE, -1), (52, FLOOR, -1), (26, MIDDLE, 1)):
                p.person(x + 2 * math.sin(f.t + x), y, 5.4, '#a8977a', step=.6 * math.sin(f.t * 6 + x), arms=.4, face=s)
        k = f.k(2, .9, .25) * (i == 2)
        f.arrow((-46, FLOOR), (-46, MIDDLE - 1), GOLD, 12, k)
        f.arrow((-46, MIDDLE), (-46, -2), GOLD, 12, k)
        f.label('2', -40, -9, 130, GOLD, k)
        f.label('1', -40, -22, 130, GOLD, k)
        f.bloom(.5, 175)
    elif i in (4, 5, 6):
        start = f.q[4][0] + .4
        turn = .4 + 1.5 * max(0, f.t - start) * (f.t < f.q[6][0]) + (0 if f.t < f.q[6][0] else 1.5 * (f.q[6][0] - start))
        lift = ss((f.t - f.q[5][0] - .1) / (f.q[6][0] - f.q[5][0] + .1)) * .93
        cx, cy, z = f.track([(4, (-8, -14, 22)), (5, (4, -14, 20)), (6, (12, -2, 24))], 1.0)
        f.view(cx, cy, z)
        sky(f)
        f.art(under(), 0, 0)
        y = machine(f, turn, lift)
        op = f.k(6, .05, .5)
        out = f.k(6, .8, 1.7)
        cage(f, y, out == 0, op, 0)
        with f.world() as p:
            sand(p, op)
            if i == 6:                                        # the ramp and the walk out
                with p.at(SHAFT[0] + 1, y + .5, mix(4, 50, op)):
                    p.box(0, -.25, 11.6, .25, '#a8783f')
                if op > .2:
                    p.lamp(10, -1, 13, (1, .92, .66), .5 * op)
                if out > 0:
                    x = mix(SHAFT[0] + .2, SHAFT[1] + 4, out)
                    yy = mix(y + .6, .2, cl(out * 1.35))
                    lion(p, x, yy, .95, t=f.t * 7)
        if i == 4:
            for level, base in enumerate((FLOOR, MIDDLE)):
                f.label('4 MEN', 0, base + 6.6, 92, GOLD, f.k(4, 1.1 + .25 * level, .2), 'c')
        if i == 5:
            f.arrow((16.6, -22), (16.6, -12), GOLD, 16, f.k(5, .3, .3))
        f.bloom(.5, 175)
    elif i in (7, 8):
        f.view(0, -13, 12)
        f.sky([(-90, '#120c08'), (60, '#1b120c')])
        with f.world() as p:
            for n in range(60):
                k = f.k(7, .1 + .02 * n, .15)
                c, r = n % 6, n // 6
                x, y = -37 + c * 14.8, 17 - r * 6.3
                late = f.k(8, .1 if n < 40 else 1.0, .25)
                scenery = n >= 40
                if k <= 0:
                    continue
                with p.at(x, y, 0, k):
                    p.box(-5.6, -2.7, 5.6, 2.9, tuple(mix(u, v, late) for u, v in zip((.22, .15, .10), (.12, .32, .38) if scenery else (.42, .26, .08))), edge='#7a5a34', ew=.16, r=.6)
                    a = f.t * 2 + n
                    for q in range(4):
                        p.line([(-2.6, 0), (-2.6 + 2.2 * math.cos(a + q * math.pi / 2), 2.2 * math.sin(a + q * math.pi / 2) * .55)], '#c9945a', .5)
                    p.disc(-2.6, 0, .6, '#8a5f38')
                    if scenery:
                        p.line([(2.6, -2), (3, 1)], '#a8783f', .5)
                        for q in np.linspace(-.4, 3.5, 6):
                            p.line([(3, 1), (3 + 1.6 * math.cos(q), 1 + 1.1 * math.sin(q))], '#6fae58', .5)
                    else:
                        lion(p, .9, -1.8, .46, t=f.t * 3 + n)
        f.bloom(.35, 200)
        f.big(7, '60 WINCHES', 330, 160, GOLD)
        f.big(8, '40 ANIMAL  +  20 SCENERY', 330, 110, GOLD)
    else:
        cy, z = f.track([(9, (46, 9.0)), (10, (-13, 11.5))], 1.4)
        f.view(0, cy, z)
        sky(f)
        f.art(under(), 0, 0)
        y = machine(f, f.t * 1.5, .5 + .4 * math.sin(f.t))
        cage(f, y)
        with f.world() as p:
            sand(p)
            gladiator(p, -10, 6.2, f.t, 1)
            gladiator(p, 7, 6.2, f.t + 1, -1)
            r = np.random.default_rng(3)
            for a, b in r.random((120, 2)):                    # arms going up in the crowd
                h = max(0, math.sin(f.t * 5 + a * 12))
                p.line([(-60 + 120 * a, 15 + 60 * b), (-60 + 120 * a, 15 + 60 * b + 2.4 * h)], '#f4e2c0', .5)
        f.bloom(.4, 185)
        f.big(9, '50,000', 420, 230, WHITE)
        f.big(10, 'HIDDEN BELOW', 420, 150, GOLD, delay=.8)


def cover(f):
    f.t = 1.2
    f.view(16, 3, 25, 1160)
    sky(f)
    f.art(under(), 0, 0)
    y = machine(f, .9, .93)
    cage(f, y, False, 1)
    f.puffs(11, 1, 22, 9, 15, 2.6, '#f4e2ba', .55, .7, seed=4)
    with f.world() as p:
        sand(p, 1)
        lion(p, 10.2, 4.6, 1.55, t=2, leap=.9)
        gladiator(p, 32.6, 7, 1, -1, 1)
    f.bloom(.45, 185)
    f.s.text('LION', 540, 300, 270, WHITE, outline=.07, fit=1000)
    f.s.text('ELEVATOR', 540, 560, 270, GOLD, outline=.07, fit=1000)


def sound(m):
    m.score('machine')
    m.fx(m.crowd(m.at(1) + .4), 0, 1.0)
    m.fx(m.boom(1.8), 0, .8)
    m.fx(m.whoosh(.9), .05, .4)
    m.fx(m.crowd(m.at(2) - m.at(1)), m.at(1), .6)
    m.fx(m.whoosh(1.4, 180, 3000, False), m.at(2) + .1, .5)
    m.fx(m.rumble(m.at(7) - m.at(2), 90), m.at(2), .35)
    m.fx(m.whoosh(1.4), m.at(3) + .9, .3)
    k, a, b = 0, m.at(4) + .5, m.at(6)
    while a + k * .33 < b:
        m.fx(m.knock(130 + 20 * (k % 3)), a + k * .33, .4, (k % 2) - .5)
        k += 1
    m.fx(m.groan(m.at(6) - m.at(5), 90, 130), m.at(5), .7)
    m.fx(m.clank(240), m.at(6) + .05, .5)
    m.fx(m.boom(1.5), m.at(6) + .5, .7)
    m.fx(m.crowd(2.6), m.at(6) + .8, 1.2)
    for n in range(20):
        m.fx(m.knock(160 + 8 * n), m.at(7) + .1 + .06 * n, .22, n / 10 - 1)
    m.fx(m.ping(76), m.at(8) + .1, .3)
    m.fx(m.ping(81), m.at(8) + 1.0, .3)
    m.fx(m.crowd(m.at(11) - m.at(9)), m.at(9), 1.2)
    m.fx(m.whoosh(1.3, 180, 3000, False), m.at(10) + .1, .5)
