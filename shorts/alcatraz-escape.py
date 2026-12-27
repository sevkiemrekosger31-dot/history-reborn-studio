"""The 1962 escape from Alcatraz as one tall cutaway. Units are feet, y = 0 is the floor of the cell house."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, cl, eo, mix, ss

ID = 'alcatraz-escape'
TOPIC = 'Escape from Alcatraz'
TITLE = 'They Escaped Alcatraz on a Raft Made of Raincoats'
ABOUT = ('June 11, 1962. Three men vanish from the most secure prison in America. This cutaway follows their route: a hole behind the sink, '
         'a corridor nobody watched, a secret workshop on top of the cells, and a raft built from more than 50 raincoats. Distances are simplified.')
TAGS = ['Alcatraz', 'Prison Escape', 'FBI', 'Unsolved Mystery', 'American History']
SOURCES = [
    ('Drill from a vacuum cleaner motor, unguarded corridor, workshop, 50+ raincoats, 6x14 foot raft, smokestack, fence, case closed December 31, 1979', 'https://www.fbi.gov/history/famous-cases/alcatraz-escape'),
    ('Sharpened spoons, dummy heads with real hair', 'https://www.history.com/articles/escape-from-alcatraz-june-11-1962'),
    ('A successful escape has never been confirmed', 'https://www.nps.gov/museum/exhibits/alca/escapes.html'),
]
LINES = [
    ('*Three men* left Alcatraz|on a raft made of *raincoats.*', None, .30),
    ('It started in the cell,|with this little *vent.*', None, .28),
    ('They dug around it|with *spoons...*', None, .16),
    ('and a drill made|from a *vacuum cleaner.*', None, .30),
    ('Behind the wall:|a corridor *nobody guarded.*', None, .28),
    ('They climbed the pipes...|to a *secret workshop.*', None, .28),
    ('There they turned *50 raincoats*|into a raft.', 'There they turned fifty raincoats into a raft.', .28),
    ('In their beds?|*Fake heads.* With real hair.', None, .30),
    ('June 11, 1962.|Out through the *roof.*', 'June eleventh, nineteen sixty-two. Out through the roof.', .28),
    ('Down a *smokestack.*|Over the *fence.*', None, .28),
    ('And into the *dark water.*', None, .28),
    ('The FBI searched|for *seventeen years.*', None, .26),
    ('Did they make it?|*Nobody knows.*', None, .28),
    ('But one night...', None, .08),
]
WALL, PIPE = '#8f9a94', '#6f7f86'
CX0, CX1, CORR = 4, 13, 17.2                                  # one cell and the corridor behind it
TOPB, CEIL = 24, 34                                           # top of the cell block, ceiling


def cell(p, x0, x1, y, back, lit=True, night=False):
    """One cell from the side. `back` is the side with the vent: 1 right, -1 left."""
    p.box(x0, y, x1, y + 7.4, p.shade(0, y + 7.4, 0, y, [(0, '#a9b8a8'), (.45, '#a9b8a8'), (.46, '#5f7a70'), (1, '#43584f')]))
    if not night:
        p.lamp((x0 + x1) / 2, y + 6.6, 8, (1, .88, .60), .75)
    front = x0 if back > 0 else x1
    bx = x0 + .8 if back > 0 else x1 - 6.8
    p.box(bx, y + 1.3, bx + 6, y + 1.7, '#5a636a')            # bed
    p.box(bx, y + 1.7, bx + 6, y + 2.2, '#cfd3cf')
    p.line([(bx + .3, y), (bx + .3, y + 1.4)], '#5a636a', .16)
    p.line([(bx + 5.7, y), (bx + 5.7, y + 1.4)], '#5a636a', .16)
    w = x1 if back > 0 else x0
    p.box(w - 1.5 * back, y + 2.6, w, y + 3.0, '#e9ece8')      # sink above the vent
    p.box(min(w - .16 * back, w), y + .4, max(w - .16 * back, w), y + 1.5, '#2a3230')
    p.line([(w - 2.4 * back, y + 4.6), (w, y + 4.6)], '#7a5a3a', .16)
    p.box(min(w - 2.2 * back, w - 1.0 * back), y + 4.7, max(w - 2.2 * back, w - 1.0 * back), y + 5.6, '#8a3a30')
    for k in np.linspace(0, 7.4, 2):
        p.line([(front - .2, y + k), (front + .2, y + k)], '#2f3a3a', .3)
    for q in (-.18, .18):
        p.line([(front + q, y), (front + q, y + 7.4)], '#2f3a3a', .14)


@functools.lru_cache(None)
def block(hole=False):
    def paint(p):
        p.box(-30, -10, 60, 0, '#4a4640')
        p.box(-30, 0, 60, CEIL, '#1d2426')
        for y in (0, 8, 16):
            for x0, x1, b in ((CX0, CX1, 1), (CORR, CORR + 9, -1)):
                cell(p, x0, x1, y, b)
                p.box(x0, y + 7.4, x1, y + 8, WALL)
            p.box(0, y - .5, CX0, y, WALL) if y else None      # gallery
            p.box(CORR + 9, y - .5, CORR + 13, y, WALL) if y else None
            for x in ((.2, 3.6), (CORR + 9.4, CORR + 12.8)):
                if y:
                    p.line([(x[0], y + 3), (x[1], y + 3)], '#7f8a86', .14)
        p.box(CX1, 0, CORR, TOPB, '#141a1c')                   # the corridor
        for y in np.arange(1.5, 24, 4):
            p.line([(CX1 + .5, y), (CORR - .5, y)], PIPE, .22)
        for x, w in ((CX1 + .8, .30), (CX1 + 1.5, .22), (CORR - .9, .42)):
            p.line([(x, 0), (x, 27)], PIPE, w)
        p.lamp(15.2, 12, 5, (1, .8, .5), .20)
        for x in (CX1, CORR):
            p.box(x - .35, 0, x + .35, TOPB, WALL)
        if hole:
            p.box(CX1 - .4, 8.3, CX1 + .4, 9.9, '#141a1c')
        p.box(CX0 - 4, TOPB - .6, CORR + 13, TOPB, WALL)
        p.box(12, TOPB, 16.6, TOPB + .1, '#141a1c')
        for x in np.arange(1, CORR + 13, .9):                  # mesh around the top
            p.line([(x, TOPB), (x, TOPB + 6)], '#5a6664', .06, .8)
        p.box(-30, CEIL, 60, CEIL + 1.4, WALL)
        p.box(17.6, CEIL - .1, 21.4, CEIL + 1.5, '#141a1c')    # ventilator shaft
        p.box(17.1, CEIL - 4, 17.6, CEIL + 4, '#7f8a86')
        p.box(21.4, CEIL - 4, 21.9, CEIL + 4, '#7f8a86')
        p.poly([(16.2, CEIL + 4), (22.8, CEIL + 4), (19.5, CEIL + 6)], '#7f8a86')
        for x in (-24, 42):                                    # tall barred windows
            p.box(x, 6, x + 9, 28, '#141f38')
            for q in np.arange(0, 9.1, 1.1):
                p.line([(x + q, 6), (x + q, 28)], '#4a5656', .16)
            for q in range(6, 29, 4):
                p.line([(x, q), (x + 9, q)], '#4a5656', .16)
        for x in (-6, 38):
            p.lamp(x, CEIL - 3, 13, (1, .88, .6), .45)
            p.box(x - 1.4, CEIL - 2.6, x + 1.4, CEIL - 2.1, '#ffe6a8')
    return Art(-30, -10, 60, CEIL + 7, 22, paint, grain=.05)


def inmate(p, x, y, **k):
    p.person(x, y, 5.8, '#7fa8c9', **k)


def kneel(p, hx, hy):
    """One of them on his knees, working at (hx, hy)."""
    tone = '#7fa8c9'
    p.line([(8.1, 8.25), (9.7, 8.3), (8.7, 9.8)], tone, .62)
    p.line([(8.7, 9.8), (9.5, 11.5)], tone, 1.25)
    p.disc(10.0, 12.35, .46, tone)
    p.line([(9.6, 11.5), (10.3, 10.2), (hx, hy)], tone, .40)
    p.disc(hx, hy, .24, '#d9b08c')


def head(p, x, y, r, fake=True):
    """A dummy head on a pillow, side view, facing up."""
    p.disc(x, y, r, '#d9b08c' if fake else '#c99a78')
    p.poly([(x - .3 * r, y + .8 * r), (x + .05 * r, y + 1.35 * r), (x + .35 * r, y + .85 * r)], '#d9b08c')
    for k in range(16):
        a = 2.5 + k * .13
        p.line([(x + .75 * r * math.cos(a), y + .75 * r * math.sin(a)), (x + 1.18 * r * math.cos(a + .1), y + 1.15 * r * math.sin(a + .1))], '#3a2416', .16 * r)
    p.line([(x + .1 * r, y + .62 * r), (x + .42 * r, y + .70 * r)], '#4a2a1c', .09 * r)
    p.line([(x + .62 * r, y + .18 * r), (x + .72 * r, y + .44 * r)], '#a0523c', .12 * r)
    p.poly([(x - .1 * r, y - .2 * r), (x + .25 * r, y - .55 * r), (x - .15 * r, y - .6 * r)], '#c69a72')


def nightsky(f):
    f.sky([(-300, '#02060c'), (-50, '#06121f'), (0, '#1a2a44'), (90, '#0d1730'), (380, '#050a1a')], .9)
    with f.world() as p:
        p.disc(-120, 200, 13, '#f2eedd')
        p.lamp(-120, 200, 60, (.8, .85, 1), .35)


def city(p, y, k=1.):
    """San Francisco far away."""
    r = np.random.default_rng(12)
    for n in range(46):
        x, h = -330 + n * 15 + 5 * r.random(), 7 + 26 * r.random() ** 2
        p.box(x, y, x + 11, y + h, '#10192e')
        for a, b in r.random((6, 2)):
            p.box(x + 1 + 8 * a, y + 1 + (h - 3) * b, x + 2.1 + 8 * a, y + 2 + (h - 3) * b, '#ffd58a', k)


def rock(p, x, y, s=1.):
    """The island with its prison and lighthouse."""
    with p.at(x, y, 0, s):
        p.poly([(-95, 0), (-86, 14), (-70, 22), (-52, 34), (56, 36), (74, 22), (90, 12), (98, 0)], '#1c2320')
        for k in range(30):
            q = -84 + k * 6
            p.line([(q, 2), (q + 5, 10 + 6 * math.sin(k))], '#2c3631', 1)
        p.box(-46, 34, 42, 58, '#39424a')
        for a in range(-42, 40, 6):
            p.box(a, 40, a + 2.6, 54, '#ffd58a', .85)
        p.box(-30, 58, 24, 62, '#2c343b')
        p.poly([(48, 34), (55, 34), (54, 82), (49, 82)], '#8f979c')
        p.box(48.4, 82, 54.6, 87, '#ffe9a8')
        p.poly([(47.6, 87), (55.4, 87), (51.5, 91)], '#39424a')
        p.poly([(-70, 22), (-66, 22), (-66.6, 60), (-69.4, 60)], '#5a636a')


def beam(f, x, y, a, s=1.):
    with f.world() as p:
        for d in (0, math.pi):
            p.poly([(x, y), (x + 420 * s * math.cos(a + d), y + 420 * s * math.sin(a + d) * .25 + 26), (x + 420 * s * math.cos(a + d), y + 420 * s * math.sin(a + d) * .25 - 26)], '#fff1b8', .16)


def water(f, y=0., amp=1.):
    xs = np.linspace(f.cx - 700 / f.z, f.cx + 700 / f.z, 90)
    with f.world() as p:
        for layer, (dy, tone, a) in enumerate(((0, '#0e2a40', .96), (-7, '#0a1f31', .9), (-17, '#061522', .95))):
            q = [(x, y + dy * amp + amp * (1.5 * math.sin(x * .09 / amp + f.t * 1.6 + layer) + .7 * math.sin(x * .21 / amp - f.t * 2.1))) for x in xs]
            p.poly(q + [(xs[-1], -900), (xs[0], -900)], tone, a)
            p.line(q, '#7fb2d4', .35 * amp, .5)


def raft(p, x, y, s, t, men=3):
    """14 by 6 feet of glued raincoats."""
    with p.at(x, y, 4 * math.sin(t * 1.7), s):
        p.box(-7, -.4, 7, 1.6, p.shade(0, 1.6, 0, -.4, [(0, '#a7ad6c'), (1, '#4f5430')]), r=1, edge='#2f3320', ew=.12)
        for k in np.arange(-6, 6.5, 1.5):
            p.line([(k, -.3), (k + .3, 1.5)], '#2f3320', .09)
        for k in (-4.6, 0, 4.4)[:men]:
            q = math.sin(t * 3 + k)
            p.line([(k, 1.2), (k + .3, 3.6)], '#5f86a4', 1.5)
            p.disc(k + .4, 5, .72, '#d9b08c')
            p.disc(k + .3, 5.3, .72, '#2a1c14', squash=.8)
            p.line([(k + .3, 3.4), (k + 1.6, 2.6 + .4 * q)], '#5f86a4', .5)
            p.line([(k + 1.1, 3.9 + .4 * q), (k + 2.6 + q, -.6)], '#a8783f', .28)
            p.disc(k + 2.6 + q, -.6, .55, '#a8783f', squash=1.6)


def bay(f, s=1.):
    nightsky(f)
    with f.world() as p:
        city(p, 0)
        rock(p, 34, 0, 1.0)
    a = f.t * .9
    beam(f, 34 + 51.5, 84.5, a)


def coats(p, x, y, n, k):
    for q in range(n):
        a = q * 2.4
        p.poly([(x + 1.1 * math.cos(a) * (q % 3), y + q * .16), (x + 1.6 + 1.1 * math.cos(a) * (q % 3), y + q * .16 + .2), (x + 1.3 + (q % 3), y + q * .16 + .7), (x - .4 + (q % 3), y + q * .16 + .6)], ('#8f9560', '#7a8050', '#a7ad6c')[q % 3], k)


def draw(f):
    i = f.i
    if i in (0, 13):
        f.view(14, 34, 5.0 + (.25 * cl(f.t / 3) if i == 0 else 0))
        bay(f)
        water(f, 0)
        with f.world() as p:
            raft(p, 10 - 3 * (f.t if i == 0 else 0), -19, 5.4, f.t)
        f.bloom(.6, 170)
        if i == 0:
            f.big(0, 'RAINCOAT RAFT', 300, 170, GOLD, delay=-.3)
            f.big(0, 'ALCATRAZ, 1962', 440, 110, WHITE, delay=-.3)
    elif i in range(1, 9):
        cx, cy, z = f.track([(1, (10, 18, 11)), ((1, .5), (9.6, 11.4, 62)), (2, (12.2, 10.2, 120)), (3, (12.2, 10.2, 120)), (4, (14, 12, 48)), (5, (14.5, 13, 30)),
                             ((5, .8), (14.5, 25, 34)), (6, (13, 27, 48)), (7, (8.5, 11, 72)), (8, (15, 24, 21)), ((8, 1.6), (19, 36, 24))], 1.0)
        f.view(cx, cy, z)
        f.sky([(-20, '#0a0c0d'), (30, '#0a1020'), (80, '#050a1a')], .8)
        cut = i >= 4
        f.art(block(cut), 0, 0)
        with f.world() as p:
            if i <= 3:
                k = cl((f.t - f.q[2][0]) / (f.q[3][1] - f.q[2][0]))
                p.box(CX1 - .36, 8.35, CX1 + .02, 9.95, '#c9d2cc')
                p.box(CX1 - .42, 8.6, CX1 - .1, 9.7, '#2a3230')
                for q in range(5):
                    p.line([(CX1 - .45, 8.7 + q * .22), (CX1 - .1, 8.7 + q * .22)], '#8f9a94', .05)
                n = int(26 * k)                               # holes drilled side by side around the grille
                for q in range(n):
                    y = 8.38 + (q % 13) * .125
                    p.disc(CX1 - .33 + (.02 if q < 13 else .16), y if q < 13 else 9.92 - (q % 13) * .02, .05, '#0a0c0d')
                p.box(CX1 - .35, 8.35, mix(CX1 - .35, CX1 + .35, k), 8.35 + .12, '#0a0c0d')
                p.box(CX1 - .35, 9.83, mix(CX1 - .35, CX1 + .35, k), 9.95, '#0a0c0d')
                if i == 1:
                    inmate(p, 8.8, 8, arms=.42)
                if i == 2:
                    s = .10 * math.sin(f.t * 16)
                    kneel(p, CX1 - 2.2 + s, 9.0)
                    with p.at(CX1 - .5 + s, 9.2, 8):
                        p.line([(-1.5, 0), (-.35, 0)], '#dfe6ea', .09)
                        p.disc(-.2, 0, .16, '#dfe6ea', squash=.55)
                if i == 3:
                    s = .03 * math.sin(f.t * 60)
                    kneel(p, CX1 - 2.4 + s, 9.1)
                    with p.at(CX1 - .5 + s, 9.2):
                        p.box(-1.75, -.30, -.75, .30, '#5a636a', r=.12, edge='#dfe6ea', ew=.03)
                        for q in range(4):
                            p.line([(-1.6 + q * .2, -.2), (-1.6 + q * .2, .2)], '#2a3230', .05)
                        p.line([(-.75, 0), (.15, 0)], '#dfe6ea', .08)
                        p.line([(-1.7, .2), (-2.6, 1.0), (-3.6, .4)], '#c22f22', .06)
            if i in (4, 5):
                u = f.since(4)
                if i == 4:
                    x = mix(10, 15.0, ss((u - .5) / 1.3))
                    low = math.sin(cl((u - .5) / 1.3) * math.pi)
                    p.person(x, 8 + .2 * low, mix(5.8, 2.6, low ** .6), '#7fa8c9', arms=.4)
                else:
                    y = mix(8, TOPB, ss(f.since(5) / 1.7))
                    for q, d in ((15, 0), (14.7, 7.4)):
                        yy = max(0, y - d)
                        p.person(q, yy, 5.8, '#7fa8c9', step=.8 * math.sin(f.t * 9 + d), arms=.95 if yy < TOPB - .4 else .4)
            if i >= 5 and i != 7:                              # the workshop
                p.lamp(8, TOPB + 4, 10, (1, .78, .42), .7)
                p.line([(4.6, TOPB + 6), (4.6, TOPB)], '#4a3a2a', .1)
                p.poly([(2, TOPB + 6.2), (30, TOPB + 6.2), (30, TOPB + 5.8), (2, TOPB + 5.8)], '#5a5040')
            if i == 6:
                k = f.k(6, .2, 1.3)
                coats(p, 4.4, TOPB, int(12 * (1 - .8 * k)), 1)
                w = mix(1.2, 7, k)
                with p.at(13.4, TOPB + .1):
                    p.box(-w, 0, w, mix(.5, 1.9, f.k(6, .9, .9)), p.shade(0, 1.9, 0, 0, [(0, '#a7ad6c'), (1, '#4f5430')]), r=.9, edge='#2f3320', ew=.1)
                    for q in np.arange(-w + .8, w - .4, 1.2):
                        p.line([(q, .1), (q + .3, mix(.45, 1.8, f.k(6, .9, .9)))], '#2f3320', .08)
                inmate(p, 7.4, TOPB, arms=.40, lean=-10)
                inmate(p, 20.8, TOPB, arms=.42, face=-1, lean=8)
                for q in range(4):
                    s = (f.t * .7 + q / 4) % 1
                    p.disc(19 + .8 * math.sin(s * 6), TOPB + 1.6 + 3 * s, .3 + .7 * s, '#e9ece8', .30 * (1 - s))
            if i == 7:
                for y in (8,):
                    p.box(4.7, y + 2.2, 10.7, y + 3.4, '#4f6a7f', r=.5)
                    p.box(4.7, y + 2.15, 6.6, y + 2.7, '#f2f4f0', r=.2)
                    head(p, 5.6, y + 3.1, .52)
                s = -2.6 + .9 * f.since(7)                     # the guard on his round
                p.person(s, 7.5 + .5, 6, '#20262c', step=.7 * math.sin(f.t * 6), arms=.45)
                p.poly([(s + 1.6, 11.8), (9.6, 13.6), (9.6, 9.6)], '#fff1b8', .22)
            if i == 8:
                for n, d in enumerate((0, .55, 1.1)):
                    u = f.since(8) - .2 - d
                    y = mix(TOPB, CEIL + 5.4, ss(u / 1.7))
                    p.person(19.5, y, 5.6, '#7fa8c9', step=.8 * math.sin(f.t * 10 + n), arms=.95) if u > 0 else inmate(p, 9 + 3.4 * n, TOPB, arms=.2)
        f.bloom(.45, 185)
        if i == 1:
            with f.world() as p:
                p.disc(CX1 - .2, 9.15, 1.25, None, f.k(1, 1.35, .25), edge=RED, ew=.16)
        f.big(2, 'SPOONS', 420, 220, GOLD, delay=.55)
        f.big(3, 'HOMEMADE DRILL', 420, 160, GOLD, delay=.45)
        f.big(4, 'NO GUARDS', 420, 180, SKY, delay=.9)
        f.big(6, '50+ RAINCOATS', 420, 160, GOLD, delay=.5)
        f.big(7, 'FAKE HEAD', 420, 190, RED, delay=.8)
        if i == 8:
            f.hud('JUNE 11, 1962', 'NIGHT', 'ALCATRAZ ISLAND')
    elif i == 9:
        u = f.since(9)
        f.view(mix(-6, 22, ss((u - 1.0) / 1.0)), 27, 13.5)
        nightsky(f)
        with f.world() as p:
            city(p, -14, .6)
            p.box(-80, -80, 70, 0, '#1c2320')
            p.box(-80, 0, -14, 46, '#39424a')
            for y in (8, 22, 36):
                for x in range(-60, -16, 9):
                    p.box(x, y, x + 4, y + 6, '#ffd58a', .8)
            p.box(-80, 46, -13, 48, '#59636b')
            p.poly([(-12.6, 0), (-8.4, 0), (-8.8, 64), (-12.2, 64)], p.shade(-13, 0, -8, 0, [(0, '#8a5a48'), (1, '#4a2c22')]))
            for y in range(2, 64, 3):
                p.line([(-12.5, y), (-8.5, y)], '#3a2018', .14)
            for x in range(18, 44, 4):                         # the fence
                p.line([(x, 0), (x, 12)], '#8f9a94', .3)
            for y in np.arange(1, 12, 1.4):
                p.line([(18, y), (42, y)], '#8f9a94', .1, .8)
            for x in np.arange(18, 42, 1.2):
                p.disc(x, 12.6, .7, None, edge='#b9c2bd', ew=.12)
            for n in range(3):
                q = u * 1.45 - n * .5
                y = mix(46, 0, cl(q / 1.2))
                if q < 1.2:
                    p.person(-7.6, max(0, y), 5.8, '#7fa8c9', step=.7 * math.sin(f.t * 12 + n), arms=.95, face=-1) if q > 0 else p.person(-18 - 5 * n, 48, 5.8, '#7fa8c9', step=.5)
                else:
                    x = -7.6 + 15 * (q - 1.2)
                    hop = 13 * math.exp(-((x - 30) / 9) ** 2)
                    p.person(x, hop, 5.8, '#7fa8c9', step=math.sin(f.t * 13 + n), arms=.6)
        beam(f, -40, 70, f.t * 1.2, .6)
        f.bloom(.5, 175)
        f.big(9, 'NOBODY NOTICED', 420, 150, GOLD)
    else:
        f.view(4, 34 if i == 10 else 46, {10: 6.4, 11: 3.2, 12: 2.7}[i])
        bay(f)
        water(f, 0)
        far = f.since(10)
        with f.world() as p:
            if i == 10:
                raft(p, 16 - 9 * far, -15, 3.6, f.t)
            else:
                if i == 12:                                    # only a paddle came back
                    with p.at(-20, -14, 14 + 5 * math.sin(f.t * 1.4), 9):
                        p.line([(-3, 0), (2, 0)], '#a8783f', .34)
                        p.disc(3, 0, 1.1, '#a8783f', squash=.42)
        if i == 11:
            for n in range(3):                                 # search boats with lights
                x = -120 + 90 * n + 14 * math.sin(f.t * .8 + n * 2)
                with f.world() as p:
                    p.poly([(x - 16, -8), (x + 16, -8), (x + 12, -15), (x - 12, -15)], '#8f979c')
                    p.box(x - 6, -8, x + 5, -1, '#59636b')
                    a = math.sin(f.t * 1.6 + n) * .5
                    p.poly([(x, 0), (x + 90 * math.sin(a) - 16, -70), (x + 90 * math.sin(a) + 16, -70)], '#fff1b8', .22)
            f.veil('#02060c', .06)
        f.bloom(.55, 172)
        if i == 11:
            y = int(np.interp(f.since(11), [.2, 1.5], [1962, 1979]))
            f.hud('FBI CASE', str(y), 'CLOSED, UNSOLVED' if y == 1979 else 'OPEN')
        elif i == 12:
            f.big(12, 'NEVER FOUND', 420, 190, RED, delay=.5)


def cover(f):
    f.t = .4
    f.view(14, 36, 5.6, 1120)
    bay(f)
    water(f, 0)
    with f.world() as p:
        raft(p, 13, -18, 6.0, f.t)
    f.bloom(.6, 170)
    f.s.text('RAINCOATS', 540, 300, 230, GOLD, outline=.07, fit=1000)
    f.s.text('BEAT ALCATRAZ', 540, 500, 220, WHITE, outline=.07, fit=1000)


def sound(m):
    m.score('night')
    m.fx(m.rush(m.at(1) + .3, 150, 900), 0, .30)
    m.fx(m.horn(2.2, 82), .1, .5)
    m.fx(m.whoosh(1.2), m.at(1) + .4, .4)
    for k in range(7):
        m.fx(m.rush(.16, 1800, 6000), m.at(2) + .2 + k * .2, .5)
    q = np.arange(int(1.4 * 48000)) / 48000
    m.fx(np.tanh(3 * np.sin(2 * np.pi * 118 * q)) * np.sin(np.pi * q / 1.4) ** .3 * .3, m.at(3) + .15, .6)
    m.fx(m.boom(1.5), m.at(4) + .9, .5)
    for k in range(8):
        m.fx(m.clank(300 + 20 * (k % 3)), m.at(5) + .1 + k * .2, .16)
    m.fx(m.rush(1.6, 1500, 7000), m.at(6) + .7, .25)
    m.fx(m.boom(1.6), m.at(7) + .8, .8)
    for k in range(5):
        m.fx(m.knock(140), m.at(7) + .2 + k * .42, .4)
    for k in range(7):
        m.fx(m.clank(260), m.at(8) + .6 + k * .25, .14)
    m.fx(m.whoosh(1.4, 200, 2600, False), m.at(9) + .1, .4)
    m.fx(m.rush(m.at(13) - m.at(10), 150, 900), m.at(10), .30)
    m.fx(m.horn(2.4, 82), m.at(10) + .3, .5)
    for k in range(18):
        m.fx(m.tick(1500), m.at(11) + .2 + k * .075, .16)
    m.fx(m.boom(2.4, 34), m.at(12) + .5, .9)
