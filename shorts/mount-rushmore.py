"""Mount Rushmore's hidden room. Units are feet.

Front view: y = 0 is about the height of Lincoln's chin. Side view: Lincoln looks left, the canyon and the room are behind him.
The heads are simple carved blocks on purpose, not portraits.
"""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, cl, col, eo, mix, ss

ID = 'mount-rushmore'
TOPIC = "Mount Rushmore's hidden room"
TITLE = "There's a Hidden Room Behind Lincoln's Head"
ABOUT = ('Behind the faces of Mount Rushmore, in a narrow canyon, there is an unfinished chamber in the rock: the Hall of Records. '
         'This cutaway shows what the sculptor Gutzon Borglum planned, how far his crew got, and what was sealed inside in 1998. '
         'The heads and the canyon are simplified, and the planned hall is drawn from its written description.')
TAGS = ['Mount Rushmore', 'Hall of Records', 'Abraham Lincoln', 'American History', 'Hidden Places']
SOURCES = [
    ('70-foot tunnel, July 1938 to July 1939, plan of 80 by 100 feet, 800-foot stairway, 38-foot eagle, vault and 16 panels of 1998, not open to visitors',
     'https://www.nps.gov/moru/learn/historyculture/hall-of-records.htm'),
    ('Doorway 18 feet tall behind the heads, empty chamber, glass doors, Borglum died in March 1941, 1,200-pound capstone', 'https://www.history.com/articles/mount-rushmores-secret-chamber'),
    ('Head of Washington 60 feet, nose 21 feet', 'https://www.nps.gov/moru/learn/kidsyouth/how-big-are-the-heads.htm'),
    ('Tunnel blasted from 1938, work stopped in 1939, panels in a teak box inside a titanium box', 'https://www.snopes.com/news/2023/11/10/mount-rushmore-secret-rooms/'),
    ('Carved 1927 to 1941, mostly with dynamite', 'https://www.nps.gov/moru/learn/historyculture/carving-history.htm'),
]
LINES = [
    ("There's a *hidden room*|behind *Lincoln's* head.", None, .30),
    ('This is Mount Rushmore.|Each head is about *sixty feet* tall.', None, .28),
    ('But go around the *back...*|and there is a narrow canyon.', None, .28),
    ('And in the rock: a *doorway.*|*Eighteen feet* high.', None, .28),
    ('The sculptor planned a *great hall*|in there...', None, .16),
    ('for the *Constitution* and the|*Declaration of Independence.*', None, .28),
    ('A bronze *eagle* over the door.|*38 feet* from wing to wing.', 'A bronze eagle over the door. Thirty-eight feet from wing to wing.', .28),
    ('And a *stairway* up the mountain,|*800 feet* long.', 'And a stairway up the mountain, eight hundred feet long.', .28),
    ('In *1938* they start blasting.|They get *seventy feet* in...', 'In nineteen thirty-eight they start blasting. They get seventy feet in...', .20),
    ('and *Congress* tells them to stop.', None, .30),
    ('The sculptor *dies* in 1941.|The room stays *empty.*', 'The sculptor dies in nineteen forty-one. The room stays empty.', .30),
    ('Until *1998.* A *titanium* vault|goes into the floor.', 'Until nineteen ninety-eight. A titanium vault goes into the floor.', .28),
    ('Inside: *sixteen panels*|with the story of the mountain.', None, .28),
    ('And no visitor|is *allowed* to see it.', None, .30),
    ('So look closely...', None, .08),
]
BLUE = [(-120, '#7fa6bf'), (-40, '#cfe4ee'), (60, '#6fb0dc'), (200, '#2f77b8'), (420, '#1d528c')]
LATE = [(-120, '#3a2c33'), (-30, '#f0b27a'), (40, '#a9728a'), (160, '#3d4a80'), (380, '#141c3c')]
LIT, STONE, SHADE, DARK = '#e6dccb', '#bfb4a2', '#8d8374', '#4d463e'
DOOR, FLOOR, IN = 64, 4, 134                                          # side view: the canyon wall, its floor, the end of the tunnel


def rough(pts, seed, k=1.):
    """A broken edge along the points."""
    r, out = np.random.default_rng(seed), []
    for a, b in zip(pts, pts[1:]):
        n = max(1, int(math.dist(a, b) / 7))
        for j in range(n):
            q = j / n
            out.append((mix(a[0], b[0], q) + (k * (r.random() - .5) * 2 if j else 0), mix(a[1], b[1], q) + (k * (r.random() - .5) * 2 if j else 0)))
    return out + [pts[-1]]


