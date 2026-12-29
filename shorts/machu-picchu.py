"""Machu Picchu cut open: soil, sand, gravel and stone under the terraces and the square. Units are feet, the square is y = 0."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, cl, eo, mix, ss

ID = 'machu-picchu'
TOPIC = 'Machu Picchu'
TITLE = 'Most of Machu Picchu Is Hidden Underground'
ABOUT = ('Machu Picchu sits on a wet, steep ridge with two faults underneath. This cutaway shows what holds it up: layers of soil, sand, gravel and stone, '
         'about 130 drain holes, and walls without mortar. The 60 percent is an estimate by engineer Kenneth Wright. The section is simplified and shows only a few of about 700 terraces.')
TAGS = ['Machu Picchu', 'Inca', 'Ancient Engineering', 'Peru', 'Lost Cities']
SOURCES = [
    ('60 percent of the construction is underground, a notch between two peaks, two fault lines, stones that dance, no mortar',
     'https://www.nationalgeographic.com/travel/article/machu-picchu-secrets?sf219536845=1'),
    ('About 76 inches of rain a year, 700 terraces, 130 drainage holes, nine feet of layers under the square with waste rock at the bottom',
     'https://dipsy.pbs.org/wgbh/nova/machupicchu/wright.html'),
    ('Terrace layers: stones at the bottom, then gravel, sandy material and topsoil', 'https://ancientengrtech.wisc.edu/machu-picchu/machu-picchu-water-management'),
    ('60 percent estimate, no mortar, more than 500 years of weather and earthquakes', 'https://www.discovermagazine.com/planet-earth/how-the-inca-built-machu-picchu'),
]
LINES = [
    ('Most of *Machu Picchu*|is hidden *underground.*', None, .30),
    ('The city sits high in *Peru,*|in a notch between two *peaks.*', None, .28),
    ('Every year, more than *six feet*|of *rain* come down on it.', None, .28),
    ('And below run *two faults,*|so the ground can *shake.*', None, .28),
    ('So before the Inca built *up...*|they built *down.*', None, .28),
    ('Cut open a terrace.|On top, good *soil.*', None, .24),
    ('Then *sand.* Then *gravel.*|Then big *stones.*', None, .28),
    ('The rain sinks right *through,*|and the hill stays where it is.', None, .28),
    ('They built around *seven hundred*|of these.', None, .28),
    ('Even the main square|hides *nine feet* of layers.', None, .28),
    ('And in the walls:|about *130* little drains.', 'And in the walls: about a hundred and thirty little drains.', .28),
    ('No *mortar,* either. In an earthquake,|the stones *dance...* and settle back.', None, .30),
    ('One engineer figures *60 percent*|of all the work is down here.', 'One engineer figures sixty percent of all the work is down here.', .28),
    ('More than *500 years* later,|the city still *stands.*', 'More than five hundred years later, the city still stands.', .28),
    ('The *secret?*', None, .10),
]
CLEAR = [(-700, '#b9d3d8'), (-60, '#e9e6d2'), (60, '#a9cfe0'), (330, '#4f8fc0'), (900, '#1f4f86')]
GOLDEN = [(-700, '#e0b48a'), (-60, '#ffe0a4'), (70, '#f3b27a'), (250, '#a98aa4'), (700, '#3f4f84')]
WET = [(-700, '#4a5c60'), (-60, '#8a999a'), (120, '#66777f'), (500, '#38464f')]
SOIL, SAND, GRAVEL, STONES = ('#4a3020', '#6a462c'), ('#c9a468', '#dcbb80'), ('#8f8676', '#a89e8c'), ('#6f7274', '#8b8f90')
STEP_W, STEP_H = 11., 9.
LEFT, RIGHT = (-128, 30), (122, 16)                          # where the terraces start going down
N = 13


def ashlar(p, x0, y0, x1, y1, size=2.2, seed=1, tone=(.72, .71, .68), jump=None, gap='#4a4a48'):
    """Fitted stones without mortar. jump(n, x, y) moves one stone for an earthquake."""
    r = np.random.default_rng(seed)
    p.box(x0, y0, x1, y1, gap)
    y, n = y0, 0
    while y < y1 - .05:
        h = min(size * (.8 + .5 * r.random()), y1 - y)
        if y1 - (y + h) < size * .4:
            h = y1 - y
        x = x0
        while x < x1 - .05:
            w = min(size * (1.0 + 1.0 * r.random()), x1 - x)
            if x1 - (x + w) < size * .5:
                w = x1 - x
            k = .86 + .24 * r.random()
            dx, dy, a = jump(n, x, y) if jump else (0, 0, 0)
            g = size * .035
            c = [(-w / 2 + g, -h / 2 + g), (w / 2 - g, -h / 2 + g), (w / 2 - g * (1 + 2 * r.random()), h / 2 - g), (-w / 2 + g * (1 + 2 * r.random()), h / 2 - g)]
            with p.at(x + w / 2 + dx, y + h / 2 + dy, a):
                p.poly(c, p.shade(0, h / 2, 0, -h / 2, [(0, tuple(min(1, v * k * 1.10) for v in tone)), (1, tuple(v * k * .84 for v in tone))]))
            x += w
            n += 1
        y += h


def pebbles(p, x0, y0, x1, y1, size, tones, seed=1, dense=1.):
    r = np.random.default_rng(seed)
    for u, v, w, g in r.random((int(dense * (x1 - x0) * (y1 - y0) / size ** 2 * 1.25), 4)):
        x, y = mix(x0 + size * .4, x1 - size * .4, u), mix(y0 + size * .35, y1 - size * .35, v)
        k = .84 + .32 * g
        c = tuple(min(1, a * k) for a in hexa(tones[1] if w > .4 else tones[0]))
        p.disc(x, y, size * (.36 + .24 * w), c, edge=tuple(a * .55 for a in c), ew=size * .06, squash=.74)


def hexa(c):
    return tuple(int(c[k:k + 2], 16) / 255 for k in (1, 3, 5))


def layers(p, x0, x1, top, depth=9., seed=1, scale=1.):
    """Topsoil, sand, gravel, stones: the whole trick."""
    a, b, c = top - depth * .33, top - depth * .52, top - depth * .73
    p.box(x0, a, x1, top, p.shade(0, top, 0, a, [(0, SOIL[1]), (1, SOIL[0])]))
    pebbles(p, x0, a, x1, top, .30 * scale, ('#2f1e12', '#7a5638'), seed, .25)
    p.box(x0, b, x1, a, p.shade(0, a, 0, b, [(0, SAND[1]), (1, SAND[0])]))
    pebbles(p, x0, b, x1, a, .22 * scale, ('#a8854e', '#efd6a0'), seed + 1, .4)
    p.box(x0, c, x1, b, '#5f584c')
    pebbles(p, x0, c, x1, b, .55 * scale, GRAVEL, seed + 2, 1.)
    p.box(x0, top - depth, x1, c, '#43484a')
    pebbles(p, x0, top - depth, x1, c, 1.35 * scale, STONES, seed + 3, 1.1)


def grass(p, x0, x1, y, h=.5):
    p.box(x0, y - .28, x1, y + .12, '#6f9a3c')
    for x in np.arange(x0, x1, .55):
        p.line([(x, y), (x + .12 * math.sin(x * 7), y + h * (.6 + .4 * math.sin(x * 3.1)))], '#86b14a', .13)


def house(p, x, y, w=20, h=11, seed=1, roof=False, deep=9.):
    """Two gables and a trapezoid door, with its foundation under the ground."""
    ashlar(p, x - .8, y - deep, x + 2.8, y, 1.7, seed + 7, (.60, .58, .54))
    ashlar(p, x + w - 2.8, y - deep, x + w + .8, y, 1.7, seed + 8, (.60, .58, .54))
    ashlar(p, x, y, x + w, y + h, 1.9, seed)

    with p.clip([(x, y + h - .1), (x + w, y + h - .1), (x + w / 2, y + h + w * .42)]):
        ashlar(p, x, y + h - .1, x + w, y + h + w * .42, 1.9, seed + 3)
    if roof:
        p.poly([(x - 1.6, y + h - .6), (x + w + 1.6, y + h - .6), (x + w / 2, y + h + w * .52)], '#a8813f', edge='#5a4018', ew=.3)
    m = x + w * .5
    p.poly([(m - 1.9, y), (m + 1.9, y), (m + 1.45, y + 6.4), (m - 1.45, y + 6.4)], '#1f1a18')
    p.box(m - 2.3, y + 6.4, m + 2.3, y + 7.4, '#d8d4c8')
    for q in (x + w * .2, x + w * .8):
        p.poly([(q - .9, y + 3.4), (q + .9, y + 3.4), (q + .7, y + 6.0), (q - .7, y + 6.0)], '#2a2422')


def steps():
    """All terraces as (outer x, inner x, top y, wall side)."""
    out = []
    for n in range(N):
        out.append((LEFT[0] - (n + 1) * STEP_W, LEFT[0] - n * STEP_W, LEFT[1] - n * STEP_H, -1))
        out.append((RIGHT[0] + (n + 1) * STEP_W, RIGHT[0] + n * STEP_W, RIGHT[1] - n * STEP_H, 1))
    return out


FLATS = [(-128, -98, 30), (-98, -70, 18), (-70, -44, 8), (-44, 40, 0), (40, 66, 8), (66, 122, 16)]


@functools.lru_cache(None)
def section(open_=True):
    """The ridge from side to side. open_ shows the inside, otherwise it is only grass and walls."""
    def paint(p):
        bottom = -330
        rockline = [(LEFT[0] - N * STEP_W, LEFT[1] - N * STEP_H), (-300, -112), (-330, bottom), (330, bottom), (300, -118), (RIGHT[0] + N * STEP_W, RIGHT[1] - N * STEP_H)]
        hill = [(a, y) for a, b, y, s in steps() if s < 0][::-1]
        body = [(-330, bottom), (-316, -130), (LEFT[0] - N * STEP_W, LEFT[1] - N * STEP_H + 1), (LEFT[0], LEFT[1] - 3), (-98, 27), (-98, 15), (-70, 15), (-70, 5), (-44, 5), (-44, -2),
                (40, -2), (40, 5), (66, 5), (66, 13), (RIGHT[0], RIGHT[1] - 3),
                (RIGHT[0] + N * STEP_W, RIGHT[1] - N * STEP_H + 1), (316, -140), (330, bottom)]
        p.poly(body, p.shade(0, 20, 0, bottom, [(0, '#8a8a88'), (.4, '#6a6c70'), (1, '#33363c')]) if open_ else p.shade(0, 20, 0, bottom, [(0, '#5f7a3c'), (.5, '#3f5a34'), (1, '#20342a')]))
        r = np.random.default_rng(3)
        with p.clip(body):
            if open_:                                         # split granite
                for u, v, w, g in r.random((260, 4)):
                    x, y = mix(-320, 320, u), mix(bottom, 0, v)
                    s = 5 + 14 * w
                    p.poly([(x - s, y), (x - s * .2, y + s * .6), (x + s * .8, y + s * .4), (x + s, y - s * .2), (x + s * .1, y - s * .6)], '#a9aaac' if g > .6 else '#45474d', .22)
                for u, v, w in r.random((120, 3)):
                    x, y = mix(-320, 320, u), mix(bottom, 0, v)
                    p.line([(x, y), (x + 9 * (w - .5), y - 8), (x + 16 * (w - .4), y - 15 - 8 * w)], '#33353a', .4, .7)
            else:
                for u, v, w, g in r.random((900, 4)):
                    x, y = mix(-320, 320, u), mix(bottom, 10, v)
                    p.disc(x, y, 2 + 4 * w, '#6f9a48' if g > .5 else '#24402c', .55, squash=.7)
        for n, (a, b, y, s) in enumerate(steps()):
            x0, x1 = min(a, b), max(a, b)
            if open_:
                layers(p, x0 + (1.8 if s < 0 else -.5), x1 - (1.8 if s > 0 else -.5), y, STEP_H + 1.2, 10 + n)
            else:
                p.box(x0, y - STEP_H, x1, y, '#5f7a3c')
            wx = (x0, x0 + 2.2) if s < 0 else (x1 - 2.2, x1)
            if open_:
                ashlar(p, wx[0], y - STEP_H - 1.4, wx[1], y + .3, 1.5, 60 + n)
            else:
                ashlar(p, x0, y - STEP_H, x1, y + .3, 1.6, 60 + n)
            grass(p, x0, x1, y + .1)
        for n, (a, b, y) in enumerate(FLATS):
            if open_:
                layers(p, a, b, y, 9, 200 + n)
            else:
                p.box(a, y - 12, b, y, '#5f7a3c')
            grass(p, a, b, y + .1)
        for (a, b, y), (c, d, z) in zip(FLATS, FLATS[1:]):       # retaining walls between the levels
            lo, hi = min(y, z), max(y, z)
            x = b if y > z else c
            ashlar(p, x - 1.4, lo - (7 if open_ else 0), x + 1.4, hi + .3, 1.6, int(x) + 300)
        deep = 9 if open_ else 0
        for k, (x, y, w, h) in enumerate(((-124, 30, 22, 12), (-94, 18, 20, 11), (-67, 8, 19, 10), (44, 8, 18, 10), (70, 16, 21, 12), (96, 16, 22, 13))):
            house(p, x, y, w, h, 20 + 9 * k, False, deep)
    return Art(-330, -330, 330, 60, 7, paint, grain=.05)


def peaks(f, tone1='#6f8f94', tone2='#4a6a58', mist=1., tip=None):
    """Huayna Picchu, the steep one, right behind the city, and lower mountains farther away. tip puts its top at a screen point."""
    if tip:
        z = 3.4 / f.z
        with f.world() as p:
            with p.at(f.cx + (tip[0] - 540) / f.z - 88 * z, f.cy + (f.mid - tip[1]) / f.z - 232 * z, 0, z):
                _peaks(p, tone1, tone2)
        return
    with f.world() as p:
        _peaks(p, tone1, tone2)
    if mist:
        f.puffs(60, 40, 26, 26, 560, 46, '#f2f6f4', .32 * mist, .04, drift=40, seed=5)


def _peaks(p, tone1, tone2):
    for k in range(6):
        x = -620 + k * 230
        p.poly([(x - 260, -400), (x - 60, 90 + 40 * (k % 3)), (x + 10, 120 + 40 * (k % 3)), (x + 260, -400)], tone1, .55)
    q = [(-40, -300), (6, -40), (30, 60), (52, 142), (70, 206), (84, 232), (98, 226), (108, 196), (122, 150), (146, 80), (190, -30), (250, -300)]
    p.poly(q, p.shade(20, 220, 190, -100, [(0, '#7f9a6a'), (.45, tone2), (1, '#2c463c')]))
    with p.clip(q):
        r = np.random.default_rng(6)
        for u, v, w in r.random((90, 3)):
            x, y = mix(-20, 220, u), mix(-120, 230, v)
            p.line([(x, y), (x + 5 * (w - .3), y - 16 - 18 * w)], '#24382c' if w > .4 else '#a9b88a', 1.6, .35)


def valley(f):
    with f.world() as p:
        p.box(-1500, -1400, 1500, -330, p.shade(0, -330, 0, -760, [(0, '#33523c'), (1, '#1a2c24')]))
        q = [(x, -470 + 26 * math.sin(x * .011)) for x in np.linspace(-900, 900, 60)]
        p.line(q, '#9fd0d8', 15)
        p.line([(x, y + 2) for x, y in q], '#e6f6f6', 4, .8)


def llama(p, x, y, face=1, tone='#e9dcc4', t=0.):
    with p.at(x, y, 0, 1, sx=face):
        for a in (-1.5, -1.0, 1.0, 1.5):
            p.line([(a, 2.0), (a + .12 * math.sin(t * 3 + a), .1)], '#b8a888', .34)
        p.disc(0, 2.6, 2.1, tone, squash=.46)
        p.line([(1.6, 2.8), (2.2, 5.0)], tone, .75)
        p.disc(2.5, 5.3, .5, tone)
        p.line([(2.5, 5.2), (3.2, 5.1)], tone, .42)
        p.line([(2.25, 5.6), (2.15, 6.2)], tone, .18)
        p.line([(-2.0, 3.0), (-2.5, 2.5)], tone, .4)


def inca(p, x, y, n=0, face=1, arms=.1, step=0., h=5.5):
    tone = ('#b0402e', '#d08a2c', '#3a6a7a', '#8a3a5a')[n % 4]
    p.person(x, y, h, '#a8764c', arms=arms, face=face, step=step)
    p.poly([(x - 1.0, y + h * .30), (x + 1.0, y + h * .30), (x + .62, y + h * .84), (x - .62, y + h * .84)], tone)
    p.line([(x - .85, y + h * .42), (x + .85, y + h * .42)], '#f4e2b0', .22)
    p.disc(x, y + h * .93, .42, '#a8764c')
    p.line([(x - .42, y + h * .97), (x + .42, y + h * .97)], '#1c1410', .30)


def shower(f, n=160, a=.4):
    r = np.random.default_rng(8)
    c = f.s.c
    c.set_line_cap(1)
    for u, v, w in r.random((n, 3)):
        k = (v + f.t * (1.4 + .5 * w)) % 1
        x, y = 1200 * u - 90 * k, 1960 * k - 20
        c.move_to(x, y)
        c.line_to(x - 5, y + 60 + 26 * w)
    c.set_source_rgba(.82, .93, 1, a)
    c.set_line_width(3)
    c.stroke()


def below(f, a, tone=GOLD):
    """Everything that people put under the ground, lit up."""
    if a <= 0:
        return
    with f.world() as p:
        for x0, x1, y, s in steps():
            p.box(min(x0, x1), y - STEP_H - 1, max(x0, x1), y - .3, tone, .34 * a)
        for x0, x1, y in FLATS:
            p.box(x0, y - 9, x1, y - .3, tone, .34 * a)
        q = [(LEFT[0] - N * STEP_W, LEFT[1] - N * STEP_H - 1), (LEFT[0], LEFT[1] - 10), (-98, 21), (-98, 9), (-70, 9), (-70, -1), (-44, -1), (-44, -9), (40, -9), (40, -1), (66, -1), (66, 7),
             (RIGHT[0], RIGHT[1] - 10), (RIGHT[0] + N * STEP_W, RIGHT[1] - N * STEP_H - 1)]
        p.line(q, tone, 1.2, .9 * a)


def trickle(f, x0, x1, top, depth, n=40, seed=3, a=.95, size=.16):
    """Rain on its way down through the layers."""
    r = np.random.default_rng(seed)
    with f.world() as p:
        for b, d, e in r.random((n, 3)):
            u = (b + f.t * (.35 + .25 * d)) % 1
            x = mix(x0, x1, e) + .35 * math.sin(u * 14 + b * 9)
            y = top - depth * u
            p.poly([(x - size * .7, y), (x + size * .7, y), (x, y + size * 2.6)], '#8fe0ff', a * min(1, 6 * u, 6 * (1 - u)))
            p.disc(x, y, size * .75, '#c9f2ff', a * min(1, 6 * u, 6 * (1 - u)))


def sunset(f, y=700):
    with f.world() as pen:
        top, low = f.cy + f.mid / f.z, f.cy - (1920 - f.mid) / f.z
        pen.box(f.cx - 600 / f.z, low, f.cx + 600 / f.z, top, pen.shade(0, top, 0, f.cy + (f.mid - 1150) / f.z, [(0, '#5a5a94'), (.35, '#a98aa4'), (.68, '#f3a87a'), (1, '#ffdf9e')]))
    f.s.glow(230, y, 620, (1, .85, .5), .75)


def hero(f, t, glow=1., z=19.5, mid=930, x=-135.):
    """The edge of the city, cut open: a house, and the terraces going down with their layers."""
    f.view(x, 14.5, z + .18 * t, mid)
    sunset(f, mid - 230)
    peaks(f, '#8a8aa0', '#4a6a58', tip=(300, mid - 385))
    f.art(section(True), 0, 0)
    f.art(sharp(), 0, 0)
    if glow:
        k = glow * (.75 + .25 * math.sin(t * 6))
        with f.world() as p:
            q = []
            for n in (3, 2, 1, 0):
                a, b, y, s = [v for v in steps() if v[3] < 0][n]
                q += [(a, y + .3), (b, y + .3)]
            q += [(-98, 30.3), (-98, 20), (-128, 20)]
            for n in range(4):
                a, b, y, s = [v for v in steps() if v[3] < 0][n]
                q += [(b, y - STEP_H - 1.3), (a, y - STEP_H - 1.3)]
            p.poly(q, GOLD, .20 * k)
            p.line(q + q[:1], GOLD, .36, k)
    with f.world() as p:
        inca(p, -133.6 + .5 * math.sin(t * .8), 30.2, 0, -1, .3 + .2 * math.sin(t * 3))
        llama(p, -144.6, 21.2, -1, t=t)
        inca(p, -156.8, 12.2, 1, 1, .5 + .3 * math.sin(t * 4))


@functools.lru_cache(None)
def sharp():
    """The same corner of the city, sharp enough for the first frame."""
    def paint(p):
        for n, (a, b, y, s) in enumerate([v for v in steps() if v[3] < 0][:4]):
            layers(p, a + 1.8, b + .5, y, STEP_H + 1.2, 40 + 9 * n)
        layers(p, -128, -98, 30, 10.2, 95)
        for n, (a, b, y, s) in enumerate([v for v in steps() if v[3] < 0][:4]):
            ashlar(p, a, y - STEP_H - 1.4, a + 2.3, y + .3, 1.5, 90 + n)
            grass(p, a, b, y + .1)
        grass(p, -128, -98, 30.1)
        house(p, -124, 30, 22, 12, 20)
    return Art(-174, -8, -98, 53, 30, paint, grain=.04)


def draw(f):
    i = f.i
    if i in (0, 14):
        now = f.t
        if i == 14:
            f.t = now - f.total
        hero(f, f.t)
        f.bloom(.35, 205)
        f.t = now
        if i == 0:
            f.big(0, '60% IS', 330, 210, WHITE, delay=-.3)
            if not f.clean:
                f.s.text('UNDERGROUND', 655, 1235, 142, GOLD, 1 - f.k(1, -.2, .12), outline=.08, fit=760)
    elif i == 1:
        u = f.since(1)
        f.view(*f.track([(1, (0, 60, 1.35)), ((1, .2), (0, 45, 1.85))], 2.6))
        f.sky(CLEAR)
        with f.world() as p:
            for k in range(8):
                x = -900 + k * 240
                p.poly([(x - 330, -700), (x - 40, 180 + 60 * (k % 3)), (x + 40, 200 + 60 * (k % 3)), (x + 330, -700)], '#8fb0b8', .7)
        valley(f)
        with f.world() as p:
            p.poly([(-330, -326), (330, -326), (640, -1000), (-640, -1000)], p.shade(0, -326, 0, -760, [(0, '#22362b'), (1, '#16241d')]))
            for q, s in (([(-640, -640), (-470, -120), (-410, 60), (-360, 200), (-318, 262), (-290, 250), (-250, 150), (-200, 20), (-60, -640)], 4), ([(80, -640), (200, -40), (250, 120), (292, 260), (322, 318), (346, 306), (372, 210), (430, 60), (520, -140), (680, -640)], 9)):
                q = [(x + (95 if x < 0 or s == 4 else -95), y) for x, y in q]
                p.poly(q, p.shade(q[0][0], 260, q[-1][0], -300, [(0, '#86a468'), (.45, '#4f7050'), (1, '#27403a')]))
                with p.clip(q):
                    r = np.random.default_rng(s)
                    for a, b, w in r.random((130, 3)):
                        x, y = mix(q[0][0], q[-1][0], a), mix(-600, 300, b)
                        p.line([(x, y), (x + 14 * (w - .4), y - 30 - 40 * w)], '#22382e' if w > .4 else '#a9b88a', 3, .4)
        f.art(section(False), 0, 0)
        f.puffs(0, -250, 34, 30, 1100, 90, '#ffffff', .34, .04, drift=50, seed=3)
        f.bloom(.3, 215)
        k = f.k(1, 1.5, .4)
        f.arrow((-222, 372), (-222, 280), GOLD, 20, k)
        f.arrow((226, 420), (226, 330), GOLD, 20, k)
        f.big(1, 'MACHU PICCHU', 240, 140, WHITE, delay=-.1)
    elif i == 2:
        u = f.since(2)
        f.view(.4, 3.0, 118)
        f.sky([(-6, '#5c6c62'), (0, '#8a999a'), (6, '#5f707a'), (14, '#38464f')])
        f.puffs(0, 9, 26, 1, 14, 3.0, '#4a5a64', .6, .05, seed=4)
        lvl = 6.33 * eo(cl(u / 2.0))
        with f.world() as p:
            p.poly([(-7, 0), (-5, 3.2), (-3.6, 4.4), (-2.6, 6.8), (-1.8, 7.4), (-1.0, 6.6), (0, 4.0), (1.4, 2.0), (2.5, 0)], '#4a6052')
            p.box(-9, -9, 9, 0, p.shade(0, 0, 0, -6, [(0, '#5f7a3c'), (.12, '#4a3020'), (1, '#1f1712')]))
            grass(p, -6, 6, 0, .25)
            inca(p, -1.6, 0, 0, 1, .55 + .1 * math.sin(f.t * 3), 0, 5.5)
            p.box(.7, 0, 3.1, 7.4, '#dff3f8', .22, edge='#f2fbff', ew=.09)
            p.box(.76, .05, 3.04, lvl, p.shade(0, 7, 0, 0, [(0, '#5fc4ec', .85), (1, '#1f6f9c', .92)]))
            q = [(x, lvl + .05 * math.sin(x * 9 + f.t * 9)) for x in np.linspace(.76, 3.04, 20)]
            p.line(q, '#ffffff', .06)
            for y in range(1, 8):
                p.line([(.7, y), (1.15 if y % 3 else 1.5, y)], WHITE, .05)
        for y in (2, 4, 6):
            f.label(str(y), 1.75, y - .1, 60, WHITE)
        shower(f, 210, .5)
        f.bloom(.3, 215)
        f.big(2, '76 INCHES', 300, 190, SKY, 'OF RAIN IN ONE YEAR', .9)
    elif i == 3:
        u = f.since(3)
        q = f.k(3, .9, .2)
        f.view(0, -26, 5.0)
        f.shake(9 * q * abs(math.sin(f.t * 3)))
        f.sky(WET)
        peaks(f, '#5f7078', '#3a5248', .6)
        f.art(section(True), 0, 0)
        with f.world() as p:
            for s, x in ((1, -78), (-1, 62)):
                k = f.k(3, .15 if s > 0 else .5, .6)
                pts = [(x, -14), (x + s * 9, -52), (x - s * 4, -84), (x + s * 16, -130), (x + s * 8, -176), (x + s * 26, -240)]
                m = max(2, int(len(pts) * k + .5))
                p.line(pts[:m], '#1a0806', 9)
                p.line(pts[:m], '#ff4a34', 4.5 + 1.5 * math.sin(f.t * 14))
        f.puffs(0, 2, 26, 12, 260, 7, '#d9c8a4', .4 * q, .6, seed=6)
        f.bloom(.4, 190)
        f.label('FAULT', -64, -80, 100, (1, .62, .5), f.k(3, .4, .2), 'l')
        f.label('FAULT', 42, -80, 100, (1, .62, .5), f.k(3, .75, .2), 'r')
        f.big(3, 'TWO FAULTS', 300, 180, RED, delay=1.0)
    elif i == 4:
        u = f.since(4)
        f.view(-1, 2.5, 25)
        sunset(f)
        peaks(f, '#8a8aa0', '#4a6a58', tip=(860, 430))
        dig, up = f.k(4, .75, 1.1), f.k(4, .1, .6) * (1 - f.k(4, .72, .25))
        with f.world() as p:                                   # the bare ridge first
            p.poly([(-330, -330), (-330, -120), (-128, 30), (-98, 24), (-70, 12), (-44, 2), (40, 2), (66, 10), (122, 18), (330, -130), (330, -330)],
                   p.shade(0, 20, 0, -180, [(0, '#8a8a88'), (.4, '#6a6c70'), (1, '#33363c')]))
        with f.world() as p:
            d = 9 * dig
            with p.clip([(-44, 2.5), (40, 2.5), (40, -d - .01), (-44, -d - .01)]):
                p.box(-44, -9, 40, 2.5, '#2f2a26')
            for n, x in enumerate((-16, -7, 5, 14)):
                y = -d + 2.2 * (1 - dig)
                b = .5 * math.sin(f.t * 9 + n)
                fc = 1 if n % 2 else -1
                inca(p, x, y, n, fc, .5 + .7 * abs(b))
                p.line([(x + fc * 1.3, y + 3.6 + b), (x + fc * 2.9, y + 1.0 + 1.6 * b)], '#7a5230', .24)
        fill = f.k(4, 1.55, .6)
        if fill > 0:
            f.art(square(), 6, 0, keep=(None, mix(-32, 24, fill)))
        with f.world() as p:
            for x, w in ((-11, 20),):                          # the outline of a house, still a dream
                y0, h = 2.4, 12
                q = [(x, y0), (x, y0 + h), (x + w / 2, y0 + h + w * .42), (x + w, y0 + h), (x + w, y0)]
                p.line(q, '#ffffff', .45, .9 * up, dash=[1.4, 1.2])
        f.bloom(.35, 205)
        f.arrow((-1, 6), (-1, 18), WHITE, 22, up)
        f.arrow((-1, 16), (-1, 2.4), GOLD, 30, f.k(4, .9, .4))
        f.big(4, 'FIRST: DOWN', 290, 165, GOLD, delay=1.0)
    elif i in (5, 6, 7):
        cx, cy, z = f.track([(5, (-177.4, -11, 40)), ((5, .3), (-177.6, -14.3, 78)), (7, (-180, -17, 52))], 1.0)
        f.view(cx, cy, z)
        wet = i == 7
        f.sky([(-60, '#b9d3d8'), (-10, '#dfe6d8'), (6, '#7fb4d4')] if not wet else [(-60, '#5c6c70'), (-10, '#8a999a'), (6, '#5f707a')])
        with f.world() as p:
            p.poly([(-230, -80), (-206, -30), (-198, -8), (-192, -2), (-186, -12), (-176, -60)], '#7f9a86' if not wet else '#5c7068', .8)
        # two terraces in close-up: outer walls to the left
        f.art(close_terrace(), 0, 0)
        tops = [(-183, -172, -6), (-194, -183, -15), (-172, -161, 3)]
        with f.world() as p:
            for x0, x1, y in tops[:1]:
                parts = [(5, 1.0, y - 3.4, y), (6, .1, y - 5.3, y - 3.4), (6, .85, y - 7.4, y - 5.3), (6, 1.6, y - 10.2, y - 7.4)]
                for n, (ln, dl, a, b) in enumerate(parts):
                    hide = 1 - f.k(ln, dl, .3)
                    if hide > 0:
                        p.box(x0 + 2.25, a, x1, b, '#3a342e', hide)
                    if i == ln and 0 < f.k(ln, dl, .3):
                        p.box(x0 + 2.3, a + .05, x1 - .05, b - .05, None, cl(1.4 - f.since(ln, dl)), edge=GOLD, ew=.14)
            inca(p, -174.6, -5.9, 1, -1, .3 + .2 * math.sin(f.t * 3))
            for k in range(6):                                  # maize on the terrace
                x = -182.4 + k * 1.25
                if x < -176:
                    p.line([(x, -5.9), (x + .1 * math.sin(f.t * 2 + k), -2.6)], '#5f8a34', .16)
                    for s in (-1, 1):
                        p.line([(x, -4.4 + .3 * s), (x + s * .7, -3.7 + .3 * s)], '#7aa844', .16)
        names = [(5, 1.05, -7.6, 'SOIL', '#f0c89a'), (6, .15, -10.4, 'SAND', '#ffe2a0'), (6, .9, -12.5, 'GRAVEL', '#e6ded0'), (6, 1.65, -14.9, 'STONES', '#ffffff')]
        for ln, dl, y, text, tone in names:
            f.label(text, -176.3, y, 100 if i < 7 else 62, tone, f.k(ln, dl, .2) if i < 7 else .9)
        if wet:
            trickle(f, -180.6, -172.2, -6, 10, 46)
            trickle(f, -191.6, -183.4, -15, 10, 40, 5)
            trickle(f, -169.4, -161.4, 3, 10, 40, 7)
            shower(f, 190, .5)
        f.bloom(.3, 212)
        if i == 7:
            f.big(7, 'STRAIGHT THROUGH', 300, 150, SKY, delay=.6)
    elif i == 8:
        u = f.since(8)
        f.view(*f.track([(8, (-158, -8, 17)), ((8, .1), (-172, -26, 6.6))], 1.5))
        f.sky(CLEAR)
        peaks(f, tip=(330, 420))
        f.art(section(True), 0, 0)
        with f.world() as p:
            for n, (a, b, y, s) in enumerate(q for q in steps() if q[3] < 0):
                k = f.k(8, .15 + .09 * n, .2)
                if k > 0:
                    p.box(a, y - STEP_H, b, y, None, k * (.55 + .45 * math.sin(f.t * 6 - n * .6)), edge=GOLD, ew=.9)
            for n in range(9):
                a, b, y, s = [q for q in steps() if q[3] < 0][n]
                p.person(mix(a, b, .55), y, 5.6, '#a8402e' if n % 2 else '#2f5a7a', arms=.3)
        f.bloom(.35, 205)
        f.hud('TERRACES', f'{int(700 * eo(cl(u / 1.3)))}', 'ROUGHLY')
    elif i == 9:
        f.view(*f.track([(9, (0, 0, 16)), ((9, .5), (-6, -1.6, 43))], 1.2))
        f.sky(CLEAR)
        peaks(f, mist=.6)
        f.art(section(True), 0, 0)
        f.art(square(), 0, 0)
        with f.world() as p:
            llama(p, -12.5 + .4 * f.since(9), 0, 1, t=f.t * 2)
            llama(p, -1.5, 0, -1, '#a87a50', f.t)
            inca(p, 4.2, 0, 2, -1, .4 + .15 * math.sin(f.t * 3))
            p.person(-17, 0, 5.4, '#2a2430')
        f.bloom(.3, 212)
        k = f.k(9, 1.3, .35)
        f.arrow((-14.6, -.6), (-14.6, -8.8), GOLD, 17, k)
        f.arrow((-14.6, -8.8), (-14.6, -.6), GOLD, 17, k)
        f.label('STONE CHIPS', -4.5, -7.9, 92, WHITE, f.k(9, 1.7, .25))
        f.big(9, '9 FEET', 330, 210, GOLD, 'UNDER THE GRASS', 1.3)
    elif i == 10:
        u = f.since(10)
        f.view(0, 0, 60)
        f.sky(WET)
        f.art(wall(), 0, 0)
        spots = [(-5.6, 6.6), (3.6, 7.6), (-1.6, 2.2), (6.2, .6), (-6.6, -2.4), (2.2, -4.6)]
        with f.world() as p:
            for n, (x, y) in enumerate(spots):
                p.box(x - .62, y - .5, x + .62, y + .55, '#c9c5ba', edge='#5a5a56', ew=.1)
                p.box(x - .42, y - .36, x + .42, y + .4, '#14100e')
                k = f.k(10, .25 + .22 * n, .35)
                if k > 0:                                      # each one spits its water out
                    for s in np.linspace(-.28, .28, 5):
                        q = [(x + s + .10 * math.sin(f.t * 15 + v * 8 + s * 9) * v, y - .2 - 13 * v * v * k) for v in np.linspace(0, 1, 9)]
                        p.line(q, '#bfeeff', .20, .75)
                    p.line([(x, y - .2), (x + .04 * math.sin(f.t * 20), y - .2 - 12 * k)], '#ffffff', .12, .8)
            grass(p, -10, 10, -11.6, .5)
            p.box(-10, -30, 10, -11.6, p.shade(0, -11.6, 0, -20, [(0, '#4f6a34'), (.1, '#4a3020'), (1, '#1f1712')]))
        shower(f, 170, .42)
        f.bloom(.3, 212)
        f.hud('DRAIN HOLES', f'{int(130 * eo(cl(u / 1.8)))}', 'FOUND SO FAR, ABOUT')
    elif i == 11:
        u = f.since(11)
        t0 = 1.0
        calm = f.q[11][1] - f.q[11][0] - .75
        power = ss((u - t0) / .25) * (1 - ss((u - calm) / .45))
        f.view(0, 1.2, 54)
        f.shake(11 * power)
        sunset(f)
        peaks(f, '#8a8aa0', '#4a6a58', tip=(560, 500))

        def jump(n, x, y):
            up = max(0, y + 7) / 14
            return (.30 * power * up * math.sin(f.t * 31 + n * 2.1), .46 * power * up * abs(math.sin(f.t * 23 + n * 1.3)), 5.0 * power * up * math.sin(f.t * 27 + n * 1.7))
        with f.world() as p:
            p.box(-30, -30, 30, -7, p.shade(0, -7, 0, -18, [(0, '#6f9a3c'), (.05, '#4a3020'), (1, '#1f1712')]))
            ashlar(p, -8.4, -7, -2.6, 9, 2.3, 5, jump=jump, gap='#2a2a2a' if power < .1 else '#5a4a3a')
            ashlar(p, 2.6, -7, 8.4, 9, 2.3, 9, jump=jump, gap='#2a2a2a' if power < .1 else '#5a4a3a')
            j = jump(3, 0, 9)
            with p.at(j[0], 9 + j[1], j[2] * .3):
                p.box(-5.6, 0, 5.6, 2.2, '#d2cec2', edge='#6a6a66', ew=.1)
            ashlar(p, -8.4, 11.4, 8.4, 14.2, 2.1, 14, jump=jump)
            grass(p, -10, 10, -7, .4)
        f.puffs(0, -6, 24, 7, 20, 1.8, '#e0cda4', .5 * power, .7, seed=7)
        f.bloom(.3, 210)
        f.big(11, 'NO MORTAR', 300, 180, WHITE, delay=.1) if u < t0 else f.big(11, 'THEY DANCE', 300, 190, GOLD, delay=t0)
    elif i == 12:
        u = f.since(12)
        f.view(*f.track([(12, (-128, 6, 15)), ((12, .2), (-140, -36, 7.2))], 1.4))
        f.sky(CLEAR)
        peaks(f, tip=(760, 330))
        f.art(section(True), 0, 0)
        below(f, f.k(12, .3, .5) * (.8 + .2 * math.sin(f.t * 7)))
        f.bloom(.4, 200)
        k = f.k(12, .8, .4)
        num = int(60 * eo(cl((u - .8) / 1.1)))
        f.s.text(f'{num}%', 700, 1010, 330, GOLD, k, outline=.07)
        f.s.text('BELOW THE GROUND', 700, 1115, 84, WHITE, k, fit=620)
    else:
        u = f.since(13)
        f.view(16, 40 - 3 * u, 5.0 + .18 * u)
        f.sky([(-700, '#8a5a5a'), (-60, '#ffc58a'), (70, '#e88a6a'), (250, '#7a5a8a'), (700, '#232c58')], .35)
        f.s.glow(200, 640, 700, (1, .75, .4), .8)
        peaks(f, '#8a7a94', '#4a5a5c', tip=(560, 450))
        f.art(section(False), 0, 0, tone=(1.0, .86, .78))
        with f.world() as p:
            for n in range(22):
                x = -120 + n * 11.2 + 2 * math.sin(n * 5)
                y = next((q[2] for q in FLATS if q[0] <= x < q[1]), 0)
                p.person(x, y, 6, ('#c8402e', '#2f6a9a', '#e0b040', '#3a7a52')[n % 4], arms=.2 + .7 * (n % 5 == 0), step=.4 * math.sin(f.t * 5 + n))
            llama(p, 8, 0, 1, t=f.t)
        f.puffs(0, -130, 26, 20, 620, 40, '#ffe0c4', .30, .04, drift=30, seed=9)
        f.bloom(.45, 195)
        f.hud('YEARS STANDING', f'{int(500 * eo(cl(u / 1.9)))}' + ('+' if u > 1.9 else ''))


@functools.lru_cache(None)
def close_terrace():
    """Three terraces again, sharp enough to fill the picture."""
    def paint(p):
        p.poly([(-196, -46), (-196, -24.6), (-161, 4), (-150, 12), (-150, -46)], p.shade(0, 0, 0, -44, [(0, '#8a8a88'), (1, '#4a4c52')]))
        r = np.random.default_rng(3)
        for u, v, w, g in r.random((60, 4)):
            x, y = mix(-194, -152, u), mix(-45, -20, v)
            p.poly([(x - 2, y), (x - .5, y + 1.4 * w), (x + 1.7, y + .8), (x + 2.2, y - .5), (x + .2, y - 1.4)], '#a9aaac' if g > .6 else '#45474d', .25)
        for n, (x0, x1, y) in enumerate(((-172, -161, 3), (-183, -172, -6), (-194, -183, -15))):
            layers(p, x0 + 2, x1 + .4, y, 10.2, 40 + 9 * n)
            ashlar(p, x0, y - 10.6, x0 + 2.3, y + .3, 1.45, 90 + n)
            p.box(x0 + 2.3, y - 10.2, x0 + 2.42, y, '#2a2826', .6)
            grass(p, x0 + 1.6, x1, y + .1, .42)
    return Art(-196, -46, -150, 14, 60, paint, grain=.03)


@functools.lru_cache(None)
def square():
    def paint(p):
        layers(p, -30, 20, 0, 9, 77)
        with p.clip([(-30, -9), (20, -9), (20, -6.2), (-30, -6.2)]):    # leftover chips from the stone cutters
            p.box(-30, -9, 20, -6.2, '#5a5c5c')
            r = np.random.default_rng(4)
            for u, v, w, g in r.random((900, 4)):
                x, y, s = mix(-30, 20, u), mix(-9, -6.2, v), .28 + .42 * w
                a = g * 6.28
                p.poly([(x + s * math.cos(a), y + s * math.sin(a)), (x + s * math.cos(a + 2.3), y + s * math.sin(a + 2.3)), (x + s * math.cos(a + 4.0), y + s * math.sin(a + 4.0))],
                       '#d2cec2' if g > .5 else '#8f9290', edge='#3a3c3c', ew=.04)
        grass(p, -30, 20, .1, .42)
    return Art(-30, -9.2, 20, 1.2, 50, paint, grain=.03)


@functools.lru_cache(None)
def wall():
    return Art(-10, -12, 10, 17, 60, lambda p: ashlar(p, -10, -12, 10, 17, 2.5, 31, (.66, .66, .64)), grain=.08)


def cover(f):
    f.t = .4
    hero(f, .4, 1., 21.5, 1120, -133.5)
    f.bloom(.35, 205)
    f.s.text('60% IS', 540, 345, 190, WHITE, outline=.07, fit=960)
    f.s.text('HIDDEN', 540, 1720, 270, GOLD, outline=.07, fit=1000)


def sound(m):
    m.score('time', 0, m.at(2), .8)
    m.score('deep', m.at(2), m.at(4), .7)
    m.score('time', m.at(4), m.at(10), 1)
    m.score('machine', m.at(10), m.at(12), .8)
    m.score('time', m.at(12), m.seconds, .8)
    m.fx(m.boom(2, 38), .05, .9)
    m.fx(m.whoosh(1.2, 200, 3000, False), .1, .5)
    m.fx(m.rush(m.at(2) - m.at(1), 200, 1400), m.at(1), .3)
    m.fx(m.ping(74, 2), m.at(1) + 1.5, .35)
    m.fx(m.rush(m.at(3) - m.at(2), 900, 7000), m.at(2), .5)
    m.fx(m.whoosh(1.9, 200, 2600), m.at(2) + .1, .4)
    m.fx(m.rumble(m.at(4) - m.at(3) - .4, 100), m.at(3) + .4, 1.6)
    m.fx(m.crack(), m.at(3) + .25, .7, -.5)
    m.fx(m.crack(), m.at(3) + .6, .7, .5)
    m.fx(m.whoosh(.7, 300, 3500), m.at(4) + .1, .4)
    m.fx(m.whoosh(.9, 200, 3000, False), m.at(4) + .8, .6)
    for n in range(6):
        m.fx(m.knock(130 + 14 * n), m.at(4) + 1.0 + n * .2, .5, n / 5 - .5)
    m.fx(m.whoosh(1.0, 250, 4000), m.at(5) + .1, .5)
    m.fx(m.rush(.5, 500, 3000), m.at(5) + 1.0, .5)
    m.fx(m.rush(.5, 2500, 9000), m.at(6) + .1, .5)
    for n in range(6):
        m.fx(m.knock(380 + 50 * n), m.at(6) + .85 + n * .06, .4, n / 5 - .5)
    for n in range(4):
        m.fx(m.knock(110), m.at(6) + 1.6 + n * .09, .8, n / 3 - .5)
    m.fx(m.rush(m.at(8) - m.at(7), 900, 7000), m.at(7), .4)
    for n in range(12):
        m.fx(m.ping(79 + (n * 5) % 12, .3), m.at(7) + .2 + n * .2, .22, (n % 5) / 2.5 - 1)
    for n in range(13):
        m.fx(m.ping(60 + 2 * n, .4), m.at(8) + .15 + n * .09, .28, -.6 + n / 13)
    m.fx(m.boom(1.6, 42), m.at(9) + 1.3, .8)
    for n in range(6):
        m.fx(m.rush(.7, 1200, 7000), m.at(10) + .25 + n * .22, .35, (n % 3 - 1) * .7)
    m.fx(m.rumble(1.9, 120), m.at(11) + 1.0, 1.8)
    for n in range(14):
        m.fx(m.knock(160 + 40 * (n % 4)), m.at(11) + 1.05 + n * .12, .5, (n % 5) / 2.5 - 1)
    m.fx(m.boom(1.2, 60), m.q[11][1] - .4, .9)
    m.fx(m.whoosh(1.0, 200, 4200), m.at(12) + .3, .5)
    m.fx(m.boom(1.8, 36), m.at(12) + .75, .9)
    m.fx(m.bell(2.4, 523), m.at(13) + .2, .4)
    m.fx(m.rush(2.4, 200, 1200), m.at(13), .25)
