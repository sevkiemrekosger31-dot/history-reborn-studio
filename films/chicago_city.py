"""Chicago, 1871, drawn for the film about the Great Fire. Units are feet, y = 0 is the street. In every street scene the wind blows to the right,
toward downtown, so the O'Leary house stands left of its barn. The map counts in hundreds of feet from the courthouse, north is up.

Heights follow the sources (Water Tower 154 ft, courthouse balcony 120 ft, engine room 142 ft long). Room layouts are simplified.
"""
import functools
import math

import cv2
import numpy as np

from studio.cut import H, INK, W, Art, cl, col, eo, mix, ss, tint
from studio.draw import C

R = np.random.default_rng(1871).random((400, 4))
SKIN = ['#e9bd97', '#d9a67c', '#7a4f35', '#f0c9a8']
HAIR = ['#3a2a1e', '#6a4424', '#1c1614', '#8f4a22', '#8a8782']
GLOW = '#ffd27a'
CALM = [(-60, '#0a0d1c'), (0, '#27305a'), (50, '#1a2148'), (170, '#0d1330'), (500, '#060a1c')]
DUSK = [(-60, '#2a1a20'), (0, '#f0a25a'), (45, '#d27a58'), (130, '#6a4a78'), (300, '#2a2c5c'), (700, '#12163a')]
HOT = [(-60, '#200c08'), (0, '#b2481a'), (34, '#8a3016'), (95, '#561c14'), (200, '#2a1016'), (520, '#0c0810')]
NOON = [(-60, '#7a5a34'), (0, '#f3ddb0'), (70, '#c9d3cf'), (240, '#8fb2c9'), (700, '#5f8fb5')]
ASH = [(-60, '#2a2624'), (0, '#b9a79a'), (60, '#94897f'), (200, '#6a6664'), (700, '#45454c')]


# --- people -------------------------------------------------------------------------
WEAR = {  # top, legs, shoe, vest or coat tail, skirt, hat
    'shirt': ('#c9b896', '#4a4038', '#1d1712', '#5b3f2c', None, 'flat'), 'coat': ('#3a3f52', '#2c2e3a', '#15131a', None, None, 'bowler'),
    'gent': ('#26262e', '#3a3a44', '#121216', None, None, 'top'), 'blue': ('#4c6590', '#39404e', '#1b1a1c', None, None, 'flat'),
    'dress': ('#7d4a52', None, '#1d1712', None, '#7d4a52', 'bonnet'), 'green': ('#4d6a50', None, '#1d1712', None, '#4d6a50', 'bonnet'),
    'plum': ('#5d4a78', None, '#1d1712', None, '#5d4a78', 'shawl'), 'kate': ('#7c8a9a', None, '#1d1712', None, '#54606e', 'bun'),
    'night': ('#e9e2d0', None, '#d9a67c', None, '#e9e2d0', ''), 'fire': ('#2b3350', '#22252f', '#0f0f12', None, None, 'helmet'),
    'jail': ('#b9b3a2', '#77705f', '#26211c', None, None, ''), 'work': ('#8a4b34', '#3b3a42', '#1a1612', None, None, 'flat'),
    'sleeve': ('#efe8d6', '#33343e', '#15131a', '#4a3040', None, 'visor'), 'modern': ('#2f3540', '#2f3540', '#111317', None, None, 'hard'),
    'shade': ('#120c12', '#120c12', '#120c12', None, None, ''), 'shadeskirt': ('#120c12', None, '#120c12', None, '#120c12', 'bonnet'),
}


def stride(t, amp=1., rate=7., phase=0.):
    """Legs and arms of somebody walking or running: keywords for folk()."""
    a = math.sin(t * rate + phase)
    return dict(leg=(26 * amp * a + 4, -22 * amp * max(0, -a) - 4), leg2=(-26 * amp * a + 4, -22 * amp * max(0, a) - 4),
                arm=(-24 * amp * a + 8, 26 + 30 * (amp > .8)), arm2=(24 * amp * a + 4, 24 + 30 * (amp > .8)))


def folk(p, x, y, h=5.6, wear='shirt', arm=(12, 14), arm2=(-9, 12), leg=(5, -2), leg2=(-5, -2), face=1, turn=0., lean=0., nod=0., skin=0, hair=0, hat=None, line=.028, sway=0., hold=None):
    """A plain figure without a face. Angles are degrees from straight down, forward is positive. The feet stand on (x, y)."""
    top, legs, shoe, vest, skirt, own = WEAR[wear]
    hat = own if hat is None else hat
    flat = wear.startswith('shade')
    edge, flesh = ('#120c12', '#120c12') if flat else (INK, SKIN[skin])
    d = lambda a: (math.sin(math.radians(a)), -math.cos(math.radians(a)))
    foot = lambda a, b: .25 * math.cos(math.radians(a)) + .235 * math.cos(math.radians(a + b))
    up = max(foot(*leg), foot(*leg2)) + .02
    with p.at(x, y, turn, h, sx=h * face), p.at(0, up, -lean):
        def limb(at, a, b, l1, l2, w, tone, end=None, tip=0.):
            u, v = d(a), d(a + b)
            k = (at[0] + u[0] * l1, at[1] + u[1] * l1)
            e = (k[0] + v[0] * l2, k[1] + v[1] * l2)
            p.line([at, k, e], edge, w + line)
            p.line([at, k, e], tone, w)
            if end and tip:
                q = (e[0] + tip * math.cos(math.radians(a + b)), e[1] + tip * math.sin(math.radians(a + b)))
                p.line([e, q], edge, w * .8 + line)
                p.line([e, q], end, w * .8)
            elif end:
                p.disc(*e, w * .62, end, edge=edge, ew=line * .5)
            return e
        far = lambda c: c if flat else tint(c, .72)
        sh = (.004, .315)
        if legs or skirt:
            tone = legs or '#2a2420'
            limb((0, 0), leg2[0] + lean, leg2[1], .25, .235, .09 if legs else .06, far(tone), far(shoe), .05)
        limb(sh, *arm2, .165, .155, .066, far(top), far(flesh))
        if legs or skirt:
            limb((0, 0), leg[0] + lean, leg[1], .25, .235, .094 if legs else .06, tone, shoe, .055)
        if skirt:
            a, b = .22 * math.sin(math.radians(max(leg[0], leg2[0]))) * 1.9, .22 * math.sin(math.radians(min(leg[0], leg2[0]))) * 1.9
            q = [(-.085, .06), (.078, .06), (.15 + max(.03, a), -.40), (.05 + sway * .05, -.43), (-.06 + sway * .05, -.425), (-.17 + min(-.03, b), -.40)]
            p.poly(q, skirt, edge=edge, ew=line * .55)
            if not flat:
                for k in (-.35, .1, .5):
                    p.line([(k * .15, .02), (k * .34 + sway * .03, -.39)], tint(skirt, .78), .014)
        body = [(-.086, .02), (-.098, .24), (-.07, .345), (0, .372), (.066, .345), (.092, .24), (.082, .02)]
        p.poly(body, top, edge=edge, ew=line * .55)
        if not flat:
            p.poly([(-.086, .02), (-.098, .24), (-.07, .345), (-.03, .35), (-.045, .02)], tint(top, .80), .8)
            if vest:
                p.poly([(-.086, .02), (-.096, .22), (-.055, .35), (-.012, .30), (.0, .02)], vest)
                p.poly([(.03, .02), (.035, .28), (.062, .345), (.090, .24), (.082, .02)], vest)
            if wear == 'fire':
                p.line([(-.086, .03), (.084, .03)], '#c9a24a', .03)
                p.line([(.012, .05), (.018, .33)], '#c9a24a', .014, dash=[.012, .05])
            if wear in ('gent', 'coat'):
                p.poly([(.02, .36), (.075, .34), (.05, .22)], '#efe8d6')
            if wear == 'modern':
                for y_ in (.06, .22):
                    p.line([(-.09, y_), (.088, y_)], '#e8e04a', .03)
        p.line([(0, .36), (.006, .42)], edge, .062 + line)
        p.line([(0, .36), (.006, .42)], flesh, .062)
        with p.at(.008, .40, -nod):
            p.disc(.004, .066, .078, flesh, edge=edge, ew=line * .5)
            if not flat:
                p.disc(.080, .056, .016, flesh)
                p.poly([(.062, .118), (.02, .150), (-.045, .142), (-.080, .095), (-.078, .035), (-.052, .02), (-.045, .078), (-.01, .100), (.045, .098)], HAIR[hair])
            dark = lambda c: c if not flat else '#120c12'
            if hat == 'flat':
                p.poly([(-.095, .095), (-.09, .14), (-.01, .165), (.09, .135), (.135, .10), (.08, .098)], dark('#4a4038'), edge=edge, ew=line * .5)
            elif hat == 'bowler':
                p.poly([(-.08, .10), (-.075, .155), (-.03, .19), (.04, .188), (.078, .155), (.082, .10)], dark('#2a2420'), edge=edge, ew=line * .4)
                p.line([(-.125, .102), (.130, .102)], dark('#1c1714'), .024)
            elif hat == 'top':
                p.poly([(-.078, .10), (-.085, .29), (.085, .29), (.080, .10)], dark('#1a1a20'), edge=edge, ew=line * .4)
                p.line([(-.13, .102), (.135, .102)], dark('#121216'), .026)
            elif hat == 'bonnet':
                p.poly([(.055, .135), (.03, .165), (-.06, .155), (-.105, .09), (-.09, .0), (-.045, -.01), (-.035, .08), (.02, .11)], tint(top, .85) if not flat else top, edge=edge, ew=line * .5)
            elif hat == 'shawl':
                p.poly([(.05, .14), (0, .165), (-.075, .145), (-.11, .05), (-.13, -.10), (.06, -.10), (-.03, .0), (-.03, .09)], '#8d7f9c', edge=edge, ew=line * .5)
            elif hat == 'bun':
                p.disc(-.085, .085, .036, HAIR[hair], edge=edge, ew=line * .4)
            elif hat == 'helmet':
                p.poly([(-.085, .10), (-.07, .17), (-.01, .215), (.055, .18), (.085, .10)], '#23242a', edge=edge, ew=line * .5)
                p.poly([(-.19, .055), (-.08, .115), (.10, .105), (.135, .085), (.08, .09), (-.08, .085)], '#17181c', edge=edge, ew=line * .3)
                p.poly([(.045, .11), (.05, .205), (.095, .17), (.09, .11)], '#d9b04a', edge=edge, ew=line * .3)
            elif hat == 'visor':
                p.poly([(.03, .105), (.13, .085), (.125, .112), (.05, .13)], '#3f7a5a', edge=edge, ew=line * .3)
            elif hat == 'hard':
                p.poly([(-.095, .098), (-.075, .17), (-.005, .20), (.07, .17), (.095, .098)], '#f0d64a', edge=edge, ew=line * .5)
                p.line([(-.13, .1), (.135, .1)], '#c9ac2c', .024)
        e = limb(sh, *arm, .165, .155, .070, top if flat else tint(top, 1.10), flesh)
        if hold:
            with p.at(*e, lean - turn):
                hold(p)