def head(p, kind):
    """One carved head, chin at y = 0, about 60 feet high, lit from the left. Planes, no portrait."""
    W_, J, R_, L = (kind == k for k in 'WJRL')
    hair = [(-20, 14), (-24, 26), (-23, 44), (-16, 56), (-4, 61), (8, 60), (18, 53), (23, 41), (23, 25), (19, 13)]
    if W_ or J:                                                        # hair over the ears
        hair = [(-19, 8), (-26, 14), (-27, 28), (-24, 46), (-15, 57), (-2, 61), (10, 59), (20, 51), (26, 38), (27, 22), (24, 11), (18, 7)]
    p.poly(hair, p.shade(-26, 60, 26, 0, [(0, '#d3c8b6'), (.5, '#a59a89'), (1, '#6a6157')]))
    for n in range(9):                                                 # strands
        x = -21 + n * 5.2
        p.line([(x * .55, 58 - abs(x) * .30), (x * .95, 46), (x * 1.08, 30)], '#6f665a', .6, .55)
    face = [(-15, 12), (-17, 26), (-16, 40), (-12, 49), (0, 52), (12, 49), (16, 40), (17, 26), (15, 12), (8, 2), (0, 0), (-8, 2)]
    if L:
        face = [(-14, 14), (-16, 26), (-16, 41), (-11, 50), (0, 52), (11, 50), (16, 41), (16, 26), (14, 14), (8, 3), (0, 0), (-8, 3)]
    p.poly(face, p.shade(-17, 40, 17, 10, [(0, LIT), (.52, STONE), (1, SHADE)]))
    p.poly([(4, 51), (12, 49), (16, 40), (17, 26), (15, 12), (8, 2), (4, 1), (9, 14), (10, 28), (6, 40)], SHADE, .75)                # far cheek
    p.poly([(-12, 49), (0, 51.5), (2, 43), (-13, 42)], '#f2ead9', .75)                                                             # forehead
    for s in (-1, 1):                                                  # sockets and eyes
        m = s * 8
        p.poly([(m - 5.6, 39.5), (m + 5.4, 39.5), (m + 4.6, 32.4), (m - 4.8, 32.4)], DARK, .92)
        p.poly([(m - 4, 36.8), (m, 38.0), (m + 4, 36.6), (m + 3.2, 34), (m - 3.2, 34)], '#a89d8c' if s < 0 else '#83796c')
        p.disc(m - .6, 35.8, .95, '#2e2924')
        p.line([(m - 4.6, 37.6), (m, 38.8), (m + 4.4, 37.4)], '#d8cdbb' if s < 0 else '#9d9282', .7)
        p.poly([(m - 6.6, 39.2), (m - 3, 42.6 + (1 if L else 0)), (m + 6, 41), (m + 6, 39.2)], LIT if s < 0 else STONE)               # brow
    p.poly([(-2.6, 40), (.8, 40), (1.0, 21.4), (-5.6, 21.8)], '#f2ead9')                                                           # nose
    p.poly([(.8, 40), (3.4, 38), (6.2, 22.4), (1.0, 21.4)], '#7a7063')
    p.poly([(-5.6, 21.8), (6.2, 22.4), (3.6, 20.2), (-3.4, 20)], DARK)
    if R_:                                                             # moustache and spectacles
        p.poly([(-10.5, 14.4), (-7, 19.6), (0, 20.4), (7, 19.8), (11, 14.2), (5.4, 15.4), (0, 14.6), (-5.2, 15.4)], '#d8cdbb', edge='#6f665a', ew=.5)
        for s in (-1, 1):
            p.disc(s * 8, 35.8, 6.4, None, edge='#efe6d5' if s < 0 else '#c9bfae', ew=.9)
        p.line([(-1.8, 36.6), (1.8, 36.6)], '#efe6d5', .9)
        p.poly([(-6, 12.8), (6, 12.8), (4, 10.6), (-4, 10.6)], '#6a6157')
    else:
        p.poly([(-7, 15.6), (0, 16.6), (7, 15.4), (5, 14.2), (0, 14.8), (-5, 14.4)], DARK)
        p.poly([(-5, 13.8), (5, 13.6), (3, 11), (-3.4, 11.2)], LIT, .8)
    if L:                                                              # beard along the jaw, hollow cheeks
        p.poly([(-17, 26), (-14.6, 24), (-11.6, 14), (-7, 9.4), (0, 8.4), (7, 9.2), (11.6, 14), (14.6, 24), (17, 26), (17, 10), (11, -3), (4, -7), (-4, -7), (-11, -3), (-17, 10)],
               p.shade(-17, 20, 17, -5, [(0, '#b5aa99'), (.5, '#857b6d'), (1, '#595147')]))
        for x in np.arange(-14, 15, 2.8):
            p.line([(x, 8 - abs(x) * .25 + (abs(x) > 9) * 8), (x * .86, -3 + abs(x) * .30)], '#5a5248', .6, .7)
        p.poly([(-13, 27), (-7, 23), (-9, 15), (-12.6, 17)], '#7d7366', .55)
    p.poly([(-7, 7.6), (0, 9), (6, 7.4), (4, 1.6), (-4, 1.6)], LIT, .0 if L else .55)


HEADS = (('W', -66, 24, 1.0), ('J', -20, 20, .97), ('R', 24, 6, .95), ('L', 67, 0, 1.0))


@functools.lru_cache(None)
def front():
    def paint(p):
        r = np.random.default_rng(5)
        ridge = rough([(-170, -20), (-150, 22), (-122, 52), (-100, 82), (-70, 92), (-38, 88), (-10, 84), (18, 74), (44, 72), (70, 70), (98, 60), (124, 34), (150, 10), (170, -30)], 3, 3)
        p.poly(ridge + [(170, -170), (-170, -170)], p.shade(-60, 90, 60, -120, [(0, '#c9bda9'), (.45, '#a0947f'), (1, '#6d6353')]))
        for n in range(210):                                           # slabs and cracks
            x, y = -165 + 330 * r.random(), -100 + 180 * r.random()
            top = float(np.interp(x, [q[0] for q in ridge], [q[1] for q in ridge]))
            if y > top - 6:
                continue
            q = 4 + 13 * r.random()
            tone = ['#d9cfbd', '#8a7f6e', '#b3a894', '#6f6555'][int(r.random() * 4)]
            p.poly([(x, y), (x + q * .5, y + q * .3), (x + q * .7, y - q * .8), (x + q * .1, y - q * 1.3)], tone, .22)
            if n % 3 == 0:
                p.line([(x, y), (x + 3 * r.random(), y - q * .9), (x - 3 * r.random(), y - q * 2)], '#4d463e', .45, .55)
        p.poly([(-92, 26), (-40, 28), (-32, -8), (-58, -46), (-100, -34)], '#b9ae9b', .9)      # shoulders under the first head
        for k in range(8):
            p.line([(-88 + k * 6, 18 - k), (-94 + k * 7, -32 - k)], '#7d7364', .8, .55)
        p.poly([(-70, 24), (-60, 24), (-52, -22), (-64, -28)], '#d6ccba', .7)
        for kind, x, y, s in HEADS:
            p.disc(x + 3, y + 30, 31, '#3a342d', .30, squash=1.1)
        for kind, x, y, s in (HEADS[2], HEADS[1], HEADS[3], HEADS[0]):
            with p.at(x, y, (3, 5, -2, 0)['WJRL'.index(kind)], s):
                head(p, kind)
        heap = rough([(-170, -58), (-110, -44), (-60, -52), (0, -34), (50, -30), (100, -38), (170, -62)], 8, 4)
        p.poly(heap + [(170, -170), (-170, -170)], '#9c917f')                                    # the rubble below
        for n in range(620):
            x = -168 + 336 * r.random()
            top = float(np.interp(x, [q[0] for q in heap], [q[1] for q in heap]))
            y, q = top - 90 * r.random() ** 1.3, 1.5 + 4.5 * r.random()
            p.poly([(x - q, y - q * .5), (x - q * .4, y + q * .6), (x + q * .7, y + q * .5), (x + q, y - q * .4)], ['#cdc3b1', '#a89d8a', '#7a6f60', '#b9ae9b'][n % 4])
    return Art(-170, -170, 170, 100, 7.5, paint, grain=.055)


def pines(f, y=-96, seed=2, tone='#20402e', size=1., n=34):
    r = np.random.default_rng(seed)
    with f.world() as p:
        for k in range(n):
            x, h = -190 + 380 * k / n + 6 * r.random(), (24 + 16 * r.random()) * size
            b = y + 7 * math.sin(k * 1.7)
            t = tuple(v * (.8 + .5 * r.random()) for v in col(tone)[:3])
            p.box(x - .9, b - 4, x + .9, b + h * .2, '#3a2a1e')
            for j in range(4):
                w = h * (.30 - .055 * j)
                p.poly([(x - w, b + h * (.10 + .21 * j)), (x + w, b + h * (.10 + .21 * j)), (x, b + h * (.42 + .195 * j))], t)
        p.box(-400, y - 200, 400, y - 2, '#1b3324')


