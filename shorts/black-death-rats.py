"""The Black Death and the case against the rat. The lineup, the rat and the town are in inches, the flea is in millimeters."""
import functools
import math

import numpy as np

from studio.cut import GOLD, GREEN, RED, SKY, WHITE, Art, cl, eo, mix, ss

ID = 'black-death-rats'
TOPIC = 'Black Death'
TITLE = 'Rats May Not Have Spread the Black Death'
ABOUT = ('The Black Death reached Sicily in October 1347 and killed about a third of Europe in five years. For a century, rats got the blame. '
         'This cutaway opens up a flea to show how the plague really travels, and why a 2018 study points at human fleas and lice instead. '
         'The question is still debated among historians and scientists. The flea is simplified.')
TAGS = ['Black Death', 'Plague', 'Medieval History', 'Middle Ages', 'History Mysteries']
SOURCES = [
    ('October 1347, twelve ships at Messina, almost one third of Europe in five years', 'https://www.history.com/articles/black-death'),
    ('Human parasites fit seven of nine outbreaks better, no mass deaths of rats in the records, still disputed', 'https://www.nationalgeographic.com/science/article/rats-plague-black-death-humans-lice-health-science'),
    ('2018 study in PNAS: human fleas and body lice against rats, nine outbreaks', 'https://phys.org/news/2018-01-human-fleas-lice-black-death.amp'),
    ('Nine outbreaks from 1348 to 1813, "not bulletproof evidence"', 'https://www.smithsonianmag.com/smart-news/are-rats-innocent-spreading-the-black-plague-180967855/'),
    ('The clump in the flea\'s throat: it starves, keeps biting and passes the germs on', 'https://vetmed.wsu.edu/bacteria-break-up-may-block-bubonic-plague/'),
]
LINES = [
    ('*Rats* may not have spread|the *Black Death.*', None, .30),
    ('October *1347.* Twelve ships|bring the plague to *Sicily.*', 'October, thirteen forty-seven. Twelve ships bring the plague to Sicily.', .28),
    ('In *five years,* it kills|about *one in three* people in Europe.', None, .30),
    ('The germ hitches a ride|in something *tiny.* A *flea.*', None, .28),
    ('Look inside.|The germs *clog* its throat.', None, .28),
    ("Now it can't swallow.|So it's always *hungry.*", None, .26),
    ('It bites, *and bites, and bites.*|And every bite passes the germs on.', None, .28),
    ('The old story says|those fleas rode in on *rats.*', None, .28),
    ('But the rats would have been *dying* too.|So where are they?', None, .28),
    ('The old records|never mention *heaps of dead rats.*', None, .28),
    ('In *2018,* scientists tested|*nine* old outbreaks on a computer.', 'In twenty eighteen, scientists tested nine old outbreaks on a computer.', .28),
    ("In *seven* of them,|the best match *wasn't* rats.", None, .28),
    ('It was *human* fleas, and *lice.*|In our clothes. In our *beds.*', None, .30),
    ("Experts still argue about it.|But maybe the ride was *us.*", None, .30),
    ('So, after all this time...', None, .08),
]
FUR, FUR2, PINK, GERM = '#8b7a6a', '#54483f', '#e7a7a0', '#b86bff'


# --- the suspect --------------------------------------------------------------------
def rat_front(p, t=0., board=True):
    """Standing up, about ten inches tall, facing us."""
    sway = .06 * math.sin(t * 2.4)
    tail = [(1.4 + 3.1 * math.sin(1.5 * u) + .34 * math.sin(7 * u + .6 * math.sin(t * 3)) * u, .75 - .9 * math.sin(3.1 * u) * (1 - u) + 3.9 * u ** 2.2) for u in np.linspace(0, 1, 30)]
    for a, b in zip(tail[:-1], tail[1:]):
        p.line([a, b], '#3a2a28', .54 - .30 * (a[1] > 0) * a[1] / 4.6)
    for a, b in zip(tail[:-1], tail[1:]):
        p.line([a, b], PINK, .36 - .24 * (a[1] > 0) * a[1] / 4.6)
    for s in (-1, 1):
        p.disc(s * 1.35, .28, .86, '#3a2a28', squash=.42)
        p.disc(s * 1.35, .30, .74, PINK, squash=.40)
        for k in (-.34, 0, .34):
            p.line([(s * 1.35 + k, .12), (s * 1.35 + k * 1.5, -.06)], '#c98078', .12)
    body = [(2.45 * math.sin(a) * (1.06 - .22 * math.cos(a)), 3.55 - 3.35 * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 50)]
    p.poly(body, p.shade(-2.4, 0, 2.4, 0, [(0, FUR), (.45, '#a3917f'), (1, FUR2)]), edge='#2a211d', ew=.10)
    p.poly([(x * .62, .55 + (y - .2) * .84) for x, y in body], '#cbbba6', .85)
    for k in range(16):
        a = k * 1.9
        p.line([(2.1 * math.cos(a), 3.4 + 2.6 * math.sin(a)), (2.35 * math.cos(a), 3.2 + 2.7 * math.sin(a))], FUR2, .07, .8)
    with p.at(0, 7.0, sway * 40):
        for s in (-1, 1):
            with p.at(s * 1.30, 1.50, -s * 28):
                p.disc(0, 0, .66, FUR2, edge='#2a211d', ew=.10, squash=1.28)
                p.disc(0, -.04, .42, PINK, squash=1.32)
        head = [(1.60 * math.sin(a) * (1 - .24 * max(0, -math.cos(a))), .35 + 1.40 * math.cos(a) - .80 * max(0, -math.cos(a)) ** 2) for a in np.linspace(0, 2 * math.pi, 60)]
        p.poly(head, p.shade(-1.6, 1.4, 1.6, -1.2, [(0, '#a3917f'), (1, FUR2)]), edge='#2a211d', ew=.10)
        p.disc(0, -.62, .82, '#d8c9b5', squash=.8)
        p.disc(0, -.22, .30, '#e07f78', edge='#7a3a38', ew=.06, squash=.75)
        p.line([(0, -.45), (0, -.85), (-.3, -1.02)], '#3a2a28', .09)
        p.line([(0, -.85), (.3, -1.02)], '#3a2a28', .09)
        p.box(-.16, -1.22, .16, -.88, '#fff8e8', edge='#8a7a6a', ew=.04)
        for s in (-1, 1):
            p.disc(s * .74, .62, .36, '#0b0808')
            p.disc(s * .74 - .10, .74, .12, '#ffffff')
            p.line([(s * .42, 1.12 + .12), (s * 1.12, 1.12 - .10)], '#2a211d', .14)
            for k in (-.3, 0, .3):
                p.line([(s * .5, -.5), (s * 2.5, -.42 + k * 1.7)], '#f4ead8', .045, .85)
    if board:
        with p.at(0, 3.55, -2 + sway * 20):
            p.box(-2.75, -1.05, 2.75, 1.05, '#e9d6a8', edge='#5a3c1e', ew=.20, r=.12)
            p.c.save()
            p.c.scale(1, -1)
            p.c.select_font_face('Anton')
            for text, y, size, tone in (('SUSPECT', -.10, .86, (.45, .09, .07)), ('1347', .82, .80, (.14, .10, .08))):
                p.c.set_font_size(size)
                p.c.move_to(-p.c.text_extents(text)[4] / 2, y)
                p.c.set_source_rgb(*tone)
                p.c.show_text(text)
            p.c.restore()
            for s in (-1, 1):
                p.disc(s * 2.55, -.1, .42, PINK, edge='#7a3a38', ew=.06)
                p.line([(s * 2.55, -.1), (s * 2.9, .7), (s * 2.0, 1.7)], FUR2, .62)
                for k in (-.22, 0, .22):
                    p.disc(s * 2.42, -.1 + k, .14, PINK)


