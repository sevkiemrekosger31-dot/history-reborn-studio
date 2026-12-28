"""The Berlin Wall as a slice through the whole strip. Units are feet: X runs from East Berlin (0) to West Berlin (100), Y is up, Z runs along the wall.

Most pictures use the small 3D camera below, the close-ups of the western wall are flat drawings in feet.
"""
import functools
import math

import numpy as np

from studio.cut import GOLD, GREEN, RED, SKY, WHITE, Art, cl, col, eo, mix, ss

ID = 'berlin-wall'
TOPIC = 'Berlin Wall'
TITLE = 'The Berlin Wall Was Actually Two Walls'
ABOUT = ('Most pictures show only one side of the Berlin Wall. Between 1961 and 1989 it grew into a whole system: two walls with a strip of traps between them. '
         'This cutaway goes through it layer by layer. The strip is drawn about 100 feet wide, close to its narrowest. In many places it was wider, and not every part was the same.')
TAGS = ['Berlin Wall', 'Cold War', 'Germany', '1989', 'How It Worked']
SOURCES = [
    ('Every layer in order: inner wall 3 m, signal fence, spikes, raked sand, towers, patrol road, lamps, ditch, outer wall 3.60 m with a tube on top',
     'https://www.berlin.de/landesdenkmalamt/denkmale/berliner-mauer/aufbau-und-entwicklung/artikel.648927.php'),
    ('Second inner wall, towers about 250 m apart, lamps, dog runs, 140 deaths', 'https://www.stiftung-berliner-mauer.de/en/node/9'),
    ('Two walls with a death strip, more than 5,000 escapes over, under and through, at least 140 deaths, November 9, 1989',
     'https://www.history.com/articles/10-things-you-may-not-know-about-the-berlin-wall'),
    ('Strip 30 to 100 yards wide, tube on top that made it hard to hold on', 'https://history.howstuffworks.com/historical-events/berlin-wall3.htm'),
]
LINES = [
    ('The *Berlin Wall*|was actually *two* walls.', None, .30),
    ('And the strip between them|was built to *stop you.*', None, .28),
    ('You start in *East Berlin.*|Wall number one: *ten feet* high.', None, .28),
    ('Next, a *fence.*|Touch it, and it sets off an *alarm.*', None, .28),
    ('Then *steel spikes...*|and guard *dogs.*', None, .28),
    ('A *watchtower,*|about every *800 feet.*', 'A watchtower, about every eight hundred feet.', .28),
    ('Bright *lights,*|all night long.', None, .28),
    ('A strip of *sand,* raked smooth,|so every *footprint* shows.', None, .28),
    ('A *ditch,*|to stop cars and trucks.', None, .28),
    ('And only *then...*|the wall the whole world knew.', None, .28),
    ('*Twelve feet* of concrete,|with a *pipe* on top. Nothing to grab.', None, .30),
    ('At least *140 people*|lost their lives here.', 'At least one hundred forty people lost their lives here.', .34),
    ('But more than *5,000*|found a way across.', 'But more than five thousand found a way across.', .28),
    ('Then came *November 9, 1989.*|The gates *opened.*', 'Then came November ninth, nineteen eighty-nine. The gates opened.', .30),
    ("And it's easy to forget...", None, .08),
]
NIGHT = [(-900, '#07090e'), (-60, '#141a24'), (40, '#39465a'), (330, '#1a2436'), (950, '#080c16')]
CONCRETE, SAND = '#8f9296', '#c9b487'
TOWERS = (34, 854, 1674)