def face_view(f, stops=BLUE, tone=None):
    f.sky(stops)
    f.puffs(-40, 120, 14, 10, 360, 34, '#ffffff', .40, .035, drift=60, seed=4)
    f.art(front(), 0, 0, tone=tone)
    pines(f)
    pines(f, -126, 5, '#1a3626', 1.25, 26)
    pines(f, -164, 9, '#142b1e', 1.5, 22)


def xray(f, x, y, s=1., a=1.):
    """The room, glowing through the rock."""
    if a <= 0:
        return
    with f.world() as p:
        p.lamp(x, y + 10 * s, 34 * s, (1, .72, .30), .65 * a)
        pts = rough([(x - 11 * s, y), (x - 11 * s, y + 19 * s), (x + 11 * s, y + 19 * s), (x + 11 * s, y), (x - 11 * s, y)], 3, .5 * s)
        p.poly(pts, '#2a1a0c', .88 * a, edge='#ffd27a', ew=1.0 * s)
        p.poly([(x - 7 * s, y), (x - 7 * s, y + 15 * s), (x + 7 * s, y + 15 * s), (x + 7 * s, y)], '#ffb648', .85 * a)
        p.poly([(x - 4 * s, y + 3 * s), (x - 4 * s, y + 12 * s), (x + 4 * s, y + 12 * s), (x + 4 * s, y + 3 * s)], '#ffe9b0', .95 * a)
        p.person(x, y, 6.4 * s, '#1c120a', arms=.6)


# --- side view -----------------------------------------------------------------------
PROFILE = [(-8, 62), (-18, 59), (-25, 51), (-26.5, 44), (-23, 40.5), (-24, 37), (-31.5, 27.5), (-29.5, 25), (-25.5, 24.6), (-27.6, 21), (-25, 19), (-27, 16.4), (-24.6, 13.6), (-28.6, 8),
           (-28, -1), (-21, -8), (-15, -9)]


@functools.lru_cache(None)
def section():
    """Slice through Lincoln, the canyon and the mountain behind it."""
    def paint(p):
        left = PROFILE[::-1]
        rock = [(-60, -170), (-52, -92), (-38, -60), (-24, -30), (-15, -9)] + left[1:] + [(4, 65), (15, 61), (22, 64), (34, 60), (40, 48), (43, 26), (44, FLOOR), (DOOR, FLOOR), (DOOR, 42), (66, 60),
                                                                                              (76, 76), (96, 86), (124, 84), (160, 66), (210, 40), (260, 10), (260, -170)]
        rock = rough(rock, 6, .9)
        p.poly(rock, p.shade(0, 86, 0, -170, [(0, '#a5917a'), (.4, '#8a745f'), (.7, '#6a5647'), (1, '#3b3029')]), edge='#f1e6d2', ew=1.1)
        r = np.random.default_rng(8)
        with p.clip(rock):
            for n in range(1500):                                      # granite grain
                x, y, q = -60 + 320 * r.random(), -170 + 260 * r.random(), .25 + .75 * r.random()
                p.disc(x, y, q, ['#cdb99f', '#54453a', '#d9a58f', '#e9dcc6'][n % 4], .38)
            for n in range(46):
                x, y = -50 + 300 * r.random(), -160 + 240 * r.random()
                pts = [(x, y)]
                for _ in range(5):
                    pts.append((pts[-1][0] + 4 + 9 * r.random(), pts[-1][1] - 9 * r.random()))
                p.line(pts, '#3f342c', .5, .55)
        carved = PROFILE + [(-12, -4), (-4, 4), (2, 14), (9, 26), (13, 42), (10, 56), (2, 64)]
        p.poly(carved, p.shade(-30, 40, 12, 20, [(0, LIT), (.5, STONE), (1, '#8d8374')]))          # the carved head, not cut
        p.poly([(-8, 62), (-18, 59), (-24, 52), (-16, 52), (-9, 46), (-8, 36), (-3, 28), (2, 14), (9, 26), (13, 42), (10, 56), (2, 64)], '#8a7f70')     # hair
        for k in range(7):
            p.line([(-17 + k * 3.4, 57 + .5 * k), (-7 + k * 2.4, 47 - k), (-3 + k * 1.7, 34 - k)], '#5a5248', .6, .7)
        p.poly([(-24.6, 13.6), (-28.6, 8), (-28, -1), (-21, -8), (-12, -4), (-4, 4), (1, 14), (-4, 27), (-9, 22), (-13, 14)], '#7a7063')              # beard
        for k in range(6):
            p.line([(-24 + k * 4, 11 + k * 1.6), (-23 + k * 4, -3 + k * 1.4)], '#564e44', .6, .7)
        p.poly([(-24.4, 41), (-17, 41.4), (-16, 36.4), (-23.6, 36)], DARK)
        p.poly([(-23, 39.6), (-18.6, 39.4), (-19.4, 36.8), (-22.8, 36.8)], '#cfc4b2')
        p.disc(-21.6, 38.2, .9, '#2e2924')
        p.poly([(-27, 44), (-16, 45.4), (-15, 42.2), (-23.6, 41)], LIT)
        p.disc(-1.6, 34, 3.6, STONE, edge='#6f665a', ew=.7, squash=1.5)
        p.poly([(-31.5, 27.5), (-22, 30), (-23, 25), (-25.5, 24.6), (-29.5, 25)], '#a59a89', .8)
        p.line([(-27, 18.9), (-20, 19.6)], DARK, .8)
        p.poly([(44, FLOOR), (DOOR, FLOOR), (DOOR, FLOOR - 2.4), (44, FLOOR - 2.4)], '#4d463e')
        for k in range(26):
            x = 44.6 + 19 * r.random()
            p.disc(x, FLOOR + .5, .5 + .8 * r.random(), '#a89d8a')
    return Art(-60, -170, 260, 92, 8, paint, grain=.07)


@functools.lru_cache(None)
def hills():
    def paint(p):
        for base, tone, n in ((16, '#6d8f9c', 1.3), (-14, '#4f7a6c', 2.2), (-48, '#33604a', 3.1)):
            pts = [(x, base + 18 * math.sin(x * .013 * n + n) + 7 * math.sin(x * .041 * n)) for x in range(-420, 421, 8)]
            p.poly(pts + [(420, -300), (-420, -300)], tone)
    return Art(-420, -300, 420, 60, 2, paint)