def lineup(f, zoom=1.):
    """Plaster, timber and height marks. Units are inches."""
    f.sky([(-30, '#0f0a0c'), (-.01, '#2a1a18'), (0, '#6a5138'), (14, '#7a5f42'), (80, '#3a2a24')])
    big = f.z < 40
    with f.world() as p:
        p.box(-200, -60, 200, 0, p.shade(0, 0, 0, -14, [(0, '#4a3222'), (1, '#120b0a')]))
        for x in range(-150, 151, 6):
            p.line([(x, 0), (x * 2.0, -40)], '#20130e', .10)
        for n in range(1, 13 if not big else 80):
            if big and n % 12:
                continue
            strong = n % 2 == 0
            p.line([(-200, n), (200, n)], '#f3dfb0' if strong else '#c9ab78', (.06 if strong else .03) if not big else .28, .75)
        for x in ((-6.9, 6.9) if not big else (-34, 34)):
            w = .55 if not big else 2.2
            p.box(x - w, 0, x + w, 100, p.shade(x - w, 0, x + w, 0, [(0, '#5a3a22'), (.5, '#7a5230'), (1, '#2c1a10')]))
    for n in ((2, 4, 6, 8, 10) if not big else (12, 24, 36, 48, 60)):
        for s in (-1, 1):
            f.label(f'{n} IN' if not big else f'{n // 12} FT', s * (min(5.05, 540 / f.z - .95) if not big else 27.5), n, 46 if not big else 50, (1, .9, .68), .9, dy=-8)
    flick = 1 + .10 * math.sin(f.t * 9) + .06 * math.sin(f.t * 23)
    with f.world() as p:
        k = 1 if not big else 5.6
        p.lamp(0, 5.4 * k, 8.2 * k * flick, (1, .80, .45), .60)


# --- the town -------------------------------------------------------------------------
def folk(p, x, y, h, tone, hood=None, arms=0., step=0., face=1):
    p.person(x, y, h, '#2a1c18', arms=arms, step=step, face=face)
    p.poly([(x - .12 * h, y + .79 * h), (x + .12 * h, y + .79 * h), (x + .17 * h, y + .22 * h), (x - .17 * h, y + .22 * h)], tone)
    p.line([(x - .13 * h, y + .52 * h), (x + .13 * h, y + .52 * h)], '#2a1c18', .025 * h)
    p.disc(x, y + .925 * h, .085 * h, '#d9a77e')
    if hood:
        p.poly([(x - .11 * h, y + .82 * h), (x + .11 * h, y + .82 * h), (x + .10 * h, y + .98 * h), (x, y + 1.05 * h), (x - .10 * h, y + .98 * h)], hood)
        p.disc(x + .02 * h * face, y + .92 * h, .058 * h, '#d9a77e')


ROOMS = [(c, r) for r in range(4) for c in range(3)]


@functools.lru_cache(None)
def houses():
    """Three timber houses, front walls taken off. Units are feet."""
    def paint(p):
        for c in range(3):
            x = -27 + c * 18
            tone = ('#8a5a3a', '#6d5a4a', '#94703f')[c]
            p.poly([(x - 1, 40), (x + 9, 54 + c % 2 * 4), (x + 19, 40)], '#5a2c20', edge='#2a120c', ew=.5)
            for k in range(1, 5):
                y = 40 + k * 2.8
                w = 10 * (1 - k / (5.2 if c % 2 == 0 else 6.4))
                p.line([(x + 9 - w, y), (x + 9 + w, y)], '#3a1a12', .25)
            for r in range(4):
                y = r * 10
                p.box(x + .4, y, x + 17.6, y + 10, p.shade(0, y + 10, 0, y, [(0, '#3a2a22'), (1, '#5a4330')]))
                p.box(x, y - .5, x + 18, y + .5, '#3a2417')
                p.box(x + 12, y + 3.6, x + 15.4, y + 7.6, '#1a2440', edge='#3a2417', ew=.5)
                p.line([(x + 13.7, y + 3.6), (x + 13.7, y + 7.6)], '#3a2417', .3)
                kind = (c + r) % 3
                if kind == 0:                                  # a bed, a loom, a table
                    p.box(x + 1.5, y + .5, x + 9, y + 2.2, '#7a5230')
                    p.box(x + 1.7, y + 2.2, x + 8.8, y + 3.2, '#cbb990')
                    p.box(x + 1.2, y + .5, x + 1.8, y + 5, '#5a3a22')
                elif kind == 1:
                    p.box(x + 2, y + 3, x + 9, y + 3.5, '#7a5230')
                    for q in (2.4, 8.2):
                        p.box(x + q, y + .5, x + q + .5, y + 3, '#5a3a22')
                    p.disc(x + 5, y + 4, .6, '#c98a4a', squash=.7)
                else:
                    for q in range(3):
                        p.disc(x + 3 + q * 2.6, y + 1.6, 1.2, '#6a4526', edge='#2a180e', ew=.25, squash=1.05)
            for q in (x, x + 18):
                p.box(q - .6, -.5, q + .6, 40, '#3a2417')
            p.poly([(x + .6, .5), (x + 17.4, 40), (x + 16.6, 40), (x + .6, 1.6)], '#3a2417', .0)
            p.box(x, 39.4, x + 18, 40.6, '#3a2417')
        p.box(-60, -14, 60, -.5, '#3a322b')
        for k in range(-30, 31):
            p.disc(k * 2, -1.2, 1.1, ('#6a6058', '#574e47')[k % 2], squash=.55)
    return Art(-30, -14, 30, 60, 18, paint, grain=.08)


