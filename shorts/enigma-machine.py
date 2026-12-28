"""The Enigma machine and the letter it could never hide. Units are inches, seen from above, front edge at y = 0.

The wheels are wired like the real wheels I, II and III with reflector B, so every lamp that lights up here is the lamp that would have lit up then.
"""
import functools
import math

import numpy as np

from studio.cut import GOLD, GREEN, RED, SKY, WHITE, Art, cl, col, eo, mix, ss

ID = 'enigma-machine'
TOPIC = 'Enigma machine'
TITLE = 'The Tiny Flaw That Broke the Enigma Machine'
ABOUT = ('Enigma scrambled German messages in World War II with 159 quintillion possible settings. But one part, the reflector, meant that no letter could ever become itself, '
         'and codebreakers used that. The wiring in this cutaway is the real wiring, the layout is simplified, and the coded message is our own example.')
TAGS = ['Enigma', 'World War II', 'Alan Turing', 'Bletchley Park', 'How It Works']
SOURCES = [
    ('Three wheels, a reversing wheel, plugboard, lamps, about 159 quintillion daily settings, a letter never encodes to itself', 'https://www.pbs.org/wgbh/nova/article/how-enigma-works'),
    ('158,962,555,217,826,360,000 keys, the reflector as the weak point, messages read within minutes, hundreds of machines',
     'https://www.dpma.de/english/our_office/publications/milestones/computerpioneers/enigma/index.html'),
    ('A weather report every day, letters never coded as themselves, war ended about two years earlier', 'https://www.mub.eps.manchester.ac.uk/science-engineering/?p=1380'),
    ('Guessed words such as "wetter vorhersage" were set up on the Bombe', 'https://www.tnmoc.org/bh-16-menus-and-cribs'),
    ('Seen by the Germans as nearly unbreakable', 'https://cia.gov/legacy/museum/artifact/enigma-machine'),
    ('Germans considered it unbreakable, daily weather reports gave the codebreakers a pattern',
     'https://www.accuweather.com/en/weather-news/how-british-cryptanalysts-solved-the-unbreakable-german-enigma-code-shortening-world-war-ii/329348'),
]
LINES = [
    ('*One tiny flaw* in this machine|helped end *World War Two.*', None, .30),
    ('This is *Enigma.* Press a key...|and a *different* letter lights up.', None, .28),
    ('Look inside. The current runs|through *three wheels...*', None, .20),
    ('hits a *mirror...*|and comes all the way *back.*', None, .28),
    ('With every key, a wheel *turns.*|So the code *changes.*', None, .28),
    ('Press *A* five times.|You get *B, D, Z, G, O.*', None, .30),
    ('There were *159 quintillion*|ways to set it up.', 'There were one hundred fifty-nine quintillion ways to set it up.', .28),
    ('The Germans were sure|nobody could *break* it.', None, .30),
    ('But that mirror had a *price.*|No letter could ever become *itself.*', None, .30),
    ('And every day, the Germans sent|a *weather report.*', None, .28),
    ("So slide the word *weather*|along the secret message.", None, .28),
    ('Wherever a letter *matches,*|it *cannot* be there.', None, .28),
    ('Giant machines|tested *what was left.*', None, .28),
    ('In the end, messages were read|within *minutes.*', None, .30),
    ('It all came down to...', None, .08),
]
AZ = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
WHEELS = ('EKMFLGDQVZNTOWYHXUSPAIBRCJ', 'AJDKSIRUXBLHWTMCQGZNPYFVOE', 'BDFHJLCPRTXVZNYEIWGAKMUSQO')      # left, middle, right
MIRROR = 'YRUHQSLDPXNGOKMIEBFZCWVJAT'
PLUGS = list(zip('CEFHIJKLMN', 'PQRSTUVWXY'))
KEYS = {c: ((k - (len(row) - 1) / 2) * 1.13, 5.95 - n * .98) for n, row in enumerate(('QWERTZUIO', 'ASDFGHJK', 'PYXCVBNML')) for k, c in enumerate(row)}
LAMPS = {c: (x, y + 3.62) for c, (x, y) in KEYS.items()}
WX = ((-2.25, -.55), (-.05, 1.65), (2.15, 3.85))                       # left and right face of each wheel
ENTRY, BACK = 4.25, -2.62
CIPHER, CRIB = 'WPCUTQNKRKFM', 'WETTER'                                # our own message, coded with wheels at D, P, Z


def row(r):
    return 15.05 - (r % 26) * .158


def step(p):
    a, b, c = p
    if AZ[b] == 'E':
        a, b = a + 1, b + 1
    elif AZ[c] == 'V':
        b += 1
    return a % 26, b % 26, (c + 1) % 26


def trace(key, pos):
    """The current's way through the wheels: contact rows on the way in and out, and the lamp."""
    x, there, back = AZ.index(key), [], []
    for n in (2, 1, 0):
        y = (AZ.index(WHEELS[n][(x + pos[n]) % 26]) - pos[n]) % 26
        there.append((x, y))
        x = y
    m = AZ.index(MIRROR[x])
    turn, x = (x, m), m
    for n in (0, 1, 2):
        y = (WHEELS[n].index(AZ[(x + pos[n]) % 26]) - pos[n]) % 26
        back.append((x, y))
        x = y
    return there, turn, back, AZ[x]


def presses(n):
    """Wheel positions after 1..n keys, starting at A A A."""
    p, out = (0, 0, 0), []
    for _ in range(n):
        p = step(p)
        out.append(p)
    return out


