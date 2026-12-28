"""Apollo 13, drawn in three pieces that can fly together or alone. Units are feet, every piece stands upright.

v = 0 is the seam between the command module (above) and the service module (below).
Sizes and the contents of bay 4 follow NASA's press reference. Room layouts are simplified.
"""
import functools
import math

import numpy as np

from studio.cut import Art, Pen, cl, mix, tint

R = 6.42                                                       # 12 ft 10 in across
LM_AT = 22.9                                                   # the lander hangs upside down on the nose: its floor is this far from the seam
OX, HY = [(3.02, -7.35, 1.04), (5.10, -7.35, 1.04)], [(4.1, -10.0, 1.26), (4.1, -12.75, 1.26)]
CELLS = [2.75, 4.08, 5.41]
SKINS = ('#d9b594', '#c99f7c', '#e2bd9c')


def silver(p, r=R, k=1., cold=0.):
    tones = [(0, .30), (.10, .52), (.30, .98), (.46, .86), (.72, .50), (1, .20)]
    return p.shade(-r, 0, r, 0, [(a, (v * k * (1 - .10 * cold), v * k * (1 - .03 * cold), min(1, v * k * 1.05))) for a, v in tones])


def tank(p, x, y, r, tone, h=0., k=1.):
    """A sphere, or a capsule h tall."""
    g = p.shade(x - r, 0, x + r, 0, [(0, tint(tone, .38 * k)), (.30, tint(tone, 1.25 * k)), (.55, tint(tone, .88 * k)), (1, tint(tone, .26 * k))])
    if h:
        p.box(x - r, y - h / 2, x + r, y + h / 2, g, r=r * .92, edge='#0a0c12', ew=.07)
        for q in (-.28, .28):
            p.line([(x - r, y + h * q), (x + r, y + h * q)], tint(tone, .45), .08)
        return
    p.disc(x, y, r, g, edge='#0a0c12', ew=.07)
    p.disc(x - r * .34, y + r * .36, r * .20, '#ffffff', .55)
    p.line([(x - r, y), (x + r, y)], tint(tone, .45), .07)


def cell(p, x, y0, w, h, live=1.):
    g = p.shade(x - w / 2, 0, x + w / 2, 0, [(0, tint('#c98a2b', .35)), (.3, tint('#ffd36b', .6 + .4 * live)), (.6, tint('#d9992f', .55 + .45 * live)), (1, tint('#c98a2b', .25))])
    p.box(x - w / 2, y0, x + w / 2, y0 + h, g, r=.32, edge='#0a0c12', ew=.07)
    for k in (.2, .4, .6, .8):
        p.line([(x - w / 2 + .06, y0 + h * k), (x + w / 2 - .06, y0 + h * k)], '#5a3a10', .06, .8)
    p.disc(x, y0 + h + .12, .16, '#ffe9a8' if live > .5 else '#4a4030')


def bell(p, y0, y1, r0, r1, dark=1.):
    """The engine nozzle, from the throat (y1) down to the mouth (y0)."""
    n = [(r0 + (r1 - r0) * (1 - (1 - u) ** 1.9), y1 + (y0 - y1) * u) for u in np.linspace(0, 1, 14)]
    p.poly(n + [(-x, y) for x, y in n[::-1]], p.shade(-r1, 0, r1, 0, [(0, tint('#54463c', .4)), (.3, tint('#a88c74', dark)), (.6, tint('#6d5a4c', dark)), (1, tint('#54463c', .3))]), edge='#14100e', ew=.09)
    for k in (.3, .55, .8):
        x = r0 + (r1 - r0) * (1 - (1 - k) ** 1.9)
        p.line([(-x, y1 + (y0 - y1) * k), (x, y1 + (y0 - y1) * k)], '#2c241f', .09, .7)


def quad(p, x, y, s=1):
    """One of the four clusters of small steering jets."""
    p.box(x - .5, y - 1.3, x + .5, y + 1.3, '#c9ced6', edge='#454c58', ew=.06)
    for dx, dy, a in ((0, .75, 0), (0, -.75, 180), (.45, 0, -90), (-.45, 0, 90)):
        with p.at(x + dx, y + dy, a):
            p.poly([(-.14, 0), (.14, 0), (.32, .62), (-.32, .62)], '#6d5a4c', edge='#1a1512', ew=.05)


