"""How Titanic Really Sank. A long film: one question, answered from inside the ship. Units are feet, y = 0 is the sea."""
import functools
import math

import numpy as np

from films import titanic_ship as T
from studio.cut import GOLD, GREEN, H, RED, SKY, W, WHITE, Art, Script, cl, eo, mix, sg, shot_of, ss

ID = 'titanic'
TOPIC = 'Titanic'
TITLE = 'How Titanic REALLY Sank (Inside the Ship, Minute by Minute)'
ABOUT = ('The biggest moving object ever built was sunk by holes that would fit inside your front door. Not one giant gash: six thin cuts, about 12 square feet in total. '
         'So how did that take down 52,000 tons of steel in 2 hours and 40 minutes? In this film we cut the Titanic open and follow the water, compartment by compartment. '
         'Room sizes and timing between known events are simplified.')
TAGS = ['Titanic', 'Titanic Sinking', 'How It Happened', 'Cutaway', 'Ship Disaster', 'Iceberg', '1912', 'Documentary']
SOURCES = [
    ('Six thin openings, 12 square feet, the 300-foot gash was a myth', 'https://www.nist.gov/node/1227956'),
    ('Bulkhead positions and heights, 16 compartments', 'https://www.titanicinquiry.org/USInq/USReport/AmInqRep05.php'),
    ('Four flooded forward compartments survivable, five not; pumps; the doom was sealed from the start', 'https://www.titanicinquiry.org/BOTInq/BOTReport/botRepObserv.php'),
    ('Edward Wilding on a head-on collision', 'https://timmaltin.com/2019/04/03/titanic-rammed-icerberg-head-on/'),
    ('Largest moving object, 882 ft 9 in', 'https://www.worldhistory.org/RMS_Titanic'),
    ('Staircase with a glass dome, dining saloon', 'https://www.whoi.edu/ocean-learning-hub/ocean-topics/ocean-human-lives/underwater-archaeology/rms-titanic/history-of-rms-titanic'),
    ('29 boilers, 2,240 aboard, 1,178 lifeboat places, first boat with 28, rules of the time', 'https://www.history.com/topics/early-20th-century-us/titanic'),
    ('600 tons of coal a day, 52,000 tons', 'https://www.weareteachers.com/titanic-facts/'),
    ('Engines four decks tall', 'https://titanicfacts.net/?p=1614'),
    ('Five ice warnings, three bells, five flooded compartments', 'https://www.nationalgeographic.com/history/history-magazine/article/despite-the-warning-iceberg-right-ahead-the-titanic-was-doomed'),
    ('Seven tons a second, fifteen times the pumps, calm sea', 'https://en.wikipedia.org/wiki/Sinking_of_the_Titanic'),
    ('An hour and a half: Thomas Andrews', 'https://libraryireland.com/Thomas-Andrews-Shipbuilder/Sinking-Titanic.php'),
    ('All 35 engineering staff died, lights and radio kept on', 'https://www.marinelink.com/news/celebrating-engineering343714'),
    ('2:18 a.m., the ship cracks in half; 706 survivors; 12,500 feet', 'https://www.nationalgeographic.com/culture/article/titanic-lost-found'),
    ('Californian: operator off duty at 11:30 p.m., rockets seen', 'https://www.titanicinquiry.org/BOTInq/BOTReport/botRepCalifornian.php'),
    ('Distance between the ships re-examined in 1992', 'https://assets.publishing.service.gov.uk/media/54c15bf240f0b6158d000027/MAIBReport_ReappraisalOfEvidence-SSCalifornian-Titanic-1992.pdf'),
    ('Eight musicians', 'https://www.npr.org/2012/04/13/150514628/remembering-the-titanics-intrepid-bandleader'),
    ('Carpathia at 4 a.m.', 'https://www.yahoo.com/news/photos-show-700-titanics-2-165543724.html'),
    ('A boiler on camera, September 1, 1985', 'https://www.whoi.edu/know-your-ocean/ocean-topics/ocean-human-lives/underwater-archaeology/rms-titanic/1985-discovery-of-rms-titanic/'),
    ('Lifeboats for all, 24-hour radio, ice patrol', 'https://www.mentalfloss.com/history/titanic/how-titanic-changed-maritime-safety'),
]
N = Script([
    ('open1', 'The biggest moving object ever built...|was sunk by holes *smaller than your front door.*', None, .35),
    ('open2', 'Not one giant gash. *Six thin cuts.*|About twelve square feet, all together.', None, .35),
    ('open3', 'So how does something that small|take down *fifty-two thousand tons* of steel?', None, .40),
    ('open4', "The answer isn't really the iceberg.|It's *inside* the ship.", None, .30),
    ('open5', "So let's cut her open,|and follow the water for *two hours and forty minutes.*", None, .60),

    ('tour1', 'April, 1912. This is *Titanic.*', 'April, nineteen twelve. This is Titanic.', .25),
    ('tour2', 'From end to end,|almost *three football fields.*', None, .35),
    ('tour3', 'Slice off her side,|and she looks like a *city.*', None, .30),
    ('tour4', 'At the top: *first class.*|A grand staircase under a dome of glass.', None, .25),
    ('tour5', 'A dining room that runs|the full *width* of the ship.', None, .25),
    ('tour6', 'And, new for a ship:|a heated *swimming pool.*', None, .30),
    ('tour6b', 'There are even *four elevators.*', None, .30),
    ('tour7', 'Go down, and the rooms get smaller.|The bunks get closer.', None, .30),
    ('tour8', 'And at the very bottom: *fire.*|Twenty-nine giant boilers,', 'And at the very bottom: fire. Twenty-nine giant boilers,', .10),
    ('tour9', 'eating more than|*six hundred tons* of coal a day.', None, .30),
    ('tour10', 'They feed two engines,|each one as tall as *four decks.*', None, .30),
    ('tour11', 'Around *2,240 people* are on board.|Keep that number in mind.', 'Around two thousand two hundred forty people are on board. Keep that number in mind.', .60),

    ('wall1', 'Now look at *these.*|Fifteen steel walls.', None, .30),
    ('wall2', 'They split the ship|into *sixteen* separate boxes.', None, .30),
    ('wall3', 'If one box fills with water,|the water is supposed to *stay there.*', None, .30),
    ('wall4', 'So Titanic can lose the first box.|The first two. *Even the first four.*', None, .25),
    ('wall5', 'Her nose dips...|and she *still floats.*', None, .35),
    ('wall6', "It's a brilliant idea.|With one quiet *flaw.*", None, .35),
    ('wall7', 'The walls *stop.*', None, .30),
    ('wall8', 'Seven of them end at the same deck,|not far above the water outside.', None, .30),
    ('wall9', 'Over that line, nothing is sealed.|It is just... *open.*', None, .35),
    ('wall10', 'On a normal day,|that does not matter *at all.*', None, .60),

    ('ice1', 'Sunday, *April 14.*|The radio room keeps getting messages.', 'Sunday, April fourteenth. The radio room keeps getting messages.', .25),
    ('ice2', 'Ice. Ice. More ice.|By evening, there have been *five warnings.*', None, .30),
    ('ice3', 'Titanic does not slow down.|She is doing more than *twenty knots.*', None, .35),
    ('ice4', 'The night is clear. No moon.|The sea is as flat as *glass.*', None, .30),
    ('ice5', "That sounds safe.|It's the *opposite.*", None, .30),
    ('ice6', 'No waves means no white foam|around the bottom of an iceberg.', None, .30),
    ('ice7', '*11:39 p.m.*|A lookout sees a black shape.', 'Eleven thirty-nine P M. A lookout sees a black shape.', .30),
    ('ice8', 'He rings the bell *three times.*|Something. Straight ahead.', None, .70),
    ('ice9', 'The ship begins to turn.|Slowly. *Too slowly.*', None, .30),
    ('ice10', 'They have about|*thirty-seven seconds.*', None, .60),
    ('ice11', 'And she almost makes it.', None, .90),
    ('ice12', '*11:40.*|Most passengers barely feel a thing.', 'Eleven forty. Most passengers barely feel a thing.', .60),

    ('cut1', 'But below the water,|the ice has been *scraping* along her side.', None, .30),
    ('cut2', 'For decades, everyone pictured|one gash, *three hundred feet* long.', None, .30),
    ('cut3', 'Then researchers scanned the wreck.|They found *six narrow slits.*', None, .30),
    ('cut4', 'Push them all together,|and you get this. *Twelve* square feet.', None, .30),
    ('cut5', 'A front door is about *twenty.*', None, .35),
    ('cut6', 'So the holes are small.|But they are in the *worst* possible place.', None, .30),
    ('cut7', 'Low. Under water.|And in a *row.*', None, .30),
    ('cut8', 'Box one. Box two.|Three. Four...', None, .30),
    ('cut9', '*Five.*', None, .60),
    ('cut10', 'Water comes in at roughly|*seven tons* every second.', None, .30),
    ('cut11', "The pumps are running.|It's coming *fifteen times* faster.", None, .60),

    ('math1', 'Around midnight, the captain|sends for one man.', None, .25),
    ('math2', '*Thomas Andrews.*|He led the design of this ship.', None, .30),
    ('math3', 'He goes below. He looks.|And he *counts.*', None, .35),
    ('math4', 'Four boxes: she lives.|*Five* boxes...', None, .50),
    ('math5', 'He gives her an hour and a half.|Maybe *two.*', None, .35),
    ('math6', 'And this is why|nothing could save her.', None, .30),
    ('math7', 'Five heavy boxes|drag the bow *down.*', None, .30),
    ('math8', 'So the water inside climbs|to the top of the fifth wall...', None, .30),
    ('math9', 'and pours over.|Into box *six.*', None, .40),
    ('math10', 'Six gets heavy. The bow drops again.|Over the *next* wall.', None, .30),
    ('math11', 'And the next. And the next.|Like an *ice cube tray* under a tap.', None, .35),
    ('math12', 'Nobody on deck knows it yet.|But from the first ten minutes, she is *finished.*', None, .60),

    ('head1', "Here's the strangest part.|What if they *hadn't* turned?", None, .35),
    ('head2', 'One of her designers was asked that.|His answer *surprised* the room.', None, .30),
    ('head3', 'Hit head-on, the bow would have crumpled.|*Eighty,* maybe a hundred feet of it.', None, .30),
    ('head4', 'Everyone sleeping in there|would have been killed.', None, .30),
    ('head5', 'But only the first two boxes|would have flooded.', None, .30),
    ('head6', 'Titanic would most likely|have *stayed afloat.*', None, .35),
    ('head7', 'Trying to miss the iceberg|is what opened *five.*', None, .60),

    ('boat1', 'Up on deck,|another number is about to matter.', None, .25),
    ('boat2', '*Twenty* lifeboats.|With every seat taken: *1,178* people.', 'Twenty lifeboats. With every seat taken: eleven hundred seventy-eight people.', .30),
    ('boat3', 'There are *2,240* on board.', 'There are two thousand two hundred forty on board.', .30),
    ('boat4', 'And that was completely *legal.*|The rules were older than ships this size.', None, .35),
    ('boat5', 'The first boat has room for *sixty-five.*', None, .20),
    ('boat6', 'It leaves with *twenty-eight.*', None, .40),
    ('boat7', 'The ship still feels solid.|The lights are *on.*', None, .30),
    ('boat8', 'They stay on because of the engineers.|Deep below, *thirty-five* of them keep working.', None, .30),
    ('boat9', '*None* of them will get out.', None, .50),
    ('band1', 'And on deck, eight musicians *play.*|They play for the people waiting.', None, .30),
    ('band2', 'All eight go down *with the ship.*', None, .60),

    ('near1', 'Now the part that is hard to hear.|There was *another* ship.', None, .30),
    ('near2', 'The *Californian.* She had stopped|for the night, because of the ice.', None, .30),
    ('near3', 'She was somewhere between|*five and twenty miles* away.', None, .30),
    ('near4', 'Her only radio operator|had warned Titanic about the ice.', None, .30),
    ('near5', 'Then he switched off his set|and went to *bed.*', None, .30),
    ('near6', '*Ten minutes* before the crash.', None, .45),
    ('near7', 'Her crew saw white rockets in the sky.|Nobody *woke him up.*', None, .70),

    ('boat10', 'So Titanic calls into the dark.|One ship answers: *Carpathia.*', None, .30),
    ('boat11', 'She will not be there|until *four in the morning.*', None, .60),

    ('end1', '*Two o\'clock.*|The front of the ship is under.', "Two o'clock. The front of the ship is under.", .30),
    ('end2', 'The last boats are leaving.|More than *fifteen hundred* people are not in them.', None, .35),
    ('end3', 'The bow sinks.|So the stern *rises.*', None, .35),
    ('end4', 'Thousands of tons of steel|are now hanging in the *air.*', None, .35),
    ('end5', 'No ship is built for that.', None, .80),
    ('end6', '*2:18.* She breaks in two.', 'Two eighteen. She breaks in two.', 1.10),
    ('end7', 'The bow goes first.|Nose down, into the dark.', None, .60),
    ('end8', 'The stern stands up...', None, 1.00),
    ('end9', 'and at *2:20,* it is gone.', 'and at two twenty, it is gone.', 1.20),

    ('cold1', 'The water is *twenty-eight degrees.*|Below freezing.', None, .30),
    ('cold2', 'In water like that,|most people have only *minutes.*', None, .40),
    ('cold2b', 'And in the boats,|more than *four hundred* seats are empty.', None, .30),
    ('cold2c', 'Only a few of them|ever go *back.*', None, .50),
    ('cold3', 'Carpathia arrives at four.|About *seven hundred* people are alive.', None, .30),
    ('cold4', 'More than *fifteen hundred* are not.', None, 1.00),

    ('deep1', 'For seventy-three years,|nobody knew where she was.', None, .30),
    ('deep2', 'Then, in *1985,* a camera drops|two and a half miles down.', 'Then, in nineteen eighty-five, a camera drops two and a half miles down.', .30),
    ('deep3', 'And finds one of her *boilers.*', None, .60),
    ('deep4', 'The bow and the stern lie|almost *two thousand feet* apart.', None, .40),
    ('deep4b', 'The bow still looks like a ship.', None, .25),
    ('deep4c', 'The stern does not.|It tore itself apart on the way *down.*', None, .60),
    ('deep5', 'And up here, the rules had changed.|*Fast.*', None, .30),
    ('deep6', 'A lifeboat seat for *every single person.*|A radio watched *day and night.*', None, .30),
    ('deep7', 'And an ice patrol|that still guards the Atlantic *today.*', None, .60),

    ('last1', 'So, what really sank Titanic?', None, .35),
    ('last2', 'Not a giant gash.|*Five* boxes, instead of four.', None, .30),
    ('last3', 'And a row of walls|that stopped a few feet *too soon.*', None, .45),
    ('last4', 'Next time you walk|through your front door, look at it.', None, .35),
    ('last5', 'It took *less than that.*', None, .60),
])
LINES = N.lines
CHAPTERS = {N('open1'): 'Six small holes', N('tour1'): 'Inside the ship', N('wall1'): 'Sixteen boxes, one flaw', N('ice1'): 'Thirty-seven seconds',
            N('cut1'): 'What the ice really did', N('math1'): 'Why nothing could save her', N('head1'): 'What if they had hit it head-on?',
            N('boat1'): 'Twenty lifeboats', N('near1'): 'The ship that was closer', N('end1'): 'The last twenty minutes', N('cold1'): 'Twenty-eight degrees', N('deep1'): 'Finding her', N('last1'): 'So what sank Titanic?'}
