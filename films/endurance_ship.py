"""The Endurance, the lifeboat James Caird, the ice and the people. Units are feet, y = 0 is the sea, the bow points right.

Length, beam, draught, the three masts, the open engine room and the thick bow follow the sources of the film. Rooms and rigging are simplified.
"""
import functools
import math

import numpy as np

from studio.cut import H, W, Art, cl, mix, tint

INK = '#101318'
SKIN = ('#e6b78c', '#d3a077', '#efc7a0', '#c48d62')
HAIR = ('#3b2a1e', '#6d4b2c', '#201a17', '#9c7440')
WEAR = {                                                       # top, trousers, boots, hood or coat, hat
    'wool': ('#3c5272', '#3d3a3c', '#54402c', None, 'knit'), 'smock': ('#b39a66', '#8d7a54', '#5b4630', 'hood', 'knit2'), 'tan': ('#a5835a', '#4a4540', '#54402c', None, 'balaclava'),
    'green': ('#5f7050', '#474234', '#54402c', None, 'knit'), 'boss': ('#e9e2cf', '#5d564a', '#4a3826', None, 'knit3'), 'coat': ('#33415c', '#2f3340', '#3a2c20', 'coat', 'cap'),
    'grime': ('#5a5044', '#3d372f', '#3a2c20', None, 'balaclava'), 'grime2': ('#6b5f4b', '#443d33', '#3a2c20', 'hood', 'knit2'), 'suit': ('#4d4f5b', '#3e404b', '#211b18', None, 'none'),
    'boy': ('#8a5f4a', '#4a5068', '#3a2c20', None, 'flat'), 'cook': ('#d9d2c2', '#4a4540', '#54402c', None, 'none'), 'modern': ('#e2622b', '#2a3550', '#20242c', 'hood', 'knit3'),
    'shade': ('#10151e', '#10151e', '#10151e', None, 'knit'), 'guest': ('#8c5a4a', '#d8c9a4', '#4a3322', 'coat', 'flat'),
}
rnd = lambda seed, n, k=4: np.random.default_rng(seed).random((n, k))


# --- people --------------------------------------------------------------------------
def stride(t, amp=1., rate=5., phase=0.):
    """Limbs of somebody walking, for sailor(**stride(t))."""
    s, c = math.sin(t * rate + phase), math.cos(t * rate + phase)
    return dict(leg=(24 * s * amp, -(7 + 32 * max(0, c)) * amp), leg2=(-24 * s * amp, -(7 + 32 * max(0, -c)) * amp), arm=(-20 * s * amp, 26 * amp), arm2=(20 * s * amp, 26 * amp))


def sailor(p, x, y, h=5.8, wear='wool', arm=(12, 16), arm2=(-9, 14), leg=(5, -2), leg2=(-6, -2), face=1, turn=0., lean=0., nod=0., skin=0, hair=0, hat='', beard=True, line=.024, sit=False, scarf=None):
    """A plain, bulky figure without a face, dressed for the cold. Angles in degrees from straight down, forward is positive. (x, y) is the sole, or the seat when sitting."""
    top, legs, boot, extra, own = WEAR[wear]
    hat = own if hat == '' else hat
    flat = wear == 'shade'
    edge = top if flat else INK
    d = lambda a: (math.sin(math.radians(a)), -math.cos(math.radians(a)))
    down = lambda a, b: .235 * math.cos(math.radians(a)) + .235 * math.cos(math.radians(a + b))
    up = .07 if sit else max(down(*leg), down(*leg2)) + .03
    far = (lambda c: c) if flat else (lambda c: tint(c, .70))
    with p.at(x, y, turn, h, sx=h * face):
        with p.at(0, up, -lean):
            def limb(at, a, b, l1, l2, w0, w1, tone, end=None, toe=0.):
                u, v = d(a), d(a + b)
                k = (at[0] + u[0] * l1, at[1] + u[1] * l1)
                e = (k[0] + v[0] * l2, k[1] + v[1] * l2)
                p.line([at, k], edge, w0 + line)
                p.line([k, e], edge, w1 + line)
                p.line([at, k], tone, w0)
                p.line([k, e], tone, w1)
                if end and toe:                                # a high boot
                    m = (mix(k[0], e[0], .35), mix(k[1], e[1], .35))
                    q = (e[0] + toe * math.cos(math.radians(a + b)), e[1] + toe * math.sin(math.radians(a + b)))
                    p.line([m, e, q], edge, w1 * 1.02 + line)
                    p.line([m, e, q], end, w1 * 1.02)
                elif end:
                    p.disc(*e, w1 * .66, end, edge=edge, ew=line * .5)
            s0, hip = (.0, .315), (0., 0.)
            mitt = top if flat else tint(boot, 1.5)
            limb(hip, leg2[0] + lean, leg2[1], .235, .235, .108, .088, far(legs), far(boot), .055)
            limb(s0, *arm2, .165, .150, .086, .074, far(top), far(mitt))
            limb(hip, leg[0] + lean, leg[1], .235, .235, .112, .092, legs, boot, .06)
            if extra == 'coat':
                k = max(leg[0], leg2[0], 6) / 57, min(leg[0], leg2[0], -6) / 57
                p.poly([(-.105, .30), (.10, .30), (.108, .02), (.07 + .18 * k[0], -.16), (-.07 + .18 * k[1], -.16), (-.112, .02)], top, edge=edge, ew=line * .55)
            body = [(-.100, -.01), (-.114, .15), (-.108, .27), (-.07, .350), (.0, .372), (.066, .350), (.104, .27), (.112, .15), (.098, -.01)]
            p.poly(body, top, edge=edge, ew=line * .55)
            if not flat:
                p.poly([(-.100, -.01), (-.114, .15), (-.108, .27), (-.07, .350), (-.03, .355), (-.055, -.01)], tint(top, .78), .85)
                if extra is None:                              # knitted hem
                    p.line([(-.098, .012), (.096, .012)], tint(top, .62), .03)
                else:
                    p.line([(-.108, .085), (.106, .085)], tint(boot, .8), .022)
            p.line([(0, .355), (.008, .425)], edge, .075 + line)
            p.line([(0, .355), (.008, .425)], SKIN[skin] if not flat else top, .075)
            p.line([(-.05, .372), (.055, .372)], scarf or (tint(top, .84) if not flat else top), .058)
            with p.at(.010, .405, -nod):
                p.disc(.004, .070, .083, SKIN[skin] if not flat else top, edge=edge, ew=line * .5)
                if not flat:
                    p.disc(.086, .060, .016, SKIN[skin])
                    if beard:
                        p.poly([(-.050, .050), (-.030, -.002), (.030, -.026), (.074, -.006), (.088, .036), (.050, .046), (.020, .060), (-.030, .072)], HAIR[hair])
                    else:
                        p.poly([(-.06, .028), (-.078, .07), (-.05, .09), (-.04, .05)], HAIR[hair])
                if hat in ('knit', 'knit2', 'knit3'):
                    c = dict(knit='#8c3a30', knit2='#57607a', knit3='#39485c')[hat] if not flat else top
                    p.poly([(-.092, .080), (-.088, .135), (-.045, .178), (.02, .186), (.072, .150), (.092, .092)], c, edge=edge, ew=line * .5)
                    p.line([(-.088, .090), (.086, .100)], tint(c, .72), .030)
                elif hat == 'balaclava':
                    c = '#4c4238'
                    p.poly([(-.066, -.018), (-.092, .06), (-.078, .135), (-.01, .166), (.060, .142), (.082, .104), (.040, .104), (.020, .060), (.040, .004), (.02, -.02)], c, edge=edge, ew=line * .5)
                elif hat == 'cap':
                    p.poly([(-.100, .098), (-.104, .142), (-.01, .172), (.095, .150), (.094, .098)], '#232a3a', edge=edge, ew=line * .5)
                    p.poly([(.05, .096), (.140, .074), (.13, .102)], '#0e1016')
                elif hat == 'flat':
                    p.poly([(-.095, .095), (-.09, .14), (-.01, .165), (.09, .135), (.135, .10), (.08, .098)], '#55493c', edge=edge, ew=line * .5)
                elif hat == 'none':
                    p.poly([(.066, .120), (.02, .158), (-.045, .150), (-.086, .100), (-.082, .04), (-.055, .03), (-.048, .084), (-.01, .104), (.048, .100)], HAIR[hair])
                if extra == 'hood' and not flat:
                    p.poly([(-.110, -.02), (-.128, .03), (-.108, .07), (-.072, .04), (-.05, -.02)], tint(top, .86), edge=edge, ew=line * .5)
            limb(s0, *arm, .165, .150, .090, .076, top if flat else tint(top, 1.10), mitt)


def lying(p, x, y, h=5.6, wear='wool', face=1, bag='#8a6f4e', skin=0, hair=0, breath=0.):
    """Asleep in a reindeer sleeping bag; the head lies at x, the feet point away from `face`."""
    with p.at(x, y, 0, 1, sx=face):
        p.poly([(-h, .10), (-h * .98, .95), (-h * .6, 1.22 + breath), (-.9, 1.30 + breath), (-.25, .95), (-.25, .10)], bag, edge=INK, ew=.10)
        p.poly([(-h, .10), (-h * .98, .45), (-.3, .45), (-.25, .10)], tint(bag, .70))
        for k in range(9):
            q = -h * .92 + k * h * .09
            p.line([(q, .55), (q + .22, .85)], tint(bag, 1.35), .06, .7)
        p.disc(.10, .72, .44, SKIN[skin], edge=INK, ew=.07)
        p.poly([(-.34, .60), (-.28, 1.10), (.10, 1.26), (.42, 1.06), (.30, .98), (-.02, .95), (-.12, .60)], HAIR[hair])


def dog(p, x, y, s=1., face=1, t=0., tone='#8c8378', run=0., sit=False):
    """A sled dog, about two feet at the shoulder."""
    with p.at(x, y, 0, s, sx=s * face):
        sw = math.sin(t * 9) * run
        legs = [(-1.0, .22 * sw), (-.72, -.22 * sw), (.62, -.22 * sw), (.90, .22 * sw)]
        if sit:
            p.poly([(-1.1, 0), (-1.25, .7), (-.7, 1.25), (.3, 1.95), (.75, 1.6), (.55, .5), (.5, 0)], tone, edge=INK, ew=.07)
        else:
            for q, k in legs:
                p.line([(q, 1.1), (q + k, .08)], INK, .30)
                p.line([(q, 1.1), (q + k, .08)], tint(tone, .8), .20)
            p.poly([(-1.25, 1.15), (-1.15, 1.95), (-.3, 2.02), (.7, 2.12), (1.05, 1.75), (.9, 1.05), (.2, .95), (-.7, 1.0)], tone, edge=INK, ew=.07)
            p.poly([(-1.0, 1.05), (-.2, 1.0), (.8, 1.1), (.6, 1.3), (-.8, 1.3)], tint(tone, 1.35))
        b = 0 if not sit else -.05
        w = .12 * math.sin(t * 7)
        p.line([(-1.15, 1.8 if not sit else .5), (-1.55, 2.3 + w if not sit else .9), (-1.25, 2.75 + w if not sit else 1.35)], INK, .36)
        p.line([(-1.15, 1.8 if not sit else .5), (-1.55, 2.3 + w if not sit else .9), (-1.25, 2.75 + w if not sit else 1.35)], tint(tone, 1.2), .26)
        p.poly([(.55, 1.6 + b), (.62, 2.55 + b), (.78, 3.0 + b), (.95, 2.62 + b), (1.25, 2.55 + b), (1.80, 2.18 + b), (1.72, 1.98 + b), (1.2, 1.95 + b), (1.0, 1.6 + b)], tone, edge=INK, ew=.07)
        p.disc(1.80, 2.12 + b, .09, INK)
        p.disc(1.18, 2.36 + b, .06, INK)


def penguin(p, x, y, h=2.2, t=0., face=1, gentoo=False):
    """Waddling, seen from the side."""
    with p.at(x, y, 5 * math.sin(t * 5 + x), h, sx=h * face):
        p.poly([(-.18, 0), (-.27, .25), (-.24, .62), (-.12, .84), (.10, .84), (.20, .6), (.22, .25), (.14, 0)], '#20242e', edge=INK, ew=.03)
        p.poly([(.0, .02), (-.06, .3), (.02, .68), (.14, .74), (.21, .55), (.22, .22), (.14, .02)], '#f4f6f4')
        p.disc(.0, .89, .125, '#20242e', edge=INK, ew=.02)
        p.poly([(.08, .93), (.25, .88), (.09, .85)], '#e0702c')
        p.poly([(-.12, .66), (-.30, .40 + .05 * math.sin(t * 6)), (-.20, .34), (-.06, .58)], '#2c3342', edge=INK, ew=.02)
        for q in (-.07, .09):
            p.line([(q, .0), (q + .09, .0)], '#e0902c', .05)


