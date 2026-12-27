"""Chernobyl reactor four, cut open. Units are feet, y = 0 is the top of the core."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, cl, eo, mix, ss

ID = 'chernobyl'
TOPIC = 'Chernobyl'
TITLE = 'They Pressed STOP at Chernobyl. Then It Exploded.'
ABOUT = ('On April 26, 1986, somebody at Chernobyl pressed the button that was supposed to shut the reactor down. Four seconds later it was gone. '
         'This cutaway shows why the control rods themselves helped set it off. Simplified: only some of the 211 rods and 1,600+ fuel channels are drawn.')
TAGS = ['Chernobyl', 'Nuclear History', '1986', 'Disaster', 'How It Works']
SOURCES = [
    ('Timeline, 211 control rods, surge when the rods went in, 1,000 tonne cover plate', 'https://world-nuclear.org/information-library/safety-and-security/safety-of-plants/chernobyl-accident'),
    ('Rods pulled out, 1:23:40 button, rods only halfway', 'https://world-nuclear.org/information-library/safety-and-security/safety-of-plants/appendices/chernobyl-accident-appendix-1-sequence-of-events'),
    ('1:23:44, more than 100 times nominal power', 'https://french-nuclear-safety.fr/publications/2024/Les-cahiers-Histoire-de-lASN-01-EN/17'),
]
LINES = [
    ('They hit the *stop* button.|The reactor *exploded.*', None, .30),
    ('*Chernobyl.* Reactor four.|1986.', 'Chernobyl. Reactor four. Nineteen eighty-six.', .28),
    ('Inside: more than *1,600* tubes|of uranium fuel.', 'Inside: more than sixteen hundred tubes of uranium fuel.', .28),
    ('*211 control rods*|slow the reaction down.', 'Two hundred eleven control rods slow the reaction down.', .28),
    ('But tonight, for a *test,*|most of them are pulled *out.*', None, .28),
    ('Now the core|is dangerously *unstable.*', None, .28),
    ('*1:23 a.m.*|Somebody hits *emergency stop.*', 'One twenty-three A M. Somebody hits emergency stop.', .28),
    ('The rods drop.|But their tips are *graphite.*', None, .28),
    ('And graphite|speeds the reaction *up.*', None, .26),
    ('Four seconds later:|over *100 times* full power.', None, .26),
    ('Steam rips it open.|The *1,000-ton* lid flies off.', 'Steam rips it open. The one thousand ton lid flies off.', .30),
    ('The core lies open|to the *night sky.*', None, .28),
    ('All because...', None, .08),
]
CORE = (-20, -23, 20, 0)
RODS = np.linspace(-17.4, 17.4, 13)
FUEL = np.linspace(-19, 19, 40)


def concrete(p, x0, y0, x1, y1, k=1.):
    p.box(x0, y0, x1, y1, p.shade(x0, y1, x1, y0, [(0, (.44 * k, .45 * k, .47 * k)), (1, (.27 * k, .28 * k, .31 * k))]))


@functools.lru_cache(None)
def building(broken=False):
    """Reactor hall with everything except the core, the lid and the roof."""
    def paint(p):
        p.box(-58, -62, 58, 14, '#15171c')
        concrete(p, -140, -62, 260, -52)
        for x0, x1 in ((-64, -56), (56, 64), (-104, -98), (98, 106)):
            concrete(p, x0, -54, x1, 30 if abs(x0) > 70 else 104)
        for x0, x1, tone in ((-98, -64, '#23262e'), (64, 98, '#23262e')):
            for y in (-52, -30, -8, 14):
                p.box(x0, y, x1, y + 20, tone)
                concrete(p, x0, y + 20, x1, y + 22)
        for s in (-1, 1):                                     # steam drums and main pumps
            p.disc(s * 81, 24, 6.5, '#7d8794', edge='#c3ccd6', ew=.5)
            p.disc(s * 81, 24, 4.4, '#cfe6f2')
            p.line([(s * 81, 17.4), (s * 81, -20), (s * 70, -40), (s * 24, -40), (s * 22, -31)], '#6f8aa0', 2.2)
            p.line([(s * 74.6, 24), (s * 60, 19), (s * 30, 17), (s * 18, 15)], '#9a6a4c', 1.8)
            p.disc(s * 81, -40, 6, '#b0772e', edge='#e2b064', ew=.5)
            p.box(s * 81 - 2.4, -36, s * 81 + 2.4, -24, '#8a5a22')
        for x in np.linspace(-17, 17, 18):                    # feed pipes under the core
            p.line([(x, -31), (x * 1.25, -44), (math.copysign(24, x), -46)], '#6f8aa0', .5)
        p.box(-34, -27, -21, 2, '#3a4a58')                    # water shield around the core
        p.box(21, -27, 34, 2, '#3a4a58')
        p.box(-22, -31, 22, -26, '#59616d', edge='#8f9aa8', ew=.4)
        concrete(p, -56, -30, -34, 14)
        concrete(p, 34, -30, 56, 14)
        p.box(-56, 14, -29, 17, '#7a828e')
        p.box(29, 14, 56, 17, '#7a828e')
        p.box(-56, 17, 56, 98, p.shade(0, 98, 0, 17, [(0, '#1d2430'), (1, '#2c3644')]))
        for x in range(-52, 56, 13):
            p.line([(x, 17), (x, 98)], '#3a4656', .6)
        p.box(-56, 80, 56, 83, '#8a6a2c')
        if not broken:                                        # refuelling machine
            p.box(-46, 83, -26, 88, '#c98a2c')
            p.box(-41, 26, -31, 84, '#b9c1cc', edge='#6a7380', ew=.4)
            p.box(-38.4, 17, -33.6, 26, '#8f98a5')
        for x in (-50, 44):
            p.lamp(x, 92, 16, (1, .92, .7), .5)
            p.disc(x, 94, 1.4, '#fff3cf')
        p.person(40, 17, 5.8, '#e9edf2')
        p.person(47, 17, 5.8, '#e9edf2', face=-1)
        for y in (-52, -30, -8):
            p.lamp(-81, y + 17, 12, (1, .85, .55), .35)
        concrete(p, 106, -54, 250, -48)                       # turbine hall
        p.box(106, -48, 250, 22, '#20242c')
        concrete(p, 106, 22, 252, 26)
        p.box(128, -48, 232, -30, '#5f6875')
        for k in range(4):
            p.poly([(134 + k * 24, -30), (154 + k * 24, -30), (150 + k * 24, -14), (138 + k * 24, -14)], '#8fa3b8', edge='#d2dde8', ew=.4)
        for x in range(112, 250, 16):
            p.box(x, 8, x + 8, 14, '#ffd98a')
    return Art(-142, -64, 254, 106, 8, paint, grain=.06)


def stack(p):
    p.poly([(70, 100), (92, 100), (88, 330), (74, 330)], '#8a4a40')
    for y in range(110, 330, 24):
        p.box(72, y, 90, y + 11, '#c9c2ba', .85)
    for y in range(100, 330, 24):
        p.line([(62, y), (100, y + 24)], '#6a7078', .7, .7)
        p.line([(100, y), (62, y + 24)], '#6a7078', .7, .7)
    p.line([(62, 100), (66, 330)], '#6a7078', 1.4)
    p.line([(100, 100), (96, 330)], '#6a7078', 1.4)


def night(f):
    f.sky([(-400, '#080a0c'), (-62, '#0d1114'), (-52, '#2a2d3a'), (90, '#141a30'), (420, '#070b1c')], .7)
    with f.world() as p:
        p.box(-1500, -1500, 1500, -54, p.shade(0, -54, 0, -320, [(0, '#20231f'), (1, '#070809')]))
        for k in range(22):
            x = -900 + k * 83
            p.poly([(x, -54), (x + 14, -54 + 22 + k % 5 * 5), (x + 28, -54)], '#0c1312')


def core(f, power, rods, melt=0.):
    """The graphite block with its fuel, and the control rods at depth `rods` (0 out, 1 fully in)."""
    x0, y0, x1, y1 = CORE
    hot = cl(math.log10(max(1e-3, power * 100)) / 4)              # 1 % to 10,000 %
    with f.world() as p:
        p.box(x0, y0, x1, y1, '#2b2d33')
        for k in range(1, 9):
            p.line([(x0, y0 + k * 2.6), (x1, y0 + k * 2.6)], '#17181c', .15)
        flick = .85 + .15 * math.sin(f.t * 23)
        tone = (1, mix(.42, .95, hot), mix(.10, .80, hot ** 2))
        for n, x in enumerate(FUEL):
            p.line([(x, y0 + .6), (x, y1 - .6)], '#0d3a52', .62, round_=False)
            p.line([(x, y0 + .6), (x, y1 - .6)], tone, .30 + .28 * hot, cl((.25 + .9 * hot) * (flick if hot > .5 else 1)), round_=False)
        for x in RODS:
            top = mix(24, 1, rods)
            p.line([(x, y1), (x, y1 + 26)], '#3d434d', .5, .7)
            p.box(x - .62, top - 24, x + .62, top + 2, '#0a0c10', edge='#a9b4c2', ew=.16)
            p.box(x - .62, top - 24 - 6, x + .62, top - 24, '#9aa3ad', edge='#e8eef5', ew=.16)
    with f.world() as p:
        p.lamp(0, -11, 34, tone, .55 * hot ** 1.6 * flick)


def lid(f, y=0., turn=0., x=0.):
    with f.world() as p:
        with p.at(x, 8 + y, turn):
            p.box(-28, -5, 28, 5, p.shade(0, 5, 0, -5, [(0, '#98a2af'), (1, '#4b535f')]), edge='#d5dde7', ew=.5)
            for q in np.linspace(-25, 25, 26):
                p.line([(q, -5), (q, 5)], '#2f353e', .45)
            for q in np.linspace(-17, 17, 24):
                p.box(q - .4, 5, q + .4, 7, '#c2cad4')


def roof(f, k=0.):
    """The roof, whole at 0; at 1 it is flying."""
    r = np.random.default_rng(3)
    with f.world() as p:
        for n in range(10):
            x = -57 + n * 11.5
            a, b, c = r.random(3)
            fly = 0 if k <= 0 else k
            y = 100 + fly * (150 + 260 * a) - 90 * fly * fly
            with p.at(x + 5.7 + fly * (x + 5.7) * (1.2 + 2 * b), y, fly * 420 * (c - .5)):
                p.box(-5.8, -1.8, 5.8, 2.6, '#59606b', edge='#8d96a3', ew=.3)


def meter(f, power, a=1.):
    text = f'{power * 100:,.0f}%'
    f.hud('REACTOR POWER', text, '' if power < 5 else 'OF NORMAL FULL POWER', GOLD if power < 1 else (1, .36, .26), a)


def blast(f, u, y=6):
    """Everything after the lid lets go; u is seconds since then."""
    with f.world() as p:                                       # light from the open core
        w = 1 if u > 0 else 0
        g = p.shade(0, 0, 0, 420, [(0, '#ffd9a8', .75 * w), (.35, '#ff8a4a', .35 * w), (1, '#5a6cff', 0)])
        p.poly([(-16, 0), (16, 0), (70, 420), (-70, 420)], g)
    f.fire(0, y, 70, 150, 44, 22, w, seed=2, rate=1.3)
    f.puffs(0, y + 60, 46, 330, 90, 34, '#2a2523', .75 * w, .30, drift=70, seed=3)
    f.burst(0, y, f.t - u, 110, 270, '#ffb45a', 2.6, 2.6, seed=6, gravity=90)
    f.burst(0, y, f.t - u, 70, 200, '#1a1c20', 4.4, 3.0, seed=9, gravity=90)


def draw(f):
    i = f.i
    test = .07
    power = {0: 60, 1: .30, 2: .5, 3: .5, 4: test, 5: test, 6: test, 7: test}.get(i, 0)
    rods = {0: .5, 1: .55, 2: .55, 3: .55, 12: .5}.get(i, 0.)
    if i in (0, 12):
        f.view(0, 72, 3.7 + (.18 * cl(f.t / 3) if i == 0 else 0))
        f.shake(6)
        u = .55 + (f.t * .28 if i == 0 else 0)
        night(f)
        with f.world() as p:
            stack(p)
        f.art(building(True), 0, 0, tone=(1, .84, .74))
        core(f, 60, .5)
        blast(f, u)
        roof(f, u * .8)
        lid(f, 96 + 34 * u, 28 + 60 * u, 12 * u)
        f.bloom(.8, 165)
        if i == 0:
            f.big(0, 'THEY HIT STOP', 320, 170, WHITE, delay=-.3)
            f.big(0, 'IT BLEW UP', 480, 170, RED, delay=-.3)
    elif i == 1:
        u = f.since(1)
        f.view(40, 96, mix(1.7, 2.1, cl(u / 3)))
        night(f)
        with f.world() as p:
            stack(p)
            concrete(p, -110, -54, 110, 30)
            concrete(p, -66, 30, 66, 104, 1.1)
            concrete(p, 106, -54, 252, 26, .9)
            concrete(p, -330, -54, -106, 14, .7)
            for x in list(range(-320, -110, 17)) + list(range(-100, 100, 14)) + list(range(114, 248, 15)):
                for y in (-36, -14):
                    p.box(x, y, x + 7, y + 6, '#ffd98a' if (x * 7 + y) % 5 else '#2a2d33')
            p.disc(81, 332, 3, '#ff3b2e', .5 + .5 * math.sin(f.t * 4))
        f.bloom(.5, 175)
        f.hud('APRIL 26, 1986', '1:23 AM', 'CHERNOBYL, SOVIET UKRAINE')
    elif i in range(2, 10):
        cx, cy, z = f.track([(2, (10, 20, 3.6)), ((2, .55), (0, -8, 15)), (3, (0, -2, 15)), (4, (0, 0, 14)), (5, (0, -10, 17)), (6, (0, 4, 13)),
                             (7, (0, -2, 14.5)), ((7, .75), (-3, -14, 40)), (8, (-3, -15, 42)), (9, (0, -8, 13))], .9)
        f.view(cx, cy, z)
        if i == 4:
            rods = mix(.55, .02, f.k(4, .5, 1.0))
            power = mix(.5, test, f.k(4, .2, 1.2))
        if i == 3:
            rods = mix(.55, .95, f.k(3, .2, .7)) if f.since(3) < 1.5 else mix(.95, .55, f.k(3, 1.5, .6))
            power = mix(.5, .2, f.k(3, .3, .7)) if f.since(3) < 1.5 else mix(.2, .5, f.k(3, 1.6, .6))
        if i in (7, 8):
            rods = mix(0, .24, f.k(7, .1, .8))
            power = math.exp(mix(math.log(test), math.log(.17), f.k(8, .2, 1.4)))
        if i == 9:
            rods = mix(.24, .5, f.k(9, 0, 1))
            power = math.exp(mix(math.log(.17), math.log(100), f.k(9, .1, 1.9)))
        f.shake((1.5 + .2 * math.sin(f.t * 5)) * (i == 5) + 9 * f.k(9, 0, 2) * (i == 9) + 2 * (i == 8))
        night(f)
        with f.world() as p:
            stack(p)
        f.art(building(), 0, 0)
        roof(f)
        core(f, power, rods)
        lid(f, 1.2 * f.k(9, .9, .8) * abs(math.sin(f.t * 40)) * (i == 9))
        if i == 5:                                            # steam bubbles running up the channels
            r = np.random.default_rng(6)
            for b, d, e in r.random((110, 3)):
                u = (b + f.t * (.5 + d)) % 1
                sx, sy = f.px(FUEL[int(e * 40)], -23 + 23 * u)
                f.s.dot(sx, sy, 5 + 5 * d, (.85, .95, 1), .7)
        f.bloom(.55, 170)
        if i == 2:
            f.big(2, 'URANIUM FUEL', 470, 140, GOLD, delay=.7)
        elif i == 3:
            f.big(3, 'CONTROL RODS', 470, 140, SKY)
        elif i == 6:
            u = f.since(6, 1.05)
            k = eo(cl(f.since(6, .15) / .25))
            y = 640
            press = ss(u / .12) if u > 0 else 0
            f.s.pill(230, y - 260, 620, 470, (.05, .06, .08), .88 * k, 50)
            f.s.dot(540, y - 20 + 14 * press, 168, (.35, .04, .03), k)
            f.s.dot(540, y - 44 + 34 * press, 160, (.93, .16, .11), k)
            f.s.text('STOP', 540, y - 6 + 34 * press, 108, WHITE, k, outline=0, shadow=False)
            if press:
                f.s.glow(540, y - 30, 330, (1, .2, .1), .8 * (1 - cl(u)))
            f.s.text('EMERGENCY', 540, y + 186, 62, WHITE, k)
        elif i == 7:
            k = f.k(7, 1.25, .25)
            f.arrow((-9.6, -5.0), (-6.6, -7.6), RED, 18, k)
            f.label('GRAPHITE TIP', -10.4, -3.9, 104, WHITE, k, dx=150)
        elif i == 8:
            f.big(8, 'FASTER', 560, 200, RED, delay=.5)
        if i in (4, 5, 8, 9):
            meter(f, power)
    elif i in (10, 11):
        t0 = f.q[10][0] + .55
        u = f.t - t0
        cy, z = f.track([(10, (30, 6.2)), ((10, .55), (110, 3.1)), (11, (84, 3.7))], 1.0)
        f.view(0, cy, z)
        f.shake(10 * max(0, 1 - max(0, u) / 2.5) if u > 0 else 6)
        night(f)
        with f.world() as p:
            stack(p)
        f.art(building(u > 0), 0, 0, tone=(1, .84, .74) if u > 0 else None)
        core(f, 100 if i == 10 else 3, .5)
        if u > 0:
            blast(f, u, 4)
            roof(f, min(3., u * 1.1))
        else:
            roof(f)
        k = max(0., u)
        up = 190 * eo(k / 1.1) if k < 1.1 else mix(190, 6, ss((k - 1.1) / 1.0) ** 1.3)
        lid(f, up, 150 * ss(k / 2.1) - 74 * ss((k - 1.1) / 1.0), 6 * cl(k / 2))
        f.veil('#fff0d8', .85 * max(0, 1 - abs(u) * 5))
        f.bloom(.75, 165)
        f.big(10, '1,000 TONS', 420, 170, GOLD, delay=.9)
        if i == 11:
            f.hud('APRIL 26, 1986', '1:23:44 AM', colour=(1, .5, .3))


def cover(f):
    f.view(0, 76, 4.1, 1180)
    night(f)
    with f.world() as p:
        stack(p)
    f.art(building(True), 0, 0, tone=(1, .84, .74))
    core(f, 60, .5)
    f.t = 1.1
    blast(f, .75)
    roof(f, .62)
    lid(f, 92, 34, 6)
    f.bloom(.8, 165)
    f.s.text('THEY HIT STOP', 540, 360, 210, WHITE, outline=.07, fit=1000)
    f.s.text('IT BLEW UP', 540, 1720, 250, RED, outline=.07, fit=1000)


def sound(m):
    m.score('machine', 0, m.at(9))
    m.score('fire', m.at(9), m.seconds, quiet=[(m.at(10), m.at(10) + .6)])
    m.fx(m.explosion(3.4), 0, .9)
    m.fx(m.flames(m.at(1)), 0, .4)
    m.fx(m.whoosh(1.2), m.at(2) + .5, .4)
    m.fx(m.rumble(m.at(9) - m.at(2), 100), m.at(2), .45)
    for n in range(13):
        m.fx(m.clank(300 + 14 * n), m.at(3) + .2 + n * .045, .10, n / 6.5 - 1)
        m.fx(m.clank(420 - 10 * n), m.at(4) + .5 + n * .06, .10, n / 6.5 - 1)
        m.fx(m.clank(260), m.at(7) + .1 + n * .04, .12, n / 6.5 - 1)
    m.fx(m.rush(1.8, 500, 5000), m.at(5), .35)
    m.fx(m.boom(1.6), m.at(6) + 1.05, 1.0)
    m.fx(m.clank(180), m.at(6) + 1.05, .5)
    for k in range(5):
        m.fx(m.alarm(.55), m.at(7) + k * .62, .8)
    m.fx(m.boom(1.4), m.at(8) + .5, .8)
    m.fx(m.whoosh(m.at(10) - m.at(9) + .5, 100, 4200), m.at(9), .9)
    m.fx(m.groan(2.2, 60, 110), m.at(9), 1.2)
    m.fx(m.explosion(4), m.at(10) + .55, 1.5)
    m.fx(m.crack(), m.at(10) + .55, 1.1)
    m.fx(m.explosion(3), m.at(10) + 1.5, .8)
    m.fx(m.flames(m.at(12) - m.at(10) - .6), m.at(10) + .6, .5)
