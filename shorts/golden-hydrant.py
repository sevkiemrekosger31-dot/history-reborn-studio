"""San Francisco, 1906: the fire hydrant that kept working. Units are feet. In the street pictures y = 0 is the pavement; the map is in blocks."""
import functools
import math

import numpy as np

from studio.cut import GOLD, GREEN, RED, SKY, WHITE, Art, cl, cloud_plate, eo, mix, ss

ID = 'golden-hydrant'
TOPIC = 'San Francisco earthquake of 1906'
TITLE = 'This Little Hydrant Saved a Whole Neighborhood'
ABOUT = ('After the San Francisco earthquake of April 18, 1906, the water pipes were broken and the city burned for three days. '
         'On the hill at 20th and Church Streets one hydrant still had water. This cutaway shows how tired horses, long ropes and a crowd of neighbors '
         'helped save the Mission District, and why the hydrant is painted gold every year. Streets, houses and the map are simplified.')
TAGS = ['San Francisco', '1906 Earthquake', 'Golden Hydrant', 'American History', 'Disaster']
SOURCES = [
    ('Mains broken, one working hydrant found, horses too exhausted, residents pulled the engines by rope, fire held at 20th Street, gold paint at 5:12 a.m.',
     'https://firerescue1.com/firefighting-history/articles/the-golden-legacy-of-san-franciscos-little-hydrant-that-could-NlAtbIdmLBoNN8b1'),
    ('Seven-hour fight, most of the damage came from the fires, water mains broken and dry', 'https://www.thebolditalic.com/this-golden-hydrant-saved-the-mission-the-bold-italic-san-francisco/'),
    ('Shaking for about a minute, three days of fire, broken water and gas mains', 'https://www.archives.gov/exhibits/sf-earthquake-and-fire/earthquake-fire.html'),
    ('More than 28,000 buildings destroyed', 'https://www.history.com/articles/1906-san-francisco-earthquake'),
    ('About 300 neighborhood men hauled a pump wagon up the hill', 'https://www.foundsf.org/Golden_Hydrant'),
    ('Corner of 20th and Church, painted gold every April 18 since the 1960s', 'https://en.wikipedia.org/wiki/Golden_Fire_Hydrant'),
]
LINES = [
    ('This little *hydrant*|saved a whole *neighborhood.*', None, .30),
    ('San Francisco, *April 18, 1906.*|The ground *shakes* for a minute.', 'San Francisco, April eighteenth, nineteen oh six. The ground shakes for a minute.', .28),
    ("But that isn't what|*destroys* the city.", None, .24),
    ('This is. *Fire.*', None, .28),
    ('And under the streets,|the water pipes have *snapped.*', None, .28),
    ('Firefighters try hydrant|after hydrant. *Nothing.*', None, .28),
    ('For *three days,*|the city burns.', None, .26),
    ('More than *28,000 buildings*|are gone.', 'More than twenty-eight thousand buildings are gone.', .30),
    ('Then, on a hill above the *Mission,*|somebody finds one that *works.*', None, .28),
    ('But the fire engines are down *here,*|and the horses are *worn out.*', None, .28),
    ('So the *neighbors* grab ropes...|and *pull.*', None, .28),
    ('They fight the flames|for *seven hours.*', None, .28),
    ('And the fire stops. Right *here.*|At *20th Street.*', 'And the fire stops. Right here. At twentieth street.', .32),
    ('Now, every April 18, before sunrise,|somebody paints it *gold.*', 'Now, every April eighteenth, before sunrise, somebody paints it gold.', .30),
    ("So if you're ever on that corner...", None, .08),
]
PAINT = ('#c9a27a', '#8fae9a', '#c98f7a', '#9aa9c4', '#d9c48a', '#b59ab0', '#a8b88a', '#d0b8a0')


# --- the hydrant -----------------------------------------------------------------------
def hydrant(p, x, y, s=1., tone='gold', drip=0.):
    """A ball-top street hydrant, about two and a half feet tall."""
    a, b, c = dict(gold=('#8a5a0c', '#ffe98a', '#e0a01c'), iron=('#3a3f45', '#c9d0d6', '#7d868e'), dull=('#6a5a2c', '#d9c48a', '#a88f4a'))[tone]
    g = lambda r: p.shade(-r, 0, r, 0, [(0, a), (.32, b), (.6, c), (1, a)])
    line = '#3a2408' if tone != 'iron' else '#1c2024'
    with p.at(x, y, scale=s):
        p.box(-.62, 0, .62, .13, g(.62), edge=line, ew=.03, r=.04)
        for q in (-.48, -.24, 0, .24, .48):
            p.box(q - .05, .13, q + .05, .19, c, edge=line, ew=.015)
        p.poly([(-.42, .13), (.42, .13), (.34, .34), (.33, 1.55), (-.33, 1.55), (-.34, .34)], g(.42), edge=line, ew=.03)
        for yy in (.42, .52):
            p.line([(-.34, yy), (.34, yy)], line, .02, .7)
        for sgn in (-1, 1):                                      # the two mouths at the sides
            q = [(sgn * .30, 1.02), (sgn * .56, .99), (sgn * .56, 1.39), (sgn * .30, 1.36)]
            p.poly(q, p.shade(0, 1.4, 0, 1.0, [(0, b), (1, a)]), edge=line, ew=.03)
            lo, hi = sorted((sgn * .54, sgn * .70))
            p.box(lo, .95, hi, 1.43, p.shade(0, 1.44, 0, .95, [(0, b), (.5, c), (1, a)]), edge=line, ew=.03, r=.04)
            p.box(min(sgn * .70, sgn * .78), 1.12, max(sgn * .70, sgn * .78), 1.26, c, edge=line, ew=.02)
        p.disc(0, 1.19, .27, a, edge=line, ew=.03)                # and the big one in front
        p.disc(0, 1.19, .21, p.shade(-.2, 1.4, .2, 1.0, [(0, b), (1, c)]), edge=line, ew=.02)
        p.poly([(-.08, 1.19), (-.04, 1.27), (.04, 1.27), (.08, 1.19), (.04, 1.11), (-.04, 1.11)], a)
        p.box(-.42, 1.55, .42, 1.67, g(.42), edge=line, ew=.03, r=.03)
        dome = [(.36 * math.cos(q), 1.67 + .42 * math.sin(q)) for q in np.linspace(0, math.pi, 30)]
        p.poly(dome, p.shade(-.36, 2.1, .36, 1.67, [(0, b), (.5, c), (1, a)]), edge=line, ew=.03)
        for q in (-.18, 0, .18):
            p.line([(q, 1.68), (q * .7, 2.02)], a, .025, .7)
        p.box(-.09, 2.06, .09, 2.17, c, edge=line, ew=.02)
        p.disc(0, 2.27, .15, p.shade(-.12, 2.4, .12, 2.15, [(0, b), (1, c)]), edge=line, ew=.025)
        p.line([(-.20, .60), (-.20, 1.50)], '#ffffff', .05, .45)
        if drip:
            u = drip % 1
            p.disc(.78, 1.1 - 1.1 * u * u, .05, '#bfe9f5')