def seal(p, x, y, s=1., face=1, t=0.):
    """A Weddell seal, nine feet long, on the ice."""
    with p.at(x, y, 0, s, sx=s * face):
        b = .08 * math.sin(t * 2)
        p.poly([(-4.9, .5), (-5.3, 1.0), (-4.6, .75), (-3.4, 1.3), (-1.2, 2.3 + b), (1.0, 2.5 + b), (2.6, 2.15), (3.5, 2.3), (4.1, 1.85), (4.15, 1.3), (3.2, .9), (2.2, .2), (-1, 0), (-3.4, .1)], '#6f7680', edge=INK, ew=.10)
        p.poly([(-3.6, .3), (-1, .15), (2.0, .3), (2.9, .95), (1, .9), (-1.6, .8)], '#a9b0b6')
        for a, b_, c, e in rnd(3, 22):
            p.disc(-2.2 + 4.6 * a, 1.0 + 1.0 * b_, .06 + .1 * c, '#4c525c')
        p.poly([(1.5, .7), (.7, -.02), (1.7, .1), (2.3, .8)], '#575e69', edge=INK, ew=.07)
        p.disc(3.65, 1.85, .09, INK)
        p.disc(4.12, 1.62, .11, INK)


def banjo(p, x, y, s=1., turn=0.):
    with p.at(x, y, turn, s):
        p.box(-.10, .5, .10, 2.55, '#5a3a22', edge=INK, ew=.04)
        for k in range(6):
            p.line([(-.10, .9 + .25 * k), (.10, .9 + .25 * k)], '#d8c9a0', .025)
        p.poly([(-.13, 2.5), (.13, 2.5), (.17, 3.0), (-.17, 3.0)], '#3a2416', edge=INK, ew=.04)
        p.disc(0, 0, .62, '#a8763c', edge=INK, ew=.05)
        p.disc(0, 0, .50, '#f3ead2', edge='#6a4a24', ew=.04)
        p.box(-.16, -.20, .16, -.13, '#5a3a22')
        for q in (-.05, 0, .05):
            p.line([(q, -.45), (q, 2.6)], '#cfd4da', .014)


# --- ice --------------------------------------------------------------------------------
def chunk(p, x, y, w, h, turn=0., seed=1, tone=1., cold=0.):
    """One broken block of sea ice: white snow on top, blue inside."""
    r = rnd(seed, 1, 8)[0]
    q = [(-.5 + .10 * r[0], -.5), (.5 - .12 * r[1], -.46), (.5, .08 + .2 * r[2]), (.40, .5), (-.36 - .1 * r[3], .5), (-.5, .15 * r[4])]
    c = lambda a, b: tuple(mix(u, v, cold) * tone for u, v in zip(a, b))
    with p.at(x, y, turn):
        pts = [(a * w, b * h) for a, b in q]
        p.poly(pts, c((.62, .83, .92), (.34, .52, .70)), edge=c((.20, .38, .50), (.10, .18, .30)), ew=min(w, h) * .05)
        p.poly([pts[4], pts[3], (pts[3][0] * .9, pts[3][1] - h * .30), (pts[4][0] * .8, pts[4][1] - h * .24)], c((.96, .99, 1.), (.66, .78, .92)))
        p.poly([pts[1], pts[2], pts[3], (.18 * w, -.1 * h)], c((.42, .68, .82), (.22, .38, .56)), .55)
        p.line([(pts[5][0] * .7, 0), (.1 * w, .12 * h)], c((.82, .94, .98), (.45, .62, .80)), min(w, h) * .05, .8)


def ridge(p, x, y, w, h, seed=1, tone=1., cold=0., size=4., n=None):
    """A pile of broken ice, highest in the middle."""
    r = rnd(seed, 90, 5)
    n = n or int(5 + w * h / size / size * .9)
    for k in range(min(n, 90)):
        a, b, c, e, g = r[k]
        u = 1 - k / n                                          # back to front, top to bottom
        q = (a - .5) * w * (1.05 - .55 * u)
        s = size * (.55 + .8 * c)
        p_y = y + h * u * (1 - (2 * abs(q) / w) ** 1.5) * .9 + s * .1
        chunk(p, x + q, p_y, s * (1 + .5 * e), s * (.42 + .35 * g), (e - .5) * 70, seed * 50 + k, tone * (.90 + .16 * g), cold)


def floe(f, x0, x1, top=1.5, deep=6.5, seed=1, cold=0., tone=1., cut=(True, True), bumps=1.):
    """The sheet of ice in section, from x0 to x1. Snow on top, blue below, ragged ends where cut is set."""
    lo, hi = f.cx - W / 2 / f.z - 6, f.cx + W / 2 / f.z + 6
    a, b = max(x0, lo), min(x1, hi)
    if b <= a:
        return
    step = max(.8, 8 / f.z)
    c = lambda u, v: tuple(mix(i, j, cold) * tone for i, j in zip(u, v))
    wob = lambda x, k, s: math.sin(x * k + seed) * .6 + math.sin(x * k * 2.3 + seed * 2.1) * .3 + math.sin(x * k * 5.7 + seed * .7) * .16 * s
    xs = np.arange(a, b + step, step).clip(a, b)
    up = [(x, top + .42 * bumps * wob(x, .16, 1)) for x in xs]
    dn = [(x, -deep + 1.3 * bumps * wob(x + 40, .11, 1.3)) for x in xs]
    r = rnd(seed + 7, 8)
    left = [(a + 1.3 * (r[k][0] - .4) * (1 if cut[0] and a == x0 else 0), mix(dn[0][1], up[0][1], k / 6)) for k in range(1, 6)]
    right = [(b - 1.3 * (r[k][1] - .4) * (1 if cut[1] and b == x1 else 0), mix(up[-1][1], dn[-1][1], k / 6)) for k in range(1, 6)]
    with f.world() as p:
        body = dn[::-1] + left + up + right
        p.poly(body, p.shade(0, top, 0, -deep, [(0, c((.80, .93, .98), (.44, .58, .78))), (.35, c((.50, .78, .90), (.26, .42, .62))), (1, c((.16, .44, .60), (.08, .20, .36)))]))
        with p.clip(body):
            cell = 9. if f.z < 24 else 4.5
            for i in range(int(a / cell) - 1, int(b / cell) + 2):        # facets, so that it looks like broken glass
                for j in range(3):
                    u, v, w_, e, g, q = rnd((i * 71 + j * 313 + seed * 17) % 99991, 1, 6)[0]
                    x, y = (i + u) * cell, top - (top + deep) * (j + v) / 3
                    p.poly([(x - cell * .6 * w_, y + 1.2 * e), (x + cell * .5 * g, y + 1.6 * q), (x + cell * .25, y - 2.0 * u - .5)], c((1, 1, 1), (.7, .85, 1)) if e > .45 else c((.10, .36, .52), (.03, .10, .22)), .10 + .12 * w_)
                if f.z > 9:
                    u, v, w_, e, g, q = rnd((i * 53 + seed * 29) % 99991, 1, 6)[0]
                    x = (i + u) * cell
                    p.line([(x, top), (x + 1.2 * (v - .5) * 2, top - (top + deep) * .3), (x + 2.4 * (w_ - .5), top - (top + deep) * (.45 + .4 * e))], c((.92, .99, 1), (.55, .72, .92)), .10, .45)
        snow = up + [(x, y - .55 - .25 * wob(x + 9, .3, 1)) for x, y in up[::-1]]
        p.poly(snow, c((.97, .99, 1.), (.62, .74, .92)))
        p.line(body + body[:1], c((.12, .30, .42), (.04, .09, .18)), max(.10, 2.2 / f.z), .8)
        p.line(up, c((1, 1, 1), (.78, .88, 1.)), max(.12, 2.5 / f.z), .95)


def plain(f, cold=0., tone=1., seed=3, near=1.):
    """Far ice behind everything: low ridges along the horizon, in front of the sky."""
    c = lambda u, v: tuple(mix(i, j, cold) * tone for i, j in zip(u, v))
    lo, hi = f.cx - W / 2 / f.z - 20, f.cx + W / 2 / f.z + 20
    with f.world() as p:
        for layer, (h, k, a, b) in enumerate(((15, .9, (.74, .85, .92), (.24, .33, .52)), (9, 1.6, (.84, .92, .97), (.33, .44, .66)), (4.5, 3., (.93, .97, 1.), (.46, .58, .80)))):
            cell = 46 / k
            pts = [(lo, -.2)]
            for i in range(int(lo / cell) - 1, int(hi / cell) + 2):
                r = rnd((i * 37 + layer * 911 + seed) % 99991, 1, 6)[0]
                x = i * cell
                top = h * near * (.25 + .75 * r[0] ** 2)
                pts += [(x + cell * .12 * r[1], h * .16 * near), (x + cell * (.28 + .12 * r[2]), top), (x + cell * (.42 + .1 * r[3]), top * (.74 + .2 * r[4])), (x + cell * .78, h * .2 * near)]
            p.poly(pts + [(hi, -.2)], c(a, b))


def water(f, cold=0.):
    """Sky stops for the sea below y = 0, for f.sky."""
    c = lambda u, v: tuple(mix(i, j, cold) for i, j in zip(u, v))
    return [(-900, c((.004, .03, .06), (.002, .01, .03))), (-140, c((.01, .10, .16), (.006, .035, .08))), (-45, c((.02, .22, .31), (.014, .08, .16))), (-8, c((.05, .36, .46), (.03, .15, .26))), (-.01, c((.10, .46, .56), (.05, .20, .33)))]


# --- the ship --------------------------------------------------------------------------------
LEN, KEEL, DRAFT = 144., -11.5, 11.5
BOW, STERN, DECK = 73., -71., 6.5
MASTS = ((44., 86.), (7., 92.), (-47., 76.))                     # fore, main, mizzen: place and height of the top
ENGINE = (-52., -24.4)                                           # the open room, 27.6 feet long
BOILER, HOLD, BUNKS = (-24.4, -9.), (-9., 33.), (33., 57.)
FUNNEL = -17.
sheer = lambda x: 4.4 * max(0., (x - 5) / 68) ** 2 + 3.2 * max(0., (-x - 5) / 66) ** 2
deck = lambda x: DECK + sheer(x)
rail = lambda x: DECK + 3.6 + sheer(x) * 1.15


def hull():
    """Outline from the taffrail down the stern, along the keel, up the bow and back along the rail."""
    low = [(-73.5, rail(-71)), (-72.6, 9), (-69, 5.0), (-64, 1.8), (-61, .2), (-60.4, -4), (-60, -11), (-59.4, KEEL)]
    bow = [(38, KEEL), (47, -11), (54, -9.2), (60, -6), (65, -1), (69, 5), (72.3, 12), (73.6, rail(73) + .6)]
    return low + bow + [(x, rail(x)) for x in np.linspace(71, -71, 40)]


def inner(pad=1.5):
    """The space inside the planking: thin sides, a heavy keel, and a bow of solid timber."""
    return [(-68, deck(-68) - .2), (-64, 4.2), (-57.5, 1.6), (-56.5, -8), (36, -8), (47, -7.4), (54, -4.6), (59.5, -.5), (63, 4), (65, deck(65) - .2)] + [(x, deck(x) - .2) for x in np.linspace(62, -66, 30)]