def sm_skin(p):
    bell(p, -24.2, -15, .9, 3.95)
    p.box(-R, -15, R, 0, silver(p), edge='#1b2029', ew=.12)
    p.box(-R, -2.1, R, 0, p.shade(-R, 0, R, 0, [(0, '#444c5a'), (.3, '#f3f6fa'), (.55, '#c6cdd8'), (1, '#2b313c')]))
    for k in np.linspace(-.92, .92, 9):                         # white radiators near the top
        x = R * math.sin(k * 1.45)
        p.box(x - .55 * math.cos(k * 1.3), -1.85, x + .55 * math.cos(k * 1.3), -.3, '#ffffff', .75, edge='#8a93a3', ew=.05)
    for x in (-4.55, -1.1, 1.75, 6.05):
        p.line([(x, -15), (x, -2.1)], '#39404d', .09, .75)
    for y in (-5.2, -8.4, -11.7):
        p.line([(-R, y), (R, y)], '#39404d', .05, .30)
    for x0, x1 in ((-4.3, -1.35),):                             # big radiator panel
        p.box(x0, -13.6, x1, -6.4, '#ffffff', .42, edge='#8a93a3', ew=.06)
        for y in np.arange(-13.1, -6.4, .62):
            p.line([(x0 + .1, y), (x1 - .1, y)], '#7d8798', .05, .7)
    r = np.random.default_rng(3)
    for a, b in r.random((240, 2)):
        p.disc(-R + 2 * R * a, -15 + 13 * b, .035, '#2b313c', .5)
    p.box(-R, -2.25, R, -2.0, '#2b313c', .8)
    p.box(-R, -15, R, -14.6, '#2b313c', .6)
    quad(p, -.0, -4.0)
    p.c.save()                                                  # the country's name, as the real one had it
    p.c.translate(.36, -13.9)
    p.c.rotate(math.pi / 2)
    p.c.scale(1, -1)
    p.c.select_font_face('Fira Sans SemiBold')
    p.c.set_font_size(.95)
    p.c.set_source_rgba(.12, .14, .20, .85)
    p.c.show_text('UNITED STATES')
    p.c.restore()


def bay(p, broken=False, live=1.):
    """Bay 4: fuel cells on top, two oxygen tanks, two hydrogen tanks."""
    p.box(1.75, -14.6, 6.2, -2.1, p.shade(1.7, 0, 6.2, 0, [(0, '#1b2436'), (.5, '#2a3650'), (1, '#121826')]))
    for y in (-6.15, -8.55, -11.35):
        p.box(1.75, y - .10, 6.2, y + .10, '#aeb6c4')
    if not broken:
        p.lamp(4, -4.2, 3.4, (1, .80, .40), .42 * live)
        p.lamp(4, -7.4, 2.8, (.35, .85, 1), .55 * live)
    for x in CELLS:
        with p.at(x, -5.95, (5 * math.sin(x * 3)) if broken else 0):
            cell(p, 0, 0, 1.2, 3.35, 0 if broken else live)
    for n, (x, y, r) in enumerate(OX):
        if broken and n == 1:
            continue
        tank(p, x, y, r, '#39c6ff' if not broken else '#5c7f92')
    for x, y, r in HY:
        tank(p, x, y, r, '#ff7a3c' if not broken else '#8a5a44')
    for a, b in (((3.0, -6.3), (2.75, -5.9)), ((5.1, -6.3), (5.41, -5.9)), ((4.1, -8.7), (4.08, -5.9)), ((3.02, -6.25), (5.1, -6.25))):
        p.line([a, b], '#d7dde6', .10)


def sm_inside(p, live=1.):
    bell(p, -24.2, -15, .9, 3.95)
    p.box(-R, -15, R, 0, '#141a28')
    p.box(-R, -2.1, R, 0, '#1d2535')
    for y in (-2.1, -14.7):
        p.box(-R, y - .12, R, y + .12, '#9aa3b2')
    tank(p, -4.05, -8.4, 2.02, '#3fae7c', 11.9)                 # oxidizer and fuel for the big engine
    p.box(-1.75, -14.6, 1.6, -2.1, '#0e131e')
    for y in (-4.4, -8.0):
        tank(p, -.06, y, 1.55, '#b9a7e6')                       # helium
    p.poly([(-.95, -10.6), (.85, -10.6), (.85, -13.2), (.62, -15), (-.72, -15), (-.95, -13.2)], p.shade(-1, 0, 1, 0, [(0, '#5a5048'), (.35, '#e0c8ac'), (1, '#3a332d')]), edge='#14100e', ew=.08)
    p.line([(-2.1, -12.6), (-.9, -11.6)], '#3fae7c', .28)
    p.line([(-.05, -9.6), (-.05, -10.6)], '#b9a7e6', .22)
    bay(p, live=live)
    for x in (-1.85, 1.68):
        p.box(x - .09, -14.7, x + .09, -2.1, '#9aa3b2')
    p.box(-R, -15, R, 0, None, edge='#dfe5ee', ew=.22)


