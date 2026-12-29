"""Tunguska, 1908: a blast that flattened a forest and left no hole. Forest scenes are in feet around the centre, the sky section is in miles."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Pen, cl, col, eo, mix, ss

ID = 'tunguska'
TOPIC = 'Tunguska'
TITLE = 'Something Flattened This Forest and Left No Crater'
ABOUT = ('On June 30, 1908 an explosion over Siberia knocked down as many as 80 million trees, but nobody ever found a crater. '
         'This cutaway shows the clue: at the very center, dead trees were still standing. Most scientists explain it with a space rock that blew up miles above the ground. '
         'Estimates of the size and the number of trees differ, and the forest is simplified.')
TAGS = ['Tunguska', 'Siberia', '1908', 'Asteroid', 'Unsolved Mysteries']
SOURCES = [
    ('Airburst 4 to 6 miles up, radial tree fall, no crater and no certain piece of the object', 'https://earthobservatory.nasa.gov/images/154488/a-cosmic-explosion-over-siberia?size=large'),
    ('185 Hiroshima bombs, a man 40 miles away thrown from his chair, first scientists in 1927, stripped trees still upright', 'https://aps.org/apsnews/2018/06/tunguska-event'),
    ('80 million trees, night glow bright enough to read by at Armagh, about 3,500 miles away', 'https://www.rmg.co.uk/stories/space-astronomy/tunguska-event'),
    ('Dead trees standing at the center, directly below the blast, where the force came straight down', 'https://www.lindahall.org/about/news/scientist-of-the-day/leonid-kulik/'),
    ('About five miles up, and a lower estimate of 60 million trees', 'https://www.scientificamerican.com/article/what-happened-at-tunguska/'),
]
LINES = [
    ('Something flattened *this whole forest.*|And left *no crater.*', None, .30),
    ('Siberia, *June 30, 1908.*|A fireball crosses the morning sky.', 'Siberia, June thirtieth, nineteen oh eight. A fireball crosses the morning sky.', .28),
    ('Then, *miles* above the ground,|it *explodes.*', None, .30),
    ('With the power of about|*185* Hiroshima bombs.', 'With the power of about one hundred eighty-five Hiroshima bombs.', .28),
    ('*Forty miles* away,|a man is thrown from his *chair.*', 'Forty miles away, a man is thrown from his chair.', .28),
    ('As many as *80 million trees*|go down.', 'As many as eighty million trees go down.', .28),
    ('That night, even in *Ireland,*|the sky is bright enough to *read* by.', None, .28),
    ('It takes scientists *19 years*|to reach the place.', 'It takes scientists nineteen years to reach the place.', .28),
    ('All the trees point *away*|from one center.', None, .28),
    ('So they head for the middle,|looking for a giant *hole.*', None, .28),
    ('Instead they find *trees.*|Dead, bare... and still *standing.*', None, .32),
    ('That was the clue. Right here,|the blast came *straight down.*', None, .28),
    ('So the rock probably|blew up *in the air,*|and never reached the ground.', None, .28),
    ('No certain piece of it|has *ever* been found.', None, .30),
    ('All we know for sure...', None, .10),
]
MORNING = [(0, '#f3d3a0'), (.14, '#e7b48e'), (.42, '#8fa8c0'), (1, '#2f5a86')]
BURNING = [(0, '#ffb45a'), (.12, '#e8703a'), (.34, '#8a3a3c'), (.7, '#3a2238'), (1, '#160f22')]
PALE = [(0, '#dfe6ea'), (.3, '#b4c5d2'), (1, '#6f8ba4')]
CORE = 210                                                  # inside this circle the trunks stay up


class Eye:
    def __init__(self, at, to, lens=1200, mid=900):
        self.at, self.lens, self.mid = np.array(at, float), lens, mid
        f = np.array(to, float) - self.at
        self.f = f / np.linalg.norm(f)
        r = np.cross(self.f, (0, 1, 0))
        self.r = r / np.linalg.norm(r)
        self.u = np.cross(self.r, self.f)

    def __call__(self, q):
        d = np.asarray(q, float) - self.at
        z = np.maximum(d @ self.f, .1)
        return 540 + self.lens * (d @ self.r) / z, self.mid - self.lens * (d @ self.u) / z, z

    def horizon(self):
        return self.mid + self.lens * self.f[1] / math.hypot(self.f[0], self.f[2])


@functools.lru_cache(None)
def seeds(n=4400, reach=2300):
    r = np.random.default_rng(21)
    a, q = r.random(n) * 2 * math.pi, reach * r.random(n) ** .62
    return np.stack([q * np.cos(a), q * np.sin(a), 46 + 34 * r.random(n), a, q, r.random(n)], 1)


def land(f, eye, stops, near='#4a4a2c', far='#7a7452', hills='#4a5a5a'):
    y0 = eye.horizon()
    c = f.s.c
    p = Pen(c)
    c.set_source(p.shade(0, y0, 0, y0 - 1500, [(k, tone) for k, tone in stops]))
    c.rectangle(0, 0, 1080, max(0, min(1920, y0 + 2)))
    c.fill()
    for k in range(8):
        x = -160 + k * 190
        f.s.poly([(x - 320, y0 + 2), (x - 60, y0 - 26 - 16 * (k % 3)), (x + 100, y0 - 30 - 12 * (k % 2)), (x + 330, y0 + 2)], col(hills)[:3], .75)
    c.set_source(p.shade(0, y0, 0, y0 + 900, [(0, far), (1, near)]))
    c.rectangle(0, y0, 1080, 1920)
    c.fill()


def forest(f, eye, front=0., burnt=1., snow=False, light=(1, 1, 1), sway=0.):
    """Trees standing green beyond `front`, falling at it, flat behind it, and bare poles in the middle."""
    s = seeds()
    d = np.stack([s[:, 0], np.zeros(len(s)), s[:, 1]], 1) - eye.at
    z = d @ eye.f
    side = np.abs(d @ eye.r) / np.maximum(z, 1)
    keep = np.flatnonzero((z > 26) & (side < 560 / eye.lens + 60 / np.maximum(z, 1)))
    c = f.s.c
    c.set_line_cap(1)
    for n in keep[np.argsort(-z[keep])]:
        x, y, h, a, q, u = s[n]
        k = eye.lens / z[n]
        fog = cl(z[n] / 2600)
        lay = ss((front - q) / 130) if q > CORE else 0.       # 0 upright, 1 on the ground
        dead = front > q
        an = lay * math.pi / 2 * .985
        tip = (x + math.cos(a) * h * math.sin(an), h * math.cos(an) + 2 * lay, y + math.sin(a) * h * math.sin(an))
        (bx, by, _), (tx, ty, _) = eye((x, 1.5 * lay, y)), eye(tip)
        w = max(1.3, 2.7 * k)
        shade = lambda tone: tuple(cl(mix(v, m, .55 * fog) * l) for v, m, l in zip(tone, (.62, .56, .50), light))
        if not dead or (q > CORE and lay < .5):
            tone = shade((.13 + .06 * u, .27 + .08 * u, .19))
            c.set_source_rgba(*shade((.24, .17, .12)), 1)
            c.set_line_width(w)
            c.move_to(bx, by)
            c.line_to(tx, ty)
            c.stroke()
            dx, dy = tx - bx, ty - by
            g = max(1., math.hypot(dx, dy))
            nx, ny = -dy / g, dx / g
            swing = sway * math.sin(f.t * 5 + x * .01) * g * .02
            for lo, hi, half in ((.16, .62, .19), (.40, .84, .145), (.64, 1.04, .095)) if g > 34 else ((.14, 1.04, .17),):
                v = half * g
                f.s.poly([(bx + dx * lo + nx * v, by + dy * lo + ny * v), (bx + dx * lo - nx * v, by + dy * lo - ny * v), (bx + dx * hi + swing, by + dy * hi)], tone)
        else:
            flat = q > CORE
            tone = shade((.46 + .16 * u, .38 + .12 * u, .30 + .08 * u) if flat else (.20, .17, .16))
            if flat:
                c.set_source_rgba(.05, .05, .05, .45)
                c.set_line_width(w * 1.2)
                c.move_to(bx + w * .5, by + w * .7)
                c.line_to(tx + w * .5, ty + w * .7)
                c.stroke()
            c.set_source_rgba(*tone, 1)
            c.set_line_width(w * (1.15 if flat else 1.3))
            c.move_to(bx, by)
            c.line_to(tx, ty)
            c.stroke()
            if k > .55:
                dx, dy = tx - bx, ty - by
                c.set_line_width(max(1, w * .34))
                for m in range(5):                            # broken branches
                    v = .35 + .12 * m
                    s_ = (-1 if m % 2 else 1) * (.045 + .03 * ((n + m) % 3))
                    c.move_to(bx + dx * v, by + dy * v)
                    c.line_to(bx + dx * (v + .05) - dy * s_, by + dy * (v + .05) + dx * s_)
                c.stroke()
                if flat:                                      # torn-up roots
                    g = max(1., math.hypot(dx, dy))
                    ux, uy = dx / g, dy / g
                    f.s.poly([(bx + uy * w * .7, by - ux * w * .7), (bx - uy * w * .7, by + ux * w * .7), (bx - ux * w * 1.2 - uy * w * 1.3, by - uy * w * 1.2 + ux * w * 1.3),
                              (bx - ux * w * .5, by - uy * w * .5), (bx - ux * w * 1.7, by - uy * w * 1.7), (bx - ux * w * .6 + uy * w * .3, by - uy * w * .6 - ux * w * .3),
                              (bx - ux * w * 1.2 + uy * w * 1.4, by - uy * w * 1.2 - ux * w * 1.4)], shade((.30, .21, .15)))


def fireball(f, x, y, r, heading=210, a=1.):
    """Glowing head and trail, in screen pixels; heading is where the trail points."""
    c = f.s.c
    ux, uy = math.cos(math.radians(heading)), -math.sin(math.radians(heading))
    for k, (wide, tone, al) in enumerate(((2.6, (1, .45, .12), .28), (1.7, (1, .65, .22), .45), (.9, (1, .92, .66), .85))):
        n = 7
        pts = [(x - uy * r * wide * .5, y + ux * r * wide * .5)]
        for j in range(n + 1):
            v = j / n
            wob = .22 * math.sin(f.t * 21 + j * 2.1 + k)
            pts.append((x + ux * r * 11 * v - uy * r * wide * (.5 - .5 * v + wob * v * .3), y + uy * r * 11 * v + ux * r * wide * (.5 - .5 * v + wob * v * .3)))
        for j in range(n, -1, -1):
            v = j / n
            wob = .22 * math.sin(f.t * 19 + j * 1.7 + k)
            pts.append((x + ux * r * 11 * v + uy * r * wide * (.5 - .5 * v + wob * v * .3), y + uy * r * 11 * v - ux * r * wide * (.5 - .5 * v + wob * v * .3)))
        p = Pen(c)
        p.path(pts)
        c.set_source(p.shade(x, y, x + ux * r * 11, y + uy * r * 11, [(0, tone, al * a), (1, tone, 0)]))
        c.fill()
    f.s.glow(x, y, r * 7, (1, .62, .25), a)
    f.s.dot(x, y, r, (1, .97, .86), a)


def flash(f, x, y, r, a=1.):
    f.s.glow(x, y, r * 3.2, (1, .55, .2), a)
    f.s.glow(x, y, r * 1.7, (1, .82, .46), a)
    f.s.dot(x, y, r * .55, (1, .98, .88), a)


def star(f, x, y, r, t, down=1.6):
    """A blast in the air: ragged spikes of light, longest toward the ground, and a ring of smoke."""
    rng = np.random.default_rng(14)
    n = 46
    for k in range(26):                                      # smoke first
        a = k / 26 * 2 * math.pi + .1 * math.sin(t + k)
        q = r * (1.55 + .28 * math.sin(k * 5.3) + .05 * math.sin(t * 2 + k))
        f.s.glow(x + q * math.cos(a), y + q * .80 * math.sin(a), r * (.62 + .2 * math.sin(k * 3)), (.50, .20, .10), .55)
    lens = rng.random(n)
    for scale, tone, al in ((2.55, (1, .42, .12), .42), (1.85, (1, .66, .24), .62), (1.25, (1, .93, .66), .95)):
        pts = []
        for k in range(n):
            a = k / n * 2 * math.pi
            low = .5 + .5 * math.sin(a)                      # 1 straight down
            q = r * scale * (.62 + .55 * lens[k] * (1 + (down - 1) * low) + .07 * math.sin(t * 23 + k * 2.4))
            pts.append((x + q * math.cos(a), y + q * math.sin(a)))
            b = (k + .5) / n * 2 * math.pi
            pts.append((x + r * scale * .50 * math.cos(b), y + r * scale * .50 * math.sin(b)))
        f.s.poly(pts, tone, al)
    f.s.glow(x, y, r * 3.6, (1, .6, .25), .9)
    f.s.dot(x, y, r * .62, (1, .98, .9))


def hero(f, t):
    a = math.radians(6 + 1.6 * t)
    eye = Eye((640 * math.sin(a), 215, -640 * math.cos(a)), (0, 40, 30), 1150, 1000)
    f.sky([(0, '#000000'), (1, '#000000')])
    land(f, eye, BURNING, '#33291f', '#8a6440', '#3a2834')
    star(f, 540, 560, 118 + 6 * math.sin(t * 13), t)
    for n in range(3):
        f.s.ring(540, 560, 250 + 90 * n + (t * 160) % 90, (1, .85, .6), .32 * (1 - n / 3.4), 7)
    forest(f, eye, 5000, light=(1.12, .92, .74))
    for n, (fx, fz) in enumerate(((-330, 420), (300, 480), (-120, 640), (420, -40), (-420, -60))):
        gx, gy, gz = eye((fx, 0, fz))
        k = eye.lens / gz
        f.s.glow(gx, gy - 14 * k, 60 * k, (1, .5, .15), .6 + .2 * math.sin(t * 9 + n))


# --- flat sections ------------------------------------------------------------------
def soil(p, y=0., snow=False):
    p.box(-400, -400, 400, y, p.shade(0, y, 0, y - 60, [(0, '#5a4632'), (.25, '#4a3a2c'), (.3, '#7f8f96'), (.7, '#6a7a84'), (1, '#39444c')]))
    r = np.random.default_rng(5)
    for u, v, w, g in r.random((150, 4)):
        p.disc(mix(-60, 60, u), y - 2 - 50 * v, .3 + 1.1 * w * w, '#8a7a62' if g > .5 else '#2c241c', .5, squash=.6)
    for u, v, w, g in r.random((26, 4)):                     # ice in the frozen ground
        x, yy = mix(-60, 60, u), y - 18 - 34 * v
        p.poly([(x, yy), (x + 3 + 4 * w, yy + .8), (x + 6 + 5 * w, yy), (x + 3 + 3 * w, yy - .7)], '#cfe6f0', .35)
    p.box(-400, y - 1.2, 400, y, '#4f5a34')


def pole(p, x, h, lean=0., tone='#4a4038', y=0.):
    """A stripped larch."""
    with p.at(x, y, lean):
        p.poly([(-1.0, -1), (1.0, -1), (.25, h), (-.2, h)], tone)
        p.line([(-.45, 0), (-.05, h * .95)], '#7a6c5e', .16, .8)
        for k in range(6):
            s = -1 if k % 2 else 1
            v = h * (.35 + .1 * k)
            p.line([(0, v), (s * (1.6 + (k * 7 % 3) * .5), v + .7)], tone, .24)


def larch(p, x, h, lean=0., tone='#2f5a3c', y=0.):
    with p.at(x, y, lean):
        p.box(-.6, -1, .6, h * .9, '#4a3524')
        for lo, hi, w in ((.14, .52, .20), (.34, .74, .16), (.56, 1.0, .11)):
            p.poly([(-h * w, h * lo), (h * w, h * lo), (0, h * hi)], tone)


def expedition(p, x, y=0., t=0., n=3):
    for k in range(n):
        a = x - k * 8.5
        p.person(a, y, 5.8, ('#7a2f2a', '#2f4a6a', '#4a4a34')[k % 3], step=.6 * math.sin(t * 6 + k), arms=.3)
        p.poly([(a - 1.9, y + 3.0), (a - .7, y + 3.0), (a - .7, y + 5.0), (a - 1.9, y + 5.0)], '#a8763c')
        p.poly([(a - .95, y + 5.7), (a + .95, y + 5.7), (a + .5, y + 6.5), (a - .5, y + 6.5)], '#3a2a1c')


def draw(f):
    i = f.i
    if i in (0, 14):
        t = f.t if i == 0 else f.t - f.total
        hero(f, t)
        f.bloom(.5, 185)
        if i == 0:
            f.big(0, 'NO CRATER', 310, 220, GOLD, delay=-.3)
    elif i == 1:
        u = cl(f.since(1) / max(1., f.q[1][1] - f.q[1][0]))
        eye = Eye((0, 95, -1500), (0, 185, 0), 1150, 1010)
        f.sky([(0, '#000000'), (1, '#000000')])
        land(f, eye, MORNING, '#24382a', '#5f7a62', '#5a7280')
        x, y = mix(990, 430, u ** .9), mix(470, 760, u ** .9)
        fireball(f, x, y, 34 + 16 * u, 30)
        forest(f, eye, 0, light=(1.05, 1.0, .9), sway=.4)
        f.bloom(.5, 190)
        f.hud('JUNE 30, 1908', 'SIBERIA', 'EARLY MORNING')
    elif i in (2, 3):
        boom = f.q[2][1] - .42
        u = f.t - boom
        # the sky in section: y is miles above the ground
        f.view(0, *f.track([(2, (4.3, 172)), (3, (4.6, 150))], .8))
        f.shake(14 * max(0, 1 - u / 1.1) if u > 0 else 1)
        f.sky([(-.2, '#e8c79a'), (.6, '#c7b9a4'), (3, '#5f86a8'), (7, '#1f3f6a'), (11, '#0a1430')], .4)
        with f.world() as p:
            p.box(-9, -9, 9, 0, p.shade(0, 0, 0, -1.6, [(0, '#3f4a30'), (.2, '#5a4632'), (1, '#241c16')]))
            for k in range(120):
                x = -3.6 + k * .061
                p.poly([(x - .03, 0), (x + .03, 0), (x, .085 + .03 * (k % 3))], '#22402e')
            for m in range(0, 11, 1):
                p.line([(-2.95, m), (-2.75 if m % 5 else -2.55, m)], WHITE, .022, .9)
            p.line([(-2.95, 0), (-2.95, 10)], WHITE, .022, .9)

        for m in (0, 5, 10):
            f.label(f'{m} MI' if m else 'GROUND', -2.45, m, 50, WHITE, 1, 'l', dy=16 if m else -14)
        at = f.px(.35, 5)
        if u < 0:
            k = cl(1 + u / 1.7)
            fireball(f, mix(1000, at[0], k), mix(at[1] - 560, at[1], k), 26 + 16 * k, 42)
            f.label('5 MILES UP', .35, 5.95, 110, GOLD, f.k(2, .7, .25))
        else:
            grow = eo(u / .9)
            dim = f.k(3, .0, .5)
            if dim < 1:
                star(f, *at, (60 + 105 * grow) * (1 - .3 * dim), f.t, 1.2)
            f.veil('#0a1026', .78 * dim)
            for n in range(5 if i == 2 else 0):
                v = u * .85 - n * .28
                if v > 0:
                    f.s.ring(at[0], at[1], 190 + 520 * v, (1, .90, .72), .75 * max(0, 1 - v / 1.5), 12)
        f.veil('#fff6e0', .95 * max(0, 1 - abs(u) * 3.4))
        if i == 3:                                              # 185 little clouds
            for n in range(185):
                k = f.k(3, .1 + n * .009, .1)
                if k <= 0:
                    continue
                gx, gy = 540 + (n % 15 - 7) * 64, 210 + (n // 15) * 66
                if n // 15 == 12:
                    gx = 540 + (n % 15 - 2) * 64
                q = 24 * k
                f.s.dot(gx, gy - q * .5, q * .78, (1, .86, .55), .95)
                f.s.poly([(gx - q * .26, gy), (gx + q * .26, gy), (gx + q * .42, gy + q * 1.05), (gx - q * .42, gy + q * 1.05)], (1, .72, .38), .95)
                f.s.dot(gx, gy + q * .1, q * .4, (1, .72, .38), .95)
        f.bloom(.6, 185)
        if i == 3:
            f.big(3, '185 BOMBS', 1215, 170, GOLD, 'EACH THE SIZE OF HIROSHIMA', .5)
    elif i == 4:
        hit = f.since(4, .95)
        f.view(-.5, 5.4, 50)
        f.shake(12 * max(0, 1 - hit / .9) if hit > 0 else 0)
        glow = .55 + .45 * f.k(4, .75, .2)
        f.sky([(-6, '#f0c088'), (6, '#e89a5a'), (22, '#7a5a6a'), (40, '#2f3f62')])
        f.s.glow(150, 620, 760, (1, .72, .36), glow)
        with f.world() as p:
            for k in range(13):
                larch(p, -15 + k * 2.6, 10 + 3 * (k * 7 % 4) * .6, -9 * f.k(4, .9, .3) * (1 - f.k(4, 1.4, .8)), '#2a4a38', .6)
            p.box(-40, -60, 40, 0, p.shade(0, 0, 0, -20, [(0, '#6a5a3c'), (.1, '#4a3a28'), (1, '#1c1610')]))
            for n in range(9):                               # a log house and its porch
                p.box(2.2, n * 1.25, 18, n * 1.25 + 1.2, p.shade(0, n * 1.25 + 1.2, 0, n * 1.25, [(0, '#9a6a3c'), (1, '#5f3d20')]), edge='#3a2412', ew=.07)
                p.disc(2.2, n * 1.25 + .6, .62, '#b88a56', edge='#3a2412', ew=.08)
            p.poly([(.2, 11.2), (18, 11.2), (18, 17.5), (6.6, 17.5)], '#4a3020', edge='#2a1a10', ew=.12)
            p.box(6.4, 3.6, 11.0, 8.4, '#2a1a10')
            p.box(6.8, 4.0, 10.6, 8.0, '#ffe0a0')
            p.line([(8.7, 4), (8.7, 8)], '#2a1a10', .25)
            p.line([(6.8, 6), (10.6, 6)], '#2a1a10', .25)
            if hit > 0:                                      # the panes crack
                for a in (.4, 1.5, 2.6, 3.9, 5.2):
                    p.line([(7.7, 6.9), (7.7 + 1.0 * math.cos(a), 6.9 + .9 * math.sin(a))], '#2a1a10', .07)
            p.box(-9, -.5, 2.0, .35, '#7a5230', edge='#3a2412', ew=.08)
            fly = eo(cl(hit / .75)) if hit > 0 else 0
            hop = 4.2 * fly * (1 - fly) * 4 * .9 if hit > 0 else 0
            with p.at(-6.0 - 1.2 * fly, .35, 58 * fly):       # the chair goes over
                for a, b in (((-1.1, 0), (-1.0, 2.0)), ((1.1, 0), (1.0, 2.0)), ((-1.0, 2.0), (-1.2, 4.6))):
                    p.line([a, b], '#8a4a24', .32)
                p.box(-1.2, 1.8, 1.2, 2.25, '#a85a2c')
            with p.at(mix(-5.6, .2, fly), .35 + hop + mix(2.2, .6, fly), mix(0, -96, fly)):
                if fly == 0:                                  # sitting, with a cup
                    p.line([(0, .3), (0, 2.6)], '#2f4a6a', 1.15)
                    p.disc(0, 3.6, .5, '#d9b48a')
                    p.line([(0, .2), (1.7, .2), (1.7, -1.9)], '#3a2f28', .62)
                    p.line([(0, 2.3), (1.0, 1.5), (1.8, 2.0)], '#2f4a6a', .42)
                    p.box(1.7, 1.8, 2.3, 2.5, '#e9e2d2')
                else:
                    p.person(0, -2.4, 5.8, '#2f4a6a', step=.8, arms=.95)
                    p.disc(0, 2.97, .5, '#d9b48a')
        if hit > 0:
            f.puffs(-4, 1.2, 26, 5, 24, 2.2, '#e0c49a', .4 * max(0, 1 - hit / 2.6), .8, drift=14, seed=3)
            f.burst(-4.4, 3, f.q[4][0] + .95, 26, 22, '#e9e2d2', .22, 1.0, seed=5, gravity=34)
        f.veil('#fff0d0', .8 * max(0, 1 - abs(f.since(4, .75)) * 5))
        f.bloom(.4, 200)
        f.hud('DISTANCE TO THE BLAST', '40 MILES')
    elif i == 5:
        u = f.since(5)
        front = 60 + 900 * max(0, u) ** 1.25
        eye = Eye((60, 560, -1500), (0, 60, 40), 1250, 960)
        f.shake(7)
        f.sky([(0, '#000000'), (1, '#000000')])
        land(f, eye, BURNING, '#3a3324', '#8a6a44', '#4a3438')
        flash(f, 555, 470, 120, 1 - .5 * cl(u / 3))
        forest(f, eye, front, light=(1.1, .95, .8))
        q = [eye((front * math.cos(a), 26, front * math.sin(a))) for a in np.linspace(0, 2 * math.pi, 70)]
        c = f.s.c
        for w, al in ((46, .16), (20, .30), (6, .8)):
            c.new_path()
            for x, y, z in q:
                if z > 60:
                    c.line_to(x, y)
            c.set_source_rgba(1, .92, .74, al * max(0, 1 - front / 3600))
            c.set_line_width(w)
            c.stroke()
        f.bloom(.4, 195)
        f.hud('TREES DOWN', f'{int(80e6 * eo(cl(u / 1.6))) // 100000 * 100000:,}', 'HIGHEST ESTIMATE', colour=(1, .62, .3))
    elif i == 6:
        f.view(0, 9, 40)
        f.sky([(-4, '#f6d9a0'), (6, '#e9b9a4'), (18, '#a9a4cc'), (34, '#4f5f9a'), (48, '#232c58')], .35)
        with f.world() as p:
            for k in range(6):                                 # glowing bands of high cloud
                y = 15 + k * 2.6
                p.line([(x, y + .8 * math.sin(x * .35 + k + f.t * .5)) for x in np.linspace(-15, 15, 30)], '#fff4d8', .5 + .16 * k, .30 + .10 * math.sin(f.t * 1.6 + k))
            p.poly([(-40, 0), (-14, 2.6), (-3, 1.4), (9, 2.8), (40, .4), (40, -60), (-40, -60)], '#2f4a3a')
            p.poly([(-40, -60), (-40, -.4), (40, -.4), (40, -60)], p.shade(0, 0, 0, -22, [(0, '#24402f'), (1, '#0c1712')]))
            p.box(-11.5, 0, -2.5, 8.0, '#8a8178', edge='#4a443e', ew=.12)       # an observatory
            for y in np.arange(.8, 8, 1.2):
                p.line([(-11.5, y), (-2.5, y)], '#6a635a', .06)
            p.poly([(-7 + 5.0 * math.cos(a), 8.0 + 4.8 * math.sin(a)) for a in np.linspace(0, math.pi, 24)], p.shade(-12, 0, -2, 0, [(0, '#c9d6d8'), (1, '#6a8088')]), edge='#3a4a50', ew=.12)
            p.poly([(-6.2, 8.4), (-4.8, 8.4), (-3.6, 11.8), (-5.4, 12.7)], '#1c2430')
            with p.at(-5.6, 9.6, 52):
                p.box(0, -.5, 5.2, .5, '#c9a24a', edge='#5a4418', ew=.08)
            p.box(-8.4, 0, -5.8, 4.4, '#3a2a20')
            for x in (-10.4, -4.6):
                p.box(x - .1, 4.6, x + 1.2, 6.6, '#20283a')
            p.box(1.2, 1.4, 9.6, 1.9, '#6a4a2c')                # a reader on a bench
            for x in (2, 8.8):
                p.line([(x, -.2), (x, 1.5)], '#4a3018', .32)
            x = 5.4
            p.line([(x, 2.2), (x, 5.2)], '#16202e', 1.5)
            p.disc(x, 6.5, .72, '#d9b48a')
            p.poly([(x - 1.0, 6.9), (x + 1.0, 6.9), (x + .6, 7.6), (x - .6, 7.6)], '#10141c')
            p.line([(x, 2.1), (x - 2.0, 2.1), (x - 2.0, -.2)], '#10141c', .72)
            wob = .12 * math.sin(f.t * 2)
            p.line([(x, 4.8), (x - 1.0, 3.9), (x - 2.0, 4.6 + wob)], '#16202e', .5)
            with p.at(x - 2.5, 5.0 + wob, 14):
                p.box(-1.7, -1.4, 1.7, 1.5, '#fff8e4', edge='#8a8070', ew=.07)
                p.box(-1.4, .8, 1.4, 1.2, '#3a3a3a')
                for y in (.4, 0, -.4, -.8):
                    p.line([(-1.4, y), (-.15, y)], '#7a7a74', .10)
                    p.line([(.15, y), (1.4, y)], '#7a7a74', .10)
        f.s.glow(*f.px(3, 5), 300, (1, .92, .7), .35)
        f.bloom(.4, 200)
        f.hud('3,500 MILES AWAY', 'MIDNIGHT', 'AND NO MOON IN THE SKY')
    elif i == 7:
        u = f.since(7)
        year = int(min(1927, 1908 + 19 * cl(u / 1.7)))
        f.view(-4 + 4 * u, 8, 32)
        f.sky([(0, '#dfe6ea'), (18, '#b4c5d2'), (60, '#6f8ba4')])
        with f.world() as p:
            for k in range(26):
                larch(p, -62 + k * 5.2, 15 + (k * 7 % 5) * 2, 0, '#8fa39c', 1)
            soil(p)
            p.box(-400, -.4, 400, .5, '#eef4f6')
            for k in range(12):                                # broken trunks in the way
                x = -52 + k * 11.3
                with p.at(x, .8, 78 + (k * 13) % 9):
                    p.poly([(-.8, 0), (.8, 0), (.2, 16), (-.2, 16)], '#7a6a58', edge='#3a3028', ew=.1)
            expedition(p, 2 + 4 * u, .4, f.t, 3)
            x = -28 + 4 * u                                    # a pack horse
            for a, b in ((-2.6, 1), (-2.1, -1), (2.2, 1), (2.7, -1)):
                s_ = .8 * math.sin(f.t * 6) * b
                p.line([(x + a, 4.4), (x + a + .6 * s_, 2.4), (x + a + 1.1 * s_, .5)], '#5a4028', .6)
            p.disc(x, 5.0, 3.5, '#5a4028', squash=.42)
            p.poly([(x + 2, 6.0), (x + 3.2, 4.2), (x + 5.2, 7.8), (x + 4.3, 8.8)], '#5a4028')
            p.poly([(x + 4.1, 9.0), (x + 4.8, 9.4), (x + 6.8, 7.4), (x + 6.3, 6.7)], '#5a4028')
            p.box(x - 2.2, 5.4, x + 1.6, 8.0, '#a8763c', edge='#4a3018', ew=.14, r=.6)
        f.rain(120, 9, .22, '#ffffff', 40, -2, -40, 40, .85, seed=2, slant=-.4)
        f.bloom(.25, 225)
        f.hud('YEAR', str(year), 'THE FIRST TEAM GETS THROUGH' if year == 1927 else 'NOBODY HAS LOOKED YET')
    elif i == 8:
        f.view(0, 0, .60 + .05 * cl(f.since(8) / 3))
        f.sky([(-2000, '#4a4a2c'), (0, '#6a6440'), (2000, '#4a4a2c')])
        c = f._open().c
        c.set_line_cap(1)
        order = seeds(2600, 1500)
        with f.world() as p:
            for n, (x, y, h, a, q, u) in enumerate(order):
                if q < 120 or not (-1000 < x < 1000 and -1000 < y < 1400):
                    continue
                k = f.k(8, q / 1500 * .7 - .25, .25)
                if k <= 0:
                    continue
                L = 58 + 26 * u
                bx, by = x, y
                tx, ty = x + math.cos(a + .10 * (u - .5)) * L * k, y + math.sin(a + .10 * (u - .5)) * L * k
                p.line([(bx + 3, by - 4), (tx + 3, ty - 4)], '#1c1c10', 6, .4)
                p.line([(bx, by), (tx, ty)], (.62 + .2 * u, .52 + .16 * u, .40 + .12 * u), 5.5)
                p.disc(bx, by, 6.5, '#33281c')
            p.disc(0, 0, 118, '#3f3f26')
            for k_ in range(8):                               # the pattern, spelled out
                pass
        for k_ in range(8):
            a = k_ * math.pi / 4 + .39
            f.arrow((180 * math.cos(a), 180 * math.sin(a)), (560 * math.cos(a), 560 * math.sin(a)), GOLD, 16, f.k(8, .7 + .05 * k_, .35))
        f.bloom(.2, 230)
        f.s.text('?', 540, f.mid + 62, 180, RED, f.k(8, 1.3, .2), outline=.08)
        f.big(8, 'FROM ABOVE', 300, 130, WHITE, delay=.1)
    elif i in (9, 10):
        k = f.k(10, .1, .7)
        cx, cy, z = f.track([(9, (0, -1, 18)), (10, (4, 13, 21))], .9)
        f.view(cx, cy, z)
        f.sky([(0, '#efe3cc'), (24, '#c2cdd2'), (80, '#6f8ba4')])
        with f.world() as p:
            for n in range(40):                                # far bare forest
                x = -60 + n * 3.1
                p.line([(x, 0), (x + .3, 15 + n * 7 % 6)], '#a9a49a', .5, .8)
            soil(p)
            for n, x in enumerate((-46, -38, 39, 47, 56)):       # flat trunks on both sides
                s_ = -1 if x < 0 else 1
                with p.at(x, .9, -s_ * 88):
                    p.poly([(-1, 0), (1, 0), (.2, 24), (-.2, 24)], '#8a7862', edge='#3a3028', ew=.12)
            if i == 9:                                         # the hole they expected
                a = .55 + .25 * math.sin(f.t * 6)
                q = [(-24, 1.6), (-20, 3.2), (-16, .4), (-11, -14), (0, -20), (11, -14), (16, .4), (20, 3.2), (24, 1.6)]
                fine = f.k(9, .5, .5)
                p.poly(q, '#160f0a', .66 * fine)
                p.line(q, RED, .8, (.4 + a) * fine, dash=[1.9, 1.7])
            else:
                for n, x in enumerate((-19, -13, -6.5, -1, 5, 11.5, 17, 23.5, 29)):
                    g = f.k(10, .05 + .07 * n, .22)
                    if g > 0:
                        pole(p, x, (33 + (n * 11 % 7) * 1.6) * g, (n % 3 - 1) * 1.3)
            expedition(p, mix(-20, -15, cl(f.since(9) / 2.2)) if i == 9 else 9.0, 1.4 * f.k(9, .7, .8) if i == 9 else 0, f.t if i == 9 else 0, 3)
        f.bloom(.25, 225)
        if i == 9:
            f.big(9, 'CRATER?', 420, 230, RED, delay=.7)
        else:
            f.big(10, 'STILL STANDING', 330, 165, GOLD, delay=1.0)
    elif i == 11:
        f.view(0, 26, 11.6)
        f.sky([(0, '#f0b878'), (30, '#c9705a'), (75, '#4a3454'), (130, '#1a1630')])
        u = f.since(11)
        w = f.k(11, .5, .5)
        with f.world() as p:
            soil(p)
            for k in range(3):                                 # blast rings coming down
                v = (u * .55 + k / 3) % 1
                p.disc(0, 76, 14 + 74 * v, None, .55 * (1 - v), edge='#ffe6b8', ew=1.0)
            for n in range(-9, 10):
                x = n * 5.0
                if abs(n) <= 2:
                    pole(p, x, 23 + abs(n * 5 % 3) * 1.5, .6 * math.sin(f.t * 30 + n) * (1 - f.k(11, 1.8, .5)), '#3a302a')
                else:
                    s_ = 1 if n > 0 else -1
                    lean = -s_ * mix(4, 84, ss((u - .35 - .05 * abs(n)) / .5))
                    if abs(lean) < 40:
                        larch(p, x, 23 + abs(n * 7 % 4) * 1.5, lean)
                    else:
                        with p.at(x, .6, lean):
                            p.poly([(-.9, 0), (.9, 0), (.2, 23), (-.2, 23)], '#8a7862', edge='#3a3028', ew=.12)
        star(f, *f.px(0, 74), 72 + 4 * math.sin(f.t * 15), f.t)
        for x in (-7, 0, 7):
            f.arrow((x, 58), (x, 32), RED, 20, f.k(11, 1.0, .35))
        for s_ in (-1, 1):
            f.arrow((s_ * 17, 60), (s_ * 36, 14), WHITE, 13, f.k(11, .6, .35))
        f.bloom(.5, 185)
        f.big(11, 'STRAIGHT DOWN', 250, 150, GOLD, delay=1.2)
    elif i == 12:
        u = f.since(12)
        f.view(0, 1.6, 60)
        f.sky([(-20, '#c9a884'), (-11, '#7f93a4'), (2, '#2a4a78'), (14, '#0a1430')], .5)
        with f.world() as p:
            p.poly([(-12, -20), (-12, -8.6), (-6, -8.2), (0, -8.7), (6, -8.3), (12, -8.8), (12, -20)], '#2c4a34')
            for k in range(60):
                x = -10 + k * .34
                p.poly([(x - .16, -8.8), (x + .16, -8.8), (x, -8.1 + .12 * (k % 3))], '#1c3626')
        t0 = 1.0
        k = cl(u / t0)
        x, y = mix(6.5, 0, k), mix(9.5, 1.8, k)
        if u < t0:
            sx, sy = f.px(x, y)
            fireball(f, sx, sy, 96, 50, .8)
            rock(f, x, y, 2.1, u)
        else:
            v = u - t0
            sx, sy = f.px(0, 1.8)
            star(f, sx, sy, 150 * (1 - .35 * cl(v / 2)) * eo(v / .15), f.t, 1.0)
            r = np.random.default_rng(9)
            for n, (a, b, c_, d) in enumerate(r.random((90, 4))):
                q = (1.5 + 8.5 * b) * eo(v / 1.7)
                px_, py_ = q * math.cos(a * 6.283), 1.8 + q * math.sin(a * 6.283) * .8 - .3 * v
                f.s.dot(*f.px(px_, py_), (7 + 20 * c_ * c_) * max(.3, 1 - v / 4), (1, .85 - .35 * d, .5 - .3 * d), cl(1.5 - v / 3))
            f.puffs(0, 2, 40, 2, 13, 2.2, '#8a7a78', .35 * cl(v), .16, seed=4)
        f.veil('#fff4dc', .8 * max(0, 1 - abs(u - t0) * 5))
        f.bloom(.5, 190)
        f.big(12, 'NEVER LANDED', 300, 165, GOLD, delay=1.6)
    else:
        f.view(0, -8.2, 40)
        f.sky([(0, '#efe3cc'), (12, '#c2cdd2'), (40, '#6f8ba4')])
        with f.world() as p:
            for n in range(20):
                p.line([(-16 + n * 1.7, 0), (-15.8 + n * 1.7, 9 + n * 7 % 4)], '#a9a49a', .35, .8)
            soil(p)
            pit = 9.5 * f.k(13, .1, 1.2)
            p.poly([(-6, .1), (-5.2, -pit), (5.2, -pit), (6, .1)], '#241b14')
            p.poly([(-5.2, -pit), (5.2, -pit), (5.2, -pit + .4), (-5.2, -pit + .4)], '#6a7a84')
            for x, fc in ((-3.4, 1), (3.2, -1)):
                b = .5 + .5 * math.sin(f.t * 6 + x)
                p.person(x, -pit + .3, 5.8, '#7a2f2a' if x < 0 else '#2f4a6a', arms=.35 + .35 * b, face=fc, lean=-6 * fc)
                p.line([(x + fc * 1.2, -pit + 4.2 + b), (x + fc * 2.4, -pit + .5 + b)], '#a8763c', .22)
                p.poly([(x + fc * 2.2, -pit + .9 + b), (x + fc * 2.9, -pit + .7 + b), (x + fc * 2.8, -pit - .1 + b), (x + fc * 2.2, -pit + .1 + b)], '#aeb8be')
            p.person(9.4, 0, 5.8, '#4a4a34', arms=.55, face=-1)
            for n in range(12):
                p.disc(-9.5 + (n * 7 % 13) * .28, .3 + (n % 3) * .5, .8, '#5a4632')
        f.bloom(.25, 225)
        k = f.k(13, 1.1, .3)
        if k > 0:
            sx, sy = f.px(-1.2 + 2.6 * math.sin(f.t * 2), -13.6)
            f.s.dot(sx, sy, 105 * k, (.80, .92, 1), .22)
            f.s.ring(sx, sy, 105 * k, (.16, .12, .10), 1, 36)
            f.s.ring(sx, sy, 105 * k, (.80, .66, .34), 1, 20)
            c = f.s.c
            c.set_line_cap(1)
            for w, tone in ((52, (.16, .12, .10)), (34, (.80, .66, .34))):
                c.set_source_rgba(*tone, k)
                c.set_line_width(w)
                c.move_to(sx + 86 * k, sy + 70 * k)
                c.line_to(sx + 225 * k, sy + 140 * k)
                c.stroke()
        f.big(13, 'NOT ONE PIECE', 240, 140, RED, 'THAT EVERYBODY AGREES ON', .8)


def rock(f, x, y, r, t):
    rng = np.random.default_rng(3)
    pts = [(x + r * (.8 + .35 * v) * math.cos(a + t * 1.4), y + r * (.8 + .35 * v) * math.sin(a + t * 1.4)) for a, v in zip(np.linspace(0, 6.283, 13)[:-1], rng.random(12))]
    with f.world() as p:
        p.poly(pts, p.shade(x - r, y - r, x + r, y + r, [(0, '#ffb45a'), (.35, '#8a5a40'), (1, '#2c2422')]), edge='#ffdc96', ew=.12)
        for a, v, w in rng.random((8, 3)):
            q = r * .65 * v
            p.disc(x + q * math.cos(a * 6.28 + t * 1.4), y + q * math.sin(a * 6.28 + t * 1.4), r * (.07 + .11 * w), '#2a1f1c', .6)


def cover(f):
    eye = Eye((60, 200, -600), (0, 60, 30), 1150, 1180)
    f.sky([(0, '#000000'), (1, '#000000')])
    land(f, eye, BURNING, '#33291f', '#8a6440', '#3a2834')
    star(f, 540, 740, 150, .4)
    forest(f, eye, 5000, light=(1.15, .94, .74))
    f.bloom(.5, 185)
    f.s.text('NO', 540, 420, 270, WHITE, outline=.07, fit=960)
    f.s.text('CRATER', 540, 1720, 280, GOLD, outline=.07, fit=1000)


def sound(m):
    m.score('fire', 0, m.at(1), .8)
    m.score('space', m.at(1), m.at(2) + 1.2, .4)
    m.score('fire', m.at(3), m.at(6), 1)
    m.score('night', m.at(6), m.at(7), 0)
    m.score('space', m.at(7), m.at(11), .6)
    m.score('deep', m.at(11), m.seconds, .8)
    m.fx(m.explosion(3), 0, .9)
    m.fx(m.whoosh(m.at(2) - m.at(1), 120, 3600), m.at(1), .7, .4)
    m.fx(m.rumble(m.at(2) - m.at(1), 120), m.at(1), .7)
    blow = m.q[2][1] - .42
    m.fx(m.whoosh(1.5, 200, 5200), blow - 1.5, .6)
    m.fx(m.explosion(4), blow, 1.6)
    m.fx(m.crack(), blow, 1.1)
    for n in range(12):
        m.fx(m.boom(.6, 70), m.at(3) + .15 + n * .13, .35, n / 6 - 1)
    m.fx(m.boom(2, 32), m.at(3) + .75, .9)
    m.fx(m.explosion(2.6), m.at(4) + .85, 1.0)
    m.fx(m.crack(), m.at(4) + .95, .7)
    m.fx(m.knock(140), m.at(4) + 1.4, .8, -.4)
    m.fx(m.rumble(m.at(6) - m.at(5), 160), m.at(5), 1.3)
    for n in range(12):
        m.fx(m.crack(), m.at(5) + .1 + n * .19, .30, (n * 5 % 9) / 4.5 - 1)
    m.fx(m.ping(81, 2.2), m.at(6) + .15, .35)
    m.fx(m.rush(.4, 1500, 7000), m.at(6) + 1.5, .3)
    m.fx(m.rush(m.at(8) - m.at(7), 300, 1800), m.at(7), .35)
    for n in range(8):
        m.fx(m.tick(900 + 90 * n), m.at(7) + .1 + n * .2, .5)
    for n in range(8):
        m.fx(m.whoosh(.4, 500, 4000), m.at(8) + .65 + .05 * n, .22, n / 4 - 1)
    m.fx(m.ping(66, 1.6), m.at(8) + 1.3, .5)
    m.fx(m.groan(1.8, 50, 38), m.at(9) + .5, .9)
    for n in range(9):
        m.fx(m.knock(110 + 16 * n), m.at(10) + .08 + .07 * n, .5, n / 4.5 - 1)
    m.fx(m.boom(2, 38), m.at(10) + 1.0, .8)
    m.fx(m.whoosh(1.0, 200, 3000, False), m.at(11) + .9, .7)
    m.fx(m.boom(2, 34), m.at(11) + 1.2, 1.0)
    m.fx(m.whoosh(1.0, 300, 5000), m.at(12), .7)
    m.fx(m.explosion(3.4), m.at(12) + 1.0, 1.2)
    for n in range(4):
        m.fx(m.rush(.3, 700, 4200), m.at(13) + .1 + n * .3, .4, n / 3 - .5)
    m.fx(m.ping(62, 2), m.at(13) + 1.1, .5)