def night(f, low='#3a2f4a', top='#0c0d1e'):
    f.sky([(-60, '#0a0808'), (0, low), (70, top)], .7)


# --- the flea ----------------------------------------------------------------------------
SPINE = [(-1.30, .92), (-1.16, 1.28), (-.86, 1.52), (-.4, 1.74), (.2, 1.84), (.8, 1.72), (1.22, 1.40), (1.42, 1.02)]
BELLY = [(1.36, .74), (1.0, .50), (.5, .40), (0., .42), (-.45, .52), (-.8, .62), (-1.1, .66), (-1.28, .74)]


def smooth(pts, n=60, close=True):
    q = np.array(pts + pts[:1] if close else pts, float)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
    s = np.linspace(0, d[-1], n)
    x, y = np.interp(s, d, q[:, 0]), np.interp(s, d, q[:, 1])
    k = np.array([.25, .5, .25])
    for _ in range(3):
        if close:
            x, y = (np.convolve(np.r_[v[-1], v, v[0]], k, 'valid') for v in (x, y))
        else:
            x[1:-1], y[1:-1] = np.convolve(x, k, 'valid'), np.convolve(y, k, 'valid')
    return list(zip(x, y))


BODY = smooth(SPINE + BELLY)
GUT = smooth([(-.36, 1.12), (-.1, 1.34), (.4, 1.42), (.86, 1.26), (1.06, 1.0), (.8, .74), (.3, .66), (-.16, .78)])


def legs(p, tone, near=True, kick=0.):
    d = 0 if near else .10
    for x, pts in ((-.82, [(0, 0), (-.30, -.18), (-.22, -.52), (-.44, -.70)]), (-.42, [(0, 0), (-.16, -.26), (.02, -.50), (-.18, -.66)]),
                   (.18, [(0, .06), (.62, .34 + kick), (.92, -.42), (1.30, -.60), (1.48, -.62)])):
        q = [(x + d + a, .66 + b) for a, b in pts]
        for n, w in enumerate((.17, .12, .07, .05)[:len(q) - 1]):
            p.line(q[n:n + 2], '#2a0f06', w + .035)
            p.line(q[n:n + 2], tone, w)
        for n in range(1, len(q) - 1):
            for k in (.25, .55, .85):
                x0, y0 = mix(q[n][0], q[n + 1][0], k), mix(q[n][1], q[n + 1][1], k)
                p.line([(x0, y0), (x0 + .09, y0 + .05)], '#2a0f06', .014)


def flea(p, cut=0., blood=0., clog=1., gut=1., t=0., kick=0.):
    """About a tenth of an inch long, facing left. cut opens the body, blood fills the throat, gut is how full the stomach is."""
    legs(p, '#6a2e10', False, kick)
    p.poly([(-1.16, .72), (-1.06, .70), (-1.13, .06), (-1.17, .06)], '#3a1608')      # the mouthparts
    p.poly(BODY, p.shade(0, 1.85, 0, .4, [(0, '#e09a4e'), (.35, '#b0601f'), (1, '#5a2409')]), edge='#2a0f06', ew=.035)
    with p.clip(BODY):
        for k in range(9):
            x = -.92 + k * .27
            p.line([(x + .16 * math.cos(a), 1.1 + .95 * math.sin(a)) for a in np.linspace(-1.5, 1.5, 12)], '#3a1608', .028, .8)
            for a in (-.6, 0, .6):
                p.line([(x + .15, 1.1 + .8 * a), (x + .33, 1.1 + .78 * a - .02)], '#2a0f06', .013)
        p.line([(x, y - .16) for x, y in smooth(SPINE, 30, False)], '#ffd9a0', .05, .55)
    p.disc(-1.02, 1.12, .075, '#140604', edge='#f0b070', ew=.02)
    if cut > 0:
        inner = [(.03 + x * .87, .13 + y * .88) for x, y in BODY]
        p.poly(inner, '#3a1826', .97 * cut, edge='#ffcf9a', ew=.03)
        with p.clip(inner):
            tube = smooth([(-1.12, .74), (-1.0, .92), (-.84, 1.0), (-.66, 1.02)], 24, False)
            p.line(tube, '#7a3a48', .17, cut)
            p.line(tube, '#1c0a12', .11, cut)
            n = int(len(tube) * cl(blood))
            if n > 1:
                p.line(tube[:n], '#e0303a', .09, cut)
            p.disc(-.48, 1.02, .24, '#7a3a48', cut, edge='#ffb7a0', ew=.03, squash=.86)       # the valve in front of the stomach
            p.disc(-.48, 1.02, .18, '#1c0a12', cut, squash=.86)
            p.poly(GUT, '#5a2433', cut, edge='#ffb7a0', ew=.035)
            p.poly([(.36 + (x - .36) * .90, 1.04 + (y - 1.04) * .86) for x, y in GUT], '#1c0a12', cut)
            if gut > 0:
                with p.clip([(.36 + (x - .36) * .90, 1.04 + (y - 1.04) * .86) for x, y in GUT]):
                    p.box(-.6, .5, 1.3, mix(.66, 1.42, gut), '#8a1f2c', cut)
            r = np.random.default_rng(4)
            for a, b, c in r.random((int(90 * clog), 3)):
                q, w = 6.283 * a, .19 * b ** .5
                with p.at(-.48 + w * math.cos(q) + .008 * math.sin(t * 7 + 20 * c), 1.02 + .86 * w * math.sin(q), 180 * c):
                    p.line([(-.022, 0), (.022, 0)], GERM if c < .6 else '#e2b8ff', .024, cut)
    legs(p, '#9a4a18', True, kick)


def cloth(f, tone='#5a4a6a', dark='#2a2034'):
    """Coarse wool, seen from very near. Units are millimeters."""
    f.sky([(-3, '#120c18'), (.0, dark), (4, '#1a1424')])
    with f.world() as p:
        for row in range(7 if f.z > 170 else 28):
            y = -.02 - row * .34
            for k in range(-9, 10) if f.z > 170 else range(-18, 19):
                x = k * .52 + (row % 2) * .26
                p.disc(x, y, .30, p.shade(x - .3, y + .2, x + .3, y - .3, [(0, tone), (1, dark)]), max(.2, 1 - row * (.13 if f.z > 170 else .035)), squash=.62)
        p.lamp(-.6, 3.0, 5.2, (1, .78, .45), .5)


