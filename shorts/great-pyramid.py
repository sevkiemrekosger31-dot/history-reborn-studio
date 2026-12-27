"""Inside the Great Pyramid. Units are feet, y = 0 is the desert floor, north is on the left. Room positions slightly simplified."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, cl, eo, mix, ss

ID = 'great-pyramid'
TOPIC = 'Great Pyramid of Giza'
TITLE = 'The Great Pyramid Is Not Solid'
ABOUT = ('From outside it looks like a mountain of stone. Slice the Great Pyramid open and there are crawl-high passages, a towering gallery, a granite room, '
         'and one hidden space that scientists found in 2017 and still cannot explain.')
TAGS = ['Great Pyramid', 'Ancient Egypt', 'Giza', 'Archaeology', 'Hidden Chamber']
SOURCES = [
    ('2.3 million blocks, average 2.5 tons', 'https://ebsco.com/research-starters/history/great-pyramid'),
    ('481 feet, 20 years, tallest for over 3,800 years', 'https://www.thecollector.com/great-pyramid-giza-khufu-wonder/'),
    ('Red granite chamber, five stress-relieving chambers, empty sarcophagus', 'https://smarthistory.org/?p=1080'),
    ('Void at least 100 feet long, gallery 153 feet long and 26 feet tall', 'https://www.nationalgeographic.com/adventure/article/great-pyramid-giza-void-discovered-khufu-archaeology-science'),
    ('Low entrance passages', 'https://www.mentalfloss.com/culture/architecture/12-wondrous-facts-about-great-pyramid-giza'),
]
LINES = [
    ('The Great Pyramid|is *not* solid.', None, .30),
    ('*2.3 million* blocks,|about two and a half *tons* each.', None, .28),
    ("That's one every|*four and a half minutes...*", None, .16),
    ('day and night,|for *twenty years.*', None, .30),
    ("The way in is so low|you have to *crouch.*", None, .28),
    ('Then it opens up:|the *Grand Gallery.*', None, .28),
    ("At the top, the *King's Chamber.*|All granite.", None, .28),
    ('Five hollow spaces above it|take the *weight.*', None, .28),
    ('And the king? *Gone.*|Just an empty stone box.', None, .30),
    ('Then, in *2017,*|scientists found *this.*', 'Then, in twenty seventeen, scientists found this.', .28),
    ('A hidden space,|at least *100 feet* long.', None, .28),
    ("Nobody knows|what it's *for.*", None, .28),
    ('But now you know...', None, .08),
]
HALF, TALL = 378, 481
PATHS = dict(down=[(-334, 56), (-26, -98)], down2=[(-26, -98), (4, -98)], up=[(-252, 15), (-137, 73)], queen=[(-137, 73), (-10, 71)], gallery=[(-137, 73), (0, 141)], ante=[(0, 141), (23, 141)])
VOID = [(-122, 142), (-34, 186)]


def slope(y):
    return HALF * (1 - y / TALL)


def tube(p, a, b, h, tone, a_=1., edge=None):
    p.poly([a, b, (b[0], b[1] + h), (a[0], a[1] + h)], tone, a_, edge=edge, ew=.5)


def stones(p, x0, y0, x1, y1, step, seed=1, tones=('#c9a56b', '#b8935a', '#d8b87e', '#a98450')):
    r, y, n = np.random.default_rng(seed), y0, 0
    while y < y1:
        h = step * (.8 + .5 * r.random())
        x = x0 - step * r.random() * 2
        while x < x1:
            w = h * (1.3 + 1.1 * r.random())
            p.box(x, y, x + w, y + h, tones[int(r.random() * 4)], .55 + .45 * r.random(), edge='#6b4f2b', ew=step * .035)
            x += w
        y += h
        n += 1


@functools.lru_cache(None)
def outside():
    def paint(p):
        pts = [(-HALF, 0), (HALF, 0), (0, TALL)]
        p.poly(pts, '#c9a56b')
        with p.clip(pts):
            r = np.random.default_rng(4)
            for y in np.arange(0, TALL, 6.2):
                w = slope(y)
                p.box(-w, y, w, y + 6.2, ['#d6b478', '#c39c60', '#cba76b'][int(r.random() * 3)])
                p.line([(-w, y), (w, y)], '#7a5b32', .5, .7)
                for x in np.arange(-w, w, 11):
                    p.line([(x + 5 * r.random(), y), (x + 5 * r.random(), y + 6.2)], '#7a5b32', .35, .5)
            p.poly([(0, TALL), (HALF, 0), (60, 0)], '#3a2410', .30)
    return Art(-HALF - 4, -4, HALF + 4, TALL + 4, 3, paint, grain=.06)


def rooms(p, light=True):
    """Everything hollow, drawn in place."""
    dark, warm = '#120c08', '#f4c777'
    for k, h in (('down', 4), ('down2', 3.5), ('up', 4), ('queen', 4)):
        tube(p, *PATHS[k], h, dark)
    p.box(2, -100, 30, -88, dark)
    p.poly([(-10, 71), (8.5, 71), (8.5, 85), (-.7, 91), (-10, 85)], '#d9b98a')
    # the grand gallery steps inwards seven times
    a, b = PATHS['gallery']
    p.poly([a, b, (b[0], b[1] + 27), (a[0], a[1] + 27)], '#3a2716')
    for k in range(7):
        q = 6 + k * 3
        p.line([(a[0], a[1] + q), (b[0], b[1] + q)], '#8a6438', .5, .9)
    p.poly([a, b, (b[0], b[1] + 1.8), (a[0], a[1] + 1.8)], '#a8814c')
    p.box(0, 141, 23, 144.6, dark)
    p.box(7, 141, 15, 152, '#4a2a22')
    granite(p)
    if light:
        for t in np.linspace(.06, .94, 7):
            p.lamp(mix(a[0], b[0], t), mix(a[1], b[1], t) + 9, 15, a=.75)
        p.lamp(32, 153, 20, a=.8)
        p.lamp(-1, 80, 15, a=.7)
        p.lamp(16, -93, 13, a=.6)
        for t in np.linspace(.1, .9, 9):
            p.lamp(mix(-334, -26, t), mix(56, -98, t) + 2, 6, a=.55)
        for t in np.linspace(.1, .9, 5):
            p.lamp(mix(-252, -137, t), mix(15, 73, t) + 2, 6, a=.55)
    del warm


def granite(p):
    p.box(21, 137, 43, 207, '#8d4f45')
    r = np.random.default_rng(3)
    for a, b, c in r.random((160, 3)):
        p.disc(21 + 22 * a, 137 + 70 * b, .16 + .3 * c, ['#c98a7c', '#5a2c26', '#e0b0a2'][int(c * 3)], .7)
    p.box(23, 141, 40, 160, '#5c2f29')
    p.box(23, 141, 40, 141.7, '#a8665a')
    for k in range(5):                                        # stress-relieving spaces between the great beams
        y = 166 + k * 7.4
        p.box(23, y, 40, y + 3.2, '#160d0a')
        for x in np.arange(23, 40, 3.4):
            p.line([(x, y - 4), (x, y)], '#5a2c26', .2)
    p.poly([(20, 203.4), (31.5, 212), (43, 203.4)], '#d9b98a', edge='#7a5b32', ew=.3)
    p.box(33.5, 141.7, 37.2, 145.2, '#7a3f36', edge='#c98a7c', ew=.2)   # the open, empty sarcophagus
    p.box(34, 143, 36.7, 145.3, '#1a0f0c')


@functools.lru_cache(None)
def inside():
    def paint(p):
        pts = [(-HALF, 0), (HALF, 0), (0, TALL)]
        p.poly(pts, '#a98450')
        with p.clip(pts):
            stones(p, -HALF, 0, HALF, TALL, 8)
            p.poly(pts, p.shade(0, TALL, 0, 0, [(0, '#2a1a0c', .05), (1, '#2a1a0c', .42)]))
        rooms(p)
        p.poly(pts, None, edge='#f0d9a8', ew=2.2)
    return Art(-HALF - 6, -110, HALF + 6, TALL + 6, 3, paint, grain=.05)


@functools.lru_cache(None)
def heart():
    """The middle again, close up."""
    def paint(p):
        stones(p, -160, 50, 62, 225, 5, 7)
        p.box(-160, 50, 62, 225, '#2a1a0c', .34)
        rooms(p)
    return Art(-160, 52, 60, 222, 15, paint, grain=.05)


@functools.lru_cache(None)
def mouth():
    """The low passage near the entrance."""
    def paint(p):
        stones(p, -262, -4, -190, 60, 4.4, 5)
        p.box(-262, -4, -190, 60, '#2a1a0c', .34)
        tube(p, *PATHS['down'], 4, '#1a110a')
        tube(p, *PATHS['up'], 4, '#1a110a')
        for t in np.linspace(.08, .5, 4):
            p.lamp(mix(-252, -137, t), mix(15, 73, t) + 2.6, 7, a=.8)
    return Art(-262, -4, -190, 60, 24, paint, grain=.05)


def desert(f, night=0.):
    a = lambda d, n: tuple(mix(u, v, night) for u, v in zip(d, n))
    f.sky([(-260, a((.22, .14, .07), (.05, .04, .04))), (-1, a((.50, .34, .17), (.16, .12, .11))), (0, a((1, .80, .52), (.30, .22, .30))),
           (260, a((.70, .72, .74), (.10, .12, .26))), (900, a((.20, .42, .70), (.03, .05, .14)))], night)
    with f.world() as p:
        if night < .5:
            p.lamp(250, 330, 130, (1, .92, .65), .9)
        for x, h in ((-900, 60), (-560, 30), (560, 44), (860, 66)):
            p.poly([(x - 260, 0), (x, h), (x + 260, 0)], a((.78, .56, .32), (.12, .09, .10)))


def small(f, a=1.):
    """People and a palm for scale."""
    with f.world() as p:
        for k in range(14):
            p.person(-430 - k * 9 + 3 * math.sin(k * 3), 0, 6, '#3a2412', step=math.sin(f.t * 6 + k))


def ghost(f, k):
    """The hidden space, shape unknown, so only its glow is drawn."""
    (x0, y0), (x1, y1) = VOID
    n = 26
    with f.world() as p:
        pulse = .75 + .25 * math.sin(f.t * 5)
        top = [(mix(x0, x1, t), mix(y0, y1, t) + 12 + 2.4 * math.sin(t * 21 + f.t * 2)) for t in np.linspace(0, 1, n)]
        low = [(mix(x0, x1, t), mix(y0, y1, t) - 12 + 2.4 * math.sin(t * 17 - f.t * 2)) for t in np.linspace(1, 0, n)]
        p.poly(top + low, (.30, .85, 1), .55 * k * pulse, edge='#d6f6ff', ew=1.1)
        p.lamp((x0 + x1) / 2, (y0 + y1) / 2, 70, (.3, .8, 1), .6 * k * pulse)


def draw(f):
    i = f.i
    if i in (0, 12):
        f.view(0, 176, 1.36 + (.07 * cl(f.t / 3) if i == 0 else 0))
        desert(f)
        f.art(inside(), 0, 0)
        if i == 0:                                            # the last of the skin slides away
            f.art(outside(), 0, 0, keep=(mix(-60, 390, ss(f.t / 1.5)), None))
        small(f)
        f.bloom(.55, 175)
        if i == 0:
            f.big(0, "WHAT'S INSIDE", 300, 170, WHITE, delay=-.3)
            f.big(0, 'THE GREAT PYRAMID?', 440, 130, GOLD, delay=-.3)
    elif i in (1, 2, 3):
        u = f.k(1, .15, 1.1)
        if i == 1:
            f.view(mix(0, -366, u), mix(170, 14, u), math.exp(mix(math.log(1.36), math.log(21), u)))
        else:
            f.view(0, 190, 1.36 - .06 * f.k(3))
        years = cl((f.t - f.q[2][0]) / (f.q[3][1] - f.q[2][0]))
        desert(f, .5 + .5 * math.sin(years * 46) if i > 1 else 0)
        if i == 1:
            f.art(outside(), 0, 0)
            if f.z > 6:
                with f.world() as p:
                    r = np.random.default_rng(2)
                    for row in range(18):
                        y, h = row * 4.2, 4.2
                        for x in np.arange(-HALF + y / 1.272, -290, 6.4):
                            p.box(x, y, x + 6.2, y + h - .15, ['#dcbb80', '#cda86a', '#c39c60'][int(r.random() * 3)], edge='#7a5b32', ew=.12)
                    p.person(-383, 0, 5.7, '#3a2412')
                    k = f.k(1, 1.3, .25)
                    p.box(-HALF, 0, -HALF + 6.2, 4.05, None, k, edge=RED, ew=.35)
            f.label('2.5 TONS', -379, 9.2, 120, GOLD, f.k(1, 1.4, .2))
        else:
            top = TALL * (1 - (1 - years) ** (1 / 1.35))
            with f.world() as p:
                for k in range(3):
                    w = slope(top) + 26 - 9 * k
                    p.poly([(-HALF - 60 + 10 * k, 0), (-w, top), (-w + 9, top), (-HALF + 6, 0)], ['#8a6a40', '#a07c4c', '#b58d58'][k])
            f._bake()
            before = f.img.copy()
            f.art(outside(), 0, 0)
            cut = int(np.clip(f.px(0, top)[1], 0, f.img.shape[0]))
            f.img[:cut] = before[:cut]
            with f.world() as p:
                for k in range(34):                           # crews on the top course
                    w = slope(top)
                    x = -w + (2 * w) * ((k * .618 + f.t * .05) % 1)
                    p.person(x, top, 7, '#3a2412', step=math.sin(f.t * 12 + k))
                    if k % 4 == 0:
                        p.box(x + 5, top, x + 12, top + 5.5, '#e2c58c')
            f.hud('YEAR', f'{max(1, int(np.ceil(years * 20)))}', 'ONE BLOCK EVERY 4.5 MINUTES')
        f.bloom(.3, 205)
    elif i in range(4, 9):
        cx, cy, z = f.track([(4, (-170, 110, 1.9)), ((4, .15), (-232, 28, 19)), (5, (-104, 104, 11)), ((5, .5), (-70, 116, 8.2)), (6, (31, 151, 30)),
                             (7, (32, 178, 15.5)), (8, (33, 149, 34))], 1.1)
        f.view(cx, cy, z)
        f.sky([(-300, '#1a110a'), (600, '#1a110a')])
        f.art(inside(), 0, 0)
        if i == 4:
            f.art(mouth(), 0, 0, a=ss((z - 3) / 6))
        else:
            f.art(heart(), 0, 0, a=ss((z - 2.4) / 3))
        with f.world() as p:
            if i == 4:                                         # bent double, lamp first
                t = .10 + .05 * f.since(4)
                x, y = mix(-252, -137, t), mix(15, 73, t)
                with p.at(x, y, 26):
                    s = math.sin(f.t * 7)
                    p.line([(0, 1.9), (-.5 + .5 * s, .9), (-.7 + .7 * s, 0)], '#f4efe4', .55)
                    p.line([(0, 1.9), (.3 - .5 * s, .9), (-.7 * s, 0)], '#f4efe4', .55)
                    p.line([(0, 1.9), (2.5, 2.6)], '#f4efe4', .95)
                    p.disc(3.3, 2.7, .48, '#f4efe4')
                    p.line([(2.4, 2.5), (3.7, 1.5)], '#f4efe4', .4)
                    p.lamp(4.2, 1.7, 7, a=.9)
                    p.disc(4.0, 1.6, .28, '#fff6d8')
            if i == 5:
                for n, t in enumerate((.30, .36, .52, .58, .74)):
                    t += .02 * f.since(5)
                    with p.at(mix(-137, 0, t), mix(73, 141, t) + 1.8):
                        p.person(0, 0, 5.7, '#f4efe4', step=.7 * math.sin(f.t * 5 + n), arms=.3)
                    p.lamp(mix(-137, 0, t) + 1.4, mix(73, 141, t) + 6, 6, a=.5)
            if i in (6, 8):
                p.person(27, 141.7, 5.7, '#f4efe4', arms=.45 if i == 6 else .2, face=1)
                p.lamp(29, 146, 9, a=.75)
        f.bloom(.5, 175)
        if i == 4:
            k = f.k(4, 1.3, .2)
            f.label('UNDER 4 FT', -240, 38, 120, GOLD, k)
        if i == 5:
            k = f.k(5, .9, .25)
            f.arrow((-38, 126), (-38, 148), GOLD, 12, k)
            f.arrow((-38, 148), (-38, 126), GOLD, 12, k)
            f.label('26 FT', -34, 135, 110, GOLD, k, 'l')
        if i == 7:
            with f.world() as p:
                for k in range(5):
                    a = f.k(7, .25 + .22 * k, .15)
                    p.box(23, 166 + k * 7.4, 40, 169.2 + k * 7.4, '#ffd24a', .75 * a)
            for k in range(5):
                f.label(str(k + 1), 45, 166.2 + k * 7.4, 74, GOLD, f.k(7, .25 + .22 * k, .15), 'l')
            for x in (24, 31.5, 39):
                f.arrow((x, 226), (x, 214), RED, 16, f.k(7, 1.5, .3))
        if i == 8:
            f.big(8, 'EMPTY', 520, 210, RED, delay=.55)
    else:
        cx, cy, z = f.track([(9, (0, 180, 1.36)), ((9, .5), (-60, 150, 4.0)), (10, (-78, 160, 5.6)), (11, (-40, 170, 2.6))], 1.1)
        f.view(cx, cy, z)
        desert(f, .8)
        f.art(inside(), 0, 0, tone=(.62, .58, .62))
        f.art(heart(), 0, 0, a=ss((z - 2.4) / 3), tone=(.62, .58, .62))
        r = np.random.default_rng(5)
        with f.world() as p:                                  # particles from space, straight through the stone
            for a, b, c in r.random((46, 3)):
                u = (a + f.t * (1.2 + c)) % 1
                x = -300 + 520 * b + 60 * u
                y = 480 - 620 * u
                p.line([(x, y), (x + 7, y - 72)], '#9fe8ff', 1.1 if z < 3 else .5, .5 * f.k(9, .1, .4) * (1 - f.k(11, 0, .5)))
        ghost(f, f.k(9, 1.2, .4))
        f.bloom(.7, 165)
        if i == 9:
            f.hud('SCANNED WITH', 'COSMIC RAYS', colour=SKY)
        if i == 10:
            k = f.k(10, .4, .3)
            f.arrow((-122, 122), (-34, 166), GOLD, 14, k)
            f.arrow((-34, 166), (-122, 122), GOLD, 14, k)
            f.label('100+ FT', -60, 126, 130, GOLD, k, 'l')
        f.big(11, '???', 520, 330, SKY)


def cover(f):
    f.view(-40, 190, 1.75, 1190)
    desert(f, .75)
    f.art(inside(), 0, 0, tone=(.9, .85, .82))
    ghost(f, 1.)
    f.bloom(.7, 165)
    f.arrow((-300, 300), (-120, 186), RED, 34)
    f.s.text("WHAT'S IN", 540, 300, 230, WHITE, outline=.07, fit=1000)
    f.s.text('HERE?', 540, 560, 270, GOLD, outline=.07, fit=1000)


def sound(m):
    m.score('desert')
    m.fx(m.whoosh(1.4, 250, 5000), .1, .6)
    m.fx(m.rumble(1.6, 120), 0, .7)
    m.fx(m.whoosh(1.1, 200, 4000), m.at(1) + .1, .4)
    m.fx(m.boom(1.6), m.at(1) + 1.35, .7)
    n, a, b = 0, m.at(2), m.at(4) - .3
    while a + n * .16 < b:
        m.fx(m.knock(120 + 25 * (n % 5)), a + n * .16, .30, (n % 7) / 3.5 - 1)
        n += 1
    m.fx(m.whoosh(1.1), m.at(4) + .1, .4)
    for k in range(6):
        m.fx(m.knock(260), m.at(4) + .7 + k * .36, .16)
    m.fx(m.whoosh(1.4, 180, 2600), m.at(5) + .3, .5)
    m.fx(m.ping(69, 2), m.at(5) + .9, .3)
    m.fx(m.boom(2, 40), m.at(6) + .5, .5)
    for k in range(5):
        m.fx(m.ping(67 + 2 * k, .6), m.at(7) + .25 + .22 * k, .35)
    m.fx(m.boom(1.8), m.at(8) + .55, .8)
    m.fx(m.whoosh(1.6, 400, 7000), m.at(9) + .1, .5)
    for k in range(14):
        m.fx(m.tick(2200 + 90 * k), m.at(9) + .2 + k * .17, .16, (k % 5) / 2.5 - 1)
    m.fx(m.ping(81, 2.2), m.at(9) + 1.3, .5)
    m.fx(m.boom(2.2, 36), m.at(9) + 1.3, .7)
    m.fx(m.ping(76, 1.6), m.at(10) + .4, .3)
    m.fx(m.boom(2.2, 34), m.at(11) + .1, .8)
