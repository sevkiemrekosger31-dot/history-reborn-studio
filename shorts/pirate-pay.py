"""Bartholomew Roberts's pirate ship and the contract his crew signed. Units are feet, keel at y = 0, bow to the right, water at y = 13."""
import functools
import math

import numpy as np

from studio.cut import GOLD, GREEN, RED, SKY, WHITE, Art, cl, eo, mix, ss

ID = 'pirate-pay'
TOPIC = 'Pirate code'
TITLE = 'Lose a Leg on This Pirate Ship and You Got Paid'
ABOUT = ('Around 1720 the pirates of Bartholomew Roberts sailed under a written contract: a vote for every man, candles out at eight, '
         'and 800 pieces of eight for anyone who lost a limb. This cutaway follows the rules through the ship. '
         'The text comes from a book printed in 1724 that drew on the memories of former crew members. The ship is simplified.')
TAGS = ['Pirates', 'Pirate Code', 'Black Bart', 'Golden Age of Piracy', 'Maritime History']
SOURCES = [
    ('The articles as printed in 1724: votes, dice, candles at eight, limbs, shares, musicians', 'https://clickamericana.com/topics/crime/pirate-code-rules-black-barts-ship-1724'),
    ('800 pieces of eight for a lost limb, less for lesser injuries', 'https://www.rmg.co.uk/stories/maritime-history/pirates-fact-or-fiction'),
    ('Over 400 ships in three years, 40 guns, death in February 1722 against HMS Swallow, source of the articles', 'https://www.worldhistory.org/Bartholomew_Roberts/'),
    ('Sailors earned 15 to 33 pounds a year between 1689 and 1740', 'https://assets.press.princeton.edu/chapters/s8850.pdf'),
    ('A piece of eight was worth about four shillings and sixpence, so 800 made about 180 pounds', 'https://piratesurgeon.com/pages/surgeon_pages/insurance13.html'),
]
LINES = [
    ('Lose a *leg* on this pirate ship...|and you got *paid.*', None, .30),
    ('Around *1720,* Bartholomew Roberts|captured more than *400 ships.*', 'Around seventeen twenty, Bartholomew Roberts captured more than four hundred ships.', .28),
    ('And everybody in his crew|signed a *contract.*', None, .28),
    ('Rule one:|*every man* gets a vote.', None, .26),
    ('Rule three:|no *gambling* for money.', None, .26),
    ("Rule four: candles out|at *eight o'clock.*", None, .28),
    ('Still thirsty? Drink up on *deck.*|In the dark.', None, .28),
    ('The band even gets|*Sundays* off.', None, .28),
    ('And when they split the loot, the captain|gets just *two shares.*', None, .28),
    ('But here is *rule nine.*|Lose a limb: *800 pieces of eight.*', 'But here is rule nine. Lose a limb: eight hundred pieces of eight.', .30),
    ('For an honest sailor,|that was at least *five years* of pay.', None, .30),
    ('Smaller injury?|*Smaller* payment.', None, .28),
    ('It all ended in *1722,*|when the *Royal Navy* caught him.', 'It all ended in seventeen twenty-two, when the Royal Navy caught him.', .30),
    ('But until that day...', None, .08),
]
SEA = 13
WOOD, DARK, LIGHT = '#8a5a34', '#3a2214', '#b98a58'
HULL = [(-54, 2), (-50, 0), (42, 0), (50, 3), (56, 12), (60, 24), (62, 35), (36, 33.6), (36, 28.4), (-14, 28.4), (-14, 35.4), (-36, 35.4), (-36, 42.4), (-61, 43), (-60, 26), (-55, 14)]
DECK, GUNS, HOLD = 24.6, 16.4, 3.2


# --- people -----------------------------------------------------------------------------
def pirate(p, x, y, h=5.8, coat='#7a2c2c', hat='tri', peg=False, a=(-1.2, -1.2), step=0., face=1, beard='#3a2214', lean=0., bottle=False, bandage=False):
    """a holds the angle of each arm: -1.5 hangs down, 0 points forward, 1.5 is straight up."""
    if h <= 0:
        return
    with p.at(x, y, lean, h, sx=h * face):
        for s in (-1, 1):
            k = s * .055 + s * .13 * step
            if peg and s == 1:
                p.line([(.05, .46), (.075, .27)], '#d9d0b8', .10)
                p.poly([(.03, .27), (.12, .27), (.093, 0), (.062, 0)], '#c08a4a', edge='#3a2214', ew=.008)
                p.box(.025, .24, .125, .285, '#3a2214')
            else:
                p.line([(s * .04, .46), (k, .22)], '#d9d0b8', .10)
                p.line([(k, .22), (k, .03)], '#1c1210', .095)
                p.box(k - .05, 0, k + .10, .05, '#1c1210', r=.02)
        p.poly([(-.12, .80), (.12, .80), (.17, .34), (.06, .37), (.02, .50), (-.02, .50), (-.06, .37), (-.17, .34)], coat, edge='#1c1210', ew=.010)
        p.poly([(-.045, .80), (.045, .80), (.02, .50), (-.02, .50)], '#efe6d0')
        p.box(-.135, .505, .135, .555, '#1c1210')
        p.box(-.03, .50, .03, .56, '#e8b84a')
        for s, an in zip((-1, 1), a):
            sx, sy = s * .105, .765
            ex, ey = sx + .15 * math.cos(an), sy + .15 * math.sin(an)
            hx, hy = ex + .15 * math.cos(an + .25), ey + .15 * math.sin(an + .25)
            p.line([(sx, sy), (ex, ey), (hx, hy)], '#1c1210', .098)
            p.line([(sx, sy), (ex, ey), (hx, hy)], coat, .078)
            p.disc(hx, hy, .036, '#d9a77e' if not (bandage and s == 1) else '#f7f4ea')
            if bandage and s == 1:
                p.disc(hx, hy, .055, '#f7f4ea')
                p.line([(hx - .05, hy + .02), (hx + .05, hy - .02)], '#c9c2b0', .012)
            if bottle and s == 1:
                with p.at(hx, hy, 40):
                    p.box(-.025, -.03, .025, .09, '#3f7a4a', r=.01)
                    p.box(-.010, .09, .010, .14, '#3f7a4a')
        p.disc(0, .905, .080, '#d9a77e')
        for q in (-.012, .046):
            p.disc(q, .922, .0095, '#1c1210')
        if beard:
            p.poly([(-.078, .90), (-.05, .875), (.05, .875), (.082, .90), (.055, .82), (0, .785), (-.055, .82)], beard)
        if hat == 'tri':
            p.poly([(-.155, .945), (-.05, .955), (.05, .955), (.175, .955), (.12, 1.0), (.075, .985), (.055, 1.045), (-.055, 1.045), (-.075, .985), (-.13, 1.0)], '#1c1518')
            p.line([(-.15, .948), (.17, .957)], '#e8b84a', .012)
        elif hat == 'cap':
            p.poly([(-.085, .925), (.085, .925), (.07, .985), (0, 1.005), (-.07, .985)], '#b0392c')
            p.line([(-.08, .935), (-.15, .90), (-.17, .86)], '#b0392c', .025)
        elif hat == 'gold':
            p.poly([(-.175, .945), (-.05, .955), (.05, .955), (.195, .955), (.13, 1.02), (.08, .99), (.06, 1.06), (-.06, 1.06), (-.08, .99), (-.14, 1.02)], '#7a1c24')
            p.line([(-.17, .948), (.19, .957)], '#ffd05a', .016)
            p.line([(-.02, 1.05), (-.12, 1.13), (-.22, 1.12)], '#f7f4ea', .035)