def hole():
    """Outline of the missing panel: 13 feet tall."""
    r = np.random.default_rng(5)
    left = [(1.72 + r.uniform(-.12, .16), y) for y in np.linspace(-14.7, -2.1, 15)]
    right = [(6.18 + r.uniform(-.18, .10), y) for y in np.linspace(-2.1, -14.7, 15)]
    return left + right


def sm_broken(p):
    sm_skin(p)
    with p.clip(hole()):
        bay(p, True)
        p.box(1.7, -15, 6.3, -2, '#05070c', .35)
        r = np.random.default_rng(9)
        for a, b, c, e in r.random((46, 4)):                    # torn foil and wires
            x, y = 1.9 + 4.2 * a, -14 + 11.4 * b
            p.line([(x, y), (x + .8 * (c - .5), y - .5 - .7 * e), (x + 1.7 * (c - .5), y - .9 - 1.0 * e)], ('#e9c35c', '#d7dde6', '#8a6a2c', '#c2553a')[int(e * 4)], .07 + .06 * c, .95)
        p.disc(5.0, -7.3, 1.5, '#0a0c12', .8)
        for k in range(9):
            an = k * .7
            p.poly([(5.0 + 1.0 * math.cos(an), -7.3 + 1.0 * math.sin(an)), (5.0 + 1.9 * math.cos(an + .2), -7.3 + 1.7 * math.sin(an + .2)), (5.0 + 1.1 * math.cos(an + .5), -7.3 + 1.1 * math.sin(an + .5))], '#4a5a68')
    p.poly(hole(), None, edge='#0a0c12', ew=.24)
    r = np.random.default_rng(2)
    for x, y in hole()[::2]:                                    # bent metal along the edge
        p.poly([(x, y + .3), (x + r.uniform(-.7, .7), y + r.uniform(-.1, .5)), (x, y - .3)], '#aab2bf', edge='#2b313c', ew=.05)
    p.poly([(1.7, -15), (-.6, -11), (-1.6, -9), (-.4, -8.6), (1.7, -10.4)], '#1a1512', .30)      # soot


CM = [(-R, .55), (-6.15, 1.15), (-1.75, 7.9), (-1.55, 9.0), (-1.35, 9.2), (-1.35, 10.6), (1.35, 10.6), (1.35, 9.2), (1.55, 9.0), (1.75, 7.9), (6.15, 1.15), (R, .55), (R, .1), (5.9, -.35)]
SHIELD = [(5.9 * math.sin(a), -.35 - 1.15 * math.cos(a) + .0) for a in np.linspace(math.pi / 2, -math.pi / 2, 21)]
CM = CM + SHIELD[1:-1] + [(-5.9, -.35), (-R, .1)]


def cm_skin(p, burnt=0.):
    p.poly(CM, silver(p, R, 1 - .45 * burnt, 1))
    with p.clip(CM):
        for y in np.arange(1.2, 9, .62):
            p.line([(-R, y), (R, y)], '#5d6878', .05, .5)
        for x in np.linspace(-1, 1, 9):
            p.line([(x * 6.2, .5), (x * 1.6, 8.6)], '#5d6878', .05, .4)
        p.poly([(-9, -2), (9, -2), (9, .42), (-9, .42)], p.shade(0, .42, 0, -1.6, [(0, '#8a6a4c'), (1, '#4a3426')]))
        if burnt:
            p.poly([(-9, -2), (9, -2), (9, 9), (-9, 9)], p.shade(0, -1, 0, 8, [(0, '#1a100a', .75 * burnt), (.5, '#2c1a10', .45 * burnt), (1, '#2c1a10', 0)]))
    for x in (-2.55, 2.55):                                     # windows
        with p.at(x, 4.6, 14 * (1 if x < 0 else -1)):
            p.box(-.62, -.62, .62, .62, '#12161f', edge='#e9eef5', ew=.12, r=.16)
            p.box(-.40, -.40, .40, .40, '#ffd98a' if not burnt else '#3a2f22', r=.1)
    p.box(-1.05, 2.2, 1.05, 4.9, '#b9c2ce', edge='#39404d', ew=.10, r=.2)       # hatch
    p.box(-.42, 3.7, .42, 4.5, '#12161f', edge='#39404d', ew=.06, r=.12)
    p.poly(CM, None, edge='#1b2029', ew=.12)