# --- the rat from the side ------------------------------------------------------------------
def rat_side(p, t=0., tone=FUR, dark=FUR2, plain=False):
    """Nose to the right, body about nine inches."""
    tail = [(-4.0, 1.0), (-6.0, .5), (-8.0, .9), (-10.0, .5 + .3 * math.sin(t * 4)), (-11.6, 1.0)]
    p.line(tail, PINK if not plain else tone, .34)
    body = smooth([(-4.4, .9), (-4.2, 2.3), (-2.8, 3.5), (-.6, 3.7), (1.4, 3.1), (2.6, 3.0), (3.8, 2.7), (5.2, 1.6), (4.6, 1.2), (3.0, 1.0), (1.0, .6), (-2.4, .3)], 70)
    for x in (-3.0, 1.6):
        p.line([(x, 1.2), (x + .5 + .3 * math.sin(t * 6 + x), .1), (x + 1.2, .05)], dark, .55)
    p.poly(body, p.shade(0, 3.7, 0, .3, [(0, '#a3917f' if not plain else tone), (1, dark)]), edge='#2a211d' if not plain else None, ew=.10)
    for x in (-2.2, 2.4):
        p.line([(x, 1.0), (x + .3 - .3 * math.sin(t * 6 + x), .1), (x + 1.1, .05)], PINK if not plain else tone, .42)
    p.disc(2.5, 3.25, .72, dark, edge='#2a211d' if not plain else None, ew=.08)
    if not plain:
        p.disc(2.5, 3.25, .48, PINK)
        p.disc(3.9, 2.35, .19, '#0b0808')
        p.disc(3.85, 2.42, .06, '#ffffff')
        p.disc(5.15, 1.62, .17, '#e07f78')
        for k in (-.5, 0, .5):
            p.line([(4.7, 1.6), (6.4, 1.6 + k * 1.2)], '#f4ead8', .035, .8)


def hop(p, x0, y0, x1, y1, t, seed, size=.13, high=3.):
    """A flea as a dark dot that jumps from one place to another."""
    r = np.random.default_rng(seed)
    for a, b, c in r.random((7, 3)):
        u = (t * (.45 + .3 * a) + b) % 1
        x, y = mix(x0 + 2 * c - 1, x1 + 2 * a - 1, u), mix(y0, y1, u) + high * 4 * u * (1 - u) * (.6 + .5 * c)
        p.disc(x, y, size, '#1a0a06', edge='#ffb060', ew=size * .4)


# --- pictures -------------------------------------------------------------------------------
def cog(p, x, y, s, t, tone='#4a2f1e', sail='#cdb88e'):
    """A round merchant ship with one square sail."""
    with p.at(x, y + s * .8 * math.sin(t * 1.4 + x), 2.2 * math.sin(t * 1.1 + x * .3), scale=s):
        p.line([(0, 6), (0, 62)], '#2a180e', 1.5)
        p.poly([(-19, 52), (19, 52), (17 + 2 * math.sin(t * 2), 22), (2, 19), (-17, 22)], p.shade(-19, 0, 19, 0, [(0, sail), (1, '#7d6a48')]), edge='#3a2a18', ew=.6)
        for k in (-9, 0, 9):
            p.line([(k, 52), (k * .95, 21)], '#7d6a48', .5)
        p.poly([(-26, 13), (-22, 0), (-14, -6), (14, -6), (22, 0), (28, 14), (15, 9), (-14, 9)], p.shade(0, 12, 0, -6, [(0, tone), (1, '#1a0e08')]), edge='#1a0e08', ew=.6)
        for q in (2, 5):
            p.line([(-22, q), (24, q + 1)], '#1a0e08', .4)
        p.box(-27, 13, -13, 19, tone, edge='#1a0e08', ew=.5)
        p.lamp(-20, 21, 9, (1, .75, .35), .9)
        p.disc(-20, 21, 1.2, '#ffe2a0')
        for q in (-6, 3, 10):
            p.person(q, 8, 5.7, '#120a08')


def charts(f, i):
    """Nine outbreaks on one screen. Dots are the death records, lines are the two models."""
    f.view(0, 0, 100, 830)
    f.sky([(-12, '#05070c'), (0, '#101a2a'), (9, '#05070c')])
    with f.world() as p:
        p.box(-5.0, -4.3, 5.0, 4.2, '#0a0f18', edge='#5a6a80', ew=.16, r=.3)
        p.box(-1.2, -5.4, 1.2, -4.3, '#3a4658')
        p.box(-3.0, -5.7, 3.0, -5.3, '#4a5870', r=.15)
        for n in range(9):
            x, y = -4.6 + n % 3 * 3.12, 1.55 - n // 3 * 2.75
            on = f.k(10, .1 + .06 * n, .2) if i == 10 else 1
            win = n not in (4, 8)
            late = f.k(11, .15 + .16 * n, .25) if i == 11 else 0
            p.box(x, y, x + 2.95, y + 2.5, '#132033', on, edge=('#7ff0a2' if win else '#4a5870') if late > .5 else '#2f4058', ew=.05 if late < .5 else .09, r=.12)
            for g in range(1, 5):
                p.line([(x + .1, y + g * .5), (x + 2.85, y + g * .5)], '#223349', .02, on)
            r = np.random.default_rng(n + 3)
            c, w, h = .42 + .16 * r.random(), .13 + .05 * r.random(), 1.6 + .4 * r.random()
            true = lambda u: h * math.exp(-((u - c) / w) ** 2 / 2)
            for k, e in enumerate(r.normal(size=24)):
                u = k / 23
                if u < on * (f.since(10, .1 + .06 * n) / 1.0 if i == 10 else 9):
                    p.disc(x + .2 + 2.55 * u, y + .22 + max(0, true(u) + .10 * e), .055, '#ffe2a0')
            us = np.linspace(0, 1, 40)
            if i == 11:
                rat = [(x + .2 + 2.55 * u, y + .22 + (.62 * h * math.exp(-((u - c - .17) / (w * 1.9)) ** 2 / 2) if win else true(u) * .97)) for u in us]
                man = [(x + .2 + 2.55 * u, y + .22 + (true(u) if win else .7 * h * math.exp(-((u - c + .14) / (w * 1.5)) ** 2 / 2))) for u in us]
                m = int(40 * cl(late * 1.2)) + 1
                p.line(rat[:m], '#ff5c47', .075, .95)
                p.line(man[:m], '#7ff0a2', .085, .95)
    f.bloom(.35, 190)
    if i == 10:
        f.big(10, 'THE COMPUTER TEST', 230, 130, SKY, '9 OUTBREAKS, 1348 TO 1813', .1)
    else:
        f.big(11, '7 OF 9', 240, 190, GREEN, 'FIT PEOPLE BETTER THAN RATS', .55 * (f.q[11][1] - f.q[11][0]))