CUTS = [(842, 846, 16), (800, 805, 15), (752, 767, 14.5), (712, 728, 14), (676, 709, 13.4), (655, 668, 12.4)]      # positions simplified, six in all
HOLE = (668, 13)
NIGHT = [(-900, '#02060c'), (-320, '#040c18'), (-110, '#0a2238'), (-30, '#143c5e'), (-.01, '#24587e'), (0, '#26365c'), (60, '#18234a'), (300, '#0b1130'), (900, '#050818')]
DAY = [(-900, '#041a2c'), (-320, '#07304c'), (-110, '#0f5478'), (-.01, '#2f8fb4'), (0, '#cfe4ee'), (90, '#9ac4e0'), (420, '#4a86bd'), (900, '#2f6aa6')]
R = np.random.default_rng(8).random((240, 4))


# --- the sea ------------------------------------------------------------------------
def sea(f, stops=NIGHT, stars=1.):
    f.sky(stops, stars)


def surface(f, stops=NIGHT, front=.42):
    """The waterline and a thin veil of water in front of the hull."""
    xs = np.linspace(f.cx - (W / 2 + 20) / f.z, f.cx + (W / 2 + 20) / f.z, 120)
    amp = 1.1 + 1.5 / max(.5, f.z)
    q = [(x, amp * (.6 * math.sin(x * .045 + f.t * 1.2) + .35 * math.sin(x * .11 - f.t * 1.9))) for x in xs]
    deep = f.cy - H / f.z
    with f.world() as p:
        if deep < 0:
            tone = '#0f5a80' if stops is DAY else '#0b3350'
            p.poly(q + [(xs[-1], deep), (xs[0], deep)], tone, front * .5)
        p.line(q, '#e8f6ff' if stops is DAY else '#8fc4e6', max(2.2 / f.z, .3), .8)
    for a, b, c, e in R[:120]:                                  # drifting specks
        y = -(20 + (b * 2200 + f.t * 12 * (1 + c)) % 2200) / f.z * (1 if f.z > 1 else 1)
        sx, sy = f.px(f.cx + (a - .5) * W / f.z * 1.1, y)
        if f.px(0, 0)[1] + 12 < sy < H:
            f.s.dot(sx, sy, 1.2 + 1.6 * e, (.7, .88, 1), .22)


def smoke(f, k=1., pitch=0., sink=0., dx=0.):
    for n, s in enumerate(T.FUN[:3]):
        x, y = T.world(s - 6, 174, pitch, sink, dx)
        f.puffs(x, y, 14, 74, 16, 15, '#4a4a58', .34 * k, .16, drift=-210, seed=n + 1)