def man(p, x, y, h=5.7, turn=0., suit='#e9e6da', arm=(20, 30), arm2=(-18, 20), leg=(6, 0), leg2=(-6, 0), face=1, head=0, lean=0.):
    """A plain figure in a flight suit. Angles in degrees from straight down, forward is positive. No face."""
    d = lambda a: (math.sin(math.radians(a)), -math.cos(math.radians(a)))
    with p.at(x, y, turn, h, sx=h * face):
        with p.at(0, .47, lean):
            s0, hip = (0., .30), (0., 0.)
            limbs = []
            for (a, b), at, l1, l2, w in ((leg2, hip, .22, .23, .098), (arm2, s0, .155, .15, .066), (leg, hip, .22, .23, .098), (arm, s0, .155, .15, .066)):
                u, v = d(a), d(a + b)
                k = (at[0] + u[0] * l1, at[1] + u[1] * l1)
                limbs.append(([at, k, (k[0] + v[0] * l2, k[1] + v[1] * l2)], w))
            dark = tint(suit, .62)
            for pts, w in limbs[:2]:
                p.line(pts, '#10131a', w + .030)
                p.line(pts, dark, w)
            p.line([hip, (0, .28)], '#10131a', .225)
            p.line([hip, (0, .28)], suit, .195)
            for pts, w in limbs[2:]:
                p.line(pts, '#10131a', w + .030)
                p.line(pts, tint(suit, .88), w)
            for pts, w in limbs:
                if w < .08:
                    p.disc(*pts[-1], .036, SKINS[head])
            p.disc(0, .425, .083, '#10131a')
            p.disc(0, .425, .072, SKINS[head])
            p.poly([(-.074, .43), (-.066, .49), (-.02, .512), (.04, .505), (.070, .465), (.02, .462), (-.03, .45), (-.045, .40), (-.07, .39)], ('#5a4634', '#3a2a1e', '#6e5236')[head])
            p.line([(-.076, .425), (-.045, .345), (.03, .345)], '#20242e', .016)   # headset


def seat(p, x, y, w=1.85):
    p.box(x - w / 2, y, x + w / 2, y + 3.4, '#46526b', edge='#141926', ew=.08, r=.3)
    p.box(x - w / 2 + .2, y + .3, x + w / 2 - .2, y + 3.1, '#5d6c8a', r=.25)


def cm_inside(p, crew=True, light=1.):
    p.poly(CM, '#1b2130')
    room = [(-5.55, 1.0), (-1.9, 6.75), (1.9, 6.75), (5.55, 1.0), (5.3, .45), (-5.3, .45)]
    p.poly(room, p.shade(0, 7, 0, .4, [(0, tint('#6e5a3c', light)), (1, tint('#a98a58', light))]))
    with p.clip(CM):
        for s in (-1, 1):                                       # parachutes and tanks around the nose
            p.poly([(s * 1.45, 7.05), (s * 2.0, 7.05), (s * 1.62, 9.0), (s * 1.35, 9.0)], '#ff8a4a')
        p.box(-1.0, 6.75, 1.0, 11, p.shade(-1, 0, 1, 0, [(0, '#3a3024'), (.4, tint('#d9b878', light)), (1, '#3a3024')]))
        p.poly([(-9, -2), (9, -2), (9, .1), (-9, .1)], p.shade(0, .1, 0, -1.6, [(0, '#b07a4a'), (1, '#6a4026')]))
    with p.clip(room):
        for k in range(4):
            p.lamp(-3 + 2 * k, 6.1, 3.0, (1, .85, .55), .40 * light)
        p.poly([(-4.3, 2.9), (-2.0, 6.5), (2.0, 6.5), (4.3, 2.9), (3.7, 2.9), (1.6, 5.9), (-1.6, 5.9), (-3.7, 2.9)], '#2a3140')
        r = np.random.default_rng(6)
        for a, b, c in r.random((90, 3)):                       # lit switches
            u = -1.6 + 3.2 * a
            p.box(u, 5.97 + .42 * b, u + .10, 6.05 + .42 * b, ('#ffd166', '#7fe3ff', '#ff8a6a', '#b9ffb0')[int(c * 4)], light)
        for s in (-1, 1):
            for a, c in r.random((26, 2)):
                x, y = mix(1.75, 4.0, a), mix(6.1, 2.95, a)
                p.box(s * x - .06, y - .02, s * x + .06, y + .10, ('#ffd166', '#7fe3ff', '#b9ffb0')[int(c * 3)], light)
        for n, x in enumerate((-2.35, 0, 2.35)):
            seat(p, x, .75)
            if crew:
                man(p, x, -1.05, 5.5, 0, ('#e9e6da', '#cfd9e6', '#e6d6b4')[n], (28, 118), (-28, -118), (24, 0), (-24, 0), head=n)
    p.box(-5.3, .28, 5.3, .6, '#59657c')
    p.poly(room, None, edge='#dfe5ee', ew=.14)
    p.poly(CM, None, edge='#dfe5ee', ew=.20)