def words(p, text, x, y, size, tone='#ffffff', a=1.):
    p.c.save()
    p.c.translate(x, y)
    p.c.scale(1, -1)
    p.c.select_font_face('Anton')
    p.c.set_font_size(size)
    e = p.c.text_extents(text)
    p.c.set_source_rgba(*col(tone, a))
    p.c.move_to(-e[4] / 2, size * .36)
    p.c.show_text(text)
    p.c.restore()


@functools.lru_cache(None)
def body():
    def paint(p):
        wood = p.shade(-6, 0, 6, 0, [(0, '#5a3218'), (.3, '#a8693a'), (.7, '#8a5229'), (1, '#4a2812')])
        p.box(-6, -1, 6, 16.6, wood, r=.35)
        r = np.random.default_rng(3)
        for a, b, c in r.random((70, 3)):
            x = -5.9 + 11.8 * a
            p.line([(x, -1 + 17.6 * b), (x + .1 * (c - .5), -1 + 17.6 * b + 2.6 * c)], '#3a1e0c', .04, .5)
        p.box(-5.45, -.45, 5.45, 16.1, '#16181c', r=.15)
        p.box(-5.35, 3.35, 5.35, 6.75, p.shade(0, 6.7, 0, 3.4, [(0, '#33373f'), (1, '#1e2126')]), edge='#4d535e', ew=.05)
        p.box(-5.35, 6.95, 5.35, 10.45, p.shade(0, 10.4, 0, 7, [(0, '#2a2d34'), (1, '#1a1c21')]), edge='#4d535e', ew=.05)
        p.box(-5.35, 10.65, 5.35, 15.95, '#0d0f13', edge='#4d535e', ew=.05)
        p.box(-5.35, -.35, 5.35, 2.75, p.shade(0, 2.7, 0, -.3, [(0, '#3a2a20'), (1, '#1f1712')]), edge='#6a4a30', ew=.05)
        for c, (x, y) in LAMPS.items():
            p.disc(x, y, .43, '#0c0d10', edge='#6b7280', ew=.05)
            words(p, c, x, y, .46, '#59606c')
        for c, (x, y) in KEYS.items():
            p.disc(x, y - .06, .47, '#050608', .7)
        for k, c in enumerate(AZ):                                     # plugboard
            x, y = -4.75 + (k % 13) * .79, (2.05 if k < 13 else .75)
            p.disc(x, y, .20, '#0a0a0c', edge='#b98a4a', ew=.05)
            words(p, c, x, y + .42, .30, '#d9c7a4')
        for n, (a, b) in enumerate(PLUGS):
            (x0, y0), (x1, y1) = (((-4.75 + (AZ.index(c) % 13) * .79), (2.05 if AZ.index(c) < 13 else .75)) for c in (a, b))
            pts = [(mix(x0, x1, k), mix(y0, y1, k) - .55 * math.sin(math.pi * k)) for k in np.linspace(0, 1, 16)]
            p.line(pts, '#0a0808', .15)
            p.line(pts, ['#7d2f28', '#3a3a40', '#6a5a30'][n % 3], .09)
            p.disc(x0, y0, .17, '#8f949c')
            p.disc(x1, y1, .17, '#8f949c')
    return Art(-6.1, -1.1, 6.1, 16.7, 88, paint, grain=.04)


@functools.lru_cache(None)
def lid():
    """The metal cover over the wheels."""
    def paint(p):
        p.box(-5.35, 10.65, 5.35, 15.95, p.shade(-5, 15, 5, 11, [(0, '#5a606a'), (.4, '#3a3f47'), (1, '#24272d')]), edge='#7c8490', ew=.06, r=.12)
        for x0, x1 in WX:
            p.box(x0 + .1, 11.6, x0 + .62, 15.0, '#08090b', r=.12)
            for y in np.arange(11.75, 14.95, .2):
                p.line([(x0 + .16, y), (x0 + .56, y)], '#b9c0ca', .07)
            p.box(x0 + .85, 13.0, x0 + 1.5, 13.7, '#08090b', edge='#9aa2ae', ew=.05, r=.08)
        for x in (-5, 5):
            for y in (11, 15.6):
                p.disc(x, y, .14, '#aeb5c0')
    return Art(-5.45, 10.6, 5.45, 16, 88, paint, grain=.05)