def crowd(p, x0, x1, y, n, t, run=1., face=1, seed=1, flat=False, load=.4, h=5.5, speed=0.):
    """People of a city on the move, with bundles. Deterministic."""
    r = np.random.default_rng(seed)
    rows = sorted(((a, b, c, d) for a, b, c, d in r.random((n, 4))), key=lambda q: -q[1])
    for k, (a, b, c, d) in enumerate(rows):
        x = x0 + ((a + speed * t / max(1, x1 - x0) * (.8 + .4 * d)) % 1) * (x1 - x0)
        wear = ('shade', 'shadeskirt')[k % 2] if flat else ('shirt', 'dress', 'coat', 'green', 'blue', 'plum', 'gent', 'work', 'kate')[int(c * 8.99)]
        size = h * (.92 + .14 * d) * (.62 if k % 7 == 3 else 1)
        gait = stride(t, .9 * run, 8 + 2 * d, d * 9)
        if d < load:
            gait.update(arm=(52, 40), arm2=(48, 42))
        folk(p, x, y - .5 * b, size, wear, face=face, lean=8 * run, skin=k % 4 if k % 9 else 2, hair=k % 5, **gait)
        if d < load:
            s = size / 5.6
            bx, by = x + face * 1.55 * s, y + 3.35 * s + .1 * math.sin(t * 9 + d * 7)
            tone = '#120c12' if flat else ('#b9a06a', '#8a6a4a', '#c9bfa8', '#6d7f8c')[k % 4]
            if k % 3:
                p.disc(bx, by, .85 * s, tone, edge=INK, ew=.12, squash=.85)
                p.poly([(bx - .25 * s, by + .6 * s), (bx - .5 * s, by + 1.15 * s), (bx + .5 * s, by + 1.1 * s), (bx + .25 * s, by + .6 * s)], tone, edge=INK, ew=.1)
            else:
                p.box(bx - .8 * s, by - .6 * s, bx + .8 * s, by + .55 * s, tone, edge=INK, ew=.12)


# --- animals and machines --------------------------------------------------------------
def cow(p, x, y, s=1., face=1, tone='#f1e7d6', spot='#6a3c26', kick=0., nod=0., t=0., horns=True, line=.14, calf=False):
    """About 7.5 feet long at s = 1. kick swings the hind leg back."""
    with p.at(x, y, 0, s, sx=s * face):
        sh = tint(tone, .78)
        for lx, a in ((-2.25, 0), (1.75, 0)):                   # far legs
            p.line([(lx, 2.3), (lx + .15, 1.2), (lx, .2)], INK, .62)
            p.line([(lx, 2.3), (lx + .15, 1.2), (lx, .2)], sh, .42)
        sw = .5 * math.sin(t * 2.1)
        p.line([(-3.1, 4.3), (-3.65, 3.4), (-3.6 + sw, 2.0)], INK, .26)
        p.line([(-3.1, 4.3), (-3.65, 3.4), (-3.6 + sw, 2.0)], tone, .14)
        p.disc(-3.6 + sw, 1.8, .24, spot, edge=INK, ew=line * .6)
        if not calf:
            p.disc(-1.5, 1.95, .62, '#eab7a6', edge=INK, ew=line, squash=.8)
            p.line([(-1.65, 1.5), (-1.68, 1.22)], '#dd9c8c', .16)
            p.line([(-1.3, 1.5), (-1.28, 1.22)], '#dd9c8c', .16)
        body = [(-3.15, 4.3), (-2.4, 4.65), (0, 4.45), (1.9, 4.75), (2.65, 4.3), (2.7, 3.2), (2.2, 2.25), (.4, 1.9), (-1.6, 2.1), (-2.9, 2.35), (-3.25, 3.2)]
        p.poly(body, tone, edge=INK, ew=line)
        with p.clip(body):
            for a, b, r_, q in ((-1.9, 4.2, .95, .7), (.6, 3.3, 1.05, .8), (2.3, 2.6, .7, 1), (-2.9, 2.6, .6, 1)):
                p.disc(a, b, r_, spot, squash=q)
            p.poly([(-3.4, 2.7), (0, 2.3), (2.8, 2.7), (2.8, 1.6), (-3.4, 1.6)], '#000000', .13)
        k = ss(kick)
        for lx, sw_ in ((-2.7, k), (2.1, 0)):                   # near legs
            q = [(lx, 2.5), (lx - .55 * sw_ + .05, 1.35 + .45 * sw_), (lx - 2.1 * sw_, .2 + 1.1 * sw_)]
            p.line(q, INK, .70)
            p.line(q, tone, .48)
            p.disc(q[2][0], q[2][1] - .02, .27, '#2a211c', edge=INK, ew=line * .6)
        with p.at(2.5, 4.2, -nod):
            p.poly([(-.5, .45), (.55, 1.0), (1.2, .4), (.3, -1.1), (-.35, -1.2)], tone, edge=INK, ew=line)
            p.poly([(.45, 1.2), (1.35, 1.35), (1.8, .75), (2.25, -.05), (1.95, -.5), (1.35, -.35), (.55, .2)], tone, edge=INK, ew=line)
            p.poly([(1.62, .02), (2.27, -.02), (1.97, -.52), (1.45, -.36)], '#e8b5a4', edge=INK, ew=line * .7)
            p.disc(2.02, -.12, .06, '#5a2f2a')
            p.disc(1.25, .78, .11, '#17110e')
            p.poly([(.6, 1.15), (-.1, 1.22), (-.25, .9), (.5, .85)], spot, edge=INK, ew=line * .7)
            if horns:
                p.line([(.85, 1.25), (1.0, 1.72), (1.4, 1.9)], INK, .3)
                p.line([(.85, 1.25), (1.0, 1.72), (1.4, 1.9)], '#efe6cf', .16)


def horse(p, x, y, s=1., face=1, tone='#6b4630', run=0., t=0., line=.13, phase=0., harness=True):
    with p.at(x, y, 0, s, sx=s * face):
        dk = tint(tone, .68)
        g = lambda a: math.sin(t * 11 + phase + a) * run
        def leg(lx, a, c):
            q = [(lx, 3.0), (lx + .5 * a + .15 * (lx > 0), 1.6 + .25 * abs(a)), (lx + 1.15 * a, .15 + .7 * max(0, -a))]
            p.line(q, INK, .58)
            p.line(q, c, .38)
            p.disc(*q[2], .25, '#17120f')
        leg(-2.1, g(0), dk)
        leg(1.9, g(2.1), dk)
        tail = .4 * math.sin(t * 5)
        p.poly([(-3.0, 4.7), (-3.9 - run * .8, 4.1 + run + tail * .3), (-4.0 - run * 1.2, 2.5 + 1.6 * run + tail), (-3.5, 2.9 + run)], '#1f1612', edge=INK, ew=line * .6)
        p.poly([(-3.0, 4.7), (-2.0, 5.2), (0, 4.85), (1.7, 5.15), (2.6, 4.8), (2.7, 3.5), (1.9, 2.8), (-.2, 2.65), (-2.2, 2.9), (-3.1, 3.6)], tone, edge=INK, ew=line)
        leg(-2.5, g(3.14), tone)
        leg(2.2, g(5.2), tone)
        with p.at(2.1, 4.7, 8 * run):
            p.poly([(-.5, .2), (.9, 2.1), (1.55, 2.0), (1.2, .8), (.6, -.9)], tone, edge=INK, ew=line)
            p.poly([(.75, 2.0), (1.15, 2.75), (1.55, 2.5), (2.75, 1.5), (2.6, 1.05), (2.1, 1.1), (1.35, 1.5)], tone, edge=INK, ew=line)
            p.poly([(1.0, 2.6), (1.1, 3.1), (1.35, 2.6)], tone, edge=INK, ew=line * .7)
            p.poly([(1.1, 2.7), (.7, 2.5), (-.5, .9), (-.7, .1), (.0, .9)], '#1f1612', edge=INK, ew=line * .5)
            p.disc(1.75, 2.1, .09, '#0d0a09')
        if harness:
            p.line([(1.5, 5.1), (1.9, 2.9)], '#2a1c14', .22)
            p.line([(1.7, 3.9), (-3.2, 3.7)], '#2a1c14', .14)


def wheel(p, x, y, r, turn, tone='#a8322a', n=10):
    for k in range(n):
        a = turn + k * 2 * math.pi / n
        p.line([(x, y), (x + r * .93 * math.cos(a), y + r * .93 * math.sin(a))], tone, r * .07)
    p.disc(x, y, r, None, edge=INK, ew=r * .20)
    p.disc(x, y, r, None, edge=tone, ew=r * .11)
    p.disc(x, y, r * .17, '#d9b04a', edge=INK, ew=.06)


def steamer(p, x, y, s=1., face=1, t=0., roll=0., pump=0., men=True):
    """A horse-drawn steam pumper of the time, about 14 feet long without the horses."""
    with p.at(x, y, 0, s, sx=s * face):
        p.box(-5.2, 2.5, 6.4, 3.0, '#8a2a24', edge=INK, ew=.1)
        p.line([(6.2, 2.8), (9.6, 2.5)], '#6a4a2c', .24)
        brass = p.shade(-5, 0, -2, 0, [(0, '#8a5f1e'), (.35, '#ffe39a'), (.7, '#d9a640'), (1, '#6a4416')])
        p.box(-5.0, 2.2, -2.0, 6.6, brass, edge=INK, ew=.12)        # upright boiler
        for q in (3.0, 4.6, 6.1):
            p.box(-5.1, q, -1.9, q + .22, '#7a4a18')
        p.poly([(-4.7, 6.6), (-2.3, 6.6), (-2.9, 7.5), (-4.1, 7.5)], '#d9a640', edge=INK, ew=.1)
        p.box(-4.0, 7.5, -3.0, 9.0, '#c98a34', edge=INK, ew=.1)
        p.box(-4.2, 8.9, -2.8, 9.3, '#ffe39a', edge=INK, ew=.08)
        p.box(-4.4, 2.5, -2.6, 3.3, '#ff9a30', edge=INK, ew=.08)
        u = .5 * math.sin(t * 9) * pump
        for k in (0., 1.5):                                         # cylinders and pump
            p.box(-.8 + k, 4.6, .2 + k, 6.2, '#cfd4dc', edge=INK, ew=.1)
            p.line([(-.3 + k, 4.6), (-.3 + k, 3.6 + u * (1 - 2 * (k > 0)))], '#e9edf2', .22)
            p.disc(-.3 + k, 3.5, .62, '#d9a640', edge=INK, ew=.1)
        p.disc(2.5, 4.9, .9, '#ffe39a', edge=INK, ew=.12, squash=1.25)
        p.box(3.6, 3.0, 5.6, 4.1, '#8a2a24', edge=INK, ew=.1)
        p.line([(3.6, 4.2), (5.8, 4.2)], '#2a1c14', .25)
        wheel(p, -3.3, 2.0, 2.0, roll)
        wheel(p, 4.9, 1.5, 1.5, roll * 1.3)


def lantern(p, x, y, s=1., lit=1., turn=0.):
    with p.at(x, y, turn, s):
        if lit > 0:
            p.lamp(0, .7, 4.5, (1, .74, .32), .75 * lit)
        p.line([(-.3, 1.15), (-.25, 1.75), (.25, 1.75), (.3, 1.15)], '#8a8f96', .07)
        p.box(-.34, 0, .34, .2, '#7a7f86', edge=INK, ew=.05)
        p.poly([(-.26, .2), (-.34, .6), (-.22, 1.0), (.22, 1.0), (.34, .6), (.26, .2)], '#ffe7a8' if lit > 0 else '#4a5260', edge=INK, ew=.05)
        if lit > 0:
            p.poly([(-.1, .25), (0, .78), (.1, .25)], '#ff9a2e')
        p.box(-.3, 1.0, .3, 1.18, '#7a7f86', edge=INK, ew=.05)


# --- ground and wooden houses ---------------------------------------------------------
@functools.lru_cache(None)
def soil(kind='city'):
    tone = dict(city=('#4a3828', '#2a1e16'), dry=('#8a6a42', '#4f3a24'), hot=('#50301e', '#1e110c'), ash=('#5a5450', '#2c2826'))[kind]

    def paint(p):
        p.box(-300, -60, 300, 0, p.shade(0, 0, 0, -50, [(0, tone[0]), (1, tone[1])]))
        r = np.random.default_rng(5)
        for a, b, c, d in r.random((520, 4)):
            p.disc(-300 + 600 * a, -1 - 56 * b, .2 + .7 * c, tint(tone[0], .7 + .9 * d), .55, squash=.7)
    return Art(-300, -60, 300, 0, 4, paint, grain=.16, seed=3)


