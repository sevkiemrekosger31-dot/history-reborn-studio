"""Krakatoa, 1883: the bang that was heard 3,000 miles away. Units are kilometers in the volcano pictures and feet on ships and shores; y = 0 is the sea."""
import functools
import math

import numpy as np

from studio.cut import GOLD, H, RED, SKY, W, WHITE, Art, cl, eo, mix, ss, star_plate

ID = 'krakatoa'
TOPIC = 'Krakatoa'
TITLE = 'This Explosion Was Heard 3,000 Miles Away'
ABOUT = ('On August 27, 1883, at 10:02 in the morning, the volcano Krakatoa in Indonesia blew itself apart. People on an island 3,000 miles away '
         'heard it and thought of cannons. This cutaway follows the sound, the pressure wave that went around the world at least three times, '
         'the collapse of the island and the red sunsets that followed. The inside of the volcano is simplified.')
TAGS = ['Krakatoa', 'Volcano', '1883', 'Loudest Sound', 'Natural Disasters']
SOURCES = [
    ('10:02 a.m., heard on Rodrigues 3,000 miles away like heavy guns, eardrums of a crew 40 miles away, Boston to Dublin, four hours, three to four times around the Earth',
     'https://nautil.us/the-sound-so-loud-that-it-circled-the-earth-four-times-235101/'),
    ('Northern two thirds of the island collapsed, about 36,000 deaths, waves up to 135 feet, new cone since the 1920s', 'https://www.ncei.noaa.gov/news/day-historic-krakatau-eruption-1883'),
    ('Three months of rumbling since May 20, collapse into the drained chamber, Anak Krakatau from 1927', 'https://ebsco.com/research-starters/science/krakatau'),
    ('Fire engines called out in New York, Poughkeepsie and New Haven because of the red sunsets', 'https://en.wikipedia.org/wiki/1883_eruption_of_Krakatoa'),
    ('Tsunami of 100 to 135 feet, vivid red sunsets around the globe', 'https://www.wbur.org/endlessthread/2023/07/24/best-of-summer-krakatau-the-loudest-sound'),
]
LINES = [
    ('This explosion was *heard*|*3,000 miles* away.', 'This explosion was heard three thousand miles away.', .30),
    ('1883, Indonesia. A volcano called *Krakatoa*|has been rumbling for *months.*', 'Eighteen eighty-three, Indonesia. A volcano called Krakatoa has been rumbling for months.', .28),
    ('Deep inside,|the pressure keeps *building.*', None, .28),
    ('Then, one August morning, at *10:02,*|it blows itself *apart.*', 'Then, one August morning, at ten oh two, it blows itself apart.', .30),
    ('*Forty miles* away,|the blast breaks sailors\' *eardrums.*', "Forty miles away, the blast breaks sailors' eardrums.", .28),
    ('Four *hours* later, on a far-off island,|people hear *cannons.*', None, .28),
    ('But there are no cannons.|It is the *volcano.*', None, .28),
    ("That's like being in *Boston*|and hearing a bang in *Ireland.*", None, .28),
    ('And the air wave goes around the *planet.*|At least *three times.*', None, .28),
    ('Two thirds of the island|sinks into the *sea.*', None, .26),
    ('It pushes up waves *100 feet* high.|About *36,000 people* die.', 'It pushes up waves one hundred feet high. About thirty-six thousand people die.', .34),
    ('Its dust turns sunsets so *red*|that New York calls out *fire engines.*', None, .30),
    ('Today, in the same spot,|a *new* volcano is growing.', None, .28),
    ('Its name means|*Child of Krakatoa.*', None, .30),
    ('And the *parent?*', None, .08),
]
HOME, FAR, BOSTON, DUBLIN = (105.4, -6.1), (63.4, -19.7), (-71.06, 42.36), (-6.26, 53.35)
ASH, ASH2 = '#8f7d88', '#1c1420'


def lerp(a, b, k):
    return tuple(mix(int(a[q:q + 2], 16), int(b[q:q + 2], 16), k) / 255 for q in (1, 3, 5))


# --- the volcano -------------------------------------------------------------------------
def peaks(x):
    """The old island from the side: a tall southern cone and two lower ones to the north (left)."""
    return max(.81 * math.exp(-abs((x - 2.6) / 1.25) ** 1.45), .45 * math.exp(-abs((x + .3) / .85) ** 1.6), .13 * math.exp(-abs((x + 2.7) / .85) ** 2), 0) - .05


XS = np.linspace(-4.6, 5.4, 160)


@functools.lru_cache(None)
def island():
    def paint(p):
        pts = [(x, peaks(x) * 1.9) for x in XS]
        p.poly(pts + [(5.4, -.4), (-4.6, -.4)], p.shade(0, 1.5, 0, 0, [(0, '#6a5a4e'), (.45, '#4f6a42'), (1, '#2c4a30')]), edge='#1c2a1c', ew=.03)
        with p.clip(pts + [(5.4, -.4), (-4.6, -.4)]):
            r = np.random.default_rng(3)
            for a, b, c in r.random((420, 3)):
                x = -4.6 + 10 * a
                p.disc(x, peaks(x) * 1.9 * b, .03 + .07 * c, ('#3f6a3a', '#24402a', '#7a8a52')[int(c * 3)], .6)
            for k in range(26):
                x = -4 + k * .36
                p.line([(x, peaks(x) * 1.9), (x + .18 * (1 if x > 2.6 else -1), peaks(x) * 1.0)], '#241f1c', .025, .5)
    return Art(-4.7, -.4, 5.5, 1.7, 100, paint, grain=.14)


def column(f, x, y, h, w, power=1., seed=2, light=ASH, dark=ASH2, wide=2.4, fresh=True):
    """A boiling ash column with a spreading head."""
    r, balls = np.random.default_rng(seed), []
    for a, b, c in r.random((92, 3)):
        u = (a + f.t * .035 * (1 + b)) % 1
        head = ss((u - .62) / .38)
        spread = w * (.30 + .45 * u + wide * head)
        bx = x + (b - .5) * 2 * spread + .05 * w * math.sin(f.t * 1.7 + 20 * c)
        balls.append((u, bx, y + h * u * (1 - .10 * abs(b - .5) * head), w * (.30 + .26 * c + .42 * u) * (1 + .35 * head)))
    balls.sort(key=lambda q: -q[0])
    f.cloud([q[1:] for q in balls], light, dark, power)
    if fresh:
        with f.world() as p:
            for k in range(3):                                     # lightning inside
                on = math.sin(f.t * 13 + k * 2.1) * math.sin(f.t * 5.3 + k) > .62
                if on:
                    q = np.random.default_rng(int(f.t * 9) + k).random(9)
                    px, py = x + (q[0] - .5) * w, y + h * (.86 - .2 * k)
                    pts = [(px, py)]
                    for v in q[1:]:
                        px, py = px + (v - .5) * w * .7, py - h * .055
                        pts.append((px, py))
                    p.line(pts, '#b9a0ff', .10 * w, .35)
                    p.line(pts, '#ffffff', .035 * w, 1)


