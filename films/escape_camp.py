"""The camp above and the tunnel below. Units are feet: y = 0 is the surface, x = 0 is the shaft under the stove in Hut 104, and the tunnel runs to the right.

Depth, tunnel size, fences, towers and the gap at the end follow the sources of the film. Distances between the buildings are simplified.
"""
import functools
import math

import cairocffi as C
import cv2
import numpy as np

from studio.cut import H, W, Art, cl, col, mix, ss, tint

ROOF, FLOOR = -28., -30.                                       # two feet high, thirty feet down
WIRE, FENCE, JAIL, FENCE2, TOWER, EXIT, WOODS = 60, 85, (150, 214), 285, 291, 336, 366
STOPS = (112, 224)                                             # the two change stations
INK = '#14110f'
SKIN = ('#e9bd92', '#d8a378', '#f1cda6', '#c98f63')
HAIR = ('#3a2a1e', '#6a4a2c', '#1f1a18', '#a8783f')
WEAR = {                                                       # top, trousers, shoes, long coat, hat
    'blue': ('#667c9e', '#4b5b78', '#231c18', None, None), 'knit': ('#a58e63', '#4b5b78', '#231c18', None, None), 'gray': ('#8d9098', '#56606e', '#231c18', None, None),
    'usa': ('#8f8850', '#7a7446', '#3a2616', None, 'cap2'), 'guard': ('#73806c', '#5c6758', '#151311', '#73806c', 'cap'), 'officer': ('#7f8f9c', '#66747f', '#121110', None, 'peak'),
    'johns': ('#f2e9d6', '#e6dcc6', '#e9bd92', None, None), 'civil': ('#6b5140', '#3f3a3c', '#1e1612', '#6b5140', 'flat'), 'suit': ('#454a5c', '#454a5c', '#1b1614', None, 'brim'),
    'greatcoat': ('#5a6d8c', '#4b5b78', '#231c18', '#5a6d8c', None), 'dig': ('#ff8f2e', '#4d5b70', '#4a3524', None, 'hard'), 'dig2': ('#c9e04a', '#6a5a48', '#4a3524', None, 'hard'),
    'miner': ('#8a7350', '#4a4238', '#2a1e16', None, 'hard'),
    'shade': ('#0d0f16', '#0d0f16', '#0d0f16', None, None), 'shadeguard': ('#0b0d13', '#0b0d13', '#0b0d13', '#0b0d13', 'cap'),
}
rnd = lambda seed, n, k=4: np.random.default_rng(seed).random((n, k))


# --- people -------------------------------------------------------------------------
def walk(t, amp=1., rate=5.2, phase=0.):
    """Arms and legs of somebody walking, for man(**walk(t))."""
    s, c = math.sin(t * rate + phase), math.cos(t * rate + phase)
    return dict(leg=(25 * s * amp, -(8 + 30 * max(0, c)) * amp), leg2=(-25 * s * amp, -(8 + 30 * max(0, -c)) * amp), arm=(-22 * s * amp, 22 * amp), arm2=(22 * s * amp, 22 * amp))


def man(p, x, y, h=5.8, wear='blue', arm=(14, 16), arm2=(-10, 14), leg=(6, -2), leg2=(-6, -2), face=1, turn=0., lean=0., nod=0., skin=0, hair=0, hat='', rifle=None, line=.026, scarf=None):
    """A plain figure without a face. Angles in degrees from straight down, forward is positive; the feet stand on (x, y)."""
    top, legs, shoe, coat, own = WEAR[wear]
    hat = own if hat == '' else hat
    d = lambda a: (math.sin(math.radians(a)), -math.cos(math.radians(a)))
    foot = lambda a, b: .24 * math.cos(math.radians(a)) + .235 * math.cos(math.radians(a + b))
    up = max(foot(*leg), foot(*leg2)) + .02
    flat = wear.startswith('shade')
    edge = top if flat else INK
    with p.at(x, y, turn, h, sx=h * face):
        with p.at(0, up, -lean):
            def limb(at, a, b, l1, l2, w, tone, end=None, tip=0.):
                u, v = d(a), d(a + b)
                k = (at[0] + u[0] * l1, at[1] + u[1] * l1)
                e = (k[0] + v[0] * l2, k[1] + v[1] * l2)
                p.line([at, k, e], edge, w + line)
                p.line([at, k, e], tone, w)
                if end:
                    if tip:                                    # a shoe points forward
                        q = (e[0] + tip * math.cos(math.radians(a + b)), e[1] + tip * math.sin(math.radians(a + b)))
                        p.line([e, q], edge, w * .8 + line)
                        p.line([e, q], end, w * .8)
                    else:
                        p.disc(*e, w * .62, end, edge=edge, ew=line * .5)
            s0, hip = (.005, .315), (0., 0.)
            far = lambda c: c if flat else tint(c, .72)
            limb(hip, leg2[0] + lean, leg2[1], .24, .235, .092, far(legs), far(shoe), .05)
            limb(s0, *arm2, .165, .155, .066, far(top), far(SKIN[skin]) if not flat else top)
            limb(hip, leg[0] + lean, leg[1], .24, .235, .096, legs, shoe, .055)
            if coat:
                k = max(leg[0], leg2[0], 6) / 57, min(leg[0], leg2[0], -6) / 57
                skirt = [(-.095, .30), (.085, .30), (.095, .04), (.06 + .20 * k[0] + .03, -.235), (-.06 + .20 * k[1] - .03, -.235), (-.10, .04)]
                p.poly(skirt, coat, edge=edge, ew=line * .55)
            body = [(-.088, .02), (-.098, .24), (-.07, .345), (.0, .372), (.066, .345), (.092, .24), (.084, .02)]
            p.poly(body, top, edge=edge, ew=line * .55)
            if not flat:
                p.poly([(-.088, .02), (-.098, .24), (-.07, .345), (-.03, .35), (-.045, .02)], tint(top, .80), .8)
                p.line([(-.088, .035), (.085, .035)], '#1b1714' if coat or wear in ('officer', 'usa') else tint(legs, .7), .022)
                if scarf:
                    p.line([(-.055, .365), (.058, .362)], scarf, .045)
            p.line([(0, .36), (.006, .42)], edge, .062 + line)
            p.line([(0, .36), (.006, .42)], SKIN[skin] if not flat else top, .062)
            if coat:                                           # collar turned up
                p.poly([(-.072, .335), (-.060, .408), (.052, .402), (.070, .335)], coat, edge=edge, ew=line * .5)
            with p.at(.008, .40, -nod):
                p.disc(.004, .066, .078, SKIN[skin] if not flat else top, edge=edge, ew=line * .5)
                if not flat:
                    p.disc(.080, .056, .016, SKIN[skin])
                    p.poly([(.062, .118), (.02, .150), (-.045, .142), (-.080, .095), (-.078, .035), (-.052, .02), (-.045, .078), (-.01, .100), (.045, .098)], HAIR[hair])
                if hat == 'cap':
                    p.poly([(-.092, .088), (-.090, .135), (-.04, .172), (.05, .165), (.088, .122), (.090, .092)], tint(top, .92), edge=edge, ew=line * .5)
                    p.poly([(.06, .092), (.150, .078), (.146, .094), (.085, .108)], tint(top, .6), edge=edge, ew=line * .3)
                elif hat == 'peak':
                    p.poly([(-.095, .100), (-.115, .150), (-.02, .185), (.105, .165), (.095, .100)], tint(top, .95), edge=edge, ew=line * .5)
                    p.box(-.092, .088, .096, .112, '#1c1d22')
                    p.poly([(.05, .092), (.140, .062), (.13, .096)], '#101014')
                elif hat == 'cap2':
                    p.poly([(-.098, .102), (-.06, .168), (.08, .150), (.098, .102)], tint(top, .92), edge=edge, ew=line * .5)
                elif hat == 'flat':
                    p.poly([(-.095, .095), (-.09, .14), (-.01, .165), (.09, .135), (.135, .10), (.08, .098)], '#4a4038', edge=edge, ew=line * .5)
                elif hat == 'brim':
                    p.poly([(-.075, .10), (-.065, .18), (.0, .172), (.065, .18), (.078, .10)], '#33323c', edge=edge, ew=line * .5)
                    p.line([(-.135, .102), (.140, .102)], '#26252e', .026)
                elif hat == 'hard':
                    p.poly([(-.092, .098), (-.075, .160), (-.005, .186), (.07, .160), (.092, .098)], '#f7f3e6', edge=edge, ew=line * .5)
                    p.line([(-.098, .1), (.135, .1)], '#e2dccb', .022)
            if rifle:
                p.line([(-.12, .02), (.03, .62)], '#1a1512', .034)
                p.line([(-.12, .02), (-.055, .28)], '#5a3a22', .044)
            limb(s0, *arm, .165, .155, .070, top if flat else tint(top, 1.10), SKIN[skin] if not flat else top)


def prone(p, x, y, h=5.8, wear='johns', face=1, arm=(168, 8), arm2=(150, 20), leg=(4, -10), leg2=(-4, -6), **k):
    """Lying on the belly; x is the feet, the head points to the right (face=1) or to the left."""
    man(p, x, y, h, wear, arm=arm, arm2=arm2, leg=leg, leg2=leg2, face=face, turn=-90 * face, nod=k.pop('nod', -38), **k)


# --- the ground ------------------------------------------------------------------------
SAND = [(-128, '#1c1108'), (-70, '#3c2510'), (-45, '#5f3d16'), (-30, '#8a5c1e'), (-16, '#b9842a'), (-4, '#e6b846'), (0, '#f0c75c')]


