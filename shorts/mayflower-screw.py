"""The Mayflower's cracked beam and the great iron screw. Units are feet, the waterline is y = 0, midships is x = 0, bow to the right."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, cl, eo, mix, ss

ID = 'mayflower-screw'
TOPIC = 'Mayflower'
TITLE = 'A Giant Iron Screw Saved the Mayflower'
ABOUT = ('In 1620, in the middle of the Atlantic, one of the main beams of the Mayflower bowed and cracked. The passengers had a great iron screw with them, '
         'and it pushed the beam back into place. This cutaway shows how. No plan of the ship and no picture of the screw survive, so both are reconstructions.')
TAGS = ['Mayflower', 'Pilgrims', 'American History', '1620', 'Ships']
SOURCES = [
    ("William Bradford's own account: storms without a knot of sail, the bowed and cracked beam, talk of returning, the iron screw, the post, John Howland",
     'https://pressbooks.online.ucf.edu/aml3031/chapter/william-bradford/'),
    ('102 passengers, windowless space with ceilings of about five feet, 66 days, printing press or house jack', 'https://www.history.com/articles/mayflower-journey-pilgrims-america'),
    ('About 100 feet long, 66 stormy days, large iron screw', 'https://www.pilgrimhall.org/the-voyage-of-the-mayflower-speedwell/'),
    ('Decks of the ship and where the passengers lived', 'https://mayflowerhistory.com/cross-section'),
    ('As many as 35 million living descendants', 'https://www.familysearch.org/en/collection/mayflower-descendants/'),
]
LINES = [
    ('A giant *iron screw*|saved the *Mayflower.*', None, .30),
    ('*1620.* A hundred and two passengers|are packed below deck.', 'Sixteen twenty. A hundred and two passengers are packed below deck.', .28),
    ('The ceiling is only|about *five feet* high.', None, .28),
    ('Then come the *storms.*|Wind so strong they take down the *sails.*', None, .28),
    ('One man goes *overboard...*|and catches a *rope.*', None, .30),
    ('And worst of all, far out at sea:|a *crack.*', None, .30),
    ('One of the *main beams*|holding the ship is bending.', None, .28),
    ('Some want to turn *back.*', None, .28),
    ('But somebody has packed|a great iron *screw.*', None, .28),
    ('Maybe for a *printing press.*|Maybe for raising *houses.*|Nobody is sure.', None, .28),
    ('They set it under the beam...|and *turn.*', None, .30),
    ('The beam goes back *up.*|A strong *post* holds it there.', None, .28),
    ('After *66 days,*|they reach *America.*', 'After sixty-six days, they reach America.', .28),
    ('Today, as many as *35 million people*|come from that ship.', 'Today, as many as thirty-five million people come from that ship.', .28),
    ('And maybe only because...', None, .10),
]
STORM = [(-60, '#0a1a22'), (-2, '#1f4048'), (0, '#5d6f72'), (30, '#4a5a64'), (90, '#2c3a48'), (200, '#141c28')]
FAIR = [(-60, '#0c3a50'), (-2, '#2a7f98'), (0, '#e6ead8'), (40, '#a9cfe0'), (160, '#3f7fb4')]
DAWN = [(-60, '#123040'), (-2, '#3a6f80'), (0, '#ffd9a0'), (30, '#f0a884'), (90, '#8f86ac'), (200, '#3a4a7a')]
WOOD, DARKWOOD, LIGHTWOOD = '#8a5a32', '#5a3820', '#b9854c'
CLOTH = ('#3a3f4c', '#6a3a30', '#4a5a44', '#5a4a3a', '#6f6a5c', '#3f4f66')


def pilgrim(p, x, y, n=0, h=5.2, face=1, step=0., arms=.1, lean=0.):
    tone = CLOTH[n % 6]
    if n % 3 == 1:
        with p.at(x, y, lean):
            p.poly([(-1.5, 0), (1.5, 0), (.45, h * .62), (-.45, h * .62)], tone)
            p.poly([(-.1, .2), (.9, .2), (.35, h * .58), (0, h * .58)], '#e9e2d2', .85)
            p.person(0, 0, h * .97, tone, arms=arms, face=face)
            p.disc(0, h * .90, .46, '#d9b48a')
            p.disc(-.08 * face, h * .925, .52, '#f2ede0', squash=.85)
            p.disc(.16 * face, h * .895, .36, '#d9b48a')
    else:
        p.person(x, y, h, tone, step=step, arms=arms, face=face, lean=lean)
        with p.at(x, y, lean):
            p.disc(0, h * .925, .42, '#d9b48a')
            p.poly([(-.45, h * .78), (.45, h * .78), (.3, h * .70), (-.3, h * .70)], '#f2ede0')
            if n % 2 == 0:
                p.box(-.85, h * .975, .85, h * 1.0, '#1a1a1e')
                p.poly([(-.48, h * .99), (.48, h * .99), (.36, h * 1.2), (-.36, h * 1.2)], '#1a1a1e')


# --- the ship from the side ---------------------------------------------------------
RAIL = [(-49, 27), (-38, 25), (-37, 19.5), (-20, 17.6), (-19, 12.4), (18, 11.6), (19, 17), (38, 18.6), (41, 15)]
KEEL = [(47, 12), (49, 6), (47, 0), (42, -7), (34, -11), (-36, -12), (-42, -8), (-45, 0), (-47, 9)]
HULL = RAIL + KEEL


def planks(p, x0, x1, y0, y1, step=1.25, tone='#4a2e1a', w=.12, a=.7):
    for y in np.arange(y0, y1, step):
        p.line([(x0, y), (x1, y + .012 * (x1 - x0))], tone, w, a)


def rig(p, sails=True):
    for x, h, w in ((27, 74, 1.1), (-1, 90, 1.4), (-31, 58, .9)):
        p.poly([(x - w / 2, 8), (x + w / 2, 8), (x + w * .22, h), (x - w * .22, h)], '#7a5230')
        p.box(x - 1.8, h * .62, x + 1.8, h * .62 + 1.0, '#5a3820')
        p.poly([(x, h + .5), (x - 7, h + 2.2), (x, h + 4)], '#c23a2e')
        p.line([(x, h), (x, h + 4.4)], '#5a3820', .3)
    p.line([(40, 15), (68, 30)], '#7a5230', 1.1)
    for a, b in (((27, 72), (66, 29)), ((-1, 88), (27, 62)), ((-31, 56), (-1, 50)), ((27, 70), (40, 17)), ((27, 70), (16, 12)), ((-1, 86), (14, 12)), ((-1, 86), (-16, 13)), ((-31, 56), (-22, 18)), ((-31, 56), (-46, 26))):
        p.line([a, b], '#3a2a1c', .16, .8)
    for x, y, half in ((27, 36, 13), (27, 57, 8.5), (-1, 41, 16), (-1, 68, 10.5)):
        if sails:
            low = y - (20 if y < 45 else 17)
            q = [(x - half, y), (x + half, y), (x + half * 1.10, mix(low, y, .5)), (x + half * 1.0, low), (x + 1.5, low + 1.8), (x - half * 1.0, low), (x - half * .82, mix(low, y, .5))]
            p.poly(q, p.shade(x - half, y, x + half, low, [(0, '#e9dfc4'), (.6, '#fbf4de'), (1, '#c3b594')]), edge='#8a7a5a', ew=.2)
            for k in (-.5, 0, .5):
                p.line([(x + half * k, y), (x + half * k * 1.1 + 1.2, low + 1.4)], '#b8a884', .12, .8)
        else:
            for k in range(9):                                   # rolled up on the yard
                p.disc(x - half + (k + .5) * half / 4.5, y - .9, 1.25, '#d9cfb4', squash=.8)
        p.box(x - half - 1, y, x + half + 1, y + .8, '#5a3820')
    if sails:
        p.poly([(-46, 24), (-18, 52), (-22, 23)], '#e9dfc4', edge='#8a7a5a', ew=.2)
    p.line([(-47, 24), (-15, 55)], '#5a3820', .7)


@functools.lru_cache(None)
def side(cut=False, sails=True):
    def paint(p):
        rig(p, sails)
        p.poly(HULL, p.shade(0, 27, 0, -12, [(0, '#a8703c'), (.45, '#7a4c28'), (1, '#4a2c18')]) if not cut else '#2a1a10', edge='#2a180c', ew=.5)
        with p.clip(HULL):
            if not cut:
                planks(p, -52, 52, -14, 28)
                p.box(-52, -14, 52, -1, '#20170f', .35)
                for x in (-26, -15, -4, 7, 18, 29):
                    p.box(x, 3.4, x + 3.4, 6.2, '#22150c', edge='#b9854c', ew=.3)
                for x, y in ((-44, 19), (-33, 19)):
                    p.box(x, y, x + 5, y + 3.4, '#ffd27a', edge='#3a2412', ew=.4)
            else:
                p.box(-46, 7.6, 44, 8.5, LIGHTWOOD)                  # upper deck
                p.box(-46, 1.0, 46, 1.8, LIGHTWOOD)                  # gun deck, where people live
                p.box(-44, 1.8, 45, 7.6, p.shade(0, 7.6, 0, 1.8, [(0, '#4a2f1c'), (1, '#6a4428')]))
                p.box(-44, -11, 45, 1.0, p.shade(0, 1, 0, -11, [(0, '#33241a'), (1, '#1a120c')]))
                for x in range(-40, 45, 6):
                    p.box(x, -11, x + .7, 7.6, '#5a3820')
                p.box(-46, 14, -19, 14.8, LIGHTWOOD)
                p.box(-46, 8.5, -20, 14, '#6a4428')
                p.box(-44, 14.8, -38, 24, '#7a5230')
                p.box(20, 8.5, 44, 16.4, '#5f3d24')
                r = np.random.default_rng(4)
                for k in range(26):
                    x = -36 + k * 3.0
                    for j in range(2 + (k % 2)):
                        p.disc(x, -9.4 + 2.9 * j, 1.4, ('#8a5a32', '#7a4c28', '#9a6a3c')[(k + j) % 3], edge='#2a180c', ew=.2)
                        p.line([(x - 1.2, -9.4 + 2.9 * j), (x + 1.2, -9.4 + 2.9 * j)], '#3a2412', .16)
                for x in (-40, -28, -16, -4, 8, 20, 32, 41):
                    p.lamp(x, 6.4, 8, (1, .80, .45), .6)
                    p.disc(x, 6.6, .34, '#fff0c4')
                for k in range(51):
                    pilgrim(p, -42 + k * 1.72, 1.8 + (0 if k % 2 else .1), k, 4.6 + .5 * r.random(), 1 if k % 2 else -1, arms=.1 + .3 * r.random())
                p.person(-41.5, 14.8, 5.6, '#2f3f66', arms=.6)
                p.person(30, 8.5, 5.6, '#4a3a2a', arms=.4)
        p.line(RAIL, '#c99a5a', .8)
        p.line([(-45, 0), (-47, 9), (-49, 27)], '#c99a5a', .6)
        for x in (-44, -32, -22):                                    # windows of the stern castle
            p.box(x, 20.4 if x < -36 else 15.6, x + 3, 22.6 if x < -36 else 17.4, '#ffd98a', edge='#3a2412', ew=.3)
        p.poly([(-47, 9), (-49, 9), (-47.5, -9), (-42.5, -9)], '#3a2412')
        if cut:
            p.poly(HULL, None, edge='#e6bf86', ew=.7)
    return Art(-56, -14, 72, 96, 11, paint, grain=.05)


# --- the ship cut across, like a slice ------------------------------------------------
HALF = [(-13, .6), (-12, 5.4), (-10, 9.0), (-6, 11.6), (0, 12.6), (5, 12.3), (9, 11.0), (12.4, 10.3)]
LOWDECK, BEAM = 1.0, 6.5                                         # top of the lower deck, underside of the main beam


def width(y):
    return float(np.interp(y, [h[0] for h in HALF], [h[1] for h in HALF]))


YS = np.linspace(-13, 12.4, 40)
SLICE = [(width(y), y) for y in YS] + [(-width(y), y) for y in YS[::-1]]
INNER = [(width(y) - 1.0, y) for y in np.linspace(-12.2, 12.4, 40)] + [(-width(y) + 1.0, y) for y in np.linspace(12.4, -12.2, 40)]


@functools.lru_cache(None)
def slice_():
    def paint(p):
        p.poly([(-.9, -14.6), (.9, -14.6), (.9, -12.6), (-.9, -12.6)], DARKWOOD, edge='#e6bf86', ew=.12)
        p.poly(SLICE, p.shade(-13, 0, 13, 0, [(0, '#a8703c'), (.5, '#7a4c28'), (1, '#a8703c')]), edge='#e6bf86', ew=.16)
        for y in np.arange(-12, 12, 1.05):                       # plank ends
            for s in (-1, 1):
                p.line([(s * width(y), y), (s * (width(y) - .95), y)], '#3a2412', .09)
        with p.clip(INNER):
            p.box(-13, -13, 13, LOWDECK, p.shade(0, 1, 0, -12, [(0, '#3a291c'), (1, '#1a120c')]))
            p.box(-13, LOWDECK, 13, 7.7, p.shade(0, 7.7, 0, 1, [(0, '#50341f'), (1, '#7a5230')]))
            p.box(-13, 7.7, 13, 14, '#000000', 0)
            for x in np.arange(-12, 13, 1.5):
                p.line([(x, LOWDECK), (x, 7.7)], '#3a2412', .07, .6)
            for j, (y, n) in enumerate(((-10.4, 4), (-7.4, 6), (-4.4, 6))):
                for k in range(n):
                    x = (k - (n - 1) / 2) * 3.05
                    p.disc(x, y, 1.45, ('#8a5a32', '#7a4c28', '#9a6a3c')[(k + j) % 3], edge='#2a180c', ew=.16)
                    p.disc(x, y, .95, None, edge='#3a2412', ew=.10)
                    p.line([(x - 1.0, y), (x + 1.0, y)], '#3a2412', .10)
            for x in (-7, 0, 7):
                p.box(x - 1.6, -2.7, x + 1.6, -.9, '#6a4a30', edge='#2a180c', ew=.12)
            p.box(-13, LOWDECK - .9, 13, LOWDECK - .3, WOOD)
            p.box(-13, LOWDECK - .3, 13, LOWDECK, LIGHTWOOD, edge='#3a2412', ew=.05)
        for s in (-1, 1):                                        # knees that carry the big beam
            p.poly([(s * 11.1, 6.5), (s * 11.2, 3.6), (s * 10.7, 3.7), (s * 8.6, 6.5)], WOOD, edge='#3a2412', ew=.08)
            p.box(s * 10.0, 7.7, s * 11.0, 12.0, WOOD, edge='#3a2412', ew=.08)
            p.box(s * 9.7, 12.0, s * 11.4, 12.7, LIGHTWOOD, edge='#3a2412', ew=.08)
        p.box(-10.9, 1.2, -9.3, 1.7, '#5a3820')
    return Art(-14, -15, 14, 13, 56, paint, grain=.04)


def beam(p, sag, crack=0., lit=0.):
    """The main beam with the deck on top of it, sagging `sag` feet in the middle."""
    xs = np.linspace(-11, 11, 34)
    d = lambda x: -sag * max(0, 1 - abs(x) / 9.8) ** 1.05
    deck = [(x, 8.25 + d(x)) for x in xs] + [(x, 7.7 + d(x)) for x in xs[::-1]]
    p.poly(deck, LIGHTWOOD, edge='#3a2412', ew=.06)
    for x in xs[::2]:
        p.line([(x, 8.25 + d(x)), (x, 7.7 + d(x))], '#3a2412', .05)
    q = [(x, 7.7 + d(x)) for x in xs] + [(x, BEAM + d(x)) for x in xs[::-1]]
    p.poly(q, p.shade(0, 7.7, 0, BEAM, [(0, '#d09a58'), (1, '#8a5a2e')]), edge='#3a2412', ew=.10)
    for k in (.3, .62):
        p.line([(x, mix(7.7, BEAM, k) + d(x)) for x in xs], '#6d4524', .05, .8)
    if lit:
        p.poly(q, RED, .35 * lit)
    if crack:
        w = .12 + .22 * crack * min(1, sag)
        z = [(0, BEAM + d(0)), (-.32, 6.8 + d(0)), (.26, 7.05 + d(0)), (-.2, 7.35 + d(0)), (.15, 7.7 + d(0))]
        z = z[:max(2, int(1 + 4 * crack + .5))]
        p.poly([(x - w * (1 - .15 * n), y) for n, (x, y) in enumerate(z)] + [(x + w * (1 - .15 * n), y) for n, (x, y) in reversed(list(enumerate(z)))], '#120a06')
        for s, a in ((-1, .5), (1, .3), (-1, 1.0), (1, .9)):
            p.line([(s * .2, 6.6 + a + d(0)), (s * (.9 + a), 6.7 + a * .8 + d(0))], '#120a06', .06 * crack)


def screw(p, x, y, top, turn=0., glow=0.):
    """A big jack screw: foot, nut, threaded rod, and a bar to turn it. `top` is where it pushes."""
    if glow:
        p.lamp(x, (y + top) / 2, 5.5, (1, .78, .3), glow)
    iron, light = '#5c666e', '#cfd8de'
    p.poly([(x - 1.5, y), (x + 1.5, y), (x + 1.2, y + .35), (x - 1.2, y + .35)], iron, edge='#1c2226', ew=.06)
    p.poly([(x - .95, y + .35), (x + .95, y + .35), (x + .55, y + 1.25), (x - .55, y + 1.25)], p.shade(x - 1, 0, x + 1, 0, [(0, light), (.5, iron), (1, '#2a3238')]), edge='#1c2226', ew=.06)
    p.box(x - .75, y + 1.25, x + .75, y + 1.8, iron, edge='#1c2226', ew=.06)
    p.box(x - .36, y + 1.8, x + .36, top - .3, p.shade(x - .36, 0, x + .36, 0, [(0, light), (.45, '#9aa6ae'), (1, '#39434a')]), edge='#1c2226', ew=.05)
    with p.clip([(x - .52, y + 1.8), (x + .52, y + 1.8), (x + .52, top - .3), (x - .52, top - .3)]):
        step = .34
        for k in range(-1, int((top - y) / step) + 2):
            yy = y + 1.6 + k * step + (turn / 360 % 1) * step
            p.line([(x - .50, yy), (x + .50, yy + .20)], '#22292e', .11)
            p.line([(x - .50, yy + .11), (x + .50, yy + .31)], '#eef3f6', .05)
    p.box(x - .95, top - .3, x + .95, top, iron, edge='#1c2226', ew=.06)
    b = math.cos(math.radians(turn))
    yb = y + 2.35
    p.line([(x - 2.6 * b, yb), (x + 2.6 * b, yb)], '#1c2226', .34)
    p.line([(x - 2.6 * b, yb), (x + 2.6 * b, yb)], '#b9854c', .22)
    for s in (-1, 1):
        p.disc(x + s * 2.6 * b, yb, .2, '#e6bf86')
    return x - 2.6 * b, x + 2.6 * b, yb


def folk(p, spots, y=LOWDECK, t=0.):
    for n, x in spots:
        pilgrim(p, x, y, n, 4.9 if n % 2 else 4.7, 1 if x < 0 else -1, arms=.12 + .10 * math.sin(t * 2 + n))


def lanterns(p, t, sway=1.):
    for x in (-7.2, 6.8):
        a = sway * 14 * math.sin(t * 1.9 + x)
        with p.at(x, 6.5, a):
            p.line([(0, 0), (0, -.8)], '#1c1410', .07)
            p.box(-.26, -1.4, .26, -.8, '#ffe2a0', edge='#1c1410', ew=.07)
        p.lamp(x, 5.6, 5.2, (1, .78, .4), .8)


def waves(f, y=0., amp=1., tones=('#2a5a64', '#0b2028'), line='#dff0ee', a=.9, speed=1., phase=0., reach=70):
    with f.world() as p:
        xs = np.linspace(f.cx - reach, f.cx + reach, 130)
        q = [(x, y + amp * (1.6 * math.sin(x * .13 + f.t * 1.5 * speed + phase) + .8 * math.sin(x * .31 - f.t * 2.2 * speed + phase))) for x in xs]
        p.poly(q + [(xs[-1], y - 90), (xs[0], y - 90)], p.shade(0, y + 2, 0, y - 34, [(0, tones[0], a), (1, tones[1], min(1, a + .08))]))
        p.line(q, line, .28, .85)
        for x, h in q[::9]:
            p.line([(x, h - .5), (x + 2.4, h - .9)], line, .12, .35)


def tempest(f, flash_=0.):
    f.sky(STORM)
    r = np.random.default_rng(2)
    f.cloud([(f.cx + (u - .5) * 1500 / f.z, f.cy + (820 - 330 * v) / f.z, (90 + 110 * w) / f.z) for u, v, w in r.random((26, 3))], '#7d8894', '#28323e', .8)
    if flash_ > 0:
        f.veil('#dfe9ff', .55 * flash_)


def rainfall(f, n=150):
    r = np.random.default_rng(8)
    c = f.s.c
    c.set_line_cap(1)
    for u, v, w in r.random((n, 3)):
        k = (v + f.t * (1.3 + .5 * w)) % 1
        x, y = 1300 * u - 330 * k, 1950 * k - 20
        c.move_to(x, y)
        c.line_to(x - 15 - 9 * w, y + 62 + 26 * w)
    c.set_source_rgba(.85, .93, 1, .30)
    c.set_line_width(3)
    c.stroke()


def hold(f, sag, crack=1., roll=0., people=((0, -8.6), (1, -6.4), (4, 6.2), (3, 8.4)), calm=False):
    """The slice in the sea: sky, far waves, ship. Returns nothing, leaves the front waves to the caller."""
    f.art(slice_(), 0, 0, roll)
    with f.world() as p:
        with p.at(0, 0, roll):
            p.poly([(-.75, 8.2 - sag), (.75, 8.2 - sag), (.6, 60), (-.6, 60)], '#7a5230', edge='#3a2412', ew=.08)       # the mast above
            beam(p, sag, crack)
            lanterns(p, f.t, .3 if calm else 1.)
            folk(p, people, t=f.t)


def hero(f, t):
    f.view(0, 2.6, 43)
    tempest(f, max(0, math.sin(t * 2.6 + 1.2)) ** 14)
    f.shake(5)
    waves(f, 3.6, 1.0, ('#3f6a70', '#10282f'), a=1., phase=2)
    roll = 7 + 2.0 * math.sin(t * 1.6)
    hold(f, .75, 1., roll, ((0, -8.8), (1, -6.6), (7, 6.6), (4, 8.8)))
    with f.world() as p:
        with p.at(0, 0, roll):
            a, b, yb = screw(p, 0, LOWDECK, BEAM - .75, 60 + 60 * t, .75)
            for x, fc, n in ((-3.9, 1, 2), (3.9, -1, 0)):
                pilgrim(p, x, LOWDECK, n, 4.8, fc, .3, .40, -10 * fc)
    waves(f, -4.6, 1.3, ('#2a5a64', '#081a20'), a=.86)
    rainfall(f)


def globe(f, x, y, r, lat=44., lon=-38.):
    """The real Earth with the Atlantic in front. Returns a function from latitude and longitude to the screen."""
    f._bake()
    f.s.world('earth', x, y, r, 0., lon=.5 + lon / 360, lat=math.radians(lat), light=(-.3, .4, .9), spin=.13)
    a0 = math.radians(lat)

    def at(la, lo):
        la, d = math.radians(la), math.radians(lo - lon)
        y2, x2, z2 = math.sin(la), math.cos(la) * math.sin(d), math.cos(la) * math.cos(d)
        return x + r * x2, y - r * (y2 * math.cos(a0) - z2 * math.sin(a0))
    return at


def draw(f):
    i = f.i
    if i in (0, 14):
        now = f.t
        if i == 14:
            f.t = now - f.total
        hero(f, f.t)
        f.bloom(.4, 190)
        f.t = now
        if i == 0:
            f.big(0, 'SAVED BY', 290, 160, WHITE, delay=-.3)
            f.big(0, 'A SCREW', 495, 210, GOLD, 'THE MAYFLOWER, 1620', delay=-.3)
    elif i == 1:
        cx, cy, z = f.track([(1, (8, 34, 8.4)), ((1, .9), (3, 25, 10.2))], 1.2)
        f.view(cx, cy, z)
        f.sky(FAIR)
        f.puffs(0, 78, 22, 8, 130, 15, '#ffffff', .5, .04, seed=3)
        waves(f, .8, .5, ('#3f93a8', '#0c3a50'), a=1., phase=2)
        roll, bob = 1.6 * math.sin(f.t * 1.2), .5 * math.sin(f.t * 1.5)
        peel = f.k(1, .5, 1.1)
        f.art(side(True), 0, bob, roll)
        if peel < 1:
            f.art(side(False), 0, bob, roll, keep=(mix(-58, 74, peel), None))
        waves(f, -5.6, .6, ('#2a7f98', '#0a2c3e'), a=.72)
        f.bloom(.35, 200)
        f.hud('SEPTEMBER 1620', f'{int(102 * eo(cl(f.since(1, .4) / 1.5)))}', 'PASSENGERS BELOW DECK')
    elif i == 2:
        f.view(0, 3.6, mix(50, 72, f.k(2, 0, .9)))
        f.sky(FAIR)
        waves(f, 1.5, .6, ('#3f93a8', '#0c3a50'), a=1.)
        f.art(slice_(), 0, 0, 1.2 * math.sin(f.t * 1.2))
        with f.world() as p:
            with p.at(0, 0, 1.2 * math.sin(f.t * 1.2)):
                p.box(-.7, 8.2, .7, 60, '#7a5230', edge='#3a2412', ew=.08)
                beam(p, 0, 0)
                lanterns(p, f.t, .3)
                for n, x in enumerate((-6.2, -4.9, -1.9, 2.2, 3.7, 6.3)):
                    pilgrim(p, x, LOWDECK, n, 4.8, 1 if n % 2 else -1, arms=.15 + .15 * math.sin(f.t * 2 + n))
                with p.at(.2, LOWDECK, 0):                         # a tall man has to bend his head
                    p.line([(0, .1), (0, 2.7)], '#3a3f4c', .55)
                    p.line([(0, 2.7), (.5, 4.5)], '#3a3f4c', 1.1)
                    p.disc(1.25, 4.95, .46, '#d9b48a')
                    p.line([(.5, 4.2), (.9, 2.6)], '#3a3f4c', .36)
                p.box(-9.4, LOWDECK, -7.6, 2.2, '#6a4a30', edge='#2a180c', ew=.07)
                p.box(7.7, LOWDECK, 9.6, 2.6, '#6a4a30', edge='#2a180c', ew=.07)
        waves(f, -6.5, .5, ('#2a7f98', '#0a2c3e'), a=.6)
        f.bloom(.35, 200)
        k = f.k(2, .8, .35)
        f.arrow((-3.4, 3.8), (-3.4, 1.05), GOLD, 15, k)
        f.arrow((-3.4, 3.8), (-3.4, 6.45), GOLD, 15, k)
        f.big(2, '5 FEET', 300, 230, GOLD, 'FLOOR TO CEILING', .8)
    elif i == 3:
        u = f.since(3)
        z_ = max(0, math.sin(f.t * 2.9)) ** 16
        f.view(2, 27, 10)
        tempest(f, z_)
        f.shake(4)
        waves(f, 2, 2.6, ('#3f6a70', '#10282f'), a=1., phase=1.5)
        roll, bob = 9 * math.sin(f.t * 1.5), 3 * math.sin(f.t * 1.5 + 1)
        k = f.k(3, 1.5, .7)
        if k < 1:
            f.art(side(False, True), 0, bob, roll, a=1)
        if k > 0:
            f.art(side(False, False), 0, bob, roll, a=k, tone=(.8, .86, .95))
        waves(f, -3.4, 2.8, ('#2a5a64', '#081a20'), a=.95)
        if z_ > .2:
            f.s.poly([(820, 0), (760, 230), (812, 236), (720, 470), (856, 200), (800, 196), (862, 0)], (.95, .97, 1), z_)
        rainfall(f, 220)
        f.bloom(.4, 195)
        f.big(3, 'NO SAILS', 300, 190, SKY, delay=1.7)
    elif i == 4:
        u = f.since(4)
        f.view(4, 6, 38)
        tempest(f, max(0, math.sin(f.t * 2.2)) ** 18)
        roll = 5 * math.sin(f.t * 1.5)
        waves(f, 1.5, 1.1, ('#3f6a70', '#10282f'), a=1., phase=1.5)
        with f.world() as p:
            with p.at(-14, 0, roll):                              # the side of the ship, close
                q = [(-10, -14), (8.5, -14), (11, -6), (12, 0), (11.4, 8), (10.6, 13), (-10, 13)]
                p.poly(q, p.shade(0, 13, 0, -10, [(0, '#a8703c'), (1, '#4a2c18')]), edge='#e6bf86', ew=.2)
                for y in np.arange(-12, 13, 1.2):
                    p.line([(-10, y), (11, y + .1)], '#3a2412', .10, .8)
                p.box(-10, 12.6, 11, 13.5, '#c99a5a', edge='#3a2412', ew=.1)
                for x in (2.5, 6, 8.8):
                    pilgrim(p, x, 11.2, int(x * 2), 5.6, 1, arms=.6 + .2 * math.sin(f.t * 5 + x))
        grab = f.k(4, 1.15, .2)
        fall = cl(u / .8)
        mx, my = mix(-3, 7.6, eo(fall)), mix(16, -.6, fall ** 1.7) + (1.0 * math.sin(f.t * 1.9) if fall == 1 else 0)
        pull = f.k(4, 1.7, 1.2)
        mx, my = mx - 3.4 * pull, my + 2.6 * pull
        with f.world() as p:
            end = (mx + .5, my + 4.4) if grab > 0 else (6 + math.sin(f.t * 2), 2 + math.sin(f.t * 3))
            p.line([(-6, 40), (mix(-1, 1.5, .5), 18), end], '#d9b87a', .30)
            with p.at(mx, my, mix(150 * fall, 0, grab)):
                p.person(0, 0, 5.8, '#7a2f2a', step=.6 * math.sin(f.t * 8), arms=1.0 if grab else .7)
                p.disc(0, 5.36, .5, '#d9b48a')
        waves(f, -.2, 1.2, ('#2a5a64', '#081a20'), a=.93)
        f.burst(7.6, .4, f.q[4][0] + .78, 46, 22, '#e8f7ff', .3, 1.0, seed=3, gravity=36)
        rainfall(f, 200)
        f.bloom(.4, 195)
        f.big(4, 'JOHN HOWLAND', 300, 150, GOLD, 'HE LIVED', 1.4)
    elif i in (5, 6):
        t0 = f.q[5][1] - .45
        u = f.t - t0
        go = 1 if u > 0 else 0
        sag = (.35 * eo(u / .15) + .75 * ss((u - .3) / 2.4)) * go
        cy, z = f.track([(5, (2.0, 40)), ((5, .3), (5.2, 58)), (6, (6.0, 84))], 1.2)
        f.view(0, cy, z)
        f.shake(16 * max(0, 1 - u / .7) if go else 3)
        tempest(f)
        waves(f, 3, 1.0, ('#3f6a70', '#10282f'), a=1., phase=2)
        roll = 4 * math.sin(f.t * 1.5) * (1 - .6 * f.k(6))
        hold(f, sag, cl(u / .12) * go, roll, ((0, -8.4), (1, -6.0), (2, -3.6), (3, 3.4), (4, 5.8), (7, 8.4)))
        with f.world() as p:
            with p.at(0, 0, roll):
                if go:
                    for n in range(16):                            # water through the open deck
                        v = (n * .137 + f.t * 1.5) % 1
                        x = -2.2 + (n * 37 % 45) / 10
                        p.line([(x, 6.3 - sag - 5.2 * v), (x, 5.7 - sag - 5.2 * v)], '#a9dcea', .06, .85)
        f.burst(0, 6.6, t0, 50, 9, '#e6bf86', .13, 1.1, seed=4, up=False, gravity=14)
        f.veil('#ffffff', .75 * max(0, 1 - abs(u) * 7))
        f.bloom(.35, 200)
        if i == 5:
            f.big(5, 'CRACK', 330, 280, RED, delay=f.q[5][1] - .45 - f.q[5][0])
        else:
            k = f.k(6, .5, .3)
            for x in (-3.0, 0, 3.0):
                f.arrow((x, 10.6), (x, 8.7 - sag * (1 - abs(x) / 9.8)), RED, 18, k)
            f.big(6, 'MAIN BEAM', 260, 160, WHITE, delay=.4)
    elif i == 7:
        f.view(0, 0, 10)
        f.sky([(-100, '#050810'), (100, '#0a1424')], 0)
        at = globe(f, 540, 900, 880, 40.)
        c = f.s.c
        route = [at(mix(50.4, 42.0, k) + 3.2 * math.sin(math.pi * k), mix(-4.1, -70.0, k)) for k in np.linspace(0, 1, 40)]
        half = route[:23]
        for pts, tone, dash, w in ((route[22:], (1, 1, 1), [6, 22], 9), (half, GOLD, [], 11)):
            c.new_path()
            for q in pts:
                c.line_to(*q)
            c.set_line_cap(1)
            c.set_dash(dash)
            c.set_source_rgba(*tone, .95)
            c.set_line_width(w)
            c.stroke()
            c.set_dash([])
        sx, sy = half[-1]
        f._bake()
        z = .0
        f.view(-(sx - 540) / 3.1, (sy - 40 - f.mid) / 3.1, 3.1)
        f.art(side(False), 0, 0, 3 * math.sin(f.t * 2))
        for text, q, dx, al in (('ENGLAND', at(50.4, -4.1), -30, 'r'), ('AMERICA', at(42.0, -70.0), 24, 'l')):
            f.s.dot(q[0], q[1], 17, (.02, .02, .05))
            f.s.dot(q[0], q[1], 12, GOLD)
            f.s.text(text, q[0] + dx * (0 if al == 'r' else 0) + (30 if al == 'r' else 0), q[1] + 74, 64, WHITE, 1, align=al if al == 'l' else 'r')
        k = f.k(7, .1, .4)
        c = f.s.c                                                  # the ship went in between: take the new canvas
        c.set_line_cap(1)
        for w, tone in ((44, (.02, .02, .05)), (26, RED)):          # back again?
            c.new_path()
            n = int(4 + 34 * k)
            pts = [(mix(sx + 40, at(50.4, -4.1)[0] - 20, v), mix(sy - 90, at(50.4, -4.1)[1] - 50, v) - 230 * math.sin(math.pi * v)) for v in np.linspace(0, 1, 40)][:n]
            for q in pts:
                c.line_to(*q)
            c.set_source_rgba(*tone, k)
            c.set_line_width(w)
            c.stroke()
            if n > 34:
                (x0, y0), (x1, y1) = pts[-4], pts[-1]
                an = math.atan2(y1 - y0, x1 - x0)
                e = 78 + (18 if w == 44 else 0)
                f.s.poly([(x1 + e * .55 * math.cos(an), y1 + e * .55 * math.sin(an)), (x1 - e * math.cos(an - .55), y1 - e * math.sin(an - .55)), (x1 - e * math.cos(an + .55), y1 - e * math.sin(an + .55))], tone, k)
        f.bloom(.25, 215)
        f.big(7, 'TURN BACK?', 300, 190, RED, delay=.1)
    elif i == 8:
        u = f.since(8)
        k = eo(f.k(8, .75, .7))
        f.view(0, 0, 92)
        f.sky([(-12, '#0d0805'), (0, '#3a2414'), (12, '#150d08')])
        with f.world() as p:
            for x in np.arange(-7, 7, 1.4):
                p.line([(x, -4.2), (x, 12)], '#24160c', .10)
            p.lamp(0, 1, 9, (1, .76, .4), .55 + .25 * k)
            for x, y, r_ in ((-4.9, -2.5, 1.5), (4.8, -2.5, 1.5), (-5.4, .4, 1.4), (5.3, .5, 1.4)):
                p.disc(x, y, r_, '#8a5a32', edge='#2a180c', ew=.14)
                p.disc(x, y, r_ * .66, None, edge='#3a2412', ew=.08)
            p.box(-8, -4.6, 8, -4.0, LIGHTWOOD, edge='#3a2412', ew=.06)
            p.box(-8, -16, 8, -4.6, '#1a100a')
            if k > 0:
                for n in range(18):
                    a = n * math.pi / 9 + u * .35
                    p.poly([(0, -.2), (9.5 * math.cos(a - .06), -.2 + 9.5 * math.sin(a - .06)), (9.5 * math.cos(a + .06), -.2 + 9.5 * math.sin(a + .06))], '#ffd27a', .13 * k)
            with p.at(0, -4.0, 0, .98):
                screw(p, 0, 0, 7.4, 40 + 50 * u, .5 * k)
            if k < 1:                                              # the cloth comes off
                with p.at(-7 * k, -4 + 3.0 * k, 26 * k):
                    p.poly([(-2.8, 0), (2.8, 0), (1.9, 2.4), (1.5, 6.6), (.9, 7.8), (-.9, 7.8), (-1.5, 6.6), (-1.9, 2.4)], p.shade(-2, 0, 2, 0, [(0, '#b8a884'), (.5, '#e6dcc0'), (1, '#9a8a68')]), 1 - k ** 3, edge='#6a5a40', ew=.08)
                    for x in (-1, .1, 1.1):
                        p.line([(x, 7.2), (x * 1.6, .4)], '#8a7a5a', .08, 1 - k)
            pilgrim(p, -3.6 - .6 * k, -4.0, 2, 5.0, 1, 0, .55 - .2 * k)
            pilgrim(p, 3.9, -4.0, 1, 4.9, -1, 0, .1 + .75 * k)
        f.bloom(.4, 190)
        f.big(8, 'THE SCREW', 290, 190, GOLD, delay=.95)
    elif i == 9:
        f.view(0, 0, 54)
        f.sky([(-20, '#22303a'), (0, '#4a5f6a'), (18, '#26343f')])
        b = f.k(9, 1.25, .35)
        with f.world() as p:
            p.lamp(-5, 2, 9, (1, .85, .55), .4)
            p.lamp(5, 2, 9, (1, .85, .55), .4 * b)
            p.box(-20, -6.2, 20, -5.8, LIGHTWOOD)
            p.box(-20, -22, 20, -6.2, '#1a242b')
            # a printing press
            for x in (-7.6, -2.6):
                p.box(x - .45, -5.8, x + .45, 5.4, WOOD, edge='#2a180c', ew=.08)
            p.box(-8.4, 4.4, -1.8, 5.6, WOOD, edge='#2a180c', ew=.08)
            p.box(-8.1, -.2, -2.1, .5, WOOD, edge='#2a180c', ew=.08)
            q = .35 * math.sin(f.t * 4)
            with p.at(-5.1, 0):
                p.box(-.4, .5 - 1.6, .4, 4.4, p.shade(-.4, 0, .4, 0, [(0, '#ffe2a0'), (1, '#a8762a')]), edge='#3a2412', ew=.06)
                for y in np.arange(.8, 4.4, .42):
                    p.line([(-.46, y + q * .3), (.46, y + .2 + q * .3)], '#5a3a14', .10)
                p.box(-1.9, -1.8 + q, 1.9, -1.1 + q, '#5c666e', edge='#1c2226', ew=.07)
                p.line([(0, 2.4), (3.0 * math.cos(f.t * 2), 2.5)], '#d9b87a', .26)
            p.box(-9.0, -3.0, -1.2, -2.3, DARKWOOD, edge='#2a180c', ew=.08)
            p.box(-7.2, -2.3, -3.0, -2.05, '#f7efd8')
            for x in (-8.2, -2.0):
                p.box(x - .3, -5.8, x + .3, -3.0, DARKWOOD)
            # a house frame going up on a jack
            lift = 1.1 * ss(.5 + .5 * math.sin(f.t * 2)) * b
            for x in (2.0, 8.4):
                p.box(x - .3, -5.8, x + .3, .6, '#c99a5a', b, edge='#2a180c', ew=.07)
            y = .6 + lift
            p.poly([(1.2, y), (9.2, y), (9.2, y + .7), (1.2, y + .7)], '#c99a5a', b, edge='#2a180c', ew=.07)
            p.line([(1.4, y + .7), (5.2, y + 4.2), (9.0, y + .7)], '#c99a5a', .5, b)
            p.line([(5.2, y + .7), (5.2, y + 4.0)], '#c99a5a', .4, b)
            if b > .05:
                screw(p, 5.2, -5.8, y, 90 * f.t, 0)
        f.bloom(.3, 210)
        f.s.text('PRESS?', *[v + d for v, d in zip(f.px(-5.1, 7.0), (0, 0))], 120, GOLD, f.k(9, .15, .2), fit=460)
        f.s.text('HOUSES?', *f.px(5.1, 7.0), 120, GOLD, b, fit=460)
        f.s.text('?', 540, 390, 230, WHITE, f.k(9, 2.4, .2))
    elif i in (10, 11):
        work = cl(f.since(10, .75) / max(1., f.q[10][1] - f.q[10][0] - .5))
        up = ss(cl(f.since(11, -.1) / 1.1))
        sag = 1.1 - .25 * work - .85 * up
        cy, z = f.track([(10, (3.9, 78)), (11, (4.6, 62))], .9)
        f.view(0, cy, z)
        tempest(f)
        waves(f, 3, 1.0, ('#3f6a70', '#10282f'), a=1., phase=2)
        roll = 2.5 * math.sin(f.t * 1.4)
        post = f.k(11, 1.6, .35)
        hold(f, max(0, sag), 1. - .75 * up, roll, ((1, -8.6), (3, 8.6)) if i == 10 else ((0, -8.2), (1, -6.4), (4, 6.4), (3, 8.4)))
        spin = 700 * work + 900 * up
        with f.world() as p:
            with p.at(0, 0, roll):
                sx = -2.2 * post
                a, b, yb = screw(p, sx, LOWDECK, BEAM - max(0, sag) * (1 - .2 * post), 60 + spin, .55)
                if i == 10 or post < .3:
                    s_ = .5 * math.sin(math.radians(spin))
                    for x, fc, n in ((-4.0 - s_, 1, 2), (4.0 + s_, -1, 0)):
                        pilgrim(p, x, LOWDECK, n, 4.8, fc, .4 * math.sin(f.t * 6), .40, -12 * fc)
                if post > 0:                                     # the post slides in
                    x = mix(6, 1.0, post)
                    p.box(x - .62, LOWDECK, x + .62, BEAM - max(0, sag) * .9, p.shade(x - .62, 0, x + .62, 0, [(0, '#ffdf9a'), (.5, '#d09a58'), (1, '#8a5a2e')]), edge='#3a2412', ew=.10)
                    p.box(x - 1.1, LOWDECK, x + 1.1, LOWDECK + .35, WOOD, edge='#3a2412', ew=.07)
                    p.box(x - 1.2, BEAM - .4 - max(0, sag) * .9, x + 1.2, BEAM - max(0, sag) * .9, WOOD, edge='#3a2412', ew=.07)
                    pilgrim(p, x + 2.6, LOWDECK, 6, 4.8, -1, 0, .45, 8)
        f.bloom(.35, 195)
        if i == 10:
            f.big(10, 'TURN', 280, 230, GOLD, delay=1.35)
        else:
            k = f.k(11, .0, .2) * (1 - post)
            for x in (-3.4, 3.4):
                f.arrow((x, 9.0), (x, 11.4), (.45, 1, .62), 24, k)
            f.big(11, 'BACK IN PLACE', 260, 150, (.45, 1, .62), delay=.7)
    elif i == 12:
        u = f.since(12)
        f.view(2, 34, 9.6)
        f.sky(DAWN)
        with f.world() as p:
            p.lamp(-30, 6, 80, (1, .86, .6), .8)
            p.disc(-30, 9, 5, '#fff3cf')
            p.poly([(18, -2), (24, 4), (34, 8), (44, 7), (54, 11), (66, 9), (80, 12), (80, -2)], '#6f7f5c')
            for k in range(26):
                x = 28 + k * 1.6
                p.poly([(x, 7), (x + 1.4, 7), (x + .7, 13 + 3 * (k * 7 % 4) * .7)], '#3f5a44')
            p.poly([(6, -3), (16, -.6), (26, 3.4), (46, 5.4), (80, 6), (80, -8), (6, -8)], '#f0d9a4')
        waves(f, .4, .4, ('#4f8a98', '#123040'), a=1., phase=2)
        f.art(side(False, True), mix(-34, -17, eo(cl(u / 2.6))), .5 * math.sin(f.t * 1.4), 1.2 * math.sin(f.t * 1.1), .86)
        with f.world() as p:
            p.poly([(24, -5), (32, -2.4), (44, -.6), (80, .2), (80, -5)], '#d9bd84')
            for k in range(18):
                p.line([(30 + k * 2.6, -2 + k * .1), (30.6 + k * 2.6, .4 + k * .1 + .4 * math.sin(f.t * 2 + k))], '#7f8f52', .28)
        waves(f, -4.4, .5, ('#3a6f80', '#0e2a38'), a=1., reach=70)
        for k in range(5):                                         # gulls
            x, y = f.px(-10 + 9 * k + 4 * u, 62 + 5 * math.sin(k * 2 + f.t))
            c = f.s.c
            c.set_source_rgba(1, 1, 1, .95)
            c.set_line_width(6)
            c.move_to(x - 30, y - 12 * math.sin(f.t * 6 + k))
            c.curve_to(x - 12, y - 16, x - 6, y - 4, x, y)
            c.curve_to(x + 6, y - 4, x + 12, y - 16, x + 30, y - 12 * math.sin(f.t * 6 + k))
            c.stroke()
        f.bloom(.4, 200)
        f.hud('CAPE COD, 1620', f'DAY {int(mix(1, 66, eo(cl(u / 1.5))))}')
    else:
        u = f.since(13)
        f.view(0, 0, 10)
        f.sky([(-100, '#0c1626'), (0, '#1c3352'), (100, '#0c1626')])
        f.s.glow(540, 520, 520, (1, .8, .45), .35)
        grown = cl(u / 2.4)
        n = int(6 + 1700 * grown ** 2)
        r = np.random.default_rng(5)
        rows = []
        c = f.s.c
        with f.world() as p:
            k = 0
            row = 0
            while k < n and row < 30:                                 # every row holds more people than the one above
                y = 14 - row * 2.75 - .035 * row * row
                m = min(40, 6 + row * 3)
                gap = 104 / max(m, 14)
                for j in range(m):
                    if k >= n:
                        break
                    x = (j - (m - 1) / 2) * gap
                    tone = (GOLD, '#f2ede0', '#7fb4d9', '#e6a184', '#a9d9a0')[(k * 7 + row) % 5]
                    p.person(x, y - 5, 2.6, tone, arms=.2 + .6 * (((k * 13) % 7) == 0), face=1 if k % 2 else -1)
                    k += 1
                row += 1
        f._bake()
        f.view(0, -30, 5.2)
        f.art(side(False), -5, 48 + .6 * math.sin(f.t * 2), 2 * math.sin(f.t * 1.6))
        f.bloom(.3, 210)

        f.big(13, '35 MILLION', 1190, 190, GOLD, 'DESCENDANTS TODAY, AT MOST', 1.2, back=True)


def cover(f):
    f.t = .5
    f.view(0, 2.4, 52, 1010)
    tempest(f)
    waves(f, 3.6, 1.0, ('#3f6a70', '#10282f'), a=1., phase=2)
    hold(f, .8, 1., 7, ((1, -7.6), (3, 7.6)))
    with f.world() as p:
        with p.at(0, 0, 7):
            screw(p, 0, LOWDECK, BEAM - .8, 20, 1.)
            for x, fc, n in ((-3.8, 1, 2), (3.8, -1, 0)):
                pilgrim(p, x, LOWDECK, n, 4.8, fc, .3, .40, -10 * fc)
    waves(f, -6.2, 1.2, ('#2a5a64', '#081a20'), a=.9)
    rainfall(f)
    f.bloom(.4, 190)
    f.s.text('SAVED BY', 540, 370, 200, WHITE, outline=.07, fit=960)
    f.s.text('A SCREW', 540, 1700, 270, GOLD, outline=.07, fit=1000)


def sound(m):
    m.score('deep', 0, m.at(1), 1)
    m.score('earth', m.at(1), m.at(3), .7)
    m.score('fire', m.at(3), m.at(7), 1)
    m.score('deep', m.at(7), m.at(8) + .6, .2)
    m.score('earth', m.at(8) + .6, m.at(12), .9)
    m.score('earth', m.at(12), m.seconds, .5)
    m.fx(m.groan(2.2, 70, 48), 0, 1.1)
    m.fx(m.rush(m.at(1), 200, 1800), 0, .5)
    m.fx(m.boom(1.6, 40), .05, .8)
    m.fx(m.whoosh(1.0, 250, 4200), m.at(1) + .5, .5)
    m.fx(m.crowd(2.4), m.at(1) + .8, .35)
    m.fx(m.knock(150), m.at(2) + .85, .8)
    m.fx(m.groan(1.2, 90, 74), m.at(2) + .3, .5)
    m.fx(m.rush(m.at(7) - m.at(3), 200, 2600), m.at(3), .6)
    m.fx(m.explosion(3), m.at(3) + .25, .8)
    m.fx(m.whoosh(1.2, 300, 5000, False), m.at(3) + 1.5, .5)
    m.fx(m.whoosh(.8, 300, 3000, False), m.at(4), .6)
    m.fx(m.rush(1.2, 500, 6000), m.at(4) + .78, .9)
    m.fx(m.groan(.8, 120, 160), m.at(4) + 1.2, .5)
    snap = m.q[5][1] - .45
    m.fx(m.crack(), snap, 1.6)
    m.fx(m.explosion(2.4), snap, .9)
    m.fx(m.groan(2.6, 66, 40), m.at(6), 1.3)
    m.fx(m.boom(1.6, 38), m.at(6) + .5, .7)
    m.fx(m.boom(1.8, 34), m.at(7) + .25, .8)
    m.fx(m.whoosh(1.0, 300, 3000), m.at(7) + .35, .4, .4)
    m.fx(m.whoosh(.7, 500, 5000), m.at(8) + .75, .6)
    m.fx(m.clank(330), m.at(8) + 1.0, .8)
    m.fx(m.ping(76, 2), m.at(8) + 1.0, .5)
    m.fx(m.knock(170), m.at(9) + .15, .7, -.5)
    m.fx(m.knock(210), m.at(9) + 1.3, .7, .5)
    m.fx(m.ping(66), m.at(9) + 2.4, .4)
    for n in range(8):
        m.fx(m.clank(240 + 12 * n), m.at(10) + .75 + n * .19, .35, (n % 2 - .5) * .7)
    m.fx(m.groan(2.0, 46, 80), m.at(10) + .7, 1.0)
    m.fx(m.boom(1.6, 46), m.at(11) + .9, 1.0)
    m.fx(m.knock(110), m.at(11) + 1.95, 1.0)
    m.fx(m.rush(m.at(13) - m.at(12), 300, 2400), m.at(12), .22)
    m.fx(m.bell(2.2, 660), m.at(12) + .6, .4)
    for n in range(14):
        m.fx(m.ping(60 + 2 * n, .5), m.at(13) + .1 + n * .15, .25, n / 7 - 1)
    m.fx(m.crowd(2.6), m.at(13) + .6, .5)