def _spars(p, furled=True, top=True):
    for n, (x, h) in enumerate(MASTS):
        p.line([(x, deck(x) - 2), (x, h * .56)], INK, 1.75)
        p.line([(x, deck(x) - 2), (x, h * .56)], '#a9733c', 1.35)
        p.line([(x + .5, h * .48), (x + .5, h * .82)], INK, 1.15)
        p.line([(x + .5, h * .48), (x + .5, h * .82)], '#bd8548', .85)
        p.line([(x + .5, h * .80), (x + .3, h)], '#c98f52', .5)
        p.box(x - 1.5, h * .545, x + 1.9, h * .565, '#5b3c20', edge=INK, ew=.15)
        p.line([(x + .32, deck(x)), (x + .32, h * .56)], '#d89e5e', .28, .7)
    fx, fh = MASTS[0]
    for y, half in ((35, 21), (48.5, 18), (60, 14.5), (70.5, 11)):   # the square yards of the foremast, braced round
        p.line([(fx - half * .62, y - 1.3), (fx + half * .62, y + 1.3)], INK, 1.05)
        p.line([(fx - half * .62, y - 1.3), (fx + half * .62, y + 1.3)], '#8b5a2e', .7)
        if furled:
            p.line([(fx - half * .55, y - .5), (fx, y + .9), (fx + half * .55, y + 1.9)], '#cfc7b4', 1.0)
            for k in np.linspace(-.5, .5, 6):
                p.line([(fx + half * k, y + 2.3 * k - .2), (fx + half * k, y + 2.3 * k + 1.7)], '#8d8470', .16)
    for x, h, l in ((MASTS[1][0], 92, 30), (MASTS[2][0], 76, 21)):     # booms and gaffs
        for y0, y1, k in ((13.5, 15, 1.), (h * .50, h * .60, .68)):
            p.line([(x - .7, y0 + deck(x) - 6.5), (x - l * k, y1 + deck(x) - 6.5)], INK, .95)
            p.line([(x - .7, y0 + deck(x) - 6.5), (x - l * k, y1 + deck(x) - 6.5)], '#9a6632', .62)
        if furled:
            p.line([(x - 1.4, 15.2), (x - l * .5, 16.4), (x - l * .95, 16.5)], '#d5cdb9', 1.5)
    p.line([(66, 11.5), (98, 21.5)], INK, 1.5)                       # bowsprit
    p.line([(66, 11.5), (98, 21.5)], '#a9733c', 1.1)


def _ropes(p):
    c, w = '#2c2a2e', .13
    for (x, h) in MASTS:
        for s, k in ((-5.5, .55), (-3.6, .55), (3.8, .55), (5.6, .55), (-4.6, .82), (4.8, .82)):
            p.line([(x + s, rail(x + s)), (x, h * k)], c, w * 1.25)
        for k in range(1, 12):
            u = k / 12
            y = mix(rail(x), h * .55, u)
            p.line([(x - 5.5 * (1 - u), y), (x + 5.6 * (1 - u), y)], c, w * .7, .8)
    for a, b in (((98, 21.5), (44, 70)), ((90, 19), (44, 48)), ((82, 16.5), (44, 47)), ((98, 21.5), (44.3, 85)), ((44, 82), (7, 58)), ((7, 88), (-46, 52)), ((44, 48), (7, 24)), ((7, 51), (-40, 22)),
                 ((-47, 74), (-73, 14)), ((72, 8), (94, 20))):
        p.line([a, b], c, w)
    p.line([(44, 84), (-47, 75)], c, w * .8)                          # the aerial


def _deckhouse(p, cut=False):
    """Wardroom, galley and bridge above the main deck."""
    y = deck(-20)
    wood = '#9a6a3e'
    for x0, x1, h in ((-45, -24.5, 7.2), (-10.5, 1.5, 7.2)):
        p.box(x0, y - .2, x1, y + h, '#2a1c14' if cut else wood, edge=INK, ew=.22)
        if not cut:
            for q in np.arange(x0 + .9, x1, .9):
                p.line([(q, y), (q, y + h)], tint(wood, .72), .10)
            for q in np.arange(x0 + 3, x1 - 1.5, 4.6):
                p.disc(q, y + 4.7, 1.0, '#ffd98e', edge='#4b301a', ew=.28)
        p.box(x0 - .8, y + h, x1 + .8, y + h + .7, '#d9d2c2' if not cut else '#6b4a2e', edge=INK, ew=.16)
    p.box(-12.5, y + 7.9, -2, y + 8.3, '#7a5230', edge=INK, ew=.10)     # the bridge with its rail
    for q in np.arange(-12.2, -2, 2.5):
        p.line([(q, y + 8.2), (q, y + 11.2)], '#e4ded0', .22)
    p.line([(-12.3, y + 11.2), (-2.2, y + 11.2)], '#e4ded0', .26)
    q = FUNNEL
    p.box(q - 2.3, y, q + 2.3, y + 19, p.shade(q - 2.3, 0, q + 2.3, 0, [(0, '#1b1d22'), (.35, '#5a5f69'), (1, '#121317')]), edge=INK, ew=.25)
    p.box(q - 2.5, y + 15.5, q + 2.5, y + 17.2, '#c8b080', edge=INK, ew=.14)
    p.box(q - 2.6, y + 18.6, q + 2.6, y + 19.4, '#16171b')


def lifeboat(p, x, y, l=22.5, tone='#e9e2d0', strap=True, turn=0., face=1):
    """A whaler seen from the side: pointed at both ends."""
    k = l / 22.5
    with p.at(x, y, turn, k, sx=k * face):
        q = [(-11.4, 3.5), (-10.9, 1.9), (-9.0, .5), (-5, .05), (5, .05), (9.0, .5), (10.9, 1.9), (11.4, 3.5), (6, 2.75), (0, 2.5), (-6, 2.75)]
        p.poly(q, tone, edge=INK, ew=.20)
        for u in (.35, .68):
            p.line([(-10.9 + 1.4 * (1 - u), 1.0 + 1.6 * u), (-6, .55 + 1.5 * u), (0, .45 + 1.45 * u), (6, .55 + 1.5 * u), (10.9 - 1.4 * (1 - u), 1.0 + 1.6 * u)], tint(tone, .68), .11)
        p.line([(-11.4, 3.5), (-6, 2.75), (0, 2.5), (6, 2.75), (11.4, 3.5)], '#7a5230', .34)


def _davits(p):
    for x in (-34, -3.5):
        y = deck(x) + 8.6
        lifeboat(p, x, y, 19)
        for s in (-7, 7):
            p.line([(x + s, y - 2.5), (x + s, y + 5.6), (x + s * .8, y + 6.4)], '#e4ded0', .42)
            p.line([(x + s * .8, y + 6.2), (x + s * .8, y + 2.6)], '#c9b88a', .16)


def skin(sails=False, masts=True):
    """The ship from outside. Without masts she is the hulk of November 1915."""
    def paint(p):
        if masts:
            _ropes(p)
            if sails:
                _canvas(p)
            _spars(p, not sails)
        else:
            for x, _ in MASTS:
                p.poly([(x - .8, deck(x) - 2), (x + .8, deck(x) - 2), (x + .9, deck(x) + 8), (x + .2, deck(x) + 11.5), (x - .3, deck(x) + 9), (x - .7, deck(x) + 10.4)], '#a9733c', edge=INK, ew=.2)
        _deckhouse(p)
        if masts:
            _davits(p)
        _screw(p, masts)
        out = hull()
        p.poly(out, p.shade(0, 12, 0, -12, [(0, '#3a3d45'), (.38, '#1f2127'), (.50, '#17181c'), (.515, '#6b3a2a'), (1, '#3b1e17')]), edge=INK, ew=.35)
        with p.clip(out):
            for y in np.arange(-11, 14, 1.25):
                p.line([(x, y + sheer(x) * max(0, (y + 11) / 20)) for x in np.linspace(-75, 76, 40)], '#000000', .10, .45)
                p.line([(x, y + .16 + sheer(x) * max(0, (y + 11) / 20)) for x in np.linspace(-75, 76, 40)], '#ffffff', .07, .10)
            for a, b, c, e in rnd(5, 130):
                x, y = -72 + 146 * a, -11 + 24 * b
                p.line([(x, y), (x, y + 1.2)], '#000000', .10, .5)
            p.line([(x, rail(x) - 1.5) for x in np.linspace(-74, 76, 40)], '#c9a24a', .34)
            p.poly([(50, -12), (57, -12), (78, 14), (73, 14), (62, 0)], '#55585f', .55)      # iron on the stem
            for x in np.arange(-64, 62, 7.5):
                p.box(x, rail(x) - 3.2, x + 2.4, rail(x) - 2.5, '#0a0b0e')
        p.line([(x, rail(x)) for x in np.linspace(-73, 73, 40)], '#8b5a2e', .55)
        p.disc(62, 9.6, .8, '#0c0d10', edge='#777d88', ew=.2)
        p.line([(62.6, 9.2), (63.4, 4.6)], '#4c5059', .5)
        p.line([(61.4, 5.4), (63.3, 4.0), (65.4, 5.8)], '#4c5059', .6)
    return Art(-78, -15, 102, 96, 16, paint, grain=.05)


def _canvas(p):
    """All sails set, filled by a wind from behind."""
    c, s = '#efe6d0', '#b9ab88'
    fx = MASTS[0][0]
    for (y0, w0), (y1, w1) in zip(((15, 20), (36, 20), (49.5, 17), (61, 13.5)), ((34, 20), (47.5, 17), (59, 13.5), (69.5, 10.5))):
        a = [(fx - w0 * .62, y0 - 1), (fx - w1 * .62, y1 - 1.3), (fx + w1 * .62, y1 + 1.3), (fx + w0 * .62 + 4.5, mix(y0, y1, .45)), (fx + w0 * .62 + 1.5, y0 + 1)]
        p.poly(a, p.shade(fx - 14, 0, fx + 16, 0, [(0, s), (.45, c), (1, '#fffaf0')]), edge='#7d7258', ew=.22)
        for k in (.3, .5, .7):
            p.line([(mix(a[0][0], a[4][0], k), y0), (mix(a[1][0], a[2][0], k) + 1.6, mix(y0, y1, .5)), (mix(a[1][0], a[2][0], k), y1)], '#9f9271', .10, .7)
    for x, h, l in ((MASTS[1][0], 92, 30), (MASTS[2][0], 76, 21)):
        b = deck(x) + 7.5
        a = [(x - 1, b), (x - 1, h * .5), (x - l * .66, h * .6), (x - l * .98, b + 1.6)]
        p.poly(a, p.shade(x - l, 0, x, 0, [(0, '#fff8ea'), (1, s)]), edge='#7d7258', ew=.22)
        p.poly([(x - .6, h * .55), (x - .2, h * .92), (x - l * .62, h * .62)], c, edge='#7d7258', ew=.2)
        for k in (.25, .5, .75):
            p.line([(mix(a[0][0], a[3][0], k), b + 1), (mix(a[1][0], a[2][0], k), h * mix(.5, .6, k))], '#9f9271', .10, .7)
    for a, b, d in (((97, 21), (46, 66), (52, 26)), ((88, 18.5), (46, 47), (50, 20))):
        p.poly([a, b, d], p.shade(50, 0, 95, 0, [(0, s), (1, '#fff8ea')]), edge='#7d7258', ew=.2)


def _screw(p, rudder=True):
    """Rudder, sternpost and propeller."""
    if rudder:
        p.poly([(-66.4, 2.4), (-62.4, 2.4), (-61.8, -10.8), (-66.8, -10.4)], '#4a2c20', edge=INK, ew=.25)
        for y in (-8, -4, 0):
            p.box(-66.5, y, -61.5, y + .5, '#777d88')
    p.disc(-60.9, -6.2, .9, '#c9a24a', edge=INK, ew=.15)
    for s in (-1, 1):
        p.disc(-60.9, -6.2 + s * 2.1, 1.25, '#d8ae52', edge=INK, ew=.15, squash=1.35)


def crate(p, x, y, w, h, seed=1):
    r = rnd(seed, 1)[0]
    c = ('#a87a48', '#8c6238', '#bd9460', '#7d8488')[int(r[0] * 4)]
    p.box(x, y, x + w, y + h, c, edge=INK, ew=.10)
    p.line([(x + .15, y + .15), (x + w - .15, y + h - .15)], tint(c, .68), .16)
    p.box(x, y + h - .28, x + w, y + h, tint(c, .76))
    p.box(x, y, x + w, y + .28, tint(c, .76))


def bunk(p, x, y, l=6.2, man=None, tone='#9a6a3c', seed=1):
    p.box(x, y, x + l, y + .28, tone, edge=INK, ew=.06)
    p.box(x + .1, y + .28, x + l - .1, y + .7, '#c9c0aa', edge=INK, ew=.05, r=.15)
    p.box(x + .2, y + .7, x + 1.3, y + 1.05, '#efe9da', edge=INK, ew=.05, r=.15)
    if man is not None:
        p.box(x + 1.1, y + .6, x + l - .3, y + 1.35, ('#5b7090', '#8c6f4e', '#6d7a58')[man % 3], edge=INK, ew=.06, r=.35)
        p.disc(x + .85, y + 1.15, .40, SKIN[man % 4], edge=INK, ew=.05)