def clock(f, m=None, a=1.):
    """Ship's time in the corner. m is minutes after 11:40 p.m."""
    if m is None:
        return
    t = 23 * 60 + 40 + m
    h = int(t // 60) % 24
    f.hud('APRIL 14, 1912' if t < 1440 else 'APRIL 15, 1912', f'{h % 12 or 12}:{int(t % 60):02d} {"PM" if h >= 12 else "AM"}', colour=GOLD if m < 156 else (1, .36, .28), a=a)


def big(f, key, text, colour=GOLD, size=150, sub=None, delay=.1, y=215, until=None):
    f.big(N(key), text, y, size, colour, sub, delay, None if until is None else N(until))


def glow_line(f, a, b, colour=RED, w=5, k=1.):
    if k <= 0:
        return
    with f.world() as p:
        for m, al in ((5, .15), (2.6, .3), (1, 1)):
            p.line([a, b], colour, w * m / f.z, al * k)


def slits(f, n=6, k=None, pitch=0., sink=0., colour=RED):
    for i, (a, b, y) in enumerate(CUTS[:n]):
        v = 1. if k is None else k(i)
        glow_line(f, T.world(a, y, pitch, sink), T.world(b, y + .5, pitch, sink), colour, max(5, f.z * .30), v)


def number(f, i, pitch=0., sink=0., colour=WHITE, size=54, k=1., y=-10):
    a, b = T.bow_at(f, i)
    if f.px(*T.world((a + b) / 2, y, pitch, sink))[1] > 900:   # keep the caption strip free
        return
    f.label(str(i + 1), *T.world((a + b) / 2, y, pitch, sink), size * k, colour, k, dy=size * .35)


def boxed(f, i, colour, a, pitch=0., sink=0.):
    s1, s0 = T.bow_at(f, i)
    with f.world() as p:
        p.poly([T.world(s0, 0, pitch, sink), T.world(s1, 0, pitch, sink), T.world(s1, 46, pitch, sink), T.world(s0, 46, pitch, sink)], colour, .26 * a, edge=colour, ew=3 / f.z)


def cutship(f, pitch=0., sink=0., levels=None, peel=1., dx=0., dy=0.):
    if peel > 0:
        T.place(f, T.ship('inside'), pitch, sink, dx, dy)
        if levels:
            T.flood(f, levels, pitch, sink, dx, dy)
    if peel < 1:
        T.place(f, T.ship('skin'), pitch, sink, dx, dy, keep=(None, mix(900, -30, peel)))


def rowboat(f, x, y=0., s=1., people=9, lamp=True, face=1):
    with f.world() as p:
        with p.at(x, y + .5 * math.sin(f.t * 1.4 + x), 1.5 * math.sin(f.t + x), s, sx=s * face):
            p.poly([(-15, 4), (-13, -1.5), (13, -1.5), (15.5, 4.6), (0, 3)], '#c9c6bd', edge='#5a564c', ew=.4)
            for k in range(people):
                q = -11 + 22 * k / max(1, people - 1)
                p.line([(q, 2.4), (q, 5.2)], ('#2a3146', '#4a2f2a', '#3a3a3c')[k % 3], 2.0)
                p.disc(q, 6.7, .95, '#d9b594')
            for k in (-6, 5):
                a = .5 * math.sin(f.t * 2.2 + x)
                p.line([(k, 4), (k - 7 + 3 * a, -2.5)], '#8a6a44', .4)
        if lamp:
            p.lamp(x + 12 * s * face, y + 8 * s, 17 * s, (1, .78, .42), .9)
            p.disc(x + 12 * s * face, y + 8 * s, .9 * s, '#fff0c4')


def rocket(f, t0, x, seed=1):
    u = f.t - t0
    if not 0 < u < 2.6:
        return
    y = 110 + 240 * eo(u / .7)
    with f.world() as p:
        if u < .7:
            p.line([(x, y - 34), (x, y)], '#fff3d0', 1.6, .8)
        else:
            k = 1 - (u - .7) / 1.9
            p.lamp(x, 350, 190, (1, .96, .86), .8 * k)
            for a, b, c, e in np.random.default_rng(seed).random((46, 4)):
                v = (u - .7) * 74 * (.3 + .7 * b)
                an = a * 6.283
                p.disc(x + v * math.cos(an), 350 + v * math.sin(an) - 22 * (u - .7) ** 2, 2.0 * (1 - .5 * c), '#fff6df', k)


# --- shots --------------------------------------------------------------------------
def s_open(f, i0):
    m = 149.5 + 1.6 * min(f.t, 2.4)
    pitch, sink = T.pose(m)
    hx, hy = T.world(*HOLE, pitch, sink)
    cx, cy, z = f.track([(0, (30, 34, 2.05)), ((0, 1.35), (hx - 4, hy + 3.5, 44))], 1.5)
    f.view(cx, cy, z * (1 + .05 * min(f.t, 2)))
    sea(f)
    smoke(f, .5, pitch, sink)
    k = f.k(0, 1.6, .5)
    if k < 1:
        cutship(f, pitch, sink, T.levels_at(m))
    if k > 0:
        T.place(f, T.ship('skin'), pitch, sink, a=k)
    f.bloom(.6, 150)
    surface(f)
    if f.z > 14:
        door_and_hole(f, pitch, sink, ss((f.z - 14) / 20))
    if f.i == 0:
        big(f, 'open1', 'HOLES THIS SMALL', WHITE, 130, 'SANK THE TITANIC', -.2, 170)


def door_and_hole(f, pitch, sink, k):
    """12 square feet of holes, pushed together, next to a standard US front door: 3 ft by 6 ft 8 in."""
    r = -pitch
    q = 3.464
    hx, hy = T.world(662.3, 9.4, pitch, sink)
    with f.world() as p:
        for y in np.arange(4, 34, 6):                           # plates and rivets, only visible this close
            p.line([T.world(600, y, pitch, sink), T.world(740, y, pitch, sink)], '#1c0a08', .10, .6 * k)
            for s in np.arange(644, 690, 1.1):
                for o in (.45, -.45):
                    p.disc(*T.world(s, y + o, pitch, sink), .09, '#a85a48', .6 * k)
        with p.at(hx, hy, r):
            p.box(0, 0, q, q, '#02060a', k, edge=RED, ew=.24)
            for a, b, c, e in R[:26]:
                u = (a + f.t * (1.1 + e)) % 1
                p.disc(q * (.08 + .84 * b), q * u * .96, .08 + .10 * c, '#8fdcff', .75 * k * (1 - abs(2 * u - 1)))
        with p.at(*T.world(668.6, 9.4, pitch, sink), r):
            p.box(-.3, 0, 3.3, 6.97, '#f4efe2', k)
            p.box(0, 0, 3, 6.67, '#a6281f', k)
            for x in (.35, 1.65):
                p.box(x, .55, x + 1, 2.9, '#7a1a14', k)
                p.box(x, 3.7, x + 1, 6.0, '#7a1a14', k)
            p.disc(2.7, 3.2, .16, '#ffd166', k)
    small = min(1., f.z / 41)                                  # the two lines of a label never touch while the camera flies in
    f.label('ALL THE HOLES', hx + 1.7, hy + 6.3, 54 * small, (1, .62, .5), k)
    f.label('12 SQ FT', hx + 1.7, hy + 4.6, 74 * small, (1, .62, .5), k)
    dx, dy = T.world(673.4, 13.4, pitch, sink)
    f.label('FRONT DOOR', dx, dy + 1.2, 54 * small, WHITE, k, 'l')
    f.label('20 SQ FT', dx, dy - .5, 74 * small, WHITE, k, 'l')


def s_six(f, i0):
    k = f.k(i0, .0, 2.6)
    f.view(mix(285, 292, k), -4, mix(3.6, 3.9, k), 600)
    sea(f)
    T.place(f, T.ship('skin'))
    f.bloom(.4, 185)
    surface(f)
    gone = 1 - f.k(i0, .95, .3)
    if gone > 0:                                                # the myth
        up = eo(f.since(i0) / .5)
        pts = [T.world(s, 15 + 3.2 * math.sin(s * .21) + 2 * math.sin(s * .53)) for s in np.linspace(846, mix(846, 560, up), 60)]
        with f.world() as p:
            p.poly(pts + [(x, y - 5 - 2 * math.sin(x * .4)) for x, y in pts[::-1]], '#0a0204', .92 * gone, edge=RED, ew=1.6)
    slits(f, k=lambda i: f.k(i0, 1.1 + i * .16, .2))
    if gone > 0:
        big(f, 'open2', 'NOT THIS', RED, 150, delay=.35)
    else:
        f.big(i0, 'SIX THIN CUTS', 215, 140, GOLD, '12 SQUARE FEET IN TOTAL', 1.4)


def s_weight(f, i0):
    f.view(0, 20, mix(1.7, 1.95, f.k(i0, 0, 7)))
    sea(f)
    peel = f.k(N('open4'), .9, 1.2)
    smoke(f, 1 - peel)
    cutship(f, peel=peel)
    f.bloom(.5, 160)
    surface(f)
    slits(f)
    big(f, 'open3', '52,000 TONS', GOLD, 170, delay=1.4)
    if f.i == N('open5'):
        m = 160 * ss(f.since(f.i, .6) / 2.2)
        f.hud('FROM THE IMPACT', f'{int(m // 60)} H {int(m % 60):02d} M', 'TO THE END')


def s_day(f, i0):
    j = f.i - i0
    if j == 0:
        f.view(mix(60, 0, f.k(i0, 0, 3)), 36, 1.9)
    else:
        f.view(0, mix(36, 24, f.k(i0 + 1)), mix(1.9, 1.8, f.k(i0 + 1)))
    sea(f, DAY, 0)
    f.puffs(-300, 330, 12, 20, 1600, 130, '#ffffff', .30, .02, drift=60, seed=5)
    dx = mix(-70, 0, eo(f.since(i0) / 3.2))
    smoke(f, 1, dx=dx)
    T.place(f, T.ship('skin'), dx=dx)
    surface(f, DAY)
    if j == 0:
        big(f, 'tour1', 'TITANIC', WHITE, 170, '882 FEET, 9 INCHES')
    else:
        for n in range(3):                                      # three fields of 100 yards, goal line to goal line
            k = f.k(i0 + 1, .3 + .35 * n, .3)
            if k > 0:
                x = -441 + n * 300
                w = 300 if n < 2 else 282.75
                with f.world() as p:
                    p.box(x, -120, x + w * k, -60, '#2f7a3a', .95, edge=WHITE, ew=1.6)
                    for y in range(0, int(w * k), 30):
                        p.line([(x + y, -120), (x + y, -60)], '#ffffff', 1.0, .8)
                f.label(str(n + 1), x + w / 2, -90, 80, WHITE, k, dy=28)


def s_tour(f, i0):
    c = N
    cx, cy, z = f.track([(c('tour3'), (0, 22, 1.8)), (c('tour4'), (137, 48, 11.5)), (c('tour5'), (37, 26, 13)), (c('tour6'), (211, 8, 19)),
                         (c('tour6b'), (150, 30, 9)), (c('tour7'), (262, 14, 7.5)), (c('tour8'), (100, -12, 10)), (c('tour9'), (-30, -13, 10)), (c('tour10'), (-113, -4, 11)), (c('tour11'), (0, 26, 1.75))], 1.5)
    drift = .9 * math.sin(f.t * .5)
    f.view(cx + drift * 10 / z, cy, z)
    sea(f, DAY, 0)
    peel = f.k(i0, .25, 1.5)
    smoke(f, 1)
    cutship(f, peel=peel)
    if 0 < peel < 1:
        x = T.world(mix(900, -30, peel), 50)[0]
        with f.world() as p:
            p.line([(x, -36), (x, 100)], '#ffffff', 5 / f.z, .9)
    f.bloom(.45, 165)
    surface(f, DAY, .16)
    if f.i in (c('tour8'), c('tour9')):                         # firelight and stokers
        with f.world() as p:
            for f0, f1 in ((194, 246), (246, 302), (302, 359), (359, 416), (416, 473), (473, 520)):
                x0, x1 = T.world(T.L - f1, 6)[0], T.world(T.L - f0, 6)[0]
                for n in range(3):
                    x = x0 + 9 + n * (x1 - x0 - 14) / 2.4
                    p.person(x, -26.2, 5.6, '#120c0a', step=.3 * math.sin(f.t * 5 + x), arms=.35 + .35 * math.sin(f.t * 5 + x))
                    p.lamp(x + 4, -21, 8, (1, .5, .14), .28 + .14 * math.sin(f.t * 11 + x))
    big(f, 'tour4', 'GRAND STAIRCASE', WHITE, 110)
    big(f, 'tour5', 'DINING ROOM', WHITE, 110)
    big(f, 'tour6', 'SWIMMING POOL', WHITE, 110)
    if f.i == c('tour6b'):                                      # just forward of the staircase
        with f.world() as p:
            for n in range(3):
                x = 158.6 + n * 6
                p.box(x - 2.6, 3.6, x + 2.6, 57, '#1b1512', .9, edge='#c9a56a', ew=.4)
                y = 6 + 42 * (.5 + .5 * math.sin(f.t * .9 + n * 2))
                p.line([(x, y + 8), (x, 57)], '#8a8a8a', .25)
                p.box(x - 2.1, y, x + 2.1, y + 8, '#ffdf9a', edge='#7a5220', ew=.4)
                p.person(x, y + .3, 5.8, '#1a1614')
        big(f, 'tour6b', '4 ELEVATORS', WHITE, 110)
    big(f, 'tour8', '29 BOILERS', GOLD, 130, delay=.9)
    big(f, 'tour9', '600+ TONS A DAY', GOLD, 130, delay=.6)
    big(f, 'tour10', 'FOUR DECKS TALL', WHITE, 120, delay=.8)
    if f.i == c('tour11'):
        n = int(2240 * eo(f.since(f.i, .3) / 1.3))
        f.big(f.i, f'{n:,} PEOPLE', 215, 150, GOLD)


def s_walls(f, i0):
    c = N
    f.view(*f.track([(i0, (0, 20, 1.8)), (c('wall3'), (120, 6, 2.6)), (c('wall5'), (70, 12, 2.0)), (c('wall7'), (112, 14, 4.6)), (c('wall8'), (80, 12, 3.4)), (c('wall10'), (0, 24, 1.8))], 1.4))
    i, demo = f.i, 0.
    lv = [0.] * 16
    if i == c('wall3'):
        lv[5] = ss(f.since(i, .8) / 1.4)
    if i in (c('wall4'), c('wall5')):
        t4 = f.q[c('wall4')][0]
        for n, d in enumerate((.6, 1.7, 2.6, 2.9)):
            lv[n] = ss((f.t - t4 - d) / 1.0)
        demo = ss((f.t - f.q[c('wall5')][0] + .4) / 1.6)
    pitch, sink = 2.0 * demo, 2.2 * demo
    sea(f, DAY, 0)
    cutship(f, pitch, sink, lv)
    f.bloom(.35, 180)
    surface(f, DAY, .16)
    if i <= c('wall2'):
        for n, b in enumerate(T.BULK):
            k = f.k(i0, .45 + n * .07, .2) * (1 - f.k(c('wall2'), .5, .4))
            glow_line(f, T.world(T.L - b, 0), T.world(T.L - b, T.REACH[n]), SKY, 5, k)
    if c('wall2') <= i <= c('wall5'):
        for n in range(16):
            number(f, n, pitch, sink, (GREEN if lv[n] > .5 and i >= c('wall4') else WHITE), 46 if f.z < 2.3 else 60, f.k(c('wall2'), .3 + n * .05, .2))
    big(f, 'wall1', '15 WALLS', SKY, 150)
    big(f, 'wall2', '16 BOXES', GOLD, 150, delay=.6)
    big(f, 'wall5', 'STILL FLOATS', GREEN, 150, delay=.9)
    big(f, 'wall6', 'ONE FLAW', RED, 170, delay=1.5)
    if i in (c('wall7'), c('wall8'), c('wall9'), c('wall10')):
        for n in range(2, 9):
            k = f.k(c('wall7'), .1 + .05 * n, .25)
            s = T.L - T.BULK[n]
            glow_line(f, T.world(s, 6), T.world(s, 46), GOLD, 7, k)
            o = f.k(c('wall9'), .2 + .07 * (n - 2), .25)
            if o:
                glow_line(f, T.world(s, 48), T.world(s, 63), RED, 6, o * (.6 + .4 * math.sin(f.t * 8)))
        k = f.k(c('wall8'), .2, .5)
        if k and i < c('wall10'):
            a, b = T.world(330, 46), T.world(760, 46)
            with f.world() as p:
                p.line([a, (mix(a[0], b[0], k), b[1])], GOLD, 4 / f.z, .9, dash=[14 / f.z, 9 / f.z])
                p.line([(a[0], 0), (mix(a[0], b[0], k), 0)], SKY, 4 / f.z, .9, dash=[14 / f.z, 9 / f.z])
            f.tag('WALLS END', a[0] - 6, a[1] + 5, GOLD, k, 46, 'r')
            f.tag('SEA LEVEL', a[0] - 6, -7, SKY, k, 46, 'r')
        big(f, 'wall7', 'THE WALLS STOP', RED, 140)
        big(f, 'wall9', 'OPEN', RED, 190, delay=1.4)


@functools.lru_cache(None)
def plan():
    """The ship from above, bow to the right."""
    def paint(p):
        q = [(-441, 0)] + [(x, 46 * min(1, ((x + 441) / 130) ** .5) * (1 if x < 200 else max(0, 1 - ((x - 200) / 241) ** 2.1) ** .8)) for x in np.linspace(-441, 441, 90)]
        hull = q + [(x, -y) for x, y in q[::-1]]
        p.poly(hull, '#4a3626', edge='#e8e2d2', ew=2)
        with p.clip(hull):
            for y in range(-46, 47, 4):
                p.line([(-441, y), (441, y)], '#6a4e36', .7, .8)
        p.poly([(-290, -32), (260, -32), (275, -20), (275, 20), (260, 32), (-290, 32)], '#d9d6ce', edge='#8f8c84', ew=1)
        for x in np.arange(-280, 262, 12):
            p.disc(x, -29, 1.5, '#ffd890')
            p.disc(x, 29, 1.5, '#ffd890')
        for x in T.FUN:
            p.disc(x - 441, 0, 13, '#c98a3c', edge='#5a3a18', ew=2, squash=.86)
            p.disc(x - 441, 0, 9, '#15100c', squash=.86)
        for x in (-240, -200, -160, 190, 214, 238):
            for s in (-1, 1):
                p.poly([(x - 12, s * 37), (x + 12, s * 37), (x + 9, s * 42), (x - 9, s * 42)], '#f2efe6')
    return Art(-446, -52, 446, 52, 4, paint)


def s_ice(f, i0):
    c = N
    i = f.i
    if i <= c('ice3'):
        f.view(mix(-40, 20, f.k(i0, 0, 9)), 60, mix(1.55, 1.75, f.k(i0, 0, 9)))
        sea(f)
        smoke(f, 1)
        T.place(f, T.ship('skin'))
        f.bloom(.7, 145)
        surface(f)
        with f.world() as p:                                    # foam at the bow
            for a, b, e, g in R[:40]:
                u = (a + f.t * .8) % 1
                p.disc(436 - 260 * u, 1 + 4 * b * (1 - u), 2.4 * (1 - u) + .6, '#dff3ff', .5 * (1 - u))
            for n in range(5):                                  # radio waves
                u = (f.t * .6 + n / 5) % 1
                x, y = T.world(441, 214)
                p.disc(x, y, 30 + 190 * u, None, .5 * (1 - u) * (i < c('ice3')), edge=SKY, ew=3)
        warn = [('ICE', .25), ('ICE', .85), ('MORE ICE', 1.35), ('ICEBERGS', 2.1), ('ICE FIELD', 2.6)]
        for n, (w, d) in enumerate(warn):
            k = f.k(c('ice2'), d, .18) * (1 - f.k(c('ice3'), 0, .3))
            if k > 0:
                x, y = 150 + (n % 3) * 330, 130 + (n // 3) * 120
                f.s.pill(x, y, 300, 92, (.55, .08, .07), .92 * k, 18)
                f.s.text(w, x + 150, y + 66, 56, WHITE, k, outline=0, shadow=False)
        if i == c('ice1'):
            f.hud('SUNDAY', 'APRIL 14', '1912')
        if i == c('ice2'):
            f.hud('ICE WARNINGS', str(sum(f.k(i, d, .05) > .5 for _, d in warn)), colour=RED)
        if i == c('ice3'):
            f.hud('SPEED', '20+ KNOTS', 'FULL AHEAD')
    elif i <= c('ice8'):
        # from the crow's nest: stars, a black sea, and a shape that is only an absence of stars
        near = 0. if i < c('ice7') else ss((f.t - f.q[c('ice7')][0]) / 4.6)
        f.view(0, mix(40, 24, f.k(c('ice6'), 0, 1) * (i == c('ice6'))), mix(2.2, 3.2, f.k(c('ice6'), 0, 1) * (i == c('ice6'))), 620)
        f.sky([(-400, '#03070d'), (-60, '#050b14'), (0, '#0a1626'), (8, '#0d1c30'), (120, '#0a1428'), (500, '#050a18')], 1.)
        size = mix(.16, .92, near ** 2)
        with f.world() as p:
            for a, b, e, g in R[:90]:                           # reflections of stars on flat water
                p.box(-460 + 920 * a, -4 - 170 * b, -460 + 920 * a + .7, -4 - 170 * b + 3.4 * b, '#8fb4d8', .30)
        if i in (c('ice5'), c('ice6')):                         # what a wave would have given away
            f.art(T.berg(), 0, 2, scale=.8, tone=(.35, .4, .5), keep=None)
            with f.world() as p:
                p.box(-460, -400, 460, 1.2, '#050b14')
                k = f.k(c('ice6'), .3, .4) * (1 - f.k(c('ice6'), 1.5, .4)) if i == c('ice6') else 0
                for a, b, e, g in R[:70]:
                    x = -98 + 180 * a
                    p.disc(x, 2 + 6 * b * abs(math.sin(f.t * 3 + a * 9)), 1.5 + 3.4 * g, '#f4fbff', .9 * k)
            f.label('FOAM', 110, 12, 90, WHITE, k, 'l')
            f.label('NOTHING', 110, 12, 90, RED, f.k(c('ice6'), 1.9, .3) if i == c('ice6') else 0, 'l')
        elif i >= c('ice7'):
            f.art(T.berg(), 0, 0, scale=size, tone=(.05, .07, .10))
            with f.world() as p:
                p.box(-460, -400, 460, .4, '#050b14')
        with f.world() as p:                                    # rail, mast and bell of the crow's nest
            for s, x in ((1, -250), (-1, 262)):
                p.person(x, -268, 262, '#16202f', arms=.15 if s > 0 or i != c('ice8') else .85, face=s)
            p.box(-460, -300, 460, -118, '#141a24')
            p.box(-460, -122, 460, -112, '#3a4454')
            if i == c('ice8'):
                sw = 24 * math.sin(f.since(i) * 9) * math.exp(-f.since(i) * .7)
                with p.at(80, 60, sw):
                    p.poly([(-10, 0), (10, 0), (15, -24), (20, -32), (-20, -32), (-15, -24)], '#c9973c', edge='#5a3a10', ew=1)
                    p.disc(0, -35, 5, '#8a6220')
        f.bloom(.5, 160)
        big(f, 'ice4', 'FLAT AS GLASS', SKY, 120)
        big(f, 'ice5', 'DANGEROUS', RED, 150, delay=1.0)
        if i >= c('ice7'):
            clock(f, -1)
        big(f, 'ice8', 'STRAIGHT AHEAD', RED, 130, delay=1.6)
    elif i <= c('ice11'):
        # the turn, from above
        t0 = f.q[c('ice9')][0]
        end = f.q[c('ice12')][0]
        u = cl((f.t - t0) / (end - t0))
        s = 1500 * u ** .95
        head = 23 * ss((u - .22) / .9)
        x, y = -1050 + s * math.cos(math.radians(head * .32)), -40 + s * math.sin(math.radians(head * .34))
        f.view(mix(-330, 330, ss(u)), mix(10, 70, u), mix(.95, 1.5, ss(u)))
        f.sky([(-900, '#071a2c'), (900, '#0a2236')])
        with f.world() as p:
            for a, b, e, g in R[:160]:
                p.line([(-1400 + 2900 * a, -700 + 1500 * b), (-1386 + 2900 * a + 12 * g, -700 + 1500 * b)], '#2c5a78', 1.4, .5)
            wake = [(x - 441 * math.cos(math.radians(head)) - 60 * k, y - 441 * math.sin(math.radians(head)) - 7 * k * (1 - u)) for k in range(16)]
            for k, (a, b) in enumerate(wake):
                p.disc(a, b, 22 + 4 * k, '#cfe8f4', .16 * (1 - k / 16))
            r = np.random.default_rng(3)
            ring = [(730 + (120 + 26 * r.random()) * math.cos(a) * 1.1, -88 + (92 + 30 * r.random()) * math.sin(a)) for a in np.linspace(0, 6.2, 22)]
            p.poly([(q[0] + (q[0] - 730) * .24, q[1] + (q[1] + 88) * .24) for q in ring], '#2f7f9c', .55)
            p.poly(ring, '#d8eef6', edge='#ffffff', ew=2)
            p.poly([(q[0] * .5 + 365 + 12, q[1] * .5 - 44 + 10) for q in ring], '#f8fdff')
        f.art(plan(), x, y, head)
        f.bloom(.35, 200)
        left = 37 * (1 - u)
        f.hud('SECONDS LEFT', f'{math.ceil(left)}', colour=GOLD if left > 12 else RED)
        big(f, 'ice9', 'TURN!', GOLD, 170, delay=.1)
    else:
        u = f.since(i, -.75)
        s = mix(1130, 560, cl(u / 3.4))                          # the ice slides along the starboard side
        f.view(mix(330, 210, cl(u / 3.6)), 18, 2.7)
        q = max(0, 1 - max(0, u - .35) / 2.6)
        f.shake(3.4 * q * (u > .3))
        sea(f)
        smoke(f, 1)
        T.place(f, T.ship('skin'))
        f.art(T.berg(), T.world(s, 0)[0] + 70, 0)
        f.bloom(.6, 150)
        surface(f)
        hit = T.world(s, 0)[0] - 24
        for n in range(16):
            f.burst(min(430, 430 - n * 24), 26 + 10 * math.sin(n), f.q[i][0] - .45 + n * .17, 10, 60, '#d9f2ff', 2.4, 1.0, seed=n)
        slits(f, k=lambda n: 1. if CUTS[n][1] > s + 14 else 0.)
        clock(f, 0)
        del hit


def s_cuts(f, i0):
    c = N
    i = f.i
    cx, cy, z = f.track([(i0, (290, -8, 3.4)), (c('cut3'), (300, -14, 4.0)), (c('cut4'), (227, -21, 44)), (c('cut5'), (229, -20, 62)), (c('cut6'), (300, -14, 3.8)), (c('cut7'), (318, -14, 4.0)), (c('cut10'), (225, -10, 6.0)), (c('cut11'), (300, -8, 3.4))], 1.3)
    f.view(cx, cy, z, 580)
    sea(f)
    n_open = 0
    if i in (c('cut8'), c('cut9'), c('cut10'), c('cut11')):
        n_open = sum(f.t > f.q[c('cut8')][0] + d for d in (.1, .85, 1.55, 2.0)) + (i >= c('cut9'))
        lv = [(.10 + .34 * cl((f.t - f.q[c('cut8')][0] - .3 * n) / 9)) if n < n_open else 0 for n in range(16)]
        cutship(f, .4, .2, lv)
        pitch, sink = .4, .2
    else:
        pitch = sink = 0.
        T.place(f, T.ship('skin'))
        if i == i0:
            f.art(T.berg(), mix(330, 40, cl(f.since(i0) / 4)), 0)
    f.bloom(.5, 165)
    surface(f)
    if i == i0:
        x = T.world(0, 0)[0]
        for n in range(20):
            f.burst(420 - n * 14, -18, f.q[i0][0] + n * .17, 8, 26, '#ffcf8a', .9, .7, seed=n, up=False)
        slits(f, k=lambda k: f.k(i0, .4 + .5 * k, .3))
        del x
    elif i == c('cut2'):
        up = eo(f.since(i, .9) / .7)
        if up > 0:
            pts = [T.world(s, 15 + 3.2 * math.sin(s * .21) + 2 * math.sin(s * .53)) for s in np.linspace(846, mix(846, 556, up), 60)]
            with f.world() as p:
                p.poly(pts + [(x, y - 5 - 2 * math.sin(x * .4)) for x, y in pts[::-1]], '#0a0204', .92, edge=RED, ew=1.6)
        big(f, 'cut2', '300 FEET?', RED, 150, delay=1.4)
    elif i in (c('cut3'), c('cut6'), c('cut7')):
        slits(f, k=lambda k: f.k(c('cut3'), .9 + .2 * k, .2))
        if i == c('cut3'):
            x = mix(440, 100, cl(f.since(i) / 1.8))
            with f.world() as p:
                p.box(x - 5, -60, x + 5, 40, (.4, 1, .8), .35 * (1 - f.k(i, 1.7, .3)))
        big(f, 'cut3', 'SIX SLITS', GOLD, 150, delay=1.6)
        big(f, 'cut7', 'IN A ROW', RED, 150, delay=1.1)
    elif i in (c('cut4'), c('cut5')):
        door_and_hole(f, 0, 0, ss((z - 14) / 20))
    if n_open:
        for n in range(6):
            hot = n < n_open
            if hot:
                boxed(f, n, RED if n == 4 else SKY, 1 if n < 4 else .6 + .4 * math.sin(f.t * 10), pitch, sink)
            number(f, n, pitch, sink, RED if n == 4 and hot else SKY if hot else WHITE, 76, 1)
        slits(f, pitch=pitch, sink=sink)
        for k, (a, b, y) in enumerate(CUTS):                     # jets of water
            if k > n_open:
                break
            x, yy = T.world((a + b) / 2, y, pitch, sink)
            with f.world() as p:
                for a_, b_, e, g in R[k * 20:k * 20 + 20]:
                    u = (a_ + f.t * 1.5) % 1
                    p.disc(x - 24 * u, yy - 9 * u * u + 3 * (b_ - .5), .5 + 1.2 * e, '#d6f2ff', .8 * (1 - u))
        big(f, 'cut9', 'FIVE', RED, 230, delay=.02)
        if i == c('cut10'):
            tons = int(7 * 10 * f.since(i, .4) / 2) if f.since(i, .4) > 0 else 0
            f.hud('WATER COMING IN', '7 TONS', 'EVERY SECOND', SKY)
            del tons
        if i == c('cut11'):
            x0, y0 = 200, 150
            k = f.k(i, .2, .3)
            f.s.text('PUMPS', x0, y0, 46, WHITE, k, align='l')
            f.s.pill(x0 + 170, y0 - 38, 64 * k, 46, (.45, .95, .62), .95 * k, 8)
            f.s.text('WATER', x0, y0 + 74, 46, WHITE, k, align='l')
            f.s.pill(x0 + 170, y0 + 36, mix(64, 960, f.k(i, 1.2, .9)), 46, (.35, .75, 1), .95 * k, 8)
            f.s.text('15 x', x0 + 190 + mix(64, 960, f.k(i, 1.2, .9)), y0 + 78, 60, SKY, f.k(i, 1.6, .3), align='l')
    if i in (i0, c('cut6'), c('cut7'), c('cut8'), c('cut9')):
        clock(f, {i0: 0}.get(i, 2))


def s_andrews(f, i0):
    c = N
    i = f.i
    if i <= c('math3'):
        u = f.t - f.q[i0][0]
        f.view(250, -4, 15 + .4 * u, 600)
        sea(f)
        m = 20
        pitch, sink = T.pose(m)
        cutship(f, pitch, sink, [min(.5, v) for v in T.levels_at(m)])
        f.veil('#02040a', .35)
        x = mix(214, 262, ss(u / 8.5))
        s_ = x + 441
        with f.world() as p:
            y = T.world(s_, 38.2, pitch, sink)[1]
            p.lamp(x + 2.4, y + 3.4, 26, (1, .82, .48), .9)
            p.person(x, y, 6.1, '#0b0d14', step=.55 * math.sin(f.t * 5) * (u < 8), arms=.42)
            p.person(x - 9, y, 5.8, '#141824', step=.55 * math.sin(f.t * 5 + 1) * (u < 8), arms=.2)
            p.disc(x + 2.4, y + 3.2, .5, '#fff2c8')
        f.bloom(.6, 160)
        surface(f, front=.2)
        big(f, 'math2', 'THOMAS ANDREWS', WHITE, 120)
        clock(f, m)
    else:
        # the ship's plan on his table, counted off in chalk
        k5 = f.since(c('math4'))
        f.sky([(-600, '#0d1a26'), (600, '#16283a')])
        f.view(0, 0, 1.9)
        with f.world() as p:
            for x in range(-520, 521, 26):
                p.line([(x, -300), (x, 300)], '#2f5876', .5, .5)
            for y in range(-300, 301, 26):
                p.line([(-520, y), (520, y)], '#2f5876', .5, .5)
            line = [(-441, 44), (-430, 6), (-380, -22), (-360, -34), (395, -34), (420, -26), (441, 48), (320, 42), (264, 42), (264, 66), (-290, 66), (-290, 42)]
            p.poly(line, None, edge='#e8f4ff', ew=2.2)
            for b in T.BULK:
                p.line([(441 - b, -34), (441 - b, 12)], '#e8f4ff', 1.8)
            for n in range(5):
                a = ss((k5 - (.25 + .24 * n if n < 4 else 1.95)) / .2)
                e = [0] + T.BULK
                x1, x0 = 441 - e[n], 441 - e[n + 1]
                if a > 0:
                    p.box(max(x0, 0) + 2, -33, min(x1, 418) - 2, 12, RED if n == 4 else SKY, .5 * a)
            hand = 418 - 40 * min(4.4, k5 * 2)
            del hand
        for n in range(5):
            e = [0] + T.BULK
            f.label(str(n + 1), 441 - (e[n] + e[n + 1]) / 2, -12, 74, RED if n == 4 else WHITE, ss((k5 - (.25 + .24 * n if n < 4 else 1.95)) / .2), dy=26)
        if i == c('math4'):
            f.big(i, '4 = SHE LIVES', 215, 140, GREEN, delay=1.0) if k5 < 1.9 else f.big(i, '5 = SHE SINKS', 215, 140, RED, delay=1.95)
        big(f, 'math5', '1 H 30 TO 2 H', RED, 170, 'LEFT TO LIVE')
        clock(f, 25)


def s_spill(f, i0):
    c = N
    keys = [(i0, 20), (c('math7'), 26), (c('math8'), 48), (c('math9'), 60), (c('math10'), 74), (c('math11'), 96), (c('math12'), 128)]
    ts = [f.q[k][0] for k, _ in keys] + [f.q[c('math12')][1]]
    m = float(np.interp(f.t, ts, [v for _, v in keys] + [132]))
    pitch, sink = T.pose(m)
    lv = T.levels_at(m)
    w5 = T.world(T.L - T.BULK[4], 46, pitch, sink)
    w6 = T.world(T.L - T.BULK[5], 46, pitch, sink)
    f.view(*f.track([(i0, (120, 6, 2.3)), (c('math8'), (w5[0] + 6, w5[1] + 2, 8.5)), (c('math9'), (w5[0] - 12, w5[1] - 4, 8.5)), (c('math10'), (w6[0] + 10, w6[1] + 2, 6.0)), (c('math11'), (60, 14, 2.5)), (c('math12'), (0, 30, 1.85))], 1.3))
    sea(f)
    cutship(f, pitch, sink, lv)
    f.bloom(.45, 170)
    surface(f, front=.25)
    for n in range(4, 12):                                      # over the tops of the walls
        v = T.fill(n + 1, m)
        if 0 < v < .97:
            x, y = T.world(T.L - T.BULK[n], T.REACH[n] + 1.5, pitch, sink)
            with f.world() as p:
                for a, b, e, g in R[:44]:
                    u = (a + f.t * 1.4) % 1
                    p.disc(x - 1 - 9 * u * (.7 + .6 * b), y + 1.5 - 34 * u * u, .5 + 1.1 * e, '#cfeeff', .9 * (1 - .7 * u))
    for n in range(12):
        full = lv[n] > .55
        number(f, n, pitch, sink, SKY if full else WHITE, 50 if f.z < 3 else 84, 1)
    if f.i in (c('math8'), c('math9')):
        glow_line(f, T.world(T.L - T.BULK[4], 6, pitch, sink), w5, GOLD, 9, f.k(c('math8'), .2, .3))
    if f.i == c('math7'):
        f.arrow((380, 60), (384, -10), RED, 20, f.k(f.i, .5, .4))
    big(f, 'math9', 'OVER THE TOP', RED, 140, delay=.4)
    big(f, 'math11', 'ONE AFTER ANOTHER', GOLD, 120, delay=.4)
    clock(f, m)


def s_headon(f, i0):
    c = N
    i = f.i
    crash = f.q[c('head3')][0] + .45
    u = f.t - crash
    crush = 92 * eo(u / 1.3) if u > 0 else 0
    gap = 240 * (1 - ss((f.t - f.q[i0][0]) / (crash - f.q[i0][0]))) ** 1.2
    f.view(*f.track([(i0, (150, 40, 1.55)), (c('head3'), (330, 18, 3.4)), (c('head5'), (250, 10, 3.0)), (c('head6'), (60, 30, 1.7)), (c('head7'), (230, 14, 2.6))], 1.3))
    f.shake(7 * max(0, 1 - u / 1.6) if u > 0 else 0)
    sea(f)
    lv = [ss((u - 1.2 - .3 * n) / 2.2) if n < 2 else 0 for n in range(16)]
    dip = ss((u - 1.6) / 2.4)
    pitch, sink = .7 * dip, .7 * dip
    dx = -gap - crush * .15
    smoke(f, 1, dx=dx)
    T.place(f, T.ship('inside'), pitch, sink, dx, keep=(None, T.L - crush), rough=3)
    T.flood(f, lv, pitch, sink, dx)
    if u <= 0 or crush < 60:
        T.place(f, T.ship('skin'), pitch, sink, dx, keep=(None, T.L - crush), rough=3)
    edge = T.world(T.L - crush, 40, pitch, sink, dx)[0]
    if u > 0:                                                   # folded plates
        r = np.random.default_rng(4)
        with f.world() as p:
            for a, b, e in r.random((70, 3)):
                x, y = edge - 6 + 22 * a, -30 + 82 * b
                p.poly([(x, y), (x + 7 + 8 * e, y + 4 * (e - .5)), (x + 5, y + 9)], ('#20242c', '#5a2018', '#8f949c')[int(e * 3)], edge='#0a0c10', ew=.3)
    f.art(T.berg(), 505, 0, scale=1.15)
    f.burst(edge + 10, 24, crash, 90, 120, '#dff4ff', 3.2, 2.0, seed=5)
    f.burst(edge, 10, crash, 60, 90, '#ffc070', 1.5, 1.2, seed=6)
    f.bloom(.55, 160)
    surface(f)
    f.hud('WHAT IF', 'HEAD-ON', 'THIS DID NOT HAPPEN', SKY)
    if i in (c('head5'), c('head6'), c('head7')):
        for n in range(6):
            number(f, n, pitch, sink, SKY if n < 2 else WHITE, 66, 1)
    if i == c('head3') and u > .9:
        a, b = T.world(T.L - crush, 88, pitch, sink, dx), T.world(T.L, 88, pitch, sink, dx)
        f.arrow(((a[0] + b[0]) / 2, a[1]), a, GOLD, 10, f.k(i, 1.4, .3))
        f.arrow(((a[0] + b[0]) / 2, a[1]), b, GOLD, 10, f.k(i, 1.4, .3))
        f.label('80 TO 100 FT', (a[0] + b[0]) / 2, a[1] + 8, 64, GOLD, f.k(i, 1.4, .3))
    big(f, 'head1', 'NO TURN?', GOLD, 160, delay=1.6)
    big(f, 'head6', 'STILL AFLOAT', GREEN, 160, delay=.9)
    if i == c('head7'):
        f.big(i, '2 BOXES, NOT 5', 215, 150, GOLD, delay=.3)


def seats(f, i0):
    """2,240 people as dots, 1,178 seats as light."""
    c = N
    x = f.s
    cols, gap = 80, mix(19.2, 22.4, f.k(c('boat4'), 0, .9))
    ox, oy = W / 2 - cols * gap / 2, mix(300, 262, f.k(c('boat4'), 0, .9))
    k = cl(f.since(c('boat3')) / 1.2)
    lit = int(1178 * eo(f.since(c('boat2'), 1.4) / 1.3)) if f.since(c('boat2'), 1.4) > 0 else 0
    for n in range(2240):
        r, q = divmod(n, cols)
        on = n < lit
        if not on and n >= 1178 and k <= 0:
            continue
        a = 1. if on else .9 * cl(k * 2240 / 1062 * 1.4 - (n - 1178) / 1062) if n >= 1178 else .14
        if a > .02:
            x.dot(ox + q * gap, oy + r * gap, 6.4, (.45, .95, .62) if on else (1, .36, .28) if n >= 1178 else (.5, .55, .62), a)


def s_boats(f, i0):
    c = N
    i = f.i
    if i in (c('boat2'), c('boat3'), c('boat4')):
        f.view(0, 0, 1)
        f.sky([(-600, '#080d1a'), (600, '#101a30')])
        seats(f, i0)
        if i == c('boat2'):
            f.hud('LIFEBOATS', '20', '1,178 SEATS', GREEN)
        else:
            f.hud('NO SEAT FOR', '1,062', 'OF 2,240 PEOPLE', RED)
        big(f, 'boat4', 'LEGAL', GOLD, 170, delay=.8, y=190)
        return
    m = {c('boat1'): 45, c('boat5'): 65, c('boat6'): 66, c('boat7'): 70, c('boat8'): 80, c('boat9'): 84, c('band1'): 95, c('band2'): 110, c('boat10'): 50, c('boat11'): 90}[i]
    pitch, sink = T.pose(m)
    if i in (c('boat5'), c('boat6')):                           # one boat, close
        u = f.t - f.q[c('boat5')][0]
        drop = 22 * ss((u - 2.2) / 5)
        f.view(0, 7, 17, 560)
        f.sky(NIGHT, 1)
        with f.world() as p:
            p.box(-80, -90, 80, 22, p.shade(0, 22, 0, -60, [(0, '#1c1f28'), (1, '#0b0c11')]))
            for y in (-34, -18, -2):
                for x in range(-60, 61, 8):
                    p.disc(x, y, 1.1, '#ffd98a')
            p.box(-80, 14, 80, 15, '#caa24a')
            p.box(-80, 15, 80, 26, '#d8d6d0')
            for x in range(-60, 61, 11):
                p.box(x, 17, x + 5, 23, '#ffd98a')
            for s in (-1, 1):
                p.line([(s * 11, 26), (s * 11, 34), (s * 10, 36)], '#e8e6e0', .7)
                p.line([(s * 10, 36), (s * 10, 12 - drop)], '#cbb890', .2)
            for k in range(13):
                p.person(-52 + k * 8.5, 26, 5.8, '#0a0c12', arms=.3 + .3 * (k % 3 == 0))
            with p.at(0, 8 - drop):
                p.poly([(-15, 4.4), (-13, -1.4), (13, -1.4), (15.5, 5), (0, 3.6)], '#f2efe6', edge='#6a665c', ew=.3)
                p.line([(-14.4, 3), (14.8, 3.4)], '#b98a3c', .3)
                for k in range(65):                             # seats: 65, taken: 28
                    x, y = -11.6 + (k % 13) * 1.93, 4.6 + (k // 13) * 1.9
                    taken = k < 28
                    a = ss((u - .5 - .012 * k) / .15)
                    if taken:
                        p.disc(x, y + .9, .56, '#e2b48c', a)
                        p.line([(x, y - .6), (x, y + .2)], ('#2a3146', '#5a2f2a', '#3f4a3c')[k % 3], 1.2, a)
                    else:
                        p.disc(x, y + .4, .62, None, a * ss((u - 1.2) / .4), edge='#ffffff', ew=.13)
        f.bloom(.45, 170)
        f.hud('FIRST LIFEBOAT', '28 OF 65' if i == c('boat6') else '65 SEATS', colour=RED if i == c('boat6') else GOLD)
        return
    if i in (c('boat8'), c('boat9')):                           # the men who kept the lights on
        f.view(-112, mix(-7, -14, f.k(c('boat9'), 0, .9)), 12.5 + .3 * f.since(c('boat8')) + 5 * f.k(c('boat9'), 0, .9), 560)
        sea(f)
        cutship(f, pitch, sink, T.levels_at(m))
        with f.world() as p:
            for n in range(9):
                x = -152 + n * 9.6
                y = T.world(x + 441, 7.2, pitch, sink)[1]
                p.person(x, y, 5.7, '#0c0a0a', step=.4 * math.sin(f.t * 5 + n), arms=.4 + .3 * math.sin(f.t * 6 + n * 2), face=1 if n % 2 else -1)
            x, y = T.world(330, 34, pitch, sink)
            p.lamp(x, y, 46, (1, .78, .42), .38 + .05 * math.sin(f.t * 30))
        f.bloom(.5, 165)
        surface(f, front=.12)
        big(f, 'boat8', '35 ENGINEERS', GOLD, 140, delay=2.0)
        if i == c('boat9'):
            f.veil('#000000', .5 * f.k(i, .1, 1))
        clock(f, m)
        return
    if i in (c('band1'), c('band2')):                           # on the boat deck, close
        f.view(20, 74, 15, 600)
        f.sky(NIGHT, 1)
        rocket(f, f.q[c('band1')][0] + .3, 40, 3)
        with f.world() as p:
            tilt = -T.pose(m)[0]
            with p.at(20, 62, tilt):
                p.box(-90, -40, 90, 0, '#8a6a48')
                for x in range(-90, 90, 3):
                    p.line([(x, -1.2), (x, 0)], '#5a4128', .15)
                p.box(-90, 0, 90, 13, '#d9d6ce')
                for x in range(-84, 90, 14):
                    p.box(x, 3, x + 7, 10, '#ffdf98', edge='#8a7a5a', ew=.3)
                p.box(-90, 13, 90, 14.2, '#f2efe6')
                p.lamp(0, 8, 40, (1, .84, .55), .5)
                for n in range(8):
                    x, bow = -24 + n * 6.4, math.sin(f.t * 3.4 + n * .9)
                    p.person(x, -1.6, 6.2, '#0c0d13', arms=.5)
                    if n in (0, 1, 2):                          # violins
                        p.disc(x + 1.5, 3.4, .55, '#9a5526', squash=.7)
                        p.line([(x + 1.6, 3.5), (x + 2.9, 3.9)], '#5a3014', .18)
                        p.line([(x + .8 + .5 * bow, 4.5), (x + 2.6 + .5 * bow, 3.0)], '#f0e6d0', .10)
                    elif n in (4, 5, 6):                        # cellos and the bass
                        k = 1 + .3 * (n == 5)
                        p.disc(x + 1.5, .1 * k, 1.05 * k, '#8a4a20', squash=1.35)
                        p.line([(x + 1.5, 1 * k), (x + 1.2, 4.2 * k)], '#4a2812', .24)
                        p.line([(x + .4 + .6 * bow, 1.1), (x + 3 + .6 * bow, .5)], '#f0e6d0', .10)
                for n in range(9):
                    p.person(34 + n * 5.2, -1.6, 5.9, '#07080c', arms=.1 + .2 * (n % 2), face=-1)
                for n in range(6):
                    p.person(-40 - n * 6, -1.6, 5.9, '#07080c', arms=.1)
        f.bloom(.55, 165)
        big(f, 'band1', '8 MUSICIANS', GOLD, 140, delay=.5)
        clock(f, m)
        return
    if i in (c('boat10'), c('boat11')):                         # the map
        f.view(0, 0, 1)
        f.sky([(-600, '#06121e'), (600, '#0a1c2e')])
        u = f.t - f.q[c('boat10')][0]
        with f.world() as p:
            for x in range(-900, 901, 90):
                p.line([(x, -560), (x, 560)], '#1f4058', 1.2, .5)
            for y in range(-540, 541, 90):
                p.line([(-960, y), (960, y)], '#1f4058', 1.2, .5)
            for n in range(4):
                v = (u * .5 + n / 4) % 1
                p.disc(-420, 120, 900 * v, None, .8 * (1 - v), edge=RED, ew=4)
            a, b = (620, -260), (-420, 120)
            p.line([a, b], '#7fb8dc', 3, .7, dash=[14, 12])
            g = .22 * ss((u - 2) / 4)
            x, y = mix(a[0], b[0], g), mix(a[1], b[1], g)
            p.disc(-420, 120, 13, RED)
            p.lamp(x, y, 70, (.5, .9, 1), .7)
            p.poly([(x - 34, y + 8), (x + 28, y + 8), (x + 36, y + 14), (x + 28, y - 12), (x - 26, y - 12)], '#e8f4ff')
        f.label('TITANIC', -420, 170, 64, RED)
        f.label('CARPATHIA', mix(620, -420, g), mix(-260, 120, g) - 74, 64, SKY)
        if i == c('boat11'):
            f.hud('ARRIVES AT', '4:00 AM', 'TITANIC WILL BE GONE AT 2:20', RED)
        else:
            big(f, 'boat10', 'SOS', RED, 170)
        return
    f.view(mix(-30, 30, f.k(i, 0, 4)), 46, 1.85)
    sea(f)
    smoke(f, .6, pitch, sink)
    T.place(f, T.ship('skin'), pitch, sink)
    f.bloom(.7, 145)
    surface(f)
    for n, x in enumerate((-250, -120, 60, 230)):
        rowboat(f, x - 7 * f.since(i), -6, .8, 7)
    rocket(f, f.q[i][0] + .5, 120, 2)
    rocket(f, f.q[i][0] + 2.0, 60, 4)
    clock(f, m)


def s_near(f, i0):
    """The Californian, stopped in the ice, with Titanic's lights on the horizon."""
    c = N
    i = f.i
    if i in (c('near4'), c('near5'), c('near6')):               # her radio cabin, cut open
        off = i > c('near5') or f.since(c('near5'), 1.2) > 0
        f.view(0, 7, 38 + .8 * f.since(c('near4')), 560)
        f.sky([(-40, '#0a0c12'), (60, '#101626')])
        with f.world() as p:
            p.box(-60, -40, 60, 0, '#2a1e16')
            p.box(-18, 0, 18, 11, '#7a5a3c' if not off else '#33291f')
            for y in np.arange(.8, 11, 1.1):
                p.line([(-18, y), (18, y)], '#4a3422', .06, .7)
            p.box(-60, 11, 60, 40, '#141821')
            p.box(-60, 0, -18, 11, '#141821')
            p.box(18, 0, 60, 11, '#141821')
            p.disc(10, 7.4, 1.5, '#0a1428', edge='#c9a24a', ew=.3)
            for a, b, e, g in R[:12]:
                p.disc(10 + 2.4 * (a - .5), 7.4 + 2.4 * (b - .5), .05, WHITE, .8)
            p.box(-15, 3.0, -4, 3.4, '#5a3c24')                 # desk, set, key and headphones
            p.box(-14.6, 0, -14.1, 3, '#5a3c24')
            p.box(-5, 0, -4.5, 3, '#5a3c24')
            p.box(-14, 3.4, -9, 7, '#3a2a1c', edge='#a8844a', ew=.12)
            for n in range(3):
                p.disc(-12.9 + n * 1.4, 5.8, .46, '#ffb347' if not off else '#2a2018', edge='#c9a24a', ew=.08)
                if not off:
                    p.lamp(-12.9 + n * 1.4, 5.8, 2.4, (1, .65, .25), .5 + .3 * math.sin(f.t * 14 + n * 2))
            p.box(-7.4, 3.4, -5.8, 3.65, '#c9a24a')
            p.box(4, 1.2, 15.6, 1.9, '#5a3c24')                 # bunk
            p.box(4, 1.9, 15.6, 2.7, '#d9d4c6')
            p.box(4.2, 2.7, 6.4, 3.4, '#f2efe6', r=.3)
            if not off:
                p.box(-6.4, 0, -3.4, 1.7, '#4a3220')
                p.line([(-3.2, 0), (-3.4, 1.9), (-5.2, 2.0)], '#1a2030', .8)
                p.line([(-5.2, 2.0), (-5.0, 4.3)], '#1a2030', 1.3)
                p.disc(-5.1, 5.6, .72, '#e2b48c')
                p.disc(-5.0, 5.9, .74, '#2a1c14', squash=.8)
                p.line([(-5.0, 4.0), (-6.0, 3.5 + .1 * abs(math.sin(f.t * 16)))], '#1a2030', .5)
                p.lamp(-6, 9, 13, (1, .84, .55), .6)
            else:                                               # asleep
                p.disc(5.6, 3.5, .72, '#e2b48c')
                p.poly([(6.3, 2.7), (15.2, 2.7), (14.8, 3.6 + .12 * math.sin(f.t * 1.8)), (6.6, 4.1 + .15 * math.sin(f.t * 1.8))], '#3a5a7a')
                p.lamp(10, 7.4, 5, (.4, .6, 1), .35)
        f.bloom(.45, 170)
        if off:
            for n in range(3):
                u = (f.t * .45 + n / 3) % 1
                f.label('Z', 6 + 1.6 * u + .3 * math.sin(u * 9), 4.6 + 3.4 * u, 50 + 40 * u, SKY, (1 - u) * .9)
        f.hud('RADIO' if i < c('near6') else 'IMPACT IN', 'ON' if not off else 'OFF' if i < c('near6') else '10 MIN', colour=GREEN if not off else RED)
        return
    f.view(*f.track([(i0, (60, 34, 2.3)), (c('near3'), (0, 40, 1.6)), (c('near7'), (250, 66, 2.1))], 1.5), 640)
    sea(f)
    far = 470
    with f.world() as p:
        for a, b, e, g in R[:60]:                               # loose ice
            x, s = -640 + 1280 * a, 5 + 12 * e
            p.poly([(x - s, -1), (x - s * .4, s * .30), (x + s * .5, s * .22), (x + s, -1)], '#dcecf4', .85)
        # the smaller ship, about 447 ft, one funnel
        with p.at(-190, 0):
            p.poly([(-223, 34), (-210, -4), (208, -4), (224, 38), (130, 28), (-130, 28)], '#15171d', edge='#4a505c', ew=1)
            p.box(-60, 28, 62, 44, '#b9b4a8')
            p.poly([(-8, 44), (12, 44), (9, 88), (-11, 88)], '#c9603c')
            p.box(-10.6, 78, 9.4, 88, '#15161a')
            for x in (-150, 150):
                p.line([(x, 28), (x - 4, 128)], '#8a6a44', 2)
            for x in range(-50, 60, 12):
                p.disc(x, 37, 2, '#ffd98a')
            for x in range(-190, 200, 22):
                p.disc(x, 16, 1.5, '#ffd98a')
            p.person(30, 44, 9, '#05070b')
            p.person(44, 44, 9, '#05070b')
        for k in range(26):                                     # Titanic, tiny, all lights
            p.disc(far + k * 2.1, 5 + 1.6 * (k % 3) - .05 * k, .8, '#ffe3a0')
        p.lamp(far + 26, 6, 60, (1, .85, .5), .45)
        if i == c('near7'):
            for n, d in enumerate((.2, 1.3, 2.4)):
                u = f.since(i, d)
                if 0 < u < 2:
                    y = 74 * eo(u / .5)
                    k = max(0, 1 - (u - .5) / 1.5) if u > .5 else 1
                    p.lamp(far + 30, y, 60 if u > .5 else 9, (1, 1, .92), .95 * k)
                    for q in range(12):
                        an = q * .5236
                        v = 40 * eo((u - .5) / 1.2)
                        if u > .5:
                            p.disc(far + 30 + v * math.cos(an), y + v * math.sin(an) - 6 * (u - .5), .9, '#fffbe8', k)
    f.bloom(.6, 160)
    surface(f, front=.7)
    f.tag('CALIFORNIAN', -190, 146, WHITE, f.k(c('near2'), .1, .3), 54, 'c')
    f.tag('TITANIC', far + 26, 34, GOLD, f.k(c('near2'), .8, .3) * (i < c('near7')), 46, 'c')
    if i == c('near3'):
        k = f.k(i, .6, .5)
        f.arrow((240, 60), (20, 60), GOLD, 10, k)
        f.arrow((240, 60), (far - 10, 60), GOLD, 10, k)
        big(f, 'near3', '5 TO 20 MILES', GOLD, 150, delay=.9)
    big(f, 'near7', 'NOBODY WOKE HIM', RED, 140, delay=2.0)


def s_end(f, i0):
    c = N
    i = f.i
    tb = f.q[c('end6')][0] + .55
    if f.t < tb:
        m = float(np.interp(f.t, [f.q[i0][0], f.q[c('end3')][0], f.q[c('end5')][1], tb], [140, 145, 156, 157]))
        pitch, sink = T.pose(m)
        f.view(*f.track([(i0, (120, 34, 2.2)), (c('end3'), (-20, 60, 1.75)), (c('end4'), (-150, 74, 2.3)), (c('end5'), (-96, 50, 3.0))], 1.6))
        f.shake(2.4 * f.k(c('end5')))
        sea(f)
        inside = i in (c('end3'), c('end4'), c('end5'))
        if inside:
            cutship(f, pitch, sink, T.levels_at(m), peel=f.k(c('end3'), .1, .9))
        else:
            T.place(f, T.ship('skin'), pitch, sink)
        f.bloom(.65, 150)
        surface(f)
        with f.world() as p:
            for n in range(26):                                 # people moving aft along the deck
                s = 60 + n * 17 + 5 * math.sin(n)
                x, y = T.world(s, 101.5 if s > 170 else 79, pitch, sink)
                p.person(x, y, 6, '#05070b', step=.6 * math.sin(f.t * 6 + n), arms=.4, face=-1)
        if i == c('end4'):
            a = f.k(i, .9, .4)
            x, y = T.world(120, 20, pitch, sink)
            f.arrow((x, y + 10), (x, y - 50), RED, 22, a)
        if i == c('end5'):
            x, y = T.world(T.BREAK, 60, pitch, sink)
            with f.world() as p:
                for n in range(4):
                    q = f.k(i, .3 + .35 * n, .3)
                    p.line([T.world(T.BREAK + 5 * math.sin(n * 3 + k), 101 - k * 9 * q, pitch, sink) for k in range(5)], '#ffb46a', .8, q)
        for n, x in enumerate((-370, -300, 330)):
            rowboat(f, x, 0, .8, 8)
        clock(f, m)
        big(f, 'end2', '1,500+ STILL ON BOARD', RED, 120, delay=1.8)
        return
    u = f.t - tb
    stern, bow = T.pieces(u * .92)
    f.view(*f.track([(c('end6'), (-90, 40, 2.4)), (c('end7'), (30, -60, 1.5)), (c('end8'), (-110, 70, 2.0)), (c('end9'), (-110, 44, 2.0))], 1.6))
    f.shake(8 * max(0, 1 - u / 2.2))
    sea(f)
    sh, bh = T.halves()
    for art, (a, b, dx, dy) in ((bh, bow), (sh, stern)):
        T.place(f, art, a, b, dx, dy)
    x, y = T.world(T.BREAK, 50, *stern)
    f.burst(x, y, tb, 110, 130, '#ffc36a', 2.2, 1.8, seed=3, up=False)
    f.burst(-60, 0, tb + .5, 80, 80, '#d6f2ff', 3.4, 1.8, seed=5)
    f.bloom(.6, 150)
    surface(f)
    with f.world() as p:
        for a, b, e, g in R[:90]:                               # air boiling up
            q = (a + f.t * .5) % 1
            p.disc(-110 + 230 * (b - .5), -260 * (1 - q), 1 + 3 * e, '#d9f3ff', .5 * (1 - abs(2 * q - 1)) * ss((u - 1) / 1))
    f.veil('#fff0d8', .5 * max(0, 1 - u * 4))
    for n, x in enumerate((-400, -330, 210, 300)):
        rowboat(f, x, 0, .8, 8)
    clock(f, 158 if i < c('end9') else 160)
    big(f, 'end6', 'SHE BREAKS IN TWO', RED, 130, delay=.6)


def s_cold(f, i0):
    c = N
    i = f.i
    dawn = ss((f.t - f.q[c('cold3')][0] + .3) / 1.6)
    f.view(0, 26, 3.0, 600)
    a = lambda n, d: tuple(mix(x, y, dawn) for x, y in zip(n, d))
    f.sky([(-600, a((.01, .03, .05), (.03, .10, .16))), (-.01, a((.06, .14, .22), (.30, .42, .52))), (0, a((.10, .13, .24), (.98, .72, .52))), (60, a((.05, .08, .18), (.62, .60, .70))), (260, a((.02, .03, .09), (.24, .36, .56)))], 1 - dawn)
    if dawn > 0:
        with f.world() as p:
            p.lamp(150, 4, 120, (1, .78, .5), .7 * dawn)
            for x, h in ((-250, 26), (-190, 16), (232, 34), (290, 20)):
                p.poly([(x - 36, 0), (x - 14, h), (x + 4, h * .8), (x + 30, 0)], '#e8f2f8', dawn)
            x = mix(420, 176, eo((f.t - f.q[c('cold3')][0]) / 3))
            p.poly([(x - 110, 4), (x + 104, 4), (x + 116, 24), (x + 30, 21), (x - 116, 24)], '#14161c', dawn)
            p.box(x - 74, 21, x + 70, 34, '#e6e2d8', dawn)
            p.poly([(x - 8, 34), (x + 8, 34), (x + 6, 70), (x - 10, 70)], '#c0392b', dawn)
            p.box(x - 9.6, 62, x + 6.4, 70, '#15161a', dawn)
            for k in range(-100, 100, 9):
                p.disc(x + k, 13, 1.2, '#ffd98a', dawn)
    surface(f)
    for n, (x, s) in enumerate(((-230, .9), (-140, 1.2), (-40, 1.5), (70, 1.1), (-300, .7))):
        rowboat(f, x + 3 * f.since(i0), -4 * s, s, 8, lamp=dawn < .6)
    if dawn < 1:
        f.puffs(0, 2, 26, 26, 640, 26, '#8fa8c4', .16 * (1 - dawn), .06, seed=3)
    f.bloom(.5, 165)
    if i <= c('cold2'):
        f.hud('WATER', '28°F', 'FREEZING IS 32', SKY)
    big(f, 'cold2b', '400+ EMPTY SEATS', RED, 130, delay=.9)
    if i >= c('cold3'):
        clock(f, 260)
    big(f, 'cold3', 'ABOUT 700 ALIVE', GREEN, 130, delay=1.4)
    big(f, 'cold4', 'MORE THAN 1,500 LOST', WHITE, 120)


def s_deep(f, i0):
    c = N
    i = f.i
    if i <= c('deep3'):
        u = cl((f.t - f.q[c('deep2')][0]) / 3.6)
        d = 12500 * ss(u) if i >= c('deep2') else 0
        k = d / 12500
        f.view(0, 0, 3)
        f.sky([(-190, tuple(mix(a, b, k) for a, b in zip((.02, .10, .18), (.004, .008, .012)))), (190, tuple(mix(a, b, k) for a, b in zip((.08, .30, .44), (.008, .016, .024))))])
        for a, b, e, g in R:
            y = (b * 1400 + d * .9 + f.t * 20) % 1400 - 160
            f.s.dot(a * W, H - y, 1.4 + 2.2 * e, (.75, .9, 1), .4)
        if i == c('deep1'):
            with f.world() as p:
                x = -210 + 26 * f.since(i)
                p.box(-400, 96, 400, 400, '#8fb8d0')
                p.line([(-400, 96), (400, 96)], '#e8f6ff', 1.2)
                p.poly([(x - 26, 104), (x + 28, 106), (x + 22, 92), (x - 22, 92)], '#c0392b')
                p.box(x - 12, 104, x + 6, 114, '#f2efe6')
                for n in range(5):
                    u = (f.t * .5 + n / 5) % 1
                    q = [(x + 210 * u * math.sin(an), 90 - 210 * u * math.cos(an)) for an in np.linspace(-.6, .6, 12)]
                    p.line(q, SKY, 1.3, .8 * (1 - u))
            f.label('?', 170, -96, 260, GOLD, .5 + .4 * math.sin(f.t * 3))
            f.hud('YEARS LOST', str(int(73 * eo(f.since(i, .2) / 2))))
            f.bloom(.3)
            return
        floor = f.k(c('deep3'), -.2, .8)
        with f.world() as p:
            y = mix(-330, -120, floor)
            p.poly([(-340, y)] + [(x, y + 5 * math.sin(x * .05) + 3 * math.sin(x * .13)) for x in range(-330, 331, 10)] + [(340, y - 300), (-340, y - 300)], '#3a3428')
            if floor > 0:
                p.disc(40, y + 34, 46, '#5a3a24', edge='#8a5a34', ew=2)
                for a in range(3):
                    p.disc(40 + (a - 1) * 27, y + 26 - 8 * (a == 1), 9.5, '#120c08', edge='#a8683a', ew=1.6)
                for a in np.linspace(0, 6.28, 40):
                    p.disc(40 + 41 * math.cos(a), y + 34 + 41 * math.sin(a), 1.1, '#a8683a')
                for a, b, e, g in R[:60]:
                    p.poly([(-300 + 600 * a, y - 2 + 6 * b), (-292 + 600 * a, y + 3 + 6 * b), (-286 + 600 * a, y - 1 + 6 * b)], '#2a2018')
            sy = 70 + 6 * math.sin(f.t)
            p.line([(-60, 200), (-60, sy + 16)], '#c9ced6', .8)
            p.box(-84, sy - 12, -36, sy + 14, '#e0a92c', r=5, edge='#5a430c', ew=1)
            p.box(-88, sy - 18, -32, sy - 13, '#30343c')
            p.poly([(-46, sy - 14), (-20, y), (120, y)], (1, .96, .8), .20 + .12 * floor)
            p.lamp(-46, sy - 14, 26, (1, .96, .8), .9)
        f.bloom(.6, 160)
        f.hud('DEPTH', f'{int(d):,} FT', '1985', SKY)
        big(f, 'deep3', 'A BOILER', GOLD, 160, delay=.8)
    elif i <= c('deep4c'):
        f.view(*f.track([(c('deep4'), (0, 30, .74)), (c('deep4b'), (760, -90, 1.7)), (c('deep4c'), (-770, -90, 1.9))], 1.6))
        f.sky([(-700, '#040608'), (700, '#07131c')])
        for a, b, e, g in R:
            f.s.dot(a * W, (b * H + f.t * 9) % H, 1.4 + 2 * e, (.75, .9, 1), .3)
        with f.world() as p:
            p.poly([(-1400, -210)] + [(x, -210 + 9 * math.sin(x * .013)) for x in range(-1390, 1391, 20)] + [(1400, -1000), (-1400, -1000)], '#3a3428')
        stern, bow = T.halves()
        tone = (.55, .62, .60)
        f.art(bow, 760, -196, -4, pivot=(640, 6), tone=tone)
        f.art(stern, -780, -192, 6, pivot=(200, 6), tone=tone)
        with f.world() as p:
            for a, b, e, g in R[:140]:
                x = -560 + 1080 * a
                p.poly([(x, -208 + 6 * b), (x + 8 + 10 * e, -200 + 12 * g), (x + 16, -208)], '#4a3a2a')
            r = np.random.default_rng(6)                        # what is left of the stern
            for a, b, e in r.random((90, 3)):
                x, y = -980 + 420 * a, -200 + 90 * b * (1 - abs(a - .45))
                p.poly([(x, y), (x + 14 + 20 * e, y + 10 * (e - .4)), (x + 9, y + 15)], ('#3c4648', '#5a3a28', '#2a3032')[int(e * 3)], edge='#10161a', ew=.6)
            for x in (-60, 0, 60):                              # lamps of a submersible
                p.poly([(f.cx + x, 260), (f.cx + x * 2.6 - 90, -230), (f.cx + x * 2.6 + 90, -230)], (.9, .97, 1), .07)
        f.bloom(.4, 180)
        k = f.k(c('deep4'), 1.0, .5) * (i == c('deep4'))
        f.arrow((0, -40), (-520, -40), GOLD, 14, k)
        f.arrow((0, -40), (500, -40), GOLD, 14, k)
        f.label('ALMOST 2,000 FT', 0, 0, 100, GOLD, k)
        f.label('STERN', -800, 190, 70, WHITE, k)
        f.label('BOW', 800, 190, 70, WHITE, k)
    else:
        f.view(0, 0, 1)
        f.sky([(-600, '#0a1828'), (600, '#17324e')])
        k = [f.k(c('deep6'), .2, .3), f.k(c('deep6'), 2.2, .3), f.k(c('deep7'), .5, .3)]
        for n, (text, sub) in enumerate((('A SEAT', 'FOR EVERY PERSON'), ('RADIO', '24 HOURS A DAY'), ('ICE PATROL', 'STILL ACTIVE'))):
            a = k[n]
            x = W / 2 + (n - 1) * 580
            if a > 0:
                f.s.pill(x - 260, 250 + 30 * (1 - a), 520, 480, (.02, .05, .10), .7 * a, 36)
                f.s.text(text, x, 640, 84, GOLD, a, fit=470)
                f.s.text(sub, x, 700, 44, WHITE, a, fit=470)
        with f.world() as p:
            if k[0] > 0:
                with p.at(-580, 170, 3 * math.sin(f.t * 1.6), 9.5 * k[0]):
                    p.poly([(-15, 4), (-13, -2), (13, -2), (15.5, 4.6), (0, 3)], '#f2efe6', edge='#8a857a', ew=.3)
                    for q in range(12):
                        p.disc(-11 + 2 * q, 5.4, .85, '#e2b48c')
            if k[1] > 0:
                p.line([(0, 90), (0, 250)], '#e8f4ff', 8 * k[1])
                for q in range(3):
                    v = (f.t * .7 + q / 3) % 1
                    p.disc(0, 256, 20 + 90 * v, None, (1 - v) * k[1], edge=SKY, ew=6)
            if k[2] > 0:
                p.poly([(500, 100), (540, 210), (570, 236), (610, 180), (650, 160), (680, 100)], '#e8f4fa', k[2])
                a = f.t * 1.6
                p.disc(588, 176, 116, None, k[2], edge=GREEN, ew=4)
                p.line([(588, 176), (588 + 116 * math.cos(a), 176 + 116 * math.sin(a))], GREEN, 5, k[2])
        big(f, 'deep5', 'NEVER AGAIN', GOLD, 170, delay=1.4, y=560)


def s_last(f, i0):
    c = N
    i = f.i
    if i <= c('last3'):
        m = float(np.interp(f.t, [f.q[i0][0], f.q[c('last3')][1]], [2, 118]))
        pitch, sink = T.pose(m)
        f.view(mix(60, 0, f.k(i0, 0, 8)), 26, 1.9)
        sea(f)
        cutship(f, pitch, sink, T.levels_at(m))
        f.bloom(.5, 165)
        surface(f, front=.25)
        for n in range(6):
            number(f, n, pitch, sink, RED if n == 4 else SKY if n < 4 else WHITE, 56, f.k(c('last2'), 1.0 + .1 * n, .2))
        if i == c('last3'):
            for n in range(2, 9):
                s = T.L - T.BULK[n]
                glow_line(f, T.world(s, 6, pitch, sink), T.world(s, 46, pitch, sink), GOLD, 6, f.k(i, .2, .4))
        big(f, 'last1', 'WHAT SANK TITANIC?', WHITE, 130)
        big(f, 'last2', '5, NOT 4', RED, 190, delay=1.4)
        return
    k = f.k(c('last4'), 0, 5)
    f.view(227, -21, mix(40, 52, k), 560)
    sea(f)
    T.place(f, T.ship('skin'))
    door_and_hole(f, 0, 0, 1)


SHOTS = [('open1', s_open), ('open2', s_six), ('open3', s_weight), ('tour1', s_day), ('tour3', s_tour), ('wall1', s_walls), ('ice1', s_ice), ('cut1', s_cuts),
         ('math1', s_andrews), ('math6', s_spill), ('head1', s_headon), ('boat1', s_boats), ('near1', s_near), ('boat10', s_boats), ('end1', s_end), ('cold1', s_cold), ('deep1', s_deep), ('last1', s_last)]


def draw(f):
    shot, first = shot_of(N, SHOTS, f.i)
    shot(f, first)
    u = f.since(first, -.04)
    if first and u < .3:                                        # a short breath between shots
        f.veil('#02040a', 1 - u / .3)


def cover(f):
    pitch, sink = T.pose(153)
    f.view(30, 40, 2.12, 640)
    sea(f)
    cutship(f, pitch, sink, T.levels_at(153))
    f.bloom(.6, 150)
    surface(f)
    f.s.text('HOW TITANIC', 1860, 262, 215, WHITE, outline=.07, fit=930, align='r')
    f.s.text('REALLY SANK', 1860, 470, 215, GOLD, outline=.07, fit=930, align='r')
    w = f.s.width('2 H 40 MIN', 130) + 80
    f.s.pill(70, 850, w, 170, (.78, .10, .08), 1, 30)
    f.s.text('2 H 40 MIN', 70 + w / 2, 985, 130, WHITE, outline=0, shadow=False)


def sound(m):
    at = lambda key, d=0.: m.at(N(key), d)
    parts = [('open1', 'deep', 1.), ('tour1', 'earth', .7), ('wall1', 'time', .6), ('ice1', 'night', .35), ('ice7', 'deep', .9), ('cut1', 'night', .6), ('math1', 'time', .3),
             ('math6', 'deep', .9), ('head1', 'machine', .7), ('boat1', 'night', .4), ('band1', 'time', 0.), ('near1', 'night', .3), ('boat10', 'deep', .6), ('end1', 'deep', 1.), ('cold1', 'space', 0.), ('deep1', 'space', .3), ('deep5', 'earth', .6), ('last1', 'deep', .8)]
    for (key, mood, energy), nxt in zip(parts, parts[1:] + [None]):
        a, b = max(0, at(key) - .2), at(nxt[0]) - .2 if nxt else m.seconds
        hush = [(at('ice11'), at('ice12') + .6)] if key == 'ice7' else [(at('end9') + .9, at('cold1'))] if key == 'end1' else []
        m.score(mood, a, b, energy, hush)
    for key, _ in SHOTS[1:]:
        m.fx(m.whoosh(.9, 250, 4200), max(0, at(key) - .45), .30)
    m.fx(m.boom(2.6), 0, .8)
    m.fx(m.groan(2.6, 70, 52), .1, .9)
    m.fx(m.whoosh(1.4, 220, 5200), 1.3, .5)
    m.fx(m.boom(1.6, 50), at('open2', .35), .8)
    for n in range(6):
        m.fx(m.ping(72 + [0, 3, 5, 7, 10, 12][n], .7), at('open2') + 1.1 + n * .16, .24, n / 3 - .9)
        m.fx(m.ping(72 + [0, 3, 5, 7, 10, 12][n], .7), at('cut3') + .9 + n * .2, .24, n / 3 - .9)
    m.fx(m.boom(2, 40), at('open3') + 1.4, .8)
    m.fx(m.whoosh(1.4, 250, 6000), at('open4') + .9, .5)
    m.fx(m.horn(3, 98), at('tour1') + .2, .7)
    m.fx(m.rush(at('wall1') - at('tour1'), 200, 900), at('tour1'), .08)
    for n in range(3):
        m.fx(m.ping(67 + 3 * n), at('tour2') + .3 + .35 * n, .3)
    m.fx(m.whoosh(1.5, 250, 6000), at('tour3') + .25, .5)
    for k in ('tour4', 'tour5', 'tour6'):
        m.fx(m.ping(76), at(k) + .3, .22)
    m.fx(m.flames(at('tour10') - at('tour8')), at('tour8'), .35)
    d = at('tour11') - at('tour10')
    for n in range(int(d / .42)):
        m.fx(m.knock(70), at('tour10') + n * .42, .5)
    for n in range(15):
        m.fx(m.tick(900 + n * 70), at('wall1') + .45 + n * .07, .3, n / 7.5 - 1)
    for n in range(16):
        m.fx(m.tick(1200), at('wall2') + .3 + n * .05, .2)
    m.fx(m.rush(1.8, 300, 2600), at('wall3') + .8, .3)
    m.fx(m.rush(3.4, 300, 2600), at('wall4') + .5, .3)
    m.fx(m.ping(79, 1.6), at('wall5') + .9, .4)
    m.fx(m.boom(1.8), at('wall6') + 1.5, .8)
    m.fx(m.boom(1.8, 40), at('wall7') + .1, .9)
    for n in range(7):
        m.fx(m.ping(60 - n), at('wall9') + .2 + .07 * n, .2)
    for n, x in enumerate((.25, .85, 1.35, 2.1, 2.6)):
        for k in range(4):
            m.fx(m.tick(1100), at('ice2') + x + k * .07, .5)
        m.fx(m.boom(1.1, 60), at('ice2') + x, .35)
    m.fx(m.rush(at('ice4') - at('ice1'), 150, 800), at('ice1'), .14)
    m.fx(m.boom(2, 36), at('ice7') + .3, .8)
    for n in range(3):
        m.fx(m.bell(), at('ice8') + .1 + n * .34, .75, .2)
    m.fx(m.groan(3, 60, 80), at('ice9') + .2, .7)
    d = at('ice12') - at('ice10') - .8
    for n in range(int(d / .25)):
        m.fx(m.tick(1500 if n % 2 else 1900), at('ice10') + n * .25, .35)
    m.fx(m.boom(3, 34), at('ice12') - .4, 1.4)
    m.fx(m.crack(), at('ice12') - .4, .8)
    m.fx(m.rush(3.2, 180, 1500), at('ice12') - .35, .7)
    m.fx(m.groan(3.2, 120, 84), at('ice12') - .3, 1.4)
    m.fx(m.groan(3.4, 130, 80), at('cut1') + .2, .9)
    m.fx(m.whoosh(1.8, 600, 7000), at('cut3'), .3)
    m.fx(m.whoosh(1.3), at('cut4') + .1, .4)
    for n, x in enumerate((.1, .85, 1.55, 2.0)):
        m.fx(m.boom(1.2, 56), at('cut8') + x, .7)
    m.fx(m.boom(2.6, 32), at('cut9'), 1.4)
    for k in range(4):
        m.fx(m.alarm(.3), at('cut9') + .1 + k * .34, .9)
    m.fx(m.rush(at('math1') - at('cut8'), 260, 3000), at('cut8'), .32)
    for n in range(14):
        m.fx(m.knock(150), at('math1') + n * .52, .3)
    for n in range(4):
        m.fx(m.tick(1300), at('math4') + .25 + n * .24, .5)
    m.fx(m.boom(2.4, 34), at('math4') + 1.95, 1.2)
    m.fx(m.rush(at('head1') - at('math7'), 260, 3400), at('math7'), .34)
    m.fx(m.groan(3, 64, 50), at('math7') + .2, .9)
    m.fx(m.boom(2.4, 36), at('math9') + .4, 1.0)
    m.fx(m.groan(3.4, 58, 74), at('math11'), .9)
    m.fx(m.horn(2, 98), at('head1') + 1.6, .6)
    m.fx(m.explosion(4), at('head3') + .45, 1.4)
    m.fx(m.crack(), at('head3') + .45, 1.0)
    m.fx(m.groan(3.4, 110, 44), at('head3') + .5, 1.6)
    m.fx(m.ping(79, 1.8), at('head6') + .9, .4)
    m.fx(m.crowd(at('boat2') - at('boat1')), at('boat1'), .45)
    for n in range(2):
        m.fx(m.whoosh(.7, 900, 5200), at('boat1') + .5 + 1.5 * n, .4)
        m.fx(m.crack(), at('boat1') + 1.2 + 1.5 * n, .5)
        m.fx(m.whoosh(.7, 900, 5200), at('boat7') + .5 + 1.5 * n, .4)
        m.fx(m.crack(), at('boat7') + 1.2 + 1.5 * n, .5)
    for n in range(24):
        m.fx(m.tick(1700 + 20 * n), at('boat2') + 1.4 + n * .055, .22)
    m.fx(m.boom(2, 38), at('boat3') + .1, .9)
    m.fx(m.crowd(at('boat8') - at('boat5')), at('boat5'), .4)
    m.fx(m.boom(1.8, 40), at('boat6') + .2, .8)
    m.fx(m.rumble(at('band1') - at('boat8'), 80), at('boat8'), .8)
    tune = [62, 66, 69, 74, 73, 69, 66, 67, 71, 69, 66, 64, 62]  # our own slow phrase, bowed
    for n, note in enumerate(tune):
        q = np.arange(int(.95 * 48000)) / 48000
        v = sum(np.sin(2 * np.pi * 440 * 2 ** ((note - 69) / 12) * k * q + .25 * np.sin(2 * np.pi * 5.4 * q)) / k ** 1.4 for k in range(1, 7))
        m.fx(v * np.sin(np.pi * q / .95) ** .7 * .16, at('band1') + .2 + n * .55, .8, .2 * (-1) ** n)
    for n in range(9):
        m.fx(m.tick(1100), at('near4') + .2 + n * .17, .4)
    m.fx(m.clank(200), at('near5') + 1.2, .5)
    m.fx(m.boom(2, 36), at('near6') + .1, .9)
    for x in (.2, 1.3, 2.4):
        m.fx(m.crack(), at('near7') + x + .5, .22)
    m.fx(m.rush(at('boat10') - at('near1'), 150, 700), at('near1'), .10)
    for n, ch in enumerate('... --- ...'):
        if ch != ' ':
            q = np.arange(int((.22 if ch == '-' else .08) * 48000)) / 48000
            m.fx(np.sin(2 * np.pi * 760 * q) * .4, at('boat10') + .2 + n * .24, .6)
    m.fx(m.crowd(at('end6') - at('end1')), at('end1'), .7)
    m.fx(m.groan(4, 58, 90), at('end3'), 1.2)
    m.fx(m.groan(4, 90, 130), at('end4'), 1.4)
    m.fx(m.groan(2.4, 120, 60), at('end5'), 1.6)
    m.fx(m.crack(), at('end6') + .55, 1.6)
    m.fx(m.boom(3.6, 30), at('end6') + .55, 1.8)
    m.fx(m.explosion(4), at('end6') + .7, 1.0)
    m.fx(m.groan(3, 96, 40), at('end6') + .8, 1.6)
    m.fx(m.rush(at('end9') - at('end7') + 1.6, 120, 2200), at('end7'), .55)
    m.fx(m.rush(at('deep1') - at('cold1'), 200, 1200), at('cold1'), .10)
    m.fx(m.horn(2.6, 116), at('cold3') + .3, .6)
    m.fx(m.whoosh(3.4, 100, 1400, False), at('deep2') + .4, .5)
    for n in range(5):
        m.fx(m.ping(88, 1.2), at('deep2') + .3 + n * .9, .25)
    m.fx(m.boom(2.4, 36), at('deep3') + .5, .9)
    for k, x in (('deep6', .2), ('deep6', 2.2), ('deep7', .5)):
        m.fx(m.ping(76, 1.2), at(k) + x, .35)
    m.fx(m.boom(2.2, 36), at('last2') + 1.4, 1.0)
    m.fx(m.groan(3, 64, 50), at('last3'), .8)
    m.fx(m.boom(3.4, 30), at('last5') + .3, 1.2)