def bed(f):
    """One bed for the whole family. Units are feet."""
    n = f.q[12][1] - f.q[12][0]
    x, y, z = f.track([(12, (-1.2, 4.6, 96)), ((12, .52 * n), (-.9, 3.9, 124))], 1.0)
    f.view(x, y, z, 900)
    f.sky([(-6, '#120b0a'), (0, '#3a2620'), (9, '#1c1418'), (16, '#0a0810')])
    with f.world() as p:
        for y0 in np.arange(.8, 14, 1.3):
            p.box(-9, y0, 9, y0 + 1.22, p.shade(0, y0 + 1.2, 0, y0, [(0, '#4a3226'), (1, '#3a2620')]))
        p.box(-9, -8, 9, 0, p.shade(0, 0, 0, -3, [(0, '#5a3c26'), (1, '#160d0a')]))
        p.box(3.2, 6.2, 5.0, 9.0, '#1a2440', edge='#6a4526', ew=.18)
        p.line([(4.1, 6.2), (4.1, 9.0)], '#6a4526', .1)
        p.box(-4.9, 0, -4.4, 5.4, '#7a5230', edge='#2a180e', ew=.06)
        p.box(4.4, 0, 4.9, 3.6, '#7a5230', edge='#2a180e', ew=.06)
        p.box(-4.6, 1.0, 4.6, 1.7, '#6a4526', edge='#2a180e', ew=.06)
        p.box(-4.4, 1.7, 4.4, 2.5, '#c9a550')                 # straw
        r = np.random.default_rng(6)
        for a, b, c in r.random((110, 3)):
            with p.at(-4.3 + 8.6 * a, 1.75 + .7 * b, 160 * c):
                p.line([(-.18, 0), (.18, 0)], ('#8a6a24', '#f0d080')[int(c * 2)], .035)
        for k, (yy, tone, hair) in enumerate(((2.5, '#a9826a', '#3a2214'), (2.5, '#d9a77e', '#8a5a2c'), (2.5, '#c9946c', '#1c120e'))):
            x0 = -3.6 + k * .12
            y0 = 2.72 + k * .82
            p.box(x0 - .55, y0 - .22, x0 + .75, y0 + .2, '#e2d8c0', r=.18)
            p.disc(x0, y0 + .34, .40, hair)
            p.disc(x0 + .08, y0 + .30, .34, tone)
            p.line([(x0 + .22, y0 + .32), (x0 + .36, y0 + .31)], '#2a180e', .035)
            q = [(x0 + .3, y0 + .1)] + [(x0 + .3 + 7.2 * u, y0 + .55 + .30 * math.sin(u * 3.1) - .28 * u + .05 * math.sin(f.t * 1.6 + k)) for u in np.linspace(0, 1, 16)] + [(4.3, y0 - .3), (x0 + .3, y0 - .3)]
            p.poly(q, p.shade(0, y0 + .8, 0, y0 - .3, [(0, ('#7a3a3a', '#3f5a78', '#5f6a3a')[k]), (1, ('#4a2020', '#22344a', '#363e20')[k])]), edge='#1c120e', ew=.05)
        p.box(-6.6, 0, -5.4, 2.6, '#6a4526', edge='#2a180e', ew=.06)
        p.box(-6.1, 2.6, -5.9, 3.5, '#f3ead2')
        fl = 1 + .08 * math.sin(f.t * 11)
        p.lamp(-6.0, 3.9, 6.6 * fl, (1, .72, .34), .8)
        p.poly([(-6.14, 3.5), (-6.0, 4.1 * fl), (-5.86, 3.5)], '#ffe9a8')
        for a, b, c in np.random.default_rng(2).random((26, 3)):  # the passengers
            u = (f.t * (.35 + .3 * a) + b) % 1
            x0 = -2.8 + 6.4 * c
            y0 = 3.3 + 1.7 * a
            p.disc(x0 + .7 * u, y0 + 1.1 * 4 * u * (1 - u) * (.4 + b), .055, '#120604', edge='#ffb060', ew=.03)
    f.bloom(.45, 180)
    k = f.k(12, .52 * n, .35)
    if k > 0:                                                    # one of them, enlarged
        c = f.s.c
        cx, cy, r_ = 760, 520, 225 * eo(k)
        f.s.dot(cx, cy, r_ + 9, GOLD)
        f.s.dot(cx, cy, r_, (.16, .11, .14))
        c.save()
        c.arc(cx, cy, r_, 0, 7)
        c.clip()
        c.translate(cx, cy + 105 * k)
        c.scale(132 * k, -132 * k)
        from studio.cut import Pen
        q = Pen(c)
        q.lamp(0, 1, 2.2, (1, .7, .4), .5)
        flea(q, t=f.t, kick=.05 * math.sin(f.t * 8))
        c.restore()
    f.big(12, 'HUMAN FLEAS AND LICE', 215, 125, GREEN)