@functools.lru_cache(2)
def _soil(kind='far'):
    """A tile of sand that repeats sideways: 160 ft wide and 180 ft deep, or a fine grain for close pictures."""
    r = np.random.default_rng(31)

    def noise(w, h, size):
        """Soft noise whose left edge meets its right edge, and its top its bottom."""
        fy, fx = np.fft.fftfreq(h)[:, None], np.fft.rfftfreq(w)[None]
        n = np.fft.irfft2(np.fft.rfft2(r.normal(size=(h, w))) * np.exp(-(fx ** 2 + fy ** 2) * (size * 2.2) ** 2), s=(h, w)).astype(np.float32)
        return n / n.std() * .28
    if kind == 'fine':
        a = noise(1024, 1024, 1.2) * .30 + noise(1024, 1024, 5) * .14 + noise(1024, 1024, 60) * .09
        return np.repeat(np.clip(128 + 128 * a, 0, 255).astype(np.uint8)[..., None], 3, 2)
    w, h = 1600, 1800
    y = -np.arange(h) / 10
    hs, cs = [s[0] for s in SAND], [col(s[1]) for s in SAND]
    warp = noise(w, h, 90) * 5 + noise(w, h, 24) * 1.6
    warp *= np.clip(-y[:, None] / 12, 0, 1)
    rows = np.stack([np.interp(y[:, None] + warp, hs, [c[k] * 255 for c in cs]) for k in (2, 1, 0)], 2)
    band = .06 * np.sin((y[:, None] + warp * .9) * 1.15) + .05 * np.sin((y[:, None] + warp * .6) * .37)
    a = rows * (1 + band + noise(w, h, 1.5) * .10 + noise(w, h, 8) * .09)[..., None]
    a = np.clip(a, 0, 255).astype(np.uint8)
    for u, v, s, t in r.random((420, 4)):
        q = (int(u * w), int(20 + v * h))
        cv2.ellipse(a, q, (int(2 + 4 * s * s), int(1 + 3 * s * s)), t * 180, 0, 360, tuple(int(c * (.62 + .7 * t)) for c in a[min(h - 1, q[1]), q[0]].tolist()), -1, cv2.LINE_AA)
    return a


def ground(f, snow=0., dark=1., warm=(1., 1., 1.), top=True, gray=1.4):
    """Paint everything below y = 0: a thin gray skin and the yellow sand under it. dark dims it for the night."""
    f._bake()
    y0 = f.px(0, 0)[1]
    row = int(np.clip(math.floor(y0), 0, H))
    if row < H:
        def warp(tile, ppf, mode):
            m = np.float32([[f.z / ppf, 0, f.px(0, 0)[0]], [0, f.z / ppf, y0 - row]])
            return cv2.warpAffine(tile, m, (W, H - row), flags=cv2.INTER_LINEAR, borderMode=mode)
        part = warp(_soil(), 10, cv2.BORDER_WRAP)
        if f.z > 16:
            part = cv2.multiply(part, warp(_soil('fine'), 30 if f.z < 60 else 90, cv2.BORDER_WRAP), scale=1 / 128)
        if dark != 1 or warm != (1., 1., 1.):
            part = cv2.multiply(part, (warm[2] * dark, warm[1] * dark, warm[0] * dark, 1.))
        f.img = f.img.copy()
        f.img[row:] = part
    if not top:
        return
    x0, x1 = f.cx - W / 2 / f.z - 2, f.cx + W / 2 / f.z + 2
    step = max(.5, 9 / f.z)
    xs = np.arange(math.floor(x0 / step) * step, x1 + step, step)
    wob = lambda x, k, a: a * (math.sin(x * k) + .6 * math.sin(x * k * 2.7 + 1.3) + .4 * math.sin(x * k * 6.1 + 4))
    shade = lambda c, k=1.: tuple(cl(v * dark * w * k) for v, w in zip(col(c)[:3], warm))
    with f.world() as p:
        low = [(x, -gray + wob(x, .9, .16)) for x in xs]
        p.poly([(xs[0], .05)] + [(xs[-1], .05)] + low[::-1], shade('#8d877b'))
        p.line(low, shade('#6e6656'), max(.08, 1.6 / f.z), .7)
        if f.z > 14:                                           # stones, only where they can be seen
            for n in range(int(x0) - 1, int(x1) + 1):
                a, b, c, e = rnd(n % 997 + 5, 1)[0]
                p.disc(n + a, -.15 - (gray - .35) * b, .04 + .10 * c, shade('#aaa396' if e > .5 else '#6d675c'), squash=.7)
            cell = max(1.5, 90 / f.z)
            for i in range(int(x0 / cell) - 1, int(x1 / cell) + 1):
                for j in range(int(-gray / cell) - 1, int((f.cy - H / f.z) / cell) - 1, -1):
                    a, b, c, e = rnd((i * 131 + j * 977) % 99991, 1)[0]
                    if j * cell + b * cell < -gray - .2 and c > .45:
                        p.disc((i + a) * cell, (j + b) * cell, cell * (.02 + .045 * (c - .45)), shade(('#fbe08a', '#8a5a1c', '#c98f2f')[int(e * 3)]), .8, squash=.75)
        if snow > 0:
            hi = [(x, snow * (.95 + wob(x, .35, .14))) for x in xs]
            p.poly([(xs[0], -.12)] + hi + [(xs[-1], -.12)], shade('#eef4fb', 1.0))
            p.poly([(xs[0], -.12)] + [(x, y * .42) for x, y in hi] + [(xs[-1], -.12)], shade('#b9c9de', 1.0))
        else:
            p.line([(x, .04 + wob(x, 1.3, .03)) for x in xs], shade('#b5ae9f'), max(.10, 2 / f.z))


# --- trees and buildings -----------------------------------------------------------------
def pine(p, x, y, h, seed=1, snow=0., far=0.):
    """A tall, thin forest pine: bare trunk, reddish bark above, a small crown. far mixes it into the haze."""
    haze = (.36, .45, .47)
    t = lambda c: tuple(mix(a, b, far) for a, b in zip(col(c)[:3], haze))
    r = rnd(seed, 40)
    bend = (r[0][0] - .5) * h * .05
    at = lambda u: (x + bend * u * u, y + h * u)
    w = h * .011 + .16
    for lo, hi, c in ((0, .45, '#5b4838'), (.40, 1.0, '#a3633c')):
        (a, b), (c1, d1) = at(lo), at(hi)
        p.poly([(a - w * (1.1 - lo), b), (a + w * (1.1 - lo), b), (c1 + w * (1.08 - hi), d1), (c1 - w * (1.08 - hi), d1)], t(c))
        p.line([(a + w * .5, b), (c1 + w * .3 * (1.1 - hi), d1)], t(tint(c, .7)), w * .4)
    for n in range(4):                                         # dead twigs
        a, b = at(.28 + .09 * n)
        q = (r[n][1] - .5) * h * .13
        p.line([(a, b), (a + q, b + abs(q) * .25)], t('#4c3d30'), w * .22)
    for n in range(17):
        u = .56 + .44 * n / 16
        a, b = at(u)
        wide = h * .125 * (1.12 - ((u - .72) / .34) ** 2) * (.72 + .5 * r[n][1])
        dx = (r[n][2] - .5) * wide * .9
        tone = ('#22402c', '#2c5236', '#386442', '#477a4e')[min(3, int(r[n][3] * 2.2 + 1.9 * (u - .5) * 2))]
        blob = [(a + dx + wide * math.cos(q) * (1 + .20 * math.sin(q * 5 + n)), b + wide * .42 * math.sin(q) * (1 + .22 * math.sin(q * 4 + n * 2))) for q in np.linspace(0, 6.28, 18)]
        p.poly(blob, t(tone))
        if snow:
            p.poly([(qx, qy) for qx, qy in blob if qy > b + wide * .05] + [(a + dx - wide * .6, b + wide * .14), (a + dx, b + wide * .06)], t('#eaf1f8'), snow * .92)


def chimney(p, x, y, h=4., snow=0.):
    p.box(x - .55, y, x + .55, y + h, '#8a5a44', edge=INK, ew=.10)
    p.box(x - .75, y + h - .3, x + .75, y + h + .2, '#6d4636', edge=INK, ew=.08)
    if snow:
        p.box(x - .75, y + h + .2, x + .75, y + h + .55, '#f2f7fc', r=.2)


def stove(p, x, y, h=4.2, hot=1.):
    """An iron stove on its tiled base. y is the floor."""
    p.box(x - 1.45, y, x + 1.45, y + .28, '#c96f4a', edge=INK, ew=.06)
    for k in range(5):
        p.line([(x - 1.45 + .58 * k, y), (x - 1.45 + .58 * k, y + .28)], '#7a3a24', .04)
    for s in (-.7, .7):
        p.line([(x + s, y + .28), (x + s * .9, y + .7)], '#17181c', .14)
    p.box(x - .95, y + .62, x + .95, y + h - .25, p.shade(x - .95, 0, x + .95, 0, [(0, '#2a2d34'), (.32, '#5c626e'), (1, '#1a1b20')]), edge=INK, ew=.08, r=.18)
    p.box(x - 1.12, y + h - .35, x + 1.12, y + h, '#3f444e', edge=INK, ew=.07, r=.08)
    p.box(x - .52, y + 1.1, x + .52, y + 1.95, '#15100c', edge='#767c88', ew=.07)
    if hot:
        p.box(x - .42, y + 1.2, x + .42, y + 1.85, (1, .52, .12), hot)
        p.lamp(x, y + 1.5, 3.2, (1, .5, .12), .55 * hot)