COATS = ('#7a2c2c', '#2f4f6a', '#5f6a34', '#6a4a7a', '#8a6a2c', '#2f6a5c', '#4a3a34')
HATS = ('cap', 'tri', 'cap', None, 'tri', 'cap')
HAIR = ('#3a2214', '#1c1210', '#8a5a2c', '#c9c2b0', None, '#5a2c14')


def coin(p, x, y, r, squash=1., tone='#ffd05a'):
    p.disc(x, y, r, '#8a5a14', squash=squash)
    p.disc(x, y, r * .90, tone, squash=squash)
    p.disc(x, y, r * .62, None, edge='#b8801c', ew=r * .10, squash=squash)


def heap(p, x, y, w, h, n=130, seed=2, r=.5, tone='#ffd05a', under='#a8741c'):
    """A pile of coins, highest in the middle."""
    q = np.random.default_rng(seed)
    pts = []
    for a, b, c in q.random((n, 3)):
        u = 2 * a - 1
        top = h * (1 - abs(u) ** 1.5)
        pts.append((x + u * w / 2, y + top * (1 - b ** 1.6), .8 + .4 * c))
    p.poly([(x + u * w / 2, y + h * .94 * (1 - abs(u) ** 1.5)) for u in np.linspace(-1, 1, 24)], under)
    for a, b, c in sorted(pts, key=lambda v: -v[1]):
        coin(p, a, b, r * c, .62, tone)


# --- the ship -------------------------------------------------------------------------------
def sail(p, x, y0, y1, w0, w1, belly=0., tone='#efe3c6', torn=False):
    a, b = [(x - w1 / 2, y1), (x + w1 / 2, y1)], [(x + w0 / 2 + belly, y0 + 1), (x + belly * 1.6, y0 - 1.4), (x - w0 / 2 + belly * .6, y0 + 1)]
    p.line([(x - w1 / 2 - 2, y1 + .3), (x + w1 / 2 + 2, y1 + .3)], DARK, 1.1)
    p.poly(a + b, p.shade(x - w0 / 2, 0, x + w0 / 2, 0, [(0, '#c9b88e'), (.45, tone), (1, '#a8966c')]), edge='#7a6a48', ew=.3)
    for k in (-.25, 0, .25):
        p.line([(x + k * w1, y1), (x + k * w0 + belly, y0)], '#b8a67c', .25, .8)
    for k in (.33, .66):
        p.line([(x - mix(w1, w0, k) / 2 + belly * k * .6, mix(y1, y0, k)), (x + mix(w1, w0, k) / 2 + belly * k, mix(y1, y0, k))], '#b8a67c', .2, .6)


def rig(p):
    for x, h, k in ((34, 104, .92), (2, 118, 1.), (-32, 92, .72)):
        p.line([(x, 24), (x, h)], DARK, 1.7)
        p.line([(x, 60), (x, h + 6)], '#5a3a20', 1.1)
        for s in (-1, 1):                                        # shrouds
            for q in (6, 9, 12):
                p.line([(x + s * q * .8, 29), (x, h * .62)], '#2a1a10', .16)
            for y in np.arange(34, h * .56, 4):
                u = (y - 29) / (h * .62 - 29)
                p.line([(x + s * 4.8 * (1 - u), y), (x + s * 9.6 * (1 - u), y)], '#2a1a10', .14)
        sail(p, x + 1, h * .44, h * .66, 31 * k, 26 * k, 1.8)
        sail(p, x + 1, h * .70, h * .90, 25 * k, 17 * k, 1.5)
    p.line([(56, 32), (92, 50)], DARK, 1.5)
    p.poly([(88, 48), (62, 36), (38, 84)], '#d9caa2', .95, edge='#7a6a48', ew=.3)
    for a, b in (((92, 50), (34, 104)), ((34, 104), (2, 118)), ((2, 118), (-32, 92)), ((-32, 92), (-60, 43))):
        p.line([a, b], '#2a1a10', .18)


def hull_wood(p):
    p.poly(HULL, p.shade(0, 42, 0, 0, [(0, '#a06a3c'), (.5, WOOD), (1, '#4a2c18')]), edge='#1c100a', ew=.8)


@functools.lru_cache(None)
def skin():
    def paint(p):
        rig(p)
        hull_wood(p)
        with p.clip(HULL):
            for y in np.arange(1.5, 44, 1.8):
                p.line([(-64, y + .8), (0, y - .3), (64, y + 1.2)], '#4a2c18', .2, .75)
            p.box(-64, 14.6, 64, 16, '#e0b04a')
            p.box(-64, 24, 64, 25, '#7a1c24')
            for x in np.arange(-47, 50, 10.4):                    # gun ports
                p.box(x - 1.9, 17.4, x + 1.9, 21.2, '#120a08', edge='#e0b04a', ew=.35)
                p.box(x - 1.9, 21.3, x + 1.9, 24.6, '#7a1c24', edge='#3a1012', ew=.25)
                p.disc(x, 19, 1.05, '#4a4f55')
                p.disc(x, 19, .55, '#0a0a0c')
            for x in np.arange(-56, -38, 4.6):
                p.box(x, 31.4, x + 3.0, 36, '#ffd98a', edge='#3a2214', ew=.35)
        p.line([(-36, 42.6), (-61, 43.2)], '#e0b04a', .8)
        p.line([(-14, 35.6), (-36, 35.6)], '#e0b04a', .8)
        p.line([(-14, 28.6), (36, 28.6)], '#5a3a20', .8)
    return Art(-68, -2, 96, 126, 11, paint, grain=.07)