def sea(f, top, deep, y=0., amp=.02, foam='#f3d9c8', x0=-40, x1=40, a=1.):
    with f.world() as p:
        q = [(x, y + amp * (math.sin(x * 2.2 / (amp * 40) + f.t * 1.7) + .5 * math.sin(x * 5.1 / (amp * 40) - f.t * 2.6))) for x in np.linspace(f.cx - 600 / f.z, f.cx + 600 / f.z, 160)]
        p.poly(q + [(f.cx + 600 / f.z, y - 3000 / f.z), (f.cx - 600 / f.z, y - 3000 / f.z)], p.shade(0, y, 0, y - 900 / f.z, [(0, top, a), (1, deep, 1)]))
        p.line(q, foam, 3.5 / f.z, .8)


def shock(f, x, y, r, a=1., w=1.):
    """The sound itself, drawn as a pale half ring over the sea."""
    with f.world() as p:
        for k, (d, al) in enumerate(((0, .85), (-.035, .35), (-.08, .2))):
            q = r * (1 + d)
            p.line([(x + q * math.cos(v), y + q * .92 * math.sin(v)) for v in np.linspace(0, math.pi, 90)], '#ffffff', w * (12 - 3 * k) / f.z, al * a)


def schooner(p, x, y, s=1., turn=0., tone='#0c0a12'):
    with p.at(x, y, turn, s):
        p.poly([(-1.1, .22), (1.25, .28), (.95, 0), (-.95, 0)], tone)
        p.line([(1.1, .26), (1.7, .44)], tone, .05)
        for q, h in ((-.45, 1.75), (.4, 1.9)):
            p.line([(q, .2), (q, h)], tone, .05)
            p.poly([(q + .04, h - .12), (q + .70, .55), (q + .04, .42)], '#cdb9a8')
            p.poly([(q - .04, h - .30), (q - .5, .52), (q - .04, .42)], '#a8948a')


def eruption(f, u=0., cy=4.75):
    """The finished picture: island in pieces, column to the top of the frame, rings of sound."""
    f.view(.6, cy, 92 + 5 * u, 900)
    f.sky([(-6, '#0c0a14'), (0, '#ffb072'), (2.2, '#d9583c'), (6, '#6a2438'), (12, '#1c1024'), (20, '#0c0814')], .25)
    for k in range(3):
        v = (f.t * .34 + k / 3) % 1
        shock(f, .4, .2, 1.5 + 9 * v, .8 * (1 - v) ** .7)
    column(f, .4, .7, 12.6, 1.55, seed=2, light='#a88a8a', dark='#1c1218')
    f.fire(.4, .1, 60, 5.6, 1.7, 1.0, 1, seed=4, rate=1.5)
    f.fire(-1.6, 0, 26, 2.6, 1.3, .62, .9, seed=6, rate=1.4)
    f.fire(1.9, 0, 26, 2.8, 1.2, .62, .9, seed=7, rate=1.4)
    f.art(island(), 0, 0, tone=(.62, .40, .38), keep=(1.75, None), rough=.5)
    f.art(island(), 0, 0, tone=(.62, .40, .38), keep=(None, -1.2), rough=.5)
    f.puffs(.4, .1, 40, 1.6, 8.4, .8, '#3a2830', .75, .3, seed=8)
    r = np.random.default_rng(9)
    with f.world() as p:                                            # rocks on their arcs, each with a tail of fire
        for a, b, c in r.random((34, 3)):
            v = (b + f.t * (.22 + .14 * a)) % 1
            an, sp = math.radians(28 + 124 * a), 6.4 + 5.2 * c
            at = lambda q: (.4 + math.cos(an) * sp * q, .8 + math.sin(an) * sp * 1.25 * q - 7.2 * q * q)
            pts = [at(max(0, v - .012 * m)) for m in range(7)]
            if pts[0][1] < -.05:
                continue
            for m in range(6):
                p.line(pts[m:m + 2], '#ff9a3c', .09 * (1 - m / 7), .8 * (1 - m / 7))
            p.disc(*pts[0], .06 + .09 * c, '#1c1012', edge='#ffd27a', ew=.025)
    sea(f, '#8a3a34', '#0a0a14', amp=.03, foam='#ffc89a')
    with f.world() as p:
        for k in range(36):
            y = -.15 - k * .13
            p.line([(.4 - .5 * math.sin(k * 2.3) - .9 - .05 * k, y), (.4 - .5 * math.sin(k * 2.3) + .9 + .05 * k, y)], '#ff9a52', .05, .34 * (1 - k / 40))
        schooner(p, -3.6, -1.75 + .05 * math.sin(f.t * 2), .95, 5 * math.sin(f.t * 1.6))
        schooner(p, 4.3, -.85 + .03 * math.sin(f.t * 2.3), .52, -4 * math.sin(f.t * 1.9))


# --- the globe ----------------------------------------------------------------------------------
class Globe:
    def __init__(self, f, x, y, r, lon, lat, light=(-.35, .45, .85)):
        self.f, self.x, self.y, self.r, self.lon, self.lat = f, x, y, r, math.radians(lon), math.radians(lat)
        f.s.world('earth', x, y, r, f.t, lon / 360 + .5, self.lat, light=light, spin=f.t * .002)

    def at(self, lon, lat):
        a, b = math.radians(lon) - self.lon, math.radians(lat)
        X, Y, Z = math.cos(b) * math.sin(a), math.sin(b), math.cos(b) * math.cos(a)
        return self.x + X * self.r, self.y - (Y * math.cos(self.lat) - Z * math.sin(self.lat)) * self.r, Y * math.sin(self.lat) + Z * math.cos(self.lat)

    def line(self, pts, tone, w, a=1.):
        """Only what lies on our side of the Earth."""
        c = self.f.s.c
        c.set_source_rgba(*tone, a)
        c.set_line_width(w)
        c.set_line_cap(1)
        c.set_line_join(1)
        run = False
        for lon, lat in pts:
            x, y, z = self.at(lon, lat)
            if z > .02:
                c.line_to(x, y) if run else c.move_to(x, y)
            run = z > .02
        c.stroke()

    def ring(self, home, deg, tone, w, a=1.):
        """All places at the same distance from a point."""
        lo, la, d = math.radians(home[0]), math.radians(home[1]), math.radians(deg)
        pts = []
        for b in np.linspace(0, 2 * math.pi, 181):
            q = math.asin(cl(math.sin(la) * math.cos(d) + math.cos(la) * math.sin(d) * math.cos(b), -1, 1))
            pts.append((math.degrees(lo + math.atan2(math.sin(b) * math.sin(d) * math.cos(la), math.cos(d) - math.sin(la) * math.sin(q))), math.degrees(q)))
        self.line(pts, tone, w, a)

    def dot(self, place, tone, r, a=1.):
        x, y, z = self.at(*place)
        if z > 0:
            self.f.s.dot(x, y, r + 6, (.02, .02, .05), .8 * a)
            self.f.s.dot(x, y, r, tone, a)
        return x, y, z


def space(f):
    f.view(0, 0, 1)
    f.sky([(-1000, '#04050c'), (1000, '#080a18')])
    f.img = np.maximum(f.img, star_plate())


