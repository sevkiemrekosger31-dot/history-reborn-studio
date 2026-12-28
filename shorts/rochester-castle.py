"""Rochester Castle, 1215: a king, a tunnel and forty pigs. Units are feet, y = 0 is the ground, the mined corner is on the right."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, WHITE, Art, cl, col, eo, mix, ss

ID = 'rochester-castle'
TOPIC = 'Rochester Castle'
TITLE = 'It Took 40 Pigs to Bring Down This Castle'
ABOUT = ('In 1215 rebels held Rochester Castle in England against King John. Catapults did not break the great tower, so his men dug under one corner, '
         'held it up with wood, and burned the wood with the fat of forty pigs. This cutaway shows how a mine brings down a wall. Rooms are simplified.')
TAGS = ['Castle', 'Medieval History', 'Siege', 'King John', 'How It Worked']
SOURCES = [
    ('Siege of 1215, fat of 40 pigs fired the props, south-east corner fell, rebels held the other half', 'https://www.english-heritage.org.uk/visit/places/rochester-castle/history/'),
    ('Tower 125 feet high, dividing wall, one round turret built in the 1220s, the others square', 'https://english-heritage.org.uk/visit/places/rochester-castle/history/description'),
    ('Walls 3.7 metres (12 feet) thick, five catapults day and night, surrender on 30 November', 'https://www.worldhistory.org/Rochester_Castle/'),
    ("King John's letter of 25 November 1215: forty of the fattest pigs, least good for eating", 'https://magnacarta.cmp.uea.ac.uk/read/itinerary/John_and_the_siege_of_Rochester__week_seven'),
    ('How a mine works: timber props, then fire', 'https://english-heritage.org.uk/learn/story-of-england/medieval/siege-warfare'),
]
LINES = [
    ('*Forty pigs* brought down|this *castle.*', None, .30),
    ('England, *1215.* Rebels hold the tower.|The king wants it *back.*', 'England, twelve fifteen. Rebels hold the tower. The king wants it back.', .28),
    ('But these walls|are *twelve feet* thick.', None, .28),
    ('His catapults pound it|*day and night.* It stands.', None, .28),
    ('So King John|sends his men *underground.*', None, .26),
    ('They dig a *tunnel,*|right under one corner.', None, .28),
    ('Now all that stone|is resting on *wood.*', None, .30),
    ('Then the king orders *pigs.*|Forty of the *fattest.*', None, .28),
    ('Not to eat.|He wants their *fat.*', None, .28),
    ('They pack it in...|and *light* it.', None, .26),
    ('The wood burns away...|and the corner comes *down.*', None, .34),
    ('The rebels hide behind the inner wall,|until the *food* runs out.', None, .28),
    ('Later, that corner was rebuilt *round.*|The others are still *square.*', None, .30),
    ('All because...', None, .08),
]
TOP, TUR = 113, 125
EDGE = [(9, -12), (13, 6), (10, 18), (17, 31), (13, 44), (19, 57), (12, 69), (15, 82), (7, 94), (10, 106), (3, 115), (5, 130)]
DAY = [(-30, '#5c7a86'), (0, '#d9d3b8'), (70, '#9fb6bd'), (260, '#4f7488')]
DUSK = [(-30, '#2a1a18'), (0, '#d9713a'), (60, '#7a3f45'), (170, '#2b2742'), (400, '#12132a')]
NIGHT = [(-30, '#10131c'), (0, '#2f3a52'), (90, '#1a2238'), (300, '#0a0e1c')]


def blocks(p, x0, y0, x1, y1, tones, seed=1, course=2.6, long=4.6):
    r = np.random.default_rng(seed)
    y, n = y0, 0
    while y < y1 - .05:
        h = min(course, y1 - y)
        x = x0 - (n % 2) * long * .5
        while x < x1:
            w = long * (.75 + .5 * r.random())
            a, b = max(x, x0), min(x + w, x1)
            if b - a > .15:
                p.box(a, y, b - .14, y + h - .14, tones[int(r.random() * len(tones))])
            x += w
        y += h
        n += 1


RAG = ['#b3a78f', '#a89b82', '#bdb29b', '#9d9078', '#b0a28a']
CUT = ['#8d7f69', '#82755f', '#968872', '#7a6d58']


def arch(p, x, y, w, h, tone, edge='#e6dcc4'):
    pts = [(x - w / 2, y), (x - w / 2, y + h - w / 2)] + [(x + w / 2 * math.cos(a), y + h - w / 2 + w / 2 * math.sin(a)) for a in np.linspace(math.pi, 0, 12)] + [(x + w / 2, y)]
    p.poly(pts, tone, edge=edge, ew=.6)


def crown(p, x0, x1, y, h=5, n=5):
    w = (x1 - x0) / (2 * n - 1)
    for k in range(n):
        p.box(x0 + 2 * k * w, y, x0 + (2 * k + 1) * w, y + h, '#a89b82', edge='#6f6453', ew=.3)


def outside(p, round_=False):
    blocks(p, -52, -8, -34, 58, RAG, 5)                          # entrance tower
    crown(p, -52, -34, 58, 4, 3)
    arch(p, -43, 14, 6, 12, '#2a221c')
    p.box(-35, -9, 35, TOP, '#6f6453')
    blocks(p, -35, -9, 35, TOP, RAG, 1)
    crown(p, -20, 20, TOP, 5, 6)
    for s in (-1, 1):
        if round_ and s == 1:
            continue
        blocks(p, *((-38, -9, -22, TUR - 5) if s < 0 else (22, -9, 38, TUR - 5)), ['#c4b9a1', '#b7ab93', '#cabfa8'], 7 + s)
        crown(p, *((-38, -22) if s < 0 else (22, 38)), TUR - 5, 5, 3)
        for y in (30, 64, 96):
            p.box(s * 30 - .7, y, s * 30 + .7, y + 6, '#241d18')
    for x in (-13, 0, 13):
        arch(p, x, 20, 2, 7, '#241d18')
        arch(p, x, 47, 5, 11, '#241d18')
        arch(p, x, 68, 5, 11, '#241d18')
        arch(p, x, 91, 5, 11, '#241d18')
    p.box(-35, 42, 35, 43, '#d6cbb3')
    p.box(-35, 86, 35, 87, '#d6cbb3')
    if round_:                                                     # the corner as it stands today
        pts = [(18, -9), (40, -9), (40, TUR - 6), (18, TUR - 6)]
        p.poly(pts, p.shade(18, 0, 40, 0, [(0, '#8f826b'), (.35, '#f0e6cf'), (.65, '#cbbfa6'), (1, '#6b5f4c')]))
        for n, y in enumerate(np.arange(-9, TUR - 7, 2.6)):
            p.line([(18, y), (40, y)], '#6f6453', .22, .7)
            for a in np.linspace(-1.4, 1.4, 9):
                x = 29 + 11 * math.sin(a + (n % 2) * .17)
                if 18 < x < 40:
                    p.line([(x, y), (x, y + 2.6)], '#6f6453', .2, .6)
        p.box(17, TUR - 6, 41, TUR - 3.5, '#d6cbb3')
        crown(p, 17.5, 40.5, TUR - 3.5, 5, 4)
        for y in (34, 70, 100):
            p.box(28, y, 29.6, y + 6, '#241d18')
    p.c.rectangle(-60, -10, 110, 150)
    p.c.set_source(p.shade(-52, 0, 40, 0, [(0, '#fff2d0', .10), (.45, '#000000', 0), (1, '#120c12', .34)]))
    p.c.set_operator(p.c.get_operator())


@functools.lru_cache(None)
def keep(round_=False):
    return Art(-56, -10, 46, 132, 9, lambda p: outside(p, round_), grain=.06)


@functools.lru_cache(None)
def pieces():
    r = np.random.default_rng(4)
    edge = [(x + 1.6 * (r.random() - .5), y) for x, y in EDGE]
    return keep().split(edge)


def room(p, x0, y0, x1, y1, wall):
    p.box(x0, y0, x1, y1, p.shade(0, y1, 0, y0, [(0, tuple(v * .55 for v in col(wall)[:3])), (.6, wall), (1, tuple(v * .7 for v in col(wall)[:3]))]))
    p.box(x0, y0 - 1.6, x1, y0, '#5f3f22')
    for x in np.arange(x0 + 1, x1, 3):
        p.box(x, y0 - 2.6, x + 1, y0 - 1.6, '#4a3019')


@functools.lru_cache(None)
def inside():
    def paint(p):
        blocks(p, -35, -9, 35, TOP, CUT, 2)
        for s in (-1, 1):
            blocks(p, *((-38, -9, -23, TUR - 5) if s < 0 else (23, -9, 38, TUR - 5)), CUT, 9)
            crown(p, *((-38, -22) if s < 0 else (22, 38)), TUR - 5, 5, 3)
        crown(p, -20, 20, TOP, 5, 6)
        for s in (-1, 1):
            a, b = (-23, -3) if s < 0 else (3, 23)
            m = (a + b) / 2
            room(p, a, 2, b, 18, '#4c4238')
            room(p, a, 21, b, 42, '#7a5f42')
            room(p, a, 45, b, 80, '#96713f')
            room(p, a, 83, b, 108, '#7c5a48')
            for y, r_ in ((13, 11), (35, 14), (66, 22), (99, 16)):
                p.lamp(m, y, r_, a=.55)
                p.disc(m, y, .7, '#ffe9b0')
            for x in (m - 6, m - 1, m + 4):                          # stores
                p.box(x, 2, x + 4, 7, '#7a4e28', r=.9)
                p.line([(x, 3.4), (x + 4, 3.4)], '#2c2018', .3)
                p.line([(x, 5.6), (x + 4, 5.6)], '#2c2018', .3)
            p.box(m - 6, 23.6, m + 6, 24.4, '#c08a4e')
            p.line([(m - 5, 21), (m - 5, 24)], '#c08a4e', .6)
            p.line([(m + 5, 21), (m + 5, 24)], '#c08a4e', .6)
            for y in (45, 62):
                for x in (m - 6, m + 6):
                    arch(p, x, y, 5, 11, '#3a2a1e', '#c9b48a')
            p.box(m - 2.4, 56, m + 2.4, 72, '#a3322a')               # hanging
            p.box(m - 7, 83, m + 1, 85.4, '#7a4e28')
            p.box(m - 7, 85.4, m + 1, 86.6, '#e9dcc0')
            for x, y, t in ((m - 3, 21, '#8a2f28'), (m + 5, 45, '#2f4a6a'), (m - 7, 45, '#8a2f28'), (m + 5, 83, '#3f5a3a')):
                p.person(x, y, 5.6, t, arms=.3, face=-s, helmet='#c3cad4')
        for x in (-13, 0, 13):
            p.person(x, TOP, 5.6, '#3a2c28', arms=.6, helmet='#c3cad4')
        blocks(p, -3, -9, 3, TOP - 3, CUT, 3)                       # the inner wall
    return Art(-40, -10, 40, 132, 9, paint, grain=.05)


@functools.lru_cache(None)
def halves():
    return inside().split([(x + 5, y) for x, y in EDGE])


@functools.lru_cache(None)
def ground():
    def paint(p):
        p.box(-260, -280, 260, 0, p.shade(0, 0, 0, -120, [(0, '#5d4630'), (.10, '#7b6243'), (.32, '#6b5a48'), (.7, '#4a3f36'), (1, '#241e1b')]))
        r = np.random.default_rng(6)
        for a, b, c in r.random((900, 3)):
            y = -3 - 150 * b ** 1.4
            p.disc(-260 + 520 * a, y, .4 + 1.9 * c * c, ['#8f7a5c', '#4c3d2e', '#a59478'][int(c * 3)], .5, squash=.6)
        for y in (-11, -27, -46, -74):
            p.line([(x, y + 1.6 * math.sin(x * .05 + y)) for x in range(-260, 262, 6)], '#a08a68', .5, .35)
        p.box(-260, -1.6, 260, .5, '#4e6b34')
        for x in np.arange(-259, 260, 1.7):
            p.line([(x, 0), (x + .5 * math.sin(x * 3), 1.6 + .7 * math.sin(x * 7))], '#6d8f45', .45)
    return Art(-260, -280, 260, 4, 6.5, paint, grain=.07)


def country(f, stops, stars=0., tone=1.):
    f.sky(stops, stars)
    t = lambda c: tuple(v * tone for v in col(c)[:3])
    with f.world() as p:
        p.poly([(-500, 0), (-500, 16)] + [(x, 14 + 11 * math.sin(x * .012 + 1) + 4 * math.sin(x * .04)) for x in range(-500, 501, 20)] + [(500, 0)], t('#66805c'))
        p.poly([(-500, 0)] + [(x, 5 + 5 * math.sin(x * .02 + 4)) for x in range(-500, 501, 20)] + [(500, 0)], t('#4f6b3f'))
        for n in range(14):                                         # the king's camp
            x = 92 + n * 17 + (n % 3) * 4
            p.poly([(x, 0), (x + 12, 0), (x + 6, 11)], t(['#d8cba8', '#b5473a', '#c9b98e'][n % 3]))
            p.line([(x + 6, 11), (x + 6, 14)], t('#5a4632'), .4)
        for n in range(9):
            x = -70 - n * 21
            p.disc(x, 9, 7, t('#3d5a34'))
            p.disc(x + 6, 6, 6, t('#47673b'))


CH = (8, 41, -20, -9)                                                # chamber under the corner


def tunnel(f, dig=1., props=1., burn=0., fat=0.):
    """dig: how far it has come. props: how much of the chamber is propped. burn: 0 whole, 1 gone."""
    path = [(126, 1), (92, -15), (44, -15.5), (9, -15.5)]
    way = [0, 37.6, 85.6, 120.6]
    end = dig * way[-1]
    pts = [path[0]]
    for (a, b), w0, w1 in zip(zip(path, path[1:]), way, way[1:]):
        if end >= w1:
            pts.append(b)
        elif end > w0:
            k = (end - w0) / (w1 - w0)
            pts.append((mix(a[0], b[0], k), mix(a[1], b[1], k)))
    with f.world() as p:
        p.line(pts, '#18110d', 8.4)
        p.line([(x, y - 1) for x, y in pts], '#2b1f17', 5)
        w = eo(props)
        if w > 0:
            p.box(CH[1] - (CH[1] - CH[0]) * w, CH[2], CH[1], CH[3], '#1b130e')
        for x in np.arange(48, 118, 9):                              # tunnel frames
            if pts[-1][0] < x - 3:
                y = float(np.interp(x, [44, 92, 126], [-15.5, -15, 1]))
                if x < 100:
                    p.line([(x, y - 4), (x, y + 3.6)], '#9a6a3a', .8)
                    p.line([(x - 2, y + 3.8), (x + 2, y + 3.8)], '#9a6a3a', .8)
        for n, x in enumerate(np.arange(38.5, 9, -4.1)):              # props under the wall
            k = cl(w * 9 - n)
            if k <= 0:
                continue
            tone = tuple(mix(a, b, burn) for a, b in zip(col('#c08748')[:3], col('#1a0f0a')[:3]))
            left = 1 - .75 * ss(burn * 1.4 - .4)
            p.line([(x, CH[2]), (x + 2.2 * burn, CH[2] + 10.4 * k * left)], tone, 1.3, round_=False)
            if burn < .7:
                p.line([(x - 2.1, CH[3] - .5), (x + 2.1, CH[3] - .5)], tone, 1.1 * k, round_=False)
        if fat > 0:
            for n, x in enumerate(np.arange(36.4, 10, -4.1)):
                k = cl(fat * 7 - n)
                if k > 0 and burn < .6:
                    barrel(p, x, CH[2], 2.7 * k, 4 * k)
                    p.line([(x - 1.6, CH[2] + 4.6 * k), (x + 1.6, CH[2] + 5.2 * k)], '#7a5230', .9)
                    p.line([(x - 1.5, CH[2] + 5.4 * k), (x + 1.6, CH[2] + 4.8 * k)], '#8c6238', .8)
    if 0 < burn:
        for n, x in enumerate((14, 23, 32)):
            f.fire(x, CH[2] + 1, 20, 13, 13, 5.2, min(1, burn * 3), seed=n + 3)


def barrel(p, x, y, w, h):
    p.box(x - w / 2, y, x + w / 2, y + h, '#8a5a2e', r=w * .18)
    for k in (.2, .75):
        p.line([(x - w / 2, y + h * k), (x + w / 2, y + h * k)], '#2f221a', h * .07, round_=False)
    p.disc(x, y + h, w * .42, '#f3e2a6', squash=.3)


def miner(p, x, y, t, face=-1, tone='#caa877'):
    p.person(x, y, 5.5, tone, step=.3, arms=.5 + .3 * math.sin(t), lean=6 * math.sin(t), face=face)
    a = .6 + .8 * math.sin(t)
    hx, hy = x + face * 1.9, y + 4.3 + .8 * math.sin(t)
    ex, ey = hx + face * 2.4 * math.cos(a), hy + 2.4 * math.sin(a)
    p.line([(hx, hy), (ex, ey)], '#8a5a2e', .35)
    p.line([(ex - .9, ey + .9), (ex + face * .3, ey), (ex + .9 * face, ey - 1.2)], '#cfd6de', .4)


def pig(p, x, y, s=1., face=1, step=0., tone='#f0a7a0'):
    dark = tuple(v * .8 for v in col(tone)[:3])
    with p.at(x, y, scale=s, sx=s * face):
        for n, q in enumerate((-1.5, -.9, 1.0, 1.6)):
            k = .35 * step * (1 if n % 2 else -1)
            p.line([(q, 1.6), (q + k, .15)], dark if n % 2 else tone, .62)
        p.disc(0, 2.35, 2.35, tone, squash=.70)
        p.disc(-.2, 1.75, 1.9, dark, .35, squash=.5)
        p.disc(2.35, 2.85, 1.15, tone)
        p.poly([(1.7, 3.6), (2.0, 4.6), (2.7, 3.9)], dark)
        p.box(3.1, 2.25, 3.85, 3.1, dark, r=.25)
        p.disc(3.62, 2.72, .11, '#5a2a2a')
        p.disc(2.75, 3.2, .16, '#2a1a1a')
        p.line([(-2.3, 2.7), (-2.8, 3.1), (-2.6, 3.5), (-3.0, 3.6)], dark, .22)


def catapult(p, x, y, k, tone='#8a5c32'):
    """A throwing engine. k: 0 arm down, 1 released."""
    with p.at(x, y, scale=1.25):
        engine(p, 0, 0, k, tone)


def engine(p, x, y, k, tone):
    for s in (0, 4):
        p.line([(x - 8 + s * .3, y), (x, y + 17), (x + 8 - s * .3, y)], tone, 1.2)
    p.line([(x - 10, y + .6), (x + 10, y + .6)], tone, 1.4)
    a = math.radians(mix(-38, 118, k))
    c, s = math.cos(a), math.sin(a)
    p.line([(x - 7 * c, y + 17 - 7 * s), (x + 18 * c, y + 17 + 18 * s)], '#a9743f', 1.3)
    p.box(x - 7 * c - 3, y + 17 - 7 * s - 6, x - 7 * c + 3, y + 17 - 7 * s, '#4c4238', edge='#2c241c', ew=.3)


def flag(p, x, y, t, tone, s=1.):
    p.line([(x, y), (x, y + 17 * s)], '#4a3a2a', .7 * s)
    pts = [(x + k * s, y + (17 + 1.0 * math.sin(k * .7 - t * 5) * k / 11) * s) for k in range(12)]
    p.poly(pts + [(a, b - 7.5 * s) for a, b in pts[::-1]], tone)


def crash(f, u):
    """The mined corner u seconds after it lets go."""
    low, high = pieces()
    f.art(halves()[0], 0, 0, tone=(.80, .62, .50))
    f.art(low, 0, 0, tone=(1, .86, .74))
    if u < 2.6:
        fall = 4 * min(u, .5) + 34 * max(0, u - .1) ** 2
        f.art(high, 22 + 5 * u, -fall, -(3 * u + 9 * u * u), pivot=(22, 0), tone=(1, .82, .68))


def rubble(f, k):
    r = np.random.default_rng(11)
    with f.world() as p:
        for a, b, c in sorted(r.random((120, 3)).tolist(), key=lambda q: -q[1]):
            x, h = 8 + 52 * a, 20 * math.sin(math.pi * (.08 + .84 * a)) * k
            with p.at(x, h * b, 90 * c):
                q = 1 + 2.4 * c
                p.box(-q, -q * .7, q, q * .7, RAG[int(c * 5)], edge='#5d5342', ew=.25)


def smoke(f, a, seed=3):
    f.puffs(26, 6, 40, 70, 66, 13, '#c7b49b', a, .42, drift=18, seed=seed)
    f.puffs(30, 2, 24, 34, 80, 15, '#8c7862', a, .5, drift=10, seed=seed + 1)


def field(f):
    """How long the siege has run, from the lines."""
    return int(np.interp(f.t, [f.q[3][0], f.q[3][1]], [1, 40]))


def draw(f):
    i = f.i
    if i in (0, 13):
        f.view(14, 42, 5.9 + (.22 * cl(f.t / 3) if i == 0 else 0))
        f.shake(3.2)
        country(f, DUSK, .3, .62)
        u = .42 + (f.t * .17 if i == 0 else 0)
        crash(f, u)
        f.art(ground(), 0, 0, tone=(.86, .70, .62))
        tunnel(f, 1, 1, .55, 1)
        smoke(f, .55)
        f.burst(20, 70, f.t - u - .7, 110, 62, '#d8ccb2', 2.0, 3.4, seed=5)
        with f.world() as p:
            p.lamp(24, -4, 62, (1, .45, .14), .5)
            flag(p, -30, TUR, f.t, '#c0392b')
            for n in range(3):
                pig(p, 70 + n * 15, .4, 2.7, -1, math.sin(f.t * 9 + n))
        f.bloom(.7, 165)
        if i == 0:
            f.big(0, '40 PIGS', 250, 200, WHITE, delay=-.3)
            f.big(0, 'DID THIS', 415, 170, GOLD, delay=-.3)
    elif i == 1:
        u = f.since(1)
        f.view(mix(18, 24, cl(u / 4)), 56, mix(5.6, 5.0, ss(u / 4)))
        country(f, DAY)
        f.puffs(-60, 150, 14, 16, 420, 34, '#ffffff', .30, .04, drift=60, seed=8)
        f.art(keep(), 0, 0)
        f.art(ground(), 0, 0)
        with f.world() as p:
            flag(p, -30, TUR, f.t, '#c0392b')
            flag(p, 30, TUR, f.t + 1, '#c0392b')
            for x in (-15, -5, 6, 16):
                p.person(x, TOP, 5.6, '#4a2620', arms=.6 + .3 * math.sin(f.t * 4 + x), helmet='#c3cad4')
            k = f.k(1, 2.0, .6)
            x0 = mix(170, 74, k)
            king(p, x0, 0, 13)
            for n in range(9):
                x = x0 + 14 + n * 6
                p.person(x, 0, 7.4, '#33415c', step=.7 * math.sin(f.t * 8 + n) * (1 - k), arms=.5, face=-1, helmet='#c3cad4')
                p.line([(x - 2.4, 0), (x - 2.4, 13)], '#6b5030', .4)
        f.bloom(.25, 215)
        f.hud('ROCHESTER, ENGLAND', '1215')
        f.label('KING JOHN', 74, 21, 56, GOLD, f.k(1, 2.5, .2))
    elif i in (2, 3):
        cx, cy, z = f.track([(2, (0, 56, 5)), ((2, .3), (12, 60, 8.4)), (3, (62, 58, 4.5))], 1.1)
        f.view(cx, cy, z)
        if i == 3:                                                  # days and nights pass
            u = f.since(3)
            d = .5 + .5 * math.cos(u * 4.2)
            stops = [(a[0], tuple(mix(x, y, d) for x, y in zip(col(b[1])[:3], col(a[1])[:3]))) for a, b in zip(DAY, NIGHT)]
            tone = mix(.45, 1, d)
        else:
            stops, tone, d = DAY, 1., 1.
        country(f, stops, .8 * (1 - d), tone)
        peel = f.k(2, .15, .8)
        tint_ = (tone, tone, mix(.62, 1, d))
        if i == 2:
            f.art(inside(), 0, 0)
            if peel < 1:
                f.art(keep(), 0, 0, keep=(None, mix(46, -56, peel)))
        else:
            f.art(keep(), 0, 0, tone=tint_)
        f.art(ground(), 0, 0, tone=tint_)
        with f.world() as p:
            flag(p, -30, TUR, f.t, '#c0392b')
        if i == 2:
            k = f.k(2, .9, .3)
            f.arrow((29, 92), (23.2, 92), GOLD, 12, k)
            f.arrow((30, 92), (37.6, 92), GOLD, 12, k)
            f.big(2, '12 FEET OF STONE', 330, 130, GOLD, delay=.9)
            with f.world() as p:
                p.box(23, 45, 35, 80, GOLD, .30 * k, edge=GOLD, ew=.7)
        else:
            u = f.since(3)
            with f.world() as p:
                for n in range(3):
                    v = (u * .85 + n * .37) % 1
                    x = 96 + n * 27
                    catapult(p, x, 0, 1 if v < .5 else 1 - ss((v - .5) / .45), ('#8a5c32', '#7c522c', '#94653a')[n])
                    if v < .42:
                        w = v / .42
                        sx, sy = mix(x - 9, 38, w), mix(34, 62 + n * 14, w) + 60 * w * (1 - w)
                        p.disc(sx, sy, 2.6, '#cfc6b4', edge='#4a4236', ew=.4)
                    p.person(x + 15, 0, 8, '#3a4868', arms=.7 + .3 * math.sin(f.t * 6 + n), face=-1)
            for n in range(3):
                v = (u * .85 + n * .37) % 1
                if v > .42:
                    f.burst(38, 62 + n * 14, f.t - (v - .42) / .85, 26, 24, '#efe6d2', 1.3, .6, seed=n + 2)
            f.hud('DAY OF THE SIEGE', str(field(f)))
        f.bloom(.35, 195)
    elif i in (4, 5, 6):
        cx, cy, z = f.track([(4, (104, 6, 12.5)), (5, (92, -4, 10)), ((5, .5), (34, -6, 11.6)), (6, (24, 16, 9.6)), ((6, .8), (25, 4, 13))], 1.2)
        f.view(cx, cy, z)
        country(f, [(a, b) for a, b in zip([s[0] for s in DAY], ['#5c7a86', '#d8b98a', '#98a3a8', '#46647a'])])
        f.art(keep(), 0, 0, tone=(1, .95, .88))
        f.art(ground(), 0, 0)
        with f.world() as p:
            blocks(p, -35, -9, 41, -1, CUT, 21)
        dig = mix(.02, .30, f.k(4, .2, 1.6)) if i == 4 else mix(.30, 1, ss(f.since(5) / 2.0)) if i == 5 else 1
        tunnel(f, dig, 0 if i == 4 else f.k(5, 1.5, .9), 0, 0)
        front = 126 - (117 if dig >= 1 else 0)
        with f.world() as p:
            if i == 4:
                king(p, 88, .5, 10)
                for n in range(5):
                    v = f.since(4) * 7 - n * 6
                    x = 134 - max(-4, v)
                    y = float(np.interp(x, [92, 126], [-19, .5])) if x < 126 else .5
                    if x > 126 - 37 * dig * 3.1 - 2:
                        miner(p, x, y, f.t * 9 + n)
            else:
                reach = float(np.interp(dig, [0, .31, .71, 1], [126, 92, 44, 12]))
                for n in range(4):
                    x = reach + 3 + n * 11
                    if x < 95:
                        miner(p, x, -19.4, f.t * 11 + n * 2)
                        p.lamp(x + 2, -13, 9, a=.7)
                        p.disc(x + 3, -13.4, .4, '#fff0c0')
            if i == 6:
                for n, x in enumerate(np.arange(38.5, 9, -4.1)):
                    k = f.k(6, 1.0 + n * .05, .2)
                    p.line([(x, CH[2]), (x, CH[3] - .5)], GOLD, 1.3, .55 * k * (.6 + .4 * math.sin(f.t * 6)), round_=False)
        if i == 5:
            f.puffs(float(np.interp(dig, [0, .31, .71, 1], [126, 92, 44, 12])), -16, 14, 4, 6, 2.4, '#bfa888', .5, 1.2, seed=4)
        if i == 6:
            for n, x in enumerate((15, 24, 33)):
                f.arrow((x, 13), (x, -5.5), RED, 17, f.k(6, .35 + .12 * n, .3))
            f.big(6, 'ONLY WOOD', 420, 180, GOLD, delay=1.0)
        f.bloom(.35, 190)
        if i == 4:
            f.big(4, 'PLAN B', 420, 200, GOLD, delay=.4)
    elif i == 7:
        u = f.since(7)
        f.view(0, 31, 13.4)
        f.sky([(-60, '#2e4423'), (0, '#5d8039'), (54, '#7fa04c'), (62, '#e8c98a'), (110, '#8fb0b8')])
        with f.world() as p:
            for x in range(-60, 60, 13):                             # tents behind the herd
                p.poly([(x, 60), (x + 11, 60), (x + 5.5, 71)], ['#d8cba8', '#b5473a', '#c9b98e'][x % 3])
            for n in range(40):
                row, c = n // 5, n % 5
                k = f.k(7, .05 + .035 * n, .22)
                if k <= 0:
                    continue
                y = 53 - row * 7.4
                x = -31.5 + c * 15 + 3.6 * (row % 2) + 44 * (1 - k) + .5 * math.sin(f.t * 5 + n)
                p.disc(x, y + .1, 4.6, '#22351a', .45, squash=.18)
                pig(p, x, y + .5 * abs(math.sin(f.t * 8 + n)), 1.75, -1, math.sin(f.t * 9 + n), ('#f3aaa2', '#eb9a92', '#f7bcb0', '#d98f84')[n * 7 % 4])
        f.bloom(.2, 225)
        f.hud('NOVEMBER 25, 1215', str(int(np.clip((u - .1) / .036, 0, 40))), 'OF THE FATTEST PIGS')
    elif i == 8:
        u = f.since(8)
        f.view(0, 7, mix(36, 40, cl(u / 3)))
        f.sky([(-12, '#1b130e'), (-.5, '#3a2a1c'), (0, '#4a3524'), (12, '#6a3f26'), (34, '#251a1e')])
        with f.world() as p:
            for x in (-14, -6, 2, 10):
                p.poly([(x - 3, 0), (x + 9, 0), (x + 3, 13)], '#4a3226', .8)
            p.box(-20, -30, 20, 0, p.shade(0, 0, 0, -9, [(0, '#4c3a28'), (1, '#17100c')]))
            for s in (-1, 1):
                p.line([(s * 7, 0), (0, 17)], '#5a3a22', .7)
            p.line([(0, 17), (0, 11)], '#2f2a28', .22)
        f.fire(0, .3, 60, 6, 9, 2.0, 1, seed=3)
        with f.world() as p:
            p.lamp(0, 3, 14, (1, .55, .2), .5)
            p.line([(-4.6, 8), (0, 11.6), (4.6, 8)], '#2f2a28', .28)
            pts = [(5.2 * math.cos(a), 8 + 5.2 * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 26)]
            p.poly(pts, p.shade(-5, 0, 5, 0, [(0, '#15161a'), (.35, '#5a5f6a'), (1, '#0c0d10')]), edge='#8a8f98', ew=.12)
            p.disc(0, 8, 5.2, '#f6dd8c', squash=.20, edge='#8a8f98', ew=.18)
            for n in range(9):
                v = (f.t * .9 + n * .31) % 1
                p.disc(-3.8 + n * .95, 8 + .3 * math.sin(n * 5), .55 * math.sin(math.pi * v), '#fff3c4', .9, squash=.45)
            for s, x in ((-1, -11), (1, 11)):
                k = f.k(8, 1.0 + .18 * (s > 0), .3)
                barrel(p, x, 0, 5.4 * k, 7 * k)
            p.person(-7.4, 0, 6.6, '#2a1c1a', arms=.62 + .08 * math.sin(f.t * 5), face=1)
            p.line([(-5.4, 5.4), (-1, 10.5)], '#a9743f', .3)
        f.puffs(0, 9, 16, 9, 8, 1.7, '#f3e6c8', .30, .5, seed=6)
        f.bloom(.6, 170)
        f.label('FAT', -11, 2.6, 92, WHITE, f.k(8, 1.3, .2))
        f.label('FAT', 11, 2.6, 92, WHITE, f.k(8, 1.5, .2))
        f.big(8, 'PIG FAT', 460, 200, GOLD, delay=1.0)
    elif i in (9, 10):
        t0 = f.q[10][0] + 1.35
        u = f.t - t0
        cx, cy, z = f.track([(9, (25, -2, 14)), ((9, .9), (25, -6, 17)), (10, (14, 46, 5.6))], 1.0)
        f.view(cx, cy, z)
        burn = .9 * f.k(9, .95, 1.6) * .55 + .5 * f.k(10, 0, 1.3)
        f.shake(2 * f.k(9, 1) + 3 * f.k(10) + (9 * max(0, 1 - u / 1.6) if u > 0 else 0))
        country(f, DUSK, .3, .62)
        if u < 0:
            f.art(keep(), 0, 0, -.7 * f.k(10, .3, 1) * abs(math.sin(f.t * 30)), pivot=(0, 0), tone=(1, .84, .72))
        else:
            crash(f, u)
        f.art(ground(), 0, 0, tone=(.86, .72, .64))
        with f.world() as p:
            blocks(p, -35, -9, 41 if u < .15 else 10, -1, CUT, 21)
            flag(p, -30, TUR, f.t, '#c0392b')
        tunnel(f, 1, 1, burn, f.k(9, .05, .9))
        if i == 9:
            with f.world() as p:
                x = mix(43, 60, f.k(9, 1.2, 1.2))
                p.person(x, -19.4, 5.6, '#e3c49a', step=math.sin(f.t * 10) * f.k(9, 1.2, .2), arms=.55, face=-1 if f.since(9) < 1.2 else 1)
                if f.since(9) < 1.1:
                    p.line([(x - 2, -15), (x - 4, -13.4)], '#8a5a2e', .4)
                    p.disc(x - 4.2, -13, .8, '#ffb040')
                    p.lamp(x - 4, -13, 8, (1, .6, .2), .8)
        if u > 0:
            rubble(f, cl(u / .8))
            smoke(f, .75 * cl(u * 3))
            f.burst(24, 70, t0, 90, 60, '#e2d6bc', 1.9, 2.4, seed=5)
            f.big(10, 'DOWN IT GOES', 330, 150, GOLD, delay=1.45)
        f.bloom(.65, 168)
    elif i == 11:
        u = f.since(11)
        f.view(-2, 52, mix(7.3, 7.8, ss(u / 4)))
        country(f, NIGHT, .8, .45)
        f.art(halves()[0], 0, 0)
        f.art(ground(), 0, 0, tone=(.55, .55, .66))
        rubble(f, 1)
        with f.world() as p:
            for y, n in ((45, 5), (21, 4), (83, 3)):
                for k in range(n):
                    p.person(-20 + k * 3.8, y, 5.6, ('#d9b48a', '#b5473a', '#8fa3b8')[k % 3], arms=.15 + .1 * math.sin(f.t * 2 + k), lean=-5, helmet='#c3cad4')
            p.box(-3, -2, 3, 110, GOLD, .28 * f.k(11, .5, .3) * (.7 + .3 * math.sin(f.t * 5)))
            k = f.k(11, 2.1, .3)
            for n in range(3):                                       # the last barrels are empty
                x = -17 + n * 5
                p.box(x - 2, 2, x + 2, 7, '#1c1512', .75 * k, edge=RED, ew=.35)
        f.puffs(26, 8, 18, 40, 50, 10, '#8c8076', .3, .2, seed=3)
        f.bloom(.4, 185)
        f.label('INNER WALL', 5, 92, 62, GOLD, f.k(11, .6, .2) * (1 - f.k(11, 2.0, .2)), 'l')
        f.hud('NOVEMBER 30, 1215', 'NO FOOD' if u > 2.1 else 'HOLDING ON', 'THE REBELS SURRENDER' if u > 2.1 else 'IN THE OTHER HALF', (1, .5, .36) if u > 2.1 else GOLD)
    else:
        u = f.since(12)
        f.view(3, 56, mix(5.9, 6.5, ss(u / 4)))
        f.sky([(-30, '#5c8a5a'), (0, '#cfe6ee'), (70, '#7fb8de'), (260, '#2f74b4')])
        f.puffs(0, 130, 12, 14, 260, 26, '#ffffff', .5, .04, drift=40, seed=8)
        with f.world() as p:
            for n in range(12):
                x = -150 + n * 27
                p.disc(x, 7, 11, '#5f8f4a')
                p.disc(x + 9, 5, 9, '#4f7f3e')
        f.art(keep(True), 0, 0)
        f.art(ground(), 0, 0)
        with f.world() as p:
            for n, (x, t) in enumerate(((-58, '#c0392b'), (-53, '#2f6fa8'), (52, '#e0a030'), (57, '#6a3f8a'), (62, '#2f8a5a'))):
                p.person(x, .4, 5.8, t, arms=.75 if n in (1, 3) else .1, face=1 if x < 0 else -1)
            k = f.k(12, 1.1, .3)
            p.box(16, -1, 42, 128, None, k * (1 - f.k(12, 2.6, .2)), edge=GOLD, ew=1.2, r=5)
            k2 = f.k(12, 2.7, .3)
            p.box(-40, 84, -20, 127, None, k2, edge=WHITE, ew=1.1)
        f.bloom(.25, 220)
        f.label('ROUND', 29, 138, 100, GOLD, f.k(12, 1.2, .2))
        f.label('SQUARE', -30, 138, 84, WHITE, f.k(12, 2.8, .2))


def king(p, x, y, h):
    p.person(x, y, h, '#7a1f2a', arms=.52, face=-1)
    s = h / 13
    p.poly([(x - 2.2 * s, y + 9.6 * s), (x + 2.6 * s, y + 9.6 * s), (x + 4 * s, y + .4), (x - .6 * s, y + .4)], '#a3322a')
    p.poly([(x - 1.4 * s, y + 12.6 * s), (x + 1.4 * s, y + 12.6 * s), (x + 1.8 * s, y + 14.8 * s), (x + .8 * s, y + 13.7 * s), (x, y + 15.2 * s), (x - .8 * s, y + 13.7 * s), (x - 1.8 * s, y + 14.8 * s)], GOLD)


def cover(f):
    f.view(13, 60, 6.3, 940)
    country(f, DUSK, .3, .62)
    crash(f, .62)
    f.art(ground(), 0, 0, tone=(.86, .70, .62))
    tunnel(f, 1, 1, .5, 1)
    smoke(f, .5)
    with f.world() as p:
        p.lamp(24, -4, 62, (1, .45, .14), .5)
        flag(p, -30, TUR, 0, '#c0392b')
        pig(p, 71, .4, 6, -1, .4)
    f.bloom(.7, 165)
    f.s.text('40 PIGS', 540, 372, 250, WHITE, outline=.07, fit=1000)
    f.s.text('DID THIS', 540, 1715, 250, GOLD, outline=.07, fit=1000)


def sound(m):
    m.score('earth', 0, m.at(9))
    m.score('fire', m.at(9), m.at(11))
    m.score('earth', m.at(11), m.seconds, .4)
    m.fx(m.explosion(3), 0, .8)
    m.fx(m.rumble(m.at(1), 120), 0, .8)
    m.fx(m.horn(2, 98), m.at(1) + .1, .5)
    m.fx(m.rush(m.at(2) - m.at(1), 200, 900), m.at(1), .08)
    m.fx(m.whoosh(1, 250, 5000), m.at(2) + .1, .5)
    m.fx(m.boom(1.6), m.at(2) + .9, .8)
    for n in range(8):
        d = .5 + n * .39
        if m.at(3) + d < m.at(4):
            m.fx(m.boom(1.1, 50), m.at(3) + d, .6, .4)
            m.fx(m.crack(), m.at(3) + d, .35, .4)
    m.fx(m.whoosh(1.1, 200, 3000, False), m.at(4), .5)
    for n in range(14):
        m.fx(m.knock(210 + 20 * (n % 3)), m.at(4) + .6 + n * .26, .30, (n % 3 - 1) * .4)
    m.fx(m.boom(1.6), m.at(6) + .4, .7)
    m.fx(m.groan(2, 70, 56), m.at(6) + .5, .8)
    for n in range(20):
        m.fx(m.knock(320 + 30 * (n % 5)), m.at(7) + .06 + n * .07, .16, n / 10 - 1)
    m.fx(m.boom(1.4), m.at(7) + 1.5, .6)
    m.fx(m.rush(2, 900, 6000), m.at(8) + .1, .18)
    m.fx(m.boom(1.4), m.at(8) + 1.0, .7)
    m.fx(m.whoosh(.8, 200, 4000), m.at(9) + .9, .7)
    m.fx(m.flames(m.at(11) - m.at(9) - .9), m.at(9) + .95, .8)
    m.fx(m.groan(1.5, 90, 50), m.at(10), 1.1)
    m.fx(m.crack(), m.at(10) + 1.3, 1.)
    m.fx(m.explosion(3.4), m.at(10) + 1.4, 1.2)
    m.fx(m.rumble(2.4, 140), m.at(10) + 1.4, 1.)
    m.fx(m.bell(1.8, 392), m.at(11) + 2.1, .4)
    m.fx(m.ping(76), m.at(12) + 1.2, .5)
    m.fx(m.ping(81), m.at(12) + 2.8, .5)