@functools.lru_cache(None)
def inside():
    def paint(p):
        rig(p)
        hull_wood(p)
        cave = [(-51, 3), (40, 3), (47, 5), (52.5, 13), (56.4, 24), (58.6, 32), (37, 31.6), (37, 27), (-15, 27), (-15, 33.6), (-37, 33.6), (-37, 40.8), (-59, 41.2), (-58, 26), (-53, 14)]
        p.poly(cave, '#1c110c')
        with p.clip(cave):
            p.box(-60, HOLD, 60, 15.6, p.shade(0, 15, 0, 3, [(0, '#4a3020'), (1, '#241610')]))
            p.box(-60, GUNS, 60, 23.8, p.shade(0, 24, 0, 16, [(0, '#5a3a24'), (1, '#7a5232')]))
            for x in range(-56, 60, 5):
                p.box(x, 3, x + .8, 24, '#2f1c12')
            for y, tone in ((HOLD - .8, '#2a180e'), (15.6, LIGHT), (23.8, LIGHT)):
                p.box(-60, y, 60, y + .8, tone, edge='#2a180e', ew=.1)
            for k in range(70):                                   # ballast stones
                p.disc(-49 + k * 1.36, 3.6 + (k * 7 % 5) * .16, .85, ('#6a6460', '#544e4a', '#7a746c')[k % 3], squash=.7)
            for row, xs in ((0, range(-46, -14, 5)), (1, range(-43, -16, 5))):
                for x in xs:
                    y = 6.4 + row * 4.3
                    p.disc(x, y, 2.3, '#8a5a30', edge='#2a180e', ew=.3)
                    p.disc(x, y, 1.7, '#a87342', edge='#5a3a20', ew=.2)
                    p.line([(x - 1.4, y), (x + 1.4, y)], '#5a3a20', .16)
            for x, y, w, h in ((20, 4.4, 7, 5), (28, 4.4, 6, 6), (35, 4.4, 6, 4), (21, 9.6, 5, 4)):
                p.box(x, y, x + w, y + h, '#a07a4a', edge='#3a2214', ew=.3)
                p.line([(x, y), (x + w, y + h)], '#6a4a28', .3)
                p.line([(x, y + h), (x + w, y)], '#6a4a28', .3)
            chest(p, 3, 4.4, 1.0)
            for x in np.arange(-47, 50, 10.4):                    # guns run out to the far side
                p.box(x - 1.9, 18.4, x + 1.9, 21.8, '#8fd3e0', edge='#2a180e', ew=.35)
                p.box(x - 1.7, 17.1, x + 1.7, 18.6, '#5a3420', edge='#1c100a', ew=.15)
                for s in (-1, 1):
                    p.disc(x + s * 1.3, 17.1, .62, '#2a180e')
                p.disc(x, 19.4, 1.15, '#3a3f45', edge='#14171a', ew=.2)
                p.disc(x, 19.4, .42, '#5a6066')
            for n, x in enumerate(np.arange(-41.8, 40, 10.4)):    # hammocks
                p.line([(x - 3.4, 23.4), (x - 2, 21.4), (x, 20.7), (x + 2, 21.4), (x + 3.4, 23.4)], '#d9caa2', .75)
            p.box(-60, 25, -37, 41, p.shade(0, 41, 0, 25, [(0, '#6a2c2a'), (1, '#8a4a34')]))      # the great cabin
            p.box(-60, 32.6, -36, 33.4, LIGHT, edge='#2a180e', ew=.1)
            p.box(-37, 25, -15, 33.6, '#6a4a34')
            for y in (26.6, 34.6):
                for x in (-58.4, -55.6):
                    p.box(x, y, x + 2.2, y + 4.6, '#bfe6ee', edge='#e0b04a', ew=.3)
            p.box(-51, 24.6, -43, 27.6, '#5a3420', edge='#1c100a', ew=.2)
            p.box(-51.6, 27.4, -42.4, 28, '#a07a4a')
            p.poly([(-50, 28), (-45, 28), (-44.4, 28.4), (-50.4, 28.4)], '#efe3c6')
            p.box(-33, 24.6, -20, 26.4, '#7a5230')
            for x in (-32, -26):
                p.box(x, 26.4, x + 5, 27.4, '#d9caa2')
            for x, y in ((-47, 31), (-47, 39), (-26, 32), (-30, 22), (-8, 22), (14, 22), (36, 22), (-30, 13), (10, 13)):
                p.lamp(x, y, 9, (1, .76, .38), .55)
                p.disc(x, y, .4, '#ffe9b0')
            for x in (38, 48):
                p.box(x, 25, x + 7, 26.2, '#7a5230')
        p.poly(cave, None, edge='#d9a868', ew=.5)
        for x0, x1, y in ((-61, -36, 42.6), (-36, -14, 35.6), (-14, 36, 28.6), (36, 62, 34.2)):
            p.line([(x0, y), (x1, y)], LIGHT, .8)
        p.box(12, 24.4, 24, 26.6, '#7a5230', edge='#2a180e', ew=.2)
    return Art(-68, -2, 96, 126, 13, paint, grain=.05)


def chest(p, x, y, s=1., open_=True):
    with p.at(x, y, scale=s):
        if open_:
            p.poly([(-4.6, 3.4), (4.6, 3.4), (5.0, 6.4), (-5.0, 6.4)], '#5a3420', edge='#e0b04a', ew=.3)
            heap(p, 0, 3.0, 8.4, 2.4, 60, 5, .55)
            p.lamp(0, 4.2, 8, (1, .82, .35), .55)
        p.box(-4.6, 0, 4.6, 3.5, '#7a4a28', edge='#2a180e', ew=.3)
        for q in (-3.2, 3.2):
            p.box(q - .45, 0, q + .45, 3.5, '#e0b04a')
        p.box(-.7, 1.4, .7, 3.0, '#e0b04a', edge='#7a4a14', ew=.12)


def black_flag(p, x, y, h, t):
    w = h * 1.5
    wave = lambda u: h * .09 * math.sin(u * 6 - t * 6) * (.3 + u)
    us = np.linspace(0, 1, 14)
    p.poly([(x - w * u, y + h + wave(u)) for u in us] + [(x - w * u, y + wave(u)) for u in us[::-1]], '#0e0c10', edge='#3a3640', ew=h * .02)
    cx, cy = x - w * .5, y + h * .54 + wave(.5)
    for s in (-1, 1):
        p.line([(cx - s * h * .28, cy - h * .32), (cx + s * h * .28, cy + h * .04)], '#f2efe6', h * .07)
    p.disc(cx, cy + h * .08, h * .19, '#f2efe6')
    p.box(cx - h * .10, cy - h * .16, cx + h * .10, cy, '#f2efe6', r=h * .03)
    for s in (-1, 1):
        p.disc(cx + s * h * .075, cy + h * .07, h * .05, '#0e0c10')


def sun(f, low='#ffe2b0', mid='#6fc3e0', top='#1f6fb8'):
    f.sky([(-60, '#04323c'), (SEA - .1, '#1fa3a8'), (SEA, low), (60, mid), (220, top)])
    f.puffs(-20, 120, 22, 10, 260, 26, '#ffffff', .42, .03, drift=30, seed=4)


def waves(f, y=SEA, tone='#18929c', deep='#04323c', a=.86, x0=-260, x1=260, foam='#eafffb', amp=1., back=False):
    with f.world() as p:
        q = [(x, y + amp * (1.1 * math.sin(x * .10 + f.t * 1.7) + .6 * math.sin(x * .23 - f.t * 2.3))) for x in np.linspace(x0, x1, 170)]
        p.poly(q + [(x1, y - 300), (x0, y - 300)], p.shade(0, y, 0, y - 90, [(0, tone, a), (1, deep, 1)]))
        p.line(q, foam, .55 * amp, .85)