def ground(f, kind='city', y=0.):
    a, b = f.cx - W / 2 / f.z, f.cx + W / 2 / f.z
    for k in range(int((a + 300) // 600), int((b + 300) // 600) + 1):
        f.art(soil(kind), k * 600, y)
    low = y - 58
    if f.cy - (H - f.mid) / f.z < low:
        with f.world() as p:
            p.box(a - 5, low - 900, b + 5, low + .5, dict(city='#2a1e16', dry='#4f3a24', hot='#1e110c', ash='#2c2826')[kind])


def walk(p, x0, x1, y=0., h=1.6, tone='#a98258'):
    """A raised wooden sidewalk, cut open."""
    for x in np.arange(x0 + .6, x1, 3.2):
        p.box(x - .25, y, x + .25, y + h - .3, tint(tone, .55))
    p.box(x0, y + h - .35, x1, y + h, tone, edge=INK, ew=.07)
    for x in np.arange(x0, x1, .8):
        p.line([(x, y + h - .33), (x, y + h)], tint(tone, .6), .05)


PAINT = ['#b08a5e', '#8f6e4c', '#a59a86', '#7f8a8c', '#a8694a', '#c2a877', '#6f7c6a', '#94806a']


def window(p, x, y, w=2.4, h=4.2, lit=True, frame='#e6dcc4', fire=False):
    p.box(x - w / 2 - .25, y - .25, x + w / 2 + .25, y + h + .25, frame, edge=INK, ew=.10)
    p.box(x - w / 2, y, x + w / 2, y + h, '#ffb23e' if fire else GLOW if lit else '#232c40')
    p.line([(x, y), (x, y + h)], frame, .14)
    p.line([(x - w / 2, y + h / 2), (x + w / 2, y + h / 2)], frame, .14)


def boards(p, q, tone, step=.75):
    """Clapboards inside the outline q."""
    xs, ys = [a for a, _ in q], [b for _, b in q]
    p.poly(q, tone, edge=INK, ew=.18)
    with p.clip(q):
        for y in np.arange(min(ys), max(ys), step):
            p.line([(min(xs), y), (max(xs), y)], tint(tone, .72), .08, .9)
        p.poly([(min(xs), min(ys)), (min(xs) + (max(xs) - min(xs)) * .16, min(ys)), (min(xs) + (max(xs) - min(xs)) * .16, max(ys)), (min(xs), max(ys))], '#000000', .12)


def furniture(p, x0, x1, y, r, tall=8., home=True):
    """A lit room, at home or in an office."""
    w = x1 - x0
    tone = ('#b98a5c', '#8f7f66', '#a06a4c', '#7c8a7c', '#b59a62')[int(r.random() * 5)]
    p.box(x0, y, x1, y + tall, tint(tone, .78))
    p.box(x0, y, x1, y + 2.6, tint(tone, .55))
    p.lamp((x0 + x1) / 2, y + tall * .78, max(6, w * .7), (1, .80, .44), .62)
    k = r.random()
    if not home:
        if k < .5:                                               # shelves of records
            for q in range(3):
                p.box(x0 + 1, y + 2 + 2.3 * q, x0 + w * .42, y + 2.3 + 2.3 * q, '#6a4428')
                for m in np.arange(x0 + 1.2, x0 + w * .42 - .7, .75):
                    p.box(m, y + 2.3 + 2.3 * q, m + .55, y + 3.7 + 2.3 * q + .3 * math.sin(m * 9), ('#8a3b2f', '#3d5a6a', '#b08a3c', '#4f6a48')[int(m * 7) % 4])
        m = x0 + w * .70
        p.box(m - 2.8, y + 2.5, m + 2.8, y + 2.9, '#7a5030', edge=INK, ew=.07)
        p.box(m - 2.5, y, m - 1.2, y + 2.5, '#6a4428', edge=INK, ew=.06)
        p.box(m + 1.2, y, m + 2.5, y + 2.5, '#6a4428', edge=INK, ew=.06)
        p.box(m - .9, y + 2.9, m + .5, y + 3.1, '#f4ecd8', edge=INK, ew=.04)
        return
    if k < .34:
        p.box(x0 + 1, y + 1.2, x0 + 7, y + 2.0, '#efe7d4', edge=INK, ew=.08)
        p.box(x0 + .7, y, x0 + 1.1, y + 3.4, '#6a4428', edge=INK, ew=.06)
        p.box(x0 + 6.9, y, x0 + 7.3, y + 2.4, '#6a4428', edge=INK, ew=.06)
        p.box(x0 + 1.2, y + 2.0, x0 + 2.8, y + 2.6, '#ffffff', edge=INK, ew=.05, r=.2)
    elif k < .68:
        m = x0 + w * .5
        p.box(m - 2.4, y + 2.5, m + 2.4, y + 2.8, '#7a5030', edge=INK, ew=.07)
        for q in (-2, 2):
            p.line([(m + q, y), (m + q, y + 2.5)], '#7a5030', .25)
        p.box(m - .3, y + 2.8, m + .3, y + 3.7, '#ffe7a8', edge=INK, ew=.05)
    else:
        p.box(x1 - 3.6, y, x1 - 1.2, y + 3.2, '#33343a', edge=INK, ew=.08)
        p.box(x1 - 3.1, y + .8, x1 - 1.8, y + 1.9, '#ff9a30')
        p.line([(x1 - 2.4, y + 3.2), (x1 - 2.4, y + tall)], '#26272c', .5)


def house(p, x, w, floors, kind='skin', seed=1, tone=None, gable=True, y=0., lit=.7):
    """A balloon-frame house. kind: skin, inside, blaze (burning black bones), ruin."""
    r = np.random.default_rng(seed)
    tone = tone or PAINT[int(r.random() * len(PAINT))]
    fh, base = 9.2, 1.6
    top = y + base + fh * floors
    peak = top + (w * .42 if gable else 1.6)
    roof = [(x - 1.1, top - .4), (x + w / 2, peak + .7), (x + w + 1.1, top - .4), (x + w + .7, top - 1.1), (x + w / 2, peak - .5), (x - .7, top - 1.1)]
    wall = [(x, y + base), (x + w, y + base), (x + w, top), *([(x + w / 2, peak)] if gable else []), (x, top)]
    if kind == 'ruin':
        cx = x + w * (.3 + .4 * r.random())
        for q in range(int(5 + 9 * r.random())):
            p.box(cx - 1.3, y + q * 1.5, cx + 1.3, y + q * 1.5 + 1.4, tint('#8a4a38', .6 + .5 * r.random()), edge=INK, ew=.08)
        for a, b, c in r.random((9, 3)):
            p.line([(x + w * a, y), (x + w * a + 6 * (b - .5), y + 1 + 5 * c)], '#191412', .6)
        p.poly([(x - 1, y), (x + w * .3, y + 1.8), (x + w * .7, y + 1.1), (x + w + 1, y)], '#2a2422')
        return
    for q in np.arange(x + .5, x + w, max(3., w / 6)):               # short posts: the wind blows under the floor
        p.box(q, y, q + .6, y + base, '#3a2c20')
    if kind == 'skin':
        cx = x + w * (.22 if r.random() < .5 else .72)
        p.box(cx, top, cx + 2.2, peak + 4.2, '#8a4a38', edge=INK, ew=.14)
        boards(p, wall, tone)
        n = max(1, int(w // 7))
        for q in range(floors):
            for k in range(n):
                wx = x + w * (k + .5) / n
                if q == 0 and k == int(r.random() * n) and n > 1:
                    p.box(wx - 1.7, y + base, wx + 1.7, y + base + 7, '#5a3a26', edge=INK, ew=.12)
                    p.disc(wx + 1.1, y + base + 3.3, .2, '#d9b04a')
                else:
                    window(p, wx, y + base + q * fh + 2.6, 2.3, 4.2, r.random() < lit)
        if gable and w > 14:
            window(p, x + w / 2, top + .9, 1.8, 2.6, r.random() < lit * .6)
        p.poly(roof, '#4c4038', edge=INK, ew=.14)
    elif kind == 'inside':
        p.poly(wall, '#3a281c')
        with p.clip(wall):
            for q in range(floors):
                n = max(1, int(w // 13))
                for k in range(n):
                    furniture(p, x + w * k / n + .5, x + w * (k + 1) / n - .5, y + base + q * fh + .5, r, fh - .9)
            if gable:
                p.box(x, top, x + w, peak, '#4a3424')
                for q in np.arange(x, x + w, 2.0):
                    p.line([(q, top), (x + w / 2, peak)], '#7a5836', .22)
        for q in range(floors + 1):
            p.box(x, y + base + q * fh - .35, x + w, y + base + q * fh + .4, '#9a734a', edge=INK, ew=.07)
        for q in (x, x + w - .9):                                    # the hollow wall
            p.box(q, y + base, q + .9, top, '#1c120c', edge='#d9b27c', ew=.16)
        p.poly(roof, '#6a543c', edge=INK, ew=.14)
    elif kind == 'blaze':
        g = p.shade(0, y, 0, peak, [(0, '#fff0a8'), (.35, '#ffb52e'), (.75, '#f2621a'), (1, '#a82c10')])
        p.poly(wall, g)
        bone = '#1d0d0a'
        for q in np.arange(x + .3, x + w, 2.1):
            if r.random() < .82:
                b = (peak - abs(q - x - w / 2) / (w / 2) * (peak - top)) if gable else top
                p.line([(q, y + base), (q + .5 * (r.random() - .5), y + base + (b - y - base) * (.55 + .5 * r.random()))], bone, .42)
        for q in range(floors + 1):
            p.line([(x, y + base + q * fh), (x + w, y + base + q * fh + 1.2 * (r.random() - .5))], bone, .7)
        for q in range(floors):
            for k in range(max(1, int(w // 8))):
                if r.random() < .5:
                    wx = x + w * (k + .5) / max(1, int(w // 8))
                    p.box(wx - 2.9, y + base + q * fh + .6, wx + 2.9, y + base + q * fh + 8.2, bone, .92)
                    p.box(wx - 1.15, y + base + q * fh + 2.6, wx + 1.15, y + base + q * fh + 6.8, '#ffd45e')
        p.line([(x - .6, top - .6), (x + w * .30, top + (peak - top) * .6)], bone, .9)
        p.line([(x + w + .6, top - .6), (x + w / 2, peak)], bone, .9)
        p.line([(x, y + base), (x, top)], bone, .8)
        p.line([(x + w, y + base), (x + w, top)], bone, .8)


def plots(width, seed, low=12, high=24, tall=.5):
    r, x, out = np.random.default_rng(seed), 0., []
    while x < width - 12:
        w = min(r.uniform(low, high), width - x)
        out.append((x, w, 2 if r.random() < tall else 1, int(r.integers(1, 9999)), r.random() < .72))
        x += w + r.uniform(1.5, 5)
    return out


@functools.lru_cache(None)
def row(kind='skin', seed=1, tall=.5, width=240, ppf=8):
    """A street of wooden houses, 240 feet of it."""
    def paint(p):
        for x, w, n, s, g in plots(width, seed, tall=tall):
            house(p, x, w, n, kind, s, gable=g)
    return Art(-3, 0, width + 3, 40, ppf, paint)


def street(f, kind, x0=-240, n=3, seed=1, y=0., scale=1., tone=None, a=1., **k):
    for q in range(n):
        f.art(row(kind, seed + q % 3), x0 + 240 * scale * q, y, scale=scale, tone=tone, a=a, **k)


def flames(f, x0, x1, y=0., high=42, a=1., seed=1, size=9., dense=1.):
    """A burning front from x0 to x1, blown to the right."""
    n = int(cl((x1 - x0) / 300, .22, 1.5) * 110 * dense)
    f.fire((x0 + x1) / 2, y, n, high, x1 - x0, size, a, seed, .8)
    f.fire((x0 + x1) / 2 + 3, y, int(n * .9), high * .55, x1 - x0, size * .95, a, seed + 9, 1.1)
    f.fire((x0 + x1) / 2, y, int(n * .7), high * .28, x1 - x0, size * 1.1, a, seed + 17, 1.3)


def smoke(f, x0, x1, y, high=120, a=.34, seed=1, n=26, size=26, tone='#2a1a18', drift=90):
    f.puffs((x0 + x1) / 2, y, n, high, x1 - x0, size, tone, a, .13, drift=drift, seed=seed)


def embers(f, n=70, speed=1., seed=2, top=120, a=.95, size=2.6, colour=(1, .55, .16), up=.35, x0=None, x1=None, low=0.):
    """Sparks racing with the wind to the right, in world heights low..top."""
    x = f.s
    wide = W / f.z * 1.1
    for q, (a_, b, c, d) in enumerate(np.random.default_rng(seed).random((n, 4))):
        u = (a_ + f.t * speed * (.10 + .10 * c)) % 1
        wx = f.cx - wide / 2 + wide * u
        if x0 is not None and not x0 < wx < x1:
            continue
        sx, sy = f.px(wx, low + (top - low) * b + up * 30 * math.sin(u * 5 + d * 9) * (1 if f.z > 1 else 1 / f.z))
        k = .55 + .45 * math.sin(f.t * 14 + d * 40)
        r = size * (.5 + 1.1 * d)
        x.dot(sx, sy, r * 2.2, colour, .22 * a * k)
        x.dot(sx, sy, r, (1, .84, .45), a * k)


def add(p, on=True):
    """Light is added instead of painted over."""
    p.c.set_operator(C.OPERATOR_ADD if on else C.OPERATOR_OVER)


def devil(f, x, y, h, t, a=1., wide=.20, n=26, lean=.16, body=True):
    """A whirl of flame: rings that get wider with height, around a burning core."""
    if body:
        for k in range(8):
            u = k / 8
            f.fire(x + lean * h * u ** 2 + h * .022 * math.sin(t * 3 + u * 7), y + h * u, 15, h * .30, h * wide * (.5 + 1.6 * u), h * .10, a * (1 - .45 * u), 31 + k, 1.5)
    with f.world() as p:
        add(p)
        for k in range(n):
            u = (k + (t * 2.1) % 1) / n
            r = h * wide * (.22 + .9 * u ** 1.5)
            cx, cy = x + lean * h * u ** 2 + h * .022 * math.sin(t * 3 + u * 7), y + h * u
            an = t * 7 + k * 1.9
            glow = (1, mix(.72, .20, u), mix(.30, .03, u))
            for s, al in ((2.6, .16), (1, .62)):
                q = [(cx + r * math.cos(an + v), cy + r * .24 * math.sin(an + v)) for v in np.linspace(0, 2.4 + 1.6 * R[k][0], 14)]
                p.line(q, glow, h * .011 * s * (1 - .3 * u), al * a * (1 - .5 * u))
        add(p, False)


def plank(p, x, y, l=6., turn=0., hot=1., a=1.):
    """A burning board."""
    with p.at(x, y, turn):
        p.lamp(0, 0, l * 1.1, (1, .5, .12), .8 * hot * a)
        p.box(-l / 2, -l * .07, l / 2, l * .07, '#3a1a10', a, edge=INK, ew=l * .02)
        for k in range(5):
            p.disc(-l * .42 + l * .21 * k, l * .07, l * .09, ('#ffcf5a', '#ff8a24')[k % 2], .95 * a * hot)


# --- the O'Leary lot: street on the left, barn on the right -----------------------------------
FRONT, REAR, BARN = (0, 24), (24, 46), (66, 86)                  # cottage in front, cottage behind, barn 20 feet long
LOFT = 9.2


def cottage(p, cut=0., wet=0., t=0., night=True, party=False):
    """The double cottage seen from the side. cut opens the front (1), the back (2) or both (3)."""
    for (a, b), top, tone, seed, bit in ((FRONT, 12.2, '#b9946a', 3, 1), (REAR, 10.6, '#a8835c', 5, 2)):
        open_ = int(cut) & bit
        for q in np.arange(a + .4, b, 3.6):
            p.box(q, 0, q + .6, 1.5, '#3a2c20')
        wall = [(a, 1.5), (b, 1.5), (b, top), (a, top)]
        roof = [(a - 1.2, top - .5), (a + 2.4, top + 5.4), (b - 2.4, top + 5.4), (b + 1.2, top - .5)]
        cx = b - 6.5 if bit == 1 else b - 9
        p.box(cx, top + 3, cx + 2, top + 8.4, '#8a4a38', edge=INK, ew=.14)
        if open_:
            p.poly(wall, '#7c5a3c', edge=INK, ew=.18)
            p.box(a + .8, 1.9, b - .8, top, p.shade(0, 1.9, 0, top, [(0, '#8a5f38'), (1, '#c99258')]))
            for q in np.arange(a + 1.6, b - 1, 1.5):
                p.line([(q, 1.9), (q, top)], '#7a5230', .07, .8)
            p.box(a, 1.3, b, 1.95, '#a27a4c', edge=INK, ew=.08)
            p.poly(roof, '#5a4430', edge=INK, ew=.16)
            p.poly([(a + .6, top), (a + 3.4, top + 4.6), (b - 3.4, top + 4.6), (b - .6, top)], '#37271b')
            p.box(a, top - .2, b, top + .35, '#a27a4c', edge=INK, ew=.08)
        else:
            boards(p, wall, tone)
            for k, q in enumerate((a + 5, a + 11.5, b - 5)):
                if bit == 1 and k == 0:
                    p.box(q - 1.6, 1.5, q + 1.6, 8.3, '#5a3a26', edge=INK, ew=.12)
                    p.disc(q + 1, 4.7, .2, '#d9b04a')
                else:
                    window(p, q, 4.2, 2.3, 4., night and bit == 1)
            p.poly(roof, '#5a4c40', edge=INK, ew=.16)
            with p.clip(roof):
                for y in np.arange(top, top + 6, .9):
                    p.line([(a - 2, y), (b + 2, y)], '#3d332b', .08)
                    for q in np.arange(a - 2 + (y * 7 % 1.4), b + 2, 1.6):
                        p.line([(q, y), (q, y + .9)], '#3d332b', .06)
            if wet > 0:
                for q, (u, v, w_, z) in enumerate(R[:40]):
                    yy = top + 4.6 - ((v + t * .25) % 1) * (top + 2)
                    p.line([(a + (b - a) * u, yy), (a + (b - a) * u, yy - .9)], '#a9e2ff', .13, .75 * wet)
                p.poly(wall, '#4aa8d8', .16 * wet)
                p.poly(roof, '#4aa8d8', .20 * wet)


def barn(p, cut=True, hay=True, glow=0.):
    a, b = BARN
    wall = [(a, 0), (b, 0), (b, 15.2), ((a + b) / 2, 20.4), (a, 15.2)]
    if not cut:
        boards(p, wall, '#7d5638', 1.1)
        p.box(a + 6, 0, a + 14, 8.6, '#5f3f28', edge=INK, ew=.16)
        p.line([(a + 6, 0), (a + 14, 8.6)], '#8a6442', .5)
        p.line([(a + 14, 0), (a + 6, 8.6)], '#8a6442', .5)
        p.box(a + 8, 10.4, a + 12, 14.4, '#3a281c' if glow <= 0 else '#ffb23e', edge=INK, ew=.14)
    else:
        p.poly(wall, '#5f432c', edge=INK, ew=.2)
        with p.clip(wall):
            for q in np.arange(a, b, 1.1):
                p.line([(q, 0), (q, 21)], '#4a3322', .09)
            p.box(a, 0, b, 1.0, '#8a6a3c')
            if hay:
                for q, (u, v, w_, z) in enumerate(R[:150]):
                    x, y = a + 1.2 + 17.6 * u, LOFT + .3 + 6.6 * v * (1 - .5 * abs(u - .5))
                    an = (w_ - .5) * 2.2
                    p.line([(x, y), (x + 2.1 * math.cos(an), y + 2.1 * math.sin(an))], ('#e6c05a', '#c99a34', '#f3d987', '#a87c28')[q % 4], .34)
            p.box(a, LOFT - .5, b, LOFT + .2, '#9a734a', edge=INK, ew=.1)
            for q in (a + .4, a + 9.8, b - 1.1):
                p.box(q, 0, q + .7, LOFT, '#8a6442', edge=INK, ew=.08)
    roof = [(a - 1.4, 14.5), ((a + b) / 2, 21.2), (b + 1.4, 14.5), (b + 1, 13.7), ((a + b) / 2, 19.9), (a - 1, 13.7)]
    p.poly(roof, '#4c3a2c', edge=INK, ew=.16)


def fence(p, x0, x1, y=0., h=5.6):
    for k, x in enumerate(np.arange(x0, x1, .95)):
        p.box(x, y, x + .85, y + h + .25 * math.sin(k * 2.3), tint('#8a6a4a', .8 + .25 * (k % 3) / 2), edge=INK, ew=.05)


def herd(p, t=0., calf=True, horse_=True, n=5):
    """Who lives in the barn."""
    a, b = BARN
    spots = [(a + 4.6, .9, 1, '#f1e7d6', '#6a3c26'), (a + 11.8, .9, -1, '#c98a5a', '#8a5230'), (a + 16.6, .8, -1, '#e9dcc6', '#2f2622'), (a + 8.6, .2, 1, '#8a5a3c', '#5f3a26'), (a + 14.4, .2, 1, '#f3ead9', '#8a4a2c')]
    for k, (x, y, face, tone, spot) in enumerate(spots[:n]):
        cow(p, x, y + .9, .92, face, tone, spot, t=t + k, nod=4 * math.sin(t * .9 + k * 2))


def lot(p, cut=0, barn_cut=False, t=0., wet=0., night=True, burned=False):
    fence(p, 47, 65)
    if not burned:
        barn(p, barn_cut)
    else:
        a, b = BARN
        p.poly([(a - 3, 0), (a + 3, 2.6), (a + 9, 1.4), (a + 15, 3.1), (b + 3, 0)], '#231c1a', edge=INK, ew=.1)
        for u, v, w_, z in R[:16]:
            x = a + (b - a) * u
            p.line([(x, .5), (x + 8 * (v - .5), 2 + 7 * w_)], '#15100f', .55)
    cottage(p, cut, wet, t, night)
    walk(p, -12, -.6)


@functools.lru_cache(None)
def place(kind='night'):
    """The lot as a still picture: night, party (front open), beds (back open), open (barn too), burned."""
    spec = dict(night=dict(), front=dict(cut=1), back=dict(cut=2), both=dict(cut=3), open=dict(cut=3, barn_cut=True), barn=dict(barn_cut=True), burned=dict(burned=True, night=False), day=dict(night=False))[kind]

    def paint(p):
        lot(p, **spec)
    return Art(-14, 0, 92, 24, 20, paint)


def bed(p, x, y, l=6.4, heads=1, face=1, blanket='#6d7f9a', t=0.):
    with p.at(x, y, 0, 1, sx=face):
        p.box(0, 0, .35, 3.4, '#6a4428', edge=INK, ew=.07)
        p.box(l, 0, l + .35, 2.3, '#6a4428', edge=INK, ew=.07)
        p.box(.3, 1.0, l, 1.6, '#e9dfc8', edge=INK, ew=.07)
        p.box(.4, 1.6, 1.9, 2.3, '#ffffff', edge=INK, ew=.06, r=.25)
        for k in range(heads):
            p.disc(1.3 + .05 * k, 2.35 + .5 * k, .44, SKIN[0], edge=INK, ew=.07)
            p.poly([(.85 + .05 * k, 2.4 + .5 * k), (1.1 + .05 * k, 2.85 + .5 * k), (1.65 + .05 * k, 2.72 + .5 * k), (1.5, 2.45 + .5 * k)], HAIR[(k + int(x)) % 4])
        b = .10 * math.sin(t * 1.7 + x)
        p.poly([(1.9, 1.5), (l, 1.5), (l, 2.2), (4.2, 3.0 + b + .3 * (heads > 1)), (2.2, 2.9 + b + .3 * (heads > 1))], blanket, edge=INK, ew=.08)


# --- downtown ------------------------------------------------------------------------------------
STONE = ['#c9b79a', '#b9a78c', '#d4c6ab', '#a9a294', '#bfa184', '#cdbfa6']


def palace(p, x, w, n, kind='skin', seed=1, y=0., lit=.6, mark=0.):
    """A grand stone front of n floors with a wooden cornice and a tar roof. mark paints the parts that burn."""
    r = np.random.default_rng(seed)
    tone, fh = STONE[int(r.random() * len(STONE))], 13.
    top = y + 2 + n * fh
    if kind == 'blaze':
        p.box(x, y, x + w, top, p.shade(0, y, 0, top, [(0, '#ffe79a'), (.5, '#ff9a26'), (1, '#d2451a')]))
        bone = '#26130e'
        cols = max(2, int(w // 9))
        for k in range(cols + 1):
            p.box(x + w * k / cols - 1.9, y, x + w * k / cols + 1.9, top - 9 * r.random(), bone)
        for q in range(n + 1):
            p.box(x, y + 2 + q * fh - 2.6, x + w, y + 2 + q * fh + 1.6, bone)
        return
    if kind == 'ruin':
        cols, tone = max(2, int(w // 9)), '#8d8378'
        for k in range(cols + 1):
            h = (top - y) * (.25 + .7 * r.random())
            p.box(x + w * k / cols - 1.9, y, x + w * k / cols + 1.9, y + h, tint(tone, .7 + .4 * r.random()), edge=INK, ew=.14)
        for q in range(1, n):
            if r.random() < .6:
                p.box(x, y + 2 + q * fh - 2, x + w * (.4 + .5 * r.random()), y + 2 + q * fh, tint(tone, .75), edge=INK, ew=.12)
        p.poly([(x - 2, y), (x + w * .3, y + 5), (x + w * .6, y + 3), (x + w + 2, y)], '#6a625a', edge=INK, ew=.14)
        return
    g = p.shade(x, 0, x + w, 0, [(0, tint(tone, .78)), (.25, tone), (1, tint(tone, .86))])
    p.box(x, y, x + w, top, g, edge=INK, ew=.22)
    cols = max(2, int(w // 8))
    if kind == 'inside':
        p.box(x + 1, y + 1, x + w - 1, top - 1, '#2e211a')
        p.c.save()
        p.c.rectangle(x + .6, y + 1, w - 1.2, top - y - 1)
        p.c.clip()
        for q in range(n):
            m = max(1, int(w // 20))
            for k in range(m):
                a, b, yy = x + 1.2 + (w - 2.4) * k / m, x + 1.2 + (w - 2.4) * (k + 1) / m, y + 2 + q * fh
                furniture(p, a + .4, b - .4, yy + .5, r, fh - 1.4, False)
            p.box(x + .6, y + 2 + q * fh - .5, x + w - .6, y + 2 + q * fh + .5, '#a67c4e', edge=INK, ew=.08)
            for k in np.arange(x + 1, x + w - 1, 2.4):
                p.box(k, y + 2 + q * fh - 1.3, k + .8, y + 2 + q * fh - .5, '#7a5632')
        p.c.restore()
    else:
        for q in range(n):
            yy = y + 2 + q * fh
            p.line([(x, yy - .3), (x + w, yy - .3)], tint(tone, .68), .5)
            for k in range(cols):
                wx = x + w * (k + .5) / cols
                on = r.random() < lit
                if q == 0:
                    p.box(wx - 2.9, yy, wx + 2.9, yy + 9.4, GLOW if on else '#2b3040', edge='#4a3a2c', ew=.5)
                else:
                    p.box(wx - 2.1, yy + 2, wx + 2.1, yy + 8.4, tint(tone, 1.12), edge=INK, ew=.1)
                    p.disc(wx, yy + 8.4, 2.1, tint(tone, 1.12), edge=INK, ew=.1)
                    p.box(wx - 1.5, yy + 2.5, wx + 1.5, yy + 8.4, GLOW if on else '#28304a')
                    p.disc(wx, yy + 8.4, 1.5, GLOW if on else '#28304a')
    wood = '#b5763c' if mark else tint(tone, .8)
    p.box(x - 1.6, top, x + w + 1.6, top + 3.2, wood, edge=INK, ew=.2)
    for k in np.arange(x - .8, x + w + .6, 2.4):
        p.box(k, top - 1.4, k + 1, top, wood, edge=INK, ew=.1)
    p.box(x - 2.4, top + 3.2, x + w + 2.4, top + 4.6, wood, edge=INK, ew=.16)
    p.box(x + .8, top + 4.6, x + w - .8, top + 6, '#15131a', edge=INK, ew=.12)


def blocks(width, seed):
    r, x, out = np.random.default_rng(seed + 77), 0., []
    while x < width - 26:
        w = min(r.uniform(34, 58), width - x)
        out.append((x, w, int(r.integers(3, 6)), int(r.integers(1, 9999))))
        x += w + (r.uniform(8, 16) if r.random() < .35 else .6)
    return out


@functools.lru_cache(None)
def downtown(kind='skin', seed=1, width=420, ppf=5, mark=0, lit=.6):
    def paint(p):
        for x, w, n, s in blocks(width, seed):
            palace(p, x, w, n, kind, s, mark=mark, lit=lit)
    return Art(-4, 0, width + 4, 78, ppf, paint)


# --- the courthouse: 200 feet wide, balcony 120 feet up -----------------------------------------
HALL = (-100, 100)
BELL, BALCONY = 92, 120


def _dome(p, cut=False):
    for a, b, h0, h1 in ((-17, 17, 62, 80), (-13, 13, 80, 104), (-9.5, 9.5, 104, 119)):
        if cut:
            p.box(a, h0, b, h1, '#4a3a2e', edge=INK, ew=.3)
            p.box(a + 1.2, h0 + .6, b - 1.2, h1 - .4, '#2a201b')
        else:
            p.box(a, h0, b, h1, p.shade(a, 0, b, 0, [(0, '#9a8a72'), (.3, '#d9cbb0'), (1, '#a3937a')]), edge=INK, ew=.3)
            n = 3 if b > 12 else 2
            for k in range(n):
                x = a + (b - a) * (k + .5) / n
                p.box(x - 2, h0 + 4, x + 2, h1 - 5, '#2b3040', edge=INK, ew=.16)
                p.disc(x, h1 - 5, 2, '#2b3040', edge=INK, ew=.16)
        p.box(a - 1.6, h1 - 1.4, b + 1.6, h1, '#b5a58a', edge=INK, ew=.2)
    p.box(-13.5, 119, 13.5, 120, '#8f7a5a', edge=INK, ew=.2)            # the watchman's walk
    for x in np.arange(-13, 13.5, 2.6):
        p.line([(x, 120), (x, 123)], '#d9cbb0', .24)
    p.line([(-13.2, 123), (13.2, 123)], '#d9cbb0', .34)
    if cut:
        p.box(-6, 120, 6, 131, '#4a3a2e', edge=INK, ew=.25)
        p.box(-5.2, 120.3, 5.2, 130.5, '#6a4f38')
    else:
        p.box(-6, 120, 6, 131, '#c9b99c', edge=INK, ew=.25)
        p.box(-1.6, 120, 1.6, 127.5, '#4a3a2c', edge=INK, ew=.15)
    dome = [(-7.4, 131)] + [(-7 * math.cos(u), 131 + 11.5 * math.sin(u)) for u in np.linspace(0, math.pi, 22)] + [(7.4, 131)]
    p.poly(dome, '#6f8f84', edge=INK, ew=.25)
    p.line([(0, 142), (0, 156)], '#d9d2c4', .5)


def courthouse(p, kind='skin', tower=True):
    """kind: skin or inside."""
    a, b = HALL
    if kind == 'inside':
        p.box(a, 0, b, 60, '#8f8272', edge=INK, ew=.5)
        p.box(a + 2.4, 1, b - 2.4, 58, '#241a15')
        r = np.random.default_rng(12)
        # basement: the jail
        p.c.save()
        p.c.rectangle(a + 2.4, 1, b - a - 4.8, 57)
        p.c.clip()
        p.box(a + 2.4, 1, b - 2.4, 12.4, '#4b4744')
        for x in np.arange(a + 4, b - 6, 14):
            if -18 < x + 7 < 18:
                continue
            p.box(x, 1, x + 12.6, 11.6, '#35322f', edge='#6a655f', ew=.4)
            p.box(x + .8, 1.4, x + 7, 2.6, '#7a6a52')
            p.lamp(x + 6, 9, 9, (1, .8, .5), .28)
        for q, h in ((12.4, 14.6), (28, 14.6), (43.6, 14)):
            m = 7
            for k in range(m):
                x0, x1 = a + 2.4 + (b - a - 4.8) * k / m, a + 2.4 + (b - a - 4.8) * (k + 1) / m
                furniture(p, x0 + .6, x1 - .6, q + .6, r, h - .8, False)
            p.box(a + 1, q - .6, b - 1, q + .6, '#a67c4e', edge=INK, ew=.14)
        p.c.restore()
        p.box(-17, 1, 17, 60, '#30241d', edge='#8a765e', ew=.6)         # the stair hall under the tower
        for q in range(5):
            y0, y1 = 1 + q * 11.8, 1 + (q + 1) * 11.8
            s = 1 if q % 2 else -1
            p.line([(-13 * s, y0), (13 * s, y1)], '#c9a06a', 1.3)
        p.box(a - 1, 58, b + 1, 62, '#b5a58a', edge=INK, ew=.3)
    else:
        tones = [(0, '#8f8068'), (.2, '#d2c3a6'), (1, '#a5967c')]
        p.box(a, 0, b, 60, p.shade(a, 0, b, 0, tones), edge=INK, ew=.5)
        for x0, x1 in ((a - 2, a + 34), (b - 34, b + 2), (-26, 26)):
            p.box(x0, 0, x1, 62, p.shade(x0, 0, x1, 0, tones), edge=INK, ew=.45)
        for q, h in ((3, 7), (16, 9), (31, 9), (46, 8)):
            for x in np.arange(a + 5, b, 11.2):
                p.box(x - 2.2, q, x + 2.2, q + h, GLOW if (x * 7 + q) % 5 < 2.2 else '#2b3040', edge='#efe4cc', ew=.55)
        p.box(a - 4, 11.6, b + 4, 13, '#b5a58a', edge=INK, ew=.2)
        p.box(a - 4, 59, b + 4, 63, '#b9a98d', edge=INK, ew=.3)
        p.poly([(-28, 63), (0, 74), (28, 63)], '#c9b99c', edge=INK, ew=.3)
        for x in (-20, -12, -4, 4, 12, 20):
            p.box(x - 1.3, 13, x + 1.3, 59, '#e0d3b8', edge=INK, ew=.2)
        for q in range(6):
            p.box(-16 - q, 11.5 - 2 * q - 2, 16 + q, 11.5 - 2 * q, '#c9bda5', edge=INK, ew=.14)
    if tower:
        _dome(p, kind == 'inside')


@functools.lru_cache(None)
def court(kind='skin'):
    return Art(-108, 0, 108, 158, 11, lambda p: courthouse(p, kind))


def bell(p, x, y, s=1., turn=0., hot=0.):
    """Ten thousand pounds of bronze, about six feet across at s = 1."""
    with p.at(x, y, turn, s):
        g = p.shade(-3.4, 0, 3.4, 0, [(0, '#6a4416'), (.3, '#ffd988'), (.6, '#c9913a'), (1, '#5a3812')])
        p.line([(0, -4.6), (0, -6.0)], INK, .5)
        p.disc(0, -6.1, .55, '#8a6220', edge=INK, ew=.1)
        p.poly([(-1.5, 0), (1.5, 0), (2.0, -1.8), (2.4, -3.6), (3.4, -5.2), (-3.4, -5.2), (-2.4, -3.6), (-2.0, -1.8)], g, edge=INK, ew=.16)
        p.box(-3.5, -5.6, 3.5, -5.0, '#d9a640', edge=INK, ew=.12)
        p.box(-.5, 0, .5, .9, '#8a6220', edge=INK, ew=.1)
        if hot:
            p.lamp(0, -3, 7, (1, .4, .1), .5 * hot)


# --- the waterworks: tower on the left, engine house on the right ------------------------------------
TOWER_X, HOUSE = -70, (0, 142)
RIDGE = 50


def standpipe(p, cut=True):
    x = TOWER_X
    lime = lambda a, b: p.shade(a, 0, b, 0, [(0, '#a8966c'), (.3, '#ecdcae'), (1, '#b3a176')])
    for w, y0, y1 in ((40, 0, 22), (34, 22, 40), (28, 40, 58)):
        p.box(x - w / 2, y0, x + w / 2, y1, lime(x - w / 2, x + w / 2), edge=INK, ew=.3)
        for k in np.arange(x - w / 2, x + w / 2 - 1, 4):
            p.box(k, y1, k + 2.2, y1 + 2.6, '#d9c898', edge=INK, ew=.14)
        for s in (-1, 1):                                                # little corner towers
            p.box(x + s * w / 2 - 2, y0, x + s * w / 2 + 2, y1 + 6, lime(x + s * w / 2 - 2, x + s * w / 2 + 2), edge=INK, ew=.18)
            p.poly([(x + s * w / 2 - 2.6, y1 + 6), (x + s * w / 2, y1 + 11), (x + s * w / 2 + 2.6, y1 + 6)], '#d9c898', edge=INK, ew=.16)
    shaft = [(x - 7.5, 58), (x + 7.5, 58), (x + 6.4, 136), (x - 6.4, 136)]
    p.poly(shaft, lime(x - 7.5, x + 7.5), edge=INK, ew=.3)
    for y in (70, 90, 110):
        p.box(x - 1, y, x + 1, y + 7, '#3a3a3c', edge=INK, ew=.14)
    p.box(x - 9, 136, x + 9, 139, '#e3d3a4', edge=INK, ew=.25)
    for k in np.arange(x - 9, x + 8, 3.4):
        p.box(k, 139, k + 1.9, 141, '#e3d3a4', edge=INK, ew=.12)
    p.poly([(x - 5.4, 141), (x - 4.6, 148), (x, 154), (x + 4.6, 148), (x + 5.4, 141)], '#7fa394', edge=INK, ew=.25)
    for q in (x - 11, x + 11):
        p.box(q - 2, 4, q + 2, 15, '#3a2c22', edge=INK, ew=.2)
    if cut:
        p.poly([(x - 4.4, 0), (x + 4.4, 0), (x + 3.8, 138), (x - 3.8, 138)], '#2a211b', edge='#e9d9a8', ew=.4)
        p.box(x - 1.5, 0, x + 1.5, 138, p.shade(x - 1.5, 0, x + 1.5, 0, [(0, '#1f6f9c'), (.4, '#8fe0ff'), (1, '#1f6f9c')]), edge=INK, ew=.2)


def pumphouse(p, cut=True, roof=1., fallen=0.):
    a, b = HOUSE
    lime = p.shade(a, 0, b, 0, [(0, '#b09e72'), (.2, '#e6d6a6'), (1, '#b8a67a')])
    p.box(a + 118, 30, a + 130, 131, p.shade(a + 118, 0, a + 130, 0, [(0, '#8a7a56'), (.35, '#e0d0a0'), (1, '#948460')]), edge=INK, ew=.3)
    p.box(a + 116, 126, a + 132, 131, '#e3d3a4', edge=INK, ew=.25)
    p.box(a, -14 if cut else 0, b, 38, lime, edge=INK, ew=.4)
    if cut:
        p.box(a + 3, -12, b - 3, 37, p.shade(0, -12, 0, 37, [(0, '#3b3029'), (1, '#6a5742')]))
        for x in np.arange(a + 12, b - 8, 22):
            p.box(x - 3, 14, x + 3, 30, '#27324e', edge='#d9c898', ew=.5)
            p.disc(x, 30, 3, '#27324e', edge='#d9c898', ew=.5)
        p.box(a + 1, -.8, b - 1, .6, '#a67c4e', edge=INK, ew=.14)
        for x in (a + 26, a + 71, a + 112):
            p.lamp(x, 30, 26, (1, .82, .5), .45)
    else:
        for x in np.arange(a + 12, b - 6, 16.5):
            p.box(x - 3.2, 5, x + 3.2, 25, '#39465e', edge='#f0e3bc', ew=.7)
            p.disc(x, 25, 3.2, '#39465e', edge='#f0e3bc', ew=.7)
        for k in np.arange(a, b - 2, 6):
            p.box(k, 38, k + 3.4, 41.5, '#e3d3a4', edge=INK, ew=.16)
    for q in (a, b):
        p.box(q - 4, 0, q + 4, 46, '#d9c998', edge=INK, ew=.3)
        p.box(q - 5, 44, q + 5, 48, '#e9dbb0', edge=INK, ew=.2)
    if roof > 0:
        timber_roof(p, cut, roof)


def timber_roof(p, cut=True, a=1., dy=0., hot=0.):
    x0, x1 = HOUSE
    if cut:
        tone = '#c98a4a' if not hot else '#2a1510'
        for x in np.arange(x0 + 6, x1 - 2, 9):
            k = min(1, min(x - x0, x1 - x) / 26)
            p.line([(x, 38 + dy), (x, 38 + 11 * k + dy)], tone, .8, a)
            p.line([(x, 38 + 11 * k + dy), (x + 8, 38 + dy)], tone, .55, a)
        p.box(x0 + 2, 36.8 + dy, x1 - 2, 38.6 + dy, tone, a, edge=INK, ew=.2)
    q = [(x0 - 3, 38 + dy), (x0 + 27, RIDGE + dy), (x1 - 27, RIDGE + dy), (x1 + 3, 38 + dy)]
    if cut:
        p.line(q, INK, 2.4, a)
        p.line(q, '#c98a4a' if not hot else '#3a1a10', 1.7, a)
    else:
        p.poly(q, '#6a5f58', a, edge=INK, ew=.3)


def pump(p, x, t=0., run=1., broken=0.):
    """One of the big steam engines: flywheel, rocking beam, cylinder."""
    a = t * 2.4
    v = math.sin(a) * run
    wheel(p, x + 13, 9.5, 9.2, -a * run, '#7c2f28', 8)
    p.box(x - 1.3, .5, x + 1.3, 19, '#6f7680', edge=INK, ew=.25)
    with p.at(x, 20, 9 * v - 14 * broken):
        p.poly([(-15, -.8), (0, -2), (15, -.8), (15, .8), (0, 2), (-15, .8)], '#8f97a3', edge=INK, ew=.25)
        p.disc(0, 0, 1.1, '#d9b04a', edge=INK, ew=.15)
    lx, ly = x - 14.6, 20 - 14.6 * math.sin(math.radians(9 * v))
    brass = p.shade(x - 18, 0, x - 11, 0, [(0, '#7a5218'), (.35, '#ffdf94'), (1, '#8a5f1e')])
    p.line([(lx, ly), (lx, 10)], '#e9edf2', .8)
    p.box(x - 18.4, .5, x - 11, 11.6, brass, edge=INK, ew=.25)
    for y in (2.4, 9.6):
        p.box(x - 19, y, x - 10.4, y + 1, '#8a5f1e', edge=INK, ew=.1)
    k = math.radians(9 * v)
    p.line([(x + 14.6, 20 + 14.6 * math.sin(k)), (x + 13 + 5.6 * math.cos(-a * run), 9.5 + 5.6 * math.sin(-a * run))], '#c9ced6', .8)
    p.box(x - 16.4, -12, x - 13, .5, '#4a6a80', edge=INK, ew=.15)


@functools.lru_cache(None)
def works(kind='skin'):
    """skin, inside (without the engines, which move), open (roof gone)."""
    def paint(p):
        standpipe(p, kind != 'skin')
        pumphouse(p, kind != 'skin', 0. if kind == 'open' else 1.)
    return Art(-96, -16, 152, 158, 8, paint)


# --- gasworks -----------------------------------------------------------------------------------------
def gasholder(p, x, y=0., w=90, h=52, up=1., boom=0.):
    """A tank of gas that rises and sinks in its iron frame."""
    for k in range(7):
        q = x - w / 2 + w * k / 6
        p.line([(q, y), (q, y + h + 14)], '#5a6070', 1.1)
    for yy in (h * .5, h + 13):
        p.line([(x - w / 2, y + yy), (x + w / 2, y + yy)], '#5a6070', .9)
    g = p.shade(x - w / 2, 0, x + w / 2, 0, [(0, '#3a4250'), (.3, '#8c97a8'), (.7, '#5f6a7c'), (1, '#2c333f')])
    top = y + h * .55 * up + h * .35
    p.box(x - w / 2 + 2, y, x + w / 2 - 2, top, g, edge=INK, ew=.4)
    p.poly([(x - w / 2 + 2, top)] + [(x + (w / 2 - 2) * math.cos(u), top + 7 * math.sin(u)) for u in np.linspace(math.pi, 0, 24)], '#76829a', edge=INK, ew=.4)
    for yy in np.arange(y + 8, top, 9):
        p.line([(x - w / 2 + 2, yy), (x + w / 2 - 2, yy)], '#2c333f', .35)
    if boom:
        p.lamp(x, y + h * .6, w * boom, (1, .8, .4), .9)


def streetlamp(p, x, y=0., on=1.):
    p.line([(x, y), (x, y + 10)], INK, .75)
    p.line([(x, y), (x, y + 10)], '#3d4a48', .45)
    if on > 0:
        p.lamp(x, y + 11.4, 13, (1, .84, .5), .62 * on)
    p.poly([(x - .7, y + 10), (x + .7, y + 10), (x + 1.2, y + 12.4), (x - 1.2, y + 12.4)], mixc('#39404a', '#ffeaa8', on), edge=INK, ew=.16)
    p.poly([(x - 1.5, y + 12.4), (x + 1.5, y + 12.4), (x, y + 13.6)], '#3d4a48', edge=INK, ew=.14)


def mixc(a, b, u):
    return tuple(mix(x, y, cl(u)) for x, y in zip(col(a)[:3], col(b)[:3]))


# --- river, bridge, ships ----------------------------------------------------------------------------
def water(f, x0, x1, top=-6., deep=-26., hot=0., bed=True, t=None):
    """The river, cut open, with what it mirrors."""
    t = f.t if t is None else t
    with f.world() as p:
        if bed:
            p.poly([(x0 - 2, 2), (x0, top), (x0 + 8, deep + 4), (x0 + 24, deep), (x1 - 24, deep), (x1 - 8, deep + 4), (x1, top), (x1 + 2, 2)], '#1a1512')
        q = [(x, top + .5 * math.sin(x * .16 + t * 1.6) + .3 * math.sin(x * .41 - t * 2.3)) for x in np.linspace(x0, x1, 60)]
        g = p.shade(0, top, 0, deep, [(0, mixc('#2f6a8c', '#d2602a', .55 * hot)), (.35, mixc('#174a6a', '#5a2a22', .5 * hot)), (1, '#0b2436')])
        p.poly(q + [(x1 - 8, deep + 4), (x1 - 24, deep), (x0 + 24, deep), (x0 + 8, deep + 4)], g)
        p.line(q, mixc('#a9dcf2', '#ffb36a', hot), .5, .9)
        for a, b, c, d in R[:44]:
            x = x0 + 6 + (x1 - x0 - 12) * a
            y = top - 1.5 - (top - deep) * .5 * b
            p.line([(x, y), (x + 5 + 7 * c, y)], mixc('#9fd2ea', '#ff9a4a', hot), .28, .25 + .3 * (.5 + .5 * math.sin(t * 2 + d * 9)))


def schooner(p, x, y=-6., s=1., face=1, burn=0., t=0.):
    with p.at(x, y + .4 * math.sin(t * 1.3 + x), .8 * math.sin(t * .9 + x), s, sx=s * face):
        for m, h in ((-18, 62), (12, 68)):
            p.line([(m, 4), (m, h)], INK, 1.4)
            p.line([(m, 4), (m, h)], '#8a6642', .9)
            p.line([(m, 12), (m - 20, 11)], '#8a6642', .6)
            p.line([(m, 50), (m - 15, 56)], '#8a6642', .5)
            p.line([(m, 14), (m - 18, 14.5)], '#d9ccb0', 1.8)
            p.line([(m, h), (-40, 8)], '#3a332c', .16)
            p.line([(m, h), (40, 9)], '#3a332c', .16)
        p.line([(36, 8), (56, 14)], '#8a6642', .7)
        p.poly([(-42, 8), (-38, -4), (32, -5), (44, 9), (0, 5.5)], '#4a3a30', edge=INK, ew=.3)
        p.line([(-41, 6), (0, 3.6), (43, 7)], '#d9ccb0', .6)
        p.box(-30, 6, -20, 10.5, '#b9a684', edge=INK, ew=.2)


def truss(p, x0, x1, y=3., h=15, hot=0., deck=2.):
    """A swing bridge of wood and iron, seen from the side."""
    tone = mixc('#7a5a3c', '#26110c', hot)
    n = 10
    d = (x1 - x0) / n
    for k in range(n + 1):
        x = x0 + k * d
        p.line([(x, y), (x, y + h)], INK, 1.3)
        p.line([(x, y), (x, y + h)], tone, .9)
        if k < n:
            p.line([(x, y if k % 2 else y + h), (x + d, y + h if k % 2 else y)], tone, .8)
    for q in (y, y + h):
        p.line([(x0, q), (x1, q)], INK, 2.0)
        p.line([(x0, q), (x1, q)], tone, 1.5)
    m = (x0 + x1) / 2
    p.box(m - 9, -26, m + 9, y, '#7d7468', edge=INK, ew=.4)
    for q in range(5):
        p.line([(m - 9, -24 + q * 5), (m + 9, -24 + q * 5)], '#4f483f', .3)


# --- the map, hundreds of feet from the courthouse ---------------------------------------------------------
SOUTH = [(-24, 13), (-21, 4), (-20, -12), (-19, -28), (-15, -42), (-11, -54), (-15, -66), (-26, -78), (-42, -92), (-62, -108), (-90, -130)]
NORTH = [(-24, 13), (-32, 26), (-40, 40), (-45, 58), (-58, 78), (-70, 100), (-82, 128), (-96, 170)]
MAIN = [(-24, 13), (-10, 14), (6, 14), (20, 15), (34, 16)]
SHORE = [(30, -190), (24, -140), (20, -100), (17, -60), (16, -20), (17, 6), (30, 12), (32, 19), (24, 30), (20, 46), (15, 66), (8, 84), (3, 100), (-3, 124), (-9, 150), (-16, 180), (-24, 230)]
PLACE = dict(barn=(-30, -55), court=(0, 0), box=(-46, -88), works=(13, 46), lake=(40, 30), end=(-13, 152), gas=(-15, -18), tunnel=(-5, 14))
SCALE = 3                                                          # pixels of the burn plate per hundred feet
MX0, MY0, MX1, MY1 = -330, -170, 330, 240


@functools.lru_cache(None)
def chart(labels=False):
    def paint(p):
        p.box(MX0, MY0, MX1, MY1, '#d9c79c')
        lake = [(MX1 + 9, MY0 - 9)] + SHORE + [(MX1 + 9, MY1 + 9)]
        core = [(-118, -116), (-96, 128), (-40, 166), (-14, 160), (3, 100), (20, 46), (32, 16), (17, 4), (17, -60), (22, -116)]
        p.poly(core, '#cdb583')
        with p.clip(core):                                          # the blocks of the city
            for x in np.arange(-120, 34, 4.4):
                for y in np.arange(-118, 166, 6.6):
                    h = abs(math.sin(x * 12.9 + y * 78.2)) * 437 % 1
                    p.box(x + .45, y + .5, x + 3.95, y + 6.1, ('#a67c4a', '#b58a55', '#9a7042', '#b9945f')[int(h * 4)], .95)
        for r_ in (SOUTH, NORTH, MAIN):
            p.line(r_, '#3f6f86', 6.0)
            p.line(r_, '#7fb9d2', 4.4)
        p.poly(lake, '#7fb9d2', edge='#3f6f86', ew=1.2)
        for a, b, c, d in R[:260]:
            x, y = 34 + 290 * a, MY0 + (MY1 - MY0) * b
            p.line([(x, y), (x + 4 + 4 * c, y)], '#a9d6e8', .5)
        for k, r_ in enumerate((SOUTH[1:5], NORTH[1:5], MAIN[1:4])):   # bridges
            for (x0, y0), (x1, y1) in zip(r_, r_[1:]):
                x, y = (x0 + x1) / 2, (y0 + y1) / 2
                an = math.atan2(y1 - y0, x1 - x0) + math.pi / 2
                p.line([(x - 3.4 * math.cos(an), y - 3.4 * math.sin(an)), (x + 3.4 * math.cos(an), y + 3.4 * math.sin(an))], '#6a4a2c', 1.2)
    return Art(MX0, MY0, MX1, MY1, 5, paint, grain=.045, seed=4)


@functools.lru_cache(None)
def burnt():
    """When each spot caught fire, in minutes after nine in the evening. Simplified from the accounts."""
    h, w = (MY1 - MY0) * SCALE, (MX1 - MX0) * SCALE
    area = [(-33, -57), (-26, -58), (-12, -50), (16, -40), (16.5, 4), (29, 12), (31, 19), (23, 30), (19, 46), (14, 66), (7, 84), (2, 100), (-4, 124), (-9, 148), (-16, 153), (-26, 146), (-30, 120), (-34, 96), (-38, 70), (-36, 44), (-30, 28), (-26, 18), (-25, 6), (-25, -12), (-28, -30), (-34, -48)]
    px = lambda q: [((x - MX0) * SCALE, (MY1 - y) * SCALE) for x, y in q]
    mask = np.zeros((h, w), np.uint8)
    cv2.fillPoly(mask, [np.int32(px(area))], 255)
    marks = [(-30, -55, 0), (-26, -45, 60), (-23, -34, 110), (-18, -26, 155), (-12, -14, 205), (0, 0, 262), (6, 8, 300), (8, 16, 335), (13, 32, 356), (14, 46, 372), (-4, 30, 420), (4, 62, 480), (-20, 36, 560), (0, 84, 640),
             (-22, 70, 760), (-6, 108, 900), (-20, 104, 980), (-10, 130, 1150), (-14, 150, 1420), (12, -12, 420), (14, -30, 800), (-4, -38, 520), (-32, -47, 260)]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    top, sum_ = np.zeros((h, w), np.float32), np.zeros((h, w), np.float32)
    for x, y, t in marks:
        sx, sy = px([(x, y)])[0]
        k = 1 / (((xx - sx) ** 2 + (yy - sy) ** 2) ** 1.25 + 4)
        top += k * t
        sum_ += k
    n = cv2.resize(np.random.default_rng(3).random((h // 9, w // 9)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    when = top / sum_ + (n - .5) * 46
    when[mask == 0] = 1e6
    return when


def burn(f, minutes, glow=1.):
    """Lay the burnt ground and the burning edge over the chart."""
    f._bake()
    go = lambda u, v: f.px(MX0 + u / SCALE, MY1 - v / SCALE)
    src = np.float32([[0, 0], [1000, 0], [0, 1000]])
    m = cv2.getAffineTransform(src, np.float32([go(*q) for q in src]))
    when = cv2.warpAffine(burnt(), m, (W, H), flags=cv2.INTER_LINEAR, borderValue=1e6)
    past = minutes - when
    gone = np.clip(past / 26, 0, 1)
    gone[when > 9e5] = 0
    edge = np.exp(-np.clip(past, 0, None) / 60) * (past > 0) * glow
    flick = 1 + .10 * math.sin(f.t * 13) + .06 * math.sin(f.t * 29)
    k = gone[..., None]
    img = f.img.astype(np.float32) * (1 - .84 * k) + np.float32([16, 18, 26]) * .84 * k
    hot = cv2.GaussianBlur(edge.astype(np.float32), (0, 0), 3)
    halo = cv2.resize(cv2.GaussianBlur(cv2.resize(edge.astype(np.float32), (W // 4, H // 4)), (0, 0), 9), (W, H))
    img += (hot[..., None] * np.float32([40, 150, 255]) * 1.25 + halo[..., None] * np.float32([10, 70, 220]) * .9) * flick
    f.img = np.clip(img, 0, 255).astype(np.uint8)


def spot(f, x, y, colour=(1, .36, .28), r=3., k=1.):
    """A beating mark on the map."""
    if k <= 0:
        return
    with f.world() as p:
        u = (f.t * .8) % 1
        p.disc(x, y, r * (1 + 2.2 * u), None, (1 - u) * k, edge=colour, ew=r * .22)
        p.disc(x, y, r, colour, k, edge=INK, ew=r * .18)
        p.disc(x, y, r * .38, '#ffffff', k)


# --- things -----------------------------------------------------------------------------------------------------
def alarmbox(p, x, y, s=1., crank=0., post=4.2, lit=0., open_=True):
    """An alarm box on its post, about one foot wide at s = 1. Simplified."""
    with p.at(x, y, 0, s):
        p.box(-.16, -post, .16, 0, '#4a3a2c', edge=INK, ew=.05)
        p.box(-.62, 0, .62, 1.5, '#b3261e', edge=INK, ew=.06, r=.06)
        p.poly([(-.72, 1.5), (0, 2.0), (.72, 1.5)], '#8f1c16', edge=INK, ew=.06)
        p.box(-.48, .12, .48, 1.34, '#2a2f38' if open_ else '#c9342a', edge=INK, ew=.04, r=.04)
        if open_:
            p.disc(0, .62, .30, '#c9a24a', edge=INK, ew=.03)
            for k in range(14):
                a = k * 2 * math.pi / 14 + crank
                p.line([(.30 * math.cos(a), .62 + .30 * math.sin(a)), (.36 * math.cos(a), .62 + .36 * math.sin(a))], '#c9a24a', .05)
            p.disc(0, .62, .07, '#3a2c1c')
            p.line([(0, .62), (.34 * math.cos(-crank * 1.4), .62 + .34 * math.sin(-crank * 1.4))], '#f0f2f6', .07)
            p.disc(.34 * math.cos(-crank * 1.4), .62 + .34 * math.sin(-crank * 1.4), .07, '#8a2a24', edge=INK, ew=.02)
        if lit:
            p.lamp(0, .8, 2.2, (1, .5, .3), .5 * lit)


def sign(f, text, wx, wy, size, tone='#1a1612', plate='#f2e8cf', pad=.35, a=1.):
    """Painted letters on a board that belongs to the picture. size is the height in world units."""
    s = size * f.z
    if s < 9:
        return
    sx, sy = f.px(wx, wy)
    w = f.s.width(text, s) + s * pad * 2
    if plate:
        f.s.pill(sx - w / 2, sy - s * .62, w, s * 1.24, col(plate)[:3], a, s * .12)
    f.s.text(text, sx, sy + s * .38, s, col(tone)[:3], a, outline=0, shadow=False)


def sheetpaper(p, x, y, w, h, turn=0., lines=14, tone='#efe5c9', head=.16):
    """A printed page."""
    with p.at(x, y, turn):
        p.box(-w / 2 + .03 * w, -h / 2 - .03 * w, w / 2 + .03 * w, h / 2 - .03 * w, '#000000', .35)
        p.box(-w / 2, -h / 2, w / 2, h / 2, tone, edge=INK, ew=w * .006)
        for c in range(3):
            x0 = -w * .44 + c * w * .30
            for k in range(lines):
                yy = h * (.5 - head) - h * .04 - k * h * (.94 - head) / lines
                p.line([(x0, yy), (x0 + w * (.27 if k % 5 != 4 else .17), yy)], '#8a7f6a', h * .008, .8)


def skeleton(p, w=138, h=138, floors=10, k=1.):
    """The metal frame of the first tall buildings, risen to the share k."""
    fh = h / floors
    n = 8
    top = h * k
    for q in range(n + 1):
        x = -w / 2 + w * q / n
        p.line([(x, 0), (x, top)], INK, 2.4)
        p.line([(x, 0), (x, top)], '#c96a4a', 1.5)
    for q in range(floors + 1):
        if q * fh <= top + .1:
            p.line([(-w / 2, q * fh), (w / 2, q * fh)], INK, 2.4)
            p.line([(-w / 2, q * fh), (w / 2, q * fh)], '#d98560', 1.5)


@functools.lru_cache(None)
def tower_block():
    """A ten-story office building of 1885, our own front."""
    def paint(p):
        w, h, n = 138, 138, 8
        p.box(-w / 2, 0, w / 2, h, p.shade(-w / 2, 0, w / 2, 0, [(0, '#8a4f3a'), (.3, '#b9705a'), (1, '#8f5340')]), edge=INK, ew=.5)
        p.box(-w / 2 - 1, 0, w / 2 + 1, 27, p.shade(-w / 2, 0, w / 2, 0, [(0, '#8f8474'), (.3, '#c9bda5'), (1, '#9a8e7c')]), edge=INK, ew=.4)
        for q in range(10):
            y = q * 13.8
            for k in range(n):
                x = -w / 2 + w * (k + .5) / n
                for s in (-3.6, 3.6):
                    on = (k * 7 + q * 5 + (s > 0) * 3) % 4 > 0
                    p.box(x + s - 2.6, y + 3, x + s + 2.6, y + 11.6, GLOW if on else '#33405a', edge='#efe0c4', ew=.5)
        for k in range(n + 1):
            x = -w / 2 + w * k / n
            p.box(x - 1.6, 27, x + 1.6, h, '#a8614a', edge=INK, ew=.2)
        for y in (27, 82, 124):
            p.box(-w / 2 - 1.6, y - .9, w / 2 + 1.6, y + .9, '#d9c9a8', edge=INK, ew=.2)
        p.box(-w / 2 - 3, h, w / 2 + 3, h + 5, '#d9c9a8', edge=INK, ew=.3)
        p.box(-8, 0, 8, 17, '#3a2c22', edge='#efe0c4', ew=1)
    return Art(-76, 0, 76, 146, 7, paint)


def pine(p, x, y, h, seed=1, tone='#1f3a2c'):
    r = np.random.default_rng(seed)
    p.box(x - h * .018, y, x + h * .018, y + h * .3, '#3a2a1e')
    for k in range(6):
        u = k / 6
        w = h * .21 * (1 - u) + h * .03
        yy = y + h * (.16 + .76 * u)
        p.poly([(x - w, yy), (x - w * .4, yy + h * .06), (x, yy + h * .22), (x + w * .4, yy + h * .06), (x + w, yy), (x + w * .3, yy - h * .02 * r.random()), (x - w * .3, yy)], tint(tone, .8 + .5 * u), edge=INK, ew=h * .004)


@functools.lru_cache(None)
def woods(burnt_=False):
    def paint(p):
        r = np.random.default_rng(14)
        for a, b, c in sorted(r.random((70, 3)).tolist(), key=lambda q: -q[1]):
            x, h = 300 * a, 58 + 46 * c
            if burnt_:
                p.line([(x, 0), (x + 3 * (b - .5), h * .8)], '#140c0a', 1.5)
                for k in range(6):
                    p.line([(x, h * (.25 + .09 * k)), (x + (9 - k) * (1 if k % 2 else -1), h * (.28 + .09 * k))], '#140c0a', .6)
            else:
                pine(p, x, 0, h, int(c * 999), mixc('#1f3a2c', '#142430', b))
    return Art(-20, 0, 320, 112, 5, paint)


def academy(p):
    """A brick fire school with a drill tower. Our own simplified building."""
    brick = p.shade(-60, 0, 60, 0, [(0, '#9a4a38'), (.4, '#c2644c'), (1, '#9a4a38')])
    p.box(-74, 0, 30, 34, brick, edge=INK, ew=.3)
    for y in np.arange(1, 34, 1.5):
        p.line([(-74, y), (30, y)], '#7f3a2c', .12, .7)
    for q in range(3):
        for k in range(7):
            x = -66 + k * 13.6
            if q == 0 and k in (1, 3, 5):
                p.box(x - 5, 0, x + 5, 9.6, '#d8dce2', edge=INK, ew=.3)
                for y in (2.2, 4.6, 7.0):
                    p.line([(x - 5, y), (x + 5, y)], '#8a929e', .25)
            else:
                p.box(x - 4, 3 + q * 11, x + 4, 9 + q * 11, '#a9d3ea', edge='#f3efe4', ew=.6)
    p.box(-76, 34, 32, 36.4, '#e9e2d0', edge=INK, ew=.3)
    p.box(36, 0, 62, 72, brick, edge=INK, ew=.3)                     # the drill tower
    for y in np.arange(1, 72, 1.5):
        p.line([(36, y), (62, y)], '#7f3a2c', .12, .7)
    for q in range(5):
        p.box(43, 5 + q * 13.4, 55, 13 + q * 13.4, '#2b2320', edge='#f3efe4', ew=.7)
    p.box(34.6, 72, 63.4, 75, '#e9e2d0', edge=INK, ew=.3)


def truck(p, x, y, s=1., face=1, t=0.):
    """A modern fire engine."""
    with p.at(x, y, 0, s, sx=s * face):
        p.box(-15, 2, 8, 10, '#c9271e', edge=INK, ew=.2)
        p.poly([(8, 2), (16.4, 2), (16.4, 6.2), (15, 10.6), (8, 10.6)], '#c9271e', edge=INK, ew=.2)
        p.poly([(10.4, 6.4), (16, 6.4), (14.7, 9.8), (10.4, 9.8)], '#bfe3f5', edge=INK, ew=.16)
        p.box(-15.2, 4.4, 16.6, 5.2, '#f4f1e6')
        for k in range(3):
            p.box(-13 + k * 6.6, 5.6, -7.6 + k * 6.6, 9.2, '#d9dde3', edge=INK, ew=.14)
        p.box(-14, 10.2, 7, 11, '#d9dde3', edge=INK, ew=.14)
        for k in range(9):
            p.line([(-13 + k * 2.3, 11), (-13 + k * 2.3, 12.2)], '#aeb4bd', .22)
        p.line([(-14, 12.2), (7, 12.2)], '#aeb4bd', .3)
        p.box(9.6, 10.6, 13.6, 11.7, '#4aa8ff' if (t * 3) % 1 < .5 else '#ff4a3a', edge=INK, ew=.12)
        for q in (-10, 11.4):
            p.disc(q, 2, 2.3, '#17171a', edge=INK, ew=.2)
            p.disc(q, 2, 1.0, '#c9ced6', edge=INK, ew=.12)


def tub(p, x, y, s=1., full=1., t=0.):
    """A wooden washtub, about three feet wide."""
    with p.at(x, y, 0, s):
        p.poly([(-1.35, 0), (1.35, 0), (1.7, 1.55), (-1.7, 1.55)], '#b98a54', edge=INK, ew=.10)
        for k in np.arange(-1.2, 1.5, .42):
            p.line([(k, .05), (k * 1.24, 1.5)], '#7c5730', .05)
        for yy in (.32, 1.15):
            p.line([(-1.42 - yy * .2, yy), (1.42 + yy * .2, yy)], '#6d747e', .16)
        if full > 0:
            p.disc(0, 1.52, 1.62, '#3f9ac6', edge=INK, ew=.08, squash=.20)
            p.disc(.2 * math.sin(t * 3), 1.55, 1.1, '#9fdcf5', .8, squash=.12)


def hydrant(p, x, y, s=1., wet=True):
    with p.at(x, y, 0, s):
        p.box(-.42, 0, .42, 2.5, '#7c8a94', edge=INK, ew=.08)
        p.box(-.6, 0, .6, .35, '#5a6670', edge=INK, ew=.07)
        p.poly([(-.5, 2.5), (-.3, 3.0), (.3, 3.0), (.5, 2.5)], '#5a6670', edge=INK, ew=.07)
        p.box(.4, 1.5, .85, 1.95, '#c9a24a', edge=INK, ew=.06)
        if wet:
            p.line([(.85, 1.7), (1.3, 1.6), (1.55, 1.1)], '#8fdcff', .22)


def stall(f, lit=1., floor=0.):
    """Inside the barn, close: planks, posts, straw."""
    f.sky([(-60, '#1a110b'), (60, '#1a110b')])
    with f.world() as p:
        p.box(-40, floor, 40, 24, p.shade(0, floor, 0, 24, [(0, '#7a5434'), (1, '#3c2818')]))
        for x in np.arange(-40, 40, 1.3):
            p.line([(x, floor), (x, 24)], '#3a2617', .10)
        for x in (-19, -3.5, 13, 29):
            p.box(x - .55, floor, x + .55, 24, '#8f6640', edge=INK, ew=.1)
        p.box(-40, 10.6, 40, 11.5, '#9a734a', edge=INK, ew=.12)
        for k, (a, b, c, d) in enumerate(R[:230]):
            x, y = -40 + 80 * a, 11.6 + 5.5 * b
            an = (c - .5) * 2
            p.line([(x, y), (x + 2 * math.cos(an), y + 2 * math.sin(an))], ('#e6c05a', '#c99a34', '#f3d987', '#a87c28')[k % 4], .22)
        p.box(-40, -60, 40, floor, '#4a3422')
        for k, (a, b, c, d) in enumerate(R[:260]):
            x = -40 + 80 * a
            p.line([(x, floor - .9 * b), (x + 1.3 * (c - .3), floor + .35 - .8 * b)], ('#d9b04a', '#b98a34', '#eccf7a')[k % 3], .11)


def stool(p, x, y):
    for q in (-.5, 0, .5):
        p.line([(x + q * .7, y + 1.1), (x + q * 1.3, y)], '#6a4428', .16)
    p.box(x - .75, y + 1.05, x + .75, y + 1.3, '#9a6a3c', edge=INK, ew=.05)


def quill(p, x, y, s=1.):
    """A pen and an ink pot on a desk, in tenths of a foot."""
    with p.at(x, y, 0, s):
        p.disc(0, -10, 6, '#1b2433', edge=INK, ew=.5)
        p.disc(0, -10, 3.6, '#0a0e16')
        p.line([(0, -10), (14, 18)], '#e9e2d0', .9)
        p.poly([(5, 2), (8, 22), (18, 30), (17, 16), (9, 4)], '#f4efe2', edge=INK, ew=.4)


@functools.lru_cache(None)
def skyline():
    """A city of today in the haze. Invented towers, no real ones."""
    def paint(p):
        r = np.random.default_rng(23)
        for layer, tone in ((0, '#b9c8d2'), (1, '#9fb3c1')):
            x = 0.
            while x < 400:
                w, h = r.uniform(13, 30), r.uniform(36, 128) * (.75 if layer else 1) * (.6 + .7 * math.exp(-((x - 190) / 120) ** 2))
                p.box(x, 0, x + w, h, tone)
                if r.random() < .3:
                    p.box(x + w * .3, h, x + w * .7, h + r.uniform(4, 12), tone)
                for y in np.arange(6, h - 3, 5.4):
                    p.line([(x + 1.6, y), (x + w - 1.6, y)], tint(tone, 1.13), .9, .7)
                x += w + r.uniform(0, 5)
    return Art(0, 0, 434, 150, 4, paint)