def wheels(p, pos, bright=1.):
    """The three wheels cut open, at any (also half-turned) position, and the mirror."""
    for n, (x0, x1) in enumerate(WX):
        s = pos[n]
        p.box(x0, 10.95, x1, 15.2, p.shade(0, 15.2, 0, 10.95, [(0, '#191c22'), (.5, '#3b414c'), (1, '#15171c')]), edge='#8f97a5', ew=.05)
        for c in range(26):
            a, b = (c - s) % 26, (AZ.index(WHEELS[n][c]) - s) % 26
            tone = ('#c98a4c', '#b87440', '#d9a05c')[c % 3]
            p.line([(x1 - .10, row(a)), (x1 - .36, row(a)), (x0 + .36, row(b)), (x0 + .10, row(b))], tone, .036, .50 * bright)
            p.disc(x1 - .06, row(a), .05, '#e8c48a', .8)
            p.disc(x0 + .06, row(b), .05, '#e8c48a', .8)
        p.box(x0 - .30, 10.75, x0 - .04, 15.4, p.shade(0, 15.4, 0, 10.75, [(0, '#4a4f59'), (.5, '#d5dbe3'), (1, '#3a3f48')]))           # thumb ring
        for k in range(27):
            y = 10.8 + ((k + s) % 27) * .17
            p.line([(x0 - .30, y), (x0 - .04, y)], '#2b2e35', .05)
        p.box((x0 + x1) / 2 - .33, 15.28, (x0 + x1) / 2 + .33, 15.88, '#f2ead6', edge='#2b2e35', ew=.05, r=.06)
        words(p, AZ[int(round(s)) % 26], (x0 + x1) / 2, 15.58, .5, '#15171c')
    p.box(-4.75, 10.95, BACK + .06, 15.2, '#23262d', edge='#8f97a5', ew=.05, r=.1)                   # the mirror
    for a in range(26):
        b = AZ.index(MIRROR[a])
        if a < b:
            p.line(bend(a, b), '#8fb8cc', .036, .55 * bright)
    p.box(ENTRY - .05, 10.95, ENTRY + .22, 15.2, '#3a3f48', edge='#8f97a5', ew=.04)
    for a in range(26):
        p.disc(ENTRY, row(a), .05, '#e8c48a', .8)


def bend(a, b):
    y0, y1 = row(a), row(b)
    deep = .45 + 1.4 * abs(b - a) / 26
    return [(BACK, y0)] + [(BACK - deep * math.sin(math.pi * k) ** .6, mix(y0, y1, .5 - .5 * math.cos(math.pi * k))) for k in np.linspace(.03, .97, 20)] + [(BACK, y1)]


def ways(key, pos):
    """Polylines of the current: in through the wheels, round the mirror, and out to the lamp."""
    there, turn, back, lamp = trace(key, pos)
    kx, ky = KEYS[key]
    a = [(kx, ky), (kx, 6.85), (5.12, 6.85), (5.12, row(there[0][0])), (ENTRY, row(there[0][0]))]
    for n, (r0, r1) in zip((2, 1, 0), there):
        x0, x1 = WX[n]
        a += [(x1 - .36, row(r0)), (x0 + .36, row(r1)), (x0 - .04, row(r1))]
    a.append((BACK, row(turn[0])))
    m = bend(*turn)
    b = [(BACK, row(turn[1]))]
    for n, (r0, r1) in zip((0, 1, 2), back):
        x0, x1 = WX[n]
        b += [(x0 + .36, row(r0)), (x1 - .36, row(r1)), (x1 + .04, row(r1))]
    lx, ly = LAMPS[lamp]
    b += [(ENTRY, row(back[-1][1])), (4.82, row(back[-1][1])), (4.82, 10.55), (lx, 10.55), (lx, ly)]
    return a, m, b, lamp


def part(pts, k):
    """The first share k of a polyline."""
    if k >= 1:
        return pts
    d = [math.dist(a, b) for a, b in zip(pts, pts[1:])]
    left, out = k * sum(d), [pts[0]]
    for a, b, n in zip(pts, pts[1:], d):
        if left <= n:
            q = left / max(n, 1e-6)
            return out + [(mix(a[0], b[0], q), mix(a[1], b[1], q))]
        out.append(b)
        left -= n
    return out


def current(f, key, pos, k=(1., 1., 1.), a=1.):
    """Draw the live current. k: how far it has come on each of the three stretches."""
    ins, mid, out, lamp = ways(key, pos)
    with f.world() as p:
        for pts, q, tone in ((ins, k[0], GOLD), (mid, k[1], RED), (out, k[2], (.55, .88, 1))):
            if q > 0:
                now = part(pts, q)
                p.line(now, tone, .30, .22 * a)
                p.line(now, tone, .11, a)
                p.line(now, '#ffffff', .04, a)
                if q < 1:
                    p.disc(*now[-1], .16, '#ffffff', a)
        for n in range(16):                                            # sparks that keep running
            u = (f.t * .55 + n / 16) % 1
            whole = ins + mid + out
            if min(k) >= 1:
                p.disc(*part(whole, u)[-1], .085, '#ffffff', .9 * a)
    return lamp


def keyboard(p, down=None, k=1.):
    for c, (x, y) in KEYS.items():
        q = .85 if c == down and k > 0 else 1
        p.disc(x, y, .45 * q, '#0f1114', edge='#d9dee6' if c != down else GOLD, ew=.07)
        words(p, c, x, y, .48 * q, '#f4f6fa' if c != down else GOLD)


def lamp_on(p, c, k=1.):
    x, y = LAMPS[c]
    p.lamp(x, y, 1.9, (1, .78, .36), .8 * k)
    p.disc(x, y, .43, '#ffdf8a', k, edge='#fff6d8', ew=.06)
    words(p, c, x, y, .50, '#2a1a08', k)


def finger(p, x, y, k):
    """A plain hand coming in from below."""
    y -= .35 + 2.2 * (1 - k)
    p.line([(x + .1, y), (x + .75, y - 3.1)], '#5f3d2c', 1.02)
    p.line([(x + .1, y), (x + .75, y - 3.1)], '#d9a583', .92)
    p.line([(x + 1.0, y - 3.4), (x + 2.3, y - 6.4)], '#d9a583', 2.4)
    for n in range(3):
        p.line([(x + 1.15 + n * .62, y - 2.7 - .1 * n), (x + 1.35 + n * .5, y - 3.9)], '#c48f6d', .74)
    p.line([(x + 2.4, y - 6.4), (x + 4.4, y - 11)], '#4a5247', 3.5)
    p.disc(x + .06, y + .10, .26, '#f0c6aa')


