"""U-1206, lost off Scotland after trouble with a high-pressure toilet. Units are feet, y = 0 is the axis of the pressure hull, bow to the right."""
import functools
import math

import cv2
import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, cl, eo, mix, ss

ID = 'u-boat-toilet'
TOPIC = 'U-1206'
TITLE = 'A Broken Toilet Brought Down This Submarine'
ABOUT = ('In April 1945 the German submarine U-1206 was 200 feet down off Scotland when seawater came in at the forward toilet and reached the batteries. '
         'This cutaway shows how one leak ended a 220-foot boat. Who was to blame was never settled: the captain reported a failed repair, '
         'others said the wrong valve was opened. The rooms are simplified.')
TAGS = ['U-Boat', 'Submarine', 'World War II', 'U-1206', 'How It Happened']
SOURCES = [
    ('April 14, 1945, 200 feet deep, leak in the forward section, chlorine, 220 feet long, scuttled', 'https://en.wikipedia.org/wiki/German_submarine_U-1206'),
    ('Wrong valve version, batteries under the toilet, surfaced beneath an enemy aircraft, unable to dive', 'https://www.uboat.net/boats/patrols/patrol_3215.html'),
    ('The captain reported a repair to the outboard vent, no proof for either version, crew of 50', 'https://www.todayifoundout.com/index.php/2019/07/that-time-a-wwii-german-u-boat-sank-as-a-result-of-flushing-a-toilet/'),
    ('Four liferafts, three men drowned at the shore', 'https://www.scottishshipwrecks.com/u-1206/'),
    ('Pressure grows by 14.7 pounds per square inch every 33 feet, so about 90 at 200 feet', 'https://oceanservice.noaa.gov/facts/pressure.html'),
]
LINES = [
    ('A broken *toilet*|brought down this *submarine.*', None, .30),
    ('April 1945. A German U-boat|is hiding off *Scotland.*', 'April nineteen forty-five. A German U-boat is hiding off Scotland.', .28),
    ("It's *200 feet* down,|with about *fifty* men inside.", "It's two hundred feet down, with about fifty men inside.", .28),
    ('Here, the sea pushes with *90 pounds*|on every square inch.', 'Here, the sea pushes with ninety pounds on every square inch.', .28),
    ('So a flush has to|*beat the ocean.*', None, .28),
    ('But at the front toilet,|something goes *wrong.*', None, .24),
    ('The sea comes *in...*|and runs down through the floor.', None, .28),
    ('Guess what is under there?|The *batteries.*', None, .28),
    ('Salt water and battery acid|make *chlorine gas.*', None, .30),
    ('Now they have to go *up,*|or choke.', None, .28),
    ('And right above them...|is an enemy *plane.*', None, .28),
    ("After the bombs, she can't dive.|The crew takes to the *rafts.*", None, .30),
    ('*Three men* drowned.|The others were captured.', None, .34),
    ('The captain blamed a *repair.*|Others blamed the *captain.*', None, .30),
    ('Either way...', None, .08),
]
UPS, LOWS = ([-110, -103, -80, 60, 96, 108, 110], [3.0, 6.0, 8.8, 9.4, 11, 12, 12]), ([-110, -100, -78, -50, 60, 82, 98, 106, 110], [2, -3, -7.8, -9.6, -9.8, -8.8, -4.6, 2, 12])
top, low = (lambda x: float(np.interp(x, *UPS))), (lambda x: float(np.interp(x, *LOWS)))
pr = lambda x: float(np.interp(x, [-90, -60, -24, 56, 90], [3.8, 6.2, 7.7, 7.7, 5.0]))
XS = np.linspace(-110, 110, 150)
OUTER = [(x, top(x)) for x in XS] + [(x, low(x)) for x in XS[::-1]]
PX = np.linspace(-90, 90, 90)
PRESSURE = [(x, pr(x)) for x in PX] + [(x, -pr(x)) for x in PX[::-1]]
FLOOR = -1.8
ROOMS = [(-90, -58, '#3d4a52'), (-58, -30, '#4a4038'), (-30, -2, '#5a4a36'), (-2, 19, '#37474a'), (19, 49.5, '#5b4630'), (49.5, 57, '#7d8f8e'), (57, 90, '#46525a')]
WC = 53.2
DEEP = [(-420, '#010a12'), (-60, '#04202e'), (60, '#0a4152'), (190, '#1f7d8c'), (201, '#7fc6c8')]
STEEL = '#5b6770'


def tower(p, tone='#59646c'):
    p.poly([(1, 9), (20, 9), (18.5, 17.4), (4.4, 17.4), (3.4, 13), (-9, 13), (-9, 9)], tone, edge='#2c343a', ew=.25)
    for x in (-8.6, -5.5, -2.4, .6):
        p.line([(x, 13), (x, 16)], '#39434a', .18)
    p.line([(-8.8, 16), (3.6, 16)], '#39434a', .2)
    p.line([(-6, 13), (-6, 15), (-11.5, 16)], '#2c343a', .45)
    p.line([(9.4, 17), (9.4, 24)], '#7d8a92', .6)
    p.box(8.9, 23.4, 10.4, 24.4, '#39434a')


def fittings(p, gun=True):
    p.poly([(-104, 1.6), (-110, 7), (-113, 7), (-110.5, -6.5), (-104, -5.5)], '#3b464d')
    p.poly([(-101, -4.4), (-104.5, -1.2), (-104.5, -7.8)], '#9a7a3a')
    p.line([(96, 11), (13, 24)], '#25313a', .12)
    p.line([(-10, 16), (-100, 6)], '#25313a', .12)
    if gun:
        p.poly([(31, top(31)), (41, top(41)), (40, 11), (32, 11)], '#46525a')
        p.line([(33, 11.4), (46, 12.4)], '#39434a', .7)