# --- the lander -------------------------------------------------------------------
def foil(p, pts, tones, n=70, seed=1, a=1.):
    """Crinkled foil: small facets that catch the light."""
    from scipy.spatial import Delaunay
    r = np.random.default_rng(seed)
    pts = np.array(pts, float)
    lo, hi = pts.min(0), pts.max(0)
    edge = [q + (w - q) * k / 6 for q, w in zip(pts, np.roll(pts, -1, 0)) for k in range(6)]
    v = np.vstack([edge, r.uniform(lo, hi, (n, 2))])
    with p.clip([tuple(q) for q in pts]):
        for t in Delaunay(v).simplices:
            m = v[t].mean(0)
            k = .45 + .75 * r.random() ** 1.6 + .22 * (hi[0] - m[0]) / max(1e-6, hi[0] - lo[0])
            c = tint(tones[int(r.integers(len(tones)))], k)
            p.poly([tuple(q) for q in v[t]], c, a, edge=c, ew=.02)


BODY = [(-6.9, -5.6), (6.9, -5.6), (7.05, -5.2), (7.05, -.4), (6.7, 0), (-6.7, 0), (-7.05, -.4), (-7.05, -5.2)]
TOPS = [(-6.6, .3), (-6.6, 5.6), (-5.4, 7.1), (-3.3, 7.6), (-2.9, 9.0), (-1.6, 9.4), (-1.6, 12.3), (1.6, 12.3), (1.6, 9.4), (2.7, 9.1), (4.9, 7.4), (6.5, 4.9), (6.7, 2.9), (5.7, .9), (5.5, .1), (-6.0, .1)]
CABIN = [(-1.9, .55), (-1.9, 8.1), (-1.0, 8.75), (1.9, 8.55), (4.35, 6.95), (5.85, 4.75), (6.0, 3.0), (5.1, 1.1), (5.0, .55)]


def legs(p):
    for s in (-1, 1):
        for a, b, w in (((s * 6.6, -.6), (s * 13.9, -9.7), .42), ((s * 7.0, -5.0), (s * 11.9, -7.3), .24), ((s * 6.9, -1.4), (s * 11.2, -6.4), .20)):
            p.line([a, b], '#14161c', w + .16)
            p.line([a, b], '#caa24a', w)
        p.poly([(s * 13.9 - 1.6, -10.15), (s * 13.9 + 1.6, -10.15), (s * 13.9 + 1.0, -10.6), (s * 13.9 - 1.0, -10.6)], '#d8b45c', edge='#3a2a10', ew=.08)
        p.line([(s * 13.9, -10.1), (s * 13.9, -9.5)], '#d8b45c', .5)
    for s in (-.4, .4):                                         # the leg that faces us, with the ladder
        p.line([(3.4 + s, -.6), (3.4 + s, -8.6)], '#c9ced6', .13)
    for y in np.arange(-8.2, -.8, .72):
        p.line([(3.0, y), (3.8, y)], '#c9ced6', .10)