def room(f):
    f.sky([(-8, '#0a0c10'), (4, '#141a22'), (18, '#1c2530'), (30, '#0b0e13')])
    with f.world() as p:
        p.lamp(0, 9, 17, (.95, .66, .34), .30)


def full(f, z, x=0., gap=3.05):
    """Look at the machine so that the captions fall into the gap at height `gap`."""
    f.view(x, gap + 455 / z, z)


def machine(f, pos, down=None, opened=1.):
    f.art(body(), 0, 0)
    with f.world() as p:
        wheels(p, pos)
        keyboard(p, down)
    if opened < 1:
        f.art(lid(), 0, 0, keep=(None, mix(5.6, -5.6, opened)))


def tile(p, x, y, w, c, tone='#f2ead6', ink='#1a1c21', k=1., edge='#0c0d10'):
    if k <= 0:
        return
    p.box(x - w * .44 * k, y - w * .52 * k, x + w * .44 * k, y + w * .52 * k, tone, edge=edge, ew=w * .05, r=w * .10)
    words(p, c, x, y, w * .78 * k, ink)


def table(f):
    """Dark desk for the paper scenes; here one unit is a tenth of the picture's width."""
    f.sky([(-10, '#0c0a0a'), (0, '#2a1f18'), (10, '#17110e')])
    with f.world() as p:
        for n in range(9):
            p.line([(-6, -9 + n * 2.3), (6, -9 + n * 2.3 + .2)], '#120c09', .08, .8)
        p.lamp(0, 2, 9, (1, .74, .42), .42)


def slide(f):
    """How far the guessed word has been moved, and since when it rests there."""
    a, b = f.q[10][0] + 1.0, f.q[11][1] - .35
    stops = [0, 1, 2, 3, 5]
    each = (b - a) / len(stops)
    n = int(cl((f.t - a) / each, 0, len(stops) - 1))
    u = f.t - a - n * each
    now = stops[n] if n == 0 else mix(stops[n - 1], stops[n], ss(u / .22))
    return now, stops[n], u