def draw(f):
    i = f.i
    if i in (0, 14):
        u = cl(f.t / 3) if i == 0 else 0
        f.view(0, 5.3 - .2 * u, 88 + 7 * u, 860)
        lineup(f)
        with f.world() as p:
            p.disc(0, 0, 3.6, '#120a08', .55, squash=.16)
            rat_front(p, f.t)
        flash = max(0, 1 - abs(f.t - .42) / .12) if i == 0 else 0
        f.veil('#fff6e0', .5 * flash)
        f.bloom(.35, 200)
        if i == 0:
            f.big(0, 'WRONG SUSPECT?', 300, 185, GOLD, delay=-.3)
    elif i == 1:
        u = f.since(1)
        f.view(2 - u, -8, 5.5, 900)
        f.sky([(-120, '#04070f'), (-1, '#15283e'), (0, '#d9793f'), (34, '#7a4058'), (130, '#171a3a')], .6)
        with f.world() as p:
            p.lamp(-30, 4, 130, (1, .6, .3), .7)
            p.poly([(-130, 0), (-20, 46), (-2, 52), (14, 47), (130, 4), (130, 0)], '#2c2238')       # Etna, far away
            for k in range(26):
                x = -112 + k * 9
                h = 7 + (k * 7) % 9
                p.box(x, 0, x + 8, h, '#171224')
                if k % 3:
                    p.box(x + 2.6, h - 5, x + 4.4, h - 2.6, '#ffc870', .9)
            p.box(44, 0, 52, 34, '#171224')
            p.poly([(43, 34), (53, 34), (48, 44)], '#171224')
        n = 0
        for row, (y, s, c) in enumerate(((0, .42, 5), (-34, .66, 4), (-79, .98, 3))):
            with f.world() as p:
                w = np.linspace(-140, 140, 100)
                q = [(x, y + 2 + 1.0 * s * math.sin(x * .16 / s ** .5 + f.t * 1.6 + row)) for x in w]
                if row:
                    p.poly(q + [(140, -200), (-140, -200)], ('#15283e', '#10203a', '#0a1428')[row], .92)
                    p.line(q, '#e9a07a', .4 * s, .5)
                for k in range(c):
                    k_ = f.k(1, .10 + .10 * n, .45)
                    n += 1
                    x = (-74 + k * 36, -66 + k * 43, -62 + k * 61)[row] + (1 - k_) * 90 + 1.6 * u
                    cog(p, x, y + 5 * s, s, f.t, ('#3a2a30', '#432b22', '#5a3822')[row], ('#8f7a7a', '#b39a74', '#d8c08e')[row])
        with f.world() as p:
            q = [(x, -80 + 1.8 * math.sin(x * .12 + f.t * 1.8)) for x in np.linspace(-140, 140, 90)]
            p.poly(q + [(140, -300), (-140, -300)], p.shade(0, -80, 0, -170, [(0, '#0c1a32', .96), (1, '#03060d')]))
            p.line(q, '#e9a07a', .6, .55)
        f.bloom(.55, 175)
        f.hud('OCTOBER 1347', '12 SHIPS', 'MESSINA, SICILY')
    elif i == 2:
        n = f.q[2][1] - f.q[2][0]
        f.view(0, 27, mix(17.6, 18.6, cl(f.since(2) / n)), 850)
        night(f)
        with f.world() as p:
            p.box(-60, -90, 60, -10, p.shade(0, -10, 0, -44, [(0, '#3a322b'), (1, '#0f0c0b')]))
        f.art(houses(), 0, 0)
        with f.world() as p:
            for q, (c, r) in enumerate(ROOMS):
                x, y = -27 + c * 18, r * 10
                gone = (c + 2 * r) % 3 == 1
                k = f.k(2, .30 * n + .12 * (q % 4), .35) if gone else 0
                p.lamp(x + 10.6, y + 5.6, 9.5, (1, .74, .36), .8 * (1 - k) * (1 + .1 * math.sin(f.t * 10 + q)))
                folk(p, x + 5.6, y + .5, 5.5, ('#7a3a3a', '#3f5a78', '#5f6a3a', '#8a6a34')[q % 4], None, face=1 if q % 2 else -1, arms=.15)
                folk(p, x + 9.4, y + .5, 5.1 if q % 2 else 5.6, ('#5f6a3a', '#7a4a6a', '#7a3a3a')[q % 3], '#d8ceb8' if q % 2 else None, arms=.1)
                p.box(x + 10.4, y + .5, x + 10.8, y + 3.4, '#5a3a22')
                p.disc(x + 10.6, y + 3.9, .4, '#ffe9a8', 1 - k)
                if k > 0:
                    p.box(x + .5, y + .4, x + 17.5, y + 9.5, '#0a0a12', .93 * k)
        f.bloom(.5, 180)
        f.big(2, '1 IN 3', 270, 220, RED, 'WITHIN FIVE YEARS', .45 * n)
    elif i in (3, 4, 5):
        n3, n5 = (f.q[k][1] - f.q[k][0] for k in (3, 5))
        x, y, z = f.track([(3, (0, 2.6, 84)), ((3, .24 * n3), (0, 1.05, 300)), (4, (-.52, 1.06, 640)), (5, (.05, 1.16, 330))], .8)
        f.view(x, y, z, 800)
        cloth(f)
        cut = f.k(4, .05, .45) if i == 4 else float(i == 5)
        sip = (f.since(5) * .9) % 1 if i == 5 else (f.since(4) * .7) % 1
        with f.world() as p:
            p.disc(.1, .0, 1.7, '#0c0812', .55, squash=.10)
            flea(p, cut, sip * 1.1 if i in (4, 5) else 0, f.k(4, .4 * (f.q[4][1] - f.q[4][0]), .6) if i == 4 else 1,
                 0 if i == 5 else .22, f.t, .04 * math.sin(f.t * 9) * (i == 3))
        f.bloom(.35, 200)
        if i == 3:
            f.big(3, 'A FLEA', 270, 210, GOLD, 'ABOUT A TENTH OF AN INCH', .62 * n3)
        elif i == 4:
            f.arrow((-.48, 1.62), (-.48, 1.30), (.82, .55, 1), 20, f.k(4, .55 * (f.q[4][1] - f.q[4][0]), .3))
            f.big(4, 'CLOGGED', 280, 200, (.82, .60, 1), delay=.5 * (f.q[4][1] - f.q[4][0]))
        else:
            k = f.k(5, .5 * n5, .25)
            with f.world() as p:
                p.poly(GUT, None, k * (.6 + .4 * math.sin(f.t * 9)), edge='#ff5c47', ew=.05)
            f.label('EMPTY', .36, .98, 84, WHITE, k)
            f.big(5, 'STARVING', 280, 200, RED, delay=.5 * n5)
    elif i == 6:
        n = f.q[6][1] - f.q[6][0]
        f.view(-.35, .15, 285, 880)
        f.sky([(-4, '#2a0f16'), (0, '#4a2a2a'), (.05, '#3a2620'), (3, '#150d12')])
        beat = min(3, int(f.since(6) / (.24 * n)))
        u = f.since(6) - beat * .24 * n
        lift = .34 * max(0, math.sin(math.pi * cl(u / .26))) if beat < 3 or u < .26 else 0
        with f.world() as p:
            p.lamp(-.4, 2.6, 4.6, (1, .76, .45), .55)
            q = [(x, .03 * math.sin(x * 5)) for x in np.linspace(-4, 4, 80)]
            p.poly(q + [(4, -6), (-4, -6)], p.shade(0, 0, 0, -3.2, [(0, '#e8b08c'), (.12, '#d98f74'), (.13, '#c96f60'), (.6, '#a54a48'), (1, '#6a2a34')]))
            p.line(q, '#ffd9b8', .05, .9)
            for k, y in enumerate((-.75, -1.25, -1.75)):        # small vessels under the skin
                v = [(x, y + .10 * math.sin(x * 2.1 + k * 2)) for x in np.linspace(-4, 4, 60)]
                p.line(v, '#7a1f2a', .20 - .03 * k)
                p.line(v, '#d84a4a', .12 - .02 * k)
            for x in (-2.4, 1.7):
                p.line([(x, .0), (x + .12, .9), (x + .36, 1.6)], '#5a3420', .05)
                p.line([(x, .0), (x - .06, -.7)], '#5a3420', .06)
            for a, b, c in np.random.default_rng(12).random((130, 3)):
                m = int(b * 4)
                if m < beat or (m == beat and u > .3):
                    s = 1 if m < beat else cl((u - .3) / .5)
                    x = -1.87 + .42 * m + (a - .5) * .9 * s
                    with p.at(x, -.35 - 1.0 * c * s, 180 * a + f.t * 40):
                        p.line([(-.035, 0), (.035, 0)], GERM if c < .6 else '#e6c0ff', .04)
            with p.at(-.72 + .42 * min(beat, 3), -.30 + lift, 4):
                flea(p, 1, 1, 1, 0, f.t, .06 * math.sin(f.t * 12))
            p.poly([(-4, -.02), (4, -.02), (4, -.03), (-4, -.03)], '#ffd9b8', .5)
        f.bloom(.35, 195)
        f.hud('BITES', str(beat + 1), colour=(1, .5, .4))
        if f.since(6) > .55 * n:
            f.label('GERMS', .55, -.80, 92, (.90, .75, 1), f.k(6, .55 * n, .25))
    elif i == 7:
        n = f.q[7][1] - f.q[7][0]
        u = cl(f.since(7) / n)
        f.view(1.5, 6.6, 54, 900)
        f.sky([(-12, '#0a0707'), (0, '#3a2820'), (22, '#16101a')])
        with f.world() as p:
            for x in range(-14, 16, 5):
                p.box(x, 0, x + 4.7, 26, p.shade(x, 0, x + 5, 0, [(0, '#4a3222'), (1, '#33221a')]))
            p.box(-20, -20, 24, 0, p.shade(0, 0, 0, -9, [(0, '#5a3f28'), (1, '#120b08')]))
            for k in range(3):                                  # grain sacks
                x = -8 + k * 4.6
                p.poly(smooth([(x - 2.6, 0), (x - 2.9, 3.4), (x - 1.6, 6.2), (x, 6.8), (x + 1.6, 6.2), (x + 2.9, 3.4), (x + 2.6, 0)], 40), ('#b59a68', '#a38a5c', '#c2a874')[k], edge='#4a3a22', ew=.14)
                p.line([(x - .8, 6.2), (x + .8, 6.2)], '#5a4426', .3)
            p.lamp(4, 15, 17, (1, .72, .36), .7)
            for s in (-1, 1):                                   # somebody's boots
                x = 9.2 + s * 1.7
                p.box(x - 1.3, 3.2, x + 1.3, 24, '#5f6a3a', edge='#23281a', ew=.14)
                p.poly([(x - 1.5, 0), (x + 3.0 * .7, 0), (x + 1.9, 1.5), (x + 1.4, 2.2), (x + 1.4, 5.0), (x - 1.5, 5.0)], '#3a2214', edge='#160c08', ew=.14)
            with p.at(mix(-13, -.8, eo(u * 1.5)), 0, scale=1.15):
                rat_side(p, f.t if u < .66 else 0)
            k = f.k(7, .55 * n, .3)
            if k > 0:
                hop(p, 0, 4.2, 8.6, 6, f.t, 3, .16, 3.4)
            hop(p, mix(-13, -.8, eo(u * 1.5)) - 2, 3.8, mix(-13, -.8, eo(u * 1.5)) + 2, 3.8, f.t, 5, .14, 1.3)
        f.bloom(.4, 190)
        f.big(7, 'THE OLD STORY', 290, 160, GOLD)
    elif i == 8:
        n = f.q[8][1] - f.q[8][0]
        f.view(0, 5.2, 34, 900)
        night(f, '#2c2a4a', '#0a0b1c')
        with f.world() as p:
            for k, (x, w, h, tone) in enumerate(((-17, 9, 26, '#3a2a2c'), (-8, 7, 21, '#46342c'), (3, 6, 24, '#3f2e30'), (9, 9, 28, '#4a3630'))):
                p.box(x, 0, x + w, h, tone)
                p.poly([(x - .8, h), (x + w / 2, h + 6), (x + w + .8, h)], '#241519')
                for y in (4, 12, 20):
                    if y + 5 < h:
                        p.box(x - .3, y + 6.2, x + w + .3, y + 6.8, '#1c1210')
                        p.box(x + w * .3, y, x + w * .3 + 2.2, y + 3.4, '#ffc870' if (k + y) % 3 == 0 else '#141428', edge='#1c1210', ew=.3)
            p.box(-40, -40, 40, 0, p.shade(0, 0, 0, -16, [(0, '#4a4350'), (1, '#0c0a12')]))
            for k in range(120):
                x, y = -17 + (k * 37 % 340) / 10, -.6 - (k * 13 % 97) / 8
                p.disc(x, y, .62 + y * -.03, '#6a6274', .45, squash=.45)
            x = mix(-9, 1.5, ss(f.since(8) / n))
            p.lamp(x + 3.2, 3.2, 11, (1, .76, .38), .95)
            folk(p, x, 0, 6.2, '#4a3a5a', '#2c2238', arms=.5, step=.8 * math.sin(f.t * 5))
            p.line([(x + 2.0, 4.6), (x + 3.2, 4.4), (x + 3.2, 3.7)], '#c98a3c', .16)
            p.box(x + 2.8, 2.6, x + 3.6, 3.7, '#ffe2a0', edge='#7a5230', ew=.14)
            for q, (rx, ry, s) in enumerate(((-9.6, -2.6, .44), (6.8, -2.2, .40), (-1.6, -5.2, .50), (10.4, -5.6, .50), (-11, -6.2, .50))):
                k = f.k(8, .42 * n + .08 * q, .25)
                if k > 0:
                    with p.at(rx, ry, scale=s):
                        body = smooth([(-4.4, .9), (-4.2, 2.3), (-2.8, 3.5), (-.6, 3.7), (1.4, 3.1), (2.6, 3.9), (3.8, 2.7), (5.2, 1.6), (4.6, 1.2), (3.0, 1.0), (1.0, .6), (-2.4, .3)], 50)
                        p.path(body + [(-4.4, .9), (-7, .5), (-9, 1.0)], False)
                        p.c.set_dash([.9, .7])
                        p.c.set_source_rgba(1, .42, .34, k * (.65 + .35 * math.sin(f.t * 6 + q)))
                        p.c.set_line_width(.34)
                        p.c.stroke()
                        p.c.set_dash([])
        f.bloom(.5, 180)
        f.big(8, 'WHERE ARE THEY?', 300, 165, RED, delay=.6 * n)
    elif i == 9:
        n = f.q[9][1] - f.q[9][0]
        u = cl(f.since(9) / n)
        f.view(0, 0, 100 + 6 * u, 850)
        f.sky([(-12, '#1a0f0a'), (0, '#4a2f1e'), (10, '#1c100c')])
        with f.world() as p:
            for x in np.arange(-6, 7, 1.7):
                p.box(x, -12, x + 1.64, 12, p.shade(x, 0, x + 1.7, 0, [(0, '#5a3a24'), (1, '#432a1a')]))
            p.lamp(-2, 3, 8, (1, .76, .4), .6)
            p.box(-4.75, -4.3, 4.75, 4.0, '#4a1f18', edge='#1c0a08', ew=.12, r=.12)
            for s in (-1, 1):
                a, b = sorted((s * .06, s * 4.5))
                p.box(a, -4.0, b, 3.75, p.shade(0, 0, s * 4.5, 0, [(0, '#a98a58'), (.16, '#e9d5a4'), (1, '#dcc48e')]))
                r = np.random.default_rng(5 + s)
                for row in range(17):                            # writing, not readable on purpose
                    y = 3.1 - row * .41
                    x = a + .42
                    if row in (0, 7):
                        p.box(a + .4, y - .46, a + 1.0, y + .18, '#a02a1c')
                        p.disc(a + .7, y - .14, .2, '#e8b84a')
                        x = a + 1.15
                    while x < b - .55:
                        w = .14 + .42 * r.random()
                        p.line([(q, y + .05 * math.sin(q * 34 + row)) for q in np.linspace(x, min(b - .4, x + w), 8)], '#3a2418', .045)
                        x += w + .11
            p.line([(0, -4.0), (0, 3.75)], '#5a3a22', .1)
            gx, gy = 2.9 * math.sin(u * 7.6 - .6), 2.5 - 5.2 * u
            p.disc(gx, gy, 1.16, '#fff6dc', .30, edge='#c98a3c', ew=.20)
            p.line([(gx + .86, gy - .86), (gx + 2.1, gy - 2.1)], '#5a3420', .34)
        f.bloom(.25, 215)
        f.big(9, 'NOT A WORD', 290, 190, RED, delay=.5 * n)
    elif i in (10, 11):
        charts(f, i)
    elif i == 12:
        bed(f)
    else:
        n = f.q[13][1] - f.q[13][0]
        go = f.k(13, .38 * n, 1.0)
        f.view(0, mix(5.3, 34, go), math.exp(mix(math.log(88), math.log(14.4), go)), mix(860, 830, go))
        lineup(f)
        big = f.z < 40
        step = f.k(13, .62 * n, .55)
        with f.world() as p:
            p.disc(0, 0, 3.6, '#120a08', .55, squash=.16)
            if big:
                for x0, x1, h, tone, hood in ((-70, -16, 67, '#3f5a78', '#22344a'), (74, 10.5, 63, '#7a3a3a', '#d8ceb8'), (100, 26, 49, '#5f6a3a', None)):
                    x = mix(x0, x1, eo(step))
                    p.disc(x, 0, h * .22, '#120a08', .5, squash=.14)
                    folk(p, x, 0, h, tone, hood, step=.6 * math.sin(f.t * 9) * (1 - step), face=1 if x0 < 0 else -1)
            rat_front(p, f.t)
        f.bloom(.35, 200)
        f.big(13, 'OR WAS IT US?', 290, 180, GOLD, delay=.62 * n)


