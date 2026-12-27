"""The Hindenburg: 804 feet of hydrogen, gone in 34 seconds. Units are feet, the ship's axis is y = 0, nose to the right."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, cl, col, eo, mix, sg, ss

ID = 'hindenburg'
TOPIC = 'Hindenburg'
TITLE = 'The Hindenburg Was Gone in 34 Seconds'
ABOUT = ('The Hindenburg was 804 feet long and held up by 16 bags of hydrogen. On May 6, 1937 she caught fire over New Jersey. '
         'This cutaway shows how the flames ran from tail to nose, and why most of the people on board still made it out.')
TAGS = ['Hindenburg', 'Airship', 'Aviation History', 'Disaster', 'How It Happened']
SOURCES = [
    ('804 feet long, 135 feet across, 16 gas cells, 7 million cubic feet of hydrogen', 'https://www.worldhistory.org/article/2755/the-hindenburg-disaster/'),
    ('34 seconds, 7:25 p.m., 62 of 97 people survived', 'https://www.livescience.com/58959-hindenburg-crash.html'),
    ('A smoking room kept under pressure so no hydrogen could get in', 'https://www.history.com/articles/the-hindenburg-disaster-9-surprising-facts'),
    ('Course of the fire, cause discussed but the exact spark never settled', 'https://www.airships.net/hindenburg/disaster/'),
]
LINES = [
    ('This giant was gone|in *34 seconds.*', None, .28),
    ('The *Hindenburg.*|Almost as long as the *Titanic.*', None, .28),
    ("Cut her open...|she's full of *gas.*", None, .25),
    ('*Sixteen* giant bags|of *hydrogen.*', None, .28),
    ('Lighter than air.|And it *burns.*', None, .30),
    ('Passengers slept *right here,*|underneath it.', None, .28),
    ('She even had|a *smoking room.*', None, .34),
    ('May 6, 1937. *New Jersey.*|She comes in to land.', 'May sixth, nineteen thirty-seven. New Jersey. She comes in to land.', .28),
    ('Then a *flame*|near the tail.', None, .24),
    ('One bag lights the next.|*And the next.*', None, .26),
    ('The tail drops.|Fire bursts from the *nose.*', None, .30),
    ('*97 people* were on board.|*62* made it out alive.', 'Ninety-seven people were on board. Sixty-two made it out alive.', .30),
    ('What made the *spark?*|Nobody knows for sure.', None, .26),
    ('We only know...', None, .10),
]
NOSE, TAIL = 402, -402
RINGS = [-402 + 804 * k for k in (.055, .115, .18, .245, .31, .375, .44, .505, .57, .635, .70, .765, .83, .89, .945)]
SILVER, DUSK = '#b9bfca', [(-120, '#0c0d12'), (-101, '#15161c'), (-100, '#6b3a2c'), (60, '#43334a'), (420, '#1b2140'), (1100, '#0a0d20')]


def radius(x):
    u = (NOSE - x) / 804
    if u < .40:
        return 67.5 * max(0, 1 - ((.40 - u) / .40) ** 2.3) ** .62
    return 67.5 * max(.03, 1 - .97 * ((u - .40) / .60) ** 2.1)


XS = np.linspace(TAIL, NOSE, 160)
HULL = [(x, radius(x)) for x in XS] + [(x, -radius(x)) for x in XS[::-1]]
FIN = [(-396, 6), (-392, 66), (-372, 82), (-346, 80), (-300, 48), (-262, 44)]


def fins(p, tone, bones=False):
    for s in (1, -1):
        q = [(x, s * y) for x, y in FIN]
        p.poly(q, None if bones else tone, edge='#a89a86' if bones else '#5b6070', ew=.8)
        if bones:
            for x in range(-380, -268, 22):
                p.line([(x, s * radius(x)), (x, s * float(np.interp(x, [-392, -372, -346, -300, -262], [66, 82, 80, 48, 44])))], '#8d8171', .7)
            p.line([(-394, s * 40), (-290, s * 40)], '#8d8171', .7)
    p.poly([(-398, 5), (-262, 9), (-262, -9), (-398, -5)], None if bones else tone, edge='#5b6070', ew=.6)


def gondola(p):
    p.poly([(236, -radius(250) + 6), (240, -radius(240) - 8), (272, -radius(272) - 8), (282, -radius(282) + 4)], '#7d8494', edge='#30343f', ew=.5)
    for x in range(243, 272, 5):
        p.box(x, -radius(256) - 5, x + 3.6, -radius(256) - .5, '#ffd884')


def engines(p):
    for x in (-120, 60):
        y = -radius(x) * .72
        p.line([(x - 4, y + 4), (x + 2, y - 4)], '#4a4f5c', 1.4)
        p.box(x - 12, y - 14, x + 13, y - 3, '#565c6a', r=5)
        p.line([(x - 13, y - 18), (x - 13, y + 1)], '#caa36a', 1.2)


@functools.lru_cache(None)
def skin():
    def paint(p):
        fins(p, SILVER)
        engines(p)
        gondola(p)
        p.poly(HULL, p.shade(0, 68, 0, -68, [(0, '#8d94a3'), (.22, '#dfe4ec'), (.5, '#b4bac7'), (.8, '#666c7b'), (1, '#3d414d')]))
        with p.clip(HULL):
            for k in np.linspace(-.92, .92, 15):
                p.line([(x, radius(x) * math.sin(k * math.pi / 2)) for x in XS], '#5a6070', .55, .5)
            for x in np.arange(-390, 400, 13.4):
                p.line([(x, -70), (x, 70)], '#5a6070', .4, .32)
            for x in np.arange(168, 214, 5.2):
                for y in (-52, -57.5):
                    p.box(x, y, x + 3.6, y + 2.6, '#ffd884')
        p.c.save()
        p.c.translate(88, 8)
        p.c.scale(1, -1)
        p.c.select_font_face('Anton')
        p.c.set_font_size(24)
        p.c.set_source_rgb(.62, .10, .08)
        p.c.show_text('HINDENBURG')
        p.c.restore()
    return Art(-410, -100, 410, 92, 6, paint, grain=.05)


def bones(p, tone='#d9cbb4', a=1.):
    for k in np.linspace(-1, 1, 17):
        p.line([(x, radius(x) * math.sin(k * math.pi / 2)) for x in XS], tone, .7, .75 * a)
    for x in np.arange(-390, 400, 13.4):
        p.line([(x, -radius(x)), (x, radius(x))], tone, .5, .6 * a)
    for x in RINGS:
        r = radius(x)
        p.line([(x, -r), (x, r)], tone, 1.5, a)
        for y in np.arange(-r, r - 6, 9):
            p.line([(x - 3, y), (x + 3, y + 9)], tone, .5, .7 * a)


@functools.lru_cache(None)
def skeleton():
    def paint(p):
        fins(p, SILVER, True)
        engines(p)
        bones(p)
        p.poly(HULL, None, edge='#e8dbc4', ew=1.2)
        gondola(p)
    return Art(-410, -100, 410, 92, 6, paint)


CELLS = list(zip([TAIL + 6] + RINGS, RINGS + [NOSE - 4]))


def cell(a, b, squeeze=1.):
    top = [(x, radius(x) * .94 * squeeze) for x in np.linspace(a + 2, b - 2, 14)]
    low = [(x, max(-radius(x) * .94, -46 if 150 < x < 226 else -62) * squeeze) for x in np.linspace(b - 2, a + 2, 14)]
    return top + low


@functools.lru_cache(None)
def inside():
    def paint(p):
        fins(p, SILVER)
        engines(p)
        p.poly(HULL, '#1a1820')
        with p.clip(HULL):
            bones(p, '#7a6f66', .8)
            for a, b in CELLS:
                m = (a + b) / 2
                p.poly(cell(a, b), p.shade(m, 66, m, -66, [(0, '#f3e6c6', .95), (.4, '#d9bf8c', .92), (1, '#7a5f3d', .92)]), edge='#5a4630', ew=.8)
                for k in (-.5, 0, .5):
                    p.line([(x, radius(x) * .9 * k) for x in np.linspace(a + 3, b - 3, 8)], '#8f7448', .5, .55)
                p.line([(x, radius(x) * .74) for x in np.linspace(a + 5, b - 5, 8)], '#fffbe8', 1.6, .5)
            p.line([(-380, 0), (390, 0)], '#4a4038', 2.4)
            p.box(-380, -66, 390, -61, '#40383a')         # keel walkway
            for x in range(-370, 390, 9):
                p.line([(x, -66), (x + 4.5, -61), (x + 9, -66)], '#8c7f74', .4)
            for x in (-300, -230, -180, -90, -40, 20, 80, 120, 300):    # fuel, water and cargo along the keel
                p.box(x, -61, x + 13, -53, ['#5b6b7c', '#7a5a34', '#4f6a58'][x % 3], r=2)
        decks(p)
        gondola(p)
        p.poly(HULL, None, edge='#cfd4de', ew=1.8)
    return Art(-410, -100, 410, 92, 8, paint)


def decks(p):
    """Two passenger decks inside the belly. Simplified room order."""
    p.box(152, -66, 224, -45.5, '#231c1b')
    for y0, rooms in ((-54.6, [(153, 168, '#c9a56a', 'dine'), (168, 180, '#8a5b3c', 'cabin'), (180, 192, '#7c6a8a', 'cabin'), (192, 208, '#4f7a86', 'lounge'), (208, 223, '#a07a4c', 'dine')]),
                      (-64.6, [(153, 170, '#8b8f98', 'kitchen'), (170, 184, '#7a8a6a', 'cabin'), (184, 204, '#7b2f2a', 'smoke'), (204, 223, '#8a7a66', 'cabin')])):
        for a, b, tone, kind in rooms:
            p.box(a + .4, y0, b - .4, y0 + 9, tone)
            p.box(a + .4, y0, b - .4, y0 + 2.4, tuple(v * .6 for v in col(tone)[:3]))
            p.lamp((a + b) / 2, y0 + 8, 7, a=.75)
            m = (a + b) / 2
            if kind == 'cabin':
                for x in (a + 1.2, m + .6):
                    for dy in (.6, 4.2):
                        p.box(x, y0 + dy, x + 4.6, y0 + dy + 1.1, '#efe9dc')
            elif kind in ('dine', 'lounge'):
                for x in np.arange(a + 2.2, b - 2, 5):
                    p.box(x, y0 + 2.3, x + 2.8, y0 + 2.8, '#f4efe4')
                    p.line([(x + 1.4, y0), (x + 1.4, y0 + 2.4)], '#5a3a22', .4)
                p.person(m + 2.8, y0, 5.6, '#1b1a24')
            elif kind == 'kitchen':
                p.box(a + 1, y0, b - 1, y0 + 3, '#c9ced6')
                p.person(m, y0, 5.6, '#f0f0f0')
            else:
                for x, f in ((a + 4, 1), (b - 5, -1)):
                    p.box(x - 1.6, y0, x + 1.6, y0 + 1.8, '#3a1512')
                    p.person(x, y0, 5.4, '#15131a', arms=.35, face=f)
                p.box(m - 1.6, y0 + 2.2, m + 1.6, y0 + 2.7, '#e0c48a')
    for y in (-66, -55.5, -45.5):
        p.box(152, y, 224, y + .9, '#b5a48e')


# --- where the ship is -----------------------------------------------------------
def burn(f):
    """(how far the fire has eaten from the tail, height, nose-up angle) at this moment."""
    t9, t10, t11 = f.q[8][0], f.q[9][0], f.q[11][0]
    front = float(np.interp(f.t, [t9 + .2, t9 + 1.4, t10 + 2.2, t11 - .6], [-390, -330, 60, 400]))
    fall = cl((f.t - t10 - .3) / (t11 - t10 + .6))
    return front, 250 - 150 * fall ** 1.6, 24 * ss((f.t - t10 - .4) / 1.7) * (1 - .85 * ss((f.t - t11 + .3) / 1.4))


def field(f, lights=True):
    f.sky(DUSK)
    with f.world() as p:
        p.box(-1500, -900, 1500, -100, p.shade(0, -100, 0, -520, [(0, '#241d1f'), (.25, '#15141a'), (1, '#0a0a0e')]))
        p.poly([(-620, -100), (-620, 20), (-560, 74), (-420, 74), (-360, 20), (-360, -100)], '#171820')      # the great hangar
        p.poly([(560, -100), (566, -10), (574, -10), (580, -100)], '#22232c')
        p.line([(570, -10), (570, 20)], '#2c2d38', 3)
        for k in range(60):                                 # wet grass and puddles
            x, y = -700 + (k * 197) % 1400, -108 - (k * k * 7) % 230
            p.disc(x, y, 14 + k % 9, '#5a3d38', .30, squash=.10)


def firelight(f, x, a=1.):
    """The ground lit from above."""
    with f.world() as p:
        with p.at(x, -118):
            p.c.scale(1, .22)
            p.lamp(0, 0, 420, (1, .42, .12), .75 * a)


def near(f, a=1.):
    """People in front of us, for scale and depth."""
    z = f.z
    if f.px(0, -100)[1] > 1330:
        return
    f_ = [(-250, 1), (-196, -1), (-60, 1), (92, -1), (170, 1), (236, -1), (330, 1)]
    with f.world() as p:
        for n, (x, face) in enumerate(f_):
            p.person(f.cx + x * 1.3 / z, f.cy - 345 * 1.3 / z - (n % 3) * 12, 64 / z * 1.3, '#050507', step=.8 * math.sin(f.t * 7 + n) * a, arms=.55 * a, face=face)


def crew(f, n=26, run=0.):
    with f.world() as p:
        for k in range(n):
            x = -330 + k * 27 + 9 * math.sin(k * 5) + run * (1 if k % 2 else -1) * 60
            p.person(x, -100, 6.5, '#0a0a0e', step=math.sin(f.t * 9 + k) if run else 0, arms=0 if run else .9)


def blaze(f, front, y, turn, power=1.):
    """Flames along the burnt part and a hot edge at the front."""
    r = math.radians(turn)
    here = lambda s, h: (s * math.cos(r) - h * math.sin(r), y + s * math.sin(r) + h * math.cos(r))
    lo = max(TAIL + 10, front - 420)
    f.puffs(*here((lo + front) / 2, 70), 60, 560, max(60, front - lo) * 1.1, 78, '#17110f', .85 * power, .34, drift=-60, seed=4)
    firelight(f, here(front, 0)[0], power)
    for k, s in enumerate(np.linspace(lo, front, max(2, int((front - lo) / 34)))):
        w = 1 - .45 * (front - s) / 420
        f.fire(*here(s, -26), 14, 230 * w, 66, 58 * w, power * w, seed=k + 1)
    f.fire(*here(front - 8, -20), 40, 230, 80, 74, power, seed=77)


LIT = (1.0, .80, .66)


def wreck(f, front, y, turn, power=1.):
    if front < 396:
        f.art(skin(), 0, y, turn, keep=(front, None), rough=26, tone=LIT)
    f.art(skeleton(), 0, y, turn, keep=(None, front + 6), rough=26, tone=(.9, .55, .34))
    blaze(f, front, y, turn, power)


def draw(f):
    i, x = f.i, None
    if i == 0 or i == 13:
        f.view(66, 86, 1.72 + (.10 * cl(f.t / 3) if i == 0 else 0))
        f.shake(5)
        field(f)
        wreck(f, -30 + (30 * f.t if i == 0 else 0), 104, 21)
        crew(f, 26, .6 + f.t * .1)
        f.bloom(.8)
        near(f)
        if i == 0:
            f.big(0, '34 SECONDS', 330, 190, WHITE, delay=-.3)
            f.big(0, 'TO NOTHING', 500, 170, GOLD, delay=-.3)
    elif i == 1:
        f.view(0, 20 + 60 * f.k(1, .9, .8), mix(1.28, 1.12, f.k(1, .9, .8)))
        f.sky([(-120, '#25406b'), (200, '#4d78a8'), (900, '#1d3a66')])
        f.puffs(0, -200, 30, 60, 1700, 190, '#dfe9f5', .30, .05, drift=-120, seed=3)
        f.art(skin(), 0, 110)
        k = f.k(1, .95, .45)
        with f.world() as p:                               # Titanic at the same scale, 882.75 ft
            with p.at(mix(700, 0, k), -150):
                p.poly([(-441, 0), (-441, 62), (-300, 58), (-300, 74), (270, 74), (270, 58), (436, 66), (424, 0)], '#0d1017', edge='#8f99ad', ew=1)
                p.box(-280, 74, 262, 100, '#8f97a8')
                for s in (-130, -30, 85, 180):
                    p.poly([(s - 12, 100), (s + 12, 100), (s + 4, 168), (s - 20, 168)], '#b98a45')
                for s in range(-420, 420, 11):
                    p.disc(s, 44, 1.7, '#ffd27a')
                    p.disc(s, 30, 1.7, '#ffd27a')
        f.label('804 FT', 0, 198, 92, GOLD, f.k(1, .15, .2))
        f.label('TITANIC  883 FT', 0, -222, 70, WHITE, k)
    elif i in (2, 3, 4):
        cx, z = f.track([(2, (0, 1.22)), (3, (-250, 4.4)), ((3, .5), (170, 4.4)), (4, (60, 3.0))], 1.5 if i == 3 else .9)
        f.view(cx, 20 if z < 2 else 0, z)
        f.sky([(-300, '#0b1226'), (100, '#1c2c52'), (700, '#0a1024')])
        f.art(inside(), 0, 0)
        peel = f.k(2, .15, 1.0)
        if peel < 1:
            f.art(skin(), 0, 0, keep=(mix(-420, 420, peel), None))
        with f.world() as p:
            for n, (a, b) in enumerate(CELLS):
                k = f.k(3, .06 + n * .07, .16)
                if k > 0:
                    glow = .16 + .10 * math.sin(f.t * 3 + n)
                    p.poly(cell(a, b), SKY if i == 3 else (1, .5, .16), (.42 - .3 * f.k(3, .3 + n * .07, .4)) if i == 3 else glow * f.k(4, .75 + n * .02, .3) * 2.2)
            if 0 < peel < 1:
                e = mix(-420, 420, peel)
                p.line([(e, -radius(cl(e, -400, 400)) - 8), (e, radius(cl(e, -400, 400)) + 8)], '#ffffff', 5, .9)
        for n, (a, b) in enumerate(CELLS):
            k = f.k(3, .06 + n * .07, .16)
            if i == 3 and k > 0:
                f.label(str(n + 1), (a + b) / 2, 0, (44 if f.z < 2 else 190) * (1.5 - .5 * k), WHITE, k, dy=16 if f.z < 2 else 70)
            with f.world() as p:
                p.person((a + b) / 2, -61, 6, '#ffffff')
        if i == 4:
            for n in range(24):                              # gas pushes up
                u = (n * .137 + f.t * .5) % 1
                sx, sy = f.px(-280 + n * 24, -40 + 90 * u)
                f.s.dot(sx, sy, 7, WHITE, .5 * (1 - abs(2 * u - 1)))
        f.bloom(.5)
        f.big(3, '16 GAS BAGS', 520, 150, SKY, '7 MILLION CUBIC FEET OF HYDROGEN')
        f.big(4, 'IT BURNS', 520, 190, RED, delay=.85)
    elif i in (5, 6):
        cx, cy, z = f.track([(5, (188, -50, 5.2)), ((5, .2), (188, -50, 12.2)), (6, (194, -59, 34))], 1.0)
        f.view(cx, cy, z)
        f.sky([(-300, '#0b1226'), (100, '#1c2c52'), (700, '#0a1024')])
        f.art(inside(), 0, 0)
        with f.world() as p:
            p.poly(cell(*CELLS[11]), (1, .5, .16), .18 + .10 * math.sin(f.t * 5))
            if i == 5:
                a = f.k(5, .8, .25)
                p.box(152, -66, 224, -45, None, a, edge=GOLD, ew=1.1)
            else:
                k = f.k(6, .5, .25)
                p.box(184.4, -64.6, 203.6, -55.6, None, k, edge=RED, ew=.5)
                for sx in (189.2, 197.4):
                    for n in range(5):
                        u = (f.t * .5 + n / 5) % 1
                        p.disc(sx + .8 * math.sin(u * 7 + n), -60.4 + 4.4 * u, .25 + .6 * u, '#e9e2da', .45 * (1 - u))
                    p.disc(sx, -60.6, .18, '#ff7a2a', .7 + .3 * math.sin(f.t * 8))
        f.bloom(.55, 170)
        if i == 5:
            f.label('HYDROGEN', 188, -8, 104, (1, .72, .42), f.k(5, .5, .2))
            f.arrow((188, -22), (188, -42), RED, 14, f.k(5, .9, .25))
        f.big(6, 'SMOKING ROOM', 520, 150, RED, 'SEALED AND KEPT UNDER PRESSURE', .55)
    elif i == 7:
        u = cl(f.since(7) / 4)
        f.view(30, 130, mix(1.10, 1.32, u))
        field(f)
        f.art(skin(), mix(-150, 0, eo(u)), mix(330, 250, u), -2, tone=(.86, .80, .86))
        crew(f)
        with f.world() as p:
            for s in (-1, 1):
                p.line([(250 + s * 30, 190), (260 + s * 90, -96)], '#8f8a80', .9, .7 * f.k(7, 1.6, .5))
        f.bloom(.4, 185)
        near(f, .4)
        f.hud('MAY 6, 1937', '7:25 PM', 'LAKEHURST, NEW JERSEY')
    elif i in (8, 9, 10):
        front, y, turn = burn(f)
        r = math.radians(turn)
        tail = (-380 * math.cos(r), y - 380 * math.sin(r))
        cx, cy, z = f.track([(8, (tail[0] + 90, 290, 3.1)), (9, (-60, 190, 1.55)), (10, (84, 160, 1.22))], .9)
        f.view(cx, cy, z)
        f.shake(3 + 4 * f.k(9))
        field(f)
        if i == 8:
            f.art(skin(), 0, y, turn, keep=(front, None), rough=20, tone=(.86, .74, .74))
            f.art(skeleton(), 0, y, turn, keep=(None, front + 6), rough=20)
            k = f.k(8, .1, .5)
            f.fire(-332, y + 40, 40, 80, 60, 34 * k, k, seed=5)
            f.puffs(-332, y + 70, 18, 200, 50, 30, '#1b1615', .6 * k, .5, seed=6)
        else:
            wreck(f, front, y, turn)
        if i == 10:                                         # hydrogen vents through the bow
            k = f.k(10, .75, .25) * (1 - f.k(11, -.5, .4))
            nx, ny = 400 * math.cos(r), y + 400 * math.sin(r)
            for n in range(5):
                f.fire(nx + 24 * n * k, ny + 16 * n * k, 16, 60, 40, 46 * k, k, seed=90 + n)
        crew(f, 26, cl(f.since(8) / 3))
        f.bloom(.8)
        near(f)
        s_ = cl(f.t - f.q[8][0] - .2, 0, 99) / (f.q[11][0] - f.q[8][0]) * 34
        f.hud('SECONDS SINCE THE FLAME', str(int(min(34, s_))), colour=(1, .62, .22))
    else:
        f.view(0, 110, 1.26 + .06 * cl(f.since(11) / 6))
        field(f)
        firelight(f, 0)
        f.art(skeleton(), 0, -48, 1.5, tone=(1, .66, .44))
        f.puffs(-60, -20, 40, 560, 620, 74, '#1b1615', .7, .22, drift=-120, seed=4)
        for n, s in enumerate(np.linspace(-360, 360, 13)):
            f.fire(s, -90, 9, 80, 66, 30, .75, seed=n + 1)
        f.bloom(.8)
        if i == 11:
            with f.world() as p:
                for n in range(97):
                    gx, gy = n % 14, n // 14
                    lost = n >= 62
                    k = f.k(11, .012 * n, .12)
                    late = f.k(11, 1.7, .3)
                    p.person(-338 + gx * 52, 420 - gy * 52, 42 * k, mix_col('#f2f4fa', '#6a2a26' if lost else '#7ff0a2', late), arms=.8 * late * (not lost))
            f.big(11, '62 OF 97 SURVIVED', 400, 130, (.50, .95, .64), delay=1.7)
        else:
            f.big(12, 'THE SPARK?', 520, 190, GOLD, 'STILL A MYSTERY')


def mix_col(a, b, k):
    return tuple(mix(u, v, k) for u, v in zip(col(a)[:3], col(b)[:3]))


def cover(f):
    f.view(60, 95, 1.95, 1270)
    field(f)
    wreck(f, 10, 110, 24)
    crew(f, 26, .8)
    f.bloom(.8)
    near(f)
    f.s.text('GONE IN', 540, 378, 230, WHITE, outline=.07, fit=1000)
    f.s.text('34 SECONDS', 540, 608, 260, GOLD, outline=.07, fit=1010)


def sound(m):
    m.score('fire', 0, m.at(7))
    m.score('night', m.at(7) - .05, m.at(8), .3)
    m.score('fire', m.at(8), m.seconds)
    m.fx(m.explosion(3), 0, .75)
    m.fx(m.flames(m.at(1)), 0, .5)
    m.fx(m.whoosh(1.1), m.at(1) + .7, .4)
    m.fx(m.whoosh(1.2, 250, 6000), m.at(2) + .1, .55)
    for n in range(16):
        m.fx(m.ping(62 + n, .5), m.at(3) + .06 + n * .07, .22, n / 8 - 1)
    m.fx(m.boom(1.6), m.at(4) + .85, .8)
    m.fx(m.whoosh(.9), m.at(5), .4)
    m.fx(m.ping(79), m.at(6) + .5, .4)
    m.fx(m.boom(1.4, 50), m.at(6) + .55, .7)
    m.fx(m.rush(m.at(8) - m.at(7), 200, 900), m.at(7), .10)
    m.fx(m.whoosh(.7, 200, 3000), m.at(8) + .1, .6)
    m.fx(m.flames(m.at(11) - m.at(8)), m.at(8) + .2, .7)
    for n, d in enumerate((0, .55, 1.1, 1.65)):
        m.fx(m.explosion(2.2), m.at(9) + d, .45, n / 2 - .8)
    m.fx(m.groan(2.4, 80, 44), m.at(10), 1.1)
    m.fx(m.explosion(3), m.at(10) + .8, .9)
    m.fx(m.explosion(3.4), m.at(11) - .5, .8)
    m.fx(m.flames(m.at(13) - m.at(11)), m.at(11), .4)
    m.fx(m.ping(74, 1.6), m.at(11) + 1.7, .5)
    m.fx(m.boom(2), m.at(12), .6)