def draw(f):
    i = f.i
    first = presses(1)[0]
    if i in (0, 14):
        full(f, 73 + (2.5 * cl(f.t / 3) if i == 0 else 0))
        room(f)
        machine(f, first, 'A')
        lamp = current(f, 'A', first)
        with f.world() as p:
            lamp_on(p, lamp, .85 + .15 * math.sin(f.t * 9))
        f.bloom(.7, 165)
        with f.world() as p:
            p.box(-5.0, 10.75, -2.42, 15.45, None, .75 + .25 * math.sin(f.t * 7), edge=RED, ew=.17, r=.3)
        if i == 0:
            f.big(0, 'ONE TINY FLAW', 240, 165, RED, delay=-.3)
            f.big(0, 'HELPED END A WAR', 362, 112, WHITE, delay=-.3)
    elif i == 1:
        u = f.since(1)
        hit = 1.35
        full(f, mix(76, 97, ss(u / 1.5)))
        room(f)
        on = u > hit
        machine(f, first if on else (0, 0, 0), 'A' if on else None, 0)
        with f.world() as p:
            if on:
                lamp_on(p, 'B', cl((u - hit) / .12))
            finger(p, *KEYS['A'], ss((u - hit + .35) / .32))
        f.bloom(.6, 170)
        k = cl((u - hit) / .2)
        f.tag('YOU PRESS A', 0, 12.35, WHITE, k, 62, 'c')
        f.tag('IT LIGHTS B', 0, 11.35, GOLD, cl((u - hit - .5) / .2), 62, 'c')
    elif i in (2, 3):
        cx, cy, z = f.track([(2, (0, 9.04, 76)), ((2, .15), (.1, 11.4, 100)), (3, (-1.2, 10.4, 128)), ((3, 1.1), (0, 7.95, 93))], 1.0)
        f.view(cx, cy, z)
        room(f)
        machine(f, first, 'A', f.k(2, .1, .7))
        end = f.q[2][1] + .1
        ins = ss((f.t - f.q[2][0] - .8) / max(.8, end - f.q[2][0] - .8))
        mid, out = f.k(3, .15, .55), f.k(3, .85, 1.3)
        lamp = current(f, 'A', first, (ins, mid, out))
        if out >= 1:
            with f.world() as p:
                lamp_on(p, lamp)
        f.bloom(.6, 170)
        if i == 2:
            for n, w in enumerate((2, 1, 0)):
                f.label(str(n + 1), sum(WX[w]) / 2, 10.0, 130, GOLD, f.k(2, 1.25 + .32 * n, .15))
        else:
            k = f.k(3, .1, .25)
            with f.world() as p:
                p.box(-4.95, 10.8, -2.45, 15.4, None, k, edge=RED, ew=.12, r=.25)
            f.label('MIRROR', -3.6, 15.75, 88, RED, k * (1 - f.k(3, 1.3, .3)))
    elif i == 4:
        u = f.since(4)
        gap = .62
        n = int(max(0, u - .25) / gap)
        v = max(0, u - .25) - n * gap
        s = 1 + n + ss(v / .24) if u > .25 else 1.
        full(f, mix(100, 107, ss(u / 3)), .5, 6.85)
        room(f)
        machine(f, (0, 0, s), 'A')
        if v > .25 or u <= .25:
            lamp = current(f, 'A', (0, 0, int(round(s))))
            with f.world() as p:
                lamp_on(p, lamp)
        with f.world() as p:
            x0, x1 = WX[2]
            p.box(x0 - .42, 10.72, x1 + .12, 15.95, None, .9, edge=GOLD, ew=.10, r=.15)
        f.arrow((x0 - .17, 10.35), (x0 - .17, 11.6), GOLD, 15, .4 + .6 * cl(v / .2))
        f.bloom(.6, 172)
        f.big(4, 'IT TURNS', 290, 170, GOLD, delay=.3)
    elif i == 5:
        a, b = f.q[5]
        at = [a + (b - a) * (.40 + .115 * n) for n in range(5)]
        n = sum(f.t > t - .10 for t in at)
        seq = presses(5)
        pos = seq[max(0, n - 1)] if n else (0, 0, 0)
        full(f, 86)
        room(f)
        lit = n and f.t - at[n - 1] < .36 or n == 5
        machine(f, pos, 'A' if lit else None)
        if lit:
            lamp = current(f, 'A', pos)
            with f.world() as p:
                lamp_on(p, lamp)
        f.bloom(.55, 175)
        with f.world() as p:
            p.box(-5.6, 12.9, 5.6, 17.6, '#06080c', .88, r=.4)
            for k in range(5):
                x = -4 + k * 2
                tile(p, x, 16.4, 1.6, 'A', k=f.k(5, .12 + .10 * k, .15))
                out = trace('A', seq[k])[3]
                q = eo(cl((f.t - at[k] + .06) / .16))
                tile(p, x, 14.2, 1.6, out, GOLD, k=q)
                if q > 0:
                    p.poly([(x - .22, 15.43), (x + .22, 15.43), (x, 15.17)], '#ffffff', q)
    elif i == 6:
        u = f.since(6)
        f.view(0, 0, 100)
        f.sky([(-10, '#06090d'), (0, '#152230'), (10, '#070b10')])
        rows = [('158', 'QUINTILLION'), ('962', 'QUADRILLION'), ('555', 'TRILLION'), ('217', 'BILLION'), ('826', 'MILLION'), ('360', 'THOUSAND'), ('000', '')]
        with f.world() as p:
            for r, (digits, name) in enumerate(rows):
                y = 5.35 - r * 1.45
                p.box(-5.0, y - .62, 5.0, y + .62, '#0b0f15', .9, edge='#33475c', ew=.03, r=.14)
                for k, d in enumerate(digits):
                    x = -4.1 + k * 1.28
                    stop = .35 + .17 * (r * 3 + k) * .55
                    done = u > stop
                    p.box(x - .52, y - .52, x + .52, y + .52, p.shade(0, y + .52, 0, y - .52, [(0, '#8f8a7c'), (.5, '#f4eeda'), (1, '#8f8a7c')]), r=.08)
                    roll = (f.t * (9 + k) + r * 3 + k * 7) % 10
                    with p.clip([(x - .5, y - .5), (x + .5, y - .5), (x + .5, y + .5), (x - .5, y + .5)]):
                        if done:
                            words(p, d, x, y, .95, '#16181c')
                        else:
                            words(p, str(int(roll)), x, y + 1.0 * (roll % 1), .95, '#16181c')
                            words(p, str((int(roll) + 1) % 10), x, y - 1.0 + 1.0 * (roll % 1), .95, '#16181c')
                if name:
                    p.c.save()
                    words(p, name, 2.2, y, .82, GOLD if r == 0 else '#9fb4c8', cl((u - .2 - .1 * r) / .2))
                    p.c.restore()
            p.box(-5.08, 4.65, 5.08, 6.05, None, f.k(6, .9, .2), edge=GOLD, ew=.10, r=.16)
        f.bloom(.25, 215)
    elif i == 7:
        u = f.since(7)
        f.view(0, 4, mix(27, 29.5, cl(u / 3)))
        f.sky([(-40, '#030a12'), (0, '#274058'), (8, '#1b2d45'), (34, '#070d1a')], .9)
        with f.world() as p:
            p.poly([(6, -.6), (8, 1.6), (12, 2.4), (20, 3.2), (24, 3.4), (24, -4), (6, -4)], '#0d151c')
            for s in (-1, 1):                                          # the coast station
                p.line([(14 + s * 1.7, 2.4), (14, 20)], '#8f9aa8', .18)
            for y in np.arange(3, 19, 1.5):
                w = 1.7 * (20 - y) / 17.6
                w2 = 1.7 * (20 - y - 1.5) / 17.6
                p.line([(14 - w, y), (14 + w2, y + 1.5)], '#8f9aa8', .10)
                p.line([(14 + w, y), (14 - w2, y + 1.5)], '#8f9aa8', .10)
            p.disc(14, 20.2, .35, '#ff5a40', .5 + .5 * math.sin(f.t * 8))
            p.box(8.6, 1.5, 12, 4.2, '#1b252e')
            p.box(9.2, 2.6, 10.2, 3.6, '#ffd27a')
            for n in range(6):                                         # radio waves
                v = (f.t * .45 + n / 6) % 1
                p.c.new_path()
                p.c.arc(14, 20, 1 + 27 * v, math.radians(172), math.radians(236))
                p.c.set_source_rgba(1, .80, .30, .75 * (1 - v))
                p.c.set_line_width(.22)
                p.c.stroke()
            b = .25 * math.sin(f.t * 1.6)                              # a submarine on the surface
            hull = [(-17, .1 + b), (-15.6, .8 + b), (-5, 1.0 + b), (-2.2, .5 + b), (-1.4, -.4 + b), (-4, -1.8 + b), (-15, -1.8 + b)]
            p.poly(hull, '#3d4a55', edge='#7f8f9c', ew=.08)
            p.poly([(-10.8, .9 + b), (-10.2, 3.6 + b), (-7.4, 3.6 + b), (-6.6, .9 + b)], '#495763', edge='#7f8f9c', ew=.08)
            p.line([(-9.2, 3.6 + b), (-9.2, 6 + b)], '#9aa8b4', .12)
            p.line([(-9.2, 5.8 + b), (-16, .9 + b)], '#9aa8b4', .05)
            p.line([(-9.2, 5.8 + b), (-2.6, .8 + b)], '#9aa8b4', .05)
            p.person(-8.3, 3.6 + b, 1.9, '#0e1419')
            q = [(x, .25 * math.sin(x * .9 + f.t * 2.4) + .12 * math.sin(x * 2.1 - f.t * 3)) for x in np.linspace(-26, 26, 90)]
            p.poly(q + [(26, -60), (-26, -60)], p.shade(0, 0, 0, -16, [(0, '#1d4560', .94), (1, '#03090f')]))
            p.line(q, '#a9d3ea', .12, .7)
            r = np.random.default_rng(5)
            for n in range(26):                                        # the message is only noise to anyone else
                v = (f.t * .22 + n / 26) % 1
                x, y = mix(13.5, -8.5, v), mix(20, 6.5, v) + 3.2 * math.sin(math.pi * v) + .8 * math.sin(n * 2.4)
                words(p, AZ[int(r.random() * 26)], x, y, 1.35, '#ffe2a0', math.sin(math.pi * v))
        f.bloom(.5, 165)
        f.big(7, 'UNBREAKABLE', 330, 170, GOLD, delay=.5)
        k = f.k(7, 1.45, .12)
        if k > 0:
            f.s.text('?', 540, 520, 200 * (1.3 - .3 * k), RED, k)
    elif i == 8:
        u = f.since(8)
        full(f, mix(86, 92, ss(u / 3)))
        room(f)
        machine(f, first, 'A')
        late = f.k(8, 1.5, .25)
        (kx, ky), (lx, ly) = KEYS['A'], LAMPS['A']
        with f.world() as p:
            if u < 1.4:
                p.box(-4.95, 10.8, -2.45, 15.4, RED, .16, edge=RED, ew=.15, r=.25)
            for n, c in enumerate(AZ):                                 # every lamp may light, except one
                if c != 'A':
                    x, y = LAMPS[c]
                    a = late * (.55 + .45 * math.sin(f.t * 6 + n * 1.7))
                    p.disc(x, y, .43, '#ffdf8a', .85 * a)
                    words(p, c, x, y, .5, '#2a1a08', a)
            p.disc(lx, ly, .62, '#3a0906', late, edge=RED, ew=.12)
            words(p, 'A', lx, ly, .62, '#ff8f7a', late)
        f.bloom(.55, 172)
        f.arrow((kx, ky + .6), (lx, ly - .8), RED, 20, f.k(8, 1.5, .3))
        with f.world() as p:
            q = .62 * late
            for s in (-1, 1):
                p.line([(lx - q, ly - s * q), (lx + q, ly + s * q)], '#150302', .32, late)
                p.line([(lx - q, ly - s * q), (lx + q, ly + s * q)], RED, .20, late)
        f.big(8, 'A IS NEVER A', 330, 170, RED, delay=1.5)
    elif i == 9:
        u = f.since(9)
        f.view(0, 0, 100)
        table(f)
        r = np.random.default_rng(9)
        with f.world() as p:
            for n in range(5):
                k = eo(f.since(9, .05 + .26 * n) / .3)
                if k <= 0:
                    continue
                with p.at(mix(9, -.55 + .25 * n * (-1) ** n, k), 5.3 - n * 2.05, (-3, 2.4, -1.6, 3, -2)[n]):
                    p.box(-4.2, -1.25, 4.3, 1.25, '#000000', .35, r=.1)
                    p.box(-4.3, -1.15, 4.2, 1.3, '#efe4c8', edge='#b9a679', ew=.05, r=.08)
                    words(p, f'DAY {n + 1}', -3.15, .72, .62, '#8a2f28')
                    sky_mark(p, -3.15, -.35, n, f.t)
                    late = f.k(9, 1.65 + .06 * n, .2)
                    for m in range(3):                                 # typed lines nobody can read
                        for c in range(8):
                            x = -1.75 + c * .68
                            hot = m == 1 and 1 <= c <= 6
                            if hot and late > 0:
                                p.box(x - .33, -.32, x + .33, .42, GOLD, late)
                            words(p, CRIB[c - 1] if hot and late > .5 else AZ[int(r.random() * 26)], x, .82 - m * .77, .56, '#1c1a16')
        f.bloom(.2, 225)
        f.tag('WETTER = GERMAN FOR WEATHER', 0, 7.25, GOLD, f.k(9, 1.8, .2), 58, 'c')
    elif i in (10, 11):
        f.view(0, 0, 100)
        table(f)
        now, stop, rest = slide(f)
        x0, w = -4.62, .84
        clash = [k for k in range(6) if CIPHER[stop + k] == CRIB[k]]
        still = rest > .22 and f.since(10) > 1.0
        with f.world() as p:
            p.box(-5.25, 1.95, 5.25, 4.75, '#efe4c8', edge='#b9a679', ew=.05, r=.1)
            words(p, 'SECRET MESSAGE', 0, 4.18, .62, '#8a2f28')
            for k, c in enumerate(CIPHER):
                hot = still and k - stop in clash
                tile(p, x0 + k * w, 2.75, w, c, RED if hot else '#fffaf0', WHITE if hot else '#1a1c21')
            k = eo(f.since(10, .2) / .4)
            if k > 0:
                good = still and not clash
                p.box(x0 + (now - .56) * w, mix(-6, .05, k), x0 + (now + 5.56) * w, mix(-4, 1.75, k), GOLD if not good else GREEN, .28, edge=GREEN if good else GOLD, ew=.07, r=.12)
                for n, c in enumerate(CRIB):
                    hot = still and n in clash
                    tile(p, x0 + (now + n) * w, mix(-5, .9, k), w, c, RED if hot else GREEN if good else GOLD, WHITE if hot else '#1a1c21')
                    if hot:
                        x = x0 + (stop + n) * w
                        p.box(x - .43, .38, x + .43, 3.26, None, 1, edge=RED, ew=.12, r=.1)
        f.bloom(.2, 225)
        if still and clash:
            f.s.text('NOT HERE', 540, 1130, 150, RED, cl((rest - .22) / .1))
        elif still:
            f.s.text('MAYBE HERE', 540, 1130, 150, GREEN, cl((rest - .22) / .1))
        f.label('GERMAN FOR WEATHER', x0 + (now + 2.5) * w, -.55, 46, WHITE, f.k(10, .5, .2) * (1 - f.k(10, 1.3, .2)), dy=20)
        f.big(10, 'THE TRICK', 380, 170, GOLD, delay=.2, until=11)
    elif i == 12:
        u = f.since(12)
        f.view(mix(-.3, .3, cl(u / 3)), 3.4, mix(100, 112, ss(u / 3)))
        f.sky([(-3, '#15110e'), (0, '#3a3028'), (9, '#6a5c4a'), (14, '#2c261f')])
        with f.world() as p:
            p.box(-20, -12, 20, 0, p.shade(0, 0, 0, -3, [(0, '#4a3626'), (1, '#17100b')]))
            for n in (-1, 0, 1):
                bombe(p, n * 8.3, 0, f.t + n)
            p.person(4.1, -.45, 5.6, '#4f86c4', arms=.60 + .06 * math.sin(f.t * 5), face=-1)
            p.person(-3.9, -.45, 5.5, '#3f6fa8', arms=.42 + .06 * math.sin(f.t * 4), face=1)
        f.bloom(.35, 200)
        f.big(12, 'CODE BREAKING ENGINE', 330, 120, GOLD, delay=.4)
    else:
        u = f.since(13)
        f.view(0, 0, 100)
        table(f)
        text = ['THIS', 'MESSAGE', 'IS NO', 'LONGER', 'SECRET']
        r = np.random.default_rng(4)
        with f.world() as p:
            p.box(-5.3, -3.9, 5.3, 5.2, '#efe4c8', edge='#b9a679', ew=.05, r=.1)
            n = 0
            for m, line in enumerate(text):
                for k, c in enumerate(line):
                    x, y = (k - (len(line) - 1) / 2) * 1.36, 4.15 - m * 1.72
                    code = AZ[int(r.random() * 26)]
                    n += 1
                    if c == ' ':
                        continue
                    q = cl((u - .35 - .040 * n) / .20)
                    turn = abs(1 - 2 * q)                              # the tile flips over
                    p.box(x - .60, y - .74 * turn - .02, x + .60, y + .74 * turn + .02, GOLD if q > .5 else '#fffaf0', edge='#8a7a55', ew=.05, r=.08 * turn)
                    if turn > .35:
                        words(p, c if q > .5 else code, x, y, 1.15 * turn, '#1a1c21')
        f.bloom(.2, 225)
        f.hud('TIME TO READ IT', 'MINUTES' if u > .9 else 'NEVER', colour=GREEN if u > .9 else RED)