def side(f, tunnel=70., stops=BLUE, light=1., tone=None):
    f.sky(stops)
    f.puffs(-60, 110, 12, 10, 420, 34, '#ffffff', .35, .035, drift=60, seed=4)
    f.art(hills(), 0, 0, tone=tone)
    f.art(section(), 0, 0, tone=tone)
    if tunnel > 0:
        with f.world() as p:
            a, b = DOOR - .6, DOOR + tunnel
            top = rough([(a, FLOOR + 18), (a + 8, FLOOR + 18), (a + 13, FLOOR + 24), (b - 2, FLOOR + 25), (b, FLOOR + 14), (b + .5, FLOOR)], 4, 1.0) if tunnel > 14 else \
                rough([(a, FLOOR + 18), (b, FLOOR + 17), (b, FLOOR)], 4, .8)
            p.poly([(a, FLOOR)] + top, p.shade(a, 0, b, 0, [(0, '#2c2119'), (1, '#120d0a')]), edge='#f1e6d2', ew=.7)
            r = np.random.default_rng(3)
            for n in range(int(tunnel * 1.5)):                         # drill holes
                x, y = a + 2 + (tunnel - 3) * r.random(), FLOOR + 3 + 17 * r.random()
                p.disc(x, y, .42, '#070504', .9)
            if light > 0:
                for x in np.arange(a + 12, b - 4, 18):
                    p.lamp(x, FLOOR + 15, 17, (1, .72, .34), .62 * light)
                    p.disc(x, FLOOR + 21, .7, '#ffe9b0', light)


@functools.lru_cache(None)
def wall():
    """The canyon wall seen from the front, the doorway in the middle at x = 0, y = 0 is its floor."""
    def paint(p):
        r = np.random.default_rng(9)
        p.box(-46, -44, 46, 76, p.shade(-30, 70, 30, -10, [(0, '#c3b59f'), (.5, '#9a8c78'), (1, '#6a5e50')]))
        for n in range(330):
            x, y, q = -46 + 92 * r.random(), -10 + 86 * r.random(), 2 + 6 * r.random()
            p.poly([(x, y), (x + q * .7, y + q * .25), (x + q * .8, y - q * .9), (x + q * .1, y - q * 1.1)], ['#d6cab5', '#7d7060', '#b0a28d', '#5f5447'][n % 4], .34)
        for n in range(24):
            x, y = -44 + 88 * r.random(), 74 * r.random()
            p.line([(x, y), (x + 3 * (r.random() - .5), y - 7), (x + 7 * (r.random() - .5), y - 15)], '#40372f', .32, .7)
        for x in np.arange(-10, 10.5, 1.5):                            # rows of drill marks around the door
            p.line([(x, 19.5 if abs(x) < 8 else 0), (x, 24 if abs(x) < 8 else 21)], '#4d4338', .28, .75)
        hole = rough([(-7, 0), (-7.2, 17), (-6.2, 18), (6.4, 18), (7.1, 17), (7, 0)], 5, .22)
        p.poly(hole, '#120c08', edge='#e9dcc6', ew=.35)
        for k in range(5):
            s = 1 - .15 * k
            p.poly([(-7 * s, .8 * k), (-7 * s, 18 - 1.4 * k), (7 * s, 18 - 1.4 * k), (7 * s, .8 * k)], tuple(v * (1 - .16 * k) for v in col('#3a2b1f')[:3]))
        p.poly([(-46, 0)] + rough([(-46, 1.4), (-8, .2), (8, .2), (46, 1.6)], 2, .6) + [(46, -44), (-46, -44)], p.shade(0, 0, 0, -40, [(0, '#7d7262'), (1, '#3a322a')]))
        for n in range(230):                                           # rubble left by the blasting
            x, q = -45 + 90 * r.random(), .4 + 1.3 * r.random()
            y = -.3 - 24 * r.random() ** 1.5
            p.poly([(x - q, y - q * .4), (x - q * .5, y + q * .5), (x + q * .5, y + q * .6), (x + q, y - q * .3), (x + q * .2, y - q * .7)], ['#a99c88', '#5a5044', '#8f836f'][n % 3], .9)
    return Art(-46, -44, 46, 76, 20, paint, grain=.06)


def doorway(f, glow=1.):
    f.art(wall(), 0, 0)
    with f.world() as p:
        p.lamp(0, 7, 13, (1, .72, .32), .55 * glow)
        p.poly([(-3.2, 2.9), (-3.2, 12.2), (3.2, 12.2), (3.2, 2.9)], '#ffb648', .55 * glow)


def eagle(p, a=1.):
    """A plain bronze bird, 38 feet from tip to tip."""
    for s in (-1, 1):
        for k in range(7):                                             # feathers
            x0, x1 = s * (3 + k * 1.6), s * (7 + k * 2.0)
            p.poly([(x0, 5 + k * .35), (x0 + s * 1.7, 5.4 + k * .35), (x1 + s * .6, -3.4 + k * 1.05), (x1 - s * .7, -3.2 + k * 1.0)], ('#8a5a2a', '#b37a3c')[k % 2], a)
        p.poly([(s * 1.2, 6.2), (s * 6, 8.4), (s * 13, 9.2), (s * 19, 6.8), (s * 13, 7.2), (s * 6, 4.6), (s * 1.2, 1.6)], '#d99a4e', a, edge='#5a3818', ew=.12)
    p.poly([(-2.3, 6), (0, 8), (2.3, 6), (2.0, -1.5), (0, -4.6), (-2.0, -1.5)], '#c4853f', a, edge='#5a3818', ew=.12)
    for k in range(3):
        p.line([(-1.4, 4 - k * 2), (0, 3 - k * 2), (1.4, 4 - k * 2)], '#6e4520', .22, a)
    p.poly([(-1.6, -3.6), (1.6, -3.6), (2.6, -8), (-2.6, -8)], '#a56c32', a)
    p.poly([(-2.2, 5.6), (-1.9, 9.4), (1.6, 9.8), (2.2, 5.6), (.8, 4.6), (0, 5.3), (-.9, 4.6)], '#f0dcae', a)
    p.disc(-.4, 10.2, 2.0, '#f7e8c4', a, squash=.86)
    p.poly([(-1.9, 11.1), (-3.7, 10.7), (-4.5, 9.3), (-4.1, 8.7), (-3.5, 9.5), (-2.0, 9.4)], '#ffb937', a)
    p.line([(-2.0, 11.3), (-.5, 11.0)], '#6e4520', .3, a)
    p.disc(-1.2, 10.5, .30, '#2a1a0c', a)


