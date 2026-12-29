"""Stonehenge taken apart: pegs, holes, tongues and grooves cut in stone. Units are feet, the grass is at height 0."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, Pen, cl, col, eo, mix, ss

ID = 'stonehenge'
TOPIC = 'Stonehenge'
TITLE = 'Stonehenge Is Put Together Like Furniture'
ABOUT = ('The giant stones of Stonehenge are joined with pegs, holes, tongues and grooves, the way a carpenter joins wood. '
         'This cutaway takes one trilithon apart and shows how the stones were probably shaped and raised about 4,500 years ago. '
         'Nobody left a plan, so the raising follows the reconstruction by English Heritage, and the stones are simplified.')
TAGS = ['Stonehenge', 'Ancient Engineering', 'Archaeology', 'England', 'How It Was Built']
SOURCES = [
    ('Mortice and tenon, tongue and groove, normally found only in woodworking; 25-ton average; sloping pit, ropes, timber platforms; about 2500 BC',
     'https://www.english-heritage.org.uk/visit/places/stonehenge/history-and-stories/building-stonehenge/'),
    ('Outer ring of 30 uprights, 100 feet across, 13 feet above ground; the tenon on stone 56 is still visible',
     'https://www.english-heritage.org.uk/visit/places/stonehenge/things-to-do/stone-circle/stones-of-stonehenge/'),
    ('Up to about 10 feet of stone is still buried; joints made by pounding away the surface', 'https://www.pbs.org/wgbh/nova/article/stonehenge-questions/'),
    ('Stone 56 stands 21 feet 6 inches above ground, the tallest at the site', 'https://www.stonesofstonehenge.org.uk/2015/01/stone-56.html'),
]
LINES = [
    ('*Stonehenge* is held together|like a piece of *furniture.*', None, .30),
    ('Lift one of the top stones...|and look at *this.*', None, .28),
    ('A *peg,* carved out of the rock.|And a *hole* that fits over it.', None, .28),
    ('The top stones even lock|into *each other.*', None, .28),
    ("These are a *carpenter's* joints.|Made for *wood.*", None, .28),
    ('But this is solid *stone.*|About *25 tons* apiece.', 'But this is solid stone. About twenty-five tons apiece.', .30),
    ('They shaped it by *pounding* it.|Stone against stone.', None, .28),
    ('Then they dug a pit|with one *sloping* side...', None, .18),
    ('and pulled the giant up|with *ropes.*', None, .28),
    ('Up to *ten feet* of it|is still hidden in the ground.', None, .28),
    ('The top stone probably rose|on a *wooden platform,* layer by layer.', None, .28),
    ('That was *4,500 years* ago.|Many stones have fallen since.', 'That was forty-five hundred years ago. Many stones have fallen since.', .28),
    ('But on the *tallest* one,|you can still see the *peg.*', None, .30),
    ('*Proof* that...', None, .08),
]
LIT, DARK = (.80, .77, .72), (.30, .30, .36)
DAWN = [(0, '#f7c59a'), (.18, '#eaa088'), (.45, '#8f88b4'), (1, '#33507f')]
DUSK = [(0, '#f09a5a'), (.2, '#c0606a'), (.5, '#5a4a80'), (1, '#1a2148')]
NOON = [(0, '#dfeaf0'), (.25, '#a9cbe6'), (1, '#3f78b8')]


# --- a small solid world: boxes in perspective -------------------------------------
class Eye:
    def __init__(self, at, to, lens=1500, mid=900):
        self.at, self.lens, self.mid = np.array(at, float), lens, mid
        f = np.array(to, float) - self.at
        self.f = f / np.linalg.norm(f)
        r = np.cross(self.f, (0, 1, 0))
        self.r = r / np.linalg.norm(r)
        self.u = np.cross(self.r, self.f)

    def __call__(self, q):
        d = np.asarray(q, float) - self.at
        z = float(d @ self.f)
        return 540 + self.lens * float(d @ self.r) / max(z, .1), self.mid - self.lens * float(d @ self.u) / max(z, .1), z

    def horizon(self):
        return self.mid + self.lens * self.f[1] / math.hypot(self.f[0], self.f[2])


SUN = np.array((-.70, .46, -.55))


def block(x, z, y, w, d, h, turn=0., taper=.90, seed=0, tone=(1, 1, 1), roll=0.):
    """Eight corners of a stone: centre of its foot, width, depth, height, turn in degrees; roll leans it over sideways."""
    a, b = math.radians(turn), math.radians(roll)
    t, r = np.array((math.cos(a), 0, math.sin(a))), np.array((-math.sin(a), 0, math.cos(a)))
    up, side = np.array((0, 1, 0)) * math.cos(b) + t * math.sin(b), t * math.cos(b) - np.array((0, 1, 0)) * math.sin(b)
    foot = np.array((x, y, z), float)
    out = []
    for lift, k in ((0, 1), (h, taper)):
        for s, q in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            out.append(foot + side * s * w / 2 * k + r * q * d / 2 * k + up * lift)
    return dict(c=out, seed=seed, tone=tone, mid=foot + up * h / 2)


FACES = ((0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0))


def paint(f, eye, blocks, glow=(), warm=(1, .93, .84)):
    c = f.s.c
    todo = sorted(blocks, key=lambda b: -float(np.linalg.norm(b['mid'] - eye.at)))
    for b in todo:                                             # long shadows first
        if b.get('shadow', True):
            pts = [q - SUN / SUN[1] * q[1] for q in b['c']]
            seen = [eye(q) for q in pts]
            if min(s[2] for s in seen) < 2:
                continue
            hull = _hull([s[:2] for s in seen])
            f.s.poly(hull, (.05, .08, .10), .34)
    for b in todo:
        rng = np.random.default_rng(b['seed'] + 40)
        low = b.get('pegs') and eye.at[1] < b['pegs'][0][0][1]          # seen from below, the edge hides the foot of the peg
        for at_, r in b.get('pegs', ()) if low else ():
            peg(f, eye, at_, r, b.get('lit', 0))
        for n, face in enumerate(FACES):
            q = [b['c'][k] for k in face]
            normal = np.cross(q[1] - q[0], q[3] - q[0])
            normal /= np.linalg.norm(normal) + 1e-9
            centre = sum(q) / 4
            if normal @ (b['mid'] - centre) > 0:
                normal = -normal
            if normal @ (eye.at - centre) <= 0:
                continue
            s = [eye(v) for v in q]
            if min(v[2] for v in s) < 1.5:
                continue
            k = max(0., float(normal @ SUN))
            tone = [cl(mix(u, v, .15 + .95 * k) * w * t) for u, v, w, t in zip(DARK, LIT, warm, b['tone'])]
            f.s.poly([v[:2] for v in s], tone)
            size = max(abs(s[0][0] - s[2][0]), abs(s[0][1] - s[2][1]))
            c.save()
            c.new_path()
            for v in s:
                c.line_to(*v[:2])
            c.clip()
            at = lambda u, v: tuple(mix(mix(s[0][m], s[1][m], u), mix(s[3][m], s[2][m], u), v) for m in (0, 1))
            for u, v, w, g in rng.random((34 if size > 200 else 14 if size > 60 else 5, 4)):      # lichen, dents and cracks
                a0 = w * 6.28
                blot = [at(cl(u + (.03 + .07 * w) * math.cos(a0 + k_ * .9) * (.6 + .4 * math.sin(k_ * 5 + g * 9))),
                           cl(v + (.02 + .035 * w) * math.sin(a0 + k_ * .9) * (.6 + .4 * math.cos(k_ * 4 + g * 7)))) for k_ in range(7)]
                f.s.poly(blot, tuple(cl(m * (.78 if g < .6 else 1.16)) for m in tone), .30)
            if size > 90:
                for u, v, w, g in rng.random((5, 4)):
                    x, y = at(u, v)
                    x1, y1 = at(cl(u + (w - .5) * .22), cl(v + .16 + .2 * g))
                    c.move_to(x, y)
                    c.line_to((x + x1) / 2 + size * .02 * (g - .5), (y + y1) / 2)
                    c.line_to(x1, y1)
                    c.set_source_rgba(*[m * .55 for m in tone], .6)
                    c.set_line_width(max(1.2, size * .006))
                    c.stroke()
            c.restore()
            c.new_path()
            for v in s:
                c.line_to(*v[:2])
            c.close_path()
            c.set_source_rgba(*[m * .45 for m in tone], .8)
            c.set_line_width(max(1, size * .005))
            c.stroke()
        for at_, r in () if low else b.get('pegs', ()):
            peg(f, eye, at_, r, b.get('lit', 0))


def peg(f, eye, at, r, lit):
    """A rounded knob of stone on a flat top."""
    x, y, z = eye(at)
    q = eye.lens * r / z
    tone = (1, .82, .36) if lit else (.80, .74, .66)
    c = f.s.c
    c.save()
    c.translate(x, y)
    c.new_path()
    c.move_to(-q, q * .25)
    c.curve_to(-q * .95, -q * 1.5, q * .95, -q * 1.5, q, q * .25)
    c.curve_to(q * .6, q * .62, -q * .6, q * .62, -q, q * .25)
    c.close_path()
    c.set_source_rgba(*tone, 1)
    c.fill_preserve()
    c.set_source_rgba(.24, .19, .14, .9)
    c.set_line_width(max(1.5, q * .07))
    c.stroke()
    c.new_path()
    c.arc(-q * .25, -q * .45, q * .28, 0, 7)
    c.set_source_rgba(1, 1, .92, .5)
    c.fill()
    c.restore()
    if lit:
        f.s.glow(x, y - q * .3, q * 3.4, (1, .72, .25), .55 * lit)


def _hull(pts):
    pts = sorted(set(pts))
    half = lambda seq: functools.reduce(lambda h, p: (_trim(h, p) + [p]), seq, [])
    lower, upper = half(pts), half(pts[::-1])
    return lower[:-1] + upper[:-1]


def _trim(h, p):
    h = list(h)
    while len(h) > 1 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0:
        h.pop()
    return h


R = 48.
STANDING = (1, 2, 3, 4, 5, 6, 7, 10, 11, 16, 21, 22, 23, 27, 28, 29, 30)
TOPS_LEFT = (30, 1, 4, 6, 21, 29)
HORSESHOE = ((-52, 17.5), (-104, 18.5), (-180, 21.5), (104, 18.5), (52, 17.5))         # bearing from the open side, height


def around(a, r):
    return r * math.sin(math.radians(a)), r * math.cos(math.radians(a))


@functools.lru_cache(None)
def ring(ruin=False):
    out = []
    for n in range(1, 31):
        a = n * 12 - 6
        x, z = around(a, R)
        if not ruin or n in STANDING:
            out.append(block(x, z, 0, 7, 3.6, 13.4, -a, .92, n))
        elif n % 3:
            x, z = around(a, R + (4 if n % 2 else -6))
            out.append(block(x, z, 0, 9 + n % 4, 5, 2.2, -a + 30 * (n % 5), .85, n))
        if not ruin or n in TOPS_LEFT:
            x, z = around(a + 6, R)
            out.append(block(x, z, 13.4, 10.0, 3.5, 2.7, -a - 6, 1., 60 + n))
    for a in range(0, 360, 15):                              # the small bluestones
        if ruin and a % 45:
            continue
        x, z = around(a, 38)
        out.append(block(x, z, 0, 2.2, 1.6, 5.5 + a % 4 * .4, -a, .8, 200 + a, (.72, .84, .98)))
    return out


def trilithon(n, lift=0., ruin=False):
    a, h = HORSESHOE[n]
    a += 180
    x, z = around(a, 21)
    t = np.array((math.cos(math.radians(-a)), math.sin(math.radians(-a))))
    out = []
    for s in (-1, 1):
        if ruin and (n == 2 and s == 1 or n == 1 and s == 1 or n == 4 and s == -1 and False):
            out.append(block(x + t[0] * 4 + 3, z + t[1] * 4 - 9, 0, 18, 7, 3, 55, .9, 90 + n))
            continue
        b = block(x + t[0] * s * 4.5, z + t[1] * s * 4.5, 0, 7.4, 4, h, -a, .90, 80 + 3 * n + s)
        if lift or ruin and n in (1, 2):
            b['pegs'] = [((x + t[0] * s * 4.4, h + (1.0 if lift else .5), z + t[1] * s * 4.4), 1.5 if lift else 1.2)]
        out.append(b)
    if not (ruin and n in (1, 2)):
        out.append(block(x, z, h + lift, 15.6, 4.4, 3.6, -a, 1., 100 + n))
    return out


def field(f, eye, stops=DAWN, grass=('#8a9a52', '#3d5a34'), sun=None, stars=0):
    """Sky down to the horizon, grass below it."""
    y0 = eye.horizon()
    c = f.s.c
    p = Pen(c)
    c.set_source(p.shade(0, y0, 0, y0 - 1500, [(k, tone) for k, tone in stops]))
    c.rectangle(0, 0, 1080, max(0, min(1920, y0)))
    c.fill()
    if stars:
        r = np.random.default_rng(4)
        for x, y, s in r.random((90, 3)):
            f.s.dot(x * 1080, y * y0 * .7, .8 + 1.6 * s, WHITE, stars * (.3 + .7 * s))
    if sun:
        x, y, z = eye((sun[0] * 4000, sun[1] * 4000, sun[2] * 4000))
        if z > 0:
            f.s.glow(x, y, 700, (1, .72, .42), .8)
            f.s.dot(x, y, 62, (1, .95, .80), 1)
    r = np.random.default_rng(7)
    for k in range(9):                                        # low hills far away
        x = -200 + k * 170 + 60 * math.sin(k * 7)
        f.s.poly([(x - 260, y0 + 2), (x - 90, y0 - 16 - 10 * (k % 3)), (x + 90, y0 - 18 - 8 * (k % 2)), (x + 260, y0 + 2)], col('#566b62')[:3], .55)
    c.set_source(p.shade(0, y0, 0, y0 + 1000, [(0, grass[0]), (1, grass[1])]))
    c.rectangle(0, y0, 1080, 1920)
    c.fill()
    for x, z, s in r.random((420, 3)):
        q = eye((eye.at[0] + (x - .5) * 260, 0, eye.at[2] + (z - .5) * 260))
        if q[2] > 6 and 0 < q[1] < 1920 and -20 < q[0] < 1100:
            w = eye.lens * (.5 + s) / q[2]
            c.save()
            c.translate(q[0], q[1])
            c.scale(1, .16)
            c.new_path()
            c.arc(0, 0, w * 2, 0, 7)
            c.restore()
            c.set_source_rgba(*((.78, .80, .48) if s > .5 else (.16, .28, .16)), .22)
            c.fill()


def folk(f, eye, spots, tone=(.16, .13, .16)):
    c = f.s.c
    for n, (x, z, step) in enumerate(spots):
        sx, sy, d = eye((x, 0, z))
        if d < 3:
            continue
        k = eye.lens / d
        c.save()
        c.translate(sx, sy)
        c.scale(k, -k)
        Pen(c).person(0, 0, 5.4, tone, step=step, arms=.2, face=1 if n % 2 else -1)
        c.restore()


# --- flat cutaways -----------------------------------------------------------------
STONE = ('#d8d2c4', '#8c877f')


def rock(p, pts, seed=1, tones=STONE, edge='#4a463f', ew=.10, n=26, a=1.):
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    p.poly(pts, p.shade(x0, y1, x1, y0, [(0, tones[0], a), (1, tones[1], a)]))
    with p.clip(pts):
        r = np.random.default_rng(seed)
        s = max(x1 - x0, y1 - y0)
        for u, v, w, g in r.random((n, 4)):
            p.disc(mix(x0, x1, u), mix(y0, y1, v), s * (.02 + .06 * w), '#fff6e0' if g > .62 else '#5f5a55', .16 * a, squash=.7)
        for u, v, w, g in r.random((n // 3, 4)):
            x, y = mix(x0, x1, u), mix(y0, y1, v)
            p.line([(x, y), (x + s * .03 * (w - .5), y - s * .05), (x + s * .07 * (w - .5), y - s * (.07 + .06 * g))], '#5a544c', ew * .8, .6 * a)
    p.poly(pts, None, a, edge=edge, ew=ew)


def worn(x0, y0, x1, y1, k=.18, seed=2, n=5):
    """A box with slightly uneven edges."""
    r, out = np.random.default_rng(seed), []
    for (ax, ay), (bx, by) in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        for u in np.linspace(0, 1, n, endpoint=False):
            j = 0 if u == 0 else 1
            out.append((mix(ax, bx, u) + k * j * (r.random() - .5), mix(ay, by, u) + k * j * (r.random() - .5)))
    return out


def peg_shape(x, y, r=1.0, h=1.1):
    return [(x - r, y - .02)] + [(x + r * math.cos(a) * (1 if abs(math.cos(a)) > .7 else .96), y + h * math.sin(a) ** .7) for a in np.linspace(math.pi, 0, 15)[1:-1]] + [(x + r, y - .02)]


def chalk(f, stops, deep=-40, edge=0.):
    """Grass on top of white chalk, cut like a cake."""
    f.sky(stops)
    with f.world() as p:
        p.box(-200, deep, 200, edge, p.shade(0, edge, 0, edge - 40, [(0, '#efe9da'), (.4, '#cfc7b5'), (1, '#5f5a52')]))
        r = np.random.default_rng(9)
        for u, v, w in r.random((90, 3)):
            x, y = mix(-34, 34, u), mix(-26, -2, v)
            p.poly([(x, y), (x + .5 + w, y + .12), (x + .4 + w, y - .3), (x + .1, y - .35)], '#4a4c52' if w > .5 else '#b5ad9b', .8)
        p.box(-200, edge - 1.0, 200, edge, '#5a4530')
        p.box(-200, edge - .25, 200, edge + .12, '#6d8a42')
        for x in np.arange(-34, 34, .5):
            p.line([(x, edge), (x + .15 * math.sin(x * 9 + f.t * 2), edge + .42 + .2 * math.sin(x * 5))], '#7f9c4a', .09)


def upright(p, x, y, turn, h=30., w=7.4, seed=5, peg_on=True, scale=1.):
    """The tallest kind of stone, foot at (x, y), about 30 feet with the part that goes underground."""
    with p.at(x, y, turn, scale):
        if peg_on:
            rock(p, peg_shape(0, h, 1.1, 1.2), 3, ('#f2dfae', '#b39458'), n=5, ew=.12)
        rock(p, [(-w * .48, 0), (w * .42, .6), (w * .50, h * .4), (w * .44, h), (-w * .44, h), (-w * .5, h * .5)], seed, n=40)


def rope_team(p, x0, y0, n, gap, phase, face=1, lean=14):
    for k in range(n):
        p.person(x0 + k * gap, y0, 5.4, ('#5a3a2a', '#3f4a5a', '#6a5230')[k % 3], step=.7 * math.sin(phase + k), arms=.5, lean=-lean * face, face=-face)


def draw(f):
    i = f.i
    if i in (0, 13):
        u = f.t if i == 0 else 0
        a = math.radians(-9 + 2.6 * u)
        eye = Eye((31 * math.sin(a), 7.5, -6 - 31 * math.cos(a) + 21 - 21), (0, 14.4, 20), 1290, 940)
        f.sky([(0, '#000000'), (1, '#000000')])
        field(f, eye, sun=(-.55, .10, 1))
        lift = 4.4 + .35 * math.sin(f.t * 3 + 1)
        tri = trilithon(2, lift)
        for b in tri[:2]:
            b['lit'] = 1
        paint(f, eye, [b for b in ring() if b['mid'][2] > -14] + tri)
        folk(f, eye, [(-9.5, 8, .2), (10.5, 6, -.3)])
        f.bloom(.35, 205)
        if i == 0:
            f.big(0, 'BUILT LIKE', 290, 160, WHITE, delay=-.3)
            f.big(0, 'FURNITURE', 495, 200, GOLD, delay=-.3)
    elif i == 1:
        k = f.k(1, 0, 1.6)
        f.view(0, mix(20, 24, k), mix(38, 52, k))
        f.sky([(-6, '#f7c59a'), (14, '#eaa088'), (30, '#8f88b4'), (60, '#33507f')])
        with f.world() as p:
            p.lamp(-7, 17, 20, (1, .85, .6), .7)
            for s, sd in ((-1, 5), (1, 8)):
                rock(p, peg_shape(s * 4.6, 21.5, 1.15, 1.25), 3 + s, ('#ffe9a8', '#c79a44'), n=5, ew=.12)
                rock(p, [(s * 4.6 - 3.8, -6), (s * 4.6 + 3.8, -6), (s * 4.6 + 3.3, 21.5), (s * 4.6 - 3.3, 21.5)], sd, n=60)
            y = 21.5 + mix(.06, 6.0, eo(f.k(1, .15, 1.3)))
            rock(p, worn(-8.4, y, 8.4, y + 3.8, .22, 4, 6), 11, n=36)
            for s in (-1, 1):
                for d in (-1, 1):
                    p.line([(s * 6.4 + d * .2, y + 3.8), (s * 6.4 + d * .2, 60)], '#8a6a3a', .18)
        k = f.k(1, 1.5, .3)
        for s in (-1, 1):
            f.s.glow(*f.px(s * 4.6, 22.2), 190, (1, .75, .3), .6 * k)
        f.bloom(.35, 205)
        f.arrow((0, 25.6), (3.2, 23.2), RED, 20, k)
        f.arrow((0, 25.6), (-3.2, 23.2), RED, 20, k)
    elif i == 2:
        f.view(0, 21.0, 92)
        f.sky([(10, '#1f2b45'), (30, '#3d5078')])
        drop = 1 - eo(f.k(2, 1.5, .8))
        with f.world() as p:
            p.lamp(0, 21, 9, (.65, .75, 1), .35)
            rock(p, [(-3.9, 10), (3.9, 10), (3.6, 20), (-3.6, 20)], 5, n=50, ew=.07)
            rock(p, peg_shape(0, 20, 1.2, 1.35), 3, ('#ffe9a8', '#c79a44'), n=6, ew=.07)
            y = 20.03 + 3.6 * drop
            hole = [(1.35 * math.cos(a), y + 1.45 * math.sin(a) ** .7) for a in np.linspace(0, math.pi, 17)]
            slab = [(-7, y), (-1.35, y)] + hole[::-1][1:-1] + [(1.35, y), (7, y), (7, y + 3.7), (-7, y + 3.7)]
            rock(p, slab, 11, ('#c9b79a', '#8f7350'), n=40, ew=.07)
            for k_ in np.arange(-6.6, 7, .55):                    # hatching: this stone is cut through
                q = [(k_, y + 3.7), (k_ - 1.0, y + 2.4)]
                p.line(q, '#6d5538', .035, .5)
            p.line(hole, '#ff6a4a', .10, .95)
        f.bloom(.3, 210)
        a = 1 - f.k(2, 1.4, .3)
        f.label('PEG', 2.0, 20.45, 120, GOLD, f.k(2, .2, .2), 'l')
        f.label('HOLE', 0, y + 2.1, 110, (1, .52, .42), f.k(2, 1.0, .25))
        if f.since(2) > 2.0:
            f.big(2, 'IT CLICKS', 300, 170, WHITE, delay=2.0)
    elif i == 3:
        k = eo(f.k(3, .7, .9))
        f.view(0, 0, 80)
        f.sky([(-14, '#33512f'), (0, '#5d7a40'), (14, '#3f5f36')])
        with f.world() as p:                                    # from above: a piece of the ring
            r = np.random.default_rng(3)
            for u, v, w in r.random((160, 3)):
                p.disc(mix(-8, 8, u), mix(-13, 12, v), .1 + .35 * w, '#8fa552' if w > .5 else '#2e4a2a', .3, squash=.6)
            for a in range(30):                                 # the whole ring, small, with the joint marked
                b, c_ = math.radians(a * 12 + 1), math.radians(a * 12 + 11)
                q = [(r_ * math.cos(v), 5.6 + r_ * math.sin(v)) for r_, v in ((2.75, b), (3.05, b), (3.05, c_), (2.75, c_))]
                p.poly([(x + .1, y - .1) for x, y in q], '#1c2a1c', .4)
                p.poly(q, '#cfc8b8', edge='#4a463f', ew=.03)
            for a in (18, 90, 162, 234, 306):
                q = [(1.5 * math.cos(math.radians(a - 22)), 5.6 + 1.5 * math.sin(math.radians(a - 22))), (1.5 * math.cos(math.radians(a + 22)), 5.6 + 1.5 * math.sin(math.radians(a + 22)))]
                if a != 90:
                    p.line(q, '#cfc8b8', .32, round_=False)
            p.disc(0, 2.7, .55, None, edge=GOLD, ew=.10)
            p.line([(-.45, 2.35), (-5.6, .75)], GOLD, .06)
            p.line([(.45, 2.35), (5.6, .75)], GOLD, .06)
            for n in (0, 1):
                s_ = 2 * n - 1
                with p.at(s_ * (5.65 + 1.0 * (1 - k)), -1.3, -s_ * 2.0):
                    tongue = [(5.6, .75), (6.7, .6), (6.7, -.6), (5.6, -.75)]
                    p.poly([(-5.5, -1.9), (5.7, -1.9), (5.7, 1.6), (-5.5, 1.6)], '#1c2a1c', .4)
                    groove = [(-5.6, -.8), (-4.4, -.65), (-4.4, .65), (-5.6, .8)]
                    body = [(-5.6, -1.75), (5.6, -1.75)] + [(5.6, -.75), (6.7, -.6), (6.7, .6), (5.6, .75)] + [(5.6, 1.75), (-5.6, 1.75)] + groove[::-1]
                    rock(p, body, 21 + n, n=36, ew=.08)
                    p.poly(tongue, '#ffcc38', .75, edge='#6a4a12', ew=.07)
                    p.line(groove, '#ff6a4a', .14)
        f.s.glow(*f.px(0, -1.3), 420, (1, .8, .4), .7 * max(0, 1 - f.since(3, 1.5) * 1.5) * (f.since(3) > 1.5))
        f.bloom(.3, 210)
        f.big(3, 'SEEN FROM ABOVE', 200, 90, WHITE, delay=.05)
        f.tag('TONGUE', -1.2, .15, GOLD, f.k(3, .2, .2), 72, 'r')
        f.tag('GROOVE', 1.2, .15, (1, .52, .42), f.k(3, .4, .2), 72, 'l')
    elif i == 4:
        f.view(0, 0, 60)
        f.sky([(-20, '#3a2414'), (0, '#8a5a30'), (16, '#4a2e1a')])
        k = eo(f.k(4, .2, .7))
        with f.world() as p:                                    # a table coming together
            p.lamp(0, 3, 14, (1, .85, .55), .55)
            p.box(-20, -20, 20, -6.2, '#2b1a10')
            p.box(-20, -6.4, 20, -6.0, '#6d4526')
            y = 2.4 + 3.4 * (1 - k)
            for s in (-1, 1):
                p.box(s * 4.6 - .75, -6.0, s * 4.6 + .75, 2.4, p.shade(s * 4.6 - .75, 0, s * 4.6 + .75, 0, [(0, '#e0a45c'), (1, '#9a6230')]), edge='#4a2c12', ew=.06)
                p.box(s * 4.6 - .38, 2.4, s * 4.6 + .38, 3.4, '#ffcc5a', edge='#4a2c12', ew=.06)
                for g in (-.4, 0, .35):
                    p.line([(s * 4.6 + g, -5.8), (s * 4.6 + g + .1, 2.2)], '#7a4a20', .04, .7)
            p.box(-4, -1.6, 4, -.7, '#b87a3e', edge='#4a2c12', ew=.06)
            p.box(-7.4, y, 7.4, y + 1.5, p.shade(0, y + 1.5, 0, y, [(0, '#f0b86c'), (1, '#a86c34')]), edge='#4a2c12', ew=.07)
            for s in (-1, 1):
                p.box(s * 4.6 - .42, y, s * 4.6 + .42, y + 1.05, '#4a2c12')
            for g in np.arange(-7, 7, 1.1):
                p.line([(g, y + 1.2), (g + .8, y + 1.25)], '#7a4a20', .04, .7)
            for s in (-1, 1):
                p.box(s * 4.6 - .38, 2.4, s * 4.6 + .38, 3.4, '#ffcc5a', edge='#4a2c12', ew=.06)
        f.bloom(.35, 200)
        f.big(4, "A CARPENTER'S TRICK", 330, 130, GOLD, delay=.15)
    elif i == 5:
        u = f.since(5)
        f.view(6.5 - 1.2 * u, 11, 27)
        chalk(f, [(-4, '#dfeaf0'), (14, '#a9cbe6'), (50, '#3f78b8')])
        f.puffs(0, 32, 16, 4, 44, 6, '#ffffff', .5, .05, seed=3)
        with f.world() as p:
            for k_ in range(9):
                p.disc(-15 + k_ * 4.2 - (u * 2.4) % 4.2, .7, .62, '#8a5a30', edge='#3f2814', ew=.12)
            p.box(-17, 1.3, 19, 2.3, '#a8743c', edge='#4a2c12', ew=.12)
            p.poly([(19, 1.3), (22, 2.6), (22, 3.2), (19, 2.3)], '#a8743c')
            with p.at(16.6, 5.95, 90):
                upright(p, 0, 0, 0)
            p.line([(22, 3), (60, 4.8)], '#7a5a30', .2)
            for x in (-9, -1, 8):
                p.line([(x, 2.2), (x + .1, 9.7)], '#7a5a30', .24)
            p.person(-19.4, 0, 5.4, '#4a3428', arms=.5, step=.4 * math.sin(f.t * 5), lean=-10)
            rope_team(p, 24, 0, 8, 2.6, f.t * 5)
            for x, face in ((-12, 1), (4.5, -1)):
                p.person(x, 9.9, 5.4, '#6a5230', arms=.9, face=face)
        f.bloom(.25, 220)
        f.big(5, '25 TONS', 430, 250, GOLD, 'AN AVERAGE BIG STONE', .8)
    elif i == 6:
        f.view(3.4, 5.6, 34)
        chalk(f, [(-4, '#f0dcc0'), (10, '#e2b48c'), (34, '#6d86b0')])
        carve = f.k(6, .3, 2.0)
        beat = [abs(math.sin(f.t * 7 + n * 1.9)) for n in range(3)]
        with f.world() as p:
            p.lamp(16, 14, 22, (1, .85, .6), .5)
            for x in (-9, 1):
                p.box(x, 0, x + 3, 1.2, '#8a5a30', edge='#3f2814', ew=.08)
            rough = [(-14, 1.2), (6.4, 1.2), (6.4, 8.4), (-14, 8.7)]
            rock(p, rough, 5, n=60)
            r_ = mix(3.55, 1.1, carve)
            nose = mix(2.6, 1.6, carve)
            tip = [(6.4, 4.8 - r_), (6.4 + nose * .8, 4.8 - r_ * .9), (6.4 + nose, 4.8), (6.4 + nose * .8, 4.8 + r_ * .9), (6.4, 4.8 + r_)]
            rock(p, tip, 3, ('#ffe9a8', '#c79a44') if carve > .6 else STONE, n=8, ew=.08)
            for n, (x, y, face) in enumerate(((11.6, 0, -1), (-1.0, 8.55, 1), (-8.0, 8.6, 1))):
                p.person(x, y, 5.4, ('#5a3a2a', '#3f4a5a', '#6a5230')[n], arms=.42 + .42 * beat[n], face=face, lean=-6 * face * (1 - beat[n]))
                hx, hy = x + face * (1.5 - .15 * beat[n]), y + 3.6 + 2.2 * beat[n]
                p.disc(hx, hy, .58, '#6a665f', edge='#2c2a26', ew=.08)
            for n in range(26):                                 # chips on the grass
                p.poly([(5 + (n * 37 % 90) / 10, .12), (5.4 + (n * 37 % 90) / 10, .5), (5.8 + (n * 37 % 90) / 10, .12)], '#cfc8b8')
        r = np.random.default_rng(int(f.t * 60) // 9)
        for x, y in ((8.6, 5.6), (.4, 8.7), (-6.6, 8.7)):
            for a, b in r.random((5, 2)):
                f.s.dot(*f.px(x + 1.8 * (a - .5), y + 1.6 * b), 5 + 5 * a, (.96, .92, .82), .9)
        f.bloom(.25, 220)
        f.big(6, 'STONE ON STONE', 330, 150, WHITE, delay=.4)
    elif i in (7, 8, 9):
        cx, cy, z = f.track([(7, (4.5, 1.8, 32)), (8, (3, 10.5, 24)), (9, (0, -.4, 38))], 1.0)
        f.view(cx, cy, z)
        chalk(f, [(-4, '#dfeaf0'), (16, '#a9cbe6'), (50, '#3f78b8')])
        dig = f.k(7, .1, 1.0)
        lie = 1 - ss((dig - .45) / .55)
        turn = -78 - 12 * lie + 20 * f.k(7, 1.6, .5) + 58 * ss(cl(f.since(8, -.1) / max(1., f.q[8][1] - f.q[8][0])))
        with f.world() as p:
            deep = -8.2 * dig
            pit = [(-4.4, .1), (-4.2, deep), (4.0, deep), (4.0 + 11 * dig, .1)]
            p.poly(pit, '#6f675a')
            p.poly(pit, p.shade(0, 0, 0, -8, [(0, '#8a8272', .9), (1, '#3f3a33', .9)]))
            p.box(-4.9, deep, -4.2, 1.4 * dig, '#8a5a30', edge='#3f2814', ew=.07)
            if i == 7 and dig < 1:
                for n, x in enumerate((-2, 2, 6)):
                    p.person(x, deep * (1 if x < 4 else .5), 5.4, ('#5a3a2a', '#3f4a5a', '#6a5230')[n], arms=.5 + .4 * math.sin(f.t * 9 + n), face=1 if n % 2 else -1)
            # the stone tips over the edge and comes up
            a = math.radians(turn)
            pivot = (mix(9.6, 0, ss((turn + 78) / 78)) + 4 * lie, mix(-.6 + 4.5 * lie, -8.2, ss((turn + 78) / 60)))
            upright(p, pivot[0], pivot[1], turn)
            if i in (7, 8):
                tip = (pivot[0] - math.sin(a) * 27, pivot[1] + math.cos(a) * 27)
                px_ = -13.5
                if i == 8:
                    for s in (-1.6, 1.6):
                        p.line([(px_ + s, 0), (px_ + 2, 20)], '#8a5a30', .5)
                    p.line([tip, (px_ + 2, 20), (-34, 4.2)], '#7a5a30', .22)
                    rope_team(p, -34, 0, 8, 2.5, f.t * 5, -1)
            if i == 9:                                         # packed with rubble, then the hidden part lights up
                q = [(-4.2, .1), (-3.6, -8.2), (3.1, -7.6), (3.7, .1)]
                p.poly([(4.0, .1), (3.4, -8.2), (4.0, -8.2), (15, .1)], '#a39a88')
                r = np.random.default_rng(4)
                for u, v, w in r.random((90, 3)):
                    y = -8 * u
                    x = 3.9 + v * (11 * (1 + y / 8.2))
                    p.disc(x, y, .2 + .3 * w, '#e4dccb' if w > .5 else '#6d665a', squash=.8)
                k = f.k(9, .3, .4)
                p.poly(q, GOLD, (.34 + .10 * math.sin(f.t * 5)) * k)
                p.poly(q, None, k, edge=GOLD, ew=.16)
                p.person(-8.6, 0, 5.4, '#3f4a5a', arms=.55)
        f.bloom(.25, 220)
        if i == 7:
            f.big(7, 'ONE SLOPE', 330, 170, WHITE, delay=.7)
        elif i == 8:
            f.big(8, 'HEAVE', 330, 220, GOLD, delay=.4)
        else:
            k = f.k(9, .5, .35)
            f.arrow((-6.2, -.4), (-6.2, -8.0), GOLD, 16, k)
            f.arrow((-6.2, -8.0), (-6.2, -.4), GOLD, 16, k)
            f.big(9, 'UP TO 10 FEET', 330, 150, GOLD, 'BELOW THE GRASS', .5)
    elif i == 10:
        n = 11
        step = cl(f.since(10, .1) / 2.5) * n
        f.view(0, 13.2, 27)
        chalk(f, [(-4, '#f0dcc0'), (14, '#e2a884'), (46, '#5a6ea4')])
        with f.world() as p:
            p.lamp(12, 8, 26, (1, .8, .55), .55)
            for s, sd in ((-1, 5), (1, 8)):
                rock(p, peg_shape(s * 4.6, 21.5, 1.1, 1.2), 3 + s, ('#ffe9a8', '#c79a44'), n=5, ew=.10)
                rock(p, [(s * 4.6 - 3.7, 0), (s * 4.6 + 3.7, 0), (s * 4.6 + 3.3, 21.5), (s * 4.6 - 3.3, 21.5)], sd, n=50)
            h = 1.95
            for k_ in range(int(step) + 1):                     # crossed timbers in front of the stones
                a = 1 if k_ < int(step) else step - int(step)
                y = k_ * h
                if k_ % 2 == 0:
                    p.box(-12.5, y + .05 + 2 * (1 - a), 12.5, y + h - .1 + 2 * (1 - a), p.shade(0, y + h, 0, y, [(0, '#d09a58'), (1, '#8a5a2c')]), a, edge='#4a2c12', ew=.10)
                else:
                    for x in (-11.4, -5.7, 0, 5.7, 11.4):
                        p.disc(x, y + h / 2 + 2 * (1 - a), h * .46, '#e0b070', a, edge='#4a2c12', ew=.12)
                        p.disc(x, y + h / 2 + 2 * (1 - a), h * .22, None, a * .7, edge='#8a5a2c', ew=.08)
            y = min(21.6 + 1.4, step * h + .05)
            rock(p, worn(-8.4, y, 8.4, y + 3.8, .22, 4, 6), 11, n=36)
            for x, face in ((-10.6, 1), (10.6, -1)):
                p.person(x, y, 5.4, '#3f4a5a' if x < 0 else '#6a5230', arms=.62, lean=-9 * face, face=face)
                p.line([(x + face * 1.2, y + 3.2), (x + face * 3.4, y + .2)], '#6d4526', .28)
        f.bloom(.3, 210)
        f.big(10, 'LAYER BY LAYER', 330, 150, GOLD, delay=.5)
    elif i == 11:
        u = f.since(11)
        a = math.radians(200 + 9 * u)
        eye = Eye((96 * math.sin(a), 25 + 2 * u, 96 * math.cos(a)), (0, 7, 0), 1080, 900)
        k = f.k(11, 1.3, .8)
        f.sky([(0, '#000000'), (1, '#000000')])
        field(f, eye, DAWN if k < .5 else DUSK, ('#8a9a52', '#3d5a34') if k < .5 else ('#7a6f4a', '#26352c'), stars=.6 * (k > .5))
        blocks = ring(k > .5) + [b for n in range(5) for b in trilithon(n, 0, k > .5)]
        paint(f, eye, blocks, warm=(1, .93, .84) if k < .5 else (1, .74, .60))

        f.veil('#fff4dc', .8 * max(0, 1 - abs(k - .5) * 4))
        f.bloom(.35, 200)
        f.hud('YEARS AGO', f'{int(mix(4500, 0, ss((u - .3) / 2.2))):,}')
    else:
        u = f.since(12)
        a = math.radians(-24 + 4 * u)
        near = mix(56, 34, ss(u / 1.6))
        eye = Eye((near * math.sin(a) - 4, 9, 20 - near * math.cos(a)), (-4.4, 14.5, 20), 1150, 900)
        f.sky([(0, '#000000'), (1, '#000000')])
        field(f, eye, DUSK, ('#7a6f4a', '#26352c'), stars=.6)
        tri = trilithon(2, 0, True)
        tri[0]['lit'] = f.k(12, .9, .4)
        paint(f, eye, [b for b in ring(True) if b['mid'][2] > 4] + tri, warm=(1, .74, .60))
        folk(f, eye, [(5.5, 22, .1)])
        f.bloom(.4, 195)
        x, y, z = eye(tri[0]['pegs'][0][0])
        k = f.k(12, 1.2, .3)
        if k > 0:
            f.s.ring(x, y - 10, 92 + 5 * math.sin(f.t * 7), col(RED)[:3], k, 12)
        f.big(12, 'STILL THERE', 330, 170, GOLD, delay=1.2)


def cover(f):
    eye = Eye((-9, 6.5, -6), (0, 12.2, 20), 1130, 1130)
    f.sky([(0, '#000000'), (1, '#000000')])
    field(f, eye, sun=(-.55, .10, 1))
    tri = trilithon(2, 5.0)
    for b in tri[:2]:
        b['lit'] = 1
    paint(f, eye, [b for b in ring() if b['mid'][2] > -4 and abs(b['mid'][0]) > 9 or b['mid'][2] > 30] + tri)
    folk(f, eye, [(9.5, 8, .2)])
    f.bloom(.35, 205)
    f.s.text('BUILT LIKE', 540, 350, 200, WHITE, outline=.07, fit=960)
    f.s.text('FURNITURE', 540, 1720, 250, GOLD, outline=.07, fit=1000)


def sound(m):
    m.score('earth', 0, m.at(4), .7)
    m.score('time', m.at(4), m.at(5), .4)
    m.score('earth', m.at(5), m.at(11), 1)
    m.score('space', m.at(11), m.seconds, .3)
    m.fx(m.groan(1.8, 52, 70), 0, .9)
    m.fx(m.boom(1.8, 40), .05, .8)
    m.fx(m.groan(1.6, 48, 66), m.at(1) + .15, 1.0)
    m.fx(m.ping(76, 1.6), m.at(1) + 1.5, .5)
    m.fx(m.ping(71, 1.0), m.at(2) + .2, .35)
    m.fx(m.whoosh(.8, 200, 2000, False), m.at(2) + 1.45, .5)
    m.fx(m.boom(1.4, 50), m.at(2) + 2.15, 1.0)
    m.fx(m.knock(120), m.at(2) + 2.15, .9)
    for s in (-.6, .6):
        m.fx(m.groan(.9, 80, 60), m.at(3) + .5, .5, s)
        m.fx(m.knock(130), m.at(3) + 1.35, .8, s)
    m.fx(m.whoosh(.7, 300, 3000, False), m.at(4) + .2, .4)
    m.fx(m.knock(220), m.at(4) + .85, 1.0)
    m.fx(m.knock(260), m.at(4) + .97, .7)
    m.fx(m.rumble(m.at(6) - m.at(5), 110), m.at(5), .9)
    m.fx(m.boom(1.8, 36), m.at(5) + .8, .9)
    for n in range(12):
        m.fx(m.knock(240 + 60 * (n % 3)), m.at(6) + .2 + n * .22, .6, (n % 3 - 1) * .6)
    for n in range(5):
        m.fx(m.rush(.3, 700, 4000), m.at(7) + .15 + n * .24, .35, n / 4 - .5)
    m.fx(m.groan(1.2, 60, 44), m.at(7) + 1.5, .8)
    m.fx(m.groan(2.0, 44, 74), m.at(8), 1.1)
    m.fx(m.explosion(1.8), m.at(9) - .15, .5)
    m.fx(m.ping(69, 1.4), m.at(9) + .5, .5)
    for n in range(11):
        m.fx(m.knock(150 + 14 * n), m.at(10) + .1 + n * .227, .7, (n % 2 - .5) * .8)
    m.fx(m.whoosh(2.2, 150, 2600), m.at(11) + .2, .5)
    m.fx(m.explosion(2.4), m.at(11) + 1.7, .5)
    m.fx(m.rush(m.at(13) - m.at(12), 200, 900), m.at(12), .15)
    m.fx(m.ping(79, 2), m.at(12) + 1.2, .55)