def crew(p, t, xs, y, h=5.8, arms=(-1.2, -1.2), seed=0, step=0.):
    for n, x in enumerate(xs):
        k = n + seed
        pirate(p, x, y, h, COATS[k % 7], HATS[k % 6], a=arms(k) if callable(arms) else arms, face=1 if k % 2 else -1, beard=HAIR[k % 6], step=step * math.sin(t * 6 + k))


# --- pictures ----------------------------------------------------------------------------------
def opening(f, u=0.):
    f.view(6, 52, 7.4 + .4 * u, 800)
    sun(f)
    waves(f, amp=.7, a=1.)
    f.art(inside(), 0, 0, 1.2 * math.sin(f.t * 1.3))
    with f.world() as p:
        black_flag(p, 1, 112, 13, f.t)
        crew(p, f.t, (-6, 4, 30), DECK, seed=2, arms=lambda k: (1.1 + .3 * math.sin(f.t * 7 + k), -1.2))
        pirate(p, -40, 25, 5.8, '#7a1c24', 'gold', a=(-1.2, .2))
    waves(f, 11, a=.72, amp=1.2)
    f.bloom(.35, 205)
    c = f.s.c
    from studio.cut import Pen
    c.save()                                                      # the man himself, right in front of us
    c.translate(540, 1312)
    c.scale(1, -1)
    p = Pen(c)
    p.poly([(-560, 14), (560, 14), (560, -640), (-560, -640)], p.shade(0, 14, 0, -300, [(0, '#8a5a34'), (.12, '#5a3820'), (1, '#1c100a')]))
    for x in range(-540, 560, 120):
        p.line([(x, 12), (x * 1.5, -620)], '#2a180e', 6)
    p.line([(-560, 14), (560, 14)], '#c98f58', 8)
    p.lamp(150, 120, 460, (1, .8, .35), .45)
    heap(p, 210, 0, 560, 250, 260, 3, 27)
    pirate(p, -190, 4, 560, '#7a2c2c', 'tri', peg=True, a=(-2.15, .35 + .12 * math.sin(f.t * 5)), face=1, lean=2 * math.sin(f.t * 2))
    p.line([(-330, 8), (-296, 300)], '#5a3420', 22)                # crutch
    p.line([(-340, 302), (-252, 296)], '#5a3420', 24)
    r = np.random.default_rng(8)
    for a, b, d in r.random((16, 3)):                              # and more keeps coming
        v = (b + f.t * (.8 + .4 * d)) % 1
        coin(p, 60 + 330 * a, mix(900, 160, v * v), 25, .35 + .65 * abs(math.sin(f.t * 7 + 20 * b)))
    c.restore()


def parchment(p, x0, y0, x1, y1):
    r = np.random.default_rng(4)
    xs, ys = np.linspace(x0, x1, 22), np.linspace(y0, y1, 30)
    j = lambda: .16 * (r.random() - .5)
    pts = [(x, y1 + j()) for x in xs] + [(x1 + j(), y) for y in ys[::-1]] + [(x, y0 + j()) for x in xs[::-1]] + [(x0 + j(), y) for y in ys]
    p.poly([(x + .25, y - .25) for x, y in pts], '#0a0604', .5)
    p.poly(pts, p.shade(x0, y1, x1, y0, [(0, '#f3e2b6'), (.6, '#e6cd96'), (1, '#c9a868')]), edge='#7a5a2c', ew=.07)


def print_(p, text, x, y, size, tone, align='c'):
    c = p.c
    c.save()
    c.translate(x, y)
    c.scale(1, -1)
    c.select_font_face('Anton')
    c.set_font_size(size)
    w = c.text_extents(text)[4]
    c.move_to(-w / 2 if align == 'c' else 0, 0)
    c.set_source_rgb(*[int(tone[k:k + 2], 16) / 255 for k in (1, 3, 5)])
    c.show_text(text)
    c.restore()


def table(f):
    f.sky([(-14, '#1c0f0a'), (0, '#5a3822'), (12, '#22120c')])
    with f.world() as p:
        for y in np.arange(-13, 13, 2.1):
            p.box(-9, y, 9, y + 2.04, p.shade(0, y + 2, 0, y, [(0, '#6a4428'), (1, '#4a2c1a')]))
        p.lamp(-3.5, 5, 9, (1, .76, .4), .6)


def contract(f, mark=None, say=1.):
    table(f)
    with f.world() as p:
        parchment(p, -4.7, -4.0, 4.7, 7.1)
        print_(p, 'ARTICLES', 0, 5.75, 1.25, '#5a1410')
        p.line([(-3.6, 5.35), (3.6, 5.35)], '#5a1410', .06)
        r = np.random.default_rng(7)
        for n, num in enumerate(('I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI')):
            y = 4.62 - n * .52
            hot = mark == num
            if hot:
                p.box(-4.3, y - .16, 4.3, y + .44, '#ffd05a', .75)
            print_(p, num, -4.1, y, .42, '#8a1c14', 'l')
            x = -3.0
            while x < 3.8:
                w = .2 + .6 * r.random()
                p.line([(q, y + .13 + .06 * math.sin(q * 26 + n)) for q in np.linspace(x, min(4.1, x + w), 9)], '#3a2418', .05)
                x += w + .14