def mountain_goat(p, x, y):
    p.disc(x, y + 2.3, 1.7, '#f4f1ea', squash=.62)
    for q in (-1.1, -.5, .7, 1.2):
        p.line([(x + q, y + 1.6), (x + q, y)], '#e3ded2', .35)
    p.disc(x - 1.9, y + 3.4, .7, '#f4f1ea')
    p.line([(x - 1.7, y + 3.9), (x - 1.2, y + 4.8)], '#3a342d', .16)


def draw(f):
    i = f.i
    if i in (0, 14):
        k = cl(f.t / 3) if i == 0 else 0
        f.view(27 + 4 * k, 18, 5.0 + .3 * k)
        face_view(f, LATE, (1, .88, .80))
        xray(f, 109, 6, 1.35, .90 + .10 * math.sin(f.t * 5))
        f.bloom(.7, 178)
        f.arrow((121, 72 + 2 * math.sin(f.t * 6)), (112, 39 + 2 * math.sin(f.t * 6)), RED, 20)
        if i == 0:
            f.big(0, 'HIDDEN ROOM', 300, 190, GOLD, delay=-.3)
            f.big(0, 'BEHIND LINCOLN', 440, 130, WHITE, delay=-.3)
    elif i == 1:
        u = f.since(1)
        cx, cy, z = f.track([(1, (2, 18, 5.2)), ((1, .7), (-60, 44, 12.4))], 1.3)
        f.view(cx, cy, z)
        face_view(f)
        k = f.k(1, 1.5, .3)
        with f.world() as p:                                           # a worker on a cable, for scale
            y = 47 + 1.2 * math.sin(f.t * 1.4)
            p.line([(-52, 92), (-52, y + 5)], '#2b2622', .22)
            p.box(-53.6, y - .3, -50.4, y + .5, '#6a4a2a')
            p.person(-52, y + .2, 5.8, '#c0392b', arms=.6, face=-1)
        f.bloom(.25, 218)
        f.arrow((-98, 54), (-98, 84.5), GOLD, 14, k)
        f.arrow((-98, 54), (-98, 24.5), GOLD, 14, k)
        f.label('60 FT', -89, 60, 120, GOLD, k, dx=20)
        f.tag('A WORKER', -47, 51, WHITE, f.k(1, 1.9, .2), 44)
    elif i == 2:
        u = f.since(2)
        cx, cy, z = f.track([(2, (-10, 26, 7.6)), ((2, .3), (24, 28, 8.4)), ((2, 1.3), (56, 24, 10.6))], 1.0)
        f.view(cx, cy, z)
        side(f, 70, light=.0 + .8 * f.k(2, 1.8, .4))
        with f.world() as p:
            mountain_goat(p, 30, 60.4)
            for n in range(2):
                p.person(51 + n * 5, FLOOR, 5.8, ('#c0392b', '#2f6fa8')[n], arms=.4)
        f.bloom(.3, 210)
        f.label('LINCOLN', -9, 74, 74, WHITE, f.k(2, .15, .2) * (1 - f.k(2, 1.4, .3)))
        k = f.k(2, 1.6, .3)
        f.label('CANYON', 54, 72, 104, GOLD, k)
        f.arrow((54, 69), (54, 32), GOLD, 15, k)
    elif i in (3, 6):
        u = f.since(i)
        if i == 3:
            f.view(0, mix(13, 14.5, ss(u / 3)), mix(30, 37, ss(u / 2.4)))
        else:
            f.view(0, mix(17, 18.5, ss(u / 3)), mix(29, 25.5, ss(u / 1.2)))
        f.sky([(0, '#6fb0dc'), (100, '#2f77b8')])
        doorway(f, .8 + .2 * math.sin(f.t * 4))
        with f.world() as p:
            p.person(-10.5, -.4, 5.8, '#c0392b', arms=.75 if i == 6 else .5)
            if i == 6:
                k = f.k(6, .15, .5)
                p.poly([(-9.4, 0), (-9.4, 21), (9.4, 21), (9.4, 0), (7.2, 0), (7.2, 18.4), (-7.2, 18.4), (-7.2, 0)], '#d8c9ae', .92 * k, edge='#7d6a4c', ew=.2)
                for s in (-1, 1):                                      # the planned glass doors
                    p.poly([(s * .2, .2), (s * 7, .2), (s * 7, 18), (s * .2, 18)], '#a9dcf0', .30 * k, edge='#c98a3c', ew=.35)
                with p.at(0, 31, scale=1.0 * (1.25 - .25 * k)):
                    eagle(p, k)
        f.puffs(0, 5, 10, 8, 40, 4, '#e9dcc6', .12, .10, seed=3)
        f.bloom(.5, 190)
        if i == 3:
            k = f.k(3, 1.0, .3)
            f.arrow((10.6, 9), (10.6, 18), GOLD, 14, k)
            f.arrow((10.6, 9), (10.6, 0), GOLD, 14, k)
            f.label('18 FT', 11.4, 24.5, 130, GOLD, k, dx=-60)
        else:
            k = f.k(6, 1.2, .3)
            f.arrow((0, 45), (-19, 45), GOLD, 14, k)
            f.arrow((0, 45), (19, 45), GOLD, 14, k)
            f.label('38 FT', 0, 46.8, 120, GOLD, k)
            f.tag('NEVER BUILT', 0, -4.6, SKY, f.k(6, 1.7, .2), 50, 'c')
    elif i == 4:
        u = f.since(4)
        f.view(mix(96, 122, ss(u / 1.6)), 24, mix(7.6, 6.3, ss(u / 1.6)))
        side(f, 70, light=.7, tone=(.62, .66, .78), stops=[(a, tuple(v * .5 for v in col(b)[:3])) for a, b in BLUE])
        k = f.k(4, .3, .9)
        with f.world() as p:                                           # the plan, drawn over the rock
            x0, x1, y0, y1 = DOOR + 8, mix(DOOR + 9, DOOR + 108, k), FLOOR, FLOOR + 40
            p.box(x0, y0, x1, y1, SKY, .20 * k, edge=SKY, ew=.9)
            for x in np.arange(x0 + 12, x1 - 4, 14):
                p.line([(x, y0), (x, y1)], SKY, .35, .6)
                p.poly([(x - 3, y0), (x + 3, y0), (x + 3, y0 + 13), (x - 3, y0 + 13)], SKY, .35, edge=SKY, ew=.3)
            for y in (y0 + 13, y0 + 28):
                p.line([(x0, y), (x1, y)], SKY, .3, .5)
            for n in range(4):
                if x0 + 19 + n * 22 < x1:
                    p.person(x0 + 19 + n * 22, y0, 5.8, '#ffffff', arms=.2 + .3 * (n % 2))
        f.bloom(.5, 180)
        f.label('80 BY 100 FEET', DOOR + 58, 55, 104, SKY, f.k(4, .9, .25))
        f.big(4, 'THE PLAN', 330, 170, WHITE, delay=.2)
    elif i == 5:
        u = f.since(5)
        f.view(0, 8.6, mix(31, 33.5, ss(u / 3)))
        f.sky([(-6, '#0a1c33'), (12, '#12395e'), (40, '#081a30')])
        with f.world() as p:
            for k in range(-6, 7):                                     # a room of lines
                p.line([(k * 4, -3), (k * 9, -16)], SKY, .10, .5)
                p.line([(k * 4, 30), (k * 9, 44)], SKY, .10, .5)
            for x in (-17, 17):
                for y in (-3, 30):
                    p.line([(x, y), (x * 2, y * 1.5)], SKY, .12, .6)
            for n, (x, tone) in enumerate(((-7.8, '#f3e4bd'), (7.8, '#efdcae'))):
                k = eo(f.since(5, .10 + .75 * n) / .35)
                if k <= 0:
                    continue
                p.lamp(x, 11.5, 15, (1, .80, .45), .5 * k)
                p.box(x - 7.2, -3, x + 7.2, 25.5, '#7a4f24', k, edge='#d99a4e', ew=.4, r=.5)
                p.box(x - 6.2, .2, x + 6.2, 24.4, '#1d1209', k)
                p.poly([(x - 5.1, 1.6), (x + 5.1, 1.6), (x + 5.3, 23), (x - 5.3, 23)], tone, k, edge='#a07f45', ew=.18)
                for m in range(15):
                    y = (17.4 if n == 0 else 18.2) - m * .92
                    p.line([(x - 4.2, y), (x + (4.2 if m % 5 != 4 else 1.4), y)], '#5a4322', .16, .75 * k)
                for m in range(5):
                    p.line([(x - 4 + m * 1.7, 2.9 + .3 * math.sin(m * 3)), (x - 3 + m * 1.7, 3.5), (x - 2.8 + m * 1.7, 2.7)], '#3a2a14', .16, k)
                p.poly([(x - 6.2, 22), (x - 2, 24.4), (x - 4, 24.4), (x - 6.2, 23.2)], '#ffffff', .30 * k)       # glass
                p.poly([(x - 6.2, 8), (x + 6.2, 17), (x + 6.2, 13), (x - 6.2, 4)], '#ffffff', .10 * k)
                words(p, 'We the People' if n == 0 else 'July 4, 1776', x, 20.4, 1.45, '#3a2a14', k)
            p.person(-.2, -3, 6.0, '#ffffff', arms=.3)
        f.bloom(.45, 200)
        f.label('CONSTITUTION', -7.8, 27.5, 70, WHITE, f.k(5, .3, .2))
        f.label('DECLARATION', 7.8, 27.5, 70, WHITE, f.k(5, 1.05, .2))
    elif i == 7:
        u = f.since(7)
        f.view(34, -4, mix(4.5, 5.0, ss(u / 3)))
        face_view(f)
        path = [(-40, -118), (-4, -104), (34, -92), (72, -86), (108, -70), (128, -40), (134, -14), (126, 0), (118, 4)]
        k = ss((u - .15) / 1.7)
        with f.world() as p:
            p.box(-58, -122, -40, -112, '#7a5230', edge='#3a2616', ew=.4)                       # the studio
            p.poly([(-60, -112), (-38, -112), (-49, -104)], '#5a2f22')
            n_ = 110
            q = np.linspace(0, len(path) - 1, n_)
            pts = [(float(np.interp(a, range(len(path)), [w[0] for w in path])), float(np.interp(a, range(len(path)), [w[1] for w in path]))) for a in q]
            for n in range(int(n_ * k)):
                x, y = pts[n]
                p.box(x - 4.2, y - .9, x + 4.2, y + .7, '#ffffff', .95)
                p.box(x - 4.2, y - .9, x + 4.2, y - .2, SKY, .95)
            if k > .02:
                x, y = pts[max(0, int(n_ * k) - 1)]
                p.disc(x, y + 1, 4.5, '#ffffff', .4)
                p.person(x, y + .8, 11, '#c0392b', step=.7 * math.sin(f.t * 10) * (k < 1), arms=.4)
        xray(f, 109, 6, 1.1, f.k(7, 1.7, .3))
        f.bloom(.45, 200)
        f.label('800 FT', 66, -66, 130, SKY, f.k(7, 1.2, .3))
        f.big(7, 'ANOTHER DREAM', 330, 140, SKY, 'ALSO NEVER BUILT', delay=.5)
    elif i in (8, 9):
        blasts = [.45, 1.05, 1.65, 2.25]
        a, b = f.q[8]
        reach = 0.
        for n, d in enumerate(blasts):
            d = d * (b - a) / 3.4
            reach += 17.5 * ss(f.since(8, d) / .12)
        cx, cy, z = f.track([(8, (76, 18, 9.0)), (9, (92, 16, 10.4))], .9)
        f.view(cx, cy, z)
        since = min([f.since(8, d * (b - a) / 3.4) for d in blasts if f.since(8, d * (b - a) / 3.4) > 0] or [9])
        f.shake(8 * max(0, 1 - since * 2.4))
        off = f.k(9, .55, .25)
        side(f, reach, light=.9 * (1 - off), tone=tuple(mix(1, v, off) for v in (.52, .56, .70)), stops=[(q, tuple(mix(v, v * .42, off) for v in col(w)[:3])) for q, w in BLUE])
        if i == 8:
            for n, d in enumerate(blasts):
                d = d * (b - a) / 3.4
                x = DOOR + 17.5 * n + 8
                v = f.since(8, d)
                if 0 < v < 1.6:
                    if v < .5:
                        f.fire(x, FLOOR + 6, 26, 14, 14, 6, 1 - v / .5, seed=n + 2)
                    f.burst(x - 4, FLOOR + 9, f.q[8][0] + d, 40, 46, '#d9c7a8', 1.1, .9, seed=n + 5, gravity=30, up=False)
                    f.puffs(DOOR - 6, FLOOR + 6, 20, 26, 22, 7, '#cdbfa8', .6 * (1 - v / 1.6), .9, drift=-9, seed=n + 7)
        with f.world() as p:
            for n in range(3):
                if i == 8:
                    x, st = 48 + n * 4.4, 0
                else:                                                  # everybody leaves
                    v = f.since(9) * 13
                    x, st = 78 + n * 7 - v, math.sin(f.t * 10 + n)
                if x > 45:
                    p.person(x, FLOOR, 5.8, ('#c0392b', '#d99a3c', '#2f6fa8')[n], step=.7 * st, arms=.7 if i == 8 else .2, face=1 if i == 8 else -1, helmet='#d9c49a')
        f.bloom(.5, 185)
        if i == 8:
            f.hud('FEET INTO THE ROCK', f'{reach:.0f}', 'STARTED IN JULY 1938')
        else:
            f.hud('JULY 1939', '70 FEET', 'AND NOT ONE MORE', RED)
            k = f.k(9, .5, .15)
            if k > 0:
                f.s.text('STOP', 540, 730, 300 * (1.35 - .35 * k), RED, k)
    elif i == 10:
        u = f.since(10)
        f.view(mix(90, 98, cl(u / 4)), 15, mix(12.4, 13.6, cl(u / 4)))
        day = .5 + .5 * math.sin(u * 5.2)                              # days and nights over an empty hole
        stops = [(a, tuple(mix(x * .16, x, day) for x in col(b)[:3])) for a, b in BLUE]
        side(f, 70, stops=stops, light=0, tone=(mix(.42, .92, day), mix(.45, .90, day), mix(.60, .88, day)))
        with f.world() as p:
            g = p.shade(DOOR, 0, DOOR + 44, 0, [(0, '#fff0cc', .55 * day), (1, '#fff0cc', 0)])
            p.poly([(DOOR, FLOOR + 17), (DOOR, FLOOR + 2), (DOOR + 44, FLOOR), (DOOR + 30, FLOOR)], g)
            p.box(112, FLOOR, 113, FLOOR + 5.4, '#5a4a38')             # tools nobody came back for
            p.line([(118, FLOOR), (121.6, FLOOR + 6.6)], '#8a6a42', .4)
            p.box(120.4, FLOOR + 6.2, 122.8, FLOOR + 7.4, '#7d858e')
            p.poly([(109, FLOOR), (115, FLOOR), (114, FLOOR + 3.4), (110, FLOOR + 3.4)], '#6a5236')
            for s in range(4):
                p.line([(DOOR + 70, FLOOR + 22 - s * 2.4), (DOOR + 62 + s * 1.6, FLOOR + 24.4)], '#d9d3c8', .10, .7)
        f.rain(60, 1.6, .16, '#ffe9c0', FLOOR + 22, FLOOR, DOOR + 2, DOOR + 68, .5, seed=4)
        f.bloom(.4, 190)
        year = int(np.interp(u, [.5, max(1.6, f.q[10][1] - f.q[10][0] - .2)], [1941, 1997]))
        f.hud('YEAR', str(year), 'STILL UNFINISHED')
    elif i == 11:
        u = f.since(11)
        f.view(0, -.4, mix(92, 104, ss(u / 3)))
        f.sky([(-7, '#17110d'), (0, '#3a2c20'), (5, '#6a5037'), (9, '#241a13')])
        with f.world() as p:
            p.lamp(0, 5, 9, (1, .80, .48), .45)
            p.box(-9, -20, 9, 0, p.shade(0, 0, 0, -9, [(0, '#9a8c78'), (.4, '#6e6152'), (1, '#2c251f')]))
            r = np.random.default_rng(6)
            for a, b, q in r.random((420, 3)):
                p.disc(-6.5 + 13 * a, -8.5 * b, .03 + .08 * q, ['#cdb99f', '#54453a', '#d9a58f'][int(q * 3)], .5)
            p.box(-1.9, -3.5, 1.9, 0, '#0f0b08', edge='#e9dcc6', ew=.06)                          # the shaft
            down = mix(4.4, -3.3, ss((u - .35) / 1.15))
            for s in (-1, 1):
                p.line([(s * 1.3, down + 2.5), (0, down + 4.4), (0, 12)], '#c9ced4', .05)
            p.box(-1.6, down, 1.6, down + 2.5, p.shade(-1.6, 0, 1.6, 0, [(0, '#6f7a86'), (.3, '#eef4fa'), (.6, '#aeb9c5'), (1, '#5c6671')]), edge='#38414a', ew=.05, r=.08)
            p.box(-1.25, down + .28, 1.25, down + 2.2, '#8a5a2e', edge='#4a2c14', ew=.05)             # teak box, cut open
            for k in range(16):
                p.box(-1.05 + k * .132, down + .42, -.98 + k * .132, down + 2.0, '#f4f7fb')
            lid_ = mix(7.2, 0, ss((u - 1.65) / .5))
            if u > 1.3:
                p.box(-2.5, lid_, 2.5, lid_ + .75, '#8d8377', edge='#d6cab5', ew=.06)
                for k in range(3):
                    p.line([(-1.9, lid_ + .56 - k * .17), (1.9 - .3 * k, lid_ + .56 - k * .17)], '#4d463e', .05)
            for s, t in ((-1, '#2f6fa8'), (1, '#c0392b')):
                p.person(s * 4.1, 0, 5.8, t, arms=.45 + .05 * math.sin(f.t * 4 + s), face=-s, helmet='#f0d060')
        if u > 2.1:
            f.puffs(0, .3, 14, 1.2, 5, .5, '#cdbfa8', .5 * max(0, 1 - (u - 2.1)), 1.2, seed=3)
        f.bloom(.4, 200)
        f.hud('AUGUST 9, 1998', 'TITANIUM', 'AROUND A TEAK BOX', (.80, .90, 1))
    elif i == 12:
        u = f.since(12)
        f.view(0, 0, 100)
        f.sky([(-10, '#0d141d'), (0, '#22374a'), (10, '#0d141d')])
        with f.world() as p:
            p.lamp(0, .8, 8, (.7, .86, 1), .30)
            for n in range(16):
                k = eo(f.since(12, .10 + .07 * n) / .3)
                if k <= 0:
                    continue
                c, r_ = n % 4, n // 4
                x, y = mix(0, -3.72 + c * 2.48, k), mix(-7, 4.35 - r_ * 2.32, k)
                with p.at(x, y, 30 * (1 - k), .3 + .7 * k):
                    p.box(-1.12, -1.02, 1.12, 1.02, '#f6f8fb', edge='#8fa6b8', ew=.06, r=.08)
                    icon(p, n)
        f.bloom(.35, 214)
        f.big(12, '16 PANELS', 330, 170, GOLD, delay=.3)
    elif i == 13:
        u = f.since(13)
        f.view(32, -14, mix(4.7, 5.1, ss(u / 3)))
        face_view(f)
        with f.world() as p:
            p.box(-300, -400, 300, -118, '#6d6a66')
            p.box(-300, -119, 300, -112, '#cfc6b8')
            for n in range(13):
                p.box(-134 + n * 23, -140, -131 + n * 23, -112, '#b3a894')
            for n in range(9):                                         # visitors on the terrace
                p.person(-66 + n * 25 + 3 * math.sin(n * 5), -122, 56 + 7 * math.sin(n * 3), ('#1d232c', '#2a2025', '#1f2a24')[n % 3], arms=.62 if n % 2 else .9, face=1 if n < 6 else -1)
        xray(f, 109, 6, 1.2, .95)
        k = f.k(13, .85, .2)
        with f.world() as p:
            if k > 0:
                p.disc(109, 18, 23 * (1.3 - .3 * k), None, k, edge=RED, ew=5)
                p.line([(109 - 15, 18 + 15), (109 + 15, 18 - 15)], RED, 5, k)
        f.bloom(.4, 200)
        f.big(13, 'OFF LIMITS', 330, 190, RED, delay=.85)