def engine(p, x0, x1, y0, t=0., s=1.):
    """A small triple expansion engine, its shaft running left to the screw."""
    m = (x0 + x1) / 2 + 2
    p.box(-58, y0 + 1.6, m + 6, y0 + 2.2, '#b9bec6', edge=INK, ew=.10)
    for q in np.arange(-54, m - 6, 5.5):
        p.box(q, y0, q + 1.1, y0 + 2.9, '#5d636d', edge=INK, ew=.09)
    p.box(m - 7, y0, m + 7, y0 + 1.0, '#3f444d', edge=INK, ew=.10)
    for k, (d, w) in enumerate(((-4.6, 2.3), (-.4, 3.1), (4.3, 4.0))):
        q = m + d
        a = t * 7 + k * 2.1
        for side in (-1, 1):
            p.poly([(q + side * w * .55, y0 + 1), (q + side * (w * .55 + .5), y0 + 1), (q + side * (w * .32 + .3), y0 + 7.2), (q + side * w * .32, y0 + 7.2)], '#767c87', edge=INK, ew=.08)
        cx, cy = q + .7 * math.sin(a), y0 + 1.9 + .7 * math.cos(a)
        p.line([(q, y0 + 6.4 + .7 * math.cos(a)), (cx, cy)], '#dfe3e8', .38)
        p.disc(cx, cy, .48, '#c9a24a', edge=INK, ew=.07)
        p.box(q - w / 2, y0 + 7.2, q + w / 2, y0 + 10.8, p.shade(q - w / 2, 0, q + w / 2, 0, [(0, '#3d4f3f'), (.35, '#7f9a80'), (1, '#2b382d')]), edge=INK, ew=.12)
        p.box(q - w / 2 - .25, y0 + 10.7, q + w / 2 + .25, y0 + 11.3, '#c9a24a', edge=INK, ew=.08)


def boiler(p, x0, x1, y0, glow=1.):
    m, r = (x0 + x1) / 2 - 1.2, 4.9
    p.disc(m, y0 + r + .6, r, p.shade(0, y0 + 2 * r, 0, y0, [(0, '#8b8f97'), (.5, '#555a63'), (1, '#26282d')]), edge=INK, ew=.25)
    for k in range(18):
        a = k / 18 * 2 * math.pi
        p.disc(m + (r - .5) * math.cos(a), y0 + r + .6 + (r - .5) * math.sin(a), .17, '#b9bec6')
    for s in (-1.9, 1.9):
        p.disc(m + s, y0 + 3.5, 1.25, '#15100c', edge='#9aa0aa', ew=.28)
        if glow:
            p.disc(m + s, y0 + 3.4, .95, (1, .50, .10), glow)
            p.lamp(m + s, y0 + 3.4, 5, (1, .5, .12), .5 * glow)
    for a, b, c, e in rnd(8, 46):                                 # coal
        p.disc(x1 - 3.6 * a ** .7 - .1, y0 + 4.6 * b * (1 - a * .7), .3 + .35 * c, '#1b1c20', edge='#3a3c42', ew=.07)


def rooms(p, warm=1., men=True):
    """Everything inside the planking."""
    dark = '#2b1d14'
    pts = inner()
    with p.clip(pts):
        p.box(-80, -14, 80, 20, dark)
        plank = lambda x0, y0, x1, y1, tone: [p.box(x0, y0 + k * .9, x1, min(y1, y0 + k * .9 + .82), tint(tone, .90 + .16 * rnd(int(x0 * 3 + k * 7) % 997 + 1, 1)[0][0])) for k in range(int((y1 - y0) / .9) + 1)]
        plank(*(-70, 1.6, ENGINE[0], 9), '#8a6642')                 # captain's cabin aft
        plank(ENGINE[0], -8, ENGINE[1], 9, '#5f4a38')
        plank(BOILER[0], -8, BOILER[1], 9, '#4a3a30')
        plank(HOLD[0], -8, HOLD[1], -1.5, '#6d4f34')
        plank(HOLD[0], -1.2, HOLD[1], 9, '#9c7346')
        plank(BUNKS[0], -8, 57, .4, '#6d4f34')
        plank(BUNKS[0], .7, 66, 12, '#a07a4c')
        # aft: a cabin
        bunk(p, -66, 3.0, 5.8, 1)
        p.box(-59, 1.6, -56.6, 4.4, '#7a5230', edge=INK, ew=.08)
        p.lamp(-60, 7.4, 6.5, (1, .80, .46), .65 * warm)
        # the engine room is open from the floor to the deck
        engine(p, *ENGINE, -8)
        p.lamp(-38, 4, 16, (1, .74, .40), .42 * warm)
        boiler(p, *BOILER, -8)
        p.box(FUNNEL - 1.8, 3.2, FUNNEL + 1.8, 12, '#3b3e46', edge=INK, ew=.15)
        # the hold: coal and crates below, a table and bunks above
        r, x = rnd(21, 200), HOLD[0] + .6
        n = 0
        for y in (-8, -4.9):
            x = HOLD[0] + .6
            while x < HOLD[1] - 2:
                w, h = 2.2 + 2.6 * r[n][0], 2.3 + .75 * r[n][1]
                crate(p, x, y, min(w, HOLD[1] - .5 - x), h, n + 3)
                x += w + .15
                n += 1
        p.box(HOLD[0], -1.55, HOLD[1], -1.0, '#7a5230', edge=INK, ew=.08)
        for k in (-7.6, 26.2):
            for y in (-.6, 2.4):
                bunk(p, k, y, 6.2, int(k + y * 3) % 3 if men else None)
            p.line([(k, -1), (k, 6)], '#5b3c20', .25)
            p.line([(k + 6.2, -1), (k + 6.2, 6)], '#5b3c20', .25)
        p.box(3, 1.5, 21, 1.85, '#b27f48', edge=INK, ew=.08)
        for k in (4, 12, 20):
            p.line([(k, 1.5), (k, -1)], '#7a5230', .28)
        for k in (5.5, 9.5, 14, 18):
            p.disc(k, 2.05, .42, '#efe9da', edge=INK, ew=.05, squash=.5)
        for k in (0, 12, 24):
            p.lamp(k, 5.6, 9, (1, .80, .46), .66 * warm)
            p.disc(k, 5.5, .32, '#fff0c4')
        # sailors' bunks behind the bow
        for k, y in ((34.5, 1.6), (34.5, 4.8), (42.6, 1.6), (42.6, 4.8), (50.8, 1.9), (51.5, 5.2)):
            bunk(p, k, y, 6.6, int(k * 2 + y) % 3 if men else None)
        for k in (41.8, 50):
            p.line([(k, .6), (k, 8)], '#5b3c20', .28)
        p.lamp(45, 8, 12, (1, .80, .46), .62 * warm)
        n, x = 60, BUNKS[0] + .6
        while x < 52:
            w, h = 2.0 + 2.2 * r[n][0], 2.2 + 2.6 * r[n][1]
            crate(p, x, -7.9 + max(0, (x - 44) * .28), w, min(h, 5.6 - max(0, (x - 46) * .4)), n)
            x += w + .2
            n += 1
        p.box(BUNKS[0], .1, 66, .62, '#7a5230', edge=INK, ew=.08)
        for x in (ENGINE[0], ENGINE[1], BOILER[1], HOLD[1]):          # bulkheads
            p.box(x - .35, -9, x + .35, 9, '#7a5230', edge=INK, ew=.10)


def beams(p):
    """Ends of the deck beams, seen in section. In the engine room there is almost nothing."""
    for x in np.arange(-66, 64, 4.1):
        p.box(x, deck(x) - 1.25, x + 1.0, deck(x) - .25, '#c98f4c', edge=INK, ew=.09)
        if not ENGINE[0] < x + .5 < BOILER[1] and x < 56 and x > -54:
            y = -1.05 if x < HOLD[1] else .58
            p.box(x, y - 1.15, x + 1.0, y - .15, '#c98f4c', edge=INK, ew=.09)


def inside(men=True, rudder=True):
    """The ship cut open along her middle."""
    def paint(p):
        _ropes(p)
        _spars(p)
        _deckhouse(p, True)
        y = deck(-20)
        for x0, x1, tone in ((-45, -24.5, '#a87f52'), (-10.5, 1.5, '#8f7a5e')):
            p.box(x0 + .4, y + .3, x1 - .4, y + 7.0, tone)
            for q in np.arange(y + 1.1, y + 7, .9):
                p.line([(x0 + .4, q), (x1 - .4, q)], tint(tone, .76), .08)
        p.box(-42, y + 2.5, -33, y + 2.85, '#7a4e2a', edge=INK, ew=.08)    # wardroom table
        p.line([(-41, y + .3), (-41, y + 2.5)], '#5b3c20', .25)
        p.line([(-34, y + .3), (-34, y + 2.5)], '#5b3c20', .25)
        bunk(p, -31.6, y + 1.2, 6.2, 0 if men else None)
        p.lamp(-36, y + 6, 7.5, (1, .80, .46), .7)
        p.box(-9.6, y + .3, -5.6, y + 3.4, '#33363d', edge=INK, ew=.10)     # galley stove
        p.box(-8.9, y + 1.0, -7.2, y + 2.2, (1, .55, .14))
        p.box(-8.0, y + 3.4, -7.4, y + 9.4, '#23252b')
        p.disc(-6.4, y + 3.9, .6, '#8d97a3', edge=INK, ew=.07)
        p.lamp(-7, y + 2, 7, (1, .6, .25), .6)
        if men:
            sailor(p, -2.6, y + .3, 5.5, 'cook', face=-1, arm=(60, 20), arm2=(20, 30), hat='none')
        _davits(p)
        _screw(p, rudder)
        out = hull()
        p.poly(out, '#5b3b22', edge=INK, ew=.35)
        with p.clip(out):
            for y in np.arange(-11.3, 13, 1.0):                         # the heavy timbers themselves
                p.line([(-76, y), (78, y)], '#3f2715', .12, .8)
            p.poly([(56, -14), (80, 20), (60, 20), (62.5, 4), (53, -6), (44, -9)], '#8a5f34')
            for k in range(12):                                         # solid oak at the bow
                p.line([(50 + k * 2.2, -12), (60 + k * 1.9, 18)], '#5f3e20', .16)
            p.box(-80, -12, 80, -8, '#6b4526')
            for k in range(3):
                p.line([(-80, -11.3 + k * 1.1), (80, -11.3 + k * 1.1)], '#3f2715', .14)
        rooms(p, 1., men)
        beams(p)
        p.line(inner() + inner()[:1], INK, .28)
        p.line([(x, rail(x)) for x in np.linspace(-73, 73, 40)], '#8b5a2e', .55)
        p.poly(out, None, edge='#15171c', ew=.55)
    return Art(-78, -15, 102, 96, 22, paint, grain=.03)


@functools.lru_cache(None)
def ship(kind='skin'):
    return dict(skin=lambda: skin(False), sail=lambda: skin(True), inside=inside, empty=lambda: inside(False), torn=lambda: inside(True, False), hulk=lambda: skin(False, False))[kind]()


def place(f, kind='skin', x=0., y=0., turn=0., **k):
    f.art(ship(kind), x, y, turn, pivot=(0, 0), **k)


def at(px, py, x=0., y=0., turn=0.):
    """A point of the ship in the scene, for the same pose."""
    r = math.radians(turn)
    return x + px * math.cos(r) - py * math.sin(r), y + px * math.sin(r) + py * math.cos(r)


# --- the hull from the front, cut across --------------------------------------------------------
def smooth(pts, n=2):
    """Cut the corners of an open line."""
    for _ in range(n):
        q = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            q += [(mix(a[0], b[0], .25), mix(a[1], b[1], .25)), (mix(a[0], b[0], .75), mix(a[1], b[1], .75))]
        pts = q + [pts[-1]]
    return pts