def cover(f):
    f.t = 2.0
    f.view(0, 5.15, 104, 990)
    lineup(f)
    with f.world() as p:
        p.disc(0, 0, 3.6, '#120a08', .55, squash=.16)
        rat_front(p, 0, True)
    f.bloom(.35, 200)
    f.s.text('BLACK DEATH', 540, 365, 210, WHITE, outline=.07, fit=980)
    f.s.text('WRONG SUSPECT?', 540, 1700, 220, RED, outline=.07, fit=1000)


def sound(m):
    n = lambda k: m.q[k][1] - m.q[k][0]
    m.score('time', 0, m.at(1), .7)
    m.score('deep', m.at(1), m.at(3), .4)
    m.score('machine', m.at(3), m.at(7), .8)
    m.score('time', m.at(7), m.at(10), .5)
    m.score('machine', m.at(10), m.at(12), 1)
    m.score('time', m.at(12), m.seconds, .8)
    m.fx(m.crack(), .40, .5)                                     # the flash of the lineup
    m.fx(m.boom(1.6), .05, .8)
    m.fx(m.rush(m.at(2) - m.at(1), 200, 1300), m.at(1), .35)
    m.fx(m.bell(2.8, 262), m.at(1) + .2, .5)
    m.fx(m.bell(2.8, 262), m.at(1) + 1.6, .4)
    for k in range(4):
        m.fx(m.boom(1.2, 40), m.at(2) + .30 * n(2) + .12 * k, .5, k / 2 - .7)
    m.fx(m.bell(3, 196), m.at(2) + .45 * n(2), .5)
    m.fx(m.whoosh(.9, 300, 6500), m.at(3) + .42 * n(3), .6)
    m.fx(m.tick(1500), m.at(3) + .7 * n(3), .8)
    m.fx(m.whoosh(.7, 300, 3800), m.at(4), .5)
    for k in range(7):
        m.fx(m.knock(130 + 9 * k), m.at(4) + .4 * n(4) + .07 * k, .35)
    m.fx(m.groan(1.5, 90, 58), m.at(5) + .2, .9)
    m.fx(m.boom(1.4), m.at(5) + .5 * n(5), .7)
    for k in range(4):
        m.fx(m.knock(210 - 20 * k), m.at(6) + .24 * n(6) * k + .26, .9, k / 2 - .7)
        m.fx(m.whoosh(.3, 500, 4200), m.at(6) + .24 * n(6) * k, .3)
    for k in range(9):
        m.fx(m.tick(2300 + 130 * (k % 3)), m.at(7) + .1 + .11 * k, .35, k / 5 - 1)
    m.fx(m.whoosh(.8, 200, 2200), m.at(8), .35)
    m.fx(m.ping(63, 2.2), m.at(8) + .6 * n(8), .5)
    for k in range(3):
        m.fx(m.rush(.35, 1200, 6000), m.at(9) + .1 + .5 * k, .22)
    m.fx(m.boom(1.6), m.at(9) + .5 * n(9), .8)
    for k in range(9):
        m.fx(m.ping(72 + 2 * k, .3), m.at(10) + .1 + .06 * k, .25, k / 4 - 1)
        m.fx(m.tick(1300 + 90 * k), m.at(11) + .15 + .16 * k, .5, k / 4 - 1)
    m.fx(m.ping(84, 1.4), m.at(11) + .55 * n(11), .5)
    m.fx(m.whoosh(.8, 300, 3000), m.at(12) + .52 * n(12), .45)
    for k in range(6):
        m.fx(m.tick(2500), m.at(12) + .3 + .17 * k, .3, k / 3 - .8)
    m.fx(m.whoosh(1.2, 160, 4200, False), m.at(13) + .38 * n(13), .6)
    for k in range(3):
        m.fx(m.knock(110), m.at(13) + .62 * n(13) + .16 * k, .8, k - 1)
    m.fx(m.boom(2), m.at(13) + .75 * n(13), .8)