def bunk(p, x, y, w=6.6, boards=True, tiers=2, men=()):
    """A double bunk seen from the side."""
    for s in (0, w):
        p.box(x + s - .13, y, x + s + .13, y + tiers * 2.9 + .6, '#7a5230', edge=INK, ew=.05)
    for k in range(tiers):
        b = y + 1.1 + k * 2.9
        p.box(x, b, x + w, b + .22, '#9a6a3c', edge=INK, ew=.04)
        p.box(x + .15, b + .22, x + w - .15, b + .75, '#cfc6b0' if k else '#b9b9ae', edge=INK, ew=.04, r=.15)
        p.box(x + .2, b + .72, x + 1.6, b + 1.15, '#efe9da', edge=INK, ew=.04, r=.15)
        if k in men:
            p.box(x + 1.4, b + .6, x + w - .3, b + 1.35, ('#6b7f9d', '#8c8a62')[k % 2], edge=INK, ew=.05, r=.35)
            p.disc(x + 1.15, b + 1.25, .42, SKIN[k % 2], edge=INK, ew=.05)
            p.poly([(x + .74, b + 1.3), (x + .9, b + 1.7), (x + 1.3, b + 1.72), (x + 1.2, b + 1.45)], HAIR[k % 3])


def planks(p, x0, y0, x1, y1, tone='#a9835a', step=.7, seed=3, up=False):
    r = rnd(seed, 90, 1)[:, 0]
    n = int(math.ceil(((x1 - x0) if up else (y1 - y0)) / step))
    for k in range(n):
        c = tint(tone, .88 + .24 * r[k % 90])
        if up:
            p.box(x0 + k * step, y0, min(x1, x0 + (k + 1) * step), y1, c)
            p.line([(x0 + k * step, y0), (x0 + k * step, y1)], tint(tone, .62), .035)
        else:
            p.box(x0, y0 + k * step, x1, min(y1, y0 + (k + 1) * step), c)
            p.line([(x0, y0 + k * step), (x1, y0 + k * step)], tint(tone, .62), .035)


def block(p, x0, x1, y=2., deep=-2.6):
    """Brick and concrete under a stove or a washroom."""
    p.box(x0, deep, x1, y, '#a7a49c', edge=INK, ew=.10)
    for n in range(26):
        a, b, c, e = rnd(int(x0 * 7) % 500 + n, 1)[0]
        p.disc(x0 + .2 + (x1 - x0 - .4) * a, deep + .2 + (y - deep - .4) * b, .05 + .12 * c, '#8b887f' if e > .4 else '#c2bfb6', squash=.8)


ROOMS = ('#b08a5c', '#9c7c58', '#a88f68', '#8f7a5e')


def hut(p, x0, x1, cut=False, snow=0., seed=1, width=14., stoves=None, wash=None):
    """A barrack on stilts, seen from its long side. Floor two feet above the ground."""
    n = max(1, round((x1 - x0) / width))
    width = (x1 - x0) / n
    mids = [x0 + width * (k + .5) for k in range(n)]
    r = rnd(seed, 60)
    for x in np.arange(x0 + 1.2, x1, 7.):                      # stilts
        p.box(x - .45, -.8, x + .45, 2., '#6d5136', edge=INK, ew=.08)
    for x in mids if stoves is None else stoves:
        block(p, x - 2.2, x + 2.2)
    if wash:
        block(p, *wash)
    p.poly([(x0 - 1.6, 9.7), (x0 + 2.2, 15.4), (x1 - 2.2, 15.4), (x1 + 1.6, 9.7)], '#4c4a50' if not cut else '#2a2220', edge=INK, ew=.16)
    if not cut:
        for x in np.arange(x0, x1, 5.):
            p.line([(x, 9.8), (x + (2 if x < x0 + 3 else 0), 15.2)], '#3a383e', .10)
        planks(p, x0, 2, x1, 10, '#8c6b48', .8, seed)
        for k, x in enumerate(mids):
            for q in (-3.2, 3.2):
                lit = r[k][0 if q < 0 else 1] < .5
                p.box(x + q - 1.5, 4.6, x + q + 1.5, 8.2, '#e9e2d2', edge=INK, ew=.08)
                p.box(x + q - 1.25, 4.85, x + q + 1.25, 7.95, '#ffd98a' if lit and snow else '#3c4a58')
                p.line([(x + q, 4.85), (x + q, 7.95)], '#e9e2d2', .14)
                p.line([(x + q - 1.25, 6.4), (x + q + 1.25, 6.4)], '#e9e2d2', .14)
                for s in (-1, 1):
                    p.box(x + q + s * 2.0 - .45, 4.6, x + q + s * 2.0 + .45, 8.2, '#54705a', edge=INK, ew=.06)
    else:
        p.line([(x0 + 2, 15.1), (x1 - 2, 15.1)], '#7a5a3a', .3)
        for x in np.arange(x0 + 3, x1 - 2, 5.):
            p.line([(x, 9.9), (x + 2.4, 15)], '#6d5034', .22)
            p.line([(x + 4.8, 9.9), (x + 2.4, 15)], '#6d5034', .22)
        for k, x in enumerate(mids):
            a, b = x - width / 2, x + width / 2
            planks(p, a, 2.3, b, 10, ROOMS[k % 4], .77, seed + k)
            p.box(a, 2.3, b, 10, p.shade(0, 10, 0, 2, [(0, '#ffdf9c', .10), (1, '#1a0f08', .42)]))
            washroom = wash and a < (wash[0] + wash[1]) / 2 < b
            if washroom:
                p.box(a + .4, 2.3, b - .4, 10, '#9fb0b0')
                for q in np.arange(a + .4, b - .4, 1.):
                    p.line([(q, 2.3), (q, 10)], '#7f9294', .05)
                for q in (a + 2.6, b - 2.6):
                    p.poly([(q - 1.3, 5.2), (q + 1.3, 5.2), (q + .9, 4.4), (q - .9, 4.4)], '#eef0ea', edge=INK, ew=.07)
                    p.line([(q, 5.2), (q, 6.2), (q + .5, 6.2)], '#8a8f94', .16)
            else:
                bunk(p, a + .5, 2.3, 3.9, men=(0,) if r[k][2] < .3 else ())
                bunk(p, b - 4.4, 2.3, 3.9, men=(1,) if r[k][3] < .3 else ())
                p.line([(x, 6.4), (x, 16.6)], '#23252b', .34)
                stove(p, x, 2.3, 4.0, .8)
            p.lamp(x, 8.8, 8., (1, .80, .46), .55)
            p.box(a - .12, 2, a + .12, 10, '#5a4028')
        p.box(x0 - .1, 1.75, x1 + .1, 2.3, '#7a5a38', edge=INK, ew=.08)
        p.box(x0 - .1, 9.8, x1 + .1, 10.2, '#7a5a38', edge=INK, ew=.08)
        p.box(x1 - .15, 2, x1 + .15, 10, '#5a4028')
    for x in mids if stoves is None else stoves:
        chimney(p, x, 14.6, 3.4, snow)
    if snow:
        p.poly([(x0 - 1.8, 9.9), (x0 + 2.0, 15.9), (x1 - 2.0, 15.9), (x1 + 1.8, 9.9), (x1 + .4, 10.6), (x1 - 3, 14.6), (x0 + 3, 14.6), (x0 - .4, 10.6)] if cut else
               [(x0 - 1.8, 9.8), (x0 + 2.0, 15.9), (x1 - 2.0, 15.9), (x1 + 1.8, 9.8), (x1 + 1.4, 9.3), (x0 - 1.4, 9.3)], '#edf3fa', edge='#b9c9dc', ew=.10)


def fence(p, x, snow=0., back=5):
    """Two ten-foot fences, five feet apart, with coils of barbed wire between them. They run away from us."""
    for q in (x + 5, x):
        posts = [(q + k * 5.2, k * 1.05, 10 * .87 ** k) for k in range(back)]
        for k in range(back - 1, -1, -1):
            a, b, h = posts[k]
            tone = '#5a4632' if k == 0 else '#6d6052'
            p.line([(a, b - (1 if k == 0 else 0)), (a, b + h), (a - 1.5 * .87 ** k, b + h + 1.1 * .87 ** k)], INK if k == 0 else tone, .62 * .87 ** k)
            p.line([(a, b - (1 if k == 0 else 0)), (a, b + h), (a - 1.5 * .87 ** k, b + h + 1.1 * .87 ** k)], tone, .44 * .87 ** k)
            if snow:
                p.disc(a - 1.4 * .87 ** k, b + h + 1.4 * .87 ** k, .42 * .87 ** k, '#f2f7fc')
        for u in np.linspace(.1, 1, 9):
            p.line([(a, b + h * u) for a, b, h in posts], '#c9ced4', .07)
            for a, b, h in posts[:-1]:
                p.line([(a + 2, b + .4 + h * u - .12), (a + 2.3, b + .4 + h * u + .14)], '#dfe3e8', .06)
    for k in range(4):                                         # coils
        a, b, s = x + 2.5 + k * 5.2, k * 1.05, .87 ** k
        for y in (1.3, 3.4):
            p.disc(a, b + y * s, 1.35 * s, None, edge='#aeb4bc', ew=.09)
            p.disc(a + .8 * s, b + y * s, 1.2 * s, None, edge='#8f959d', ew=.07)


