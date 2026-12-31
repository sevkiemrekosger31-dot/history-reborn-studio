"""USS Arizona: sunk in 1941 with her fuel on board, and still leaking it. Units are feet.

From above: x across the ship, y along her, bow up. In section: y = 0 is the surface of the harbor. From the side: keel at y = 0, bow to the right."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, cl, cloud_plate, eo, mix, ss

ID = 'uss-arizona'
TOPIC = 'USS Arizona'
TITLE = 'This Sunken Ship Has Been Leaking Oil Since 1941'
ABOUT = ('The battleship USS Arizona went down at Pearl Harbor on December 7, 1941, with more than a million gallons of fuel on board. '
         'About half a million gallons never burned, and a little of it still reaches the surface every day. This cutaway shows where it hides, '
         'and why nobody pumps it out. Rooms and tanks are simplified. Estimates of the daily leak range from about two to nine quarts.')
TAGS = ['USS Arizona', 'Pearl Harbor', 'World War II', 'Battleship', 'American History']
SOURCES = [
    ('Nearly 1.5 million gallons taken on, 1,177 killed, up to 9 quarts a day, survivors interred since 1982', 'https://www.history.com/articles/5-facts-about-pearl-harbor-and-the-uss-arizona'),
    ('608 feet, 1.1 million gallons, sank in minutes, burned two and a half days, half a million gallons left, about two quarts a day', 'https://www.usni.org/magazines/naval-history/2004/february/preserving-ultimate-shrine'),
    ('A bomb passed through a magazine and ignited the cordite, turrets removed, oil leaking since 1941', 'https://history.navy.mil/research/underwater-archaeology/sites-and-projects/ship-wrecksites/uss-arizona-bb-39.html'),
    ('Over 900 of the 1,177 crewmen rest in the ship, memorial 184 feet long', 'https://www.nps.gov/places/uss-arizona-memorial.htm'),
    ('45 survivors interred, urns placed in the well of barbette 4', 'https://www.nps.gov/perl/learn/historyculture/ussarizonainterments.htm'),
    ('500,000 gallons remain, removal would intrude on an underwater cemetery', 'https://www.nist.gov/pao/preserving-spirit-mighty-ship-and-environment-around-it'),
]
LINES = [
    ('This sunken ship has been|leaking *oil* since *1941.*', 'This sunken ship has been leaking oil since nineteen forty-one.', .30),
    ('The *USS Arizona.*|*608 feet* of battleship.', 'The U S S Arizona. Six hundred and eight feet of battleship.', .28),
    ('In December 1941, at *Pearl Harbor,*|her tanks are full of *fuel.*', 'In December nineteen forty-one, at Pearl Harbor, her tanks are full of fuel.', .24),
    ('More than|a *million gallons* of it.', None, .30),
    ('On the *seventh,* a bomb|goes through the deck...', None, .22),
    ('and reaches the *gunpowder.*', None, .34),
    ('She sinks in *minutes.*|And burns for *two and a half days.*', None, .30),
    ('*1,177 men* died. More than *900*|are still inside.', 'One thousand, one hundred seventy-seven men died. More than nine hundred are still inside.', .32),
    ('But a lot of that fuel|*never burned.*', None, .26),
    ('About *half a million gallons*|are still down there.', None, .28),
    ('It comes up one *drop* at a time.|Up to *nine quarts* a day.', None, .30),
    ('So why not pump it out?|Because this is a *grave.*', None, .30),
    ('And at least *45 survivors*|asked to come *back.*', 'And at least forty-five survivors asked to come back.', .28),
    ('Their ashes rest inside,|next to their *shipmates.*', None, .30),
    ('And above them...', None, .08),
]
BOW, B = 304, 48.5
BLACK, AMBER = '#0d0b0c', '#c98a3c'
RAINBOW = ['#8a5cff', '#3f8cff', '#35d6c8', '#7fe06a', '#ffd84a', '#ff8a4a', '#ff5fa0']


def half(y):
    u = y / BOW
    if u > .15:
        return B * max(0., 1 - ((u - .15) / .85) ** 2.3) ** .9
    if u < -.55:
        return B * max(0., 1 - ((-.55 - u) / .45) ** 2.6) ** .55
    return B


YS = np.linspace(-BOW, BOW, 140)
PLAN = [(half(y), y) for y in YS] + [(-half(y), y) for y in YS[::-1]]


# --- from above -------------------------------------------------------------------
def turret_top(p, y, face, tone='#8f99a3'):
    with p.at(0, y, 0 if face > 0 else 180):
        for x in (-8, 0, 8):
            p.line([(x, 16), (x, 66)], '#59626c', 4.4, round_=False)
            p.line([(x - 1, 16), (x - 1, 66)], '#aeb7c0', 1.2, round_=False)
        p.poly([(-17, -20), (17, -20), (20, -8), (15, 20), (-15, 20), (-20, -8)], tone, edge='#3f4750', ew=1.2)
        p.poly([(-13, -16), (13, -16), (15, -7), (11, 14), (-11, 14), (-15, -7)], '#a7b0b9')


@functools.lru_cache(None)
def plan_new():
    def paint(p):
        p.poly(PLAN, '#59626c')
        p.poly([(x * .955, y * .99) for x, y in PLAN], '#b48f62')
        with p.clip([(x * .955, y * .99) for x, y in PLAN]):
            for x in np.arange(-48, 49, 3.2):
                p.line([(x, -BOW), (x, BOW)], '#8d6c45', .5, .7)
            for y in np.arange(-300, 300, 17):
                p.line([(-50, y), (50, y)], '#8d6c45', .5, .4)
        for y in (-190, 210):
            p.disc(0, y, 22, '#6b747e', edge='#3f4750', ew=1)
        turret_top(p, -128, -1)
        p.disc(0, 138, 22, '#6b747e', edge='#3f4750', ew=1)
        turret_top(p, -186, -1)
        turret_top(p, 194, 1)
        turret_top(p, 142, 1)
        p.poly([(-34, -84), (34, -84), (38, -40), (38, 56), (24, 92), (-24, 92), (-38, 56), (-38, -40)], '#7b858f', edge='#3f4750', ew=1.2)
        p.box(-26, -76, 26, 74, '#99a3ad', r=6)
        for s in (-1, 1):                                       # boats and side guns
            for k in range(3):
                p.disc(s * 24, -30 + k * 24, 4.4, '#d9dfe4', edge='#4a525b', ew=.6, squash=2.3)
            for k in range(4):
                p.line([(s * 37, -52 + k * 32), (s * 47, -44 + k * 32)], '#4a525b', 2.4)
        p.poly([(-15, 58), (15, 58), (18, 72), (10, 88), (-10, 88), (-18, 72)], '#b9c2ca', edge='#4a525b', ew=1)
        p.disc(0, 18, 12, '#2a2f35', edge='#c5cdd4', ew=3, squash=1.25)
        for y in (72, -52):
            for a in (90, 215, 325):
                p.line([(0, y), (15 * math.cos(math.radians(a)), y + 15 * math.sin(math.radians(a)))], '#3f4750', 2.4)
            p.disc(0, y, 8, '#c5cdd4', edge='#3f4750', ew=1.2)
        p.line([(10, -238), (22, -286)], '#4a525b', 5)
        for x, y, a in ((-14, -262, 20), (18, -266, -14)):      # two spotter planes on the stern
            with p.at(x, y, a):
                p.box(-17, -3, 17, 3, '#e6c04a', r=2)
                p.box(-2, -14, 2, 11, '#c9d0d6', r=2)
                p.box(-6, -15, 6, -12, '#e6c04a')
    return Art(-60, -310, 60, 310, 4, paint, grain=.05)


@functools.lru_cache(None)
def plan_wreck():
    def paint(p):
        rng = np.random.default_rng(4)
        p.poly(PLAN, '#5c5636')
        with p.clip(PLAN):
            for x in np.arange(-48, 49, 5):
                p.line([(x, -BOW), (x, BOW)], '#3f3a26', .7, .55)
            p.poly([(-40, 66), (-12, 84), (20, 74), (42, 92), (36, 172), (8, 160), (-14, 178), (-38, 150)], '#1c2620')     # the deck that fell in
            for a, b, c in rng.random((26, 3)):
                x, y = -40 + 80 * a, 70 + 100 * b
                with p.at(x, y, 180 * c):
                    p.box(-13 * c - 3, -1.6, 13 * c + 3, 1.6, '#6a5c38')
            p.box(-30, -74, 30, 52, '#4a4630', r=5)
            for a, b, c in rng.random((16, 3)):
                p.box(-27 + 44 * a, -70 + 106 * b, -20 + 44 * a + 9 * c, -61 + 106 * b + 8 * c, '#1c2620')
            for a, b, c in rng.random((240, 3)):                # coral and silt
                p.disc(-48 + 96 * a, -300 + 600 * b, .8 + 3.2 * c * c, ('#a08a52', '#7d9a62', '#b5a878')[int(c * 3)], .55)
        p.poly(PLAN, None, edge='#b9a873', ew=2.6)
        for y in (142, -128, -186):
            p.disc(0, y, 21, '#7d734a', edge='#cdbb84', ew=2.4)
            p.disc(0, y, 15, '#0f1a18')
        turret_top(p, 194, 1, '#6e683f')
        p.disc(0, -52, 4, '#c9bd90')
    return Art(-60, -310, 60, 310, 4, paint, grain=.34, seed=5)


@functools.lru_cache(None)
def roof_top():
    """The memorial, seen from above: it bridges the ship and never touches her."""
    def paint(p):
        side = [(x, 13.5 + 5.5 * (abs(x) / 92) ** 1.6) for x in np.linspace(-92, 92, 40)]
        outline = side + [(x, -y) for x, y in side[::-1]]
        p.poly(outline, p.shade(0, 19, 0, -19, [(0, '#ffffff'), (.5, '#eef2f4'), (1, '#b9c4ca')]), edge='#7f8c94', ew=.8)
        p.line([(-92, 0), (92, 0)], '#c9d2d7', .8)
        for x in np.linspace(-33, 33, 7):
            p.box(x - 3.4, -9.5, x + 3.4, 9.5, '#31474e', r=.6)
            p.box(x - 3.4, -9.5, x + 3.4, -5.5, '#90a4aa', r=.6)
        for x in (-62, 62):
            p.box(x - 7, -11, x + 7, 11, None, edge='#c0cad0', ew=.7)
        p.box(-128, -5, -91, 5, '#d5dbde', edge='#7f8c94', ew=.7)
    return Art(-132, -24, 96, 24, 9, paint)


def harbor(f, dark=1.):
    f.sky([(-420, '#0a4653'), (420, '#1b7f88')])
    n = cloud_plate(7, 6)
    f.img = np.clip(f.img * ((.62 + .72 * n) * dark)[..., None], 0, 255).astype(np.uint8)
    with f.world() as p:
        for k in range(90):
            x, y = -260 + (k * 137) % 520, -420 + (k * 263 + 9 * f.t) % 840
            w = 6 + k % 7 * 1.6
            p.line([(x, y), (x + w * .5, y + 1.6 + math.sin(f.t * 2 + k)), (x + w, y)], '#d9fff8', .55, .20 + .12 * math.sin(f.t * 1.7 + k * 2))


LEAK = (22, -66)


def slick(p, t, grow=1., a=1.):
    """The rainbow on the water, drifting away from the leak."""
    s = np.linspace(0, 1, 34)
    cx = LEAK[0] + 118 * s * grow + 15 * np.sin(7 * s - t * .7) * s
    cy = LEAK[1] - 196 * s * grow + 10 * np.sin(9 * s + t * .5) * s
    w = (3 + 54 * s ** .8 * (1 + .18 * np.sin(11 * s - t))) * np.sqrt(np.clip(1 - s ** 5, 0, 1))
    edge = lambda o: list(zip(cx + w * o * .86, cy + w * o * .5))
    p.poly(edge(-1.12) + edge(1.12)[::-1], '#101418', .30 * a)
    for k in range(7):                                          # torn-off patches drifting ahead
        u = (t * .05 + k * .37) % 1
        x, y = cx[-1] + (k * 37 % 90 - 40) + 20 * u, cy[-1] + 24 - (k * 23 % 60) - 34 * u
        for n in range(3):
            p.disc(x, y, (11 - 3 * n) * (.6 + .1 * k), RAINBOW[(k + 2 * n) % 7], .30 * a * math.sin(math.pi * u), squash=.6)
    for k, tone in enumerate(RAINBOW + RAINBOW[::-1][1:4]):
        lo, hi = -1 + k * .2, -1 + (k + 1.15) * .2
        p.poly(edge(lo) + edge(hi)[::-1], tone, .34 * a)
    for k in range(4):                                          # fresh drops open like rings
        u = (t * .45 + k / 4) % 1
        p.disc(LEAK[0] + 9 * u, LEAK[1] - 14 * u, 2 + 15 * u, None, a * (1 - u), edge=RAINBOW[(k * 2) % 7], ew=2.2)
    p.disc(*LEAK, 4.2 + .8 * math.sin(t * 5), '#0b0a0c', .9 * a)


def above(f, x=0., y=0., z=2.38, mid=1010, turn=-13, wreck=1.):
    f.view(x, y, z, mid)
    harbor(f)
    f.art(plan_wreck(), 0, 0, turn, a=.80 * wreck, tone=(.72, .98, .94))
    r = math.radians(turn)
    with f.world() as p:
        with p.at(0, 0, turn):
            p.poly([(x_ * 1.02 + 7, y_ - 8) for x_, y_ in PLAN], '#06262e', .20)
    with f.world() as p:
        with p.at(0, 0, turn):
            slick(p, f.t)
            p.poly([(-86, -34), (100, -34), (100, 4), (-86, 4)], '#04222a', .35)
    f.art(roof_top(), 0, 0, turn)
    with f.world() as p:
        with p.at(0, 0, turn):
            with p.at(-134, 9, 90):
                boat(p)
    return r


def boat(p):
    p.poly([(-24, -6), (12, -6), (24, 0), (12, 6), (-24, 6)], '#f4f6f7', edge='#5a6870', ew=.8)
    p.box(-18, -4.4, 9, 4.4, '#2f6f9a', r=1)
    p.poly([(-25, -5), (-25, 5), (-52, 11), (-52, -11)], '#e9fffb', .35)


# --- the section across the ship ------------------------------------------------------
DECK, MUD = -10, -33                                           # the wreck: main deck and harbor bottom
SHELL = [(-46, 51), (46, 51), (48.5, 44), (51, 30), (51, 12), (44, 3), (30, 0), (-30, 0), (-44, 3), (-51, 12), (-51, 30), (-48.5, 44)]
TANKS = [(s, x0, x1, y0, y1) for s in (-1, 1) for x0, x1 in ((24, 32), (33, 41)) for y0, y1 in ((6, 15), (16, 25), (26, 35))]
TANKS += [(1, x, x + 9.4, 1, 5) for x in (-30, -20, -10, 0, 10, 20)]


def shell(p, wreck, base):
    """The hull in its own units: keel at 0, main deck at 51."""
    with p.at(0, base):
        p.poly(SHELL, '#1b2226' if wreck else '#2b3238', edge='#a08c5a' if wreck else '#c3ccd4', ew=1.6)
        with p.clip(SHELL):
            for y in (36, 43.5):
                p.box(-50, y, 50, y + .9, '#7d704a' if wreck else '#8b96a0')
            if wreck:
                r = np.random.default_rng(2)
                for a, b, c in r.random((40, 3)):              # fallen plates and pipes
                    with p.at(-20 + 40 * a, 7 + 26 * b, 180 * c):
                        p.box(-5 * c - 1.5, -.5, 5 * c + 1.5, .5, ('#6a5c38', '#4a5a50')[int(c * 2)])
            else:
                for x in (-18, -5, 8):                         # boilers
                    p.disc(x + 5, 16, 5.6, '#6d5a48', edge='#c0a078', ew=.6)
                    p.disc(x + 5, 15, 2.4, '#ff9a3c')
                    p.lamp(x + 5, 15, 9, (1, .6, .25), .6)
                    p.line([(x + 5, 21.6), (x + 5, 28), (0, 35)], '#8b7a68', 1.4)
                for x, tone in ((-36, '#1c3557'), (-14, '#e9edf2'), (10, '#e9edf2'), (34, '#1c3557')):
                    p.person(x, 36.9, 5.6, tone)
                    p.lamp(x, 43, 8, (1, .85, .55), .45)
                p.person(-12.6, 6, 5.4, '#c9a06a', arms=.4)
        if not wreck:
            p.poly([(-13, 51), (13, 51), (13, 58), (-13, 58)], '#5b646d')
            p.poly([(-19, 57), (19, 57), (17, 68), (-17, 68)], '#8f99a3', edge='#3f4750', ew=.7)
            for x in (-8, 0, 8):
                p.disc(x, 62.6, 2.6, '#6b747e', edge='#2a3036', ew=.8)
                p.disc(x, 62.6, 1.3, '#0c0f12')


def tanks(f, base, fill=1., glow=0., edge=AMBER):
    with f.world() as p:
        with p.at(0, base):
            for n, (s, x0, x1, y0, y1) in enumerate(TANKS):
                a, b = sorted((s * x0, s * x1))
                p.box(a, y0, b, y1, '#3a4248')
                k = cl(fill * 1.5 - .5 * ((y0 - 1) / 34)) if fill < 1 else 1
                if k > 0:
                    top = mix(y0, y1 - .7, k)
                    p.box(a, y0, b, top, p.shade(a, 0, b, 0, [(0, '#050405'), (.35, '#2a2022'), (1, '#080607')]))
                    q = [(x, top + .22 * math.sin(x * 1.3 + f.t * 4 + n)) for x in np.linspace(a, b, 9)]
                    p.line(q, '#e8b45a', .55, .95)
                p.box(a, y0, b, y1, None, edge=edge, ew=.55)
                if glow > 0:
                    p.box(a, y0, b, y1, (1, .66, .2), glow * (.28 + .12 * math.sin(f.t * 5 + n)))


@functools.lru_cache(None)
def memorial():
    def paint(p):
        for x in (-86, -78, -66, -58, 58, 66, 78, 86):
            p.box(x - 1.8, MUD - 8, x + 1.8, 8, p.shade(x - 2, 0, x + 2, 0, [(0, '#dfe6e8'), (1, '#8b999e')]))
        p.box(-94, 6.4, 94, 9.4, '#c9d3d7')
        roof = [(x, 18.5 + 7 * (abs(x) / 92) ** 1.7) for x in np.linspace(-92, 92, 40)]
        p.poly([(-92, 9.4), *roof, (92, 9.4)], p.shade(0, 26, 0, 9, [(0, '#ffffff'), (1, '#d7dfe2')]), edge='#7f8c94', ew=.5)
        for x in np.linspace(-39, 39, 7):
            p.box(x - 4.4, 10.6, x + 4.4, 17, p.shade(0, 17, 0, 10, [(0, '#8fc3d8'), (1, '#dff1f4')]), r=.6)
        for x in (-76, -62, 62, 76):
            p.box(x - 4, 12, x + 4, 20, '#b7c4c9', r=.6)
        p.poly([*roof, *[(x, y - 1.3) for x, y in roof[::-1]]], '#ffffff')
        for x, tone in ((-40, '#8a3a34'), (-27.5, '#2c4a6e'), (-24.6, '#4a6a48'), (1.5, '#2c4a6e'), (14, '#c08a3a'), (37, '#5a3a5c'), (40.6, '#2c4a6e')):
            p.person(x, 9.4, 5.8, tone)
    return Art(-96, MUD - 9, 96, 28, 10, paint)


def flag(p, x, y, t, h=10):
    """Stars and Stripes, moving a little."""
    w = h * 1.7
    wave = lambda u: .55 * math.sin(u * 5 - t * 5) * u
    for n in range(13):
        a, b = h * (1 - n / 13), h * (1 - (n + 1) / 13)
        us = np.linspace(0, 1, 9)
        p.poly([(x + w * u, y + a + wave(u)) for u in us] + [(x + w * u, y + b + wave(u)) for u in us[::-1]], '#b22234' if n % 2 == 0 else '#f7f8fa')
    us = np.linspace(0, .42, 5)
    p.poly([(x + w * u, y + h + wave(u)) for u in us] + [(x + w * u, y + h * 6 / 13 + wave(u)) for u in us[::-1]], '#2c3566')


DAY = [(-160, '#06262f'), (-1, '#1d7680'), (0, '#ffe0b0'), (40, '#9cc9d6'), (150, '#3f86ac')]
DUSK = [(-160, '#041820'), (-1, '#14505c'), (0, '#ff9c62'), (45, '#a85a6c'), (160, '#27315c')]


def section(f, tone=DAY, bridge=True, drops=1., light=0.):
    """Today: memorial, water, ship and mud."""
    f.sky(tone)
    with f.world() as p:
        p.poly([(-220, 0), (-220, 12), (-150, 24), (-90, 15), (-20, 27), (60, 14), (130, 30), (220, 12), (220, 0)], '#3d6a72', .75)       # hills of Oahu
        p.box(-300, -300, 300, 0, p.shade(0, 0, 0, -60, [(0, '#2a8f96', .92), (.6, '#0d4a56', .97), (1, '#062a34')]))
        for k in range(6):
            x = -130 + k * 48 + 5 * math.sin(f.t * .5 + k)
            p.poly([(x, 0), (x + 12, 0), (x - 12, MUD), (x - 40, MUD)], '#dffff6', .08)
        if bridge:
            p.line([(0, DECK), (0, 62)], '#d9dfe2', 1.3)
            flag(p, .6, 50, f.t, 11)
    if bridge:
        f.art(memorial(), 0, 0)
    with f.world() as p:
        shell(p, True, DECK - 51)
        q = [(x, MUD + 1.6 * math.sin(x * .11) + .8 * math.sin(x * .31)) for x in np.linspace(-300, 300, 160)]
        mud = [(x, y) for x, y in q if x < -50.5] + [(-51, MUD - .5), (-51, DECK - 39), (-44, DECK - 48), (-30, DECK - 51), (30, DECK - 51), (44, DECK - 48), (51, DECK - 39), (51, MUD)] + [(x, y) for x, y in q if x > 50.5]
        p.poly(mud + [(300, -400), (-300, -400)], p.shade(0, MUD, 0, MUD - 110, [(0, '#6a5a3e'), (.3, '#3d3526'), (1, '#15130e')]))
        for k in range(60):
            x, y = -140 + (k * 71) % 280, MUD - 30 - (k * 37) % 96
            p.disc(x, y, 1 + k % 3 * .7, '#8a7650', .30)
        if light > 0:
            for a, b, c in np.random.default_rng(11).random((70, 3)):
                x, y = -21 + 42 * a, DECK - 46 + 26 * b
                p.lamp(x, y, 2.4, (1, .85, .5), light * (.7 + .3 * math.sin(f.t * 2.5 + 9 * c)))
                p.disc(x, y, .42, '#fff0c0', light)
    tanks(f, DECK - 51)
    if drops:
        rise(f, 37, DECK - 16, drops)
    with f.world() as p:
        q = [(x, .5 * math.sin(x * .3 + f.t * 2) + .3 * math.sin(x * .7 - f.t * 3)) for x in np.linspace(-200, 200, 150)]
        p.line(q, '#eafffb', .5, .85)


def rise(f, x, y0, a=1., n=6, size=1.):
    """Black drops on their way up, and the film they leave."""
    with f.world() as p:
        for k in range(n):
            u = (f.t * .30 + k / n) % 1
            y = mix(y0, 0, u)
            p.disc(x + 1.1 * math.sin(u * 9 + k), y, size * (.7 + .25 * (k % 3)), '#050405', a, edge='#e8b45a', ew=.16 * size)
        for k, tone in enumerate(RAINBOW):
            w = 22 - k * 2.6 + 1.5 * math.sin(f.t * 2 + k)
            p.line([(x - w, .15 - k * .02), (x + w * 1.3, .15 - k * .02)], tone, .75, .8 * a)


# --- from the side, in 1941 -------------------------------------------------------------
@functools.lru_cache(None)
def bow_cut():
    """The forward third of the ship, cut along the middle. Guns to the right."""
    def paint(p):
        top = lambda x: 51 + 5 * cl(x / 120) ** 2
        keel = [(-80, 0), (92, 0), (116, 6), (124, 18), (122, 34), (128, 56)]
        p.poly([(-80, 51)] + [(x, top(x)) for x in np.linspace(-80, 128, 30)] + keel[::-1], '#20272d', edge='#c3ccd4', ew=1.4)
        with p.clip([(-80, 60), (-80, 0)] + keel[1:] + [(128, 60)]):
            for y, tone in ((43, '#4a4a44'), (34, '#3d474f'), (25, '#46423a'), (16, '#39434a')):
                p.box(-80, y, 130, y + 8.2, tone)
                p.box(-80, y - .8, 130, y, '#8b96a0')
            p.box(-80, 0, 130, 15.2, '#2a2521')
            for x in range(-76, 120, 19):
                p.box(x, 16, x + .8, 51, '#6b747e')
                for y in (24, 33, 42):
                    p.lamp(x + 9, y, 8, (1, .85, .55), .34)
            for x in range(-70, 100, 19):
                for y in (34, 43):
                    for dy in (.6, 3.4):
                        p.box(x + 5, y + dy, x + 12, y + dy + 1, '#cfc4a6')
            for x in (-60, -22, 16, 73, 92):
                p.person(x + 3, 25, 5.6, '#e9edf2')
            for x0, x1 in ((-46, -14), (18, 40), (72, 94)):    # the powder rooms
                p.box(x0, 1.4, x1, 14.6, '#4a2a1c', edge='#c98a3c', ew=.5)
                for x in np.arange(x0 + 1.6, x1 - 2, 3.1):
                    for y in (2.2, 6.3, 10.4):
                        p.box(x, y, x + 2.4, y + 3.4, p.shade(x, 0, x + 2.4, 0, [(0, '#8a5a24'), (.4, '#f0c060'), (1, '#6d441a')]), r=.6)
        for n, x in enumerate((2, 56)):                          # two gun turrets, one firing over the other
            h = (66, 58)[n]
            p.box(x - 14, 1, x + 14, h, '#59626c', edge='#c3ccd4', ew=.7)
            p.box(x - 11, 1, x + 11, h, '#2c343a')
            for y in np.arange(5, h - 2, 7):
                p.box(x - 11, y, x + 11, y + .6, '#7b858f')
            p.box(x - 2.4, 2, x + 2.4, h, '#8a7a58')
            p.poly([(x - 21, h), (x + 17, h), (x + 14, h + 12), (x - 21, h + 13)], '#8f99a3', edge='#3f4750', ew=.8)
            for dy in (0,):
                p.poly([(x + 14, h + 4.4), (x + 62, h + 7.4), (x + 62, h + 9.6), (x + 14, h + 9.2)], '#6b747e', edge='#3f4750', ew=.5)
    return Art(-81, -2, 130, 82, 9, paint, grain=.04)


@functools.lru_cache(None)
def whole():
    """All of her from the side, kept simple: this one is only seen through smoke."""
    def paint(p):
        p.poly([(-300, 50), (-304, 34), (-290, 12), (-270, 0), (270, 0), (292, 14), (298, 34), (304, 58), (220, 52), (120, 50)], '#4a545d', edge='#1d2328', ew=1)
        p.box(-296, 28, 300, 31, '#2c343a')
        for x, h, s in ((194, 60, 1), (142, 68, 1), (-128, 68, -1), (-186, 60, -1)):
            p.poly([(x - 20, h), (x + 20, h), (x + 16, h + 12), (x - 16, h + 12)], '#6b757e')
            p.box(x - 13, 50, x + 13, h, '#4a545d')
            p.line([(x + s * 14, h + 6), (x + s * 62, h + 9)], '#59636c', 3.4, round_=False)
        p.box(-92, 50, 98, 68, '#5d6871')
        p.box(-60, 68, 84, 80, '#6b757e')
        p.poly([(8, 78), (32, 78), (30, 124), (10, 124)], '#59636c')
        for x in range(-90, 96, 13):
            p.disc(x, 60, 1.6, '#1d2328')
        for x in (-56,):
            for dx in (-20, 20, 0):
                p.line([(x + dx, 78), (x, 168)], '#59636c', 3)
            p.box(x - 12, 160, x + 12, 176, '#6b757e')
    return Art(-308, -2, 310, 180, 3, paint)


def fore_mast(p, lean):
    with p.at(74, 78, lean):
        for dx in (-18, 18, 0):
            p.line([(dx, 0), (0, 92)], '#59636c', 3)
        p.box(-13, 84, 13, 102, '#6b757e')
        p.box(-16, 6, 16, 26, '#6b757e')


# --- pictures -----------------------------------------------------------------------------
def sailor(p, x, y, h, tone='#eef2f6', arms=0., face=1):
    p.person(x, y, h, tone, arms=arms, face=face)
    p.disc(x, y + h * .985, h * .10, '#ffffff', squash=.42)


def draw(f):
    i = f.i
    if i in (0, 14):
        u = cl(f.t / 3.5) if i == 0 else 0
        above(f, 0, 0, 2.42 + .16 * u)
        f.bloom(.35, 205)
        if i == 0:
            f.big(0, 'STILL LEAKING', 320, 190, GOLD, 'EVERY SINGLE DAY', -.3)
    elif i == 1:
        k = f.k(1, .15, .9)
        f.view(-14 * f.k(1, 1.0, .8), 0, 2.36, 1010)
        harbor(f)
        f.art(plan_wreck(), 0, 0, a=.7 * (1 - k), tone=(.72, .98, .94))
        with f.world() as p:
            p.poly([(x * 1.02 + 12, y - 12) for x, y in PLAN], '#04222a', .4 * k)
        f.art(plan_new(), 0, 0, a=k)
        f.bloom(.3, 215)
        a = f.k(1, 1.1, .5)
        f.arrow((-78, 0), (-78, 300), GOLD, 16, a)
        f.arrow((-78, 0), (-78, -300), GOLD, 16, a)
        f.big(1, 'USS ARIZONA', 215, 150, WHITE)
        if a > 0:
            f.tag('608 FT', -78, 0, GOLD, a, 84, 'c')
    elif i in (2, 3):
        x, y, z = f.track([(2, (0, 16, 7.2)), ((2, .6), (0, 8, 9.2)), (3, (-31, -14, 21))], 1.1)
        f.view(x, y, z)
        f.sky([(-160, '#06262f'), (-1, '#1d7680'), (0, '#ffd9a0'), (50, '#e8a07a'), (150, '#5a6a9c')])
        fill = f.k(2, .7, max(1.2, f.q[3][1] - f.q[2][0] - 1.2))
        with f.world() as p:
            p.poly([(-220, 0), (-220, 18), (-150, 34), (-90, 20), (-20, 38), (60, 20), (130, 42), (220, 16), (220, 0)], '#7a5a72', .8)
            p.box(-300, -300, 300, 0, p.shade(0, 0, 0, -60, [(0, '#2a8f96', .95), (1, '#062a34')]))
            p.poly([(-300, -44), (300, -44), (300, -300), (-300, -300)], '#4a3f2c')
            shell(p, False, -33)
            p.box(-84, -20, -58, 6, '#7a4a34', edge='#c98a6a', ew=.6)          # the fuel barge
            p.box(-80, 6, -62, 16, '#c9b48a', edge='#5a4630', ew=.5)
            p.line([(-70, 16), (-68, 26), (-60, 28), (-52, 22), (-45, 18.5)], '#17181a', 2.4)
            for n in range(5):
                u = (f.t * .9 + n / 5) % 1
                j = min(3, int(u * 4))
                (ax, ay), (bx, by) = [(-70, 16), (-68, 26), (-60, 28), (-52, 22), (-45, 18.5)][j:j + 2]
                p.disc(mix(ax, bx, u * 4 - j), mix(ay, by, u * 4 - j), 1.0, '#e8b45a', fill < 1)
        tanks(f, -33, fill, edge='#e2b064')
        with f.world() as p:
            q = [(x, .5 * math.sin(x * .3 + f.t * 2)) for x in np.linspace(-200, 200, 150)]
            p.poly([(x, y) for x, y in q if x < -50.8] + [(-51, -20), (-300, -20)], '#2a8f96', .22)
            p.line([c for c in q if c[0] < -50.8], '#eafffb', .5, .8)
            p.line([c for c in q if c[0] > 50.8], '#eafffb', .5, .8)
        f.bloom(.45, 185)
        if i == 2:
            f.hud('PEARL HARBOR, HAWAII', 'DEC 1941')
        n = int(round(fill * 100)) * 10000
        if i == 3:
            f.hud('FUEL ON BOARD', f'{n:,}' + ('+' if n >= 1000000 else ''), 'GALLONS')
    elif i in (4, 5):
        t0 = f.q[5][0] + max(.7, .62 * (f.q[5][1] - f.q[5][0]))
        u = f.t - t0
        x, y, z = f.track([(4, (24, 46, 6.6)), (5, (28, 26, 8.8))], .8)
        f.view(x, y, z)
        f.shake(3 * f.k(4, 1.0, .1) * max(0, 1 - f.since(4, 1.0) * 2) + (16 * max(0, 1 - u / 1.6) if u > 0 else 0))
        f.sky([(-160, '#0a3a44'), (18, '#2a8f96'), (19, '#ffe6bc'), (80, '#a8cfe0'), (260, '#4a86b8')])
        with f.world() as p:
            p.poly([(-120, 18), (-120, 42), (-60, 62), (0, 44), (70, 70), (150, 40), (150, 18)], '#6f8fa0', .7)
            p.box(-200, -200, 200, 18, p.shade(0, 18, 0, -40, [(0, '#2a8f96'), (1, '#083039')]))
        f.art(bow_cut(), 0, -14)
        fall = f.since(4, .25)
        bx = 29.4
        end = mix(150, 26, cl(fall / .95) ** 1.5) if i == 4 else mix(26, -6, ss(cl((f.t - f.q[5][0]) / max(.3, t0 - f.q[5][0]))))
        with f.world() as p:
            for y in (37, 28.6, 19.4, 10.4, 1.4):                 # holes it leaves behind
                if end < y:
                    p.poly([(bx - 3, y + 1.6), (bx - 1.2, y - 2.2), (bx + 1.4, y - 2.6), (bx + 3.2, y + 1.6)], '#0c1013')
            if u < 0:
                p.line([(bx, end + 8), (bx, end + (46 if i == 4 else 22))], '#ffe8b0', 1.8, .55)
                with p.at(bx, end):
                    p.poly([(-2.2, 9), (2.2, 9), (2.6, 2), (0, -3.6), (-2.6, 2)], '#1a1d20', edge='#ffcf6a', ew=.5)
                    p.poly([(-3.6, 14), (3.6, 14), (2, 9), (-2, 9)], '#3a4046')
        if i == 5:
            with f.world() as p:
                k = .35 + .25 * math.sin(f.t * 14)
                for x0, x1 in ((-46, -14), (18, 40), (72, 94)):
                    p.box(x0, -12.6, x1, .6, (1, .5, .1), k * f.k(5, 0, .3))
        if u > 0:
            for n, (x, s) in enumerate(((29, 1.), (-28, .8), (82, .7))):
                f.fire(x, -10, 46, 120 * min(1, .4 + u), 60 * s, 30 * s, min(1, u * 5), seed=n + 3)
            f.fire(24, 30, 60, 170, 120, 44, min(1, u * 4), seed=9)
            f.puffs(24, 70, 40, 140, 110, 26, '#1d1614', .7 * min(1, u * 3), .5, seed=5)
            f.burst(28, 20, t0, 110, 170, '#ffc46a', 1.5, 1.8, seed=3)
            f.burst(28, 20, t0, 60, 130, '#15181b', 3.2, 2.0, seed=8)
            f.veil('#fff2d8', .95 * max(0, 1 - u * 3.2))
        f.bloom(.55, 180)
        f.big(4, 'ONE BOMB', 300, 190, RED, delay=.5)
        f.big(5, 'GUNPOWDER', 300, 180, RED, delay=.15)
    elif i == 6:
        n = max(.5, f.q[6][1] - f.q[6][0])
        u = f.since(6)
        d = 2.5 * cl((u - .32 * n) / (.62 * n))                    # days since the attack
        f.view(20, 132, 1.66, 930)
        light = .5 + .5 * math.cos(2 * math.pi * (d - .1))
        m2 = lambda a, b: tuple(mix(int(a[k:k + 2], 16), int(b[k:k + 2], 16), light) / 255 for k in (1, 3, 5))
        f.sky([(-400, '#06181e'), (-1, m2('#0a2a34', '#2a7f88')), (0, m2('#6a3a34', '#ffe0b0')), (180, m2('#161c34', '#9cc4d4')), (700, m2('#070a18', '#4a80a8'))], .8 * (1 - light))
        with f.world() as p:
            p.poly([(-420, 0), (-420, 60), (-300, 110), (-180, 70), (-40, 128), (120, 76), (260, 140), (420, 70), (420, 0)], m2('#0e1a24', '#5a7f8c'))
        sink = -34 * ss(u / (.34 * n))
        f.puffs(90, 120, 70, 760, 150, 92, '#14100f', .82, .22, drift=-170, seed=4)
        f.art(whole(), 0, sink - 20, 1.6 * ss(u / 1.2), tone=(.62 + .3 * light, .58 + .3 * light, .56 + .32 * light))
        with f.world() as p:
            with p.at(0, sink - 20):
                fore_mast(p, -26 * ss((u - .3) / 1.1))
        for k, (x, s) in enumerate(((150, 1.2), (90, 1.4), (30, 1.0), (-40, .7), (190, .8))):
            f.fire(x, 14 + sink * .4, 26, 190 * s, 70, 46 * s, .95, seed=k + 1)
        with f.world() as p:
            q = [(x, 3 * math.sin(x * .05 + f.t * 1.6) + 1.4 * math.sin(x * .13 - f.t * 2)) for x in np.linspace(-420, 420, 140)]
            p.poly(q + [(420, -700), (-420, -700)], p.shade(0, 0, 0, -330, [(0, m2('#123a44', '#2a7f88'), .96), (1, '#04141a')]))
            for k in range(26):
                x = -30 + 220 * math.sin(k * 7.1)
                p.disc(x, -14 - k * 9, 30 + k % 5 * 8, (1, .5, .16), .12 + .05 * math.sin(f.t * 6 + k), squash=.10)
            p.line(q, '#ffe2c0', 1.2, .6)
        f.bloom(.6, 180)
        f.hud('THE FIRE BURNS', f'{d:.1f} DAYS', colour=(1, .6, .25))
    elif i == 7:
        f.view(0, 0, 2.42, 1010)
        harbor(f, .34)
        f.art(plan_wreck(), 0, 0, a=.34, tone=(.5, .7, .8))
        r, k, late = np.random.default_rng(9), f.k(7, .1, 1.1), f.k(7, .52 * (f.q[7][1] - f.q[7][0]), .8)
        with f.world() as p:
            put = 0
            for a, b, c in r.random((3000, 3)):
                y = -290 + 580 * b
                x = (2 * a - 1) * half(y) * .92
                if half(y) < 6:
                    continue
                put += 1
                if put > 1177:
                    break
                away = put > 905
                if put / 1177 > k:
                    continue
                if away:
                    x += (60 + 90 * c) * (1 if x > 0 else -1) * late
                    y += 40 * late * c
                s = .8 + .2 * math.sin(f.t * 3 + 20 * c)
                p.disc(x, y, 2.7, (1, .72, .3), .34 * s * (1 - .75 * late * away))
                p.disc(x, y, 1.25, '#fff2cc', s * (1 - .8 * late * away))
        f.bloom(.6, 160)
        f.big(7, '1,177', 330, 230, WHITE)
        f.big(7, 'OVER 900 STILL INSIDE', 480, 96, GOLD, delay=.52 * (f.q[7][1] - f.q[7][0]))
    elif i in (8, 9):
        x, y, z = f.track([(8, (0, -8, 5.5)), ((8, .3), (0, -26, 8.9)), (9, (-32, -40, 25))], 1.2)
        f.view(x, y, z)
        section(f, drops=1)
        g = f.k(8, .55 * (f.q[8][1] - f.q[8][0]), .3)
        with f.world() as p:
            with p.at(0, DECK - 51):
                for n, (s, x0, x1, y0, y1) in enumerate(TANKS):
                    a, b = sorted((s * x0, s * x1))
                    p.box(a, y0, b, y1, None, g, edge='#ffc65a', ew=.7 + .25 * math.sin(f.t * 5 + n))
        f.bloom(.4, 190)
        f.big(8, 'NEVER BURNED', 300, 165, GOLD, delay=.5 * (f.q[8][1] - f.q[8][0]))
        f.big(9, '500,000 GALLONS', 300, 165, GOLD, 'STILL IN THE TANKS')
    elif i == 10:
        f.view(37, -12.4, 24)
        section(f, bridge=False, drops=0)
        with f.world() as p:                                     # the hole they come out of
            p.poly([(35.4, DECK - 15), (36.4, DECK - 13.6), (37.6, DECK - 14.4), (38.6, DECK - 13.4), (39, DECK - 16), (37, DECK - 16.6)], '#050405', edge='#e8b45a', ew=.3)
        rise(f, 37, DECK - 15, 1., 7, 1.15)
        f.bloom(.35, 200)
        k0 = .42 * (f.q[10][1] - f.q[10][0])
        with f.world() as p:
            for n in range(9):
                k = eo(cl((f.since(10, k0) - n * .09) / .22))
                with p.at(37 + (n - 4) * 4.5, 4.0):
                    p.box(-1.6, 0, 1.6, 5.2, '#f4fbfc', .42, edge='#ffffff', ew=.22, r=.7)
                    p.box(-.7, 5.2, .7, 6.6, '#f4fbfc', .5, edge='#ffffff', ew=.2)
                    if k > 0:
                        p.box(-1.35, .25, 1.35, .25 + 4.05 * k, '#0b090a', r=.5)
                        p.line([(-1.2, .25 + 4.05 * k), (1.2, .25 + 4.05 * k)], '#e8b45a', .22)
        f.big(10, 'UP TO 9 QUARTS', 290, 150, GOLD, 'EVERY DAY', k0)
    elif i == 11:
        n = f.q[11][1] - f.q[11][0]
        late = f.k(11, .55 * n, .35)
        f.view(0, -14 - 4 * late, mix(6.0, 7.2, late))
        section(f, DUSK, drops=1, light=.95 * late)
        k = f.k(11, .15, .5)
        back = 1 - f.k(11, .62 * n, .5)
        with f.world() as p:                                     # a pump boat that is not going to work here
            with p.at(mix(150, 70, k) + 90 * (1 - back), -1):
                p.poly([(-15, 6), (17, 6), (13, -3), (-13, -3)], '#c8402e', edge='#3a1410', ew=.6)
                p.box(-4, 6, 9, 14, '#e9edf2', edge='#5a6870', ew=.5)
                p.box(-1, 9, 6, 12.4, '#31474e')
                if back > .3:
                    p.line([(-10, 6), (-18, 3), (-24, -14), (mix(-24, -33, k), -14 - 12 * k)], '#17181a', 1.7)
        f.bloom(.5, 180)
        if k >= 1 and back > 0:
            f.label('X', 38, -36, 260, RED, late * back)
        if late <= 0:
            f.big(11, 'PUMP IT OUT?', 280, 160, WHITE)
        else:
            f.big(11, 'A GRAVE', 280, 200, GOLD, delay=.55 * n)
    elif i == 12:
        f.view(0, 30, 6.4)
        f.sky([(-160, '#04141b'), (-31, '#14505c'), (-30, '#ffae6a'), (40, '#c06a6c'), (160, '#2a305c')], .25)
        salute = f.k(12, .62 * (f.q[12][1] - f.q[12][0]), .35)
        with f.world() as p:
            p.lamp(0, -20, 130, (1, .75, .45), .6)
            p.poly([(-120, -30), (-120, -14), (-70, 2), (-20, -12), (40, 6), (120, -14), (120, -30)], '#5a3f58', .85)
            for k in range(24):
                p.line([(-90 + (k * 47) % 180, -33 - k % 9 * 3), (-80 + (k * 47) % 180, -33 - k % 9 * 3)], '#ffd2a0', .5, .5)
            for row in range(3):                                 # three white steps, fifteen men on each
                y = -20 + row * 24
                p.box(-90, y - 5, 90, y, p.shade(0, y, 0, y - 5, [(0, '#ffffff'), (1, '#a9b5ba')]))
                p.box(-90, y - 6, 90, y - 5, '#3a2a40', .5)
                for n in range(15):
                    k = f.k(12, .05 + .022 * (n + 15 * (2 - row)), .2)
                    if k > 0:
                        x = -73.5 + n * 10.5
                        sailor(p, x, y, 19.4 * k, '#f2f5f8' if (n + row) % 2 else '#dbe3ea', 0)
                        if salute > 0:
                            p.line([(x + 1.2, y + 14.8), (x + 5.0, y + mix(10, 15.6, salute)), (x + 1.8, y + mix(7, 18.2, salute))], '#ffffff', 1.5)
        f.bloom(.45, 200)
        f.big(12, '45 SURVIVORS', 300, 170, GOLD)
    else:
        f.view(0, -45, 15.2, 930)
        u = cl(f.since(13) / max(1, f.q[13][1] - f.q[13][0]))
        f.sky([(-200, '#020b10'), (-50, '#06303a'), (-8, '#1d7f88'), (16, '#2a9aa0')])
        with f.world() as p:
            for k in range(5):
                x = -34 + k * 15 + 3 * math.sin(f.t * .6 + k)
                p.poly([(x, 30), (x + 7, 30), (x - 6, -70), (x - 22, -70)], '#dffff6', .10)
            p.box(-60, -200, 60, -30, '#241f17')
            for s in (-1, 1):                                      # the ship on both sides of the round well
                a, b = sorted((s * 17, s * 60))
                p.box(a, -31, b, -26, '#8a7a4a', edge='#c9b87e', ew=.4)
                for y in (-40, -50, -60, -70):
                    p.box(a, y, b, y + 1, '#6a5c38')
                p.box(a, -100, b, -31, '#141b1c', .75)
                a, b = sorted((s * 14.4, s * 17.4))
                p.box(a, -75, b, -19, p.shade(a, 0, b, 0, [(0, '#a8935a'), (1, '#5c5030')]), edge='#d8c88e', ew=.3)
            p.box(-14.4, -75, 14.4, -19, p.shade(0, -19, 0, -75, [(0, '#0d3a44'), (1, '#071418')]))
            for y in range(-70, -22, 6):
                p.line([(-14.4, y), (14.4, y)], '#2b5a60', .16, .7)
            p.box(-60, -78, 60, -73, '#8a7a4a')
            p.box(-60, -130, 60, -78, '#0c1213')
            for n in range(9):                                     # urns already there
                x = -11.4 + n * 2.85
                p.lamp(x, -70.6, 3.2, (1, .82, .45), .55 + .12 * math.sin(f.t * 2.4 + n))
                urn(p, x, -73, 1.0)
        y = mix(-18, -58, ss(u))
        with f.world() as p:
            p.lamp(1.6, y + 1.4, 12, (1, .85, .5), .75)
            with p.at(-3.6, y + 3.2, -28):
                diver(p, f.t)
            urn(p, 1.8, y, 1.5)
        with f.world() as p:
            for n in range(12):
                k = (f.t * .5 + n / 12) % 1
                p.disc(-5 + 1.4 * math.sin(k * 8 + n), y + 7 + 40 * k, .22 + .5 * k, None, 1 - k, edge='#dffcff', ew=.14)
        f.bloom(.6, 170)
        f.big(13, 'BACK ON BOARD', 300, 160, GOLD, delay=.2)


def urn(p, x, y, s):
    with p.at(x, y, scale=s):
        p.poly([(-.55, 0), (.55, 0), (.95, 1.1), (.8, 1.9), (.45, 2.2), (-.45, 2.2), (-.8, 1.9), (-.95, 1.1)], p.shade(-1, 0, 1, 0, [(0, '#8a5a1c'), (.4, '#ffe08a'), (1, '#7a4c14')]))
        p.box(-.5, 2.2, .5, 2.6, '#c98f34')


def diver(p, t):
    k = math.sin(t * 5)
    p.line([(-.6, 1.2), (-4.4, 2.0 + .5 * k)], '#15242c', 1.0)
    p.line([(-.6, 1.0), (-4.4, .6 - .5 * k)], '#1d3038', 1.0)
    p.poly([(-4.2, 2.4 + .5 * k), (-4.4, 1.6 + .5 * k), (-7.2, 2.0 + 1.0 * k)], '#e2b04a')
    p.poly([(-4.2, 1.0 - .5 * k), (-4.4, .2 - .5 * k), (-7.2, .5 - 1.0 * k)], '#e2b04a')
    p.line([(-.4, 1.1), (2.6, 1.1)], '#1d3038', 1.7)
    p.box(-.8, 1.9, 2.0, 3.0, '#d8dde0', r=.5)
    p.disc(3.7, 1.3, .85, '#1d3038')
    p.box(3.9, .8, 4.6, 1.6, '#8fd6e6', r=.2)
    p.line([(2.4, .8), (4.2, -1.0), (5.4, -.6)], '#1d3038', .75)


def cover(f):
    f.t = 1.3
    above(f, 8, -6, 2.9, 1070)
    f.bloom(.35, 205)
    f.s.text('LEAKING OIL', 540, 355, 200, WHITE, outline=.07, fit=960)
    f.s.text('SINCE 1941', 540, 1715, 230, GOLD, outline=.07, fit=960)


def sound(m):
    n = lambda k: m.q[k][1] - m.q[k][0]
    m.score('night', 0, m.at(2), .5)
    m.score('machine', m.at(2), m.at(5), .8)
    m.score('fire', m.at(6), m.at(7), .8)
    m.score('night', m.at(7), m.at(8), 0)
    m.score('space', m.at(8), m.at(12), .5)
    m.score('night', m.at(12), m.seconds, .2)
    m.fx(m.rush(m.at(1), 200, 1600), 0, .4)
    for k in range(3):
        m.fx(m.ping(86 - 5 * k, .5), .25 + .55 * k, .4, k / 2 - .5)
    m.fx(m.whoosh(1.1), m.at(1), .5)
    m.fx(m.horn(2.0, 82), m.at(1) + .5, .5)
    m.fx(m.rush(m.at(4) - m.at(2) - .7, 200, 1100), m.at(2) + .7, .35)
    m.fx(m.clank(190), m.at(2) + .5, .4)
    m.fx(m.ping(76, 1.4), m.at(3) + n(3) * .7, .4)
    m.fx(m.whoosh(1.0, 500, 4200, False), m.at(4) + .25, .7)
    for k in range(3):
        m.fx(m.crack(), m.at(4) + 1.1 + .16 * k, .5)
    boom = m.at(5) + max(.7, .62 * n(5))
    m.fx(m.heart(), m.at(5), .8)
    m.fx(m.explosion(4.2), boom, 1.6)
    m.fx(m.crack(), boom, 1.0)
    m.fx(m.explosion(3), boom + .5, .8)
    m.fx(m.flames(m.at(7) - m.at(6) + .4), m.at(6) - .1, .7)
    m.fx(m.groan(2.8, 74, 40), m.at(6) + .1, 1.2)
    m.fx(m.bell(3.2, 294), m.at(7) + .1, .5)
    m.fx(m.bell(3.2, 247), m.at(7) + .55 * n(7), .4)
    m.fx(m.whoosh(1.3, 160, 2000, False), m.at(8) + .1, .5)
    m.fx(m.boom(1.8, 38), m.at(8) + .5 * n(8), .9)
    m.fx(m.boom(1.8, 34), m.at(9) + .1, .8)
    for k in range(4):
        m.fx(m.ping(88 - 3 * k, .4), m.at(10) + .1 + .32 * k, .35, k / 2 - .7)
    for k in range(9):
        m.fx(m.knock(240 + 22 * k), m.at(10) + .42 * n(10) + .09 * k, .3, k / 4 - 1)
    m.fx(m.rumble(1.2, 120), m.at(11), .7)
    m.fx(m.bell(3, 262), m.at(11) + .55 * n(11), .55)
    for k in range(3):
        m.fx(m.knock(120), m.at(12) + .15 + .3 * k, .6)
    m.fx(m.bell(3, 330), m.at(12) + .62 * n(12), .4)
    m.fx(m.rush(2.4, 300, 1500), m.at(13), .25)
    m.fx(m.ping(69, 2.4), m.at(13) + .75 * n(13), .4)