def draw(f):
    i, n = f.i, f.q[f.i][1] - f.q[f.i][0]
    if i in (0, 13):
        opening(f, cl(f.t / 3) if i == 0 else 0)
        if i == 0:
            f.big(0, 'LOSE A LEG,', 300, 170, WHITE, delay=-.3)
            f.big(0, 'GET PAID', 475, 190, GOLD, delay=-.3)
    elif i == 1:
        u = f.since(1)
        f.view(8 + 3 * u, SEA, 5.25, 990)
        sun(f)
        waves(f, amp=.8, a=1.)
        f.art(skin(), 0, .8 * math.sin(f.t * 1.5), 1.6 * math.sin(f.t * 1.2))
        with f.world() as p:
            black_flag(p, 1, 113, 14, f.t)
        waves(f, 11, a=.80, amp=1.3)
        with f.world() as p:
            for k in range(6):
                p.disc(60 + 3 * k, 13 + 2.5 * math.sin(f.t * 5 + k), 3.4 - .3 * k, '#ffffff', .55)
        count = int(400 * ss((u - .30 * n) / (.55 * n)))
        with f.world() as p:
            for q in range(count):                                 # every prize is one little ship on the water below
                x = f.cx - 97.5 + (q % 40) * 5.0
                y = 2 - (q // 40) * 5.15
                p.poly([(x - 1.9, y + 1), (x + 1.9, y + 1), (x + 1.3, y - .5), (x - 1.3, y - .5)], '#ffd08a')
                p.poly([(x - 1.4, y + 1.4), (x + 1.3, y + 1.4), (x + .8, y + 3.6), (x - .8, y + 3.6)], '#ffffff')
        f.bloom(.3, 215)
        f.hud('CAPTURED BY 1722', f'{count}' + ('+' if count >= 400 else ''), 'SHIPS')
    elif i == 2:
        f.view(0, .55, 99 + 4 * f.k(2, 0, n), 900)
        contract(f)
        with f.world() as p:
            r = np.random.default_rng(12)
            for q in range(9):                                     # signatures and crosses
                k = f.k(2, .30 * n + .07 * n * q, .18)
                x, y = -3.7 + (q % 3) * 2.75, -1.72 - (q // 3) * .76
                if k > 0:
                    if q % 3 == 1:
                        p.line([(x, y), (x + .5 * k, y + .42 * k)], '#1c1a3a', .09)
                        p.line([(x, y + .42), (x + .5 * k, y + .42 - .42 * k)], '#1c1a3a', .09)
                    else:
                        z = r.random()
                        p.line([(x + 1.7 * v, y + .2 + .22 * math.sin(v * (15 + 8 * z)) * (1 - .5 * v)) for v in np.linspace(0, k, 30)], '#1c1a3a', .07)
                    if q == 8 or f.k(2, .30 * n + .07 * n * (q + 1), .18) <= 0:
                        qx, qy = x + 1.7 * k, y + .2
                        p.line([(qx, qy), (qx + .5, qy + .9)], '#3a2418', .09)
                        p.poly([(qx + .45, qy + .8), (qx + 1.1, qy + 1.6), (qx + 1.9, qy + 3.4), (qx + 1.0, qy + 2.6), (qx + .55, qy + 1.5)], '#f7f4ea', edge='#8a8272', ew=.04)
        f.bloom(.3, 215)
        f.big(2, 'SIGN HERE', 178, 124, GOLD, delay=.3 * n)
    elif i == 3:
        f.view(5, 28.6, 42, 960)
        sun(f)
        waves(f, a=1.)
        f.art(inside(), 0, 0)
        votes = 0
        with f.world() as p:
            for q, x in enumerate(np.linspace(-6.3, 16.3, 10)):
                up = f.k(3, .38 * n + .045 * n * q, .16)
                votes += up > .5
                on_hatch = 11.4 < x < 24
                pirate(p, x, DECK + (2.0 if on_hatch else 0) + .5 * up * abs(math.sin(f.t * 6 + q)) * .4, 6 if q != 3 else 6.2, COATS[q % 7] if q != 3 else '#7a1c24', HATS[q % 6] if q != 3 else 'gold',
                       a=(-1.2, mix(-1.2, 1.45, up)), face=1 if q % 2 else -1, beard=HAIR[q % 6])
        f.bloom(.3, 210)
        f.hud('RULE 1', f'{votes} OF 10', 'VOTES')
    elif i == 4:
        f.view(0, 0, 100, 900)
        table(f)
        with f.world() as p:
            p.disc(0, -.6, 4.6, '#0a0604', .5)
            p.disc(0, -.4, 4.5, p.shade(-4, 4, 4, -5, [(0, '#a8744a'), (1, '#6a4428')]), edge='#2a180e', ew=.22)     # a barrel head
            for x in (-3, -1.5, 0, 1.5, 3):
                p.line([(x, -.4 - (4.4 ** 2 - x * x) ** .5), (x, -.4 + (4.4 ** 2 - x * x) ** .5)], '#4a2c1a', .06)
            for q, (x, y, a, suit) in enumerate(((-2.5, 1.2, 24, 0), (-1.3, 1.5, 8, 1), (0, 1.5, -8, 0))):
                with p.at(x, y, a):
                    p.box(-.72, -1.05, .72, 1.05, '#f7f1e0', edge='#5a4a34', ew=.05, r=.1)
                    tone = '#a02a1c' if suit == 0 else '#1c1a22'
                    p.poly([(0, .42), (.34, 0), (0, -.42), (-.34, 0)], tone)
                    p.disc(-.46, .78, .1, tone)
                    p.disc(.46, -.78, .1, tone)
            roll = 1 - f.k(4, 0, .5 * n)
            for x, y, v in ((1.5, -1.6, (1, 0, 1)), (2.8, -.8, (1, 1, 1))):
                with p.at(x - 3 * roll, y + 1.4 * abs(math.sin(roll * 7)) * roll, 18 + 420 * roll):
                    p.box(-.52, -.52, .52, .52, '#fbf7ec', edge='#5a4a34', ew=.05, r=.12)
                    for q in ((-.26, .26), (0, 0), (.26, -.26)):
                        p.disc(*q, .10, '#1c1a22')
            for x, y in ((-2.6, -1.9), (-1.7, -2.5), (-2.0, -1.5), (-.6, -3.0)):
                coin(p, x, y, .46)
        f.bloom(.3, 215)
        k = f.k(4, .52 * n, .16)
        if k > 0:
            c, s = f.s.c, mix(1.7, 1, k)
            for w, tone in ((86, (.02, .02, .05)), (56, RED)):
                for d in (-1, 1):
                    c.set_line_cap(1)
                    c.set_source_rgba(*tone, k)
                    c.set_line_width(w * s)
                    c.move_to(540 - 330 * s, 930 - d * 330 * s)
                    c.line_to(540 + 330 * s, 930 + d * 330 * s)
                    c.stroke()
        f.hud('RULE 3', 'NO DICE', 'AND NO CARDS FOR MONEY')
    elif i in (5, 6):
        below = i == 5
        cx, cy, z = f.track([(5, (-9, 20.5, 38)), (6, (2.6, 28.4, 40))], .8)
        f.view(cx, cy, z, 900)
        dark = f.k(5, .55 * n, .3) if below else 1.
        f.sky([(-60, '#020810'), (SEA, '#0c2a3e'), (SEA + .1, '#3a5a7c'), (60, '#13244a'), (200, '#070c22')], 1.)
        with f.world() as p:
            p.lamp(26, 58, 26, (.85, .92, 1), .7)
            p.disc(26, 58, 4.4, '#f4f7fb')
            p.disc(24.8, 59, .9, '#cfd8e4')
            p.disc(27.4, 56.8, .6, '#cfd8e4')
        waves(f, a=1., tone='#14405a', deep='#020810', foam='#a9c9de')
        g = mix(1, .34, dark)
        f.art(inside(), 0, 0, tone=(g, g * 1.02, g * 1.16))
        with f.world() as p:
            for q, x in enumerate(np.arange(-41.8, 40, 10.4)):     # sleepers
                p.line([(x - 2.3, 21.6), (x, 21.0), (x + 2.0, 21.6)], COATS[q % 7] if dark < .5 else '#10141f', 1.0)
                p.disc(x + 2.6, 22.1, .52, '#d9a77e' if dark < .5 else '#1a1a24')
            for q, x in enumerate((-19.4, -8.8, 1.4)):             # candles on the lockers
                out = f.k(5, (.50 + .07 * q) * n, .12) if below else 1.
                p.box(x - 1.6, GUNS, x + 1.6, GUNS + 1.6, '#5a3420' if dark < .5 else '#120d0c')
                p.box(x - .22, GUNS + 1.6, x + .22, GUNS + 2.9, '#efe3c6' if dark < .5 else '#3a3a44')
                if out < 1:
                    p.lamp(x, GUNS + 3.4, 7 * (1 + .08 * math.sin(f.t * 12 + q)), (1, .74, .34), .8 * (1 - out))
                    p.poly([(x - .2, GUNS + 2.9), (x, GUNS + 3.9), (x + .2, GUNS + 2.9)], '#ffe9a8', 1 - out)
                elif below:
                    for w in range(4):
                        v = (f.t * .7 + w / 4) % 1
                        p.disc(x + .3 * math.sin(v * 9 + q), GUNS + 3 + 2.6 * v, .12 + .3 * v, '#c9d3e0', .4 * (1 - v))
            if below:
                pirate(p, -13.4, GUNS, 5.8, '#2f4f6a' if dark < .5 else '#1a2636', 'cap', a=(-1.2, .1), beard='#3a2214')
        if not below:
            with f.world() as p:
                for q, x in enumerate((-8.6, -5.0, -1.2, 4.6, 8.2, 13.6)):
                    drink = .5 + .5 * math.sin(f.t * 2.6 + q * 1.7)
                    seat = 2.0 if 12 < x < 24 else 0
                    pirate(p, x, DECK + seat, 6.0, ('#23344a', '#2a2c44', '#2c3a3a', '#3a2a44')[q % 4], HATS[q % 6], a=(-1.2, mix(-.2, 1.0, drink)), face=1 if q % 2 else -1,
                           beard=HAIR[q % 6], bottle=True, lean=4 * math.sin(f.t * 1.4 + q))
            for q in range(4):
                v = (f.t * .3 + q / 4) % 1
                f.label('HIC', -5 + q * 5.6 + 1.0 * math.sin(v * 6), 32.0 + 5 * v, 54, (.8, .9, 1), .8 * (1 - v))
        f.bloom(.5, 170)
        if below:
            f.hud('RULE 4', "8 O'CLOCK" if dark > .3 else '7:59', 'CANDLES OUT')
        else:
            f.big(6, 'IN THE DARK', 300, 170, SKY, delay=.55 * n)
    elif i == 7:
        rest = f.k(7, .5 * n, .35)
        f.view(-24, 39.6, 45, 900)
        sun(f, '#ffd0a0', '#e58a6a', '#5a4a8a')
        waves(f, a=1.)
        f.art(inside(), 0, 0, tone=(1, .92, .86))
        with f.world() as p:
            for x in (-35.4, -12.6):
                p.line([(x, 35.4), (x, 44)], DARK, .7)
            for q, x in enumerate((-29.5, -24, -18.5)):
                if rest < .5:
                    pirate(p, x, 35.6 + .25 * abs(math.sin(f.t * 8 + q)), 6.2, COATS[q + 1], HATS[q], a=(-.4 if q != 2 else -.1 + .5 * math.sin(f.t * 16), .2 + .28 * math.sin(f.t * 12 + q)), beard=HAIR[q])
                    if q == 0:                                     # fiddle, horn, drum
                        p.disc(x + 1.3, 40.6, .62, '#a0522a', edge='#3a1a0c', ew=.1)
                        p.disc(x + 2.1, 40.9, .46, '#a0522a', edge='#3a1a0c', ew=.1)
                        p.line([(x + 2.3, 41), (x + 3.8, 41.6)], '#3a1a0c', .22)
                        p.line([(x + .8 + math.sin(f.t * 12), 41.8), (x + 2.6 + math.sin(f.t * 12), 39.6)], '#efe3c6', .12)
                    elif q == 1:
                        p.poly([(x + .5, 41.1), (x + 3.2, 40.6), (x + 4.2, 41.6), (x + 4.2, 39.5), (x + 3.2, 40.2), (x + .5, 40.8)], '#ffd05a', edge='#8a5a14', ew=.1)
                    else:
                        p.box(x - 1.5, 36.7, x + 1.5, 38.8, '#b0392c', edge='#ffd05a', ew=.22)
                else:
                    y = 37.4 + q * 1.9
                    p.line([(-35.2, y + 3.4), (-31, y + .5), (-24, y - .3), (-17, y + .5), (-12.8, y + 3.4)], '#efe3c6', .9)
                    p.line([(-28.4, y + .6), (-24, y + .2), (-20, y + .6)], COATS[q + 1], 1.5)
                    p.line([(-20, y + .6), (-17.4, y + 1.0)], '#1c1210', 1.0)
                    p.disc(-29.8, y + 1.0, .62, '#d9a77e')
                    p.poly([(-30.6, y + 1.2), (-29.4, y + 1.8), (-30.4, y + 2.0)], '#b0392c')
        if rest < .5:
            for q in range(6):
                v = (f.t * .55 + q / 6) % 1
                sx, sy = f.px(-28 + q * 2.4 + math.sin(v * 7), 42.5 + 8 * v)
                f.s.dot(sx, sy, 15, (1, .92, .6), 1 - v)
                f.s.c.set_source_rgba(1, .92, .6, 1 - v)
                f.s.c.set_line_width(6)
                f.s.c.move_to(sx + 13, sy)
                f.s.c.line_to(sx + 13, sy - 56)
                f.s.c.line_to(sx + 34, sy - 42)
                f.s.c.stroke()
        else:
            for q in range(5):
                v = (f.t * .45 + q / 5) % 1
                f.label('Z', -28 + 3 * v + q * .3, 44 + 7 * v, 56 + 30 * v, WHITE, (1 - v) * rest)
        f.bloom(.35, 205)
        f.hud('RULE 11', 'SUNDAY' if rest > .5 else 'SATURDAY', 'DAY OFF' if rest > .5 else 'PLAY ON')
    elif i == 8:
        f.view(0, 3.6, 62, 900)
        f.sky([(-12, '#1c100a'), (0, '#4a3020'), (14, '#1a0f0c')])
        with f.world() as p:
            for x in range(-10, 11, 3):
                p.box(x, 0, x + .5, 20, '#2f1c12')
            p.box(-12, -14, 12, 0, p.shade(0, 0, 0, -9, [(0, '#8a5a34'), (.1, '#5a3820'), (1, '#160c08')]))
            p.lamp(0, 9, 12, (1, .78, .4), .6)
            chest(p, 0, 7.6, .62)
            p.box(-3.4, 7.0, 3.4, 7.6, '#a07a4a', edge='#2a180e', ew=.12)
            for x in (-3, 3):
                p.box(x - .2, 0, x + .2, 7.0, '#5a3420')
            for q in range(6):
                x = -6.9 + q * 2.75
                cap = q == 0
                pirate(p, x, 0, 4.4 if not cap else 4.9, '#7a1c24' if cap else COATS[q], 'gold' if cap else HATS[q], a=(-1.2, -.3), beard=HAIR[q % 6], face=1)
                for m in range(2 if cap else 1):
                    k = f.k(8, (.30 + .05 * q + (.38 if m else 0)) * n, .3)
                    if k > 0:
                        bx, by = x + (.55 if cap else .9) + m * .95, .1
                        px_, py_ = mix(0, bx, k), mix(9.6, by, k) + 3 * 4 * k * (1 - k) * .4
                        for w in range(5):
                            coin(p, px_ + .05 * math.sin(w * 4), py_ + .24 * w, .42, .42)
        f.bloom(.4, 195)
        f.label('CAPTAIN', -6.6, 5.7, 62, GOLD, 1)
        f.label('CREW', 2.6, 5.7, 62, WHITE, 1)
        f.big(8, '2 SHARES', 290, 190, GOLD, 'EVERY SAILOR GETS ONE', .60 * n)
    elif i == 9:
        f.view(0, 0, 100, 900)
        z = f.k(9, .02, .4)
        if f.since(9) < .44 * n:
            f.view(-1.9 * z, .60, mix(103, 200, z), 900)
            contract(f, 'IX')
            f.bloom(.3, 215)
        else:
            u = f.since(9, .44 * n)
            table(f)
            with f.world() as p:
                p.box(-5.1, -4.15, 5.1, 4.55, '#120a08', .55, r=.3)
                m = int(800 * ss(u / (.42 * n)))
                for q in range(m):                                 # all eight hundred of them
                    x, y = -4.75 + (q % 32) * .306, -3.9 + (q // 32) * .342
                    p.disc(x, y, .145, '#d9dee4', edge='#6a737c', ew=.035)
            f.bloom(.35, 200)
            f.hud('LOSE A LIMB', f'{m}', 'PIECES OF EIGHT')
    elif i == 10:
        f.view(0, 4.4, 74, 900)
        f.sky([(-12, '#0a2a34'), (0, '#8fd3e0'), (.1, '#bfe6ee'), (16, '#3f8fc4')])
        with f.world() as p:
            p.box(-9, -14, 9, 0, p.shade(0, 0, 0, -8, [(0, '#c9a070'), (.05, '#a87a4a'), (1, '#2a180e')]))
            for x in range(-9, 10):
                p.line([(x, 0), (x * 2.2, -12)], '#6a4428', .05)
            p.box(-9, 2.3, 9, 2.7, '#8a5a34', edge='#3a2214', ew=.06)
            for x in range(-8, 9, 2):
                p.box(x - .14, 0, x + .14, 2.4, '#8a5a34', edge='#3a2214', ew=.05)
            scrub = .5 * math.sin(f.t * 7)
            with p.at(-3.6, 0):                                    # the honest man is on his knees with a brush
                p.line([(-1.5, .25), (-.2, .3), (.1, 1.5)], '#d9d0b8', .5)
                p.line([(.1, 1.5), (1.3, 2.35)], '#3f5a78', .95)
                p.line([(1.3, 2.35), (1.7 + scrub, 1.2), (1.9 + scrub, .5)], '#3f5a78', .36)
                p.disc(1.95, 2.85, .48, '#d9a77e')
                p.poly([(1.5, 3.0), (2.45, 3.0), (2.3, 3.4), (1.6, 3.4)], '#efe3c6')
                p.box(1.5 + scrub, .12, 2.5 + scrub, .42, '#a07a4a', edge='#3a2214', ew=.05)
                p.poly([(-2.9, 0), (-1.9, 0), (-1.75, 1.2), (-3.05, 1.2)], '#7a8894', edge='#3a434a', ew=.06)
                for q in range(5):
                    p.disc(1.4 + q * .3 + scrub, .12, .14 + .04 * (q % 2), '#ffffff', .85)
            heap(p, 4.1, 0, 5.0, 3.2, 150, 3, .30, '#e3e8ee', '#8b939b')
            for q in range(5):
                k = eo(cl((f.since(10) - (.36 + .09 * q) * n) / .22))
                if k > 0:
                    with p.at(-5.2 + q * 2.6, 7.7, scale=k):
                        p.box(-1.1, -1.15, 1.1, 1.15, '#fbf7ec', edge='#3a2214', ew=.08, r=.1)
                        p.box(-1.1, .55, 1.1, 1.15, '#a02a1c', r=.1)
                        print_(p, 'YEAR', 0, .70, .40, '#ffffff')
                        print_(p, str(q + 1), 0, -.85, 1.35, '#1c1a22')
        f.label('800 COINS', 4.1, 3.7, 66, GOLD, 1)
        f.bloom(.25, 220)
        f.big(10, '5+ YEARS OF PAY', 310, 150, GOLD, delay=.55 * n)
    elif i == 11:
        f.view(0, 4.2, 74, 900)
        f.sky([(-12, '#1c100a'), (0, '#5a3a24'), (14, '#24140e')])
        with f.world() as p:
            for y in np.arange(0, 14, 1.4):
                p.box(-9, y, 9, y + 1.34, p.shade(0, y + 1.3, 0, y, [(0, '#6a4630'), (1, '#4a3020')]))
            p.box(-9, -14, 9, 0, p.shade(0, 0, 0, -8, [(0, '#8a5a34'), (.08, '#5a3820'), (1, '#160c08')]))
            p.box(-5.6, 5.0, -3.4, 7.2, '#8fd3e0', edge='#2a180e', ew=.2)
            p.box(3.4, 5.0, 5.6, 7.2, '#8fd3e0', edge='#2a180e', ew=.2)
            p.lamp(0, 8.4, 9, (1, .78, .4), .65)
            k = f.k(11, .45 * n, .3)
            pirate(p, -4.6, 0, 6.2, '#7a2c2c', 'tri', peg=True, a=(-1.2, .1))
            heap(p, -1.9, 0, 3.3, 2.9, 90, 3, .30)
            pirate(p, 2.2, 0, 6.2, '#2f4f6a', 'cap', a=(-1.2, .35 + .12 * math.sin(f.t * 6)), bandage=True, beard='#8a5a2c')
            for q in range(int(5 * k)):
                coin(p, 5.2 + .06 * math.sin(q * 5), .18 + .22 * q, .40, .42)
        f.bloom(.35, 200)
        f.label('LEG', -3.4, 7.5, 84, GOLD, 1)
        f.label('SMALL CUT', 3.0, 7.5, 84, WHITE, k)
        f.big(11, 'PRICE LIST', 280, 170, GOLD)
    else:
        u = f.since(12)
        f.view(0, 44, 5.0, 900)
        f.shake(6)
        f.sky([(-90, '#03090e'), (SEA - .1, '#173038'), (SEA, '#8a9490'), (60, '#4a565e'), (210, '#1c232c')])
        f.puffs(0, 130, 50, 24, 420, 60, '#20262e', .6, .06, drift=60, seed=3)
        waves(f, 15, a=1., tone='#2a5058', deep='#03090e', foam='#cfdede', amp=2.2)
        roll = 3 * math.sin(f.t * 1.6)
        gone = ss((u - .62 * n) / (.6 * n))
        f.art(skin(), -44, -4 - 10 * gone, roll - 7 * gone, .94, tone=(.62, .60, .62))
        with f.world() as p:
            with p.at(-44, -4 - 10 * gone, roll - 7 * gone, .94):
                black_flag(p, 1, 113, 14, f.t)
        navy(f, 58, -2, -roll * .7)
        t0 = f.q[12][0]
        for q in range(9):
            t1 = t0 + .22 + q * .19
            v = f.t - t1
            if 0 < v < 1.1:
                x, y = 24 + (q * 5 % 13) * .8, 20 + q % 3 * 2
                f.fire(x, y, 10, 5, 7, 7 * max(0, 1 - v * 3), max(0, 1 - v * 3), seed=q + 1)
                f.puffs(x - 9 * v, y + 2, 12, 9, 14, 6, '#d9dcd8', .6 * (1 - v / 1.1), .9, seed=q)
                f.burst(-10 - (q * 7 % 30), 24 + q % 4 * 5, t1 + .16, 22, 44, '#8a5a34', 1.1, 1.0, seed=q + 4)
        waves(f, 8, a=.84, tone='#1f424a', deep='#03090e', foam='#cfdede', amp=2.6)
        f.rain(150, 260, .18, '#dfe8ea', 200, -60, -130, 130, .5, 5, .22)
        f.bloom(.45, 185)
        f.hud('HMS SWALLOW ATTACKS', 'FEB 1722', 'OFF WEST AFRICA', (.8, .9, 1))


@functools.lru_cache(None)
def navy_art():
    def paint(p):
        with p.at(14, 0, 0, 1, sx=-1):
            rig(p)
            p.poly(HULL, p.shade(0, 42, 0, 0, [(0, '#3a4048'), (1, '#1a1e24')]), edge='#0a0c10', ew=.8)
            with p.clip(HULL):
                p.box(-64, 16.2, 64, 23.6, '#d9b04a')
                for x in np.arange(-47, 50, 10.4):
                    p.box(x - 1.9, 17.4, x + 1.9, 21.6, '#120a08')
                    p.disc(x, 19.4, 1.1, '#5a6066')
                for x in np.arange(-56, -38, 4.6):
                    p.box(x, 31.4, x + 3.0, 36, '#ffd98a', edge='#0a0c10', ew=.35)
    return Art(-84, -2, 84, 126, 9, paint, grain=.06)


def navy(f, x, y, turn):
    f.art(navy_art(), x, y, turn, .94, tone=(.74, .76, .80))
    with f.world() as p:
        with p.at(x, y, turn, .94):
            p.box(12, 113, 12.8, 128, DARK)
            w = 20
            p.box(12.8, 116, 12.8 + w, 127, '#f4f6f7', edge='#2a2e34', ew=.3)            # a plain white naval flag with a red cross
            p.box(12.8 + w / 2 - 1.3, 116, 12.8 + w / 2 + 1.3, 127, '#b0202c')
            p.box(12.8, 120.3, 12.8 + w, 122.7, '#b0202c')


def cover(f):
    f.t = 1.2
    opening(f, .6)
    f.s.text('LOSE A LEG,', 540, 365, 210, WHITE, outline=.07, fit=980)
    f.s.text('GET PAID', 540, 1715, 270, GOLD, outline=.07, fit=980)


def sound(m):
    n = lambda k: m.q[k][1] - m.q[k][0]
    m.score('earth', 0, m.at(5), 1)
    m.score('earth', m.at(5), m.at(7), .25)
    m.score('earth', m.at(7), m.at(12), 1)
    m.score('fire', m.at(12), m.at(13), 1)
    m.score('earth', m.at(13), m.seconds, .8)
    m.fx(m.rush(m.at(2), 250, 2200), 0, .28)
    m.fx(m.knock(150), .10, .9)
    for k in range(12):
        m.fx(m.ping(88 + (k * 5) % 9, .35), .25 + .16 * k, .22, k / 6 - 1)
    m.fx(m.horn(1.6, 98), m.at(1) + .1, .5)
    for k in range(14):
        m.fx(m.tick(1100 + 40 * k), m.at(1) + .32 * n(1) + k * .10, .4, k / 7 - 1)
    m.fx(m.boom(1.4), m.at(1) + .85 * n(1), .7)
    for k in range(8):
        m.fx(m.rush(.16, 2500, 8000), m.at(2) + .30 * n(2) + .07 * n(2) * k, .28)
    for k in range(10):
        m.fx(m.knock(170 + 14 * k), m.at(3) + (.38 + .045 * k) * n(3), .5, k / 5 - 1)
    m.fx(m.crowd(1.4), m.at(3) + .45 * n(3), .35)
    for k in range(5):
        m.fx(m.knock(420 - 40 * k), m.at(4) + .07 + .13 * k, .4)
    m.fx(m.boom(1.5), m.at(4) + .52 * n(4), 1.0)
    m.fx(m.crack(), m.at(4) + .52 * n(4), .4)
    for k in range(3):
        m.fx(m.bell(1.6, 880), m.at(5) + .08 + .35 * k, .35)
        m.fx(m.whoosh(.35, 500, 3500, False), m.at(5) + (.50 + .07 * k) * n(5), .45)
    m.fx(m.rush(m.at(7) - m.at(6), 200, 1000), m.at(6), .25)
    for k in range(4):
        m.fx(m.clank(900 + 130 * k), m.at(6) + .3 + .45 * k, .14, k / 2 - .7)
    for k in range(8):                                             # the band, until Sunday comes
        m.fx(m.ping((74, 78, 81, 78, 83, 81, 78, 74)[k], .4), m.at(7) + .06 + .065 * n(7) * k, .4)
        m.fx(m.knock(120), m.at(7) + .06 + .065 * n(7) * k, .3)
    m.fx(m.bell(2.4, 523), m.at(7) + .52 * n(7), .4)
    for k in range(7):
        m.fx(m.clank(1300 + 90 * k), m.at(8) + (.34 + .05 * k) * n(8), .15, k / 3 - 1)
    m.fx(m.ping(79, 1.2), m.at(8) + .70 * n(8), .5)
    m.fx(m.whoosh(.6, 300, 4200), m.at(9), .5)
    m.fx(m.boom(1.6), m.at(9) + .30 * n(9), .6)
    for k in range(22):
        m.fx(m.ping(84 + (k * 7) % 12, .25), m.at(9) + (.44 + .019 * k) * n(9), .22, k / 11 - 1)
    m.fx(m.boom(2), m.at(9) + .88 * n(9), .9)
    for k in range(4):
        m.fx(m.rush(.25, 1200, 5000), m.at(10) + .1 + .45 * k, .25)
    for k in range(5):
        m.fx(m.knock(200 + 30 * k), m.at(10) + (.36 + .09 * k) * n(10), .6, k / 2 - 1)
    m.fx(m.ping(76, 1.2), m.at(10) + .82 * n(10), .4)
    m.fx(m.knock(140), m.at(11) + .1, .7, -.5)
    for k in range(4):
        m.fx(m.clank(1500), m.at(11) + .47 * n(11) + .07 * k, .14, .5)
    m.fx(m.rush(m.at(13) - m.at(12), 300, 3000), m.at(12), .5)
    for k in range(9):
        m.fx(m.explosion(1.8), m.at(12) + .22 + .19 * k, .45, (k % 3 - 1) * .7)
    m.fx(m.groan(2.0, 70, 40), m.at(12) + .6 * n(12), 1.0)
    m.fx(m.whoosh(.7, 300, 5000), m.at(13), .4)