def words(p, text, x, y, size, tone='#ffffff', a=1.):
    p.c.save()
    p.c.translate(x, y)
    p.c.scale(1, -1)
    p.c.select_font_face('Fira Sans SemiBold')
    p.c.set_font_size(size)
    e = p.c.text_extents(text)
    p.c.set_source_rgba(*col(tone, a))
    p.c.move_to(-e[4] / 2, size * .36)
    p.c.show_text(text)
    p.c.restore()


def icon(p, n):
    """Small signs for what the panels tell: the mountain, the tools, the four heads, the country."""
    kind = (0, 1, 2, 3, 4, 5, 6, 7, 1, 6, 3, 0, 5, 2, 7, 4)[n]
    if kind == 0:
        p.poly([(-.9, -.6), (-.3, .5), (.1, .1), (.45, .6), (.9, -.6)], '#8d8374')
    elif kind == 1:                                                    # a head in stone
        p.disc(0, .1, .52, '#a59a89', squash=1.2)
        p.poly([(-.1, .3), (-.22, -.1), (.12, -.1)], '#5a5248')
        p.line([(-.18, -.28), (.18, -.28)], '#5a5248', .07)
    elif kind == 2:                                                    # dynamite
        for k in (-.3, 0, .3):
            p.box(k - .13, -.6, k + .13, .4, '#c0392b')
        p.line([(0, .4), (.2, .75), (.5, .7)], '#3a342d', .06)
        p.disc(.52, .7, .10, '#ffb648')
    elif kind == 3:                                                    # jackhammer
        p.line([(-.4, .6), (.4, .6)], '#3a4a5a', .14)
        p.box(-.16, -.1, .16, .6, '#5f7386')
        p.line([(0, -.1), (0, -.75)], '#3a4a5a', .10)
    elif kind == 4:                                                    # a star
        p.poly([((.62 if k % 2 == 0 else .26) * math.sin(k * math.pi / 5), (.62 if k % 2 == 0 else .26) * math.cos(k * math.pi / 5)) for k in range(10)], '#2f6fa8')
    elif kind == 5:                                                    # stripes
        for k in range(5):
            p.box(-.75, .42 - k * .25, .75, .55 - k * .25, '#c0392b')
        p.box(-.75, .05, -.05, .55, '#1c3f8a')
    elif kind == 6:                                                    # a page
        p.box(-.48, -.7, .48, .7, '#f3e4bd', edge='#a07f45', ew=.05)
        for k in range(6):
            p.line([(-.32, .48 - k * .2), (.32, .48 - k * .2)], '#5a4322', .05)
    else:                                                              # a worker on a cable
        p.line([(0, .8), (0, .2)], '#3a342d', .05)
        p.person(0, -.65, .95, '#c0392b', arms=.6)