def sky_mark(p, x, y, n, t):
    """Sun, cloud, rain, snow, wind."""
    if n == 0:
        p.disc(x, y, .32, '#d98a2c')
        for a in range(8):
            q = a * math.pi / 4 + t * .5
            p.line([(x + .42 * math.cos(q), y + .42 * math.sin(q)), (x + .58 * math.cos(q), y + .58 * math.sin(q))], '#d98a2c', .08)
        return
    if n == 4:
        for k in range(3):
            p.line([(x - .6 + .1 * math.sin(t * 4 + k), y + .3 - k * .28), (x + .5 - .15 * k, y + .3 - k * .28)], '#4a6a86', .10)
        return
    for a, b, q in ((-.3, 0, .26), (.05, .14, .34), (.38, 0, .24)):
        p.disc(x + a, y + b, q, '#6d8296')
    p.box(x - .5, y - .26, x + .56, y, '#6d8296', r=.1)
    if n > 1:
        for k in range(4):
            v = (t * 1.4 + k * .3) % 1
            a = x - .36 + k * .26
            if n == 2:
                p.line([(a, y - .32 - .3 * v), (a - .06, y - .46 - .3 * v)], '#2f6fa8', .07)
            else:
                p.disc(a, y - .36 - .3 * v, .06, '#8fb4cc')