# --- the city ----------------------------------------------------------------------------
def house(p, x, w, h, tone, seed=0, lit=.4, burnt=False):
    """A narrow wooden row house with a bay window."""
    r = np.random.default_rng(seed)
    if burnt:
        q = [(x, 0)]
        for k in range(8):
            q.append((x + w * k / 7, h * (.15 + .55 * r.random() * (1 if k % 2 else .4))))
        p.poly(q + [(x + w, 0)], '#17110f', edge='#3a2018', ew=.3)
        p.box(x + w * .62, 0, x + w * .74, h * (.5 + .4 * r.random()), '#241814')
        return
    dark = tuple(int(tone[k:k + 2], 16) / 255 * .55 for k in (1, 3, 5))
    p.box(x, 0, x + w, h, p.shade(x, 0, x + w, 0, [(0, tone), (1, dark)]), edge='#241a18', ew=.25)
    for y in np.arange(1.2, h, 1.2):
        p.line([(x, y), (x + w, y)], '#241a18', .06, .35)
    kind = seed % 3
    if kind == 0:
        p.poly([(x - .8, h), (x + w / 2, h + w * .55), (x + w + .8, h)], '#4a3a3a', edge='#241a18', ew=.25)
        p.disc(x + w / 2, h + w * .18, w * .09, '#efe3c6')
    elif kind == 1:
        p.box(x - .9, h, x + w + .9, h + 1.4, '#efe3c6', edge='#241a18', ew=.2)
        p.box(x + w * .3, h + 1.4, x + w * .7, h + 3.2, '#efe3c6', edge='#241a18', ew=.2)
    else:
        p.box(x - .7, h, x + w + .7, h + 1.0, '#6a4a3a', edge='#241a18', ew=.2)
        p.box(x + w * .72, h, x + w * .86, h + 5, '#8a4a38', edge='#241a18', ew=.2)
    bx0, bx1 = x + w * .10, x + w * .58
    for fl in range(max(1, int(h // 11))):
        y = 2.6 + fl * 11
        p.poly([(bx0, y - 1), (bx0 + w * .09, y - 1.8), (bx1 - w * .09, y - 1.8), (bx1, y - 1), (bx1, y + 7), (bx0, y + 7)], '#efe3c6', edge='#241a18', ew=.18)
        for k in range(3):
            a = bx0 + w * (.03 + .155 * k)
            glow = r.random() < lit
            p.box(a, y + .4, a + w * .125, y + 6, '#ffd98a' if glow else '#2c3a4e', edge='#241a18', ew=.14)
            p.line([(a, y + 3.2), (a + w * .125, y + 3.2)], '#241a18', .12)
        a = x + w * .68
        if fl == 0:
            p.box(a, 0, a + w * .22, 7.6, '#5a2c22', edge='#241a18', ew=.18)
            p.box(a + w * .03, 5.6, a + w * .19, 7.0, '#ffd98a' if lit > .3 else '#2c3a4e')
        else:
            p.box(a, y + .4, a + w * .2, y + 6, '#ffd98a' if r.random() < lit else '#2c3a4e', edge='#241a18', ew=.14)


@functools.lru_cache(None)
def row(burnt=False, seed=0, n=12, lit=.4, low=20, high=32):
    """A stretch of street, 14 feet per house."""
    def paint(p):
        r = np.random.default_rng(seed)
        x = 0
        for k in range(n):
            h = low + (high - low) * r.random()
            house(p, x, 13.6, h, PAINT[(k * 3 + seed) % 8], k + seed * 7, lit, burnt)
            x += 14
    return Art(-2, 0, n * 14 + 2, high + 12, 10, paint, grain=.10)


@functools.lru_cache(None)
def skyline(burnt=False):
    """Downtown from far away."""
    def paint(p):
        r = np.random.default_rng(6)
        for k in range(60):
            x, w = -310 + k * 10.5, 9 + 8 * r.random()
            h = 18 + 46 * r.random() ** 2.2 + 20 * math.exp(-((x + 40) / 90) ** 2)
            if burnt:
                q = [(x, 0)] + [(x + w * m / 5, h * (.35 + .5 * r.random())) for m in range(6)] + [(x + w, 0)]
                p.poly(q, ('#120d0d', '#1a1110')[k % 2])
                continue
            p.box(x, 0, x + w, h, ('#3a3440', '#443a44', '#2e2a38')[k % 3], edge='#1c1820', ew=.3)
            for a in np.arange(x + 1.5, x + w - 1.5, 3):
                for b in np.arange(4, h - 3, 5):
                    if r.random() < .30:
                        p.box(a, b, a + 1.4, b + 2.4, '#ffcf7a', .9)
        p.box(-58, 0, -36, 96, '#120d0d' if burnt else '#4a4250', edge='#1c1820', ew=.4)      # one tall tower and a clock tower at the bay
        p.poly([(-59, 96), (-35, 96), (-41, 112), (-53, 112)], '#120d0d' if burnt else '#5a4a50')
        p.box(118, 0, 132, 74, '#120d0d' if burnt else '#4a4250', edge='#1c1820', ew=.4)
        p.box(120, 74, 130, 92, '#120d0d' if burnt else '#5a525e')
        p.poly([(119, 92), (131, 92), (125, 106)], '#120d0d' if burnt else '#5a4a50')
        if not burnt:
            p.disc(125, 66, 5, '#efe3c6', edge='#1c1820', ew=.6)
    return Art(-316, 0, 330, 116, 4, paint, grain=.06)


NIGHTFIRE = [(-200, '#0a0606'), (0, '#ff8a3a'), (60, '#8a2c1c'), (220, '#2a1016'), (500, '#0a0810')]


def earth(p, x0=-200, x1=200, y=0., deep=-80, tone='#5a4634', rough=1):
    p.box(x0, y - 300, x1, y, p.shade(0, y, 0, y + deep, [(0, tone), (.35, '#3a2c22'), (1, '#120d0b')]))
    r = np.random.default_rng(3)
    for a, b, c in r.random((160, 3)):
        p.disc(x0 + (x1 - x0) * a, y - 1.5 + deep * b, .25 + .75 * c, ('#7a6248', '#2a201a', '#8a7a62')[int(c * 3)], .55, squash=.7)


def cobble(p, x0, x1, y=0.):
    p.box(x0, y - 1.1, x1, y, '#6a6460')
    for x in np.arange(x0, x1, 1.15):
        p.box(x + .06, y - .95, x + 1.08, y - .06, ('#8a827a', '#77706a', '#948c84')[int(x * 7) % 3], r=.2)


def folk(p, x, y, h=5.7, kind=0, step=0., arms=0., lean=0., face=1):
    """Plain people of 1906: derby hats, caps, long skirts."""
    tone = ('#2c3444', '#4a3a30', '#3a4a3c', '#5a3a4a', '#2a2a30')[kind % 5]
    p.person(x, y, h, tone, step=step, arms=arms, lean=lean, face=face)
    r = math.radians(lean)
    at = lambda u, v: (x - math.sin(r) * v * h + u * h * math.cos(r), y + math.cos(r) * v * h + u * h * math.sin(r))
    hx, hy = at(0, .925)
    p.disc(hx, hy, .075 * h, '#d9a77e')
    with p.at(*at(0, 0), lean, h, sx=h * face):
        if kind % 3 == 1:
            p.poly([(-.075, .52), (.075, .52), (.20, .04), (-.20, .04)], ('#7a4a5a', '#4a5a7a')[kind % 2])
            p.poly([(-.10, .95), (.10, .95), (.06, 1.03), (-.06, 1.03)], '#8a5a3a')
        elif kind % 3 == 0:
            p.poly([(-.12, .96), (.12, .96), (.12, .985), (.065, .985), (.055, 1.06), (-.055, 1.06), (-.065, .985), (-.12, .985)], '#17141a')
        else:
            p.poly([(-.08, .95), (.13, .95), (.10, .985), (.05, 1.02), (-.07, 1.015)], '#4a4038')


def fireman(p, x, y, h=6., arms=.5, step=0., face=1, lean=0.):
    p.person(x, y, h, '#23344e', step=step, arms=arms, face=face, lean=lean)
    with p.at(x, y, lean, h, sx=h * face):
        p.disc(0, .925, .075, '#d9a77e')
        p.poly([(-.18, .925), (-.10, .97), (.09, .985), (.13, .965), (.09, .955), (-.08, .945)], '#a02a1c')
        p.disc(0, .965, .085, '#a02a1c', squash=.95)
        p.poly([(-.085, .895), (.085, .895), (.085, .955), (-.085, .955)], '#d9a77e')
        p.line([(-.10, .52), (.10, .52)], '#c9a24a', .03)


def engine_(p, x, y, turn=0., roll=0., smoke=False):
    """A horse-drawn steam pump, about fourteen feet long."""
    with p.at(x, y, turn):
        p.line([(-6, 3.2), (6.6, 3.2)], '#a02a1c', .7)
        p.line([(6.6, 3.2), (11.5, 2.4)], '#7a5a3a', .32)
        p.box(-5.6, 3.2, -2.0, 8.4, p.shade(-5.6, 0, -2, 0, [(0, '#6a737c'), (.35, '#f4f7fa'), (1, '#59626b')]), edge='#1c2024', ew=.14, r=.3)
        for yy in (4.2, 5.8, 7.4):
            p.box(-5.7, yy, -1.9, yy + .3, '#e0b04a')
        p.poly([(-4.9, 8.4), (-2.7, 8.4), (-3.2, 9.6), (-3.2, 11), (-4.4, 11), (-4.4, 9.6)], '#e0b04a', edge='#5a3a10', ew=.12)
        p.box(-1.4, 3.6, 1.6, 6.4, '#c98a2c', edge='#5a3a10', ew=.14, r=.3)
        p.disc(.1, 7.1, .85, '#e0b04a', edge='#5a3a10', ew=.12)
        p.disc(.1, 4.9, .7, '#8a5a1c', edge='#5a3a10', ew=.1)
        p.box(2.4, 3.6, 5.8, 5.4, '#a02a1c', edge='#3a100a', ew=.14)
        p.box(3.6, 5.4, 6.2, 5.9, '#3a2418')
        p.line([(3.7, 5.8), (3.4, 7.4)], '#3a2418', .3)
        for wx, r in ((-4.0, 2.7), (4.6, 2.1)):
            p.disc(wx, r, r, None, edge='#1c1410', ew=.42)
            p.disc(wx, r, r - .32, None, edge='#e0b04a', ew=.18)
            for k in range(10):
                a = roll / r + k * math.pi / 5
                p.line([(wx, r), (wx + (r - .3) * math.cos(a), r + (r - .3) * math.sin(a))], '#a02a1c', .22)
            p.disc(wx, r, .42, '#e0b04a', edge='#5a3a10', ew=.1)


def horse(p, x, y, turn=0., tired=0., tone='#5a3a28', t=0., step=0.):
    """Facing right, plain and dark. tired lets the head hang."""
    with p.at(x, y, turn):
        for k, lx in enumerate((-2.6, -2.0, 1.7, 2.3)):
            s = .5 * step * math.sin(t * 7 + k * 1.7)
            p.line([(lx, 3.0), (lx + s * .6 - .1, 1.6), (lx + s, .15)], tone if k % 2 else '#3a2418', .55)
            p.box(lx + s - .3, 0, lx + s + .35, .35, '#17100c')
        p.poly([(-3.3, 4.6), (-2.6, 5.3), (0, 5.0), (2.0, 5.3), (3.0, 4.6), (2.6, 3.0), (0, 2.6), (-2.6, 2.8)], tone, edge='#2a180e', ew=.12)
        p.line([(-3.2, 4.7), (-3.9, 3.6), (-3.8, 2.2)], '#1c100a', .45)
        dip = mix(62, -34, tired) + 2.5 * math.sin(t * 2.2 + x)
        with p.at(2.3, 4.5, dip):
            p.poly([(-.5, .75), (2.6, .62), (2.6, -.5), (-.4, -.95)], tone)
            p.line([(0, .8), (2.7, .72)], '#1c100a', .42)
            with p.at(2.5, 0, mix(-104, -44, tired)):
                p.poly([(-.5, .7), (1.0, .6), (2.3, .34), (2.4, -.3), (1.0, -.62), (-.4, -.6)], tone, edge='#2a180e', ew=.08)
                p.poly([(-.35, .6), (-.2, 1.25), (.15, .62)], tone)
                p.disc(.65, .2, .11, '#0c0806')
        p.box(-2.2, 4.9, 1.8, 5.2, '#1c100a')
        p.disc(2.1, 4.3, .95, None, edge='#1c100a', ew=.32, squash=1.4)


# --- map ---------------------------------------------------------------------------------------
LAND = [(-7.5, 9.2), (-4, 9.8), (-1, 10.1), (1.5, 9.7), (3.2, 8.2), (4.2, 6.2), (4.8, 4.0), (5.6, 2.4), (5.2, .6), (5.9, -1.4), (5.4, -3.4), (6.4, -5.4), (5.6, -9), (5.6, -20), (-12, -20), (-12, 9)]
BURNT = [(-1.7, 8.9), (.6, 9.3), (2.4, 8.4), (3.7, 6.2), (4.3, 4.0), (4.9, 2.5), (3.4, .9), (2.5, -.7), (1.4, -2.3), (.8, -3.4), (-1.9, -3.4), (-1.6, -1.0), (-1.5, 2.0), (-1.7, 5.5)]


def city_map(f, u, line=0.):
    """The tip of the peninsula from above. u is how much of the burnt area is burnt."""
    f.sky([(-30, '#123a4e'), (30, '#1c5a70')])
    with f.world() as p:
        p.poly([(x * 1.03, y * 1.02 + .1) for x, y in LAND], '#e9f6f4', .25)
        p.poly(LAND, '#d9c8a0', edge='#8a7650', ew=.10)
        with p.clip(LAND):
            for k in range(-14, 12):
                p.line([(k * .62, 10.5), (k * .62, 1.0)], '#b8a478', .07)
            for k in range(2, 17):
                p.line([(-12, k * .62), (6, k * .62)], '#b8a478', .07)
            for k in range(-20, 14):
                p.line([(k * .62, 1.0 - .1), (k * .62, -20)], '#b8a478', .07)
            for k in range(1, 26):
                p.line([(-12, .6 - k * .62), (6, .6 - k * .62)], '#b8a478', .07)
            p.line([(4.4, 5.8), (-6.5, -2.6)], '#efe3c2', .34)          # Market Street
            p.line([(4.4, 5.8), (-6.5, -2.6)], '#a08a5a', .06)
            p.box(-3.4, -4.4, -2.1, -3.4, '#8fae6a')                      # the park below the hydrant
        c = (1.6, 4.0)
        grown = [(c[0] + (x - c[0]) * u, c[1] + (y - c[1]) * u) for x, y in BURNT]
        with p.clip(LAND):
            if u > 0:
                p.poly(grown, '#241412', .92, edge='#ff6a2a', ew=.26 * (1 - line))
                with p.clip(grown):
                    for a, b, q in np.random.default_rng(5).random((150, 3)):
                        x, y = -2 + 7 * a, -3.4 + 13 * b
                        p.disc(x, y, .10 + .22 * q, '#ff8a3a', (.35 + .35 * math.sin(f.t * 6 + 30 * q)) * (1 - .8 * line))
    if u > 0 and line < 1:
        n = 26
        for k in range(n):
            x, y = grown[k * len(grown) // n]
            f.fire(x + .3 * math.sin(k * 3), y - .2, 5, 1.4, .8, .7, .75 * (1 - line), seed=k + 1)


# --- pictures ------------------------------------------------------------------------------------
def hero(f, u=0.):
    """The hydrant in front, the burning city behind it on the left, saved houses on the right, its pipe below."""
    f.view(0, 24, 9.4, 830)
    f.sky([(-60, '#0c0808'), (0, '#ff9a4a'), (24, '#d9482a'), (70, '#4a1c26'), (130, '#120c18')])
    f.puffs(-34, 44, 40, 110, 70, 26, '#120c0e', .7, .16, drift=30, seed=3)
    f.art(row(True, 2, 5, 0), -62, 0, scale=.92, tone=(1.1, .8, .7))
    for k in range(6):
        f.fire(-56 + k * 9.6, 2, 26, 46 + 12 * (k % 3), 16, 13, 1, seed=k + 1)
    f.art(row(False, 1, 5, .85, 24, 34), 9, 0, scale=.92, tone=(1.05, .92, .80))
    with f.world() as p:
        p.lamp(-34, 10, 52, (1, .5, .16), .45)
        p.box(-70, -80, 70, .1, p.shade(-60, 0, 60, 0, [(0, '#8a3a1c'), (.45, '#5a2c20'), (1, '#33222a')]))
        for k in range(46):
            x, y = -62 + (k * 53) % 124, -1.2 - (k * 17 % 40) / 2.2
            p.line([(x, y), (x + 4 + k % 4, y)], '#ffb070' if x < 6 else '#c98a7a', .22, .30)
        cobble(p, -70, 70, .2)
    f.rain(70, -26, .22, '#ffb45a', 90, 0, -60, 40, .9, 4, -.2)
    f.bloom(.55, 175)
    f.view(0, 1.0, 232 + 10 * u, 1000)
    f.shake(1.2)
    with f.world() as p:
        p.box(-4, -6, 4, 0, p.shade(0, 0, 0, -2.8, [(0, '#5a4634'), (.5, '#33261d'), (1, '#0e0a09')]))
        for a, b, c in np.random.default_rng(3).random((60, 3)):
            p.disc(-2.6 + 5.2 * a, -.3 - 3.2 * b, .03 + .07 * c, ('#8a7258', '#241a15')[int(c * 2)], .7, squash=.7)
        for x in np.arange(-3, 3, .42):
            p.box(x + .02, -.18, x + .40, .02, ('#a39a90', '#8c837a')[int(x * 9) % 2], r=.06)
        for w, tone in ((.50, '#1c2024'), (.42, '#6d767e'), (.30, '#123a4e')):       # riser and main, cut open and full of water
            p.line([(0, .04), (0, -1.05)], tone, w, round_=False)
            p.line([(-3, -1.05), (3, -1.05)], tone, w, round_=False)
        for k in range(26):
            v = (f.t * .55 + k / 26) % 1
            x, y = (-2.8 + 2.8 * v / .72, -1.05) if v < .72 else (0, -1.05 + 1.1 * (v - .72) / .28)
            p.disc(x + .03 * math.sin(k * 5), y + .05 * math.sin(k * 3 + f.t * 4), .055, '#8fe0f5', .95)
        p.lamp(0, 1.4, 2.5, (1, .82, .35), .40 + .06 * math.sin(f.t * 3))
        p.disc(0, .02, .95, '#0c0806', .55, squash=.14)
        hydrant(p, 0, 0, 1.0, 'gold')
        for k in range(3):                                          # sparkle
            v = (f.t * .6 + k / 3) % 1
            x, y, s = ((-.3, 1.9), (.45, 1.35), (.08, 2.35))[k] + (.26 * math.sin(math.pi * v),)
            p.poly([(x - s, y), (x, y + s * .16), (x + s, y), (x, y - s * .16)], '#ffffff', .9)
            p.poly([(x, y - s), (x + s * .16, y), (x, y + s), (x - s * .16, y)], '#ffffff', .9)
    f.bloom(.35, 205)


def slope(x):
    """The hill at 20th and Church, made a little shorter."""
    return 44 * ss((x + 46) / 104)


def hill(f, tone=None):
    f.sky(tone or [(-60, '#0c0808'), (0, '#ff9a4a'), (50, '#c9502e'), (110, '#4a1c26'), (190, '#140c18')])
    f.puffs(-74, 40, 40, 150, 90, 34, '#140d0e', .75, .14, drift=60, seed=3)
    f.art(skyline(True), -118, -2, scale=.62)
    for k in range(7):
        f.fire(-112 + k * 11, 6, 20, 50, 18, 14, .9, seed=k + 1)
    with f.world() as p:
        xs = np.linspace(-140, 140, 120)
        p.poly([(x, slope(x)) for x in xs] + [(140, -200), (-140, -200)], p.shade(0, 44, 0, -60, [(0, '#6a5640'), (.4, '#3f3126'), (1, '#120d0b')]))
        r = np.random.default_rng(3)
        for a, b, c in r.random((150, 3)):
            x = -90 + 200 * a
            p.disc(x, slope(x) - 3 - 60 * b, .4 + 1.0 * c, ('#8a7258', '#2a201a')[int(c * 2)], .5, squash=.7)
        p.line([(x, slope(x) - .4) for x in xs], '#9a9288', 1.2)
        for side, tone_ in ((xs[xs < -22], '#12181c'), (xs[xs > -18], '#2f8fb0')):      # below the hill it broke, up here it held
            p.line([(x, slope(x) - 13) for x in side], '#59626b', 2.6, round_=False)
            p.line([(x, slope(x) - 13) for x in side], tone_, 1.6, round_=False)
        p.line([(66, slope(66) - 13), (66, slope(66))], '#1c2024', 1.8, round_=False)
        p.line([(66, slope(66) - 13), (66, slope(66))], '#2f8fb0', 1.0, round_=False)


def stream(f, x0, y0, x1, y1, high, w=1., n=46, seed=1):
    """A jet of water with a curved path."""
    r = np.random.default_rng(seed)
    path = lambda u: (mix(x0, x1, u), mix(y0, y1, u) + high * 4 * u * (1 - u))
    with f.world() as p:
        pts = [path(u) for u in np.linspace(0, 1, 24)]
        for k, (a, b) in enumerate(zip(pts[:-1], pts[1:])):
            p.line([a, b], '#cfeffa', w * (.35 + .05 * k), .55)
            p.line([a, b], '#ffffff', w * (.14 + .02 * k), .8)
        for a, b, c in r.random((n, 3)):
            u = (a + f.t * (1.0 + .4 * b)) % 1
            x, y = path(u)
            p.disc(x + (b - .5) * 3.2 * u * w, y + (c - .5) * 3.2 * u * w, w * (.14 + .2 * c), '#ffffff', .85)


def draw(f):
    i, n = f.i, f.q[f.i][1] - f.q[f.i][0]
    if i in (0, 14):
        hero(f, cl(f.t / 3) if i == 0 else 0)
        if i == 0:
            f.big(0, 'ONE HYDRANT', 290, 180, GOLD, delay=-.3)
            f.big(0, 'SAVED THEM ALL', 450, 140, WHITE, delay=-.3)
    elif i == 1:
        q = f.k(1, .42 * n, .3)
        f.view(0, 14, 17.5, 960)
        f.shake(20 * q * (.6 + .4 * math.sin(f.t * 5)))
        f.sky([(-60, '#0c0a0c'), (0, '#e9b48a'), (28, '#8f8aa8'), (90, '#2c3a62')])
        wob = 2.2 * q * math.sin(f.t * 17)
        for k in range(5):
            f.art(one(k), -37 + k * 15.4, 0, wob * (1 if k % 2 else -.8) + 1.2 * q * math.sin(f.t * 23 + k), pivot=(7, 0))
        with f.world() as p:
            earth(p, deep=-46)
            cobble(p, -60, 60)
            for m, (x0, sg_) in enumerate(((-15, 1), (9, -1), (24, 1))):     # cracks run down through the ground
                k = f.k(1, (.46 + .08 * m) * n, .5)
                pts = [(x0 + sg_ * 1.5 * math.sin(v * 9 + m) + sg_ * v * 5, -v * 26 * k) for v in np.linspace(0, 1, 14)]
                p.line(pts, '#0c0806', 1.1 * k)
            for x, kind in ((-21, 0), (5.6, 1), (17, 2)):
                folk(p, x, 0, 5.8, kind, step=.7 * math.sin(f.t * 11 + x) * q, arms=.9 * q, lean=7 * q * math.sin(f.t * 9 + x))
        f.rain(int(50 * q), 40, .5, '#8a4a38', 46, 0, -28, 32, 1, 3)
        f.puffs(0, 2, 30, 26, 70, 9, '#c9a98a', .4 * q, .4, seed=6)
        f.bloom(.3, 205)
        f.hud('APRIL 18, 1906', '5:12 AM', 'SAN FRANCISCO')
    elif i in (2, 3):
        x, y, z = f.track([(2, (-20, 66, 3.5)), (3, (-20, 74, 3.7))], .8)
        f.view(x, y, z, 900)
        k = f.k(3, .30 * n, .5) if i == 3 else 0
        c = lambda a, b: tuple(mix(int(a[m:m + 2], 16), int(b[m:m + 2], 16), k) / 255 for m in (1, 3, 5))
        f.sky([(-120, '#12303c'), (-1, '#2c5a68'), (0, c('#ffdcae', '#ff8a3a')), (70, c('#b9a9b4', '#a8361e')), (210, c('#5a7aa8', '#2a1016'))])
        f.puffs(-20, 20, 26, 60, 420, 30, '#d9b89a', .30 * (1 - k), .12, seed=4)
        if k > 0:
            f.puffs(-20, 60, 60, 240, 360, 56, '#150c0c', .85 * k, .16, drift=70, seed=5)
        f.art(skyline(False), 0, 0, tone=c('#e6e6e6', '#ffb48c') if k else None)
        if k > 0:
            for m in range(11):
                g = f.k(3, (.30 + .03 * (m * 5 % 11)) * n, .4)
                f.fire(-160 + m * 29, 4, 24, 110 * g, 44, 32 * g, g, seed=m + 1)
        with f.world() as p:
            q = [(x_, 1.6 * math.sin(x_ * .06 + f.t * 1.6)) for x_ in np.linspace(-340, 340, 120)]
            p.poly(q + [(340, -400), (-340, -400)], p.shade(0, 0, 0, -150, [(0, c('#3f7a88', '#7a3a26')), (1, '#0a1218')]))
            for m in range(34):
                x_ = -150 + (m * 61) % 290
                p.line([(x_, -5 - m * 2.6), (x_ + 13, -5 - m * 2.6)], c('#ffe6c4', '#ff9a4a'), .9, .4)
        f.bloom(.55, 178)
        if i == 2:
            f.big(2, 'STILL STANDING', 330, 160, WHITE, delay=.1)
        else:
            f.big(3, 'FIRE', 340, 300, RED, delay=.42 * n)
    elif i == 4:
        x, y, z = f.track([(4, (0, 10, 17)), ((4, .25 * n), (0, -7.5, 33))], 1.0)
        f.view(x, y, z, 900)
        f.sky([(-60, '#0c0808'), (0, '#ff9a4a'), (26, '#8a2c1c'), (80, '#1c1016')])
        f.art(row(False, 1, 6, .1), -42, 0, tone=(1, .72, .6))
        for m in range(4):
            f.fire(-28 + m * 18, 22, 14, 30, 14, 10, .9, seed=m + 1)
        snap = f.k(4, .50 * n, .16)
        f.shake(12 * snap * max(0, 1 - f.since(4, .5 * n) * 2))
        with f.world() as p:
            earth(p, deep=-40)
            cobble(p, -60, 60)
            for d, tone in ((0, '#1c2024'),):
                for sgn in (-1, 1):
                    dy, a = -1.6 * snap * (sgn > 0), -4 * snap * sgn
                    with p.at(sgn * .9 * snap, -9.5 + dy, a):
                        lo, hi = sorted((0, sgn * 40))
                        p.box(lo, -1.9, hi, 1.9, '#4a525a', edge='#1c2024', ew=.25)
                        p.box(lo, -1.45, hi, 1.45, '#123a4e' if snap < 1 else '#0e1a20')
                        p.box(lo, -1.45, hi, mix(1.45, -1.1, f.k(4, .55 * n, 1.2)), '#2f8fb0')
                        for q in range(1, 5):
                            p.box(sgn * q * 9 - .5, -2.3, sgn * q * 9 + .5, 2.3, '#6d767e', edge='#1c2024', ew=.18)
                        if snap > 0:
                            for m in range(6):
                                yy = -1.9 + m * .76
                                p.poly([(0, yy), (sgn * -.55 * (1 if m % 2 else .2), yy + .38), (0, yy + .76)], '#c9d0d6')
            p.poly([(-1.0 + .4 * math.sin(v * 7), -v) for v in np.linspace(1, 24, 14)] + [(1.6 + .5 * math.sin(v * 6), -v) for v in np.linspace(24, 1, 14)], '#0c0806', .8 * snap)
        if snap > 0:
            f.burst(0, -9.5, f.q[4][0] + .5 * n, 90, 18, '#9fe0f0', .35, 1.6, up=False, gravity=14)
            with f.world() as p:
                w = f.k(4, .55 * n, 1.2)
                p.disc(.5, -13.5, 7.5 * w, '#2f8fb0', .5, squash=.62)
                for m in range(24):
                    v = (f.t * .9 + m / 24) % 1
                    a = m * 2.4
                    p.disc(.4 + 6 * v * math.cos(a), -10.5 - 5 * v - 2 * v * abs(math.sin(a)), .22, '#bfeefa', (1 - v) * w)
        f.bloom(.35, 200)
        f.big(4, 'SNAPPED', 300, 200, RED, delay=.52 * n)
    elif i == 5:
        step = min(2, int(f.since(5) / (.27 * n)))
        f.view(step * 30 + 1.6, 3.0, 112, 960)
        f.sky([(-10, '#0c0808'), (0, '#ff9a4a'), (4.5, '#a8361e'), (12, '#241016')])
        f.fire(step * 30 - 4, .5, 24, 7, 6, 2.4, .8, seed=3 + step)
        f.fire(step * 30 + 6, .5, 24, 8, 5, 2.4, .8, seed=7 + step)
        with f.world() as p:
            for s in range(3):
                x = s * 30
                for k in range(-2, 4):
                    p.box(x + k * 3.6 - 1, 0, x + k * 3.6 + 1.9, 5.4 + (k * k + s) % 3, ('#1c1214', '#241618')[k % 2])
                p.box(x - 9, -9, x + 12, 0, p.shade(0, 0, 0, -4, [(0, '#5a4a42'), (1, '#120d0c')]))
                for k in range(20):
                    p.box(x - 6 + k * .82, -.36, x - 5.22 + k * .82, 0, ('#8a827a', '#77706a')[k % 2], r=.08)
                p.disc(x, .02, 1.0, '#0c0806', .5, squash=.14)
                hydrant(p, x, 0, 1.55, 'iron', f.t * 1.4 + s)
                turn = 24 * math.sin(f.t * 9)
                fireman(p, x + 3.0, 0, 6.1, arms=.52, face=-1, lean=4)
                with p.at(x, 3.62, turn):
                    p.line([(0, 0), (2.1, .15)], '#c9d0d6', .20)
        f.bloom(.4, 190)
        f.big(5, 'DRY', 330, 260, RED, delay=.12)
        f.hud('HYDRANT', str(step + 1), a=0)
    elif i in (6, 7):
        if i == 6:
            u = .10 + .90 * ss(f.since(6) / n) ** .8
            f.view(-.2, 3.1, 66, 870)
            city_map(f, u)
            f.bloom(.4, 185)
            f.hud('APRIL 1906', f'DAY {min(3, 1 + int(3 * cl(f.since(6) / n)))}', 'THE BURNT AREA', (1, .6, .3))
        else:
            u = f.since(7)
            f.view(-20 + 5 * u, 58, 4.3, 900)
            f.sky([(-120, '#0c0a0a'), (0, '#c98a62'), (60, '#8a6a62'), (220, '#3a3038')])
            f.puffs(-20, 20, 60, 240, 380, 50, '#2a2224', .6, .09, drift=60, seed=5)
            f.art(skyline(True), 0, 0)
            for m in range(7):
                f.fire(-140 + m * 42, 2, 10, 24, 18, 9, .7, seed=m + 1)
            with f.world() as p:
                p.box(-400, -400, 400, 0, p.shade(0, 0, 0, -130, [(0, '#2a201c'), (1, '#0a0808')]))
                r = np.random.default_rng(8)
                for a, b, c in r.random((420, 3)):
                    x, y = -190 + 380 * a, -2 - 74 * b
                    s = 2.4 + 3 * b
                    p.poly([(x - s, y), (x - s * .7, y + s * (.5 + c)), (x, y + s * .3), (x + s * .5, y + s * (1.2 * c)), (x + s, y)], ('#17110f', '#3a2c26', '#4a3a32')[int(c * 3)])
            f.bloom(.4, 185)
            m = int(28000 * ss(u / (.62 * n)) / 100) * 100
            f.hud('BUILDINGS GONE', f'{m:,}' + ('+' if m >= 28000 else ''), colour=(1, .5, .35))
    elif i in (8, 9, 10):
        if i == 8:
            x, y, z = f.track([(8, (8, 36, 7.0)), ((8, .50 * n), (66, 47.5, 58))], .9)
        elif i == 9:
            x, y, z = f.track([(9, (12, 30, 7.4)), ((9, .30 * n), (-43, 7.5, 25))], .9)
        else:
            ex = mix(-44, -18, ss(f.since(10, .16 * n) / (1.0 * n)))
            x, y, z = ex + 13, slope(ex + 13) + 6.5, 20
        f.view(x, y, z, 900)
        hill(f)
        f.art(row(False, 1, 4, .85, 22, 30), 76, slope(80) - .2, scale=.9, tone=(1, .86, .76))
        if i == 10:                                                   # the whole street on the ropes
            grade = math.degrees(math.atan2(slope(ex + 6) - slope(ex - 6), 12))
            with f.world() as p:
                pull = .5 + .5 * math.sin(f.t * 5)
                hook = (ex + 9.5, slope(ex + 9.5) + 3.2)
                for s in (0, 1):
                    rope = [hook] + [(ex + 14 + 4.2 * k, slope(ex + 14 + 4.2 * k) + 3.5 + .5 * s) for k in range(9)]
                    p.line(rope, '#e9d2a0', .36)
                for k in range(16):
                    px = ex + 14 + 2.1 * k
                    folk(p, px, slope(px), 5.9 - .3 * (k % 3 == 1), k, step=.55 * math.sin(f.t * 5 + k * .9), arms=.42, lean=-17 - 5 * pull, face=1)
                engine_(p, ex, slope(ex), grade, -ex)
                for k in range(3):
                    px = ex - 9.5 - 2.6 * k
                    folk(p, px, slope(px), 5.9, k, step=.5 * math.sin(f.t * 5 + k), arms=.5, lean=-19, face=1)
            f.puffs(ex - 5.6, slope(ex) + 11, 10, 14, 3, 2.2, '#d9d2ca', .4, .5, seed=5)
        else:
            with f.world() as p:
                engine_(p, -50, slope(-50))
                tired = 1 if i == 9 else .9
                for k, tone in enumerate(('#6a4430', '#4a3024', '#7a5238')):
                    horse(p, -35.5 + k * 1.9, slope(-35) - .2 * k + .1, 2, tired, tone, f.t + k)
                fireman(p, -57.4, slope(-57), 6.0, arms=.1)
                fireman(p, -26.5, slope(-26), 6.0, arms=.8 if i == 9 else .1, face=1)
                hydrant(p, 66, slope(66), 1.0 if z < 14 or i == 9 else 1.0, 'iron')
                if i == 8:
                    folk(p, 70.2, slope(70), 5.8, 2, arms=.95, face=-1)
            if i == 8 and f.k(8, .62 * n, .3) > 0:
                k = f.k(8, .62 * n, .3)
                stream(f, 65.2, slope(66) + 1.2, 60.2, slope(60) + .1, .7 * k, .34 * k, 40)
                f.burst(65.3, slope(66) + 1.3, f.q[8][0] + .62 * n, 50, 9, '#dff6fd', .12, .50)
        if i == 8 and z < 14:
            with f.world() as p:
                p.disc(66, slope(66) + 1.4, 6 + .5 * math.sin(f.t * 7), None, edge='#ffcc38', ew=1.0)
        f.bloom(.45, 180)
        if i == 8:
            f.big(8, 'IT WORKS', 300, 210, GOLD, delay=.62 * n)
        elif i == 9:
            f.big(9, 'TOO TIRED', 300, 190, RED, delay=.62 * n)
            if z < 12:
                f.arrow((-20, slope(-20) + 16), (56, slope(56) + 11), GOLD, 16, f.k(9, .02, .3))
        else:
            f.big(10, 'PULL!', 310, 250, GOLD, delay=.62 * n)
    elif i == 11:
        f.view(4, 17, 19.5, 960)
        f.sky([(-60, '#0c0808'), (0, '#ff9a4a'), (30, '#a8361e'), (90, '#1c1016')])
        f.puffs(-18, 34, 40, 60, 40, 15, '#150d0d', .75, .2, drift=20, seed=3)
        f.art(row(False, 3, 3, .0), -40, 0, tone=(.62, .40, .34))
        late = cl(f.since(11) / n)
        for k in range(8):
            f.fire(-36 + k * 4.8, 3 + 12 * (k % 3), 20, 30 - 10 * late, 11, 7.5 - 2 * late, .95 - .3 * late, seed=k + 1)
        with f.world() as p:
            earth(p, deep=-46)
            cobble(p, -60, 60)
            engine_(p, 25.5, 0, 0, 0)
            hose = [(24, 4.4), (20, 1.0), (15, .35), (11.6, 1.6), (10.0, 4.1)]
            p.line(hose, '#3a2a1c', .62)
            p.line([(26, 4.2), (31, .4), (40, .4)], '#3a2a1c', .62)
            p.line([(10.0, 4.1), (7.2, 5.6)], '#e0b04a', .42)
            fireman(p, 11.4, 0, 6.2, arms=.58, face=-1, lean=5)
            fireman(p, 14.4, 0, 6.2, arms=.48, face=-1, lean=6)
            folk(p, 18.2, 0, 5.8, 3, arms=.46, face=-1)
            for k in range(3):                                        # neighbors with wet sacks and buckets
                x = 1.5 - 2.9 * k
                folk(p, x, 0, 5.7, k + 1, arms=.5 + .45 * math.sin(f.t * 6 + k), step=.5 * math.sin(f.t * 5 + k), face=-1)
            p.disc(21.8, 12.8, .1, '#ffffff', 0)
        stream(f, 7.2, 5.6, -22, 18, 8, 1.7, 90)
        f.puffs(-21, 18, 26, 20, 18, 6, '#e9eef0', .5, .5, seed=8)
        f.puffs(21.8, 11.4, 14, 22, 3, 2.6, '#4a4440', .6, .6, seed=9)
        f.bloom(.5, 180)
        f.hud('FIGHTING FOR', f'{1 + int(6.4 * late)} ' + ('HOURS' if late > .15 else 'HOUR'), colour=SKY)
    elif i == 12:
        x, y, z = f.track([(12, (-26, 21, 13.2)), ((12, .42 * n), (2.4, 14.2, 21))], 1.1)
        f.view(x, y, z, 900)
        f.sky([(-60, '#0c0a0a'), (0, '#ffc48a'), (30, '#c98f8a'), (90, '#5a5a82')])
        f.puffs(-46, 14, 40, 70, 70, 13, '#2a2224', .5, .1, seed=5)
        f.art(row(True, 2, 5, 0), -81, 0)
        f.art(row(False, 1, 5, .6, 22, 32), 11, 0)
        with f.world() as p:
            earth(p, deep=-46)
            cobble(p, -110, 110)
            p.box(-12, -.05, 11, .25, '#4a423c')
            for m in range(16):
                p.disc(-76 + m * 4.4, .5, .9 + m % 3 * .5, '#2a1e1a', squash=.6)
            k = f.k(12, .5 * n, .4)
            p.box(1.2, 0, 1.7, 12, '#3a4048')                            # the street sign
            p.box(-4.4, 12 - .2, 7.3, 15.4, '#1c4a6a', k, edge='#f4f6f7', ew=.3, r=.3)
            fireman(p, -3.6, 0, 6.2, arms=.95)
            fireman(p, -7.0, 0, 6.2, arms=.1, face=1)
            for q in range(4):
                folk(p, 5.4 + q * 2.7, 0, 5.8, q, arms=.95 if q % 2 else .7 + .2 * math.sin(f.t * 8 + q))
            hydrant(p, 9.6, 0, 1.0, 'iron')
        for m in range(5):
            f.fire(-72 + m * 13, 1, 9, 12, 9, 4.4, .7 * (1 - f.k(12, .3 * n, .9)), seed=m + 1)
        f.label('20TH ST', 1.45, 12.7, 64, WHITE, k)
        f.bloom(.35, 200)
        f.big(12, 'IT STOPS HERE', 300, 170, GREEN, delay=.52 * n)
    else:
        u = cl((f.since(13) / n - .30) / .60)
        f.view(.2, 1.35, 236, 900)
        f.sky([(-3, '#0c0a12'), (0, '#3a3a5c'), (1.6, '#26305a'), (5, '#0c1230')], .7)
        with f.world() as p:
            for k in range(8):                                         # today's street, still asleep
                x = -3.4 + k * .92
                h = 1.5 + (k * 7 % 5) * .22
                p.box(x, 0, x + .88, h, ('#2a2c4a', '#33304a', '#262a46')[k % 3])
                p.poly([(x - .04, h), (x + .44, h + .34), (x + .92, h)], '#1c1c34')
                for q in range(2):
                    p.box(x + .18 + q * .32, h * .5, x + .36 + q * .32, h * .5 + .34, '#ffd98a' if (k + q) % 4 == 0 else '#161a30')
            p.lamp(-1.9, 3.1, 2.4, (1, .86, .55), .8)
            p.line([(-2.05, 0), (-2.05, 3.2)], '#14141f', .09)
            p.disc(-1.95, 3.2, .13, '#fff2cc')
            p.box(-4, -5, 4, 0, p.shade(0, 0, 0, -2, [(0, '#5a5662'), (1, '#14121a')]))
            for x in np.arange(-3, 3, .9):
                p.line([(x, 0), (x * 1.5, -2)], '#3a3844', .03)
            p.disc(0, .02, 1.0, '#0a0810', .55, squash=.13)
            hydrant(p, -.25, 0, 1.08, 'dull')
            with p.clip([(-3, 2.9), (3, 2.9), (3, mix(2.7, -.1, u)), (-3, mix(2.7, -.1, u) + .12 * math.sin(f.t * 6))]):
                hydrant(p, -.25, 0, 1.08, 'gold')
            hx = -.25 + .62 * math.sin(f.t * 5.2)
            hy = mix(2.5, .2, u)
            for w, tone in ((.40, '#1c2438'), (.33, '#33486a')):         # a sleeve, a hand, a brush
                p.line([(2.7, hy - .5), (1.55 + hx * .5, hy + .02)], tone, w)
            p.disc(1.45 + hx * .5, hy + .04, .17, '#d9a77e')
            p.line([(1.5 + hx * .5, hy + .02), (.72 + hx * .6, hy + .10)], '#8a5a34', .10)
            p.poly([(.76 + hx * .6, hy + .22), (.76 + hx * .6, hy - .02), (.38 + hx * .6, hy - .06), (.38 + hx * .6, hy + .24)], '#ffcf3a', edge='#8a5a0c', ew=.03)
            p.box(1.15, 0, 1.85, .72, '#c9d0d6', edge='#3a3f45', ew=.04, r=.04)
            p.disc(1.5, .72, .35, '#ffcf3a', squash=.22)
        f.bloom(.4, 195)
        f.hud('EVERY APRIL 18', '5:12 AM', 'THE MINUTE IT BEGAN')


@functools.lru_cache(None)
def one(k):
    """Single houses, so that each can rock by itself."""
    return Art(-2, 0, 16, 46, 18, lambda p: house(p, 0, 13.8, (24, 30, 22, 28, 25)[k], PAINT[(k * 3 + 1) % 8], k + 4, .25), grain=.08)


def cover(f):
    f.t = 1.1
    hero(f, .8)
    f.s.text('ONE HYDRANT', 540, 362, 200, WHITE, outline=.07, fit=980)
    f.s.text('SAVED THEM ALL', 540, 1720, 210, GOLD, outline=.07, fit=1000)


def sound(m):
    n = lambda k: m.q[k][1] - m.q[k][0]
    m.score('fire', 0, m.at(1), .8)
    m.score('night', m.at(1), m.at(3), .2)
    m.score('fire', m.at(3), m.at(8), 1)
    m.score('earth', m.at(8), m.at(12), 1)
    m.score('earth', m.at(12), m.seconds, .5)
    m.fx(m.flames(m.at(1)), 0, .45)
    m.fx(m.ping(83, 1.4), .15, .5)
    m.fx(m.rush(1.8, 500, 5000), .3, .22)
    m.fx(m.rumble(n(1) * .66, 80), m.at(1) + .38 * n(1), 1.6)
    m.fx(m.groan(1.8, 60, 48), m.at(1) + .45 * n(1), 1.1)
    for k in range(9):
        m.fx(m.knock(130 + 24 * (k % 4)), m.at(1) + .46 * n(1) + .17 * k, .5, k / 4 - 1)
    m.fx(m.whoosh(1.2, 200, 1800, False), m.at(2), .35)
    m.fx(m.explosion(3), m.at(3) + .36 * n(3), 1.0)
    m.fx(m.flames(m.at(4) - m.at(3) + .4), m.at(3) + .3, .7)
    m.fx(m.whoosh(1.0, 160, 2400, False), m.at(4) + .2 * n(4), .5)
    m.fx(m.crack(), m.at(4) + .50 * n(4), 1.0)
    m.fx(m.clank(140), m.at(4) + .50 * n(4), .8)
    m.fx(m.rush(.45 * n(4), 400, 4000), m.at(4) + .55 * n(4), .5)
    for k in range(3):
        m.fx(m.clank(300 - 30 * k), m.at(5) + .27 * n(5) * k + .1, .4, k / 2 - .5)
        m.fx(m.knock(90), m.at(5) + .27 * n(5) * k + .35, .7, k / 2 - .5)
    m.fx(m.flames(m.at(8) - m.at(6)), m.at(6), .6)
    for k in range(3):
        m.fx(m.bell(1.8, 392), m.at(6) + k * n(6) / 3, .4)
    for k in range(16):
        m.fx(m.tick(700 + 40 * k), m.at(7) + .62 * n(7) * k / 16, .4, k / 8 - 1)
    m.fx(m.boom(2), m.at(7) + .62 * n(7), .9)
    m.fx(m.whoosh(1.0, 300, 4500), m.at(8) + .5 * n(8), .5)
    m.fx(m.rush(1.4, 600, 6500), m.at(8) + .62 * n(8), .5)
    m.fx(m.ping(81, 1.6), m.at(8) + .64 * n(8), .5)
    m.fx(m.whoosh(.9, 200, 2000, False), m.at(9) + .3 * n(9), .4)
    m.fx(m.groan(1.2, 130, 88), m.at(9) + .62 * n(9), .7)
    for k in range(5):
        m.fx(m.knock(100), m.at(10) + .25 + .42 * k, .8, k / 4 - .5)
        m.fx(m.groan(.5, 120, 150), m.at(10) + .25 + .42 * k, .35)
    m.fx(m.crowd(1.6), m.at(10) + .5 * n(10), .5)
    m.fx(m.rush(m.at(12) - m.at(11), 700, 7000), m.at(11), .5)
    m.fx(m.flames(m.at(12) - m.at(11)), m.at(11), .4)
    m.fx(m.whoosh(1.1, 400, 4000), m.at(12) + .4 * n(12), .35)
    m.fx(m.bell(2.8, 523), m.at(12) + .52 * n(12), .5)
    m.fx(m.crowd(1.6), m.at(12) + .55 * n(12), .35)
    for k in range(6):
        m.fx(m.rush(.3, 1800, 7000), m.at(13) + (.30 + .11 * k) * n(13), .20, .4 * (-1) ** k)
    m.fx(m.ping(86, 2), m.at(13) + .9 * n(13), .45)