# --- people ---------------------------------------------------------------------------------------
def person(p, x, y, h=5.8, tone='#f0ece2', legs='#22304a', hat=None, ears=False, point=0., face=1, lean=0., skin='#c98f68', step=0.):
    """Plain figures; ears puts both hands on the head."""
    with p.at(x, y, lean, h, sx=h * face):
        for s in (-1, 1):
            p.line([(0, .47), (s * (.045 + .12 * step), .02)], legs, .10)
        p.poly([(-.12, .80), (.12, .80), (.10, .45), (-.10, .45)], tone, edge='#1c1a22', ew=.012)
        for s in (-1, 1):
            if ears:
                q = [(s * .11, .77), (s * .25, .84), (s * .10, .93)]
            elif s == 1 and point:
                q = [(.11, .77), (.25, .77 + .10 * point), (.39, .77 + .24 * point)]
            else:
                q = [(s * .11, .77), (s * .16, .62), (s * .14, .47)]
            p.line(q, '#1c1a22', .088)
            p.line(q, tone, .064)
            p.disc(*q[-1], .034, skin)
        p.disc(0, .92, .078, skin)
        if hat == 'cap':
            p.poly([(-.09, .955), (.09, .955), (.10, 1.01), (-.10, 1.01)], '#f7f7f4', edge='#1c1a22', ew=.01)
        elif hat == 'sun':
            p.poly([(-.17, .95), (.17, .95), (.07, .985), (.05, 1.04), (-.05, 1.04), (-.07, .985)], '#e2cf9a', edge='#5a4a2a', ew=.01)


def palm(p, x, y, h, t, lean=0., tone='#1f5a3a', trunk='#6a4a30'):
    top = (x + lean * h, y + h)
    pts = [(x + lean * h * u * u, y + h * u) for u in np.linspace(0, 1, 12)]
    for k, (a, b) in enumerate(zip(pts[:-1], pts[1:])):
        p.line([a, b], trunk, h * (.050 - .0022 * k))
    for k in range(9):
        a = math.radians(-24 + k * 28.5) + .06 * math.sin(t * 1.7 + k)
        q = [(top[0] + h * .42 * u * math.cos(a), top[1] + h * .42 * (u * math.sin(a) - .75 * u * u)) for u in np.linspace(0, 1, 9)]
        p.poly(q + [(v[0], v[1] - h * .055 * math.sin(math.pi * n / 8)) for n, v in list(enumerate(q))[::-1]], tone, edge='#0f3020', ew=h * .004)
    for k in (-1, 0, 1):
        p.disc(top[0] + k * h * .022, top[1] - h * .02, h * .020, '#5a3a20')


# --- pictures -----------------------------------------------------------------------------------------
def inside(f, k, fall=0., plug=True):
    """The mountain cut open. k is the pressure, fall is how far the middle has dropped."""
    with f.world() as p:
        ground = [(x, -.55 - .12 * abs(x - .3)) for x in np.linspace(-9, 10, 80)]
        shape = [(x, max(peaks(x) * 1.9, -.55 - .12 * abs(x - .3))) for x in np.linspace(-4.6, 5.4, 160)]
        keep = [(x, y) for x, y in shape if x > 1.9 or x < -2.6] if fall else shape
        p.poly([(-9, -30), (-9, ground[0][1])] + [g for g in ground if g[0] < -4.6] + shape + [g for g in ground if g[0] > 5.4] + [(10, -30)],
               p.shade(0, 1.4, 0, -7, [(0, '#7a5a48'), (.25, '#5a4038'), (.6, '#3a2a30'), (1, '#1c141c')])) if not fall else None
        if fall:
            left = [g for g in ground if g[0] < -4.6] + [q for q in shape if q[0] < -2.2]
            right = [q for q in shape if q[0] > 1.95] + [g for g in ground if g[0] > 5.4]
            pit = [(-2.0, -.8), (-1.5, -2.5), (0, -2.9), (1.4, -2.5), (1.9, -.6)]
            p.poly([(-9, -30)] + left + pit + right + [(10, -30)], p.shade(0, 1.4, 0, -7, [(0, '#7a5a48'), (.25, '#5a4038'), (.6, '#3a2a30'), (1, '#1c141c')]))
        for m in range(7):                                             # rock layers
            y = -1.3 - m * .72
            p.line([(x, y - .10 * abs(x) * .3 + .08 * math.sin(x * 2 + m)) for x in np.linspace(-9, 10, 60)], '#8a6450', .035, .5)