def bombe(p, x, y, t):
    """One of Turing's machines, about seven feet wide, in feet. Drum colours are free."""
    p.box(x - 3.75, y, x + 3.75, y + 6.8, p.shade(x - 3.7, 0, x + 3.7, 0, [(0, '#5c3f2c'), (.4, '#8a6246'), (1, '#4a3222')]), edge='#2a1b12', ew=.06, r=.08)
    tones = ['#b5402f', '#d9b04a', '#3f6f52', '#8a8f98', '#7a3f6a', '#c9c2b0']
    for bank in range(3):
        for r in range(3):
            for c in range(12):
                a, b = x - 3.38 + c * .614, y + 6.25 - bank * 2.12 - r * .62
                p.disc(a, b, .27, tones[(bank * 2 + r + (c // 4)) % 6], edge='#1c130d', ew=.03)
                q = t * (3.2, .5, .12)[r] + c * .7
                p.line([(a, b), (a + .24 * math.cos(q), b - .24 * math.sin(q))], '#fff6e0', .05)
                p.disc(a, b, .07, '#1c130d')
        p.line([(x - 3.6, y + 6.25 - bank * 2.12 - 1.66), (x + 3.6, y + 6.25 - bank * 2.12 - 1.66)], '#c9a878', .05, .7)


def cover(f):
    first = presses(1)[0]
    f.view(-.1, 11.3, 88, 1010)
    room(f)
    machine(f, first, 'A')
    lamp = current(f, 'A', first)
    with f.world() as p:
        lamp_on(p, lamp)
    f.bloom(.7, 165)
    with f.world() as p:
        p.box(-5.05, 10.7, -2.40, 15.5, None, edge=RED, ew=.24, r=.3)
    f.arrow((-1.2, 17.6), (-2.7, 15.75), RED, 30)
    f.s.text('ONE FLAW', 540, 385, 240, RED, outline=.07, fit=1000)
    f.s.text('BROKE IT', 540, 1715, 250, WHITE, outline=.07, fit=1000)


def sound(m):
    m.score('machine', 0, m.at(6), .8)
    m.score('night', m.at(6), m.at(10), .5)
    m.score('machine', m.at(10), m.seconds)
    m.fx(m.boom(1.8), 0, .9)
    for n in range(6):
        m.fx(m.tick(1200 + 160 * n), .1 + .3 * n, .7, n / 3 - .8)
    m.fx(m.knock(240), m.at(1) + 1.33, 1.)
    m.fx(m.ping(76), m.at(1) + 1.42, .6)
    m.fx(m.whoosh(1, 300, 5000), m.at(2) + .05, .5)
    for n in range(3):
        m.fx(m.ping(67 + 4 * n, .6), m.at(2) + 1.25 + .32 * n, .4, .5 - .5 * n)
    m.fx(m.clank(620), m.at(3) + .2, .5)
    m.fx(m.whoosh(1.2, 300, 6000), m.at(3) + .7, .5)
    m.fx(m.ping(79), m.at(3) + 2.1, .5)
    for n in range(6):
        if m.at(4) + .25 + n * .62 < m.at(5):
            m.fx(m.knock(300), m.at(4) + .27 + n * .62, .8)
            m.fx(m.tick(2100), m.at(4) + .45 + n * .62, .8)
    a, b = m.q[5]
    for n in range(5):
        t = a + (b - a) * (.40 + .115 * n)
        m.fx(m.knock(260), t - .08, .7)
        m.fx(m.ping((71, 74, 86, 78, 83)[n], .6), t, .45)
    for n in range(21):
        m.fx(m.tick(900 + 40 * n), m.at(6) + .35 + .0935 * n, .8, n / 10.5 - 1)
    m.fx(m.boom(1.6), m.at(6) + 2.2, .8)
    m.fx(m.rush(m.at(8) - m.at(7), 150, 900), m.at(7), .35)
    for n in range(14):                                                # Morse
        m.fx(m.ping(88, (.10, .24)[n * 5 % 3 % 2]), m.at(7) + .1 + n * .17, .22, .5)
    m.fx(m.boom(1.8, 38), m.at(8) + 1.5, .9)
    m.fx(m.alarm(.4, 220), m.at(8) + 1.55, .9)
    for n in range(5):
        m.fx(m.whoosh(.3, 900, 4000), m.at(9) + .05 + .26 * n, .4, .4)
    m.fx(m.ping(81), m.at(9) + 1.8, .4)
    a, b = m.at(10) + 1.0, m.q[11][1] - .35
    for n in range(5):
        t = a + n * (b - a) / 5
        m.fx(m.whoosh(.25, 700, 3000), t, .35)
        m.fx(m.alarm(.22, 196) if n < 4 else m.ping(84, 1.4), t + .24, .8 if n < 4 else .7)
    for n in range(int((m.at(13) - m.at(12)) / .11)):
        m.fx(m.clank(240 + 40 * (n % 3)), m.at(12) + .11 * n, .09, (n % 5 - 2) * .35)
    m.fx(m.rumble(m.at(13) - m.at(12), 120), m.at(12), .7)
    for n in range(26):
        m.fx(m.tick(1500 + 30 * n), m.at(13) + .4 + .040 * n, .6, n / 13 - 1)
    m.fx(m.ping(79, 1.6), m.at(13) + 1.65, .5)
