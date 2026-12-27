"""Saturn V: 363 feet stood on the pad, 11 feet came home. Units are feet, y = 0 is the bottom of the engines."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, cl, eo, mix, ss

ID = 'saturn-v'
TOPIC = 'Saturn V'
TITLE = 'Only This Tiny Piece of the Moon Rocket Came Home'
ABOUT = ('The rocket that took astronauts to the Moon was 363 feet tall and weighed 6.2 million pounds with its fuel. '
         'Piece by piece, almost all of it was thrown away. This cutaway follows every part until only one is left.')
TAGS = ['Saturn V', 'Apollo', 'Moon Landing', 'NASA', 'Space History']
SOURCES = [
    ('363 feet tall, 60 feet taller than the Statue of Liberty, 6.2 million pounds, about 400 elephants', 'https://www.nasa.gov/learning-resources/for-kids-and-students/what-was-the-saturn-v/'),
    ('First stage burned just over two and a half minutes and fell into the Atlantic', 'https://airandspace.si.edu/stories/editorial/new-view-rocketdyne-f-1-engine'),
    ('Second stage burned about 6 minutes, only the command module returned', 'https://www.airandspace.si.edu/stories/editorial/looking-closer-saturn-v'),
    ('Command module 10 ft 7 in tall', 'https://airandspace.si.edu/amp-stories/command-module-and-graffiti'),
    ('The crew jettisoned the service module before reentry', 'https://www.nasa.gov/wp-content/uploads/static/history/SP-4012/vol3/p75.htm'),
]
LINES = [
    ('*363 feet* of rocket.|Only *this* came home.', None, .30),
    ('The *Saturn V.*|Taller than the *Statue of Liberty.*', 'The Saturn Five. Taller than the Statue of Liberty.', .28),
    ("Slice it open...|it's nearly all *fuel.*", None, .28),
    ('Full, it weighed as much|as *400 elephants.*', None, .30),
    ('And the crew?|*Three people,* up here.', None, .32),
    ('First stage. *Two and a half minutes.*|Then it drops in the *ocean.*', None, .28),
    ('Second stage. *Six minutes.*|Gone too.', None, .28),
    ('The third one throws them|at the *Moon...* and drifts away.', None, .28),
    ('The lander?|*Left behind.*', None, .26),
    ('Even their last engine|is *dumped* before reentry.', None, .30),
    ("What's left hits the water|at *11 feet* tall.", None, .28),
    ('Out of...', None, .08),
]
R1, R3, RS = 16.5, 10.85, 6.4
# name, bottom, top
S1, S2, S3, IU, LMH, SM, CM, TOP = 138, 220, 281, 284, 312, 336, 347, 363


def side(y0, y1, r0, r1=None):
    r1 = r0 if r1 is None else r1
    return [(-r0, y0), (r0, y0), (r1, y1), (-r1, y1)]


def metal(p, r, tones=('#6f7683', '#f6f8fb', '#dfe4ea', '#8b919d', '#4c515c')):
    return p.shade(-r, 0, r, 0, [(0, tones[0]), (.28, tones[1]), (.5, tones[2]), (.82, tones[3]), (1, tones[4])])


def bell(p, x, y, h, r, tone='#9a8f86'):
    p.poly([(x - r * .32, y + h), (x + r * .32, y + h), (x + r * .62, y + h * .5), (x + r, y), (x - r, y), (x - r * .62, y + h * .5)],
           p.shade(x - r, 0, x + r, 0, [(0, '#3c3836'), (.35, tone), (1, '#2b2827')]))
    for k in (.2, .4, .6):
        p.line([(x - r * (1 - k * .55), y + h * k), (x + r * (1 - k * .55), y + h * k)], '#2a2624', .25, .6)


def engines(p, y, h, r, xs):
    for x in xs:
        bell(p, x, y, h, r)


def words_up(p, text, x, y, size, tone='#b01c1c'):
    p.c.save()
    p.c.translate(x, y)
    p.c.scale(1, -1)
    p.c.select_font_face('Anton')
    p.c.set_font_size(size)
    p.c.set_source_rgb(*[int(tone[k:k + 2], 16) / 255 for k in (1, 3, 5)])
    for n, ch in enumerate(text):
        w = p.c.text_extents(ch)[4]
        p.c.move_to(-w / 2, n * size * 1.1)
        p.c.show_text(ch)
    p.c.restore()


def tank(p, y0, y1, r, tone, dark):
    """Domed tank with its liquid."""
    d = r * .42
    pts = [(r * math.cos(a), y0 + d + d * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 24)]
    pts += [(r * math.cos(a), y1 - d + d * math.sin(a)) for a in np.linspace(0, math.pi, 24)]
    p.poly(pts, p.shade(-r, 0, r, 0, [(0, dark), (.3, tone), (.65, tone), (1, dark)]), edge='#e9edf2', ew=.5)
    with p.clip(pts):
        for y in np.arange(y0 + 5, y1 - 2, 5.5):
            p.line([(-r, y), (r, y)], '#ffffff', .18, .25)
        p.box(-r, y1 - d * 1.35, r, y1, '#0f1420', .75)
        p.line([(-r, y1 - d * 1.35), (r, y1 - d * 1.35)], '#ffffff', .5, .8)


def upper(p, cut):
    """Everything above the third stage."""
    p.poly(side(S3, IU, R3), '#22252d' if not cut else metal(p, R3))
    p.poly(side(IU, LMH, R3, RS), metal(p, R3) if not cut else '#1a1d28', edge='#cfd5de', ew=.4)
    if cut:                                                  # the lander, legs folded
        p.poly([(-5.4, 289), (5.4, 289), (6, 295), (-6, 295)], '#c99a3c')
        p.poly([(-4.6, 295), (4.6, 295), (4.2, 302), (2, 304.5), (-2.6, 304), (-4.4, 301)], '#9aa1ad')
        p.box(-2.8, 298.6, -1.2, 300.6, '#12151d')
        p.box(1.0, 298.6, 2.6, 300.6, '#12151d')
        for s in (-1, 1):
            p.line([(s * 4.6, 294), (s * 7.2, 290.5), (s * 6.6, 287.6)], '#d8b05a', .5)
        bell(p, 0, 286, 3.2, 1.6)
    bell(p, 0, LMH - 2.5, 5, 3.4)
    p.poly(side(LMH + 1, SM, RS), metal(p, RS) if not cut else '#20242f', edge='#cfd5de', ew=.4)
    if cut:
        for x in (-3.7, 0, 3.7):
            p.box(x - 1.6, LMH + 4, x + 1.6, SM - 3, ['#4a8fb5', '#b56a4a', '#4a8fb5'][int(x / 3.7) + 1], r=1.4)
    else:
        p.box(-RS, LMH + 1, RS, LMH + 3, '#8d95a3')
        p.box(-1.2, LMH + 14, 1.2, LMH + 17, '#cc3333', .9)
    capsule(p, 0, SM, cut)
    for s in (-1, 1):
        p.line([(s * 1.7, 345.5), (s * .8, 352)], '#b9c0ca', .3)
    p.poly(side(352, 360.4, 1.05), metal(p, 1.05))
    p.poly([(-1.05, 360.4), (1.05, 360.4), (0, TOP)], '#c8ced8')


def capsule(p, x, y, cut, dark=False):
    """The command module, 10 ft 7 in tall and 12 ft 10 in across."""
    q = [(x - 6.42, y), (x + 6.42, y), (x + 6.3, y + 1.2), (x + 1.6, y + 9.6), (x + 1.2, y + 10.58), (x - 1.2, y + 10.58), (x - 1.6, y + 9.6), (x - 6.3, y + 1.2)]
    p.poly(q, p.shade(x - 6.4, 0, x + 6.4, 0, [(0, '#4b5160'), (.32, '#e8ecf2'), (.6, '#aeb5c1'), (1, '#3e4350')]) if not cut else '#2b2f3c', edge='#e6eaf0', ew=.35)
    if not cut:
        for s in (-2.4, 1.0):
            p.box(x + s, y + 4.6, x + s + 1.4, y + 6, '#1a2233')
        p.line([(x - 6.3, y + 1.2), (x + 6.3, y + 1.2)], '#5a4634', .5)
        return
    p.poly([(x - 5.3, y + 1.6), (x + 5.3, y + 1.6), (x + 1.8, y + 8.2), (x - 1.8, y + 8.2)], '#c9b48a')
    p.lamp(x, y + 6.4, 5.5, a=.9)
    p.box(x - 3.0, y + 5.9, x + 3.0, y + 6.7, '#4d5566')
    for k in range(9):
        p.disc(x - 2.6 + k * .65, y + 6.3, .16, ['#ff5f4a', '#7ff0a2', '#ffd27a'][k % 3])
    for k in (-3.1, 0, 3.1):                                 # three couches side by side
        p.line([(x + k - 1.2, y + 2.4), (x + k + 1.0, y + 2.4)], '#5a6070', .5)
        p.disc(x + k - 1.0, y + 3.4, .62, '#f4f6fa')
        p.disc(x + k - .9, y + 3.45, .36, '#2d3a55')
        p.line([(x + k - .4, y + 3.1), (x + k + .8, y + 3.1)], '#eef1f6', 1.0)
        p.line([(x + k + .8, y + 3.2), (x + k + 1.0, y + 4.3)], '#eef1f6', .6)
    p.box(x - 1.1, y + 8.2, x + 1.1, y + 10.2, '#c33b2e')     # packed parachutes
    p.poly([(x - 6.42, y), (x + 6.42, y), (x + 6.3, y + 1.2), (x - 6.3, y + 1.2)], '#7a4a2a')


def body(p, cut):
    engines(p, 0, 17, 5.6, (-11, 11, 0))
    for s in (-1, 1):
        p.poly([(s * R1, 12), (s * 29, 10), (s * 27, 17), (s * R1, 34)], '#c8ced8', edge='#59606d', ew=.4)
        p.poly([(s * 10, 13), (s * 20.5, 13), (s * R1, 34), (s * 13, 34)], '#e6eaf0')
    shell = '#151924'
    for y0, y1, r0, r1 in ((17, S1, R1, R1), (S1, S2, R1, R1), (S2, 236, R1, R3), (236, S3, R3, R3)):
        p.poly(side(y0, y1, r0, r1), shell if cut else metal(p, R1), edge='#cfd5de', ew=.5)
    if cut:
        tank(p, 24, 66, 15, '#c97b34', '#5e3310')             # kerosene
        tank(p, 71, 134, 15, '#5aa7e0', '#1d4a74')            # liquid oxygen
        engines(p, S1 + 2, 9, 3.1, (-9, 0, 9))
        tank(p, S1 + 13, S1 + 33, 15, '#5aa7e0', '#1d4a74')
        tank(p, S1 + 32, S2 - 1, 15, '#8fd9e8', '#2b6a78')    # liquid hydrogen
        bell(p, 0, S2 + 2, 10, 3.4)
        tank(p, 237, 251, 9.8, '#5aa7e0', '#1d4a74')
        tank(p, 250, S3 - 1, 9.8, '#8fd9e8', '#2b6a78')
    else:
        for y0, y1, a, b in ((17, 34, -R1, -5), (17, 34, 5, R1), (62, 80, -5, 5), (118, 134, -R1, -8), (118, 134, 2, 9), (S1, S1 + 9, -R1, R1),
                             (S1 + 9, S1 + 20, -4, 6), (S2 - 6, S2, -R1, 0), (236, 243, -R3, R3)):
            p.box(a, y0, b, y1, '#15181f')
        for y in (S1, S2, 236, S3, 62, 80):
            p.line([(-R1 if y <= S2 else -R3, y), (R1 if y <= S2 else R3, y)], '#59606d', .4)
        words_up(p, 'USA', -8, 113, 10)
        words_up(p, 'UNITED', 0, 205, 7)
        p.poly([(6, 92), (14, 92), (14, 97), (6, 97)], '#b01c1c')
        p.box(6, 94.4, 9.4, 97, '#1c3f8a')
    upper(p, cut)


@functools.lru_cache(None)
def rocket(cut):
    return Art(-34, -2, 34, 366, 11, lambda p: body(p, cut), grain=.03)


@functools.lru_cache(None)
def part(name, cut=False):
    """A stage on its own, cut from the same drawing."""
    lo, hi = dict(first=(-2, S1), second=(S1, S2 + 8), third=(S2, IU), lander=(IU, LMH), service=(LMH - 3, SM), capsule=(SM, SM + 11))[name]

    def paint(p):
        p.c.rectangle(-34, lo, 68, hi - lo)
        p.c.clip()
        body(p, cut)
    return Art(-34, lo, 34, hi, 11 if name != 'capsule' else 60, paint)


def pad(f, smoke=0.):
    f.sky([(-40, '#0f1410'), (-1, '#1c2620'), (0, '#ffb067'), (120, '#7f6a96'), (330, '#28406f'), (900, '#0b1430')])
    with f.world() as p:
        p.box(-900, -900, 900, -1, p.shade(0, 0, 0, -160, [(0, '#2b3029'), (1, '#0c0f0e')]))
        p.box(-80, -9, 80, -1, '#555b63')
        for x in (-62, -48):                                  # launch tower
            p.line([(x, -1), (x, 392)], '#a8352a', 2.2)
        for y in range(0, 390, 14):
            p.line([(-62, y), (-48, y + 14)], '#a8352a', .8)
            p.line([(-62, y), (-48, y)], '#a8352a', 1)
        for y in (120, 200, 268, 318):
            p.box(-48, y, -18, y + 4, '#7a4038')
        p.line([(-55, 392), (-55, 415), (-20, 408)], '#a8352a', 1.4)


def plume(f, x, y, h, w, a=1.):
    f.fire(x, y, 70, -h, w, w * .62, a, rate=2.2, seed=3)
    f.fire(x, y, 40, -h * .5, w * .7, w * .42, a, rate=2.8, seed=4)


def space(f, moon=None, earth=None):
    f.sky([(-100, '#05070f'), (500, '#05070f')], 0)
    from studio.cut import star_plate
    import cv2
    f.img = cv2.add(f.img, star_plate())
    if earth:
        x, y, r = earth
        with f.world() as p:
            p.lamp(x, y, r * 1.12, (.35, .65, 1), .55)
            p.disc(x, y, r, p.shade(x - r, y + r, x + r, y - r, [(0, '#8fd0ff'), (.35, '#2f7fd0'), (1, '#0a2450')]))
            rng = np.random.default_rng(3)
            for a, b, c in rng.random((26, 3)):
                q = r * .92 * b ** .5
                p.disc(x + q * math.cos(a * 6.3), y + q * math.sin(a * 6.3), r * (.05 + .11 * c), '#eef6ff', .32, squash=.35)
    if moon:
        x, y, r = moon
        with f.world() as p:
            p.disc(x, y, r, p.shade(x - r, y + r, x + r, y - r, [(0, '#f3f1ea'), (.6, '#a9a69f'), (1, '#4a4844')]))
            rng = np.random.default_rng(8)
            for a, b, c in rng.random((30, 3)):
                q = r * .9 * b ** .5
                p.disc(x + q * math.cos(a * 6.3), y + q * math.sin(a * 6.3), r * (.02 + .09 * c * c), '#8b8881', .6, edge='#d8d5cc', ew=r * .006)


def tally(f, i):
    """How much rocket is left, top right, always on screen once the pieces start to fall."""
    left = [363, 225, 111, 63, 36, 11][min(5, max(0, int(i) - 5))]
    f.hud('ROCKET LEFT', f'{left} FT')


def draw(f):
    i = f.i
    if i in (0, 11):
        f.view(0, 176, 3.35 + (.12 * cl(f.t / 3) if i == 0 else 0))
        f.shake(3)
        pad(f)
        f.art(rocket(False), 0, 10)
        plume(f, 0, 14, 90, 30)
        f.puffs(0, -10, 70, 30, 460, 46, '#f3d7b8', .55, .4, seed=8, grow=2.6)
        f.bloom(.6, 175)
        with f.world() as p:
            p.disc(0, 352, 17 + .8 * math.sin(f.t * 8), None, edge=RED, ew=2.6)
        f.arrow((86, 300), (22, 343), RED, 20)
        if i == 0:
            f.big(0, 'ONLY THIS', 1085, 190, WHITE, delay=-.3)
            f.big(0, 'CAME HOME', 1245, 190, GOLD, delay=-.3)
    elif i == 1:
        k = f.k(1, .75, .5)
        f.view(mix(0, 48, k), 178, mix(3.5, 3.2, k))
        pad(f)
        f.art(rocket(False), 0, 0)
        with f.world() as p:
            with p.at(108, mix(-330, 0, k)):                  # a plain silhouette with pedestal, 305 ft
                p.poly([(-34, 0), (34, 0), (30, 40), (22, 44), (18, 150), (-18, 150), (-22, 44), (-30, 40)], '#9b8f80')
                p.poly([(-15, 150), (15, 150), (12, 232), (9, 246), (-9, 246), (-13, 232)], '#5fa08d')
                p.disc(0, 254, 6.5, '#6fb3a0')
                for a in range(-3, 4):
                    p.line([(0, 256), (12 * math.sin(a * .42), 256 + 12 * math.cos(a * .42))], '#6fb3a0', 1)
                p.line([(9, 238), (17, 268), (17, 292)], '#5fa08d', 6)
                p.disc(17, 298, 5, '#ffd27a')
                p.box(-19, 208, -9, 226, '#5fa08d')
        f.label('363 FT', 2, 372, 78, GOLD, f.k(1, .1, .2))
        f.label('305 FT', 112, 318, 78, WHITE, k)
        f.bloom(.4, 190)
    elif i in (2, 3):
        cx, cy, z = f.track([(2, (0, 178, 3.4)), ((2, .4), (0, 84, 7.4)), (3, (0, 176, 3.4))], 1.5)
        f.view(cx, cy, z)
        pad(f)
        f.art(rocket(True), 0, 0)
        peel = f.k(2, .1, .8)
        if peel < 1:
            f.art(rocket(False), 0, 0, keep=(mix(-20, 20, peel), None))
        f.bloom(.35, 190)
        a = f.k(2, .9, .25) * (i == 2)
        f.label('KEROSENE', 0, 44, 70, WHITE, a)
        f.label('LIQUID OXYGEN', 0, 100, 70, WHITE, a)
        f.label('LIQUID OXYGEN', 0, 160, 60, WHITE, a)
        if i == 3:
            with f.world() as p:
                for n in range(400):                          # 400 elephants, each about 6 lines
                    k = f.k(3, .002 * n, .1)
                    if k > 0:
                        c, r = n % 20, n // 20
                        gx = (-150 + c * 12 if c < 10 else 42 + (c - 10) * 12)
                        with p.at(gx, 8 + r * 15.5, scale=.92 * k):
                            elephant(p)
        f.big(3, '6.2 MILLION LB', 1235, 130, GOLD)
    elif i == 4:
        cx, cy, z = f.track([(4, (0, 178, 3.4)), ((4, .5), (0, 341, 62))], 1.3)
        f.view(cx, cy, z)
        pad(f)
        f.art(rocket(True), 0, 0)
        if z > 14:
            f.art(part('capsule', True), 0, 0)
        f.bloom(.4, 185)
        with f.world() as p:
            for n in range(3):
                p.disc(-1 - 3.1 + n * 3.1, 339.5, 1.25, None, f.k(4, 1.65 + .14 * n, .15), edge=GOLD, ew=.14)
        f.big(4, '3 SEATS', 420, 170, GOLD, delay=1.6)
    elif i in (5, 6, 7):
        flight(f, i)
    elif i == 8:
        f.view(0, 300, 11)
        space(f, moon=(0, 150, 150))
        up = 90 * ss(f.since(8) / 2.4)
        with f.world() as p:
            with p.at(12, 297):                            # descent stage stays on the ground
                lander(p, True, False)
            with p.at(12, 297 + up * .35):
                lander(p, False, True)
        with f.world() as p:
            p.person(-16, 296, 6, '#f2f4f8', arms=.8)
            p.line([(-28, 296), (-28, 308)], '#d8dce4', .3)
            for n in range(7):
                p.box(-28, 303.6 + n * .64, -20.6, 304.24 + n * .64, '#b01c1c' if n % 2 == 0 else '#f2f4f8')
            p.box(-28, 305.6, -25, 308.1, '#1c3f8a')
        f.puffs(12, 304, 14, -6, 30, 3, '#cfcac0', .5 * (1 - f.k(8, .8, .6)), 1.4)
        f.bloom(.4, 200)
        f.big(8, 'STAYS HERE', 1240, 160, GOLD, delay=.6)
        tally(f, 8 + f.k(8, .6, .01))
    elif i == 9:
        u = f.k(9, .55, 1.6)
        f.view(0, 326, 19)
        space(f, earth=(30, 270, 42))
        with f.world() as p:
            p.c.save()
            p.c.translate(-9 * u, 324 - 17 * u)
            p.c.rotate(math.radians(34 * u))
            p.c.translate(0, -324)
            bell(p, 0, LMH - 2.5, 5, 3.4)
            p.poly(side(LMH + 1, SM, RS), metal(p, RS), edge='#cfd5de', ew=.3)
            p.box(-RS, LMH + 1, RS, LMH + 3, '#8d95a3')
            for s in (-1, 1):
                p.box(s * RS - .8, 326, s * RS + .8, 329, '#8d95a3')
            p.c.restore()
            with p.at(2 * u, 336 + 6 * u, -8 * u):
                capsule(p, 0, 0, False)
        f.burst(0, 336, f.q[9][0] + .55, 40, 16, '#ffe2b0', .22, 1.1, up=False, gravity=0)
        f.bloom(.4, 200)
        f.big(9, 'DUMPED', 1240, 190, RED, delay=.6)
        tally(f, 9 + f.k(9, .55, .01))
    else:
        f.view(0, 12, 26)
        fall = 34 * (1 - ss(f.since(10) / 1.1))
        bob = .4 * math.sin(f.t * 2.2) if fall == 0 else 0
        f.sky([(-60, '#062338'), (-.5, '#1f6f94'), (0, '#cfe9f5'), (40, '#6fb4dd'), (120, '#2a6aa8')])
        with f.world() as p:
            for s in (-1, 0, 1):                              # three parachutes
                x, y = s * 13, 38 + fall + 3 * (s == 0)
                p.poly([(x + 9 * math.cos(a), y + 7 * math.sin(a)) for a in np.linspace(0, math.pi, 20)] + [(x - 4, y + 1.5), (x + 4, y + 1.5)], '#f0f2f6')
                for k in (-1, 1):
                    a0 = .5 * math.pi + k * .32
                    p.poly([(x + 9 * math.cos(a), y + 7 * math.sin(a)) for a in np.linspace(a0 - .16, a0 + .16, 8)] + [(x + k * -2, y + 1.5)], '#e2562e')
                for k in (-9, -4, 4, 9):
                    p.line([(x + k, y + (0 if abs(k) > 5 else 1.5)), (0, 11 + fall)], '#f5f7fa', .12)
            with p.at(0, fall - 2.2 + bob, 4 * math.sin(f.t * 1.7)):
                capsule(p, 0, 0, False)
            q = [(x, .6 * math.sin(x * .7 + f.t * 3) + .3 * math.sin(x * 1.7 - f.t * 4)) for x in np.linspace(-26, 26, 80)]
            p.poly(q + [(26, -60), (-26, -60)], p.shade(0, 0, 0, -40, [(0, '#2b86ad', .82), (1, '#042033', .97)]))
            p.line(q, '#ffffff', .22, .8)
        f.burst(0, 0, f.q[10][0] + 1.0, 70, 30, '#e8f7ff', .5, 1.2)
        f.bloom(.3, 210)
        k = f.k(10, 1.5, .25)
        if k > 0:
            f.arrow((9.2, -2), (9.2, 8.6), GOLD, 12, k)
            f.arrow((9.2, 8.6), (9.2, -2), GOLD, 12, k)
            f.label('11 FT', 11, 2.4, 110, GOLD, k, 'l')


def elephant(p):
    p.disc(0, 5.6, 4.2, '#aab2c2', squash=.72)
    p.disc(4.2, 7, 2.2, '#aab2c2')
    p.line([(6, 7), (7.2, 4), (6.6, 1.6)], '#aab2c2', 1)
    for x in (-2.6, -.8, 1.4, 2.8):
        p.line([(x, 4), (x, .4)], '#aab2c2', 1.3, round_=False)


def lander(p, low, high):
    if low:
        p.poly([(-5, 3), (5, 3), (5, 7.4), (-5, 7.4)], '#c99a3c', edge='#7a5a1c', ew=.2)
        for s in (-1, 1):
            p.line([(s * 4.6, 6.6), (s * 8.4, 0), (s * 4.6, 3)], '#d8b05a', .45)
            p.disc(s * 8.6, 0, 1.2, '#b9a06a', squash=.3)
        p.line([(0, 3), (0, 0)], '#d8b05a', .4)
    if high:
        p.poly([(-4.6, 7.6), (4.6, 7.6), (4.2, 14), (2, 16.6), (-2.6, 16.2), (-4.4, 13)], '#aeb5c1', edge='#59606d', ew=.2)
        p.box(-2.8, 11, -1.2, 13, '#12151d')
        p.box(1.0, 11, 2.6, 13, '#12151d')
        p.box(-1, 7.8, 1, 10.6, '#5a606c')


def flight(f, i):
    """Three stages fall away, one per line. The rocket climbs through the camera."""
    d = .95 if i < 7 else 1.5
    if i == 5:
        f.view(0, 210, 3.5)
        f.sky([(-200, '#2f6aa8'), (180, '#17396c'), (480, '#060d22')], .4)
        f.puffs(0, -60, 40, 80, 900, 80, '#e8f0fa', .25, .05, seed=2)
    else:
        f.view(0, 280 if i == 6 else 300, 4.6 if i == 6 else 7.0)
        space(f, earth=(0, -300 if i == 6 else -10, 420 if i == 6 else 150), moon=None if i == 6 else (50, 362, 12))
    u = max(0., f.since(i, d))
    names = ('first', 'second', 'third')
    n = i - 5
    lo = (0, S1, S2)[n]
    f.shake(2.5 * (u == 0))
    # what is still attached
    lift = 8 * ss(u / 1.2) + 5 * u
    stay = [k for k in ('second', 'third', 'lander', 'service', 'capsule')][n:]
    for name in stay:
        f.art(part(name), 0, lift)
    if n < 3:
        with f.world() as p:                                   # escape tower goes with the first stage
            if n == 0:
                p.poly([(-1.05, 352 + lift), (1.05, 352 + lift), (1.05, 360 + lift), (0, 363 + lift), (-1.05, 360 + lift)], '#c8ced8')
    drop = -(14 * u + 38 * u * u)
    centre = (lo + (S1, S2, S3)[n]) / 2
    f.art(part(names[n]), 2 * u, centre + drop, -11 * u * (1 if n % 2 else -1), pivot=(0, centre))
    if u == 0:
        base = (4, S1 + 2, S2 + 2)[n]
        plume(f, 0, base, (110, 60, 34)[n], (26, 20, 7)[n], (1, .75, .8)[n])
    else:
        plume(f, 0, (S1 + 2, S2 + 2, LMH)[n] + lift, (56, 30, 0)[n] * min(1, u * 2), (20, 7, 3)[n], .8 * min(1, u * 2) * (n < 2))
        f.puffs(0, lo + (S1, S2 - S1, 40)[n] + 4, 22, -30, 60, 12, '#e8eef6', .5 * max(0, 1 - u), 1.2, seed=5)
    f.bloom(.6, 180)
    f.big(i, ('GONE', 'GONE', 'GONE')[n], 1240, 200, RED, delay=d)
    tally(f, i + (u > 0))


def cover(f):
    f.view(24, 214, 4.05, 1130)
    pad(f)
    f.art(rocket(True), 0, 0)
    f.bloom(.4, 185)
    with f.world() as p:
        p.disc(0, 341, 15, None, edge=RED, ew=3)
    f.arrow((92, 268), (20, 330), RED, 30)
    f.s.text('ONLY THIS', 540, 285, 230, WHITE, outline=.07, fit=1000)
    f.s.text('CAME HOME', 540, 1700, 260, GOLD, outline=.07, fit=1010)


def sound(m):
    m.score('space')
    m.fx(m.rumble(m.at(1) + .5, 140), 0, 1.3)
    m.fx(m.flames(m.at(1)), 0, .5)
    m.fx(m.whoosh(1), m.at(1) + .6, .4)
    m.fx(m.whoosh(1.1, 250, 6000), m.at(2), .55)
    m.fx(m.rush(1.8, 300, 1800), m.at(2) + .8, .10)
    for n in range(20):
        m.fx(m.knock(110 + n * 6), m.at(3) + n * .04, .22, n / 10 - 1)
    m.fx(m.boom(1.8), m.at(3) + .1, .7)
    m.fx(m.whoosh(1.6, 200, 5200), m.at(4) + .4, .5)
    for n in range(3):
        m.fx(m.ping(74 + 3 * n, .7), m.at(4) + 1.65 + n * .14, .4)
    for i, d in ((5, .95), (6, .95), (7, 1.5)):
        m.fx(m.rumble(d + .3, 150), m.at(i), 1.1)
        m.fx(m.crack(), m.at(i) + d, .7)
        m.fx(m.explosion(2.4), m.at(i) + d, .6)
        m.fx(m.whoosh(1.2, 200, 3000, False), m.at(i) + d + .05, .5)
    m.fx(m.whoosh(1.4, 300, 2600), m.at(8) + .2, .5)
    m.fx(m.boom(1.6), m.at(8) + .6, .6)
    m.fx(m.crack(), m.at(9) + .55, .6)
    m.fx(m.whoosh(1.4, 200, 2400, False), m.at(9) + .6, .5)
    m.fx(m.rush(1.8, 400, 5000), m.at(10) + 1.0, .5)
    m.fx(m.boom(1.8, 40), m.at(10) + 1.0, .8)
    m.fx(m.ping(79), m.at(10) + 1.5, .4)