def cover(f):
    f.view(87, 24, 9.0, 1040)
    face_view(f, LATE, (1, .88, .80))
    xray(f, 116, 2, 1.5)
    f.bloom(.7, 178)
    f.arrow((134, 74), (120, 38), RED, 34)
    f.s.text('HIDDEN ROOM', 540, 370, 210, GOLD, outline=.07, fit=1000)
    f.s.text('BEHIND LINCOLN', 540, 1715, 230, WHITE, outline=.07, fit=1000)


def sound(m):
    m.score('time', 0, m.at(4), .7)
    m.score('space', m.at(4), m.at(8), .5)
    m.score('time', m.at(8), m.at(10))
    m.score('night', m.at(10), m.at(11), 0)
    m.score('time', m.at(11), m.seconds, .7)
    m.fx(m.boom(2), 0, 1.)
    m.fx(m.bell(2.2, 523), .1, .35)
    m.fx(m.whoosh(1.3, 200, 4500), m.at(1) + .7, .5)
    for n in range(7):
        m.fx(m.clank(760), m.at(1) + 1.5 + n * .19, .16, -.4)
    m.fx(m.whoosh(1.2, 150, 2500), m.at(2) + .3, .5)
    m.fx(m.rush(1.6, 250, 1100), m.at(2) + 1.2, .30)
    m.fx(m.boom(1.8, 38), m.at(3) + .15, .9)
    m.fx(m.ping(76), m.at(3) + 1.0, .5)
    m.fx(m.whoosh(1, 400, 6500), m.at(4) + .3, .45)
    for n in range(2):
        m.fx(m.ping(72 + 5 * n, 1.5), m.at(5) + .12 + .75 * n, .5, n - .5)
    m.fx(m.horn(1.5, 147), m.at(6) + .15, .5)
    m.fx(m.ping(81), m.at(6) + 1.2, .4)
    for n in range(18):
        m.fx(m.knock(260 + 14 * n), m.at(7) + .15 + n * .085, .30, n / 9 - 1)
    a, b = m.q[8]
    for n, d in enumerate((.45, 1.05, 1.65, 2.25)):
        m.fx(m.explosion(2.4), a + d * (b - a) / 3.4, 1.1, n / 4)
    m.fx(m.boom(2, 34), m.at(9) + .5, 1.1)
    m.fx(m.clank(120), m.at(9) + .5, .7)
    m.fx(m.rush(m.at(11) - m.at(10), 180, 700), m.at(10), .35)
    m.fx(m.bell(2.4, 262), m.at(10) + .1, .5)
    m.fx(m.groan(1.2, 110, 90), m.at(11) + .3, .5)
    m.fx(m.clank(210), m.at(11) + 1.45, .7)
    m.fx(m.boom(1.4), m.at(11) + 2.1, .9)
    for n in range(16):
        m.fx(m.tick(1100 + 60 * n), m.at(12) + .1 + .07 * n, .7, n / 8 - 1)
    m.fx(m.boom(1.6), m.at(13) + .85, .9)
    m.fx(m.alarm(.4, 196), m.at(13) + .85, .8)