def draw(f):
    i, n = f.i, f.q[f.i][1] - f.q[f.i][0]
    if i in (0, 14):
        eruption(f, cl(f.t / 3) if i == 0 else 0)
        f.shake(6)
        f.bloom(.65, 175)
        if i == 0:
            f.big(0, 'HEARD', 270, 150, WHITE, delay=-.3)
            f.big(0, '3,000 MILES AWAY', 430, 170, GOLD, delay=-.3)
    elif i == 1:
        u = cl(f.since(1) / n)
        f.view(.4, 2.6, 92 + 8 * u, 900)
        f.sky([(-6, '#0c3a48'), (0, '#ffe9c4'), (2.4, '#9fd3dc'), (7, '#4f9ac0'), (14, '#2a6a9c')])
        f.puffs(-2, 5, 18, .6, 12, 1.0, '#ffffff', .35, .03, drift=1.2, seed=3)
        f.puffs(-2.7, .3, 26, 5.2, .5, .42, '#6a6068', .75, .16, drift=1.4, seed=5)
        f.puffs(-.3, .8, 22, 4.2, .4, .34, '#7a7078', .7, .18, drift=1.2, seed=6)
        f.fire(-2.7, .2, 9, .5, .3, .20, .6 + .4 * math.sin(f.t * 6), seed=2)
        f.art(island(), 0, 0)
        sea(f, '#1f8a94', '#062a38', amp=.025, foam='#eafffb')
        f.view(0, 14, 17, 900)
        with f.world() as p:
            p.poly([(-40, -12), (-28, -7.4), (-12, -8.4), (4, -10.4), (20, -13), (34, -16), (34, -60), (-40, -60)], p.shade(0, -8, 0, -40, [(0, '#e2c88e'), (.4, '#b08a54'), (1, '#4a3420')]))
            for x, y, h, le in ((-25, -8, 34, .22), (-18.5, -8.4, 24, .30), (-31, -8, 26, .10)):
                palm(p, x, y, h, f.t, le)
            person(p, -7.4, -9.0, 6.2, '#d98a4a', '#5a3a2c', 'sun', point=1)
            person(p, -3.2, -9.4, 5.8, '#4a7a8a', '#3a2c2a', 'sun', point=.6 + .3 * math.sin(f.t * 3))
        f.bloom(.3, 215)
        f.hud('MAY TO AUGUST 1883', 'KRAKATOA', 'INDONESIA')
    elif i == 2:
        u = cl(f.since(2) / n)
        f.view(.5, mix(-.9, -1.75, ss(u * 1.6)), mix(94, 110, ss(u * 1.6)), 880)
        f.shake(1 + 5 * u)
        f.sky([(-6, '#0c3a48'), (0, '#ffd9ac'), (2.4, '#c9a8a0'), (7, '#5a6a8c'), (14, '#2a3a5c')])
        f.puffs(-2.7, .3, 20, 4.2, .5, .36, '#4a4048', .7, .2, drift=1.2, seed=5)
        sea(f, '#1f7a86', '#0a3444', amp=.02)
        inside(f, u)
        hot = .75 + .25 * math.sin(f.t * 5)
        with f.world() as p:
            s = 1 + .10 * u + .015 * math.sin(f.t * 9)
            room = [(.2 + 2.9 * s * math.cos(a) * (1 + .06 * math.sin(3 * a)), -3.9 + 1.25 * s * math.sin(a) * (1 + .08 * math.cos(2 * a))) for a in np.linspace(0, 2 * math.pi, 70)]
            p.lamp(.2, -3.6, 5.2, (1, .42, .12), .55 + .35 * u)
            for pts, w in (([(-.4, -2.9), (-.45, -1.6), (-.32, .62)], .46), ([(-1.4, -3.1), (-2.3, -1.5), (-2.7, .16)], .26), ([(1.6, -3.0), (2.35, -1.3), (2.6, 1.2)], .30)):
                p.line(pts, '#5a1a10', w + .16)
                p.line(pts, '#ff7a24', w)
                p.line(pts, '#ffd86a', w * .42)
            p.poly(room, p.shade(0, -2.6, 0, -5.2, [(0, '#ffd86a'), (.4, '#ff8a2a'), (1, '#c2341c')]), edge='#5a1a10', ew=.12)
            p.poly([(-.66, .42), (-.02, .42), (-.12, .84), (-.54, .84)], '#4a3a3a', edge='#1c1214', ew=.04)          # the plug
            r = np.random.default_rng(4)
            for a, b, c in r.random((int(40 + 110 * u), 3)):                                                        # gas
                v = (b + f.t * (.22 + .3 * a)) % 1
                x, y = -2.2 + 4.8 * a, -4.8 + 2.0 * v
                if ((x - .2) / 2.8) ** 2 + ((y + 3.9) / 1.15) ** 2 < 1:
                    p.disc(x, y, .035 + .075 * c * (.5 + u), '#fff6d8', .9)
            for a, b, c in r.random((26, 3)):
                v = (b + f.t * (.35 + .3 * a)) % 1
                p.disc(-.42 + .2 * (c - .5), -2.9 + 3.2 * v, .05 + .05 * c, '#fff6d8', .9)
        f.bloom(.6, 170)
        for k, a in enumerate((198, 232, 270, 308, 342, 24, 156)):
            q = math.radians(a)
            f.arrow((.2 + 2.0 * math.cos(q), -3.9 + .7 * math.sin(q)), (.2 + 3.5 * math.cos(q), -3.9 + 1.75 * math.sin(q)), WHITE, 10, f.k(2, .30 * n + .04 * k, .3))
        f.big(2, 'PRESSURE', 300, 190, RED, delay=.35 * n)
    elif i == 3:
        t0 = f.q[3][0] + .60 * n
        u = f.t - t0
        if u < 0:
            f.view(.5, 1.5, 104 + 8 * cl(f.since(3) / n), 880)
            f.shake(4 + 8 * cl(f.since(3) / (.6 * n)))
            f.sky([(-6, '#0c2a38'), (0, '#ffc89a'), (2.4, '#a8848c'), (7, '#4a4a6c'), (14, '#1c2440')])
            f.puffs(-.4, .8, 34, 4.8, .8, .46, '#3a3038', .8, .34, drift=.8, seed=5)
            f.puffs(-2.7, .3, 24, 4.8, .5, .40, '#3a3038', .8, .3, drift=.8, seed=6)
            f.fire(-.35, .7, 26, 1.6, .5, .32, 1, seed=3)
            f.fire(-2.7, .2, 16, .9, .4, .26, 1, seed=2)
            f.art(island(), 0, 0, tone=(.9, .72, .68))
            sea(f, '#2a5a68', '#0a1c28', amp=.04)
        else:
            f.view(.6, mix(1.5, 4.75, eo(u / .9)), mix(112, 92, eo(u / .9)), 900)
            f.shake(22 * max(0, 1 - u / 1.5))
            f.sky([(-6, '#0c0a14'), (0, '#ffb072'), (2.2, '#d9583c'), (6, '#6a2438'), (12, '#1c1024')], .25)
            grow = eo(u / 1.5)
            column(f, .4, .5, 2 + 10.6 * grow, .7 + .85 * grow, seed=2, light='#a88a8a', dark='#1c1218')
            f.fire(.4, .1, 70, 7.5 * grow + 1, 2.4, 1.3, 1, seed=4, rate=1.6)
            f.art(island(), 0, 0, tone=(.6, .4, .38), keep=(1.75, None), rough=.5)
            f.art(island(), 0, 0, tone=(.6, .4, .38), keep=(None, -1.2), rough=.5)
            f.burst(.4, .6, t0, 120, 13, '#ffc46a', .16, 2.2, seed=3, gravity=7)
            f.burst(.4, .6, t0, 80, 11, '#1c1216', .34, 2.4, seed=5, gravity=7)
            shock(f, .4, .2, .5 + 13 * u, max(0, 1 - u / 1.1), 1.8)
            sea(f, '#8a3a34', '#0a0a14', amp=.05, foam='#ffc89a')
            f.veil('#fff2dc', .95 * max(0, 1 - u * 3))
        f.bloom(.65, 172)
        f.hud('AUGUST 27, 1883', '10:01 AM' if u < 0 else '10:02 AM', colour=GOLD if u < 0 else (1, .5, .3))
    elif i == 4:
        hit = f.q[4][0] + .34 * n
        u = f.t - hit
        f.view(4, 22, 15.4, 900)
        f.shake(15 * max(0, 1 - u / 1.2) if u > 0 else 0)
        f.sky([(-30, '#0a2430'), (0, '#ffc08a'), (20, '#b98a92'), (60, '#4a4a74'), (110, '#1c2244')])
        with f.world() as p:                                              # far away on the horizon
            p.poly([(26, 0), (30, 1.6), (33, .7), (36, 0)], '#3a2c3c')
        f.cloud([(31 + 2.4 * math.sin(k * 2.1) * (.4 + k / 12), 2 + k * 2.5, 2.0 + k * .36) for k in range(12)][::-1], '#8a747c', '#2a2030')
        f.fire(31, 1, 10, 5, 1.6, 1.2, .8, seed=4)
        if -.6 < u < 1.6:
            v = u + .6
            shock(f, 31, 1, 4 + 52 * v, max(0, 1 - abs(u) / 1.4), 1.7)
        roll = 2 * math.sin(f.t * 1.4) - (6 * math.exp(-max(0, u) * 1.6) * math.sin(max(0, u) * 7) if u > 0 else 0)
        with f.world() as p:
            with p.at(-2, .3, roll):
                p.poly([(-40, 13), (-37, 3), (-33, -5), (30, -5), (36, 5), (40, 15), (28, 12.4), (-28, 12)], p.shade(0, 14, 0, -5, [(0, '#2a2c36'), (1, '#101218')]), edge='#0a0b10', ew=.3)
                p.line([(-39, 10.6), (38, 12.2)], '#f0ece2', .7)
                p.box(-37, -5, 33, -1.6, '#8a2c24')
                p.box(-14, 12, 12, 17.6, '#e9e2d2', edge='#2a2c36', ew=.25)
                for k in range(6):
                    p.disc(-11.4 + k * 4.2, 14.8, .85, '#ffd98a', edge='#2a2c36', ew=.25)
                p.poly([(-4.4, 17.6), (3.4, 17.6), (2.6, 34), (-3.6, 34)], '#c9502e', edge='#2a1410', ew=.3)
                p.box(-3.9, 31, 2.9, 34, '#17181c')
                for x, h in ((-25, 50), (24, 52)):
                    p.line([(x, 12), (x, h)], '#5a3a24', 1.0)
                    p.line([(x - 9, h * .78), (x + 9, h * .78)], '#5a3a24', .6)
                    for q in (-1, 1):
                        p.line([(x + q * 9, 13), (x, h * .95)], '#2a2c36', .14)
                    p.poly([(x - 8.4, h * .77), (x + 8.4, h * .77), (x + 7, h * .71), (x - 7, h * .71)], '#e2d8c4')
                for k, x in enumerate((-33.4, -29.6, -20.4, -16.6, 15.4, 19.4, 28.6, 32.4)):
                    on = u > .02 * k
                    person(p, x, 12.1 + (.4 if x > 26 else 0), 7.4, '#f0ece2', '#22304a', 'cap', ears=on, lean=(9 * math.sin(k * 2.1) if on else 0), face=1 if k % 2 else -1)
        f.puffs(-3, 35, 18, 24, 5, 3, '#4a444c', .5, .3, drift=-22, seed=6)
        f.view(4, 22, 15.4, 900)
        with f.world() as p:
            q = [(x, 1.2 * math.sin(x * .16 + f.t * 2.0) + .7 * math.sin(x * .37 - f.t * 2.6)) for x in np.linspace(-60, 60, 120)]
            p.poly(q + [(60, -90), (-60, -90)], p.shade(0, 0, 0, -50, [(0, '#2a6a78', .90), (1, '#06161f', 1)]))
            p.line(q, '#ffe2c4', .35, .8)
        f.bloom(.4, 195)
        f.hud('DISTANCE', '40 MILES', 'FROM THE VOLCANO')
        if u > 0:
            f.label('BANG', 8, 37, 210 * (1 + .25 * max(0, 1 - u * 5)), RED, cl(u * 8) * (1 - cl((u - 1.6) * 3)))
    elif i in (5, 6):
        globe_view = i == 6
        if not globe_view:
            u = cl(f.since(5) / n)
            f.view(0, 14, 21, 900)
            f.sky([(-30, '#0a4a5a'), (0, '#eaf7ee'), (14, '#a8dfe4'), (44, '#4fa8d0'), (90, '#2a78b4')])
            f.puffs(0, 38, 16, 5, 70, 8, '#ffffff', .5, .03, drift=8, seed=3)
            with f.world() as p:
                p.box(-60, -60, 60, 0, p.shade(0, 0, 0, -30, [(0, '#2fb0b4'), (1, '#0a4a5a')]))
                for k in range(30):
                    p.line([(-28 + (k * 37) % 56, -.6 - k % 11 * .8), (-25 + (k * 37) % 56, -.6 - k % 11 * .8)], '#eafffb', .14, .5)
                for k in range(4):                                             # the sound comes in from the east (right)
                    v = (f.t * .42 + k / 4) % 1
                    q = 6 + 34 * v
                    p.line([(30 - q * math.cos(a), 10 + q * math.sin(a)) for a in np.linspace(-.72, .72, 30)], '#ffffff', .45, .85 * (1 - v) * cl(u * 5))
                p.poly([(-60, -7), (-24, -3.5), (-8, -4.2), (4, -7.4), (12, -13), (14, -60), (-60, -60)], p.shade(0, -4, 0, -30, [(0, '#f0dca4'), (.3, '#c9a464'), (1, '#4a3420')]))
                p.box(-24.5, -3.8, -15.5, 5.2, '#e9dcc0', edge='#5a4a36', ew=.2)            # a small coast station
                p.poly([(-26, 5.2), (-14, 5.2), (-20, 9.6)], '#a8583a', edge='#4a2018', ew=.2)
                p.box(-21.4, -3.8, -18.6, 2.2, '#5a3a28')
                palm(p, -11.4, -4.4, 24, f.t, .16)
                palm(p, -25.6, -4, 30, f.t, .10)
                person(p, -5.4, -4.9, 7.4, '#2c3a5c', '#22304a', 'cap', ears=False, point=.9)
                person(p, -1.0, -5.8, 7.0, '#e2cfa8', '#5a4a3a', 'sun', ears=True)
                person(p, 3.2, -7.0, 7.0, '#b0584a', '#3a2c2a', 'sun', point=.7)
            f.bloom(.3, 215)
            f.hud('3,000 MILES AWAY', 'RODRIGUES', 'INDIAN OCEAN')
            for k, (x, y, s) in enumerate(((9, 25, 120), (15, 18.4, 92), (8.4, 12.6, 74))):
                f.label('BOOM', x, y, s, GOLD, f.k(5, (.45 + .13 * k) * n, .15))
        else:
            u = ss(f.since(6) / (.72 * n))
            space(f)
            g = Globe(f, 540, 860, 690, 84, -13)
            d = 43.5 * u
            for k in range(6):
                if d - 7 * k > 0:
                    g.ring(HOME, d - 7 * k, (1, .85, .45) if k == 0 else (1, 1, 1), 13 if k == 0 else 6, .95 if k == 0 else .55 - .08 * k)
            f.bloom(.35, 200)
            x, y, _ = g.dot(HOME, RED, 20 + 4 * math.sin(f.t * 8))
            f.s.text('KRAKATOA', x, y + 88, 62, WHITE, 1)
            x, y, _ = g.dot(FAR, GOLD, 17)
            f.s.text('RODRIGUES', x, y + 82, 58, GOLD, 1)
            f.hud('THE SOUND TRAVELS', f'{4.0 * u:.1f} HOURS', colour=GOLD)
    elif i == 7:
        f.view(0, 0, 1, 900)
        f.sky([(-1000, '#0a2a3c'), (-150, '#0f4a60'), (-140, '#ffd9a8'), (120, '#c98f9a'), (520, '#3f4a7c'), (1000, '#161c3c')], .2)
        bend = lambda x: -150 - (x / 540) ** 2 * 120                                   # the ocean curves away
        with f.world() as p:
            for k in range(6):
                v = (f.t * .34 + k / 6) % 1
                q = 60 + 900 * v
                p.line([(400 + q * math.cos(a), -170 + q * .86 * math.sin(a)) for a in np.linspace(math.radians(96), math.radians(176), 40)], '#ffffff', 11 * (1 - .5 * v), .8 * (1 - v))
            sea_ = [(x, bend(x) + 5 * math.sin(x * .05 + f.t * 2)) for x in np.linspace(-560, 560, 120)]
            p.poly(sea_ + [(560, -1200), (-560, -1200)], p.shade(0, -150, 0, -700, [(0, '#1f7a8c'), (1, '#062030')]))
            p.line(sea_, '#eafffb', 5, .8)
            coast = [(-560, -120), (-470, -130), (-380, -165), (-300, -215), (-250, -330), (-560, -330)]
            p.poly(coast, '#5f7a52', edge='#22301c', ew=4)
            for k, (x, w, h, tone) in enumerate(((-530, 62, 210, '#8a4a3a'), (-464, 54, 160, '#a05a42'), (-404, 50, 190, '#7a4034'))):
                p.box(x, -140 - k * 10, x + w, -140 + h - 60, tone, edge='#2a1410', ew=4)
                p.poly([(x - 5, h - 200), (x + w / 2, h - 164), (x + w + 5, h - 200)], '#3a2420', edge='#1c1010', ew=4)
                for a in range(2):
                    for b in range(3):
                        p.box(x + 10 + a * 24, -110 + b * 38, x + 23 + a * 24, -90 + b * 38, '#ffd98a')
            p.box(-344, -190, -316, -10, '#f4efe4', edge='#2a2a30', ew=4)                # a lighthouse
            p.box(-344, -120, -316, -84, '#b0392c')
            p.box(-340, -10, -320, 14, '#ffe9a8', edge='#2a2a30', ew=4)
            p.poly([(-346, 14), (-314, 14), (-330, 36)], '#2a2a30')
            person(p, -268, -222, 150, '#2c4a6e', '#22242c', 'cap', ears=False, point=.5)
            cliff = [(560, 60), (470, 74), (392, 66), (376, -20), (360, -90), (346, -330), (560, -330)]
            p.poly(cliff, p.shade(0, 70, 0, -330, [(0, '#6fae5a'), (.12, '#4f8a48'), (.14, '#6a6058'), (1, '#2a2a2e')]), edge='#1c241c', ew=4)
            for k in range(5):
                p.line([(366 + k, -60 - 44 * k), (560, -44 - 46 * k)], '#3a3634', 5, .7)
        f.fire(468, 70, 34, 260, 90, 62, 1, seed=3)
        f.puffs(468, 190, 26, 300, 90, 56, '#2a2028', .7, .35, seed=5)
        f.bloom(.45, 190)
        k = f.k(7, .18 * n, .55 * n)
        f.arrow((330, 250), (mix(330, -236, k), mix(250, -30, k)), GOLD, 15, cl(k * 5))
        f.label('BOSTON', -408, -420, 84, WHITE, 1)
        f.label('IRELAND', 404, -420, 84, WHITE, 1, fit=236)
        f.big(7, '3,000 MILES', 290, 180, GOLD, delay=.2 * n)
    elif i == 8:
        u = f.since(8)
        space(f)
        spin = 105 - 46 * u
        g = Globe(f, 540, 850, 430, spin, -8 + 6 * math.sin(u))
        turn = u / n * 3.05                                                    # once around takes about a day and a half
        for k in range(4):
            d = (turn * 360 - 13 * k) % 360
            if turn * 360 - 13 * k > 0:
                g.ring(HOME, d if d < 180 else 360 - d, (1, .85, .45) if k == 0 else (1, 1, 1), 13 if k == 0 else 7, .95 - .2 * k)
        g.dot(HOME, RED, 16)
        f.bloom(.45, 190)
        c = f.s.c
        for k in range(3):                                                     # laps around the outside
            a = cl(turn - k)
            if a > 0:
                c.set_source_rgba(*GOLD, .95)
                c.set_line_width(13)
                c.set_line_cap(1)
                c.new_path()
                c.arc(540, 850, 468 + 22 * k, -math.pi / 2, -math.pi / 2 + 2 * math.pi * a * .999)
                c.stroke()
        f.hud('AROUND THE WORLD', f'{min(3, int(turn) + 1)}X', 'THE PRESSURE WAVE')
    elif i == 9:
        d = ss((f.since(9) - .22 * n) / (.62 * n))
        f.view(.4, mix(-.2, -.9, d), 104, 880)
        f.shake(9 * math.sin(math.pi * d))
        f.sky([(-6, '#0a1a24'), (0, '#ff9a62'), (2.4, '#a8483a'), (7, '#3a1c30'), (14, '#120c1c')])
        f.puffs(.2, .4, 60, 6.5, 3.4, .9, '#1c1418', .8, .3, seed=5)
        sea(f, '#2a5a68', '#0a1c28', amp=.04, foam='#ffd2a8')
        inside(f, 0, fall=1)
        with f.world() as p:
            room = [(.2 + 3.0 * math.cos(a), -3.9 + 1.25 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 60)]
            p.poly(room, '#120a10', edge='#5a2a1c', ew=.10)
            p.poly([(.2 + 2.8 * math.cos(a), -4.35 + .62 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 50)], '#c2341c', 1 - .35 * d)
            for k in range(5):                                                      # the middle of the island goes down in blocks
                x0, x1 = -2.3 + k * .86, -2.3 + (k + 1) * .86
                fall = -(2.9 + .35 * (k % 2)) * cl(d * 1.25 - .06 * k)
                top = [(x, peaks(x) * 1.9 + fall) for x in np.linspace(x0, x1, 10)]
                with p.at((x0 + x1) / 2, -1.5 + fall, (5 if k % 2 else -4) * d):
                    q = [(x - (x0 + x1) / 2, y + 1.5 - fall) for x, y in top]
                    p.poly(q + [(x1 - (x0 + x1) / 2 - .03, -.9), (x0 - (x0 + x1) / 2 + .03, -.9)], ('#6a5044', '#5c443c')[k % 2], edge='#241816', ew=.05)
                    p.line(q, '#4f6a42', .10, 1 - .6 * d)
            s = [(x, .02 - .5 * math.sin(math.pi * d) * math.exp(-((x - .1) / 1.5) ** 2) + .04 * math.sin(x * 5 + f.t * 5)) for x in np.linspace(-2.75, 2.15, 50)]
            p.poly(s + [(1.9, -.6), (1.4, -2.5), (0, -2.9), (-1.5, -2.5), (-2.0, -.8)], '#2f8f9c', .62 * d)        # and the sea pours in
            p.line(s, '#eafffb', .05, d)
            old = [(x, peaks(x) * 1.9) for x in np.linspace(-3.0, 2.2, 60)]
            p.line(old, '#ffffff', .05, d, dash=[.16, .13])
        f.puffs(.2, .1, 30, 1.3, 3.8, .42, '#e9f4f4', .6 * d, .6, seed=9)
        f.bloom(.45, 185)
        f.big(9, 'GONE', 300, 240, RED, delay=.55 * n)
    elif i == 10:
        late = f.k(10, .52 * n, .5)
        u = f.since(10)
        f.view(0, 48, 7.6, 900)
        f.sky([(-90, '#04121a'), (0, '#a85a48'), (50, '#5a3444'), (150, '#1c1424')])
        f.puffs(-40, 110, 40, 30, 200, 34, '#120c14', .6, .06, drift=20, seed=4)
        with f.world() as p:
            p.poly([(6, -90), (6, 0), (22, 4), (44, 7), (90, 16), (90, -90)], p.shade(0, 10, 0, -60, [(0, '#5a6a42'), (.3, '#3a3a28'), (1, '#0f0e0c')]))
            for x, y, h, le in ((26, 4.6, 34, -.10), (36, 6, 28, .06), (58, 10, 38, -.06), (66, 11.4, 30, .10)):
                palm(p, x, y, h, f.t, le, '#24402c', '#3a2a20')
            p.box(46, 7, 52, 47, '#e9e2d2', edge='#2a2420', ew=.5)                      # a stone lighthouse for scale
            p.box(46, 20, 52, 28, '#a8402f')
            p.box(45, 47, 53, 48.4, '#3a3432')
            p.box(46.6, 48.4, 51.4, 53, '#ffe9a8', edge='#2a2420', ew=.4)
            p.poly([(45.6, 53), (52.4, 53), (49, 57.6)], '#3a3432')
            a = .4 + .3 * math.sin(f.t * 3)
            p.poly([(46.6, 51), (-80, 78), (-80, 44)], '#ffe9a8', .22 * a)
            come = mix(-30, -8, cl(u / n))
            crest = [(-90, 86), (come - 34, 98), (come - 14, 101), (come + 2, 96), (come + 9, 86), (come + 7, 79)]     # the wave, one hundred feet of it
            front = [(come + 1, 82), (come - 5, 70), (come - 6, 48), (come - 1, 24), (come + 10, 6), (come + 20, 0)]
            p.poly(crest + front + [(30, 0), (30, -90), (-90, -90)], p.shade(0, 100, 0, -20, [(0, '#4fa0a8'), (.35, '#1f6a78'), (1, '#062430')]))
            p.line(crest + front + [(30, 0)], '#dff6f4', .8)
            p.poly([(7, -90), (7, 0), (22, 4), (44, 7), (90, 16), (90, -90)], p.shade(0, 10, 0, -60, [(0, '#5a6a42'), (.3, '#3a3a28'), (1, '#0f0e0c')]))
            for k in range(11):
                y = 12 + k * 7.4
                p.line([(-90, y + 6), (come - 40, y + 4), (come - 9 - 3 * math.sin(k), y - 2)], '#9fdadc', .5, .35)
            for a, b, c in np.random.default_rng(5).random((130, 3)):
                q = (b + f.t * (.5 + .4 * c)) % 1
                p.disc(come - 22 + 34 * a + 5 * q, 99 - 14 * a * a - 12 * q * a, .7 + 1.9 * c, '#f4ffff', .85 * (1 - .6 * q))
        f.bloom(.35, 200)
        k = f.k(10, .16 * n, .4)
        f.arrow((24, 6), (24, 99), GOLD, 15, k * (1 - .75 * late))
        f.label('100 FT', 48.5, 80, 118, GOLD, k)
        if late > 0:
            f.hud('LIVES LOST', '36,000', 'MOST OF THEM TO THE WAVES', (1, .62, .5), late)
    elif i == 11:
        u = cl(f.since(11) / n)
        f.view(-20 + 14 * u, 58, 3.5, 900)
        f.sky([(-120, '#1c0610'), (0, '#ff5a2c'), (60, '#e2302a'), (170, '#8a1430'), (330, '#2a0a26')])
        with f.world() as p:
            p.lamp(60, 16, 170, (1, .72, .3), .75)
            p.disc(60, 14, 23, '#ffd27a')
        f.puffs(20, 150, 26, 14, 460, 40, '#5a1024', .5, .03, drift=40, seed=4)
        with f.world() as p:
            r = np.random.default_rng(7)
            for k in range(40):                                                     # low New York of 1883, one tall church
                x, h = -200 + k * 11, 16 + 22 * r.random()
                p.box(x, 0, x + 10.4, h, '#1c0a14')
                if k % 3 == 0:
                    p.box(x + 2, h, x + 4, h + 7, '#1c0a14')
                for a in range(2):
                    for b in range(int(h // 9)):
                        if r.random() < .4:
                            p.box(x + 2 + a * 4.4, 4 + b * 8, x + 4 + a * 4.4, 8 + b * 8, '#ffb052')
            p.poly([(-92, 0), (-92, 60), (-84, 106), (-76, 60), (-76, 0)], '#1c0a14')
            for x in (22, 142):                                                     # the new bridge
                p.poly([(x - 9, -14), (x - 7, 84), (x + 7, 84), (x + 9, -14)], '#2a101c')
                for q in (-3.2, 3.2):
                    p.poly([(x + q - 2, 24), (x + q + 2, 24), (x + q + 2, 52), (x + q, 58), (x + q - 2, 52)], '#d9402c')
            for x0, x1 in ((22, 142), (-98, 22), (142, 262)):
                pts = [(x, (84 - 56 * (1 - ((x - (x0 + x1) / 2) / 60) ** 2)) if x0 == 22 else (84 - 60 * abs(x - (22 if x0 < 22 else 142)) / 120)) for x in np.linspace(x0, x1, 40)]
                p.line(pts, '#2a101c', 1.5)
                for x, y in pts[::2]:
                    p.line([(x, y), (x, 26)], '#2a101c', .4)
            p.box(-100, 22, 280, 26, '#2a101c')
            p.box(-300, -300, 300, 0, p.shade(0, 0, 0, -120, [(0, '#e2502e'), (.45, '#a8283a'), (1, '#1c0612')]))
            for k in range(30):
                p.line([(30 + (k * 29) % 60 - k * .3, -3 - k * 2.4), (62 + (k * 29) % 60 + k * .3, -3 - k * 2.4)], '#ffb052', 1.0, .5)
        f.view(0, 14, 22, 900)
        x = mix(-34, 3, ss(u * 1.15))
        with f.world() as p:                                                           # a fire engine racing toward nothing
            p.box(-60, -60, 60, -4, p.shade(0, -4, 0, -20, [(0, '#2a0c18'), (1, '#0c0408')]))
            p.box(-60, -4.6, 60, -4, '#5a1c2a')
            engine_silhouette(p, x, -4, f.t)
        f.puffs(x - 5.6, 6.4, 16, 7, 1.5, 1.2, '#2a0c18', .7, .8, drift=-9, seed=8)
        f.bloom(.5, 180)
        f.big(11, 'NO FIRE. JUST SKY.', 300, 140, GOLD, delay=.60 * n)
    elif i in (12, 13):
        u = f.since(12)
        x, y, z = f.track([(12, (.4, 1.5, 94)), (13, (-.2, 1.0, 168))], 1.0)
        f.view(x, y, z, 900)
        f.sky([(-6, '#062c38'), (0, '#ffe2b8'), (2.2, '#9fdcdc'), (6, '#4fa4cc'), (13, '#1f5f9a')])
        f.puffs(-1, 4.4, 20, .8, 12, 1.0, '#ffffff', .45, .03, drift=1.2, seed=3)
        f.art(island(), 0, 0, keep=(2.1, None), rough=.18)
        f.art(island(), 0, 0, keep=(None, -3.1), rough=.18)
        k = f.k(12, .30 * n if i == 12 else 0, .55 * n) if i == 12 else 1.
        with f.world() as p:
            p.line([(q, peaks(q) * 1.9) for q in np.linspace(-3.4, 2.5, 80)], '#ffffff', .035, .8, dash=[.14, .12])
            if k > 0:
                h = .62 * k
                p.poly([(-1.15 * k - .2, -.1), (-.38, h), (-.26, h - .06), (-.14, h - .06), (-.02, h), (1.15 * k - .2, -.1)], p.shade(-1.2, 0, 1, 0, [(0, '#6a5a58'), (.45, '#3a3034'), (1, '#1c161a')]), edge='#141014', ew=.02)
                for q in (-.5, -.2, .12):
                    p.line([(-.2 + q * .16, h - .06), (-.2 + q * 1.5, h * .4), (-.2 + q * 2.0, .0)], '#ff7a24', .025, .75)
                p.lamp(-.2, h, .5, (1, .55, .2), .7)
        if k > 0:
            f.puffs(-.2, .60 * k, 20, 2.0 * k, .18, .17, '#5a5258', .7, .3, drift=.8, seed=5)
            f.fire(-.2, .56 * k, 14, .55 * k, .16, .10, .95, seed=3)
        sea(f, '#2aa0a4', '#063444', amp=.018, foam='#f4fffb')
        with f.world() as p:
            schooner(p, 2.3, -1.15, .42, 3 * math.sin(f.t * 1.7), '#3a2418')
        f.bloom(.35, 205)
        if i == 12:
            f.label('KRAKATOA, 1883', -.2, 1.62, 60, WHITE, f.k(12, .1 * n, .3))
            f.hud('STILL GROWING', 'SINCE 1927', '')
        else:
            f.big(13, 'CHILD OF', 270, 150, WHITE)
            f.big(13, 'KRAKATOA', 440, 190, GOLD)


def engine_silhouette(p, x, y, t):
    """Two horses at a gallop and a steam pump, all in shadow."""
    dark = '#12050c'
    with p.at(x, y, .6 * math.sin(t * 13)):
        p.box(-7.4, 3.0, -4.0, 8.0, dark)
        p.poly([(-6.6, 8), (-4.8, 8), (-5.2, 10.6), (-6.2, 10.6)], dark)
        p.box(-7.6, 2.6, 5.4, 3.6, dark)
        p.box(-3.4, 3.4, -.6, 6.0, dark)
        p.box(1.2, 3.4, 4.6, 5.4, dark)
        p.line([(2.6, 5.2), (2.8, 7.4), (4.6, 6.8)], dark, .8)
        p.disc(2.9, 8.4, .62, dark)
        for wx, r in ((-5.4, 2.5), (3.0, 2.0)):
            p.disc(wx, r, r, None, edge=dark, ew=.45)
            for k in range(8):
                a = -t * 9 + k * math.pi / 4
                p.line([(wx, r), (wx + r * math.cos(a), r + r * math.sin(a))], dark, .2)
        p.disc(-5.7, 5.4, .5, '#ff7a2c')
        for k, hx in enumerate((11.4, 13.4)):
            g = t * 11 + k * 1.3
            p.poly([(hx - 3.2, 4.4), (hx - 2, 5.6), (hx + 1.6, 5.6), (hx + 2.8, 5.0), (hx + 2.2, 3.4), (hx - 2.6, 3.4)], dark)
            p.line([(hx + 2.2, 5.0), (hx + 4.0, 7.6)], dark, 1.1)
            p.line([(hx + 3.8, 7.7), (hx + 5.3, 7.0)], dark, .85)
            p.line([(hx - 3.1, 4.9), (hx - 4.9, 5.2 + .5 * math.sin(g))], dark, .5)
            for q, off in ((-2.4, 0), (-1.8, 1.0), (1.6, 2.6), (2.2, 3.6)):
                s = math.sin(g + off)
                p.line([(hx + q, 3.8), (hx + q + .9 * s, 2.0), (hx + q + 1.6 * s, .5 + .6 * abs(s))], dark, .55)
        p.line([(4.8, 3.4), (12.6, 4.6)], dark, .35)


def cover(f):
    f.t = 1.45
    eruption(f, .6, 6.0)
    f.bloom(.65, 175)
    f.s.text('HEARD', 540, 372, 240, WHITE, outline=.07, fit=980)
    f.s.text('3,000 MILES AWAY', 540, 1712, 210, GOLD, outline=.07, fit=1000)


def sound(m):
    n = lambda k: m.q[k][1] - m.q[k][0]
    m.score('deep', 0, m.at(1), 1)
    m.score('night', m.at(1), m.at(3) + .5 * n(3), .5)
    m.score('deep', m.at(4), m.at(6), .8)
    m.score('space', m.at(6), m.at(9), .8)
    m.score('deep', m.at(9), m.at(11), .7)
    m.score('time', m.at(11), m.seconds, .8)
    m.fx(m.explosion(4), 0, 1.3)
    m.fx(m.rumble(m.at(1) + .3, 90), 0, .9)
    m.fx(m.crack(), .02, .7)
    m.fx(m.rumble(m.at(2) - m.at(1), 70), m.at(1), 1.0)
    m.fx(m.rush(1.8, 200, 1500), m.at(1), .25)
    for k in range(6):
        m.fx(m.boom(1.0, 40 + 4 * k), m.at(2) + .16 * n(2) * k, .4 + .09 * k)
    m.fx(m.groan(n(2), 48, 92), m.at(2) + .1, 1.1)
    for k in range(4):
        m.fx(m.tick(1500), m.at(3) + .13 * n(3) * k + .06, .6)
    bang = m.at(3) + .60 * n(3)
    m.fx(m.explosion(5), bang, 1.9)
    m.fx(m.crack(), bang, 1.2)
    m.fx(m.explosion(3.4), bang + .55, 1.0)
    m.fx(m.rush(1.2, 200, 1400), m.at(4), .3)
    m.fx(m.explosion(3), m.at(4) + .34 * n(4), 1.4)
    m.fx(m.ping(98, 3), m.at(4) + .40 * n(4), .45)                      # ears ringing
    m.fx(m.rush(m.at(6) - m.at(5), 400, 2400), m.at(5), .25)
    for k in range(3):
        m.fx(m.boom(1.6, 42), m.at(5) + (.45 + .13 * k) * n(5), .9 - .15 * k, .7)
    m.fx(m.whoosh(n(6) * .8, 160, 2400), m.at(6), .5)
    for k in range(4):
        m.fx(m.tick(1100 + 150 * k), m.at(6) + .18 * n(6) * (k + 1), .5)
    m.fx(m.boom(1.8, 40), m.at(7) + .15, .8, .8)
    m.fx(m.ping(76, 1.4), m.at(7) + .74 * n(7), .5, -.8)
    for k in range(3):
        m.fx(m.whoosh(n(8) / 3, 200, 3800), m.at(8) + n(8) * k / 3, .5, (k - 1) * .6)
        m.fx(m.ping(74 + 4 * k, 1), m.at(8) + n(8) * (k + 1) / 3 - .1, .4)
    m.fx(m.groan(2.2, 90, 38), m.at(9) + .15 * n(9), 1.3)
    m.fx(m.rumble(n(9), 100), m.at(9) + .1, 1.4)
    m.fx(m.boom(2.4, 32), m.at(9) + .6 * n(9), 1.1)
    m.fx(m.rush(m.at(11) - m.at(10), 120, 2200), m.at(10), .9)
    m.fx(m.bell(3.4, 220), m.at(10) + .52 * n(10), .6)
    for k in range(8):
        m.fx(m.bell(.5, 1050), m.at(11) + .1 + .24 * k, .28, .5 - k / 8)
        m.fx(m.knock(170), m.at(11) + .06 + .24 * k, .4, .5 - k / 8)
    m.fx(m.whoosh(1.0, 300, 3000), m.at(12), .35)
    m.fx(m.rumble(1.6, 110), m.at(12) + .3 * n(12), .9)
    m.fx(m.ping(81, 1.8), m.at(13) + .15, .45)
    m.fx(m.whoosh(m.seconds - m.at(14) + .1, 100, 5000), m.at(14), .7)