def tower(p, x, y=0., s=1., snow=0., lit=False):
    """A forty-foot watchtower."""
    with p.at(x, y, 0, s):
        for a, b in ((-5.4, -3.4), (5.4, 3.4)):
            p.line([(a, 0), (b, 28)], INK, 1.25)
            p.line([(a, 0), (b, 28)], '#7a5a3c', .95)
        for k in range(4):
            u, v = k / 4, (k + 1) / 4
            l, r = mix(-5.4, -3.4, u), mix(5.4, 3.4, u)
            l2, r2 = mix(-5.4, -3.4, v), mix(5.4, 3.4, v)
            p.line([(l, 28 * u), (r2, 28 * v)], '#5f4530', .45)
            p.line([(r, 28 * u), (l2, 28 * v)], '#5f4530', .45)
            p.line([(l2, 28 * v), (r2, 28 * v)], '#6d5038', .55)
        for k in range(26):
            p.line([(-1.0, 1 + k), (.6, 1 + k)], '#8a6a48', .20)
        p.line([(-1.0, 0), (-1.0, 28)], '#8a6a48', .28)
        p.line([(.6, 0), (.6, 28)], '#8a6a48', .28)
        p.box(-5.2, 27.6, 5.2, 28.6, '#5a4028', edge=INK, ew=.12)
        planks(p, -4.8, 28.6, 4.8, 32.2, '#86643f', .6, 9)
        p.box(-4.8, 32.2, 4.8, 36.6, '#1c1a1c' if not lit else '#4a3a22')
        for q in (-4.6, 0, 4.6):
            p.box(q - .25, 32, q + .25, 36.8, '#6d5038', edge=INK, ew=.06)
        p.poly([(-6.6, 36.4), (-4, 40.2), (4, 40.2), (6.6, 36.4)], '#46444a' if not snow else '#e8eff7', edge=INK, ew=.14)
        p.box(-7.0, 32.2, -5.0, 34.2, '#3b3f48', edge=INK, ew=.10, r=.3)
        p.box(5.0, 32.2, 7.0, 34.2, '#3b3f48', edge=INK, ew=.10, r=.3)


def cells(p, x0, x1, snow=0.):
    """The camp jail, cut open."""
    p.box(x0 - 1, -1.6, x1 + 1, .4, '#8f8a80', edge=INK, ew=.12)
    p.box(x0, .4, x1, 11.4, '#7d5344', edge=INK, ew=.16)
    r = rnd(4, 300)
    for k in range(260):
        a, b, c, e = r[k]
        q = x0 + int(a * (x1 - x0) / 1.6) * 1.6
        p.box(q + .06, .5 + int(b * 13) * .82, q + 1.5, .5 + int(b * 13) * .82 + .72, tint('#8f5f4c', .8 + .5 * c), .8)
    n = 6
    w = (x1 - x0 - 2) / n
    for k in range(n):
        a = x0 + 1 + k * w
        p.box(a + .4, 1, a + w - .4, 10.4, p.shade(0, 10, 0, 1, [(0, '#8d8b84'), (1, '#4c4a48')]), edge=INK, ew=.10)
        p.box(a + w / 2 - 1, 7.4, a + w / 2 + 1, 9.2, '#a9c4dc', edge=INK, ew=.08)
        for q in (-.5, 0, .5):
            p.line([(a + w / 2 + q, 7.4), (a + w / 2 + q, 9.2)], '#22252b', .16)
        p.box(a + .8, 2.2, a + 5.6, 2.7, '#7a5a3a', edge=INK, ew=.06)
        p.line([(a + 1.2, 1), (a + 1.2, 2.2)], '#5a4028', .2)
        p.line([(a + 5.2, 1), (a + 5.2, 2.2)], '#5a4028', .2)
    p.poly([(x0 - 1.6, 11.2), (x0 + 2, 15.4), (x1 - 2, 15.4), (x1 + 1.6, 11.2)], '#544b48' if not snow else '#e9f0f8', edge=INK, ew=.16)


# --- the whole camp, prepared once ----------------------------------------------------------
@functools.lru_cache(None)
def camp(season='summer', way='harry'):
    """Everything above the ground. way: 'harry' runs north under the jail, 'tom' and 'dick' run west straight into the woods."""
    snow = season == 'winter'

    def paint(p):
        r = rnd(17, 400)
        for k in range(150):                                   # the woods behind the camp
            a, b, c, e = r[k]
            x = -160 + 670 * (k + a) / 150
            if way == 'harry' and FENCE2 + 8 < x < WOODS - 3:  # the open strip between the fence and the woods
                for q in range(3):
                    pine(p, x + q * 1.5, 2.8, 5.0 + 2.2 * r[k + 50 * q][1], 100 + k + 300 * q, snow * .8, .84)
                continue
            pine(p, x, 1.5, 36 + 16 * b, 100 + k, snow * .8, .60 - .22 * c)
        for k in range(230):                                   # bushes at the edge of the woods
            a, b, c, e = r[k % 150]
            x = -168 + 690 * (k + a) / 230
            tone = tuple(mix(u, v, .45 + .2 * c) for u, v in zip(col(('#4d6146', '#5b6d4a', '#43583f')[k % 3])[:3], (.50, .58, .58)))
            if way == 'harry' and FENCE2 + 8 < x < WOODS - 3:
                continue
            p.disc(x, .4, 2.0 + 1.8 * b, tone, squash=.8 + .4 * e)
            if snow:
                p.disc(x - .3, 1.3 + 1.1 * b, 1.4 + 1.1 * b, '#dce6f1', .8, squash=.45)
        if way == 'harry':                                     # a bare field behind the last fence
            a, b = FENCE2 + 4, WOODS + 2
            p.poly([(a, 0), (b, 0), (b, 3.0), ((a + b) / 2, 3.3), (a, 2.9)], '#cbd8e7' if snow else '#8f9a7c')
            for k in range(26):
                p.disc(a + 1 + (b - a - 2) * r[k][0], 3.0 + .3 * r[k][1], .5 + .7 * r[k][2], '#7b8a84' if not snow else '#9fb0c2', .8, squash=.7)
        if way == 'wild':                                      # the same place today
            for k in range(34):
                a, b, c, e = r[200 + k]
                pine(p, -150 + 660 * (k + a) / 34, -.2, 46 + 20 * b, 500 + k, snow, .10 + .2 * (c > .5))
            return
        tower(p, 108, 2, .62, snow)
        if way == 'harry':
            hut(p, -160, -118, False, snow, 6)
            fence(p, FENCE, snow)
            fence(p, FENCE2, snow)
            cells(p, *JAIL, snow)
            tower(p, TOWER, 0, 1, snow, True)
        else:
            fence(p, 150, snow)
            tower(p, 158, 0, 1, snow, True)
        for q in range(4):                                     # the warning wire, knee high
            p.box(WIRE + q * 6 - .14, q * .9 - .3, WIRE + q * 6 + .14, q * .9 + 2.4, '#d9c9a0', edge=INK, ew=.05)
        p.line([(WIRE + q * 6, q * .9 + 2.3) for q in range(4)], '#f2f2f2', .10)
        if way != 'dick':
            for k in range(46):
                a, b, c, e = r[200 + k]
                x = (WOODS if way == 'harry' else 300) + 1.5 + (k + a) * (3.4 if way == 'harry' else 4.8)
                pine(p, x, -.2, 50 + 20 * b, 300 + k, snow, .25 * (c > .55))
    return Art(-165, -3, 520, 76, 12, paint)


@functools.lru_cache(None)
def barrack(cut=True, snow=False):
    """Hut 104 on its own, with the stove of Harry at x = 0."""
    return Art(-100, -4, 12, 22, 24, lambda p: hut(p, -91, 7, cut, float(snow), 2, stoves=[-84, -70, -42, -28, -14, 0], wash=(-61, -51)))


@functools.lru_cache(None)
def fronttrees(snow=True):
    """Big trunks for close pictures at the edge of the woods."""
    def paint(p):
        for k in range(9):
            a, b, c, e = rnd(60 + k, 1)[0]
            pine(p, 4 + k * 7 + 3 * a, -.3, 58 + 12 * b, 70 + k, float(snow), .16 * (k % 2))
    return Art(-8, -2, 72, 74, 20, paint)


# --- the tunnel ---------------------------------------------------------------------------
WOOD = ('#b98a52', '#a87a45', '#c79a62', '#9c6f3d')


def cans(p, x0, x1, y, r=.17, step=.42, k=1.):
    """Milk cans joined into an air pipe."""
    n = int(math.ceil((x1 - x0) / step))
    for i in range(n):
        a = x0 + i * step
        p.box(a, y - r, min(x1, a + step), y + r, p.shade(0, y + r, 0, y - r, [(0, '#8d97a3'), (.3, '#e9eef4'), (1, '#58616d')]), k)
        p.line([(a, y - r * 1.12), (a, y + r * 1.12)], '#39404a', .035, k)