def shape(kind, squeeze=0.):
    """Half outline (x to the right) from the keel to the rail. squeeze pushes the side in at the waterline."""
    if kind == 'fram':                                                  # round as a bowl, 36 feet wide
        return [(0, -12.2)] + [(18 * math.sin(a) ** .82, -12.2 + 13.6 * (1 - math.cos(a))) for a in np.linspace(.12, 1.5, 16)] + [(17.7, 6), (16.9, 10.5)]
    q = [(0, -10.4), (2.4, -10.2), (6.2, -9.0), (9.6, -6.6), (11.6, -3.4), (12.4, 0), (12.6, 3.5), (12.3, 7), (11.9, 10.4)]
    return [(x - squeeze * 3.4 * math.exp(-((y - .5) / 4.6) ** 2), y) for x, y in smooth(q)]


def section(p, kind='full', squeeze=0., lit=1., broken=0., t=0., people=True):
    """A slice through the ship. kind: 'full' with both rows of beams, 'engine' with the open engine room, 'fram'."""
    half = shape('fram' if kind == 'fram' else 'end', squeeze)
    out = [(-x, y) for x, y in half[::-1]] + half[1:]
    thick = 2.4 if kind == 'fram' else 1.9
    inn = []
    for n, (x, y) in enumerate(out):                                          # the same line, moved inwards
        a, b = out[max(0, n - 1)], out[min(len(out) - 1, n + 1)]
        d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        w = thick * (1 + .35 * max(0, -y / 11))
        inn.append((x - (b[1] - a[1]) / d * w, y + (b[0] - a[0]) / d * w))
    top = 7.0
    wood, dark = '#8a5f34', '#4a2f1a'
    if kind != 'fram':
        p.box(-1.0, -11.6, 1.0, -9.8, '#6b4526', edge=INK, ew=.14)           # the keel sticks out below
        p.box(-1.3, -9.9, 1.3, -6.6, '#7a5230', edge=INK, ew=.12)
    else:
        p.box(-1.1, -12.5, 1.1, -8.2, '#7a5230', edge=INK, ew=.12)
    p.poly(out, wood, edge=INK, ew=.30)
    with p.clip(out):
        for n in range(1, 4):                                               # layers of planking
            u = n / 4
            p.line([(mix(a[0], b[0], u), mix(a[1], b[1], u)) for a, b in zip(out, inn)], dark, .10, .9)
        for q in range(len(out) - 1):
            a, b = out[q], inn[q]
            p.line([a, b], dark, .10, .7)
    p.poly(inn, '#33241a', edge=INK, ew=.18)
    with p.clip(inn):
        p.box(-20, -13, 20, 12, p.shade(0, top, 0, -10, [(0, '#8c6740' if lit > .5 else '#3a3444'), (1, '#3c2818' if lit > .5 else '#14121c')]))
        for x in np.arange(-18, 18.1, 1.5):
            p.line([(x, -12), (x, 9)], dark, .08, .5)
        if kind == 'engine':
            p.box(-5.2, -8.4, 5.2, -7.4, '#3f444d', edge=INK, ew=.10)
            for s in (-1, 1):
                p.poly([(s * 3.6, -7.4), (s * 4.5, -7.4), (s * 2.3, 1.2), (s * 1.5, 1.2)], '#767c87', edge=INK, ew=.10)
            a = t * 6
            p.line([(0, 1.0 + .8 * math.cos(a)), (1.1 * math.sin(a), -4.8 + 1.1 * math.cos(a))], '#dfe3e8', .5)
            p.disc(0, -4.8, 1.7, None, edge='#b9bec6', ew=.35)
            p.box(-2.7, 1.2, 2.7, 5.2, p.shade(-2.7, 0, 2.7, 0, [(0, '#3d4f3f'), (.35, '#7f9a80'), (1, '#2b382d')]), edge=INK, ew=.14)
            p.box(-3.0, 5.0, 3.0, 5.6, '#c9a24a', edge=INK, ew=.10)
        else:
            for n, (x, y, w, h) in enumerate(((-7.4, -7.3, 3.4, 2.6), (-3.8, -7.9, 3.1, 3.1), (-.5, -7.9, 3.8, 2.4), (3.5, -7.6, 3.3, 2.9), (-5.6, -4.7, 3.2, 2.3), (-1.8, -4.8, 3.4, 2.4), (2.0, -4.7, 3.6, 2.1))):
                crate(p, x, y, w, h, n + 11)
        if lit:
            p.lamp(0, 4.8 if kind != 'engine' else 6, 11, (1, .78, .44), .62 * lit)
    # deck beams: the only things that hold the two sides apart
    wide = lambda y: np.interp(y, [q[1] for q in half], [q[0] for q in half]) - thick * .5
    rows = [top] if kind == 'engine' else [top, -1.4]
    for y in rows:
        w = wide(y)
        bend = -1.9 * squeeze * (1 if kind != 'fram' else 0)
        q = [(x, y + bend * (1 - (x / w) ** 2)) for x in np.linspace(-w, w, 15)]
        if kind == 'engine':                                                # cut short on both sides of the engine hatch
            for s in (-1, 1):
                a = [(s * mix(w, 4.6, u), y - .5 * squeeze * u * 3) for u in np.linspace(0, 1, 6)]
                p.line(a, INK, 1.55, 1, False)
                p.line(a, '#c98f4c', 1.2, 1, False)
                p.line([(s * 4.6, y - .7 - 1.5 * squeeze), (s * 4.6, y + .8 - 1.5 * squeeze)], '#f0c37a', .22)
            continue
        if broken > 0:
            for s in (-1, 1):
                a = [(s * mix(w, .5, u), y - 2.6 * broken * u) for u in np.linspace(0, 1, 6)]
                p.line(a, INK, 1.55, 1, False)
                p.line(a, '#c98f4c', 1.2, 1, False)
            continue
        p.line(q, INK, 1.55, 1, False)
        p.line(q, '#c98f4c', 1.2, 1, False)
        p.line([(x, y_ + .36) for x, y_ in q], '#e6b673', .16, .8, False)
    if kind == 'fram':                                                       # posts and braces
        for s in (-1, 1):
            p.line([(s * 1.2, -8), (s * 14.0, -2.2)], INK, 1.15)
            p.line([(s * 1.2, -8), (s * 14.0, -2.2)], '#b27f48', .85)
            p.line([(s * 6.5, -1.4), (s * 6.5, top)], INK, .95)
            p.line([(s * 6.5, -1.4), (s * 6.5, top)], '#b27f48', .7)
        p.line([(0, -8), (0, top)], INK, 1.05)
        p.line([(0, -8), (0, top)], '#b27f48', .8)
    w = half[-1][0]
    p.line([(-w, top + .75), (w, top + .75)], INK, .75)
    p.line([(-w, top + .75), (w, top + .75)], '#b98a54', .5)
    for s in (-1, 1):
        p.line([(s * (w - .2), 10.5), (s * (w + .5), 10.5)], '#8b5a2e', .7)
    if kind == 'engine':
        p.poly([(-4.6, top + .8), (4.6, top + .8), (3.8, top + 3.2), (-3.8, top + 3.2)], '#3c4654', edge=INK, ew=.16)
        for s in (-2.2, 0, 2.2):
            p.line([(s, top + 1), (s * .9, top + 3.1)], '#9fc4dc', .18)


# --- the lifeboat James Caird ----------------------------------------------------------------------
def _watch(p, men):
    """The men on deck: one steers."""
    for n in range(men):
        x = (-8.9, -6.4, -4.3)[n]
        if n == 0:
            p.line([(-11.0, 3.9), (-8.0, 4.2)], '#8a5f34', .20)
        sailor(p, x, 2.0, 5.2, ('boss', 'wool', 'smock')[n], sit=True, leg=(80, -70), leg2=(70, -66), arm=((40, 30), (30, 40), (34, 40))[n], arm2=(16, 46), lean=7, skin=n, hair=n, nod=6)


def caird(p, t=0., cut=0., canvas=1., men=3, sail=1., ice=0., below=True, raised=1., ballast=1.):
    """22.5 feet long, centred on x = 0, y = 0 is the water outside. cut 1 opens her side. All parts may be added one by one."""
    top = lambda x: 2.1 + .9 * raised + .95 * abs(x / 11.2) ** 2.2
    low = lambda x: -1.55 + 3.4 * max(0, abs(x / 11.2) - .55) ** 1.6 * 2.6
    xs = np.linspace(-11.1, 11.1, 31)
    out = [(-11.5, top(-11.5) + .1)] + [(x, low(x)) for x in xs] + [(11.5, top(11.5) + .1)] + [(x, top(x)) for x in xs[::-1]]
    for x, h, lean in ((3.2, 12.5, 0), (-7.4, 9.0, -1)):                    # two short masts
        if sail >= 0:
            p.line([(x, 0), (x + lean * .3, h)], INK, .42)
            p.line([(x, 0), (x + lean * .3, h)], '#b98a54', .28)
    if sail > 0:
        b = .5 * math.sin(t * 1.9)
        a = [(3.0, 4.6), (3.0, 11.6), (-3.1, 13.0), (-4.0 + b * .3, 9 + b * .2), (-3.6, 4.9)]
        p.poly(a, p.shade(-4, 0, 3, 0, [(0, '#f3ead4'), (1, '#b3a582')]), edge='#5d5340', ew=.14)
        p.poly([(-7.6, 4.8), (-7.6, 8.6), (-11.2, 9.2), (-11.4, 5.2)], '#cdbf9c', edge='#5d5340', ew=.12)
        p.poly([(3.6, 11.4), (11.2, 3.7), (4.4, 4.6)], '#e6dbc0', edge='#5d5340', ew=.12)
        p.line([(3.2, 12.4), (11.4, 3.5)], '#3a352c', .07)
        p.line([(3.2, 12.4), (-7.6, 8.8)], '#3a352c', .07)
    if cut < .5:
        _watch(p, men)
    hullc = '#ded4bc'
    p.poly(out, hullc if cut < .5 else '#8a6136', edge=INK, ew=.20)
    with p.clip(out):
        for u in (.28, .55, .80):
            p.line([(x, mix(low(x), top(x), u)) for x in xs], tint(hullc, .66), .10)
        if raised > 0:
            p.poly([(x, top(x)) for x in xs] + [(x, top(x) - .9 * raised) for x in xs[::-1]], '#c9a06a', .95)
            p.line([(x, top(x) - .9 * raised) for x in xs], INK, .07)
            p.line([(x, top(x) - .45 * raised) for x in xs], '#8d6a3f', .07)
    if cut >= .5:
        pts = [(x * .95, low(x) + .34) for x in xs[1:-1]] + [(x * .95, top(x) - .12) for x in xs[1:-1][::-1]]
        p.poly(pts, '#2a1f18', edge=INK, ew=.12)
        with p.clip(pts):
            p.box(-12, -3, 12, 5, p.shade(0, 3, 0, -1.5, [(0, '#57422e'), (1, '#1d140e')]))
            for x in np.arange(-10.5, 11, 1.4):
                p.line([(x, -2), (x, 4)], '#3a2a1c', .14)
            if ballast > 0:
                for n, (a, b, c, e) in enumerate(rnd(17, 42)):
                    x = -7.4 + 14.8 * a
                    y = low(x) + .55 + .75 * b - 4 * (1 - ballast)
                    if n % 3 == 0:
                        p.poly([(x - 1.0, y - .32), (x - .85, y + .30), (x + .85, y + .34), (x + 1.0, y - .30)], '#b39b70', edge=INK, ew=.07)
                    else:
                        p.disc(x, y, .34 + .24 * c, ('#6b7078', '#8a8f96', '#565b64')[n % 3], edge=INK, ew=.07, squash=.8)
            if below:
                for n, (x, fc) in enumerate(((8.1, 1), (2.9, 1), (-2.3, 1))):
                    lying(p, x, -.10 + (.35 if n == 0 else 0), 5.0, face=fc, bag=('#8a6f4e', '#7b6446', '#9a7d58')[n], skin=n, hair=n, breath=.05 * math.sin(t * 1.5 + n))
                p.lamp(0, 1.6, 7, (1, .74, .40), .34)
    if canvas > 0:
        a, b = mix(11.2, -5.0, canvas), 11.2
        q = [x for x in xs if a <= x <= b]
        if len(q) > 1:
            lid = [(x, top(x) + .05) for x in q] + [(x, top(x) + .48 + .10 * math.sin(x * 2.1) + .2 * (1 - (x / 11.2) ** 2)) for x in q[::-1]]
            p.poly(lid, '#cbb98e', edge=INK, ew=.13)
            for x in q[::3]:
                p.line([(x, top(x) + .05), (x, top(x) + .6)], '#8f7d56', .08)
            if ice > 0:
                p.poly([(x, top(x) + .25) for x in q] + [(x, top(x) + .35 + ice * (1.05 + .35 * math.sin(x * 1.7) + .2 * math.sin(x * 4.1))) for x in q[::-1]], '#dff1fa', .95, edge='#7fa9c2', ew=.10)
    if ice > 0:
        for n, (a, b, c, e) in enumerate(rnd(9, 34)):
            x = -11 + 22 * a
            l = ice * (.5 + 1.5 * b)
            p.poly([(x - .17, top(x) + .1), (x + .17, top(x) + .1), (x + .02, top(x) - l)], '#e9f7fd', .95)
        p.line([(3.2, 3.6), (3.2, 12.2)], '#e9f7fd', .30 * ice, .8)
    if cut >= .5:
        _watch(p, men)
    p.line([(x, top(x)) for x in xs], '#7a5230', .24)