def lm_skin(p):
    legs(p)
    bell(p, -8.7, -5.4, .9, 2.7, .7)
    foil(p, BODY, ('#e3a92e', '#c7831d', '#ffd566', '#9a5f14'), 170, 3)
    for x in (-3.5, 3.0):
        p.line([(x, -5.6), (x, 0)], '#4a300a', .09, .8)
    p.poly(BODY, None, edge='#2a1a06', ew=.12)
    foil(p, TOPS, ('#aab2bf', '#8d95a4', '#c9d0da', '#5b6372'), 90, 8)
    foil(p, [(-6.5, .4), (-6.5, 5.5), (-3.4, 5.9), (-3.2, .4)], ('#2b2f3a', '#3c4250', '#1d2029'), 24, 4)
    foil(p, [(-1.4, 5.4), (2.4, 5.6), (2.4, 7.8), (-1.4, 8.2)], ('#d9a640', '#b07a22', '#f3cf6a'), 24, 5)
    p.poly([(3.3, 3.9), (5.9, 4.4), (4.1, 6.4)], '#0d1118', edge='#e9eef5', ew=.14)       # a triangular window
    p.poly([(3.65, 4.2), (5.4, 4.55), (4.2, 5.9)], '#ffd98a')
    p.box(3.0, .6, 5.1, 3.0, '#7a8291', edge='#1b2029', ew=.10, r=.15)
    quad(p, -4.9, 4.2)
    p.line([(-2.4, 9.2), (-4.6, 10.9)], '#c9ced6', .14)                                    # dish
    p.disc(-4.9, 11.2, 1.05, '#d9dee6', edge='#39404d', ew=.08, squash=.75)
    p.poly(TOPS, None, edge='#1b2029', ew=.12)
    p.box(-1.6, 11.6, 1.6, 12.3, '#5b6372', edge='#1b2029', ew=.08)


def cabin(p, light=1.):
    """The room, without people."""
    p.poly(CABIN, p.shade(0, 8.7, 0, .5, [(0, tint('#56697a', light)), (1, tint('#8597a5', light))]))
    with p.clip(CABIN):
        for x in (-1.2, 1.6):
            p.lamp(x, 7.6, 4.2, (1, .88, .60), .55 * light)
        p.box(-1.9, .5, 5.2, .95, '#39424f')
        p.box(-1.95, 1.0, -.95, 4.6, tint('#a9b4c0', light), edge='#2a313c', ew=.07, r=.1)                 # cabinets at the back
        for y in (1.5, 2.6, 3.7):
            p.box(-1.8, y, -1.1, y + .75, tint('#7d8a99', light), r=.08)
        p.poly([(3.3, 1.2), (5.1, 1.2), (5.9, 3.2), (4.5, 3.5)], tint('#2a3140', max(.5, light)))          # the panel under the window
        p.poly([(2.2, 8.4), (4.3, 7.0), (4.0, 6.3), (1.9, 7.7)], tint('#2a3140', max(.5, light)))
        r = np.random.default_rng(6)
        for a, b, c in r.random((44, 3)):
            x, y = 3.7 + 1.4 * a, 1.6 + 1.7 * b
            p.box(x, y, x + .10, y + .09, ('#ffd166', '#7fe3ff', '#ff8a6a', '#b9ffb0')[int(c * 4)], light)
        for a, c in r.random((22, 2)):
            x = mix(2.2, 4.0, a)
            p.box(x, mix(7.95, 6.75, a), x + .10, mix(8.04, 6.84, a), ('#ffd166', '#7fe3ff', '#b9ffb0')[int(c * 3)], light)
        p.poly([(5.95, 4.55), (4.45, 6.85), (4.25, 6.6), (5.65, 4.45)], '#0b1a2c', edge='#e9eef5', ew=.08)  # window, edge-on