def tunnel(f, x0, x1, lit=1., pipe=True, rails=True, wire=True, boards=1., lamp='bulb', rope=True, fat=0., head=True, y=0.):
    """The tunnel between two places, drawn sharp at any size. lit runs from 0 to 1, or is a function of x."""
    glow = lit if callable(lit) else (lambda x: lit)
    a, b = max(x0, f.cx - W / 2 / f.z - 3), min(x1, f.cx + W / 2 / f.z + 3)
    if b <= a:
        return
    top, low = ROOF + y, FLOOR + y
    close = f.z > 13
    with f.world() as p:
        thick = max(.16, 1.4 / f.z)
        p.box(a, low - thick, b, top + thick, '#2a1a0e')
        g = glow((a + b) / 2)
        p.box(a, low, b, top, p.shade(0, top, 0, low, [(0, tint('#8a6236', .35 + .75 * g)), (1, tint('#5a3c20', .35 + .75 * g))]))
        if close:
            for n in range(int(math.floor(a / .5)), int(math.ceil(b / .5))):
                x, v = n * .5, .32 + .78 * glow(n * .5)
                if x < x0 - .01 or x + .5 > x1 + .01:
                    continue
                if (n * 7 % 11) / 11 < boards:
                    c = WOOD[(n * 5 + n // 3) % 4]
                    p.box(x + .02, low, x + .48, top, p.shade(0, top, 0, low, [(0, tint(c, .98 * v)), (.5, tint(c, .82 * v)), (1, tint(c, .55 * v))]))
                    p.line([(x + .16, low + .1), (x + .15, top - .1)], tint(c, .5 * v), .018, .6)
                    p.box(x + .015, top, x + .485, top + .13, tint('#dcb27a', v), edge='#2a1a0e', ew=.02)
                    p.box(x + .015, low - .13, x + .485, low, tint('#dcb27a', v), edge='#2a1a0e', ew=.02)
        else:
            p.box(a, low, b, top, tuple(mix(u, v, g) for u, v in zip((.30, .20, .11), (.95, .70, .38))), .9)
            p.line([(a, top + .1), (b, top + .1)], tint('#dcb27a', .4 + .7 * g), .16)
            p.line([(a, low - .1), (b, low - .1)], tint('#dcb27a', .4 + .7 * g), .16)
        if head and abs(b - x1) < .01:
            p.box(x1 - .05, low, x1 + .12, top, '#e3b24a')
        if rails:
            p.line([(a, low + .10), (b, low + .10)], tint('#7a4e28', .5 + .7 * g), .10)
            if close:
                for n in range(int(a / 1.5), int(b / 1.5) + 1):
                    if x0 < n * 1.5 < x1:
                        p.box(n * 1.5 - .1, low, n * 1.5 + .1, low + .07, tint('#4e3018', .5 + .6 * g))
        if pipe:
            cans(p, a, b, low - .36, k=1.) if close else p.line([(a, low - .36), (b, low - .36)], '#aeb8c4', .26)
        if rope and close:
            p.line([(a, low + .26), (b, low + .26)], tint('#e8d7a8', .4 + .7 * g), .045)
        if wire:
            p.line([(x, top - .10 - .10 * abs(math.sin(x * math.pi / 10))) for x in np.arange(a, b + .5, .5)], '#17130f', .045)
        gap = 10
        for n in range(int(a / gap) - 1, int(b / gap) + 2):
            x = n * gap + 5
            if not x0 + .5 < x < x1 - .5:
                continue
            v = glow(x)
            if lamp == 'bulb' and wire:
                p.line([(x, top - .12), (x, top - .30)], '#17130f', .05)
                p.disc(x, top - .42, .13, mix_c('#5a5346', '#fff4cf', v), edge='#17130f', ew=.02)
                if v > .02:
                    p.lamp(x, top - .5, 6.5, (1, .80, .44), .62 * v)
                    p.lamp(x, top - .42, .8, (1, .95, .75), .9 * v)
            if fat > 0:
                fatlamp(p, x + 2, low, .42, fat, f.t + n)


def mix_c(a, b, u):
    return tuple(mix(x, y, cl(u)) for x, y in zip(col(a)[:3], col(b)[:3]))


def fatlamp(p, x, y, s=1., k=1., t=0.):
    """A tin with mutton fat and a wick. s is the height of the tin in feet."""
    p.box(x - .55 * s, y, x + .55 * s, y + .62 * s, p.shade(x - .55 * s, 0, x + .55 * s, 0, [(0, '#5d6570'), (.35, '#e3e9f0'), (1, '#4a515b')]), edge=INK, ew=.03 * s)
    p.box(x - .5 * s, y + .5 * s, x + .5 * s, y + .64 * s, '#efe3b8')
    if k > 0:
        q = .1 * math.sin(t * 9) + .06 * math.sin(t * 23)
        p.line([(x, y + .6 * s), (x + .02 * s, y + .82 * s)], '#2a1a10', .05 * s)
        p.poly([(x - .14 * s, y + .80 * s), (x + (.02 + q * .4) * s, y + (1.5 + q) * s), (x + .15 * s, y + .82 * s), (x, y + .72 * s)], (1, .66, .16), k)
        p.poly([(x - .07 * s, y + .82 * s), (x + (.01 + q * .2) * s, y + (1.18 + q * .5) * s), (x + .07 * s, y + .82 * s)], (1, .95, .7), k)
        p.lamp(x, y + 1.0 * s, 4.6 * s + 2.2, (1, .62, .20), (.62 + q) * k)


def shaft(f, x=0., y0=FLOOR, y1=2., lit=1., ladder=True):
    """A shaft two feet square, boxed with boards, with rungs to climb."""
    with f.world() as p:
        p.box(x - 1.2, y0, x + 1.2, y1, '#24160c')
        step = .5
        for n in range(int((y1 - y0) / step)):
            a = y0 + n * step
            c = WOOD[(n * 5 + n // 3) % 4]
            v = .35 + .7 * (lit(a) if callable(lit) else lit)
            p.box(x - 1, a + .02, x + 1, a + step - .02, p.shade(x - 1, 0, x + 1, 0, [(0, tint(c, .50 * v)), (.5, tint(c, .92 * v)), (1, tint(c, .55 * v))]))
            for s in (-1, 1):
                p.box(x + s * 1.09 - .09, a + .02, x + s * 1.09 + .09, a + step - .02, tint('#dcb27a', v), edge='#24160c', ew=.02)
        if ladder:
            for a in np.arange(y0 + .8, y1 - .4, 1.):
                p.line([(x + .28, a), (x + .92, a)], INK, .19)
                p.line([(x + .28, a), (x + .92, a)], '#e2bb82', .12)
            p.line([(x + .28, y0), (x + .28, y1 - .4)], '#c99c62', .10)
            p.line([(x + .92, y0), (x + .92, y1 - .4)], '#c99c62', .10)


def cart(p, x, y=FLOOR, sand=0., t=0., w=3.6):
    """The trolley: a plank bed on wooden wheels. x is its middle."""
    for s in (-1, 1):
        q = x + s * w * .34
        p.disc(q, y + .24, .16, '#8a5a30', edge=INK, ew=.04)
        p.line([(q - .12 * math.cos(-x * 6), y + .24 - .12 * math.sin(-x * 6)), (q + .12 * math.cos(-x * 6), y + .24 + .12 * math.sin(-x * 6))], '#2a1a0e', .03)
    p.box(x - w / 2, y + .36, x + w / 2, y + .50, '#c79a62', edge=INK, ew=.04)
    if sand:
        for s in (-1, 1):
            p.box(x + s * w * .24 - .72, y + .5, x + s * w * .24 + .72, y + 1.05, '#8f6436', edge=INK, ew=.04)
            p.poly([(x + s * w * .24 - .70, y + 1.02), (x + s * w * .24 - .2, y + 1.02 + .34 * sand), (x + s * w * .24 + .25, y + 1.02 + .30 * sand), (x + s * w * .24 + .70, y + 1.02)], '#f0c450', edge='#8a5a1c', ew=.03)


def rider(p, x, y=FLOOR, t=0., wear='civil', face=1, bag=True, sand=False, **k):
    """A man flat on the trolley, pulled along by a rope. x is the middle of the cart."""
    cart(p, x, y, t=t)
    b = .02 * math.sin(t * 13)
    prone(p, x - 2.95 * face, y + .86 + b, 5.7, wear, face, arm=(158, 6), arm2=(166, 4), leg=(2, -14 + 3 * math.sin(t * 3)), leg2=(-3, -8), hat=k.pop('hat', None), **k)
    if bag:
        p.box(x + 2.5 * face - .32, y + .10, x + 2.5 * face + .32, y + .52, '#6d4a2c', edge=INK, ew=.04, r=.08)


def room(p, x0, x1, y0, y1, seed=1, lit=1.):
    """A small boarded room under the ground."""
    p.box(x0 - .22, y0 - .22, x1 + .22, y1 + .22, '#24160c')
    r = rnd(seed, 60, 1)[:, 0]
    n = int(math.ceil((x1 - x0) / .5))
    w = (x1 - x0) / n
    for k in range(n):
        c = WOOD[int(r[k % 60] * 4)]
        p.box(x0 + k * w + .02, y0, x0 + (k + 1) * w - .02, y1, p.shade(0, y1, 0, y0, [(0, tint(c, .86 * lit)), (1, tint(c, .52 * lit))]))
        for y in (y0 - .11, y1 + .11):
            p.box(x0 + k * w + .02, y - .1, x0 + (k + 1) * w - .02, y + .1, tint('#dcb27a', lit), edge='#24160c', ew=.02)
    p.lamp((x0 + x1) / 2, y1 - .5, (y1 - y0) * 1.2, (1, .80, .44), .6 * lit)
    p.disc((x0 + x1) / 2, y1 - .45, .14, '#fff4cf', edge=INK, ew=.02)


def pump(p, x, y, t, person=True, wear='johns', s=1.):
    """The air pump: canvas bags squeezed back and forth in a wooden frame, worked like a rowing machine."""
    u = .5 + .5 * math.sin(t * 2.6)
    with p.at(x, y, 0, s):
        p.box(-2.6, 0, 2.7, .16, '#8f6436', edge=INK, ew=.04)
        p.box(-2.6, .16, -2.35, 1.75, '#7a5230', edge=INK, ew=.04)
        p.box(.95, .16, 1.2, 1.75, '#7a5230', edge=INK, ew=.04)
        m = mix(-1.55, .1, u)
        for a, b in ((-2.35, m), (m + .22, .95)):              # two bags: one breathes in while the other breathes out
            n = 6
            q = [(mix(a, b, k / n), 1.45 + (.16 if k % 2 else -.10)) for k in range(n + 1)]
            p.poly(q + [(x_, .32 - (yy - 1.45)) for x_, yy in q[::-1]], '#a59a6c', edge=INK, ew=.05)
            for k in range(1, n):
                x_ = mix(a, b, k / n)
                p.line([(x_, .38), (x_, 1.42)], '#6d6542', .05)
        p.box(m, .2, m + .22, 1.7, '#c79a62', edge=INK, ew=.05)
        for yy in (.5, 1.25):                                  # hockey sticks for the handles
            p.line([(m + .2, yy), (m + 2.5, yy)], INK, .17)
            p.line([(m + .2, yy), (m + 2.5, yy)], '#e2bb82', .11)
        p.line([(m + 2.5, .35), (m + 2.5, 1.4)], '#e2bb82', .13)
        if person:
            man(p, m + 4.05 + .5 * u, .16, 5.4, wear, arm=(62 + 20 * (1 - u), 24 * u), arm2=(66 + 20 * (1 - u), 20 * u), leg=(84, -40), leg2=(78, -30), face=-1, lean=-4 - 12 * u)


# --- close rooms, prepared once --------------------------------------------------------------
@functools.lru_cache(None)
def door(kind):
    """One room with its secret: 'stove' (Harry), 'corner' (Tom) or 'drain' (Dick). Twenty-eight feet wide, floor at y = 2.3, the shaft at x = 0."""
    def paint(p):
        for x in (-12.6, -7.6, 7.6, 12.6):
            p.box(x - .5, -.9, x + .5, 1.8, '#6d5136', edge=INK, ew=.08)
        wide = 2.4 if kind == 'stove' else 2.8 if kind == 'corner' else 5.6
        if kind != 'plain':
            block(p, -wide, wide)
        tone = dict(stove='#a9835a', corner='#6f5a44', drain='#93a8aa', plain='#a88f68')[kind]
        planks(p, -14, 2.3, 14, 10.4, tone, .72, 5)
        p.box(-14, 2.3, 14, 10.4, p.shade(0, 10.4, 0, 2.3, [(0, '#ffe0a0', .14), (1, '#160c06', .40)]))
        if kind == 'stove':
            bunk(p, -13.2, 2.3, 6.4, men=(1,))
            bunk(p, 6.9, 2.3, 6.4, men=())
            p.box(-5.6, 6.4, -3.0, 9.2, '#e9e2d2', edge=INK, ew=.08)
            p.box(-5.35, 6.65, -3.25, 8.95, '#8fb6cf')
            p.line([(-4.3, 6.6), (-4.3, 9)], '#e9e2d2', .14)
            for k, c in enumerate(('#667c9e', '#a58e63', '#8d9098')):
                p.poly([(3.2 + k * 1.1, 9.0), (3.9 + k * 1.1, 9.0), (4.1 + k * 1.1, 6.6), (3.0 + k * 1.1, 6.6)], c, edge=INK, ew=.06)
            p.line([(2.8, 9.1), (6.4, 9.1)], '#5a4028', .16)
            p.lamp(0, 9.4, 9, (1, .80, .46), .5)
        elif kind == 'plain':
            bunk(p, -13.2, 2.3, 6.4, men=(0,))
            bunk(p, 6.9, 2.3, 6.4, men=(1,))
            p.box(-2.2, 6.2, 2.2, 9.2, '#e9e2d2', edge=INK, ew=.08)
            p.box(-1.95, 6.45, 1.95, 8.95, '#8fb6cf')
            p.line([(0, 6.4), (0, 9)], '#e9e2d2', .14)
            p.lamp(0, 9.4, 9, (1, .80, .46), .45)
        elif kind == 'corner':
            p.box(1.5, 2.3, 4.6, 16, '#8a5a44', edge=INK, ew=.10)
            for a in range(17):
                for b in range(4):
                    p.box(1.6 + b * .78 - (.38 if a % 2 else 0) + .02, 2.4 + a * .5, min(4.5, 1.6 + b * .78 + .72 - (.38 if a % 2 else 0)), 2.84 + a * .5, tint('#a26a50', .8 + .4 * rnd(a * 9 + b, 1)[0][0]))
            p.box(-11.4, 2.3, -7.6, 9.2, '#5a4634', edge=INK, ew=.10)
            p.disc(-8.1, 5.6, .16, '#d9b45a')
            p.box(7.4, 2.3, 11.4, 9.2, '#5a4634', edge=INK, ew=.10)
            p.disc(7.9, 5.6, .16, '#d9b45a')
            p.box(-14, 2.3, 14, 10.4, '#05040a', .34)
            p.lamp(-9.4, 9.6, 7, (1, .80, .46), .55)
        else:
            for a in np.arange(-14, 14, 1.):
                p.line([(a, 2.3), (a, 7.2)], '#74898c', .05)
            for b in np.arange(2.3, 7.3, 1.):
                p.line([(-14, b), (14, b)], '#74898c', .05)
            p.box(-14, 7.2, 14, 7.45, '#5f7678')
            for x in (-11, -7.4, 7.4, 11):
                p.poly([(x - 1.4, 5.4), (x + 1.4, 5.4), (x + 1.0, 4.5), (x - 1.0, 4.5)], '#f3f4ee', edge=INK, ew=.07)
                p.line([(x, 5.4), (x, 6.5), (x + .55, 6.5), (x + .55, 6.2)], '#7d858c', .15)
                p.line([(x, 4.5), (x, 2.3)], '#8b949b', .18)
                p.box(x - .9, 7.7, x + .9, 9.6, '#c8dbe2', edge=INK, ew=.07)
            p.lamp(0, 9.6, 9, (.9, .95, 1), .35)
        p.box(-14, 1.8, 14, 2.3, '#7a5a38' if kind != 'drain' else '#8e9a98', edge=INK, ew=.08)
        p.box(-14, 10.4, 14, 10.9, '#6d5034', edge=INK, ew=.08)
        for x in (-14, 14):
            p.box(x - .25, 1.8, x + .25, 10.9, '#5a4028', edge=INK, ew=.07)
        p.poly([(-15.4, 10.6), (-10, 16), (10, 16), (15.4, 10.6)], '#3d3a40', edge=INK, ew=.14)
    return Art(-16, -3.4, 16, 17, 56, paint)


# --- small things ------------------------------------------------------------------------------
def mike(p, x, y, t, s=1., live=1., reach=9., colour=(1, .36, .28)):
    """A listening device in the ground, with the reach of its hearing."""
    for n in range(3):
        u = (t * .55 + n / 3) % 1
        p.disc(x, y, reach * u, None, .75 * live * (1 - u), edge=colour, ew=.16 * s)
    p.line([(x, y), (x, 0)], '#1a1a1e', .14 * s)
    p.box(x - .42 * s, y - .7 * s, x + .42 * s, y + .7 * s, '#4c525e', edge=INK, ew=.08 * s, r=.3 * s)
    p.disc(x, y + .25 * s, .26 * s, '#c9d0da', edge=INK, ew=.05 * s)
    p.disc(x, y - .32 * s, .10 * s, colour if live else '#5a2a24')


def light(f, x, y, x1, y1, half=.12, a=.20, colour=(1, .95, .74)):
    """A searchlight or a torch: a soft cone from (x, y) towards (x1, y1)."""
    an, d = math.atan2(y1 - y, x1 - x), math.hypot(x1 - x, y1 - y)
    with f.world() as p:
        for k in (1., .72, .44):
            q = [(x, y)] + [(x + d * math.cos(an + half * k * s), y + d * math.sin(an + half * k * s)) for s in (-1, -.5, 0, .5, 1)]
            g = C.RadialGradient(x, y, 0, x, y, d)
            g.add_color_stop_rgba(0, *colour, a)
            g.add_color_stop_rgba(.7, *colour, a * .6)
            g.add_color_stop_rgba(1, *colour, 0)
            p.poly(q, g)
        p.lamp(x, y, d * .05 + .8, colour, .9 * min(1, a * 4))


def heap(p, x, y, w, h, tone='#f0c450', seed=3, a=1.):
    """A pile of yellow sand."""
    r = rnd(seed, 40)
    pts = [(x - w / 2 + w * k / 20, y + h * (1 - abs(k / 10 - 1) ** 1.35) * (1 + .06 * math.sin(k * 2.3 + seed))) for k in range(21)]
    p.poly(pts, p.shade(x - w / 2, y + h, x + w / 2, y, [(0, tint(tone, 1.08)), (.5, tone), (1, tint(tone, .62))]), a, edge='#8a5a1c', ew=max(.03, h * .012))
    for b, c, e, g in r:
        q = b * 2 - 1
        p.disc(x + q * w * .46, y + h * (1 - abs(q) ** 1.35) * c * .92, h * (.008 + .016 * e), '#fff0b0' if g > .5 else '#b07a26', a)


def board(p, x, y, w=2., h=.5, turn=0., tone='#c79a62', a=1.):
    """A bed board, two feet long. (x, y) is its middle."""
    with p.at(x, y, turn):
        p.box(-w / 2, -h / 2, w / 2, h / 2, p.shade(0, h / 2, 0, -h / 2, [(0, tint(tone, 1.12)), (1, tint(tone, .78))]), a, edge=INK, ew=.04)
        for q in (-.12, .10):
            p.line([(-w / 2 + .1, q * h * 2), (w / 2 - .1, q * h * 2 + .02)], tint(tone, .62), .02, .7 * a)


def can(p, x, y, s=1., turn=0., open_=False, name=True):
    """An empty milk can, s units tall."""
    with p.at(x, y, turn, s):
        p.box(-.34, 0, .34, 1, p.shade(-.34, 0, .34, 0, [(0, '#5d6570'), (.3, '#eef3f8'), (.62, '#aab4c0'), (1, '#4a515b')]), edge=INK, ew=.03)
        p.box(-.34, .20, .34, .78, p.shade(-.34, 0, .34, 0, [(0, '#8a2f22'), (.3, '#e2614a'), (1, '#6d2218')]))
        for q in (.06, .12, .88, .94):
            p.line([(-.34, q), (.34, q)], '#6b7480', .018)
        p.disc(0, 1, .34, '#cdd6df' if not open_ else '#23272e', edge=INK, ew=.03, squash=.26)
        if name:
            p.box(-.24, .38, .24, .60, '#f6efdc')


def penguin(p, x, y, h=2.6, tilt=0., face=1):
    """The bird they were named after."""
    with p.at(x, y, tilt, h, sx=h * face):
        for s in (-.13, .10):
            p.poly([(s - .07, 0), (s + .16, 0), (s + .10, .06), (s - .03, .07)], '#f0a02c', edge=INK, ew=.018)
        p.poly([(-.24, .06), (-.40, .0), (-.20, .16)], '#1d2028', edge=INK, ew=.018)
        body = [(.26 * math.cos(a) * (1.02 if math.sin(a) < .2 else .90), .42 + .38 * math.sin(a)) for a in np.linspace(0, 6.28, 28)]
        p.poly(body, '#23262f', edge=INK, ew=.022)
        p.poly([(.05 + .19 * math.cos(a), .38 + .31 * math.sin(a)) for a in np.linspace(0, 6.28, 26)], '#f6f4ec')
        p.poly([(-.10, .64), (-.30, .34), (-.24, .22), (-.04, .52)], '#2f3440', edge=INK, ew=.018)
        p.disc(.03, .86, .135, '#23262f', edge=INK, ew=.022)
        p.disc(.09, .82, .075, '#f6f4ec')
        p.disc(.06, .89, .022, '#f6f4ec')
        p.poly([(.14, .89), (.30, .85), (.14, .82)], '#f0a02c', edge=INK, ew=.016)


def motorcycle(p, x, y, s=1., turn=0.):
    """A plain old motorcycle, about seven feet long."""
    with p.at(x, y, turn, s):
        for q in (-2.2, 2.3):
            p.disc(q, 1.05, 1.05, '#15161a', edge=INK, ew=.06)
            p.disc(q, 1.05, .78, '#8d97a3')
            p.disc(q, 1.05, .70, '#2a2d34')
            for k in range(8):
                a = k * math.pi / 8
                p.line([(q - .72 * math.cos(a), 1.05 - .72 * math.sin(a)), (q + .72 * math.cos(a), 1.05 + .72 * math.sin(a))], '#aab4c0', .03)
            p.disc(q, 1.05, .18, '#c9d0da', edge=INK, ew=.04)
        for a, b, w in (((-2.2, 1.05), (-.4, 1.0), .16), ((-2.2, 1.05), (-.9, 2.3), .14), ((-.9, 2.3), (1.4, 2.6), .18), ((-.4, 1.0), (1.3, 2.3), .16), ((2.3, 1.05), (1.45, 3.1), .20)):
            p.line([a, b], INK, w + .10)
            p.line([a, b], '#4a5a44', w)
        p.box(-.75, .62, .75, 1.75, '#7d858f', edge=INK, ew=.06, r=.2)
        for k in range(5):
            p.line([(-.45, 1.75 + .13 * k), (.55, 1.75 + .13 * k)], '#c9d0da', .08)
        p.poly([(-.6, 2.35), (-.2, 3.0), (1.1, 3.05), (1.45, 2.6), (.9, 2.35)], '#5d7050', edge=INK, ew=.07)
        p.poly([(-1.9, 2.35), (-.7, 2.45), (-.6, 2.7), (-1.6, 2.72)], '#3a2618', edge=INK, ew=.06)
        p.line([(1.45, 3.1), (1.0, 3.5), (.65, 3.45)], INK, .16)
        p.disc(1.85, 2.85, .30, '#f4eccb', edge=INK, ew=.06)
        p.line([(-.3, .8), (-2.7, .75)], '#aab4c0', .18)
        p.line([(-.2, .7), (-.9, 0)], INK, .10)


def camera(p, x, y, s=1., face=1, flash=0.):
    """A folding camera on a tripod. y is the floor."""
    with p.at(x, y, 0, s, sx=s * face):
        for q in (-1.3, 0.1, 1.3):
            p.line([(0, 4.1), (q, 0)], INK, .20)
            p.line([(0, 4.1), (q, 0)], '#8a5f36', .13)
        p.box(-.9, 4.1, .4, 5.3, '#2a2420', edge=INK, ew=.06)
        p.poly([(.4, 4.25), (1.0, 4.4), (1.0, 5.0), (.4, 5.15)], '#5a3a2a', edge=INK, ew=.05)
        p.box(1.0, 4.42, 1.35, 4.98, '#8d97a3', edge=INK, ew=.05)
        if flash > 0:
            p.lamp(.2, 6.0, 9, (1, 1, .92), flash)
        p.line([(.1, 5.3), (.1, 5.7)], '#8d97a3', .10)
        p.disc(.1, 6.0, .40, '#dfe6ee' if flash <= 0 else '#ffffff', edge=INK, ew=.05)


# --- the theater -----------------------------------------------------------------------------
SEATS = [(-35.2 + k * 3.2, 7.4 - k * .29) for k in range(17)]    # back row first: the floor slopes down to the stage


def sitter(p, x, y, wear='blue', face=1, t=0., laugh=0., nod=0., arm=None, h=5.8, **k):
    """Somebody on a chair whose seat stands on the floor at (x, y)."""
    b = .06 * abs(math.sin(t * 7)) * laugh
    a = arm or ((34 + 20 * laugh * abs(math.sin(t * 7)), 70), (30, 60))
    man(p, x, y + b, h, wear, arm=a[0], arm2=a[1], leg=(82, -82), leg2=(76, -80), face=face, lean=-4 + 10 * laugh * math.sin(t * 7), nod=nod, **k)


def chair(p, x, y, face=1, tone='#8a5f36'):
    p.box(x - .85, y + 1.35, x + .75, y + 1.6, tone, edge=INK, ew=.05)
    for q in (-.7, .6):
        p.line([(x + q, y), (x + q, y + 1.4)], INK, .17)
        p.line([(x + q, y), (x + q, y + 1.4)], tone, .11)
    p.line([(x - .8 * face, y + 1.5), (x - 1.05 * face, y + 3.1)], INK, .30)
    p.line([(x - .8 * face, y + 1.5), (x - 1.05 * face, y + 3.1)], tone, .22)


@functools.lru_cache(None)
def theater():
    """The camp theater cut open: a sloping floor with an empty space under it, and a stage on the right."""
    def paint(p):
        p.box(-41, 0, 47, 21, '#2a1f18')
        planks(p, -40, 3, 46, 21, '#7d5f42', .9, 6)
        p.box(-40, 3, 46, 21, p.shade(0, 21, 0, 3, [(0, '#1a0f08', .55), (.5, '#1a0f08', .15), (1, '#1a0f08', .40)]))
        p.poly([(-41, -1), (-41, 7.6), (18.5, 2.3), (18.5, -1)], '#1b130d')                           # the space below the seats
        for k in range(12):
            x = -38.5 + k * 5
            p.line([(x, 0), (x, 7.4 - (x + 38.5) * .091)], '#6d5034', .42)
        p.poly([(-41, 7.9), (18.5, 2.6), (18.5, 2.1), (-41, 7.4)], '#a5784a', edge=INK, ew=.08)
        p.box(18.5, -1, 47, 4.6, '#5a4028', edge=INK, ew=.10)                                         # the stage
        planks(p, 18.6, .2, 46.9, 4.2, '#6d4e30', .5, 8, True)
        p.box(18, 4.2, 47, 4.8, '#c79a62', edge=INK, ew=.08)
        p.box(25, 4.8, 44, 16.5, '#c9b68a', edge=INK, ew=.12)                                         # painted scenery
        p.box(28, 8, 32, 14, '#8fb6cf', edge='#f3ead2', ew=.5)
        p.line([(30, 8), (30, 14)], '#f3ead2', .3)
        p.box(37, 4.8, 41, 13.6, '#7a4a34', edge='#f3ead2', ew=.4)
        p.disc(40.3, 9, .25, '#e9c65a')
        for n in range(4):
            p.poly([(20.4 + n * 1.0, 19.5), (21.4 + n * 1.0, 19.5), (21.6 + n * .9, 4.8), (20.4 + n * .9, 4.8)], ('#9c2a2a', '#7d1f22')[n % 2])
            p.poly([(43.2 + n * .95, 19.5), (44.1 + n * .95, 19.5), (44.1 + n * .95, 4.8), (43.2 + n * .95, 4.8)], ('#9c2a2a', '#7d1f22')[n % 2])
        p.box(19.6, 17.2, 47, 20.4, '#9c2a2a', edge=INK, ew=.10)
        for n in range(9):
            p.disc(21.2 + n * 3.1, 17.3, 1.5, '#8a2426', edge=INK, ew=.08, squash=.7)
        for n in range(8):
            p.disc(20 + n * 3.1, 4.75, .32, '#ffe39a')
        p.lamp(33, 11, 17, (1, .86, .55), .55)
        for k in range(18):
            x = -40 + k * 5
            p.line([(x, 21), (x + 2.5, 21 + min(7, 3 + .5 * (k if k < 9 else 17 - k)))], '#5a4028', .3)
        p.poly([(-43.5, 20.6), (3, 29.5), (49.5, 20.6), (49.5, 21.4), (3, 31), (-43.5, 21.4)], '#e9f0f8', edge='#9fb1c8', ew=.12)
        p.poly([(-42, 20.8), (3, 29.2), (48, 20.8)], '#2f2620', edge=INK, ew=.12)
        for x in (-41, 46.4):
            p.box(x - .1, -1, x + .7, 21, '#5a4028', edge=INK, ew=.08)
    return Art(-46, -2, 52, 32, 40, paint)


def under_seats(f, k):
    """Yellow sand in the space under the audience, k from 0 (empty) to 1 (full)."""
    if k <= 0:
        return
    slope = lambda x: 7.35 - (x + 40.8) * .089
    xs = np.linspace(-40.8, 18.4, 60)
    with f.world() as p:
        top = [(x, min(slope(x) - .1, 6.9 * k * (1.15 - .012 * (x + 40)) + .45 * math.sin(x * .9) * k)) for x in xs]
        p.poly([(-40.8, 0)] + top + [(18.4, 0)], p.shade(0, 7, 0, 0, [(0, '#f7d263'), (1, '#b9842a')]), edge='#8a5a1c', ew=.10)
        for a, b, c, e in rnd(71, 160):
            x = -40 + 57 * a
            p.disc(x, .3 + (max(.2, 6.0 * k * (1.1 - .012 * (x + 40)))) * b * .85, .06 + .10 * c, '#fff0b0' if e > .5 else '#a8721f')


def liberty(p, tone='#7fc4a8', a=1.):
    """The Statue of Liberty standing on y = 0, 305 feet to the torch. A simple outline for comparing sizes."""
    dark = tint(tone, .55)
    p.poly([(-46, 0), (46, 0), (46, 12), (-46, 12)], '#b9a98c', a, edge=INK, ew=1.2)
    p.poly([(-33, 12), (33, 12), (30, 60), (24, 66), (22, 128), (27, 134), (27, 154), (-27, 154), (-27, 134), (-22, 128), (-24, 66), (-30, 60)], '#cdbd9e', a, edge=INK, ew=1.2)
    for x in (-12, 0, 12):
        p.box(x - 3.5, 78, x + 3.5, 118, '#93856a', a)
    p.poly([(-19, 154), (19, 154), (17, 190), (15, 222), (18, 238), (9, 246), (-9, 246), (-16, 236), (-13, 214), (-17, 186)], tone, a, edge=INK, ew=1.2)
    for x0, x1 in ((-11, -8), (-4, -3), (4, 3), (11, 9)):
        p.line([(x0, 156), (x1, 226)], dark, 1.6, a)
    p.poly([(9, 212), (23, 208), (27, 226), (13, 231)], '#a9dcc6', a, edge=INK, ew=1.0)                # the tablet
    p.line([(13, 238), (22, 224)], INK, 8.4, a)
    p.line([(13, 238), (22, 224)], tone, 6.6, a)
    p.line([(-11, 238), (-19, 262), (-17, 286)], INK, 9.0, a)
    p.line([(-11, 238), (-19, 262), (-17, 286)], tone, 7.2, a)
    p.box(-22, 286, -12, 291, tone, a, edge=INK, ew=1.0)
    p.poly([(-21, 291), (-13, 291), (-12, 297), (-17, 305), (-22, 297)], '#ffd23f', a, edge=INK, ew=1.0)
    p.disc(0, 254, 8.4, tone, a, edge=INK, ew=1.2, squash=1.15)
    for k in range(7):
        q = math.radians(30 + 20 * k)
        p.line([(8 * math.cos(q), 258 + 7 * math.sin(q)), (18 * math.cos(q), 258 + 16 * math.sin(q))], INK, 2.6, a)
        p.line([(8 * math.cos(q), 258 + 7 * math.sin(q)), (18 * math.cos(q), 258 + 16 * math.sin(q))], tone, 1.5, a)


# --- the way home ---------------------------------------------------------------------------------
LON, LAT, DEG = 5., 46.6, 40.                                   # middle of the map and pixels per degree of latitude


def spot(lon, lat):
    """A place on the map, in pixels from the middle of the picture, y up."""
    return (lon - LON) * DEG * math.cos(math.radians(LAT)), (lat - LAT) * DEG


@functools.lru_cache(None)
def europe():
    """Our own flat map, cut out of the shape of land and sea: 2600 x 1500 pixels around (LON, LAT)."""
    from studio.draw import EARTH
    a = EARTH[max(EARTH)]
    h, w = a.shape[:2]
    xs, ys = np.meshgrid(np.arange(1300, dtype=np.float32), np.arange(750, dtype=np.float32))
    lon = LON + (xs * 2 - 1300) / (DEG * math.cos(math.radians(LAT)))
    lat = LAT - (ys * 2 - 750) / DEG
    q = cv2.remap(cv2.GaussianBlur(a, (0, 0), .8), ((lon + 180) / 360 * w).astype(np.float32), ((90 - lat) / 180 * h).astype(np.float32), cv2.INTER_CUBIC).astype(np.float32)
    dry = cv2.resize(cv2.GaussianBlur(q[:, :, 2] + q[:, :, 1] * .6 - q[:, :, 0] * 1.05, (0, 0), 2.), (2600, 1500), interpolation=cv2.INTER_CUBIC)
    k = np.clip((dry - 2) / 9 + .5, 0, 1)[..., None]
    grain = 1 + (np.resize(_soil('fine')[:, :, :1], (1500, 2600, 1)).astype(np.float32) - 128) / 900
    land, sea = np.float32([112, 156, 186]) * grain, np.float32([92, 64, 38]) * np.ones_like(grain)
    shore = np.clip(1 - abs(dry - 2) / 11, 0, 1)[..., None]
    glow = np.clip((cv2.GaussianBlur(k[..., 0], (0, 0), 16) - .05) * 1.2, 0, 1)[..., None] * (1 - k)
    img = land * k + (sea + 34 * glow) * (1 - k)
    img = img * (1 - .72 * shore) + np.float32([30, 34, 40]) * .72 * shore
    x = object.__new__(Art)
    x.box, x.ppf = (-1300, -750, 1300, 750), 1
    x.levels = Art._pyramid(np.ascontiguousarray(np.dstack([np.clip(img, 0, 255), np.full((1500, 2600), 255, np.float32)]).astype(np.uint8)))
    return x


def dry(x, y):
    """Is this place on the map land?"""
    b, _, r, _ = europe().levels[0][int(np.clip(750 - y, 0, 1499)), int(np.clip(x + 1300, 0, 2599))]
    return int(r) > int(b)


def freighter(p, x, y, s=1., t=0.):
    """A small cargo ship cut open amidships, about 230 feet long. y is the waterline."""
    with p.at(x, y, .8 * math.sin(t * .9), s):
        hull = [(-112, 22), (-104, -9), (98, -9), (118, 26), (80, 17), (-70, 17)]
        p.poly(hull, '#20242e', edge=INK, ew=1.2)
        p.poly([(-107.5, 4), (-104, -9), (98, -9), (105, 4)], '#8a2f26', edge=INK, ew=.8)
        p.box(-14, -6, 62, 16.6, '#3a2a1c', edge='#c9ced6', ew=1.2)                                   # the hold
        r = rnd(9, 40)
        q = -11.
        for k in range(12):
            w = 5 + 4 * r[k][0]
            if q + w > 60 or 18 < q < 30:
                q += 7
                continue
            h = 5 + 7 * r[k][1]
            p.box(q, -5.4, q + w, -5.4 + h, ('#a5713f', '#8a5a30', '#b98a52')[k % 3], edge=INK, ew=.5)
            p.line([(q, -5.4), (q + w, -5.4 + h)], '#6d4524', .5)
            q += w + .8
        p.box(-86, 17, -34, 30, '#ece6d6', edge=INK, ew=1.0)
        p.box(-78, 30, -46, 40, '#ece6d6', edge=INK, ew=1.0)
        for k in range(6):
            p.disc(-80 + k * 8, 23.5, 1.7, '#ffd98a', edge=INK, ew=.5)
        p.poly([(-68, 40), (-54, 40), (-55, 62), (-67, 62)], '#d9a53a', edge=INK, ew=1.0)
        p.box(-67.5, 54, -54.5, 62, '#22242c')
        for q in (4, 78):
            p.line([(q, 17), (q, 66)], INK, 2.0)
            p.line([(q, 17), (q, 66)], '#a87a45', 1.3)
            p.line([(q, 26), (q + 20, 54)], '#a87a45', .9)
            p.line([(q, 66), (q + 20, 54)], '#5a5650', .3)
        p.line([(4, 66), (78, 66)], '#5a5650', .3)