# --- the island hut ---------------------------------------------------------------------------------
def stones(p, x0, x1, y0, y1, seed=4, size=1.0):
    r, n, y = rnd(seed, 400), 0, y0
    while y < y1 - .05:
        x = x0 - size * r[n % 400][0] * .6
        h = min(size * (.62 + .3 * r[n % 400][1]), y1 - y)
        while x < x1:
            w = size * (.9 + .9 * r[n % 400][2])
            c = ('#7b828c', '#646b76', '#8f959d', '#565d68')[int(r[n % 400][3] * 4)]
            a, b = max(x, x0), min(x + w, x1)
            if b - a > .15:
                p.box(a + .03, y + .02, b - .03, y + h - .02, c, edge=INK, ew=.07, r=.22)
                p.line([(a + .2, y + h - .16), (b - .25, y + h - .16)], tint(c, 1.35), .09, .7)
            x += w
            n += 1
        y += h


def upturned(p, x, y, l=22.5, cut=False, tone='#ded4bc'):
    """A lifeboat lying keel up; y is the height of its rim."""
    k = l / 22.5
    with p.at(x, y, 0, k):
        xs = np.linspace(-11.2, 11.2, 31)
        rim = lambda q: -.55 * abs(q / 11.2) ** 2.2
        top = lambda q: 3.3 - 3.6 * max(0, abs(q / 11.2) - .5) ** 1.7 * 2.9
        out = [(q, rim(q)) for q in xs] + [(q, top(q)) for q in xs[::-1]]
        p.poly(out, tone if not cut else '#8a6136', edge=INK, ew=.20)
        if not cut:
            with p.clip(out):
                for u in (.3, .6, .85):
                    p.line([(q, mix(rim(q), top(q), u)) for q in xs], tint(tone, .66), .10)
            p.line([(-9.6, top(-9.6) + .1), (-5, top(-5) + .15), (5, top(5) + .15), (9.6, top(9.6) + .1)], '#7a5230', .34)
        else:
            a = [(q * .96, rim(q) + .1) for q in xs] + [(q * .95, top(q) - .38) for q in xs[::-1]]
            p.poly(a, '#33261c', edge=INK, ew=.10)
            with p.clip(a):
                for q in np.arange(-10.5, 11, 1.5):
                    p.line([(q, -1), (q, 4)], '#57402a', .16)


# --- rock, waves and smaller boats ---------------------------------------------------------------------
def massif(p, x0, x1, base, h, seed=1, rock=('#6f7884', '#434b57'), snow='#eef5fb', shade_=.0, cap=.42, jag=1., n=72):
    """A jagged mountain front with snow on its shoulders, lit from the left."""
    r = rnd(seed, 200)
    xs = np.linspace(x0, x1, n)
    u = (xs - x0) / (x1 - x0)
    env = np.minimum(1, np.minimum(u, 1 - u) * 5) ** .8
    y = np.zeros(n)
    for k, a in ((3, .52), (7, .27), (15, .15 * jag), (31, .07 * jag)):
        q = np.interp(u * k, np.arange(k + 2), r[k:k + k + 2, k % 4])
        y += a * (1 - abs(2 * q - 1) * .9)
    y = base + h * env * (.22 + .86 * (y - y.min()) / (y.max() - y.min() + 1e-9))
    top = list(zip(xs, y))
    body = [(x0, base - h)] + [(x0, base)] + top + [(x1, base), (x1, base - h)]
    dim = lambda c: tint(c, 1 - shade_)
    p.poly(body, p.shade(0, base + h, 0, base, [(0, dim(rock[0])), (1, dim(rock[1]))]), edge=dim('#20262e'), ew=h * .006)
    with p.clip(body):
        for k in range(1, n - 1):                              # spurs: a dark side for every step down
            if y[k] >= y[k - 1] and y[k] > y[k + 1]:
                m = k + 1
                while m < n - 1 and y[m + 1] < y[m]:
                    m += 1
                w = (xs[m] - xs[k])
                p.poly([(xs[k], y[k]), (xs[m], y[m]), (xs[m] + w * .5, base - h), (xs[k] + w * (.2 - .5 * r[k][0]), base - h), (xs[k] + w * .12, base + (y[k] - base) * .5)], dim(tint(rock[1], .70)), .60)
        for k in range(n * 2):
            a, b, c, e = r[k % 200]
            x = mix(x0, x1, (a + k * .137) % 1)
            t = np.interp(x, xs, y)
            q = mix(base, t, .06 + .8 * b)
            p.line([(x, q), (x + h * .03 * (c - .3), q - h * .07 * (.5 + e))], dim(tint(rock[0], 1.18) if e > .5 else tint(rock[1], .8)), h * .006, .7)
        low = [(x, t - cap * (t - base) * (.30 + .9 * r[(k * 7) % 200][1]) * (1 if t > base + h * .3 else .25)) for k, (x, t) in enumerate(top)]
        p.poly(top + low[::-1], dim(snow))
        for k in range(1, n - 1):                              # blue shade on the snow
            if y[k] > y[k + 1]:
                p.poly([top[k], top[k + 1], low[k + 1], ((low[k][0] + low[k + 1][0]) / 2, mix(low[k][1], top[k][1], .3))], dim('#a9c3da'), .85)
    return lambda x: float(np.interp(x, xs, y))


def swell(x, t, amp=3., length=46.):
    """Height of the sea at x, and its slope in degrees."""
    k = 2 * math.pi / length
    f = lambda q: amp * (math.sin(q * k + t * 1.25) + .36 * math.sin(q * k * 2.3 + t * 2.1 + 1.3) + .12 * math.sin(q * k * 5.1 - t * 3.0))
    return f(x), math.degrees(math.atan((f(x + .6) - f(x - .6)) / 1.2))


def rollers(f, amp=3., length=46., cold=.3, tone=1., front=True, back=True, foam=1., shift=0.):
    """Rows of waves. Draw with back=True before the boat and front=True after it."""
    a, b = f.cx - W / 2 / f.z - 4, f.cx + W / 2 / f.z + 4
    xs = np.linspace(a, b, 150)
    c = lambda u, v: tuple(mix(i, j, cold) * tone for i, j in zip(u, v))
    deep = f.cy - H / f.z
    with f.world() as p:
        if back:
            for n, (dy, s, top, low) in enumerate(((1.15, .8, (.20, .45, .54), (.10, .30, .40)), (.50, .92, (.13, .38, .48), (.06, .24, .34)))):
                q = [(x, swell(x * 1.0 + 31 * (n + 1) + shift, f.t * .8 + n * 2, amp * s, length * .9)[0] + amp * dy) for x in xs]
                p.poly(q + [(b, deep), (a, deep)], p.shade(0, amp * 2.4, 0, -amp * 3, [(0, c(top, (.10, .17, .32))), (1, c(low, (.03, .07, .16)))]))
                p.line(q, c((.72, .88, .92), (.38, .50, .74)), max(.08, 1.8 / f.z), .6)
        if front:
            q = [(x, swell(x + shift, f.t, amp, length)[0]) for x in xs]
            p.poly(q + [(b, deep), (a, deep)], p.shade(0, amp, 0, -amp * 5, [(0, c((.08, .40, .52), (.05, .14, .30))), (.4, c((.04, .26, .38), (.02, .08, .19))), (1, c((.01, .10, .18), (.006, .02, .07)))]), .90)
            p.line(q, c((.93, .99, 1), (.62, .74, .95)), max(.12, 3 / f.z), .95)
            if foam:
                for k in range(0, 149, 2):
                    x, y = q[k]
                    e = rnd(k + 1, 1)[0]
                    if y > amp * .55:
                        p.disc(x + e[0], y - .25 - amp * .5 * e[1], (.10 + .30 * e[2]) * (amp / 3) ** .5, '#f2fbff', .75 * foam * (1 - cold * .4))


def rowing(p, x, y, t=0., n=5, s=1., face=1, turn=0., oars=True, wear=None, tone='#e9e2d0', lit=0., seed=0, steer=True):
    """A lifeboat with men at the oars and one at the tiller."""
    wear = wear or ('wool', 'smock', 'tan', 'green', 'boss', 'grime2', 'coat')
    with p.at(x, y, turn, s, sx=s * face):
        a = math.sin(t * 2.6 + seed)
        if steer:
            p.line([(-11.2, 3.6), (-8.4, 3.9)], '#8a5f34', .2)
            sailor(p, -8.6, 1.5, 5.4, 'boss', sit=True, leg=(76, -66), leg2=(66, -60), arm=(28, 50), arm2=(12, 50), hair=seed % 4, skin=seed % 4)
        for k in range(n):
            q = -4.8 + k * 10.6 / max(1, n - 1)
            sailor(p, q, 1.3, 5.3, wear[(k + seed) % len(wear)], sit=True, leg=(78, -70), leg2=(70, -64), arm=(62 + 16 * a, 16 - 10 * a), arm2=(56 + 16 * a, 18 - 10 * a), lean=10 * a, face=1, skin=(k + seed) % 4, hair=(k * 2 + seed) % 4)
        lifeboat(p, 0, 0, 22.5, tone)
        if oars:
            for k in range(0, n):
                q = -4.8 + k * 10.6 / max(1, n - 1) + 2.2
                p.line([(q - .2 - 1.1 * a, 4.3), (q + 1.4 + 3.2 * a, -1.2 + .8 * max(0, math.cos(t * 2.6 + seed)))], INK, .32)
                p.line([(q - .2 - 1.1 * a, 4.3), (q + 1.4 + 3.2 * a, -1.2 + .8 * max(0, math.cos(t * 2.6 + seed)))], '#b98a54', .20)
        if lit:
            p.lamp(10, 5, 14, (1, .76, .42), .6 * lit)
            p.box(9.7, 4.0, 10.3, 5.0, '#ffe2a6', edge=INK, ew=.07)


# --- the map ------------------------------------------------------------------------------------------
# Simplified from Natural Earth (public domain), as longitude and latitude.
def polar(lon, lat):
    """Degrees of latitude from the pole; the Weddell Sea points up. Units are about 69 miles."""
    a, r = math.radians(lon + 42), 90 + lat
    return r * math.sin(a), r * math.cos(a)


MILES = 69.05
PLACE = dict(georgia=(-36.7, -54.4), stromness=(-36.7, -54.16), elephant=(-55.0, -61.1), vahsel=(-35.2, -77.8), beset=(-31.5, -76.5), lost=(-51.5, -69.1), sank=(-52.4, -68.7), pole=(-42, -90), ross=(166.5, -77.7), patience=(-53.8, -61.9),
             chile=(-70.9, -53.2))