# --- a small 3D camera -------------------------------------------------------------
class Cam:
    """Everything is projected to pixels around the picture's centre, so f.view(0, 0, 1) shows it."""

    def __init__(self, f, x, y, z, yaw=0., pitch=0., focal=1000.):
        self.f, self.x, self.y, self.z, self.F = f, x, y, z, focal
        self.a, self.b = math.radians(yaw), math.radians(pitch)
        f.view(0, 0, 1)

    def eye(self, q):
        x, y, z = q[0] - self.x, q[1] - self.y, q[2] - self.z
        x, z = x * math.cos(self.a) - z * math.sin(self.a), x * math.sin(self.a) + z * math.cos(self.a)
        return x, y * math.cos(self.b) - z * math.sin(self.b), y * math.sin(self.b) + z * math.cos(self.b)

    def at(self, q):
        """(across, up, pixels per foot) of a point, or None behind the camera."""
        x, y, z = self.eye(q)
        return (x * self.F / z, y * self.F / z, self.F / z) if z > 1 else None

    def poly(self, p, pts, colour, a=1., edge=None, ew=1.):
        eyes, out = [self.eye(q) for q in pts], []
        for u, v in zip(eyes, eyes[1:] + eyes[:1]):                    # cut off what is behind us
            if u[2] > 1.5:
                out.append(u)
            if (u[2] > 1.5) != (v[2] > 1.5):
                k = (1.5 - u[2]) / (v[2] - u[2])
                out.append(tuple(mix(m, n, k) for m, n in zip(u, v)))
        if len(out) > 2:
            p.poly([(x * self.F / z, y * self.F / z) for x, y, z in out], colour, a, edge, ew)

    def line(self, p, u, v, colour, w=.2, a=1., least=1.):
        u, v = self.at(u), self.at(v)
        if u and v:
            p.line([u[:2], v[:2]], colour, max(least, w * (u[2] + v[2]) / 2), a)

    def box(self, p, x0, x1, y0, y1, z0, z1, tone, a=1.):
        """A solid block, lit from the front."""
        dark = tuple(v * .62 for v in col(tone)[:3])
        lite = tuple(min(1, v * 1.18) for v in col(tone)[:3])
        if self.x < x0:
            self.poly(p, [(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], dark, a)
        if self.x > x1:
            self.poly(p, [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], dark, a)
        if self.y > y1:
            self.poly(p, [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], lite, a)
        self.poly(p, [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], tone, a)

    def card(self, p, q, draw, turn=0.):
        """A flat figure standing at a point, facing us, drawn in feet."""
        at = self.at(q)
        if at and at[2] > .25:
            with p.at(at[0], at[1], turn, at[2]):
                draw(p)


def steps(far):
    """Slices along the wall, thin near us, thick far away."""
    z, out = 0., [0.]
    while z < far:
        z += max(8., z * .28)
        out.append(z)
    return out


def dog(p, t, tone='#1d1a18'):
    s = math.sin(t * 13)
    for x, k in ((-1.2, s), (-.9, -s), (.9, -s), (1.2, s)):
        p.line([(x, 1.5), (x + .35 * k, .1)], tone, .28)
    p.poly([(-1.5, 1.3), (-1.4, 2.2), (1.1, 2.4), (1.6, 1.9), (1.2, 1.25)], tone)
    p.line([(1.2, 2.1), (1.9, 2.8)], tone, .62)
    p.poly([(1.6, 2.5), (1.9, 3.2), (2.4, 3.1), (3.0, 2.7), (2.9, 2.45), (2.2, 2.35)], tone)
    p.poly([(1.75, 3.0), (1.8, 3.6), (2.1, 3.1)], tone)
    p.line([(-1.4, 2.0), (-2.2, 2.4 + .3 * s)], tone, .24)
    p.poly([(-1.2, 1.95), (.9, 2.1), (.8, 1.55), (-1.1, 1.5)], '#6a4a2c', .9)
    p.disc(2.35, 2.85, .07, '#ffd27a')


def tower(p, c, z, t, light=1.):
    """The square concrete type: a shaft with a glass cabin."""
    c.box(p, 39, 45.5, 0, 23, z, z + 6.5, '#a2a5a8')
    for y in (6, 12, 18):
        c.poly(p, [(41.7, y, z), (42.8, y, z), (42.8, y + 1.6, z), (41.7, y + 1.6, z)], '#1b2027')
    c.box(p, 37.2, 47.3, 23, 25, z - 1.8, z + 8.3, '#8d9094')
    c.box(p, 37.8, 46.7, 25, 29.2, z - 1.2, z + 7.7, '#ffdf9a')
    for x in (37.8, 40.1, 42.3, 44.5, 46.7):
        c.line(p, (x, 25, z - 1.2), (x, 29.2, z - 1.2), '#3a3f45', .35)
    c.box(p, 37, 47.5, 29.2, 30.6, z - 2, z + 8.5, '#777b80')
    c.card(p, (41.4, 25, z - 1.1), lambda q: q.person(0, 0, 4.9, '#1a1e24', arms=.35 + .1 * math.sin(t)))


def beam(f, c, src, x, z, r=9., a=1.):
    """A searchlight: the cone, and the bright patch on the ground."""
    ring = [c.at((x + r * math.cos(q), .05, z + r * 1.5 * math.sin(q))) for q in np.linspace(0, 2 * math.pi, 40)]
    s = c.at(src)
    if s is None or None in ring:
        return
    pts = [q[:2] for q in ring]
    lo, hi = min(pts, key=lambda q: math.atan2(q[1] - s[1], q[0] - s[0])), max(pts, key=lambda q: math.atan2(q[1] - s[1], q[0] - s[0]))
    with f.world() as p:
        g = p.shade(s[0], s[1], (lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, [(0, '#fff3cc', .75 * a), (1, '#fff3cc', .10 * a)])
        p.poly([s[:2], lo, hi], g)
        p.poly(pts, '#fff3cc', .42 * a)
        p.lamp(s[0], s[1], 60 * max(.3, s[2] / 9), '#fff3cc', .9 * a)


def city(f, c, far=1.):
    """Dark blocks in the East, lit streets in the West, the old gate at the end of the strip."""
    with f.world() as p:
        r = np.random.default_rng(4)
        for x0, x1, tone in ((-900, 1, '#242a2c'), (99, 1100, '#3a3a40')):
            c.poly(p, [(x0, 0, 0), (x1, 0, 0), (x1, 0, 1800), (x0, 0, 1800)], tone)
        for x0, x1 in ((-27, -13), (112, 128)):                        # a street on either side
            c.poly(p, [(x0, 0, 0), (x1, 0, 0), (x1, 0, 1800), (x0, 0, 1800)], '#33383c' if x0 < 0 else '#4c4b52')
        at = c.at((-420, 0, 2600))                                     # the television tower
        if at:
            with p.at(at[0], at[1], scale=at[2]):
                p.poly([(-26, 0), (26, 0), (9, 640), (-9, 640)], '#28344a')
                p.disc(0, 690, 52, '#3b4a64')
                p.poly([(-7, 740), (7, 740), (2, 1180), (-2, 1180)], '#28344a')
                p.disc(0, 1180, 12, '#ff4a3a')
        for n in range(44):
            side = -1 if n % 2 == 0 else 1
            z = 1600 - (n // 2) * 74
            x = (-34 - 22 * r.random()) if side < 0 else (134 + 22 * r.random())
            w, h = 60 + 50 * r.random(), (38 + 40 * r.random()) * (1 if z > 200 else .55)
            x0, x1 = (x - w, x) if side < 0 else (x, x + w)
            c.box(p, x0, x1, 0, h, z, z + 44, '#1b2230' if side < 0 else '#2a2a38')
            for a in np.arange(x0 + 4, x1 - 5, 9):
                for y in np.arange(7, h - 6, 10):
                    if r.random() < (.16 if side < 0 else .62):
                        c.poly(p, [(a, y, z - .1), (a + 4.5, y, z - .1), (a + 4.5, y + 5, z - .1), (a, y + 5, z - .1)],
                               '#c9a25a' if side < 0 else ['#ffd27a', '#ffb55a', '#8fe0ff', '#ff8fb0'][int(r.random() * 4)], .9)
        c.card(p, (50, 0, 1250), gate)


def gate(p):
    for k in range(6):
        x = -92 + k * 36.8
        p.box(x - 6, 0, x + 6, 58, '#57657e')
    p.box(-106, 58, 106, 74, '#66758f')
    p.box(-50, 74, 50, 84, '#5d6c86')
    for x in (-17, -9, 9, 17):                                         # the chariot on top, only hinted at
        p.disc(x, 89, 4.6, '#5f7f86', squash=1.3)
    p.box(-20, 84, 20, 87, '#5f7f86')
    p.poly([(-5, 87), (5, 87), (2.5, 104), (-2.5, 104)], '#5f7f86')
    p.disc(0, 106, 2.8, '#5f7f86')
    p.line([(5, 90), (5, 114)], '#5f7f86', 1.6)


def strip(f, c, far=1500., lamps=1., dogs=True, spikes=True, prints=0., glow=None, person=None, towers=TOWERS):
    """The whole border in slices from far to near. `glow` lights one layer, `person` is (X, Z, tone, step)."""
    t = f.t
    with f.world() as p:
        lane = lambda x0, x1, tone, a=1., z0=0.: c.poly(p, [(x0, 0, z0), (x1, 0, z0), (x1, 0, far), (x0, 0, far)], tone, a)
        lane(0, 100, '#4b5046')
        lane(14, 22, '#5a5c58')
        lane(23, 31, '#8d7d5e')
        lane(48, 59, '#6b6e72')
        c.line(p, (53.5, .02, 0), (53.5, .02, far), '#8b8f94', .25, .6)
        lane(65, 82, SAND)
        for k in range(12):                                            # rake marks
            x = 65.8 + k * 1.4
            c.line(p, (x, .02, 0), (x, .02, 420), '#a08a5e', .16, .75)
        c.poly(p, [(85, 0, 0), (91, 0, 0), (91, 0, far), (85, 0, far)], '#15161a')
        c.poly(p, [(85, 0, 0), (89.6, -6.5, 0), (89.6, -6.5, far), (85, 0, far)], '#5c5e60')
        c.poly(p, [(89.6, -6.5, 0), (91, 0, 0), (91, 0, far), (89.6, -6.5, far)], '#2a2b2f')
        if glow:
            lane(*glow, .28 + .10 * math.sin(t * 6))
        for n in range(int(prints)):
            u, z = 66 + n * 1.75, 15 + 2.2 * math.sin(n * .8) + (.9 if n % 2 else -.9)
            ring = [(u + .75 * math.cos(q), .04, z + .36 * math.sin(q)) for q in np.linspace(0, 6.28, 12)]
            c.poly(p, ring, '#5b4623')
        cuts = steps(far)
        for n in range(len(cuts) - 2, -1, -1):
            z0, z1 = cuts[n], cuts[n + 1]
            jobs = [(abs(-c.x), lambda z0=z0, z1=z1: inner(p, c, z0, z1)), (abs(100 - c.x), lambda z0=z0, z1=z1: outer(p, c, z0, z1)),
                    (abs(10 - c.x), lambda z0=z0, z1=z1: fence(p, c, z0, z1))]
            for z in towers:
                if z0 <= z < z1:
                    jobs.append((abs(42 - c.x), lambda z=z: tower(p, c, z, t)))
            for z in range(14, 1200, 62):
                if z0 <= z < z1:
                    on = cl(lamps * 21 - (1200 - z) / 62) if lamps < 1 else 1
                    jobs.append((abs(62 - c.x), lambda z=z, on=on: lamp(p, c, z, on)))
            if spikes and z0 < 90:
                jobs.append((abs(18 - c.x), lambda z0=z0, z1=z1: mats(p, c, z0, min(z1, 90))))
            if dogs:
                for m, z in enumerate((12, 58)):
                    if z0 <= z < z1:
                        x = 27 + 2.6 * math.sin(t * 1.9 + m * 2)
                        c.line(p, (23.5, 7, z), (30.5, 7, z), '#aeb4ba', .10)
                        c.line(p, (x, 7, z), (x, 2.4, z), '#aeb4ba', .10)
                        jobs.append((0, lambda x=x, z=z, m=m: c.card(p, (x, 0, z), lambda q: flip(q, math.cos(t * 1.9 + m * 2) < 0, lambda w: dog(w, t + m)))))
            if person and z0 <= person[1] < z1:
                jobs.append((-1, lambda: c.card(p, (person[0], 0, person[1]), lambda q: q.person(0, 0, 5.8, person[2], step=person[3], arms=.3))))
            for _, go in sorted(jobs, key=lambda j: -j[0]):
                go()
    section(f, c)


def flip(p, turned, draw):
    with p.at(0, 0, sx=-1. if turned else 1.):
        draw(p)


def inner(p, c, z0, z1):
    c.box(p, -.6, 0, 0, 10, z0, z1, '#d5d8da')
    c.line(p, (0, 0, z0), (0, 10, z0), '#8a8e92', .10, .8)


def outer(p, c, z0, z1):
    c.box(p, 99.5, 100, 0, 11.2, z0, z1, '#b9bcbe')
    c.line(p, (99.5, 0, z0), (99.5, 11.2, z0), '#74777b', .10, .8)
    u, v = c.at((99.75, 11.4, z0)), c.at((99.75, 11.4, z1))
    if u and v:
        for tone, k in (('#6d7074', 1.35), ('#d9dcde', .9)):
            w0, w1 = u[2] * k / 2, v[2] * k / 2
            p.poly([(u[0], u[1] - w0), (u[0], u[1] + w0), (v[0], v[1] + w1), (v[0], v[1] - w1)], tone)
        p.disc(u[0], u[1], u[2] * .68, '#d9dcde', edge='#6d7074', ew=max(1, u[2] * .1))


def fence(p, c, z0, z1):
    c.line(p, (10, 0, z0), (10, 8, z0), '#b7bdc4', .30)
    c.line(p, (10, 8, z0), (8.7, 9.2, z0), '#b7bdc4', .22)
    for k in range(9):
        c.line(p, (10, .8 + k * .9, z0), (10, .8 + k * .9, z1), '#cfd5db', .06, .8, .7)
    c.line(p, (8.8, 9.1, z0), (8.8, 9.1, z1), '#cfd5db', .06, .8, .7)


def lamp(p, c, z, on):
    c.line(p, (62, 0, z), (62, 24, z), '#9aa0a6', .5)
    c.line(p, (62, 24, z), (66, 25, z), '#9aa0a6', .4)
    at, g = c.at((66, 24.8, z)), c.at((66, .1, z))
    if at and on > 0:
        p.disc(at[0], at[1], max(1.5, .8 * at[2]), '#fff1c4', on)
        p.lamp(at[0], at[1], 8 * at[2], '#ffdf96', .75 * on)
        with p.at(g[0], g[1]):
            p.c.scale(1, .30)
            p.lamp(0, 0, 17 * g[2], '#ffe6ac', .36 * on)


def mats(p, c, z0, z1):
    for z in np.arange(math.ceil(z1 / 2.4) * 2.4, z0 - .1, -2.4):
        for x in np.arange(14.8, 22, 1.7):
            b, q = c.at((x, 0, z)), c.at((x, 1.7, z))
            if b and q and z0 <= z < z1:
                w = .20 * b[2]
                p.poly([(b[0] - w, b[1]), (b[0] + w, b[1]), (q[0], q[1])], '#c3c9cf', edge='#2a2d31', ew=max(.5, .03 * b[2]))


def section(f, c):
    """The cut face in front: soil, foundations, cables, ditch."""
    with f.world() as p:
        ground = [(-120, 0), (85, 0), (89.6, -6.5), (91, 0), (240, 0)]
        c.poly(p, [(x, y, 0) for x, y in ground] + [(240, -260, 0), (-120, -260, 0)], '#4a3d30')
        c.poly(p, [(-120, -9, 0), (240, -9, 0), (240, -260, 0), (-120, -260, 0)], '#372d25')
        c.poly(p, [(-120, -24, 0), (240, -24, 0), (240, -260, 0), (-120, -260, 0)], '#241e1a')
        r = np.random.default_rng(6)
        for a, b, q in r.random((170, 3)):
            at = c.at((-60 + 220 * a, -2 - 46 * b, 0))
            if at:
                p.disc(at[0], at[1], (.25 + .8 * q) * at[2], ['#6a5844', '#2c241d', '#7c6a54'][int(q * 3)], .6, squash=.6)
        for x0, x1, d, tone in ((48, 59, 1.4, '#83868a'), (65, 82, 1.6, SAND), (23, 31, 1.0, '#a08d69')):
            c.poly(p, [(x0, 0, 0), (x1, 0, 0), (x1, -d, 0), (x0, -d, 0)], tone)
        c.poly(p, [(-1.6, 0, 0), (1, 0, 0), (1, -3.4, 0), (-1.6, -3.4, 0)], '#9da1a5')          # footing of wall one
        c.poly(p, [(-.6, 0, 0), (0, 0, 0), (0, 10, 0), (-.6, 10, 0)], '#eef0f1')
        c.poly(p, [(94.2, 0, 0), (100, 0, 0), (100, -.9, 0), (94.2, -.9, 0)], '#c9cccf')         # the foot of the L
        c.poly(p, [(99.4, 0, 0), (100, 0, 0), (100, 11.2, 0), (99.4, 11.2, 0)], '#eef0f1')
        c.poly(p, [(39, 0, 0), (45.5, 0, 0), (45.5, -.1, 0), (39, -.1, 0)], '#5a5c58')
        for x0, x1, y, tone in ((10, 42, -3.4, '#d0503f'), (42, 62, -4.4, '#d9a53f')):            # alarm and power cables
            c.line(p, (x0, y, 0), (x1, y, 0), tone, .35)
        for x, y in ((10, -3.4), (42, -3.4), (62, -4.4)):
            c.line(p, (x, 0, 0), (x, y, 0), '#d0503f' if x < 62 else '#d9a53f', .35)
        c.poly(p, [(-120, 0, 0), (85, 0, 0), (85, .25, 0), (-120, .25, 0)], '#6d745e')


# --- flat drawings: the western wall -------------------------------------------------
@functools.lru_cache(None)
def western():
    """Thirty segments of the outer wall, seen from West Berlin. The painting is ours."""
    def paint(p):
        r = np.random.default_rng(12)
        p.box(0, 0, 120, 11.2, p.shade(0, 11, 0, 0, [(0, '#c9ccce'), (1, '#8e9194')]))
        tones = ['#e0483a', '#f0b429', '#3aa0d8', '#46b36b', '#e87bb0', '#7a56c4', '#f07f2e']
        for n in range(46):
            x, y, s = 2 + 116 * r.random(), 1 + 8.4 * r.random(), 1.2 + 2.6 * r.random()
            tone, kind = tones[int(r.random() * 7)], n % 5
            if kind == 0:
                p.disc(x, y, s, tone, .92)
                p.disc(x, y, s * .6, tones[(n + 3) % 7], .95)
            elif kind == 1:
                p.line([(x + k * .9, y + 1.1 * s * .4 * (-1) ** k) for k in range(8)], tone, .75)
            elif kind == 2:
                q = [(x + s * (1 if k % 2 == 0 else .45) * math.sin(k * math.pi / 5), y + s * (1 if k % 2 == 0 else .45) * math.cos(k * math.pi / 5)) for k in range(10)]
                p.poly(q, tone, .95)
            elif kind == 3:
                p.disc(x - s * .42, y + s * .3, s * .52, tone)          # a heart
                p.disc(x + s * .42, y + s * .3, s * .52, tone)
                p.poly([(x - s * .90, y + s * .12), (x + s * .90, y + s * .12), (x, y - s)], tone)
            else:
                p.poly([(x - s, y - s * .6), (x + s, y - s * .8), (x + s * .8, y + s * .7), (x - s * .7, y + s * .9)], tone, .9)
        for x in np.arange(0, 120.1, 3.94):
            p.line([(x, 0), (x, 11.2)], '#5d6063', .10)
        p.box(0, 10.7, 120, 12.05, p.shade(0, 12, 0, 10.7, [(0, '#e9ebec'), (.5, '#b4b7ba'), (1, '#6d7074')]))
    return Art(0, 0, 120, 12.1, 26, paint, grain=.05)


def dusk(f, lit=0.):
    f.sky([(-60, '#17191d'), (0, tuple(mix(a, b, lit) for a, b in zip((.30, .36, .46), (.86, .52, .30)))), (18, tuple(mix(a, b, lit) for a, b in zip((.16, .21, .32), (.36, .24, .36)))),
           (70, '#0b1020')], .5)


def draw(f):
    i, u = f.i, None
    if i in (0, 14):
        k = cl(f.t / 3) if i == 0 else 0
        f.view(0, 0, 1)
        f.sky(NIGHT, .6)
        c = Cam(f, 50, 74 - 3 * k, -88 + 6 * k, 0, -25)
        city(f, c)
        strip(f, c, person=(-9, 8, '#ffd27a', 0))
        s = math.sin(f.t * 1.5 + .4)
        beam(f, c, (42.3, 28, TOWERS[0]), 24 + 17 * s, 26 + 8 * math.cos(f.t * .9), 8)
        with f.world() as p:
            for x, h in ((0, 10), (100, 12)):                          # both walls glow at the cut
                c.poly(p, [(x - 1.0, 0, 0), (x + .6, 0, 0), (x + .6, h, 0), (x - 1.0, h, 0)], RED, .75 + .25 * math.sin(f.t * 6))
        f.bloom(.55, 165)
        for n, x in ((1, 3.5), (2, 96.5)):
            at = c.at((x, 13, 0))
            f.label(str(n), at[0], at[1], 170, RED, 1, dy=-6)
        if i == 0:
            f.big(0, 'TWO WALLS', 300, 210, WHITE, delay=-.3)
    elif i == 1:
        u = f.since(1)
        f.view(0, 0, 1)
        f.sky(NIGHT, .6)
        k = ss(u / 2.6)
        c = Cam(f, mix(50, 46, k), mix(71, 26, k), mix(-82, -58, k), 0, mix(-25, -9, k))
        city(f, c)
        strip(f, c, person=(-9, 8, '#ffd27a', 0))
        beam(f, c, (42.3, 28, TOWERS[0]), 26 + 18 * math.sin(f.t * 1.5 + .4), 26, 8)
        with f.world() as p:
            c.poly(p, [(.4, .1, 0), (99, .1, 0), (99, .1, 900), (.4, .1, 900)], RED, (.20 + .08 * math.sin(f.t * 5)) * f.k(1, .5, .4))
        f.bloom(.55, 165)
        f.big(1, 'THE DEATH STRIP', 300, 150, RED, delay=.6)
    elif i in range(2, 9):
        layer(f, i)
    elif i == 9:
        u = f.since(9)
        f.view(mix(24, 31, eo(u / 3)), 7.4, mix(47, 37, eo(u / 1.6)))
        dusk(f)
        with f.world() as p:
            for n in range(9):                                         # the East behind it
                x, h = -30 + n * 17, 20 + 9 * math.sin(n * 2.1)
                p.box(x, 0, x + 13, h, '#1a2130')
                for a in range(3):
                    p.box(x + 2 + a * 3.8, h - 6, x + 4 + a * 3.8, h - 3.6, '#c9a25a', .8 if (n + a) % 3 == 0 else .1)
            p.box(14, 8, 18, 17, '#8d9094')
            p.box(12.6, 17, 19.4, 20.2, '#ffdf9a')
            p.box(12.2, 20.2, 19.8, 21.2, '#777b80')
            p.box(-60, -40, 140, 0, p.shade(0, 0, 0, -16, [(0, '#5b5c60'), (1, '#141518')]))
        f.art(western(), -26, 0)
        with f.world() as p:
            for n, (x, t, h) in enumerate(((19, '#c9483a', 5.7), (23, '#3a6fb0', 5.4), (44, '#e0a030', 5.8), (48.5, '#46805a', 5.3))):
                p.person(x, -1.6, h, t, arms=(.75 if n == 2 else .15) + .05 * math.sin(f.t * 3 + n), face=1 if n < 2 else -1)
            p.box(45.3, 3.0, 46.5, 3.9, '#15161a')                     # a camera
        f.bloom(.35, 200)
        f.hud('OBSTACLE', '9', 'THE FAMOUS WALL')
    elif i == 10:
        u = f.since(10)
        f.view(.9, 5.3, mix(64, 70, ss(u / 3)))
        dusk(f)
        with f.world() as p:
            p.box(-40, -30, 40, 0, p.shade(0, 0, 0, -8, [(0, '#4a3d30'), (1, '#1d1814')]))
            p.box(-40, -.12, 40, .12, '#6d745e')
            tone = p.shade(0, 0, 1.2, 0, [(0, '#f2f4f5'), (1, '#a4a8ac')])
            p.poly([(-5.8, -.9), (.7, -.9), (.7, 11.2), (0, 11.2), (-.12, .2), (-5.8, 0)], tone, edge='#4c5054', ew=.06)      # the L in section
            r = np.random.default_rng(3)
            for a, b, q in r.random((150, 3)):
                p.disc(.02 + .62 * a, 11 * b, .03 + .06 * q, '#7d8286', .7)
            p.line([(.35, -.5), (.35, 11)], '#a0522d', .07)
            p.line([(-5.4, -.45), (.35, -.45)], '#a0522d', .07)
            p.disc(.35, 11.55, .80, '#d9dcde', edge='#4c5054', ew=.07)
            p.disc(.35, 11.55, .55, '#23262b')
            p.box(.22, 10.8, .48, 11.3, '#a4a8ac')
            hop = max(0, math.sin((u - .8) * 3.4)) if u > .8 else 0    # nobody can get a grip up there
            y = 1.9 * hop
            p.person(-2.0, y, 5.8, '#ffd27a', arms=.93, step=.5 * hop, lean=-4)
            if hop > .85:
                for a in (-.4, 0, .4):
                    p.line([(-.9 + a * .3, 10.0 + abs(a)), (-1.3 + a * 1.6, 10.7)], '#ffffff', .07)
            p.disc(.35, 11.55, 1.25, None, .8 * f.k(10, 1.7, .25), edge=RED, ew=.16)
        f.bloom(.3, 210)
        k = f.k(10, .25, .3)
        f.arrow((3.4, 6), (3.4, 11.9), GOLD, 14, k)
        f.arrow((3.4, 6), (3.4, .1), GOLD, 14, k)
        f.label('12 FT', 5.4, 5.8, 120, GOLD, k)
        f.label('PIPE', -2.3, 12.6, 110, RED, f.k(10, 1.7, .2))
    elif i == 11:
        u = f.since(11)
        f.view(0, 0, 60)
        f.sky([(-16, '#06080c'), (0, '#141b27'), (16, '#0a0e16')])
        with f.world() as p:
            p.lamp(0, 1, 13, (.75, .82, 1), .16)
            for n in range(140):                                       # one quiet window for each life
                c_, r_ = n % 10, n // 10
                x, y = -7.2 + c_ * 1.6, 7.6 - r_ * 1.02
                k = f.k(11, .012 * n, .3)
                p.box(x - .62, y - .40, x + .62, y + .40, '#1d2633', edge='#4d5b6e', ew=.05)
                p.box(x - .50, y - .29, x + .50, y + .29, '#ffe3ad', (.72 + .10 * math.sin(f.t * 2 + n)) * k)
        f.bloom(.55, 160)
        f.big(11, '140 LIVES', 350, 180, WHITE, delay=.5)
    elif i == 12:
        u = f.since(12)
        f.view(mix(24, 78, ss((u - .1) / 2.0)), -5, 17)
        f.sky([(-90, '#0b0908'), (0, '#33435a'), (24, '#141d2e'), (80, '#070b14')], .6)
        with f.world() as p:
            p.box(-90, -200, 190, 0, p.shade(0, 0, 0, -56, [(0, '#5a4a39'), (.4, '#3d3229'), (1, '#15110e')]))
            r = np.random.default_rng(6)
            for a, b, q in r.random((420, 3)):
                p.disc(-90 + 280 * a, -2 - 60 * b, .2 + .9 * q * q, ['#75614a', '#2c241d', '#8a7658'][int(q * 3)], .6, squash=.6)
            p.box(-.8, -3.4, 1, 10, '#e4e7e9')
            p.box(99.3, -.9, 100, 11.2, '#e4e7e9')
            p.disc(99.7, 11.5, .75, '#d9dcde')
            p.box(39, 0, 45.5, 23, '#8d9094')
            p.box(37.4, 23, 47, 30, '#ffdf9a')
            p.box(36.8, 30, 47.6, 31.4, '#777b80')
            p.line([(10, 0), (10, 8)], '#b7bdc4', .3)
            p.box(65, -.8, 82, .1, SAND)
            p.poly([(85, .1), (89.6, -6.5), (91, .1)], '#15161a')
            for x in (-34, 104):                                       # a cellar at each end
                p.box(x, -13, x + 27, 0, '#2c2420', edge='#8a7a66', ew=.5)
                p.box(x, 0, x + 27, 40, '#232b3a')
                p.lamp(x + 13, -4, 13, a=.6)
            path = [(-12, -8), (-2, -23), (20, -26), (80, -26), (102, -21), (112, -8)]
            p.line(path, '#17100c', 7.4)
            p.line(path, '#3a2c20', 5.0)
            for n in range(17):
                x = 4 + n * 5.8
                p.lamp(x, -24, 4.4, a=.5)
                p.disc(x, -23.4, .28, '#fff0c0')
            q = np.array(path)
            for n in range(13):                                        # going west, one behind the other
                x = 110 - ((n * 9.4 - f.t * 9) % 122)
                y = float(np.interp(x, q[:, 0], q[:, 1])) - 2.4
                with p.at(x, y):
                    crawl(p, f.t * 8 + n, ['#ffd27a', '#8fc4f0', '#f0987a'][n % 3])
        f.bloom(.45, 185)
        f.hud('MADE IT ACROSS', f'{5000 * cl(u / 1.9):,.0f}+', 'OVER, UNDER AND THROUGH', GREEN)
    else:
        u = f.since(13)
        f.view(0, 8.5, mix(33, 29, ss(u / 3)))
        dusk(f, .75)
        with f.world() as p:
            with p.at(0, 0, scale=.24):
                gate(p)
            p.lamp(0, 14, 34, (1, .72, .38), .55)
            p.box(-60, -40, 60, 0, p.shade(0, 0, 0, -16, [(0, '#5b4c44'), (1, '#141210')]))
        gap = 6.4 * ss((u - 1.35) / .8)
        f.art(western(), -120 - gap, 0)
        f.art(western(), gap, 0)
        with f.world() as p:
            p.lamp(0, 3, 6 + 2.4 * gap, (1, .86, .55), .8 * cl(gap / 4))
            for n in range(17):                                        # on top of the wall
                x = -17.6 + n * 2.2
                if abs(x) > gap + .6:
                    p.person(x, 12.0, 5.2 + .5 * math.sin(n * 3), ['#e0483a', '#f0b429', '#3aa0d8', '#e9e4d8', '#46b36b'][n % 5], arms=.80 + .16 * math.sin(f.t * 6 + n * 1.3))
            for n in range(9):                                         # through the opening
                v = (f.t * .5 + n / 9) % 1
                if gap > 3:
                    p.person((n % 5 - 2) * 2.1 * (1 + .9 * v), -3.6 * v, 5.0 + 2.2 * v, ['#f0b429', '#e9e4d8', '#e0483a', '#8fc4f0'][n % 4], step=math.sin(f.t * 8 + n), arms=.75, face=1 if n % 2 else -1)
            for n in range(12):                                        # and in front of it
                x = -18 + n * 3.3
                if abs(x) > 6.5:
                    p.person(x, -6.4 - (n % 3) * .8, 6.6, ['#2a2f3a', '#3a2a2a', '#26323a'][n % 3], arms=.82 + .14 * math.sin(f.t * 5 + n))
        f.burst(-9, 24, f.q[13][0] + 1.5, 60, 22, '#ffd27a', .28, 1.8, seed=3, gravity=10, up=False)
        f.burst(10, 27, f.q[13][0] + 1.9, 60, 22, '#8fe0ff', .28, 1.8, seed=5, gravity=10, up=False)
        f.bloom(.6, 170)
        f.hud('NOVEMBER 9, 1989', 'OPEN' if u > 1.4 else 'CLOSED', 'AFTER 28 YEARS', GREEN if u > 1.4 else RED)


def crawl(p, t, tone):
    """A plain figure on hands and knees, 5 feet long."""
    k = .5 * math.sin(t)
    p.line([(-1.3, 1.5), (1.1, 1.9)], tone, 1.0)
    p.line([(-1.3, 1.4), (-1.5 + .4 * k, .3), (-2.5 + .4 * k, .2)], tone, .62)
    p.line([(1.1, 1.7), (1.5 + .5 * k, .2)], tone, .46)
    p.disc(2.0, 2.3, .55, tone)


def layer(f, i):
    """Seven obstacles, one per line, each from closer up."""
    u = f.since(i)
    k = ss(u / 3)
    f.view(0, 0, 1)
    f.sky(NIGHT if i != 6 else [(a, tuple(v * .75 for v in col(b)[:3])) for a, b in NIGHT], .6)
    name = {2: 'WALL ONE', 3: 'SIGNAL FENCE', 4: 'SPIKES' if u < 1.1 else 'DOGS', 5: 'WATCHTOWERS', 6: 'LIGHTS', 7: 'RAKED SAND', 8: 'DITCH'}[i]
    number = {2: 1, 3: 2, 4: 3 if u < 1.1 else 4, 5: 5, 6: 6, 7: 7, 8: 8}[i]
    spot, prints, lamps, person, glow = None, 0, 1., None, None
    if i == 2:
        c = Cam(f, mix(-32, -29, k), 10, mix(-33, -29, k), 41, -2)
        person = (-7, 9, '#ffd27a', 0)
    elif i == 3:
        c = Cam(f, mix(-9, -5, k), 9.5, mix(-24, -20, k), 30, -5)
        person = (mix(3, 7.6, ss(u / 1.0)), 7, '#ffd27a', .7 * math.sin(f.t * 9) * (u < 1))
    elif i == 4:
        c = Cam(f, mix(11, 21, ss(u / 1.6)), 11, mix(-17, -20, k), mix(14, 9, k), -17)
    elif i == 5:
        v = ss((u - .75) / .8)
        c = Cam(f, mix(35, 48, v), mix(8, 210, v), mix(-38, -170, v), mix(7, 0, v), mix(11, -21, v))
        spot = (30 + 16 * math.sin(f.t * 1.8), 18, 7)
    elif i == 6:
        c = Cam(f, mix(56, 60, k), mix(36, 30, k), -62, 0, -13)
        lamps = cl(u / 1.1) * .999 + (.001 if u > 1.15 else 0)
        lamps = 1. if u > 1.1 else lamps
        glow = None
    elif i == 7:
        c = Cam(f, mix(64, 73, ss(u / 2.4)), mix(15, 13, k), -13, 0, mix(-34, -29, k))
        prints = 10 * cl((u - 1.1) / 1.5)
        person = (66 + 1.75 * prints, 15, '#ffd27a', .6 * math.sin(f.t * 10) * (0 < prints < 10)) if prints > 0 else None
    else:
        c = Cam(f, mix(70, 78, ss(u / 1.4)), 10, -38, 5, -7)
    city(f, c)
    strip(f, c, lamps=lamps, prints=prints, person=person, glow=glow)
    if spot:
        beam(f, c, (42.3, 28, TOWERS[0]), *spot)
    if i == 3:                                                         # the alarm
        on = u > 1.1
        blink = on and (f.t * 5) % 1 < .55
        with f.world() as p:
            if on:
                for n in range(9):
                    c.line(p, (10, .8 + n * .9, 0), (10, .8 + n * .9, 120), '#ff5a40', .10, .9 if blink else .35, 2)
                for z in (0, 26, 60):
                    at = c.at((10, 9.6, z))
                    p.disc(at[0], at[1], .7 * at[2], '#ff3b2e', 1 if blink else .4)
                    if blink:
                        p.lamp(at[0], at[1], 6 * at[2], (1, .18, .10), .7)
        if blink:
            f.veil('#ff2a1a', .07)
    if i == 8:
        with f.world() as p:                                           # a truck finds out
            v = ss((u - .35) / 1.0)
            x = mix(58, 82.2, v)
            tip = ss((u - 1.2) / .45)
            c.card(p, (x + 1.6 * tip, -.6 * tip, 1.0), lambda q: truck(q, f.t * 9 * (v < 1)), -27 * tip)
        if u > 1.3:
            at = c.at((88, 0, 1))
            f.puffs(at[0], at[1], 16, 130, 120, 34, '#b9a88a', .5 * max(0, 1 - (u - 1.3) / 1.6), .9, seed=4)
    f.bloom(.55, 168)
    if i == 2:
        a, b = c.at((-3.4, 0, 3)), c.at((-3.4, 10, 3))
        q = f.k(2, 1.4, .3)
        f.arrow(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b[:2], GOLD, 13, q)
        f.arrow(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), a[:2], GOLD, 13, q)
        f.label('10 FT', b[0], b[1], 110, GOLD, q, dy=-46)
    if i == 5:
        q = f.k(5, 1.35, .3)
        a, b, m = c.at((42, 0, TOWERS[0] + 12)), c.at((42, 0, TOWERS[1] - 12)), c.at((42, 0, 300))
        if q > 0:
            f.arrow(m[:2], a[:2], GOLD, 14, q)
            f.arrow(m[:2], b[:2], GOLD, 14, q)
            f.label('800 FT', m[0] - 40, m[1], 120, GOLD, q, 'r', dy=30)
    if i == 7 and prints >= 9.9:
        f.label('CAUGHT', *c.at((74, 0, 15))[:2], 130, RED, 1, dy=215)
    f.hud('OBSTACLE', str(number), name)


def truck(p, t):
    p.box(-15, 2.4, -2, 10, '#5c6b52', edge='#20261c', ew=.2, r=.4)
    p.box(-1.6, 2.4, 5.4, 8.6, '#7d8c70', edge='#20261c', ew=.2, r=.8)
    p.box(1.2, 5.6, 4.9, 8.0, '#bfe0ee', r=.3)
    p.box(5.4, 2.6, 6.4, 4.4, '#cfd5db')
    p.disc(6.0, 4.9, .55, '#fff3cc')
    for x in (-11.4, -7.8, 2.8):
        p.disc(x, 1.8, 1.8, '#15161a', edge='#5c6066', ew=.35)
        p.line([(x - 1.0 * math.cos(t), 1.8 - 1.0 * math.sin(t)), (x + 1.0 * math.cos(t), 1.8 + 1.0 * math.sin(t))], '#8b9096', .3)


def cover(f):
    f.view(0, 0, 1)
    f.sky(NIGHT, .6)
    c = Cam(f, 50, 66, -84, 0, -19)
    city(f, c)
    strip(f, c, dogs=True)
    beam(f, c, (42.3, 28, TOWERS[0]), 24, 26, 9)
    with f.world() as p:
        for x, h in ((0, 10), (100, 12)):
            c.poly(p, [(x - 1.2, 0, 0), (x + .8, 0, 0), (x + .8, h, 0), (x - 1.2, h, 0)], RED, 1)
    f.bloom(.55, 165)
    for n, x in ((1, 9), (2, 91)):
        at = c.at((x, 13, 0))
        f.label(str(n), at[0], at[1], 250, RED, 1, dy=-14)
    f.s.text('THERE WERE', 540, 350, 190, WHITE, outline=.07, fit=1000)
    f.s.text('TWO WALLS', 540, 1715, 260, GOLD, outline=.07, fit=1000)


def sound(m):
    m.score('night', 0, m.at(9), .6)
    m.score('deep', m.at(9), m.at(11), .7)
    m.score('night', m.at(11), m.at(12), 0)
    m.score('earth', m.at(12), m.seconds)
    m.fx(m.boom(2), 0, 1.)
    m.fx(m.groan(2, 58, 48), .1, .8)
    m.fx(m.whoosh(1.6, 150, 2600, False), m.at(1), .5)
    m.fx(m.boom(1.6), m.at(1) + .6, .7)
    m.fx(m.clank(140), m.at(2) + .05, .7)
    m.fx(m.ping(74), m.at(2) + 1.4, .4)
    for n in range(4):
        m.fx(m.alarm(.5, 620 if n % 2 else 520), m.at(3) + 1.1 + n * .5, 1.0)
    m.fx(m.clank(900), m.at(4) + .1, .5)
    for n, d in enumerate((1.15, 1.45, 1.95)):                         # barking, made of noise and a falling tone
        q = np.arange(int(.16 * 48000)) / 48000
        bark = np.sin(2 * np.pi * (330 * q - 520 * q * q)) * np.exp(-q * 18) + .5 * m.noise(.16)[:len(q)] * np.exp(-q * 30)
        m.fx(bark, m.at(4) + d, .9, .2 - .2 * n)
    m.fx(m.whoosh(1.4, 200, 1400), m.at(5) + .2, .4)
    m.fx(m.boom(1.6, 40), m.at(5) + .9, .7)
    for n in range(8):
        m.fx(m.clank(1200), m.at(6) + .08 + n * .13, .28, n / 4 - .9)
    m.fx(m.rush(m.at(7) - m.at(6), 90, 260), m.at(6), .3)
    for n in range(10):
        m.fx(m.knock(120), m.at(7) + 1.1 + n * .15, .45, n / 5 - 1)
    m.fx(m.horn(1.2, 87), m.at(8) + .3, .4)
    m.fx(m.explosion(1.8), m.at(8) + 1.25, .7)
    m.fx(m.clank(110), m.at(8) + 1.3, .8)
    m.fx(m.boom(2, 36), m.at(9) + .6, 1.)
    m.fx(m.ping(76), m.at(10) + .25, .4)
    m.fx(m.clank(260), m.at(10) + 1.7, .7)
    m.fx(m.bell(2.8, 294), m.at(11) + .1, .8)
    for n in range(12):
        m.fx(m.knock(150), m.at(12) + .1 + n * .19, .30, n / 6 - 1)
    m.fx(m.crowd(m.at(14) - m.at(13)), m.at(13) + .8, .7)
    m.fx(m.crack(), m.at(13) + 1.4, .8)
    for d in (1.5, 1.9):
        m.fx(m.explosion(1.6), m.at(13) + d, .35)
    m.fx(m.bell(2, 587), m.at(13) + 1.5, .5)