@functools.lru_cache(None)
def skin():
    def paint(p):
        fittings(p)
        tower(p)
        p.poly(OUTER, p.shade(0, 11, 0, -10, [(0, '#8b98a0'), (.35, '#5f6c75'), (1, '#262f36')]), edge='#20282e', ew=.3)
        with p.clip(OUTER):
            for x in range(-108, 110, 9):
                p.line([(x, -11), (x, 12)], '#2c353c', .09, .6)
            for y in (-4, 1.5, 6.6):
                p.line([(-108, y), (108, y)], '#2c353c', .09, .6)
            for x in range(-92, 100, 5):
                p.box(x, 7.2, x + 2.4, 7.9, '#1a2126')
            p.poly([(-60, -9.8), (55, -9.8), (45, -5.2), (-50, -5.2)], '#46525b', edge='#2a333a', ew=.2)
    return Art(-116, -12, 114, 26, 16, paint, grain=.07)


def bunk(p, x0, x1, y, tone='#b9b09a'):
    p.box(x0, y, x1, y + .5, '#2c2620')
    p.box(x0 + .2, y + .5, x1 - .2, y + 1.15, tone)
    p.box(x0 + .3, y + 1.0, x0 + 1.6, y + 1.7, '#efe8d8', r=.3)


def battery(p, x0, x1):
    p.box(x0, -6.5, x1, FLOOR - .7, '#141a1e')
    n = max(1, int((x1 - x0) / 1.9))
    w = (x1 - x0) / n
    for k in range(n):
        a = x0 + k * w
        p.box(a + .16, -6.3, a + w - .16, -3.1, p.shade(a, 0, a + w, 0, [(0, '#2a3a34'), (.4, '#5c7a68'), (1, '#22302b')]), edge='#0c1210', ew=.08)
        p.box(a + .4, -3.1, a + .7, -2.75, '#c98a3c')
        p.box(a + w - .7, -3.1, a + w - .4, -2.75, '#c98a3c')


def toilet(p, x=WC, y=FLOOR):
    """Bowl to the left, cistern and pipework against the right wall."""
    p.poly([(x - .75, y), (x + .85, y), (x + .6, y + .8), (x + .5, y + 1.1), (x - .4, y + 1.1), (x - .55, y + .7)], '#cfd8dc')
    p.poly([(x - 1.25, y + 1.75), (x + 1.0, y + 1.75), (x + .75, y + 1.1), (x - .55, y + 1.0), (x - 1.05, y + 1.3)], p.shade(x - 1.2, 0, x + 1, 0, [(0, '#ffffff'), (1, '#a9b8be')]), edge='#5a6a72', ew=.06)
    p.box(x - 1.32, y + 1.72, x + 1.0, y + 1.95, '#6b4526', r=.1)
    with p.at(x + 1.0, y + 1.9, 98):
        p.box(0, 0, 1.9, .2, '#7d5230', r=.1)


def pipes(p):
    x = WC
    p.line([(x + .5, FLOOR + .5), (x + 2.5, FLOOR + .5), (x + 2.5, 8.6)], '#2c3a40', .74, round_=False)
    p.line([(x + .5, FLOOR + .5), (x + 2.5, FLOOR + .5), (x + 2.5, 8.6)], '#a8703c', .52, round_=False)
    p.line([(x + .5, FLOOR + .58), (x + 2.42, FLOOR + .58), (x + 2.42, 8.6)], '#e0a869', .12, round_=False)
    for y in (.4, 2.6, 4.8):
        p.box(x + 2.05, y - .3, x + 2.95, y + .3, '#5a4630', edge='#2a2016', ew=.06)


def wheel(p, x, y, r=.62, turn=0., tone='#c8402e'):
    with p.at(x, y, turn):
        p.disc(0, 0, r, None, edge=tone, ew=r * .26)
        for a in (0, 60, 120):
            c, s = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
            p.line([(-c, -s), (c, s)], tone, r * .16)
        p.disc(0, 0, r * .24, '#e8d9b8')


VALVES = (.4, 2.6, 4.8)