DRIFT = [(-31.5, -76.5), (-34.0, -77.0), (-38.5, -76.9), (-44.5, -76.2), (-48.0, -74.9), (-48.6, -73.2), (-48.1, -71.6), (-50.0, -70.3), (-51.5, -69.1)]
FLOAT = [(-51.5, -69.1), (-52.4, -68.0), (-51.9, -66.6), (-52.9, -65.2), (-53.6, -63.6), (-53.8, -61.9)]
SAIL_IN = [(-36.5, -54.3), (-30.5, -56.6), (-22.0, -58.6), (-18.5, -61.2), (-18.0, -65.0), (-20.0, -69.5), (-22.5, -72.6), (-27.0, -74.6), (-31.5, -76.5)]
ROWED = [(-53.8, -61.9), (-54.2, -61.3), (-55.0, -61.1)]
CROSSING = [(-55.0, -61.1), (-51.5, -59.6), (-48.0, -58.3), (-44.0, -56.5), (-40.5, -54.9), (-37.9, -54.15)]
LAND = [
    '-68.6,-52.6 -68.2,-53.1 -67.8,-53.9 -66.5,-54.5 -65,-54.7 -65.5,-55.2 -66.5,-55.2 -67,-54.9 -67.6,-54.9 -68.6,-54.9 -68.6,-52.6',
    '-57.6,-30.2 -57.9,-31 -58.1,-32 -58.1,-33 -58.3,-33.3 -58.4,-33.9 -58.5,-34.4 -57.2,-35.3 -57.4,-36 -56.7,-36.4 -56.8,-36.9 -57.7,-38.2 -59.2,-38.7 -61.2,-38.9 -62.3,-38.8 -62.1,-39.4 -62.3,-40.2 -62.1,-40.7 '
    '-62.7,-41 -63.8,-41.2 -64.7,-40.8 -65.1,-41.1 -65,-42.1 -64.3,-42.4 -63.8,-42 -63.5,-42.6 -64.4,-42.9 -65.2,-43.5 -65.3,-44.5 -65.6,-45 -66.5,-45 -67.3,-45.6 -67.6,-46.3 -66.6,-47 -65.6,-47.2 -66,-48.1 '
    '-67.2,-48.7 -67.8,-49.9 -68.7,-50.3 -69.1,-50.7 -68.8,-51.8 -68.1,-52.3 -68.6,-52.3 -69.5,-52.1 -71.9,-52 -72.3,-51.4 -72.3,-50.7 -73,-50.7 -73.3,-50.4 -73.4,-49.3 -72.6,-48.9 -72.3,-48.2 -72.4,-47.7 '
    '-71.9,-46.9 -71.6,-45.6 -71.7,-45 -71.2,-44.8 -71.3,-44.4 -71.8,-44.2 -71.5,-43.8 -71.9,-43.4 -72.1,-42.3 -71.7,-42.1 -71.9,-40.8 -71.7,-39.8 -71.4,-38.9 -70.8,-38.6 -71.1,-37.6 -71.1,-36.7 -70.4,-36 '
    '-70.4,-35.2 -69.8,-34.2 -69.8,-33.3 -70.1,-33.1 -70.5,-31.4 -69.9,-30.3 -70,-29.4 -69.7,-28.5 -69,-27.5 -68.3,-26.9 -68.6,-26.5 -68.4,-26.2 -68.4,-24.5 -67.3,-24 -67,-23 -67.1,-22.7 -66.3,-21.8 -65,-22.1 '
    '-64.4,-22.8 -64,-22 -62.8,-22 -62.7,-22.2 -60.8,-23.9 -60,-24 -58.8,-24.8 -57.8,-25.2 -57.6,-25.6 -58.6,-27.1 -57.6,-27.4 -56.5,-27.5 -55.7,-27.4 -54.8,-26.6 -54.6,-25.7 -54.1,-25.5 -53.6,-26.1 -53.6,-26.9 '
    '-54.5,-27.5 -55.2,-27.9 -56.3,-28.9 -57.6,-30.2',
    '-68.6,-52.6 -68.6,-54.9 -67.6,-54.9 -67,-54.9 -67.3,-55.3 -68.1,-55.6 -68.6,-55.6 -69.2,-55.5 -70,-55.2 -71,-55.1 -72.3,-54.5 -73.3,-54 -74.7,-52.8 -73.8,-53 -72.4,-53.7 -71.1,-54.1 -70.6,-53.6 -70.3,-52.9 '
    '-69.3,-52.5 -68.6,-52.6',
    '-69.6,-17.6 -69.1,-18.3 -69,-19 -68.4,-19.4 -68.8,-20.4 -68.2,-21.5 -67.8,-22.9 -67.1,-22.7 -67,-23 -67.3,-24 -68.4,-24.5 -68.4,-26.2 -68.6,-26.5 -68.3,-26.9 -69,-27.5 -69.7,-28.5 -70,-29.4 -69.9,-30.3 '
    '-70.5,-31.4 -70.1,-33.1 -69.8,-33.3 -69.8,-34.2 -70.4,-35.2 -70.4,-36 -71.1,-36.7 -71.1,-37.6 -70.8,-38.6 -71.4,-38.9 -71.7,-39.8 -71.9,-40.8 -71.7,-42.1 -72.1,-42.3 -71.9,-43.4 -71.5,-43.8 -71.8,-44.2 '
    '-71.3,-44.4 -71.2,-44.8 -71.7,-45 -71.6,-45.6 -71.9,-46.9 -72.4,-47.7 -72.3,-48.2 -72.6,-48.9 -73.4,-49.3 -73.3,-50.4 -73,-50.7 -72.3,-50.7 -72.3,-51.4 -71.9,-52 -69.5,-52.1 -68.6,-52.3 -69.5,-52.3 -69.9,-52.5 '
    '-70.8,-52.9 -71,-53.8 -71.4,-53.9 -72.6,-53.5 -73.7,-52.8 -74.9,-52.3 -75.3,-51.6 -75,-51 -75.5,-50.4 -75.6,-48.7 -75.2,-47.7 -74.1,-46.9 -75.6,-46.6 -74.7,-45.8 -74.4,-44.1 -73.2,-44.5 -72.7,-42.4 -73.4,-42.1 '
    '-73.7,-43.4 -74.3,-43.2 -74,-41.8 -73.7,-39.9 -73.2,-39.3 -73.5,-38.3 -73.6,-37.2 -73.2,-37.1 -72.6,-35.5 -71.9,-33.9 -71.4,-32.4 -71.7,-30.9 -71.4,-30.1 -71.5,-28.9 -70.9,-27.6 -70.7,-25.7 -70.4,-23.6 '
    '-70.1,-21.4 -70.2,-19.8 -70.4,-18.3 -69.9,-18.1 -69.6,-17.6',
    '-61.2,-51.9 -60,-51.2 -59.1,-51.5 -58.6,-51.1 -57.8,-51.5 -58.1,-51.9 -59.4,-52.2 -59.9,-51.9 -60.7,-52.3 -61.2,-51.9',
    '-48.7,-78 -48.2,-78 -46.7,-77.8 -45.2,-78 -43.9,-78.5 -43.5,-79.1 -43.4,-79.5 -43.3,-80 -44.9,-80.3 -46.5,-80.6 -48.4,-80.8 -50.5,-81 -52.9,-81 -54.2,-80.6 -54,-80.2 -51.9,-79.9 -51,-79.6 -50.4,-79.2 '
    '-49.9,-78.8 -49.3,-78.5 -48.7,-78',
    '-66.3,-80.3 -64,-80.3 -61.9,-80.4 -61.1,-80 -60.6,-79.6 -59.6,-80 -59.9,-80.5 -60.2,-81 -62.3,-80.9 -64.5,-80.9 -65.7,-80.6 -65.7,-80.5 -66.3,-80.3',
    '-73.9,-71.3 -73.2,-71.2 -72.1,-71.2 -71.8,-70.7 -71.7,-70.3 -71.7,-69.5 -71.2,-69 -70.3,-68.9 -69.7,-69.3 -69.5,-69.6 -69.1,-70.1 -68.7,-70.5 -68.5,-71 -68.3,-71.4 -68.5,-71.8 -68.8,-72.2 -70,-72.3 -71.1,-72.5 '
    '-72.4,-72.5 -71.9,-72.1 -73.1,-72.2 -74.2,-72.4 -75,-72.1 -75,-71.7 -73.9,-71.3',
    '180,-84.7 -180,-84.7 -179.9,-84.7 -179.1,-84.1 -177.3,-84.5 -177.1,-84.4 -176.1,-84.1 -175.9,-84.1 -175.8,-84.1 -174.4,-84.5 -173.1,-84.1 -172.9,-84.1 -170,-83.9 -169,-84.1 -168.5,-84.2 -167,-84.6 -164.2,-84.8 '
    '-161.9,-85.1 -158.1,-85.4 -155.2,-85.1 -150.9,-85.3 -148.5,-85.6 -145.9,-85.3 -143.1,-85 -142.9,-84.6 -146.8,-84.5 -150.1,-84.3 -150.9,-83.9 -153.6,-83.7 -153.4,-83.2 -153,-82.8 -152.7,-82.5 -152.9,-82 '
    '-154.5,-81.8 -155.3,-81.4 -156.8,-81.1 -154.4,-81.2 -152.1,-81 -150.6,-81.3 -148.9,-81 -147.2,-80.7 -146.4,-80.3 -146.8,-79.9 -148.1,-79.7 -149.5,-79.4 -151.6,-79.3 -153.4,-79.2 -155.3,-79.1 -156,-78.7 '
    '-157.3,-78.4 -158.1,-78 -158.4,-76.9 -157.9,-77 -157,-77.3 -155.3,-77.2 -153.7,-77.1 -152.9,-77.5 -151.3,-77.4 -150,-77.2 -148.7,-76.9 -147.6,-76.6 -146.1,-76.5 -146.1,-76.1 -146.5,-75.7 -146.2,-75.4 '
    '-144.9,-75.2 -144.3,-75.5 -142.8,-75.3 -141.6,-75.1 -140.2,-75.1 -138.9,-75 -137.5,-74.7 -136.4,-74.5 -135.2,-74.3 -134.4,-74.4 -133.7,-74.4 -132.3,-74.3 -130.9,-74.5 -129.6,-74.5 -128.2,-74.3 -126.9,-74.4 '
    '-125.4,-74.5 -124,-74.5 -122.6,-74.5 -121.1,-74.5 -119.7,-74.5 -118.7,-74.2 -117.5,-74 -116.2,-74.2 -115,-74.1 -113.9,-73.7 -113.3,-74 -112.9,-74.4 -112.3,-74.7 -111.3,-74.4 -110.1,-74.8 -108.7,-74.9 '
    '-107.6,-75.2 -106.1,-75.1 -104.9,-74.9 -103.4,-75 -102,-75.1 -100.6,-75.3 -100.1,-74.9 -100.8,-74.5 -101.3,-74.2 -102.5,-74.1 -103.1,-73.7 -103.3,-73.4 -103.7,-72.6 -102.9,-72.8 -101.6,-72.8 -100.3,-72.8 '
    '-99.1,-72.9 -98.1,-73.2 -97.7,-73.6 -96.3,-73.6 -95,-73.5 -93.7,-73.3 -92.4,-73.2 -91.4,-73.4 -90.1,-73.3 -89.2,-72.6 -88.4,-73 -87.3,-73.2 -86,-73.1 -85.2,-73.5 -83.9,-73.5 -82.7,-73.6 -81.5,-73.9 -80.7,-73.5 '
    '-80.3,-73.1 -79.3,-73.5 -77.9,-73.4 -76.9,-73.6 -76.2,-74 -74.9,-73.9 -73.9,-73.7 -72.8,-73.4 -71.6,-73.3 -70.2,-73.1 -68.9,-73 -68,-72.8 -67.4,-72.5 -67.1,-72 -67.3,-71.6 -67.6,-71.2 -67.9,-70.9 -68.2,-70.5 '
    '-68.5,-70.1 -68.5,-69.7 -68.4,-69.3 -68,-69 -67.6,-68.5 -67.4,-68.1 -67.6,-67.7 -67.7,-67.3 -67.3,-66.9 -66.7,-66.6 -66.1,-66.2 -65.4,-65.9 -64.6,-65.6 -64.2,-65.2 -63.6,-64.9 -63,-64.6 -62,-64.6 -61.4,-64.3 '
    '-60.7,-64.1 -59.9,-64 -59.2,-63.7 -58.6,-63.4 -57.8,-63.3 -57.2,-63.5 -57.6,-63.9 -58.6,-64.2 -59,-64.4 -59.8,-64.2 -60.6,-64.3 -61.3,-64.5 -62,-64.8 -62.5,-65.1 -62.6,-65.5 -62.6,-65.9 -62.1,-66.2 -62.8,-66.4 '
    '-63.7,-66.5 -64.3,-66.8 -64.9,-67.2 -65.5,-67.6 -65.7,-68 -65.3,-68.4 -64.8,-68.7 -64,-68.9 -63.2,-69.2 -62.8,-69.6 -62.6,-70 -62.3,-70.4 -61.8,-70.7 -61.5,-71.1 -61.4,-72 -61.1,-72.4 -61,-72.8 -60.7,-73.2 '
    '-60.8,-73.7 -61.4,-74.1 -62,-74.4 -63.3,-74.6 -63.7,-74.9 -64.4,-75.3 -65.9,-75.6 -67.2,-75.8 -68.4,-76 -69.8,-76.2 -70.6,-76.6 -72.2,-76.7 -74,-76.6 -75.6,-76.7 -77.2,-76.7 -76.9,-77.1 -75.4,-77.3 -74.3,-77.6 '
    '-73.7,-77.9 -74.8,-78.2 -76.5,-78.1 -77.9,-78.4 -78,-78.8 -78,-79.2 -76.8,-79.5 -76.6,-79.9 -75.4,-80.3 -73.2,-80.4 -71.4,-80.7 -70,-81 -68.2,-81.3 -65.7,-81.5 -63.3,-81.7 -61.6,-82 -59.7,-82.4 -58.7,-82.8 '
    '-58.2,-83.2 -57,-82.9 -55.4,-82.6 -53.6,-82.3 -51.5,-82 -49.8,-81.7 -47.3,-81.7 -44.8,-81.8 -42.8,-82.1 -42.2,-81.7 -40.8,-81.4 -38.2,-81.3 -36.3,-81.1 -34.4,-80.9 -32.3,-80.8 -30.1,-80.6 -28.5,-80.3 -29.3,-80 '
    '-29.7,-79.6 -29.7,-79.3 -31.6,-79.3 -33.7,-79.5 -35.6,-79.5 -35.9,-79.1 -35.8,-78.3 -35.3,-78.1 -33.9,-77.9 -32.2,-77.7 -31,-77.4 -29.8,-77.1 -28.9,-76.7 -27.5,-76.5 -26.2,-76.4 -25.5,-76.3 -23.9,-76.2 '
    '-22.5,-76.1 -21.2,-75.9 -20,-75.7 -18.9,-75.4 -17.5,-75.1 -16.6,-74.8 -15.7,-74.5 -15.4,-74.1 -16.5,-73.9 -16.1,-73.5 -15.4,-73.1 -14.4,-73 -13.3,-72.7 -12.3,-72.4 -11.5,-72 -11,-71.5 -10.3,-71.3 -9.1,-71.3 '
    '-8.6,-71.7 -7.4,-71.7 -7.4,-71.3 -6.9,-70.9 -5.8,-71 -5.5,-71.4 -4.3,-71.5 -3,-71.3 -1.8,-71.2 -0.7,-71.2 -0.2,-71.6 0.9,-71.3 1.9,-71.1 3,-71 4.1,-70.9 5.2,-70.6 6.3,-70.5 7.1,-70.2 7.7,-69.9 8.5,-70.1 9.5,-70 '
    '10.2,-70.5 10.8,-70.8 12,-70.6 12.4,-70.2 13.4,-70 14.7,-70 15.1,-70.4 15.9,-70 17,-69.9 18.2,-69.9 19.3,-69.9 20.4,-70 21.5,-70.1 21.9,-70.4 22.6,-70.7 23.7,-70.5 24.8,-70.5 26,-70.5 27.1,-70.5 28.1,-70.3 '
    '29.2,-70.2 30,-69.9 31,-69.8 32,-69.7 32.8,-69.4 33.3,-68.8 33.9,-68.5 34.9,-68.7 35.3,-69 36.2,-69.2 37.2,-69.2 37.9,-69.5 38.6,-69.8 39.7,-69.5 40,-69.1 40.9,-68.9 42,-68.6 42.9,-68.5 44.1,-68.3 44.9,-68.1 '
    '45.7,-67.8 46.5,-67.6 47.4,-67.7 48.3,-67.4 49,-67.1 49.9,-67.1 50.8,-66.9 50.9,-66.5 51.8,-66.2 52.6,-66.1 53.6,-65.9 54.5,-65.8 55.4,-65.9 56.4,-66 57.2,-66.2 57.3,-66.7 58.1,-67 58.7,-67.3 59.9,-67.4 '
    '60.6,-67.7 61.4,-68 62.4,-68 63.2,-67.8 64.1,-67.4 65,-67.6 66,-67.7 66.9,-67.9 67.9,-67.9 68.9,-67.9 69.7,-69 69.7,-69.2 69.6,-69.7 68.6,-69.9 67.8,-70.3 67.9,-70.7 69.1,-70.7 68.9,-71.1 68.4,-71.4 67.9,-71.9 '
    '68.7,-72.2 69.9,-72.3 71,-72.1 71.6,-71.7 71.9,-71.3 72.5,-71 73.1,-70.7 73.3,-70.4 73.9,-69.9 74.5,-69.8 75.6,-69.7 76.6,-69.6 77.6,-69.5 78.1,-69.1 78.4,-68.7 79.1,-68.3 80.1,-68.1 80.9,-67.9 81.5,-67.5 '
    '82.1,-67.4 82.8,-67.2 83.8,-67.3 84.7,-67.2 85.7,-67.1 86.8,-67.2 87.5,-66.9 88,-66.2 88.4,-66.5 88.8,-67 89.7,-67.2 90.6,-67.2 91.6,-67.1 92.6,-67.2 93.5,-67.2 94.2,-67.1 95,-67.2 95.8,-67.4 96.7,-67.2 '
    '97.8,-67.2 98.7,-67.1 99.7,-67.2 100.4,-66.9 100.9,-66.6 101.6,-66.3 102.8,-65.6 103.5,-65.7 104.2,-66 104.9,-66.3 106.2,-66.9 107.2,-67 108.1,-67 109.2,-66.8 110.2,-66.7 111.1,-66.4 111.7,-66.1 112.9,-66.1 '
    '113.6,-65.9 114.4,-66.1 114.9,-66.4 115.6,-66.7 116.7,-66.7 117.4,-66.9 118.6,-67.2 119.8,-67.3 120.9,-67.2 121.7,-66.9 122.3,-66.6 123.2,-66.5 124.1,-66.6 125.2,-66.7 126.1,-66.6 127,-66.6 127.9,-66.7 '
    '128.8,-66.8 129.7,-66.6 130.8,-66.4 131.8,-66.4 132.9,-66.4 133.9,-66.3 134.8,-66.2 135,-65.7 135.1,-65.3 135.7,-65.6 135.9,-66 136.2,-66.4 136.6,-66.8 137.5,-67 138.6,-66.9 139.9,-66.9 140.8,-66.8 142.1,-66.8 '
    '143.1,-66.8 144.4,-66.8 145.5,-66.9 146.2,-67.2 146,-67.6 146.6,-67.9 147.7,-68.1 148.8,-68.4 150.1,-68.6 151.5,-68.7 152.5,-68.9 153.6,-68.9 154.3,-68.6 155.2,-68.8 155.9,-69.1 156.8,-69.4 158,-69.5 '
    '159.2,-69.6 159.7,-70 160.8,-70.2 161.6,-70.6 162.7,-70.7 163.8,-70.7 164.9,-70.8 166.1,-70.8 167.3,-70.8 168.4,-71 169.5,-71.2 170.5,-71.4 171.2,-71.7 171.1,-72.1 170.6,-72.4 170.1,-72.9 169.8,-73.2 '
    '169.3,-73.7 168,-73.8 167.4,-74.2 166.1,-74.4 165.6,-74.8 165,-75.1 164.2,-75.5 163.8,-75.9 163.6,-76.2 163.5,-76.7 163.5,-77.1 164.1,-77.5 164.3,-77.8 164.7,-78.2 166.6,-78.3 167,-78.8 165.2,-78.9 163.7,-79.1 '
    '161.8,-79.2 160.9,-79.7 160.7,-80.2 160.3,-80.6 159.8,-80.9 161.1,-81.3 161.6,-81.7 162.5,-82.1 163.7,-82.4 165.1,-82.7 166.6,-83 168.9,-83.3 169.4,-83.8 172.3,-84 172.5,-84.1 173.2,-84.4 176,-84.2 178.3,-84.5 '
    '180,-84.7',
]
LAND = [[tuple(float(v) for v in q.split(',')) for q in line.split()] for line in LAND]
ISLANDS = dict(georgia=[(-38.1, -54.0), (-37.4, -54.05), (-36.6, -54.2), (-36.0, -54.5), (-35.8, -54.8), (-36.3, -54.7), (-37.0, -54.4), (-37.9, -54.1)],
               elephant=[(-55.5, -61.0), (-55.0, -61.05), (-54.6, -61.15), (-54.9, -61.28), (-55.4, -61.2)],
               shetland=[(-61.0, -62.5), (-58.4, -61.9), (-57.6, -62.0), (-59.6, -62.6), (-60.8, -62.9)], orkney=[(-46.0, -60.6), (-44.6, -60.7), (-45.2, -60.85), (-46.0, -60.7)])