def lm_inside(p, light=1., crew=True):
    legs(p)
    bell(p, -8.7, -5.4, .9, 2.7, .7)
    p.poly(BODY, '#2a2010')
    with p.clip(BODY):
        p.box(-1.7, -5.6, 1.7, 0, '#17120a')
        p.poly([(-1.0, -1.1), (1.0, -1.1), (1.15, -3.6), (.9, -5.6), (-.9, -5.6), (-1.15, -3.6)], p.shade(-1, 0, 1, 0, [(0, '#5a5048'), (.35, '#e0c8ac'), (1, '#3a332d')]), edge='#14100e', ew=.08)
        tank(p, -3.35, -2.8, 1.55, '#3fae7c', 4.6)
        tank(p, 3.35, -2.8, 1.55, '#d9682f', 4.6)
        for y in (-5.1, -3.75, -2.4, -1.05):                    # four batteries
            p.box(-6.75, y - .1, -5.15, y + .95, '#e0b23a', edge='#4a3408', ew=.07, r=.1)
        tank(p, 5.98, -4.1, .86, '#2f8dff', 2.3)                # water
        tank(p, 5.98, -1.5, .80, '#39c6ff')                     # oxygen
    p.poly(BODY, None, edge='#f0c75a', ew=.24)
    p.poly(TOPS, '#1d2430')
    with p.clip(TOPS):
        for x, y, r, c in ((-3.2, 6.2, .8, '#39c6ff'), (-3.2, 2.0, 1.15, '#3fae7c'), (-5.4, 4.9, .7, '#b9a7e6'), (-5.4, 3.2, .7, '#b9a7e6')):
            tank(p, x, y, r, c)
        p.box(-6.3, .5, -4.6, 2.2, '#e0b23a', edge='#4a3408', ew=.07, r=.1)
    cabin(p, light)
    p.box(-1.05, 8.4, 1.05, 12.3, p.shade(-1, 0, 1, 0, [(0, '#2a3140'), (.4, tint('#aebccb', light)), (1, '#2a3140')]))
    if crew == 3:
        man(p, -.35, .95, 5.6, 0, '#cfd9e6', (40, 60), (-14, 20), face=1, head=1)
    if crew:
        man(p, 1.3, .95, 5.6, 0, '#e9e6da', (70, 40), (-10, 40), face=1, head=0)
        man(p, 3.0, .95, 5.6, 0, '#e6d6b4', (60, 60), (10, 60), face=1, head=2)
    p.poly(CABIN, None, edge='#dfe5ee', ew=.12)
    p.poly(TOPS, None, edge='#dfe5ee', ew=.20)


PAINT = {
    'sm': (lambda p: sm_skin(p), (-8, -24.8, 8, .6)), 'sm_in': (lambda p: sm_inside(p), (-8, -24.8, 8, .6)), 'sm_out': (lambda p: sm_inside(p, .25), (-8, -24.8, 8, .6)),
    'sm_hole': (sm_broken, (-8, -24.8, 8, .6)),
    'cm': (lambda p: cm_skin(p), (-7, -2, 7, 11.2)), 'cm_burnt': (lambda p: cm_skin(p, 1.), (-7, -2, 7, 11.2)), 'cm_in': (lambda p: cm_inside(p), (-7, -2, 7, 11.2)),
    'cm_dark': (lambda p: cm_inside(p, False, .22), (-7, -2, 7, 11.2)), 'cm_empty': (lambda p: cm_inside(p, False), (-7, -2, 7, 11.2)),
    'lm': (lm_skin, (-16.2, -11, 16.2, 12.8)), 'lm_in': (lambda p: lm_inside(p), (-16.2, -11, 16.2, 12.8)), 'lm_dark': (lambda p: lm_inside(p, .30, False), (-16.2, -11, 16.2, 12.8)),
    'lm_three': (lambda p: lm_inside(p, 1., 3), (-16.2, -11, 16.2, 12.8)),
    'lm_empty': (lambda p: lm_inside(p, 1., False), (-16.2, -11, 16.2, 12.8)),
}


@functools.lru_cache(None)
def art(name, ppf=90):
    paint, box = PAINT[name]
    return Art(*box, ppf, paint)


@functools.lru_cache(None)
def torn():
    """The lander in two pieces, for the end of its story."""
    r = np.random.default_rng(12)
    return art('lm').split([(r.uniform(-1.4, 1.6), y) for y in np.linspace(-11, 12.8, 16)])


def spot(x, y, turn, u, v):
    """Where a point of the stack (u across, v along) lands in the scene. turn = -90 flies nose to the right."""
    a = math.radians(turn)
    return x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)


def stack(f, x=0., y=0., turn=-90., sm='sm', cm='cm', lm='lm', scale=1., a=1., tone=None, keep=None, lm_tone=None, cm_tone=None):
    """The three ships docked nose to nose. x, y is the seam between the command and service modules."""
    if lm:
        f.art(art(lm), *spot(x, y, turn, 0, LM_AT * scale), turn + 180, scale, a, tone=lm_tone or tone, keep=keep)
    if sm:
        f.art(art(sm), x, y, turn, scale, a, tone=tone, keep=keep)
    if cm:
        f.art(art(cm), x, y, turn, scale, a, tone=cm_tone or tone, keep=keep)