@functools.lru_cache(None)
def inside():
    def paint(p):
        fittings(p, False)
        tower(p, '#3d484f')
        p.poly(OUTER, '#0d1a21', edge='#a9b7bf', ew=.45)
        with p.clip(OUTER):
            for x in range(-104, 108, 6):
                p.line([(x, -11), (x, 12)], '#22333d', .2)
        p.poly(PRESSURE, '#1b2329')
        with p.clip(PRESSURE):
            for x0, x1, tone in ROOMS:
                p.box(x0, FLOOR, x1, 9, p.shade(0, 8, 0, FLOOR, [(0, tone), (1, tuple(int(tone[k:k + 2], 16) / 255 * .62 for k in (1, 3, 5)))]))
                p.box(x0, -9, x1, FLOOR, '#10171b')
            for x in np.arange(-88, 90, 3.0):               # frames of the pressure hull
                p.line([(x, 5.9), (x, 8)], '#20292e', .22)
            for y, tone in ((5.7, '#8a6a42'), (5.2, '#6f8088'), (6.2, '#a04a34')):
                p.line([(-86, y), (88, y)], tone, .2)
            battery(p, -28, -4)
            battery(p, 21, 55.5)
            for x in range(-86, -32, 8):                     # fuel and trim tanks
                p.box(x, -6, x + 6.6, -3, '#4a3c2a', r=.6)
            for x in range(60, 88, 8):
                p.box(x, -5.4, x + 6.6, -3, '#29424e', r=.6)
            for x in (-82, -73):                             # electric motors
                p.disc(x, .9, 2.6, '#7a868d', edge='#28323a', ew=.3)
                p.box(x - .5, -1.7, x + 5.5, 3.4, '#64727a', r=.8)
                for k in range(5):
                    p.line([(x + .3 + k, -1.5), (x + .3 + k, 3.2)], '#39454c', .2)
            p.box(-66, FLOOR, -60, 4, '#2b353b')
            for k in range(8):
                p.disc(-65 + k % 4 * 1.4, 3 - k // 4 * 1.6, .45, '#e8e0c8')
            p.box(-55, FLOOR, -34, 2.5, '#6d7478', edge='#262c30', ew=.2)      # diesel engine
            for k in range(6):
                p.box(-54 + k * 3.4, 2.5, -51.6 + k * 3.4, 4.1, '#8d9599', edge='#262c30', ew=.15, r=.3)
                p.disc(-52.8 + k * 3.4, .4, .8, '#3a4246')
            for y in (-1.0, 2.0, 4.6):                       # petty officers, galley
                bunk(p, -21, -13, y)
                bunk(p, -12.6, -4.6, y, '#8f9c8a')
            p.box(-29, FLOOR, -23.4, 1.4, '#c3c9cc')
            p.box(-28.4, 1.4, -26.2, 2.3, '#7d868b')
            p.box(5, FLOOR, 16, 1.6, '#4c5a60')              # control room
            for k in range(9):
                p.disc(5 + k * 1.25, 3.9, .5, '#e8e0c8', edge='#1d2529', ew=.14)
            for k in range(5):
                wheel(p, 6 + k * 2.2, 2.1, .7, tone=('#c8402e', '#3a7a52', '#d0b04a')[k % 3])
            p.line([(9.4, -5), (9.4, 17)], '#b9c4ca', .9)
            p.line([(1.0, FLOOR), (1.0, 9)], '#8a9298', .2)
            p.line([(2.2, FLOOR), (2.2, 9)], '#8a9298', .2)
            for y in np.arange(-1, 8, .9):
                p.line([(1.0, y), (2.2, y)], '#8a9298', .16)
            for y in (-.9, 2.6):                             # officers
                bunk(p, 21, 29, y, '#5d7a94')
                bunk(p, 40.4, 48.6, y, '#5d7a94')
            p.box(31, .8, 38.4, 1.15, '#8a5a34')
            p.line([(34.7, .8), (34.7, FLOOR)], '#5a3a20', .4)
            for x in (22, 26, 43, 46):                       # food hangs everywhere
                p.line([(x, 5.4), (x, 4.7)], '#c9b48a', .1)
                p.disc(x, 4.2, .55, '#9a4a34', squash=1.3)
            for y in (-1.2, 3.0):                            # bow torpedo room
                p.box(62, y, 84, y + 1.7, '#8a7a4a', r=.85)
                p.poly([(62, y + .1), (62, y + 1.6), (59.6, y + 1.2), (59.6, y + .5)], '#6d6038')
            bunk(p, 60, 68, 1.2)
            bunk(p, 70, 78, 1.2)
            for x, y0, y1 in ((-58, 9, 0), (-30, 9, 0), (-2, 9, 0), (19, 9, 0), (49.5, 9, 0), (57, 9, 0)):
                p.box(x - .28, -8, x + .28, 8.4, '#8d9aa1')
                if x < 48:
                    p.box(x - .3, FLOOR + .5, x + .3, 4.2, '#141b1f', r=.3)
            p.box(-90, FLOOR - .32, 90, FLOOR, '#96a3a9')
            for x0, x1, _ in ROOMS:
                p.lamp((x0 + x1) / 2, 6, 11, (1, .84, .55), .42)
                p.disc((x0 + x1) / 2, 6, .35, '#fff2cc')
            tiles(p)
            pipes(p)
            toilet(p)
            for y in VALVES:
                wheel(p, WC + 2.5, y)
        p.box(88, -2.4, 104, -.4, '#6d7a82')
        p.box(88, 1.2, 106, 3.2, '#6d7a82')
        p.poly(PRESSURE, None, edge='#dfe7eb', ew=.5)
        for x, tone, st in ((-70, '#1c3557', 0), (-44, '#7a4a24', .3), (-31.8, '#1c3557', 0), (4.2, '#1c3557', .2), (13.6, '#d9dde0', 0), (17.4, '#1c3557', 0),
                            (32.5, '#1c3557', 0), (37, '#7a4a24', 0), (72.5, '#1c3557', .2), (81, '#7a4a24', 0)):
            p.person(x, FLOOR, 5.7, tone, step=st)
    return Art(-116, -12, 114, 26, 24, paint)


def tiles(p):
    x0, x1 = 49.8, 56.7
    p.box(x0, FLOOR, x1, 7.7, p.shade(0, 7.7, 0, FLOOR, [(0, '#6f8a88'), (1, '#b7cbc6')]))
    for y in np.arange(FLOOR, 7.7, .8):
        p.line([(x0, y), (x1, y)], '#5f7a78', .05, .7)
    for x in np.arange(x0, x1, .8):
        p.line([(x, FLOOR), (x, 7.7)], '#5f7a78', .05, .7)
    p.lamp(51.6, 6.4, 5, (1, .92, .7), .7)
    p.disc(51.6, 6.6, .28, '#fffbe0')


@functools.lru_cache(None)
def closeup():
    """The same place again, sharp enough to fill the picture."""
    def paint(p):
        box = [(41, -9), (66, -9), (66, 9.6), (41, 9.6)]
        with p.clip(box):
            p.box(41, -9.9, 66, 9.6, '#0d1a21')
            p.box(41, -7.7, 66, 7.7, '#1b2329')
            p.box(41, FLOOR, 49.5, 7.7, p.shade(0, 8, 0, FLOOR, [(0, '#6a5238'), (1, '#3a2c1e')]))
            p.box(57, FLOOR, 66, 7.7, p.shade(0, 8, 0, FLOOR, [(0, '#56636b'), (1, '#2a3338')]))
            for y in (-.9, 2.6):
                bunk(p, 40.4, 48.6, y, '#5d7a94')
            p.box(62, -1.2, 70, .5, '#8a7a4a')
            p.poly([(62, -1.1), (62, .4), (59.4, .1), (59.4, -.7)], '#6d6038')
            p.box(62, 3.2, 70, 4.9, '#8a7a4a')
            p.poly([(62, 3.3), (62, 4.8), (59.4, 4.5), (59.4, 3.7)], '#6d6038')
            for y, tone in ((5.7, '#8a6a42'), (6.2, '#a04a34')):
                p.line([(40, y), (49, y)], tone, .2)
                p.line([(57, y), (67, y)], tone, .2)
            battery(p, 40.5, 57)
            p.box(57, -6.4, 66, -2.6, '#29424e')
            tiles(p)
            pipes(p)
            toilet(p)
            for x in (49.5, 57):
                p.box(x - .28, -7.7, x + .28, 7.7, p.shade(x - .3, 0, x + .3, 0, [(0, '#b7c4ca'), (1, '#6a777e')]))
            p.box(41, FLOOR - .34, 66, FLOOR, '#a9b6bc')
            for k in range(26):
                p.disc(41.4 + k, FLOOR - .17, .07, '#4a565c')
            p.box(41, 7.5, 66, 8.0, '#dfe7eb')
            p.box(41, -8.0, 66, -7.5, '#dfe7eb')
            p.box(WC + 2.2, 7.4, WC + 2.8, 9.4, '#a8703c')
            for x in range(42, 66, 3):
                p.box(x, 7.0, x + .3, 7.5, '#8d9aa1')
                p.box(x, 8.0, x + .16, 9.5, '#3a4a54')
            p.box(41, 9.25, 66, 9.5, '#7a868d')
    return Art(41, -9.9, 66, 9.6, 78, paint)


def sea(f, bubbles=1.):
    f.sky(DEEP)
    with f.world() as p:
        for k in range(7):                                    # light from the surface
            x = -130 + k * 44 + 8 * math.sin(f.t * .4 + k)
            p.poly([(x, 200), (x + 16, 200), (x - 40, -40), (x - 82, -40)], p.shade(0, 200, 0, -40, [(0, '#d8fff4', .13), (1, '#d8fff4', 0)]))
    if bubbles:
        f.rain(50, -14, .5, '#bfeef0', 60, -60, -120, 120, .35 * bubbles, seed=4)


def surface(f, y=200, dusk=0.):
    """Waves seen from the side, at the top of the deep."""
    with f.world() as p:
        q = [(x, y + 1.5 * math.sin(x * .11 + f.t * 1.4) + .8 * math.sin(x * .27 - f.t * 2)) for x in np.linspace(-260, 260, 120)]
        p.line(q, '#e6fbf6', .9, .85)


def coast(p, x=-150, y=200):
    p.poly([(x - 200, y - 6), (x - 200, y + 74), (x - 40, y + 66), (x + 10, y + 52), (x + 34, y + 38), (x + 44, y - 6)], '#2d3a38')
    p.poly([(x - 200, y + 74), (x - 40, y + 66), (x + 10, y + 52), (x + 34, y + 38), (x + 30, y + 34), (x - 44, y + 58), (x - 200, y + 66)], '#4c6650')
    p.box(x - 6, y + 52, x + 4, y + 104, '#d9d4c8')
    p.box(x - 6, y + 66, x + 4, y + 78, '#a8402f')
    p.box(x - 8, y + 104, x + 6, y + 107, '#39434a')
    p.box(x - 4.6, y + 107, x + 2.6, y + 114, '#ffe9a8')
    p.poly([(x - 7, y + 114), (x + 5, y + 114), (x - 1, y + 120)], '#39434a')


def spray(f, k, x=WC - .1, y=FLOOR + 1.9, h=4.6):
    """Seawater shooting out of the bowl."""
    if k <= 0:
        return
    r = np.random.default_rng(5)
    with f.world() as p:
        for n in range(7):
            s = (n - 3) / 3
            wob = .12 * math.sin(f.t * 17 + n)
            pts = [(x + s * .5 + (s * 2.0 + wob) * u, y + h * k * (2.1 * u - 1.35 * u * u) * (1 - .22 * abs(s))) for u in np.linspace(0, 1, 9)]
            p.line(pts, '#9fe4ee', .42 - .06 * abs(s), .55)
            p.line(pts[:7], '#f2ffff', .16, .9)
        for b, d, e in r.random((60, 3)):
            u = (b + f.t * (1.2 + d)) % 1
            a = (e - .5) * 2
            p.disc(x + a * 3.0 * u, y + h * k * (1.1 + .3 * d) * (4 * u * (1 - u)) * (1 - .4 * abs(a)) * .82, .07 + .1 * d, '#f2ffff', .9)


def flood(f, k, x0=49.8, x1=56.7):
    """Water standing on the floor and dripping between the plates into the battery."""
    if k <= 0:
        return
    with f.world() as p:
        q = [(x, FLOOR + .75 * k + .10 * math.sin(x * 3 + f.t * 7)) for x in np.linspace(x0, x1, 26)]
        p.poly(q + [(x1, FLOOR), (x0, FLOOR)], '#3fa9bd', .72)
        p.line(q, '#e9ffff', .08, .9)


def drips(f, k):
    if k <= 0:
        return
    r = np.random.default_rng(8)
    with f.world() as p:
        for n, (b, d) in enumerate(r.random((22, 2))):
            x = 42 + n * .7
            u = (b + f.t * (1.1 + .6 * d)) % 1
            p.line([(x, FLOOR - .4 - 3.2 * u), (x, FLOOR - 1.1 - 3.2 * u)], '#a9eef6', .13, .9 * k)
        q = [(x, -6.4 + 2.3 * k + .07 * math.sin(x * 4 + f.t * 5)) for x in np.linspace(40.5, 56.7, 40)]
        p.poly(q + [(56.7, -6.5), (40.5, -6.5)], '#3fa9bd', .5)
        p.line(q, '#d8fbff', .07, .8)


def gas(f, k, x0=41, x1=57, y0=-5., rise=10., n=60):
    if k > 0:
        f.puffs((x0 + x1) / 2, y0, n, rise, (x1 - x0) * .75, 1.5, '#b7e04a', .42 * k, .33, seed=6)
        f.puffs((x0 + x1) / 2, y0, n // 2, rise * .8, (x1 - x0) * .7, 2.1, '#7fb82e', .32 * k, .22, seed=9)


def raft(p, x, y, n, tone):
    p.poly([(x - 7, y + 1.8), (x + 7, y + 1.8), (x + 5.8, y - .8), (x - 5.8, y - .8)], '#d08a2c', edge='#6a4212', ew=.2)
    for k in range(n):
        p.person(x - 4.8 + k * 9.6 / max(1, n - 1), y + .4, 4.4, tone, arms=.5 if k % 2 else .15, face=1 if k % 2 else -1)


def plane(p, x, y, s=1., tone='#1f2a30'):
    """A four-engined patrol bomber from the side: a plain silhouette."""
    with p.at(x, y, -3, scale=s):
        p.poly([(2, 3.4), (12, 3.6), (4, 12), (-3, 12)], '#141b20')           # the far wing
        p.poly([(-31, 1), (-29, 3), (-10, 4.6), (18, 4.4), (27, 2.6), (30, .4), (27, -1.8), (12, -3), (-12, -2.4)], tone)
        p.poly([(-33, 1.6), (-31.6, 11), (-26.6, 11), (-24, 2.6)], tone)
        p.poly([(-36, 3.0), (-22, 3.0), (-22, 2.1), (-36, 2.1)], tone)
        p.poly([(-6, 3.4), (8, 3.4), (9, 2.0), (-6, 1.6)], '#3a4850')
        p.poly([(-5, 3.0), (11, 3.2), (3, -13), (-6, -13)], '#33424b')         # the near wing with two engines
        for ex, ey, r in ((9.6, -2.2, 1.0), (6.6, -8, 1.2)):
            p.box(ex - 7, ey - 1.5 * r, ex + 3, ey + 1.5 * r, '#1a2329', r=1.4)
            p.disc(ex + 3.6, ey, 4.2 * r, '#dfe7ea', .32)
            p.disc(ex + 3.4, ey, .7, '#0f1519')
        p.poly([(21, 4.0), (26, 2.9), (24.6, 2.0), (20, 2.4)], '#a9d8e6')


def magnified(f, y0, y1, r, u=0., z=4.75):
    """The whole boat with one spot blown up in a round window below it: y0 and y1 are screen heights, r the window's radius."""
    f.view(0, 0, z, y0)
    f.sky([(-420, '#010a12'), (-110, '#04202e'), (20, '#0f5a6a'), (110, '#2f9aa2')])
    with f.world() as p:
        for k in range(7):
            x = -130 + k * 44 + 8 * math.sin(f.t * .4 + k)
            p.poly([(x + 28, 190), (x + 44, 190), (x - 30, -200), (x - 72, -200)], p.shade(0, 190, 0, -160, [(0, '#d8fff4', .24), (1, '#d8fff4', 0)]))
    f.art(skin(), 0, 0, -5 - .8 * math.sin(f.t * 1.5), tone=(1.12, 1.16, 1.2))
    f.puffs(50, 6, 26, 40, 14, 5, '#e9ffff', .6, .7, seed=7)
    f._bake()
    whole = f.img
    f.view(52.4, 2.0, r / 6.4 + 2 * u, y1)
    f.shake(5)
    f.sky([(-20, '#04202e'), (20, '#04202e')])
    f.art(inside(), 0, 0)
    f.art(closeup(), 0, 0)
    with f.world() as p:
        for n, y in enumerate(VALVES):
            wheel(p, WC + 2.5, y, .72, 60 * f.t * (n + 1), '#ff4a34')
        p.person(48.2, FLOOR, 5.8, '#16283f', step=-.4, arms=.86, lean=8)
        p.person(59.0, FLOOR, 5.8, '#7a4a24', step=.5, arms=.95, lean=-6, face=-1)
    flood(f, 1, 41, 66)
    gas(f, .8, 44, 56, -5, 6, 40)
    spray(f, 1.05)
    drips(f, 1)
    f.bloom(.45, 185)
    lens = np.zeros(f.img.shape[:2], np.uint8)
    cv2.circle(lens, (540, y1), r, 255, -1, cv2.LINE_AA)
    k = (lens / 255.)[..., None]
    f.img = (whole * (1 - k) + f.img * k).astype(np.uint8)
    c = f.s.c
    sx, sy = 540 + 53 * z, y0 + 20
    base, half = math.atan2(sy - y1, sx - 540), math.acos(r / math.hypot(sx - 540, sy - y1))
    ties = [((sx + 34 * math.cos(a), sy + 34 * math.sin(a)), (540 + r * math.cos(a), y1 + r * math.sin(a))) for a in (base - half, base + half)]
    for w, tone in ((16, (.02, .03, .05)), (8, GOLD)):
        c.set_source_rgba(*tone, 1)
        c.set_line_width(w)
        c.arc(sx, sy, 34, 0, 7)
        c.stroke()
        for a, b in ties:
            c.move_to(*a)
            c.line_to(*b)
            c.stroke()
        c.new_path()
        c.arc(540, y1, r, 0, 7)
        c.stroke()


def draw(f):
    i = f.i
    if i in (0, 14):
        magnified(f, 480, 945, 365, cl(f.t / 3) if i == 0 else 0)
        if i == 0:
            f.big(0, 'SUNK BY A TOILET', 300, 175, GOLD, delay=-.3)
    elif i == 1:
        u = f.since(1)
        f.view(-14 + 3 * u, 190, 4.6)
        f.sky([(-100, '#04202e'), (120, '#0d4a58'), (199, '#2f8c94'), (200, '#e0a88a'), (240, '#8f8aa0'), (420, '#2c3a5c')])
        with f.world() as p:
            p.lamp(20, 206, 90, (1, .8, .6), .6)
            coast(p, -108)
            a = .5 + .5 * math.sin(f.t * 2.2)
            p.poly([(-109, 310.5), (40, 330), (40, 296)], '#ffe9a8', .30 * a)
            p.box(-260, -200, 260, 200, p.shade(0, 200, 0, 20, [(0, '#2f8c94'), (.5, '#0a3d4c'), (1, '#04202e')]))
        surface(f)
        k = f.k(1, .9, .7)
        f.art(skin(), 0, 140, 0, 1, a=.55 + .45 * k, tone=(.55, .75, .8))
        f.bloom(.5, 185)
        f.hud('APRIL 14, 1945', 'U-1206', 'OFF PETERHEAD, SCOTLAND')
    elif i == 2:
        f.view(0, mix(110, 55, f.k(2, 0, .9)), 4.7)
        f.sky(DEEP[:-1] + [(199, '#2f8c94'), (200, '#e0a88a'), (240, '#8f8aa0'), (420, '#2c3a5c')])
        with f.world() as p:
            for k in range(7):
                x = -130 + k * 44 + 8 * math.sin(f.t * .4 + k)
                p.poly([(x, 199), (x + 16, 199), (x - 40, -40), (x - 82, -40)], p.shade(0, 200, 0, -40, [(0, '#d8fff4', .16), (1, '#d8fff4', 0)]))
        f.rain(50, -14, .5, '#bfeef0', 60, -60, -120, 120, .35, seed=4)
        surface(f)
        f.art(inside(), 0, 0)
        peel = f.k(2, 1.0, .9)
        if peel < 1:
            f.art(skin(), 0, 0, keep=(mix(-118, 116, peel), None), tone=(.6, .8, .86))
        f.bloom(.45, 180)
        k = f.k(2, .25, .5)
        f.arrow((-88, 196), (-88, 16), GOLD, 16, k)
        f.label('200 FT', -44, 128, 140, GOLD, k)
        k = f.k(2, 1.5, .5)
        if k > 0:
            with f.world() as p:
                for n in range(50):
                    p.person(-72 + n % 25 * 6.9, 58 - 22 * (n // 25), 17 * cl(k * 3 - n / 25), '#f2f6f8')
    elif i == 3:
        f.view(0, .2, 36)
        sea(f, 0)
        k = f.k(3, .3, 1.0)
        with f.world() as p:
            p.poly([(-10.2, 5), (-7.6, 8), (-6, 9.4), (6, 9.4), (7.6, 8), (10.2, 5), (10.6, 0), (9.6, -5), (7, -8.6), (0, -9.8), (-7, -8.6), (-9.6, -5), (-10.6, 0)],
                   '#25343d', edge='#a9b7bf', ew=.22)
            p.disc(0, 0, 7.9, '#dfe7eb')
            p.disc(0, 0, 7.5, '#5b4630')
            with p.clip([(7.5 * math.cos(a), 7.5 * math.sin(a)) for a in np.linspace(0, 6.283, 60)]):
                p.box(-8, FLOOR, 8, 8, p.shade(0, 7, 0, FLOOR, [(0, '#8fa5a2'), (1, '#c4d5d0')]))
                for y in np.arange(FLOOR, 8, .9):
                    p.line([(-8, y), (8, y)], '#6f8a88', .05, .7)
                for x in np.arange(-8, 8, .9):
                    p.line([(x, FLOOR), (x, 8)], '#6f8a88', .05, .7)
                p.box(-8, -8, 8, FLOOR, '#10171b')
                battery(p, -5.6, 5.6)
                p.box(-8, FLOOR - .34, 8, FLOOR, '#a9b6bc')
                p.lamp(0, 6.4, 7, (1, .92, .7), .6)
            with p.at(1.6 - WC, 0):
                toilet(p)
            p.line([(2.2, FLOOR + .5), (5, FLOOR + .5), (5, 5.4), (7, 7.6)], '#a8703c', .5)
            wheel(p, 5, 2.4, .7)
            p.person(-2.6, FLOOR, 5.8, '#16283f', arms=.25)
        for n in range(12):
            a = n / 12 * 2 * math.pi + .26
            push = .5 * math.sin(f.t * 5)
            r0, r1 = 14.6 + push, 11.6 + push
            f.arrow((r0 * math.cos(a), r0 * math.sin(a) * 1.05), (r1 * math.cos(a), r1 * math.sin(a) * 1.02), SKY, 15, cl(k * 2 - n / 12))
        f.bloom(.35, 200)
        f.big(3, '90 POUNDS', 250, 170, GOLD, 'ON EVERY SQUARE INCH', .5)
    elif i in (4, 5, 6, 7, 8):
        cx, cy, z = f.track([(4, (53.3, 1.9, 76)), (5, (52.8, 1.7, 80)), (6, (51.0, .3, 60)), (7, (50.4, -3.0, 70)), (8, (52, .4, 52))], .8)
        f.view(cx, cy, z)
        if i in (5, 6):
            f.shake(6 * (f.since(5) > .9))
        sea(f, 0)
        f.art(inside(), 0, 0)
        f.art(closeup(), 0, 0)
        blow = f.k(5, 1.0, .25)
        with f.world() as p:
            for n, y in enumerate(VALVES):
                go = f.k(4, .3 + .27 * n, .3) if i == 4 else 1
                wheel(p, WC + 2.5, y, .72, 270 * go + (30 * f.since(5) * (i >= 5) if n == 1 else 0), '#3fae6a' if go > .9 and not (n == 1 and blow > .5) else '#e0402e')
        if i == 4:                                              # pressure pushing the flush out through the hull
            k = f.k(4, .9, .7)
            for n in range(9):
                u = (f.t * .9 + n / 9) % 1
                y = mix(FLOOR + .5, 11, u)
                with f.world() as p:
                    p.disc(WC + 2.5, y, .17, '#e9ffff', .9 * k)
            with f.world() as p:
                p.person(50.9, FLOOR, 5.8, '#16283f', arms=.62)
            f.arrow((WC + 2.5, 7.9), (WC + 2.5, 10.1), GOLD, 18, k)
            for n, y in enumerate(VALVES):
                f.label(str(n + 1), WC + 1.15, y - .28, 76, GOLD, f.k(4, .3 + .27 * n, .2))
            f.big(4, 'HIGH PRESSURE', 215, 130, WHITE, 'EVERY VALVE IN THE RIGHT ORDER', .3)
        else:
            with f.world() as p:
                if i in (5, 6):
                    p.person(50.9 - .8 * blow, FLOOR, 5.8, '#16283f', arms=.62 + .35 * blow, step=.4 * blow, lean=9 * blow)
                if i == 8:
                    for n, (x, face) in enumerate(((44.6, -1), (47.4, -1), (59.4, 1), (62.6, 1))):
                        p.person(x + .3 * math.sin(f.t * 9 + n), FLOOR, 5.8, ('#16283f', '#7a4a24')[n % 2], step=math.sin(f.t * 9 + n * 2), arms=.7, lean=-8 * face, face=face)
            rise = f.k(5, 1.2, 1.2)
            flood(f, rise if i == 5 else 1, 49.8 if i == 5 else mix(49.8, 41, f.k(6, 0, .6)), 56.7)
            spray(f, blow * (1 if i < 7 else .8))
            drips(f, f.k(6, .7, .6) if i == 6 else float(i > 6))
            if i >= 7:
                for n in range(8):
                    x = 42 + n * 1.9
                    s = max(0., math.sin(f.t * 13 + n * 2.3)) * f.k(7, 1.0, .3)
                    f.s.glow(*f.px(x, -3), 90, (.7, .9, 1), .55 * s)
            if i == 8:
                gas(f, f.k(8, .2, 1.0))
        f.bloom(.4, 195)
        if i == 5:
            f.big(5, 'WRONG', 280, 220, RED, delay=1.0)
        elif i == 6:
            k = f.k(6, .8, .4)
            for x in (45.4, 51.6):
                f.arrow((x, .6), (x, -3.6), RED, 16, k)
        elif i == 7:
            f.big(7, 'BATTERIES', 320, 180, GOLD, delay=1.1)
        elif i == 8:
            f.big(8, 'CHLORINE GAS', 330, 170, (.78, .95, .35), delay=.9)
    elif i == 9:
        u = cl(f.since(9) / max(1.2, f.q[9][1] - f.q[9][0]))
        d = mix(200, 6, ss(u))
        f.view(0, 200 - d + 6, 5.2)
        f.sky(DEEP[:-1] + [(199, '#5fb0b4'), (200, '#c8d0d0'), (260, '#8fa0ac'), (420, '#4a5a6c')])
        f.rain(90, -40, .7, '#d8fbff', 200, 60, -120, 120, .5, seed=4)
        surface(f)
        f.art(inside(), 0, 200 - d, 13)
        f.puffs(52, 200 - d + 14, 26, 14, 24, 4, '#b7e04a', .4, .5, seed=5)
        f.puffs(-60, 200 - d - 24, 30, -60, 40, 6, '#e9ffff', .35, .7, seed=7)
        f.bloom(.4, 190)
        f.arrow((-62, 200 - d + 24), (-62, 200 - d + 92), GOLD, 22, f.k(9, .3, .4))
        f.hud('DEPTH', f'{int(d)} FT', colour=(1, .5, .3) if d > 40 else GOLD)
    elif i in (10, 11):
        t0 = f.q[11][0] + .10
        u = f.t - t0
        f.view(*f.track([(10, (8, 36, 8.2)), (11, (10, 22, 7.4))], .9))
        f.shake(8 * max(0, 1 - max(0, u) / 1.6) if u > 0 else 0)
        f.sky([(-120, '#0b2a34'), (-1, '#2f6a72'), (0, '#d9d2c4'), (60, '#a9b3b8'), (200, '#6a7a88')])
        f.puffs(0, 120, 26, 20, 320, 46, '#dfe3e2', .32, .05, drift=30, seed=3)
        with f.world() as p:
            coast(p, -172, 0)
        f.art(skin(), 0, -4 + .6 * math.sin(f.t * 1.6), mix(0, -3, f.k(11, .6, 1.4)), tone=(.8, .84, .86))
        f.puffs(6, 16, 26, 26, 10, 5, '#b7e04a', .4 * (1 - f.k(11, 0, .6)), .5, seed=5)
        with f.world() as p:
            px = mix(-90, 8, eo(cl((f.since(10) + .2) / 1.9))) if i == 10 else 8 + 150 * f.since(11)
            plane(p, px, 74 + (3 * math.sin(f.t * 1.3)), 1.35)
            if i == 10:                                       # bombs on their way
                for n in range(3):
                    k = f.since(10, 1.7 + n * .22)
                    if k > 0:
                        p.box(px - 20 + n * 9, 64 - 46 * k * k, px - 15 + n * 9, 66 - 46 * k * k, '#141a1e', r=.9)
            q = [(x, 1.1 * math.sin(x * .16 + f.t * 1.7) + .6 * math.sin(x * .33 - f.t * 2.2)) for x in np.linspace(-170, 170, 120)]
            p.poly(q + [(170, -160), (-170, -160)], p.shade(0, 0, 0, -110, [(0, '#2f6a72', .80), (1, '#061a22', .98)]))
            p.line(q, '#eafaf6', .5, .85)
        if u > 0:
            for n, x in enumerate((-46, 30, 74)):
                f.burst(x, 0, t0 + .12 * n, 60, 74, '#eaf8f8', 1.6, 1.9, seed=n + 2, gravity=70)
                f.puffs(x, 2, 14, 46, 10, 4, '#eaf6f6', .5 * max(0, 1 - u / 1.6), 1.0, seed=n + 3)
            f.veil('#fff2dc', .7 * max(0, 1 - abs(u) * 9))
            with f.world() as p:
                for n in range(4):
                    k = f.k(11, 1.0 + .25 * n, .5)
                    if k > 0:
                        with p.at(mix(0, -50 + n * 40, k), mix(2, -11, k) + .9 * math.sin(f.t * 1.9 + n), scale=mix(.8, 1.7, k)):
                            raft(p, 0, 0, 4, '#101d2c')
                q = [(x, -15 + 1.2 * math.sin(x * .13 + f.t * 1.9)) for x in np.linspace(-170, 170, 100)]
                if u > 1:
                    p.poly(q + [(170, -160), (-170, -160)], '#0d3440', .85 * f.k(11, .9, .4))
                    p.line(q, '#eafaf6', .4, .7 * f.k(11, .9, .4))
        f.bloom(.4, 200)
        f.big(10, 'ENEMY PLANE', 290, 150, RED, delay=1.0)
        f.big(11, "CAN'T DIVE", 300, 180, RED, delay=.5)
    elif i == 12:
        u = f.since(12)
        f.view(10 - 2 * u, 34, 7.0)
        f.sky([(-120, '#04141c'), (-1, '#1f4a58'), (0, '#c98f6c'), (50, '#6d6480'), (190, '#1f2c48')], .3)
        with f.world() as p:
            p.lamp(-20, 4, 90, (1, .72, .45), .6)
            coast(p, -112, 0)
            a = .5 + .5 * math.sin(f.t * 1.8)
            p.poly([(-113, 110), (90, 132), (90, 86)], '#ffe9a8', .28 * a)
            for n, (x, s) in enumerate(((62, 1.0), (-38, 1.7), (24, 3.6))):
                y = -4 - 10 * n
                with p.at(x, y + 1 + 1.1 * math.sin(f.t * 1.7 + n), 3 * math.sin(f.t * 1.2 + n), scale=s):
                    raft(p, 0, 0, 4, '#0d1a26')
                q = [(v, y + .6 * math.sin(v * .2 + f.t * 1.5 + n)) for v in np.linspace(-120, 120, 80)]
                p.poly(q + [(120, y - 11), (-120, y - 11)], '#123642', .78)
                p.line(q, '#e2b08e', .3, .55)
            p.box(-150, -190, 150, -34, p.shade(0, -34, 0, -120, [(0, '#0d2a35'), (1, '#030c12')]))
        f.bloom(.5, 185)
    else:
        f.view(53.2, 2.7, 74)
        sea(f, 0)
        f.art(inside(), 0, 0)
        f.art(closeup(), 0, 0)
        flood(f, .35, 49.8, 56.7)
        a, b = f.k(13, .3, .25), f.k(13, 1.7, .25)
        with f.world() as p:
            p.person(50.7, FLOOR, 5.7, '#16283f', arms=.5 * a)
            p.poly([(50.0, 3.75), (51.4, 3.75), (51.3, 4.1), (50.0, 4.1)], '#f2f4f5')      # captain's cap
            p.poly([(51.1, 3.62), (51.7, 3.62), (51.5, 3.8), (51.0, 3.8)], '#10161a')
            p.person(55.0, FLOOR, 5.7, '#7a4a24', arms=.5 * b, face=-1)
            p.line([(55.9, .3), (56.5, 1.5)], '#c3ccd1', .22)
            p.disc(56.55, 1.65, .28, None, edge='#c3ccd1', ew=.16)
        f.bloom(.35, 200)
        if b < 1:
            f.arrow((51.9, 5.0), (54.2, 5.0), RED, 18, a * (1 - b))
        f.arrow((54.0, 5.0), (51.7, 5.0), RED, 18, b)
        f.big(13, 'WHO DID IT?', 300, 170, GOLD, delay=.2)


def cover(f):
    f.t = .6
    magnified(f, 760, 1300, 440, 1, 4.8)
    f.s.text('SUNK BY', 540, 345, 190, WHITE, outline=.07, fit=960)
    f.s.text('A TOILET', 540, 610, 270, GOLD, outline=.07, fit=1000)


def sound(m):
    m.score('deep', 0, m.at(5), .7)
    m.score('machine', m.at(5), m.at(9), 1)
    m.score('fire', m.at(9), m.at(12), 1)
    m.score('night', m.at(12), m.at(13), 0)
    m.score('machine', m.at(13), m.seconds, .5)
    m.fx(m.rush(m.at(1), 400, 5000), 0, .55)
    m.fx(m.groan(1.8, 70, 46), .2, .8)
    m.fx(m.ping(81, 2.2), m.at(1) + .5, .5)                     # sonar
    m.fx(m.ping(81, 2.2), m.at(2) + .2, .35, -.4)
    m.fx(m.whoosh(1.0, 200, 2400), m.at(2) + 1.0, .45)
    m.fx(m.groan(2.6, 60, 38), m.at(3) + .1, 1.2)
    m.fx(m.boom(1.8, 36), m.at(3) + .5, .8)
    for n in range(3):
        m.fx(m.clank(360 + 60 * n), m.at(4) + .3 + .27 * n, .35, n / 2 - .5)
    m.fx(m.rush(.9, 600, 6000), m.at(4) + .95, .35)
    m.fx(m.crack(), m.at(5) + 1.0, .8)
    m.fx(m.rush(m.at(8) - m.at(5) - 1, 500, 6000), m.at(5) + 1.0, .5)
    m.fx(m.whoosh(1.0, 200, 3000, False), m.at(6) + .6, .4)
    m.fx(m.boom(1.6), m.at(7) + 1.1, .9)
    for k in range(6):
        m.fx(m.tick(900 + 170 * k), m.at(7) + 1.2 + k * .13, .5, k / 3 - 1)
    m.fx(m.rush(2.2, 1500, 7000), m.at(8) + .2, .35)
    for k in range(4):
        m.fx(m.alarm(.5, 520), m.at(8) + .9 + k * .6, .7)
    m.fx(m.whoosh(1.8, 120, 3200), m.at(9) + .1, .7)
    m.fx(m.rush(1.6, 300, 3000), m.at(9) + .3, .3)
    m.fx(m.horn(2.6, 92), m.at(10), .5)
    m.fx(m.whoosh(1.0, 400, 3200, False), m.at(10) + 1.7, .5)
    for n in range(3):
        m.fx(m.explosion(2.8), m.at(11) + .1 + .12 * n, .7, n - 1)
    m.fx(m.rush(2.2, 200, 1400), m.at(12), .25)
    m.fx(m.bell(2.4, 330), m.at(12) + .2, .35)
    m.fx(m.knock(), m.at(13) + .3, .8, -.4)
    m.fx(m.knock(140), m.at(13) + 1.7, .8, .4)