SHELVES = [[(167, -77.7), (172, -77.9), (178, -78.2), (-176, -78.4), (-170, -78.5), (-164, -78.5), (-158, -78.1), (-152, -81), (-150, -84), (-170, -86), (172, -85.5), (160, -83), (158, -80)],
           [(-62, -74.8), (-57, -76.0), (-52, -77.2), (-46, -78.2), (-41, -78.3), (-36, -78.0), (-30, -80), (-40, -83), (-60, -84), (-78, -81), (-80, -78), (-66, -76)]]


@functools.lru_cache(None)
def chart():
    """Antarctica with the Weddell Sea on top, and the two islands that matter."""
    def paint(p):
        p.box(-70, -40, 70, 62, '#123a56')
        for r in range(10, 70, 10):
            p.disc(0, 0, r, None, edge='#2b617f', ew=.08, a=.6)
        for k in range(0, 360, 15):
            a = math.radians(k)
            p.line([(4 * math.sin(a), 4 * math.cos(a)), (80 * math.sin(a), 80 * math.cos(a))], '#2b617f', .07, .5)
        r = np.random.default_rng(6)
        for a, b, c, e in r.random((5200, 4)):                     # the pack ice around the coast
            lon, lat = -180 + 360 * a, -79 + 18 * b ** .8
            x, y = polar(lon, lat)
            if r.random() < 1.05 - .9 * b:
                s = .12 + .55 * c * (1.1 - b)
                with p.at(x, y, 360 * e):
                    p.poly([(-s, -s * .4), (-s * .2, s * .7), (s, s * .5), (s * .6, -s * .6)], '#cfe6f1', .16 + .34 * e * (1 - b * .6))
        for q in SHELVES:                                          # floating ice shelves, outlines simplified
            pts = [polar(*v) for v in q]
            p.poly(pts, '#c4d9e5', edge='#5f93ae', ew=.16)
        for q in LAND:
            south = min(v[1] for v in q) < -62
            pts = [polar(*v) for v in q]
            p.poly(pts, None, edge='#7fb4cf' if south else '#3f7f9c', ew=.9, a=.45)
            p.poly(pts, '#e9f1f6' if south else '#b08d5c', edge='#27485c' if south else '#4a3a22', ew=.16)
            if south and len(q) > 100:
                with p.clip(pts):
                    for a, b, c, e in np.random.default_rng(9).random((420, 4)):
                        x, y = polar(360 * a, -90 + 26 * b ** .6)
                        p.line([(x, y), (x + 1.8 * (c - .2), y + .8 * (e - .5))], '#c3d6e2', .12 + .2 * c, .7)
        for name, q in ISLANDS.items():
            if name != 'georgia':                                  # that one has its own, finer drawing
                p.poly([polar(*v) for v in q], '#d9d2c2', edge='#2c2416', ew=.07)
    return Art(-70, -40, 70, 62, 26, paint, grain=.05)


def dotted(f, pts, k=1., colour=(1, .80, .22), w=7., dash=True):
    """A route over the map, drawn up to the share k. Returns the point where it has arrived."""
    q = [polar(*v) for v in pts]
    d = [0.]
    for a, b in zip(q, q[1:]):
        d.append(d[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    n = 90
    us = np.linspace(0, cl(k) * d[-1], max(2, int(n * cl(k)) + 2))
    line = [(float(np.interp(u, d, [v[0] for v in q])), float(np.interp(u, d, [v[1] for v in q]))) for u in us]
    with f.world() as p:
        p.line(line, '#05080e', (w + 6) / f.z, .8)
        p.line(line, colour, w / f.z, 1., dash=[22 / f.z, 15 / f.z] if dash else None)
    return line[-1]
