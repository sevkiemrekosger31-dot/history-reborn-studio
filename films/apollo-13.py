"""How Apollo 13 got home. A long film: three ships, one hole, and the things that run out. Spaceship units are feet; maps and dials use pixels."""
import functools
import math

import cv2
import numpy as np
from scipy.interpolate import CubicSpline

from films import apollo_ship as A
from studio.cut import GOLD, GREEN, H, MID, RED, SKY, W, WHITE, Script, cl, cloud_plate, eo, mix, shot_of, ss, star_plate, tint

ID = 'apollo-13'
TOPIC = 'Apollo 13'
TITLE = 'How Did Apollo 13 Get Home? Inside the Dead Spaceship'
ABOUT = ('On April 13, 1970, an explosion tore the side off a spaceship about 200,000 miles from Earth. The oxygen leaked out, the power died, and three men had to live in a lander made for two. '
         'This film cuts the ship open and follows everything that was running out: power, water, clean air and time. It also shows how a drop of two inches started it, and why a broken gauge may have saved them. '
         'Room layouts are simplified and maps are not to scale.')
TAGS = ['Apollo 13', 'NASA', 'Space History', 'How It Happened', 'Cutaway', 'Moon Mission', '1970', 'Documentary']
SOURCES = [
    ('205,000 miles from Earth, 34-second burn, 4 min 24 s burn, about 10 hours sooner, 248,655 miles, 15 minutes of power left', 'https://www.nasa.gov/history/houston-weve-had-a-problem/'),
    ('Event times: fans on, tank failure 93 seconds later, burns, jettison, splashdown', 'https://www.nasa.gov/wp-content/uploads/static/history/SP-4029/Apollo_13h_Timeline.htm'),
    ('45-hour lander stretched to 90, six ounces of water, 38 degrees, no arcing, rain in the cabin, three days instead of three months, debris hid the stars', 'https://www.nasa.gov/history/apollo-13-mission-details/'),
    ('Mission report: cabins of 43 to 60 degrees, carbon dioxide limit 7.6 and peak 14.9, then below 1; hand-flown 14-second burn', 'https://nasa.gov/wp-content/uploads/static/history/alsj/a13/a13_missionreport.pdf'),
    ('Shelf dropped two inches, tank would not empty, 28-volt switch on 65 volts, eight hours, about 1,000 degrees, third tank and steel-covered wires later', 'https://www.nasa.gov/history/50-years-ago-apollo-13-review-board-report'),
    ('Gauge read only to 80 degrees, switches welded shut, bay 4 cover blown off', 'https://nssdc.gsfc.nasa.gov/planetary/lunar/ap13acc.html'),
    ('Review Board: loose fill tube probably displaced, 1.8 seconds without telemetry', 'https://nssdc.gsfc.nasa.gov/planetary/lunar/apollo_13_review_board.txt'),
    ('Moving away at 2,100 mph, tank two at zero within seconds', 'https://nssdc.gsfc.nasa.gov/planetary/lunar/apollo13.pdf'),
    ('Why not turn around, missing Earth by thousands of miles, 12 amps like a vacuum cleaner, water for cooling', 'https://spectrum.ieee.org/amp/apollo-13-we-have-a-solution-part-2-2650248199'),
    ('Square canisters, round holes, a sock and tape; remains of Aquarius in the Pacific', 'https://spectrum.ieee.org/amp/apollo-13-we-have-a-solution-part-3-2650248460'),
    ('Lander has no heat shield, warning light after a day and a half, bags, cardboard and tape', 'https://www.nasa.gov/wp-content/uploads/static/history/SP-350/ch-13-4.html'),
    ('Earth terminator, wristwatch, steam from the lander pushed them off course', 'https://www.universetoday.com/articles/13-things-that-saved-apollo-13-part-6-navigating-by-earths-terminator'),
    ('One whole side missing, farewell Aquarius, 24,689 mph, four miles from the ship', 'https://www.nasa.gov/history/apollo-13-crew-returns-safely-to-earth/'),
    ('Thirteen-foot panel, worry about the heat shield', 'https://www.universetoday.com/articles/13-things-that-saved-apollo-13-part-8-the-command-module-wasnt-severed'),
    ('Radio silence almost a minute and a half too long, by the flight director\'s log', 'https://www.universetoday.com/articles/13-more-things-that-saved-apollo-13-part-6-the-mysterious-longer-than-expected-communications-blackout'),
    ('Broken gauge, extra stirs, the fifth stir', 'https://www.universetoday.com/articles/13-more-things-that-saved-apollo-13-part-1-the-failed-oxygen-quantity-sensor'),
    ('No network carried the show; Lovell: could not have happened at a better time', 'https://www.pbs.org/newshour/nation/houston-weve-had-a-problem-remembering-apollo-13-at-50'),
    ('The distance record fell on April 6, 2026', 'https://www.scientificamerican.com/article/nasas-artemis-ii-astronauts-break-apollos-distance-record/'),
    ('Service module: 24 ft 2 in, contents of bay 4', 'https://www.nasa.gov/wp-content/uploads/static/history/alsj/CSM07_Service_Module_Overview_pp53-60.pdf'),
    ('Command module: size, about 5,000 degrees in reentry', 'https://www.nasa.gov/wp-content/uploads/static/history/alsj/CSM06_Command_Module_Overview_pp39-52.pdf'),
    ('Lander: size, no seats, 32-inch hatch', 'https://www.nasa.gov/wp-content/uploads/static/history/alsj/CSM08_LM_&_SLA_Overview_pp61-68.pdf'),
    ('The joke towing bill', 'https://gizmodo.com/the-only-fun-fact-about-apollo-13s-dramatic-failure-is-1686124526'),
    ('Odyssey is in Hutchinson, Kansas', 'https://www.nasa.gov/history/apollo-13-crew-returns-to-houston/'),
]
N = Script([
    ('open1', 'Two hundred thousand miles from home,|the side of this ship has just *blown off.*', None, .30),
    ('open2', 'The oxygen is leaking out.|The power is *dying.*', None, .30),
    ('open3', 'The only part that still works|was built for *two men,* for *two days.*', None, .30),
    ('open4', 'There are *three* of them.|And Earth is almost *four days* away.', None, .35),
    ('open5', 'So how did *Apollo 13*|ever get home?', None, .60),

    ('ship1', '*April, 1970.*|Three men are flying to the Moon.', 'April, nineteen seventy. Three men are flying to the Moon.', .30),
    ('ship2', "It looks like one ship.|It's really *three.* So let's open them up.", None, .35),
    ('ship3', 'In the middle: the *command module.*|Three seats, side by side.', None, .30),
    ('ship4', 'It is the only piece that can survive|the *fall* back to Earth.', None, .30),
    ('ship5', 'Behind it: the *service module.*|Tanks of fuel, and one big engine.', None, .30),
    ('ship6', 'And here, in one narrow *slice:*|two tanks of oxygen, and three fuel cells.', None, .30),
    ('ship7', 'That slice makes their power. Their water.|And it holds their *air.*', None, .35),
    ('ship8', 'On the front: the *lander.*|Wrapped in gold foil. So bare, it has *no seats.*', None, .30),
    ('ship9', "It can't bring anyone home.|It has no *heat shield.*", None, .35),
    ('ship10', 'So everything depends|on that one *slice.*', None, .60),

    ('bang1', '*April 13.*|Just after nine at night in Houston.', 'April thirteenth. Just after nine at night in Houston.', .30),
    ('bang2', 'The crew has just finished|a *TV show* from space.', None, .25),
    ('bang3', 'Not one network *showed it.*|Moon flights had become routine.', None, .35),
    ('bang4', 'Then Houston asks for one small chore.|*Stir the tanks.*', None, .30),
    ('bang5', 'The oxygen is so cold and thick,|it settles in *layers.*', None, .25),
    ('bang6', 'So inside each tank,|little *fans* mix it up.', None, .30),
    ('bang7', 'Jack Swigert flips the *switch.*', None, .45),
    ('bang8', 'A minute and a half later...', None, .60),
    ('bang9', 'a *bang* runs through the whole ship.', None, .70),
    ('bang10', '"Houston,|we\'ve had a *problem.*"', "Houston, we've had a problem.", .50),
    ('bang11', 'Nobody can see what happened.|They can only watch the *needles.*', None, .30),
    ('bang12', 'Oxygen tank two: *empty.*', None, .30),
    ('bang13', 'Oxygen tank one: *falling.*', None, .40),
    ('bang14', 'Then Jim Lovell looks out the window.|Something is *spraying* into space.', None, .40),
    ('bang15', "It's their *oxygen.*", None, .70),

    ('move1', 'Without oxygen, the fuel cells *stop.*|The lights will go out.', None, .30),
    ('move2', 'There is one small set of batteries left.|But those are for the *landing.*', None, .30),
    ('move3', 'Drain them now,|and nobody can *come home* later.', None, .35),
    ('move4', 'Houston counts what is left.|*Fifteen minutes* of power.', None, .35),
    ('move5', 'And there is only one place to *go.*', None, .30),
    ('move6', 'Through this tunnel,|less than *three feet* wide.', None, .30),
    ('move7', 'They wake up the *lander...*', None, .30),
    ('move8', 'and switch their own ship *off.*', None, .45),
    ('move9', 'Nobody is going to walk on the Moon.|The lander is a *lifeboat* now.', None, .60),

    ('way1', 'So. Which way is *home?*', None, .35),
    ('way2', "You'd turn around, right? But they are flying|*away* from Earth, at two thousand miles an hour.", None, .30),
    ('way3', 'Stopping would take the big engine.|And that sits right next to the *explosion.*', None, .30),
    ('way4', 'Light it, and it might *explode* too.', None, .35),
    ('way5', 'So Houston picks the *long* way.|Around the *Moon.*', None, .30),
    ('way6', 'Its gravity will grab them, swing them around,|and *throw* them back.', None, .30),
    ('way7', "There's just one problem.|On this path, they would *miss* Earth.", None, .25),
    ('way8', 'By *thousands* of miles.', None, .40),
    ('way9', "So they light the *lander's* engine,|and push all three ships at once.", None, .30),
    ('way10', '*Thirty-four seconds.*|The line bends. Now it ends at *home.*', None, .50),
    ('way11', 'Then they go *behind* the Moon.|248,655 miles out.', 'Then they go behind the Moon. Two hundred forty-eight thousand, six hundred fifty-five miles out.', .30),
    ('way12', 'No human had ever been farther from home.|That record stood until *2026.*', 'No human had ever been farther from home. That record stood until twenty twenty-six.', .35),
    ('way13', 'Then one more long push,|to get there about *ten hours* sooner.', None, .60),

    ('cold1', 'But the lander was built|to last *forty-five hours.*', None, .30),
    ('cold2', 'They need about *ninety.*', None, .40),
    ('cold3', 'So they turn things off.|The heaters. The lights. Even the *computer.*', None, .30),
    ('cold4', 'What is left uses about as much power|as a *vacuum cleaner.*', None, .35),
    ('cold5', 'Water is even tighter.|The machines need it to stay *cool.*', None, .30),
    ('cold6', 'So each man drinks *six ounces* a day.|Less than one *cup.*', None, .35),
    ('cold7', 'And with everything off, there is no *heat.*|It sinks to around *forty degrees.*', None, .30),
    ('cold8', 'Water beads on the walls.|Sleep is almost *impossible.*', None, .35),
    ('cold9', 'Then, a day and a half in,|a *warning light* comes on.', None, .60),

    ('air1', "They aren't running out of oxygen.|The lander has *plenty.*", None, .30),
    ('air2', 'The danger is what they breathe *out.*', None, .30),
    ('air3', 'These cans clean the air.|But they were packed for *two* men, not three.', None, .30),
    ('air4', 'The limit is about *eight.*|The needle climbs to almost *fifteen.*', None, .35),
    ('air5', 'Next door, the dead ship is full of spare cans.|But those are *square.*', None, .30),
    ('air6', 'And the holes in the lander are *round.*', None, .40),
    ('air7', 'So engineers on the ground build a fix,|using only what is *on board.*', None, .30),
    ('air8', 'Plastic bags. Cardboard. A sock.|Hoses from their suits. And *tape.*', None, .30),
    ('air9', 'They read the steps up by radio.|The crew *copies* it.', None, .30),
    ('air10', "It's ugly. And it *works.*|The needle drops below *one.*", None, .60),

    ('aim1', 'Now something strange. Something|keeps *pushing* them off course.', None, .30),
    ('aim2', 'Come in a little too shallow,|and they *skip off* the air,|like a stone on a pond.', None, .30),
    ('aim3', 'They have to steer.|But the computer is *off.*', None, .30),
    ('aim4', "And they can't use the stars. A cloud of *wreckage*|is flying along with them.", None, .35),
    ('aim5', 'So they aim at the one thing|nobody could *miss.*', None, .35),
    ('aim6', '*Earth.* They line up the window|with the edge between day and *night.*', None, .30),
    ('aim7', 'Two men steer by hand.|The third counts on his *wristwatch.*', None, .40),
    ('aim8', '*Fourteen seconds.* And stop.', None, .45),
    ('aim9', 'They are back on the *line.*', None, .30),
    ('aim10', "And that mystery push? It was *steam,*|from the lander's own cooling system.", None, .60),

    ('loose1', '*April 17.* Earth is close.|Time to let go of the broken part.', 'April seventeenth. Earth is close. Time to let go of the broken part.', .30),
    ('loose2', 'And for the first time,|they *see* it.', None, .50),
    ('loose3', '"There\'s one whole *side*|of that spacecraft missing."', "There's one whole side of that spacecraft missing.", .40),
    ('loose4', 'A panel *thirteen feet* tall. Gone.', None, .30),
    ('loose5', 'And it was flying|right behind their *heat shield.*', None, .30),
    ('loose6', 'Is the shield cracked?|From inside, there is *no way to check.*', None, .60),

    ('why1', 'So what did this? It began on the *ground,*|eighteen months before the launch.', None, .30),
    ('why2', 'Workers are lifting a shelf of oxygen tanks|when the rig *breaks.*', None, .30),
    ('why3', 'It falls *two inches.*', None, .45),
    ('why4', 'It looks fine. But inside one tank,|a small tube has probably come *loose.*', None, .30),
    ('why5', 'Then, weeks before launch,|that tank refuses to *empty.*', None, .30),
    ('why6', 'So they switch on its heater,|to *boil* the oxygen out.', None, .30),
    ('why7', 'A safety switch should cut the heat|at *eighty degrees.*', None, .30),
    ('why8', 'But it was made for *twenty-eight volts.*|The launch pad gives it *sixty-five.*', None, .30),
    ('why9', 'The switch *welds itself shut.*', None, .40),
    ('why10', 'For *eight hours,* the heater keeps going.|It may have hit a *thousand degrees.*', None, .30),
    ('why11', 'And the gauge only reads to about *eighty.*|So nobody knows.', None, .35),
    ('why12', 'The wires inside are cooked.|Then the tank is filled with pure *oxygen.*', None, .35),
    ('why13', 'All it needs now|is somebody to turn on the *fan.*', None, .70),

    ('fall1', 'Back in space, their real ship|has been dark for more than *three days.*', None, .30),
    ('fall2', 'Now it has to wake up. Writing those steps|normally takes *three months.*', None, .30),
    ('fall3', 'Houston did it in *three days.*', None, .35),
    ('fall4', 'But every panel is *wet.*|One short circuit could end it.', None, .35),
    ('fall5', 'They flip the switches...', None, .70),
    ('fall6', 'and the lights come *on.*', None, .40),
    ('fall7', 'They crawl back through the tunnel,|and let the lifeboat *go.*', None, .30),
    ('fall8', '"Farewell, *Aquarius,*|and we thank you."', 'Farewell, Aquarius, and we thank you.', .50),
    ('fall9', 'Then they *fall.*|Almost *twenty-five thousand* miles an hour.', None, .30),
    ('fall10', 'The heat outside|reaches about *five thousand degrees.*', None, .30),
    ('fall11', 'And the radio goes *silent.*|That part is normal.', None, .30),
    ('fall12', 'Houston knows, almost to the second,|when it should come *back.*', None, .50),
    ('fall13', 'That second comes. *Nothing.*', None, .80),
    ('fall14', 'Thirty more seconds. *Nothing.*', None, .80),
    ('fall15', 'A whole minute. *Nothing.*', None, .90),
    ('fall16', 'Then, almost a minute and a half late...|a *voice.*', None, .80),
    ('fall17', 'Three parachutes *open.*', None, .30),
    ('fall18', 'And as they slow down,|all that water comes loose. It *rains* in the cabin.', None, .30),
    ('fall19', 'They land *four miles* from the rescue ship.|All three, *alive.*', None, .80),

    ('luck1', 'But look at *when* it happened.', None, .35),
    ('luck2', 'Tanks like that are stirred|about *once a day.*', None, .25),
    ('luck3', 'This one blew up|on stir number *five.*', None, .30),
    ('luck4', 'So it should have happened|around day *five.*', None, .30),
    ('luck5', 'By then, two of them would have been|on the *Moon.* With the lifeboat.', None, .45),
    ('luck6', 'But on day two,|a *gauge* in that tank had failed.', None, .30),
    ('luck7', 'So Houston kept asking|for *extra* stirs.', None, .30),
    ('luck8', 'And the tank blew up on day *three,*|with the lander still attached.', None, .35),
    ('luck9', 'One NASA engineer believes|that broken gauge *saved their lives.*', None, .30),
    ('luck10', 'Lovell said the explosion|could not have happened at a *better time.*', None, .70),

    ('end1', 'After that, NASA added a *third* tank,|far from the other two.', None, .25),
    ('end2', 'It took out the fans,|and covered the wires in *steel.*', None, .30),
    ('end3', "And the lander's builder sent a joke bill|to the company that built the other ship.", None, .25),
    ('end4', 'More than three hundred thousand dollars.|For *towing.*', None, .60),
    ('end5', 'The ship that landed|is in a museum in *Kansas.*', None, .35),
    ('end6', 'What is left of the lifeboat|lies at the bottom of the *Pacific.*', None, .45),
    ('end7', 'It was built for two men, for *two days.*', None, .45),
    ('end8', 'It carried three,|for *three and a half.*', None, .90),
])
LINES = N.lines
CHAPTERS = {N('open1'): 'The side blew off', N('ship1'): 'Three ships in one', N('bang1'): 'Stir the tanks', N('move1'): 'Fifteen minutes of power', N('way1'): 'The long way home',
            N('cold1'): 'Built for two days', N('air1'): 'A square can and a round hole', N('aim1'): 'Fourteen seconds on a wristwatch', N('loose1'): 'What was missing',
            N('why1'): 'The two-inch drop', N('fall1'): 'The silence', N('luck1'): 'The gauge that broke in time'}
R = np.random.default_rng(13).random((400, 4))


# --- tools --------------------------------------------------------------------------
@functools.lru_cache(4)
def _haze(tone, seed):
    half = cloud_plate(seed, 3)[:, ::2]
    k = np.clip(np.hstack([half, half[:, ::-1]]) - .52, 0, 1)[..., None] * 2.2      # the ends meet, so it can drift for ever
    return np.clip(k * np.float32([tone[2], tone[1], tone[0]]) * 255, 0, 255).astype(np.uint8)


def space(f, low='#03040a', high='#0a0e1f', stars=1., haze=(.10, .11, .26), drift=5., seed=7):
    """Black sky with slowly drifting stars and a breath of colour."""
    f.sky([(f.cy - 540 / f.z, low), (f.cy + 540 / f.z, high)])
    if haze:
        f.img = cv2.add(f.img, np.roll(_haze(haze, seed), int(f.t * 3) % W, 1))
    if stars > 0:
        f.img = cv2.add(f.img, cv2.convertScaleAbs(np.roll(star_plate(), -int(f.t * drift) % W, 1), alpha=stars))


def ball(f, kind, sx, sy, r, lon=0., lat=.2, light=(-.6, .45, .62), turn=.004):
    f.s.world(kind, sx, sy, r, f.t, lon + f.t * turn, lat, light)
    if kind == 'moon':
        f.s.dot(sx, sy, r + 1, (.02, .03, .08), .34)            # keep it quiet behind the ships


def big(f, key, text, colour=GOLD, size=150, sub=None, delay=.1, y=215, until=None, back=False):
    f.big(N(key), text, y, size, colour, sub, delay, None if until is None else N(until), back)


def part(f, i, share, span=.14):
    """0 to 1 at a share of line i's own length, so pictures stay with the words at any reading speed."""
    a, b = f.q[i]
    return ss((f.t - a - share * (b - a)) / span)


def room_light(f, low, high):
    f.sky([(f.cy - 540 / f.z, low), (f.cy + 540 / f.z, high)])


def plate(p, x0, y0, x1, y1, tone='#2b3444', r=16, edge='#566378', ew=3, bolts=True):
    p.box(x0, y0, x1, y1, p.shade(x0, y1, x1, y0, [(0, tint(tone, 1.35)), (.5, tone), (1, tint(tone, .6))]), r=r, edge=edge, ew=ew)
    if bolts:
        q = min(abs(x1 - x0), abs(y1 - y0)) * .06 + 6
        for x in (x0 + q, x1 - q):
            for y in (y0 + q, y1 - q):
                p.disc(x, y, q * .34, tint(tone, 1.9), edge='#10141c', ew=1)


def dial(f, x, y, r, v, name='', red=None, live=1., marks=None, colour=GOLD):
    """A round gauge in pixels around the picture's centre. v runs 0 to 1, red is the stretch painted red."""
    an = lambda u: math.radians(220 - 260 * u)
    with f.world() as p:
        p.disc(x, y, r * 1.14, '#0b0e15')
        p.disc(x, y, r * 1.09, p.shade(x - r, y + r, x + r, y - r, [(0, '#aab4c4'), (.5, '#5c6779'), (1, '#262d3a')]))
        p.disc(x, y, r, p.shade(x, y + r, x, y - r, [(0, '#10151f'), (1, '#1c2434')]))
        if red:
            p.line([(x + r * .82 * math.cos(an(u)), y + r * .82 * math.sin(an(u))) for u in np.linspace(red[0], red[1], 24)], RED, r * .10, .95, False)
        for k in range(27):
            u = k / 26
            c, s, q = math.cos(an(u)), math.sin(an(u)), .74 if k % 5 == 0 or k in (0, 26) else .84
            p.line([(x + r * q * c, y + r * q * s), (x + r * .92 * c, y + r * .92 * s)], '#e8eef8', r * .022, .9 * live)
        a = an(cl(v))
        c, s = math.cos(a), math.sin(a)
        p.poly([(x + r * .84 * c, y + r * .84 * s), (x - r * .05 * s, y + r * .05 * c), (x - r * .16 * c, y - r * .16 * s), (x + r * .05 * s, y - r * .05 * c)], col3(colour))
        p.disc(x, y, r * .09, '#e8eef8', edge='#10141c', ew=2)
    for u, text in marks or []:
        f.label(text, x + r * .56 * math.cos(an(u)), y + r * .56 * math.sin(an(u)), r * .17, WHITE, .9, dy=r * .06)
    if name:
        f.label(name, x, y - r * .72, r * .155, (.8, .88, 1), 1)


def col3(c):
    return c if isinstance(c, str) else tuple(c[:3])


def meter(f, x, y, w, h, v, name, colour, text='', up=True):
    """A level in a glass column, in pixels around the centre."""
    with f.world() as p:
        p.box(x - w / 2 - 10, y - 10, x + w / 2 + 10, y + h + 10, '#0b0e15', .9, r=18, edge='#aab4c4', ew=4)
        if v > .004:
            p.box(x - w / 2, y, x + w / 2, y + h * cl(v), p.shade(x - w / 2, 0, x + w / 2, 0, [(0, tint(colour, .6)), (.35, tint(colour, 1.3)), (1, tint(colour, .5))]), r=8)
        for k in range(1, 8):
            p.line([(x - w / 2, y + h * k / 8), (x - w / 2 + w * .25, y + h * k / 8)], '#0b0e15', 4, .7)
    f.label(name, x, y - 10, 46, WHITE, 1, dy=52)
    if text:
        f.label(text, x, y + h, 54, colour, 1, dy=-26)


def gas(f, x, y, down=1., n=46, size=1.5, reach=15, tone='#bfe9ff', a=.34, seed=3, drift=2.):
    f.puffs(x, y, n, -reach * down, 2.6, size, tone, a, .34, drift, seed=seed, grow=3.4)


def bits(f, x, y, n=60, spread=34, seed=4, a=1., speed=.6, size=.16):
    """Glittering wreckage that flies along with the ship."""
    with f.world() as p:
        for k, (b, c, d, e) in enumerate(np.random.default_rng(seed).random((n, 4))):
            u = (b + f.t * .02 * speed * (.4 + d)) % 1
            an = c * 6.283
            px, py = x + math.cos(an) * spread * u, y + math.sin(an) * spread * u * .8
            tw = .35 + .65 * abs(math.sin(f.t * (1.2 + 3 * e) + k))
            q = size * (.5 + 1.8 * d * e)
            with p.at(px, py, f.t * 50 * (e - .5) + 90 * d):
                p.poly([(-q, -q * .4), (q * .6, -q * .6), (q, q * .5), (-q * .4, q * .7)], ('#ffd98a', '#dfe9f5', '#9fb2c8')[k % 3], a * tw)


BAY = A.spot(0, 0, -90, 4.1, -8)                                # where the hole is while the ship flies nose to the right


def ringed(f, x, y, rx, ry, colour=GOLD, k=1., w=9):
    if k <= 0:
        return
    with f.world() as p:
        for m, al in ((3.2, .16), (1.8, .3), (1, 1)):
            with p.at(x, y, 0, ry * (1 + .4 * (1 - k)), sx=rx * (1 + .4 * (1 - k))):
                p.c.new_path()
                p.c.arc(0, 0, 1, 0, 2 * math.pi)
            p.c.set_source_rgba(*colour[:3], al * k)
            p.c.set_line_width(w * m / f.z)
            p.c.stroke()


def clockface(p, x, y, r, h, m, s=None, tone='#f4f0e4'):
    p.disc(x, y, r * 1.12, '#20242e')
    p.disc(x, y, r, tone)
    for k in range(12):
        a = k * math.pi / 6
        p.line([(x + r * .80 * math.sin(a), y + r * .80 * math.cos(a)), (x + r * .92 * math.sin(a), y + r * .92 * math.cos(a))], '#20242e', r * .06)
    for v, l, w in ((h / 12 + m / 720, .50, .10), (m / 60, .74, .07)):
        a = v * 2 * math.pi
        p.line([(x, y), (x + r * l * math.sin(a), y + r * l * math.cos(a))], '#20242e', r * w)
    if s is not None:
        a = s / 60 * 2 * math.pi
        p.line([(x - r * .16 * math.sin(a), y - r * .16 * math.cos(a)), (x + r * .82 * math.sin(a), y + r * .82 * math.cos(a))], '#e0342a', r * .035)
    p.disc(x, y, r * .06, '#20242e')


def houston(f, screen, tense=0., t=None):
    """The control room from behind: rows of desks, plain figures and one big screen. screen(p) draws on it, 1000 x 420 units around (0, 0)."""
    t = f.t if t is None else t
    room_light(f, '#0a0d14', '#141b28')
    with f.world() as p:
        p.poly([(-960, 560), (960, 560), (780, 470), (-780, 470)], '#0d121c')
        p.box(-780, -60, 780, 470, '#1a2333')
        x = -770                                                # a side board; the clock hangs on the right
        p.box(x - 105, 120, x + 105, 420, '#0b1220', edge='#3d4c66', ew=4, r=8)
        for k in range(7):
            w = 70 + 80 * abs(math.sin(k * 2.1 + x))
            p.box(x - 85, 380 - k * 38, x - 85 + w, 392 - k * 38, ('#4fd0ff', '#ffd166', '#7dffa8')[k % 3], .55 + .3 * math.sin(t * 2 + k))
        p.box(-630, 60, 390, 500, '#05080f', edge='#50617e', ew=8, r=10)
        with p.at(-120, 280):
            with p.clip([(-510, -212), (510, -212), (510, 212), (-510, 212)]):
                screen(p)
        p.poly([(-960, -60), (960, -60), (1100, -560), (-1100, -560)], '#101722')
    f.bloom(.5, 165)
    with f.world() as p:
        r = np.random.default_rng(4)
        for row, (y, s) in enumerate(((-120, .8), (-255, 1.15), (-440, 1.65))):
            n = (9, 7, 5)[row]
            for k in range(n):
                x = (k - (n - 1) / 2) * 235 * s
                p.box(x - 98 * s, y - 60 * s, x + 98 * s, y + 34 * s, p.shade(0, y + 34 * s, 0, y - 60 * s, [(0, '#4a586e'), (1, '#232c3b')]), r=8)
                for q in (-46, 46):
                    p.box(x + (q - 36) * s, y - 22 * s, x + (q + 36) * s, y + 24 * s, ('#1f6f8f', '#1d6b4b')[(k + row + (q > 0)) % 2], edge='#0c1018', ew=3, r=6)
                    for b in range(3):
                        p.box(x + (q - 28) * s, y + (12 - b * 11) * s, x + (q - 28 + 50 * r.random()) * s, y + (15 - b * 11) * s, '#c9f6ff', .7)
                bob = 2.4 * math.sin(t * (1.1 + .3 * tense) + k * 1.7 + row) * s
                lean = 5 * math.sin(k * 2.3 + row)
                p.box(x - 42 * s, y - 128 * s, x + 42 * s, y - 16 * s + bob, '#d9d3c2' if (k + row) % 3 else '#a9b9cc', r=26 * s, edge='#10141c', ew=3)
                p.disc(x + lean * s, y + 16 * s + bob, 25 * s, ('#4a3626', '#2c2018', '#6b5238', '#8a8378')[(k * 3 + row) % 4], edge='#10141c', ew=3)
                p.line([(x + (lean + 26 * math.cos(a)) * s, y + (16 + 26 * math.sin(a)) * s + bob) for a in np.linspace(.1, math.pi - .1, 12)], '#10141c', 6 * s)


def wave(p, t, live=1., w=1000, colour=SKY, amp=120):
    """A radio trace. live 0 is a flat line."""
    pts = []
    for x in np.linspace(-w / 2, w / 2, 150):
        k = math.exp(-((x / w * 2.6) ** 2)) * live
        pts.append((x, amp * k * (math.sin(x * .055 + t * 14) * .6 + math.sin(x * .021 - t * 9) * .5) * (.55 + .45 * math.sin(t * 5 + x * .004))))
    p.line(pts, colour, 14, .25)
    p.line(pts, colour, 5)


def tank_cut(f, level=.92, spin=0., layers=0., heat=0., loose=0., bare=0., boil=0., spark=0., tone='#1f8fe0', switch=1.):
    """Oxygen tank number two cut open. One unit is its inner radius. Simplified after the Review Board's drawing."""
    t = f.t
    with f.world() as p:
        p.disc(0, 0, 1.16, p.shade(-1.1, 1, 1.1, -1, [(0, '#f4f7fb'), (.4, '#9aa6b8'), (1, '#3b4454')]), edge='#0a0c12', ew=.02)
        p.box(-.16, 1.02, .16, 1.40, '#aab4c4', edge='#0a0c12', ew=.014)
        p.disc(0, 0, 1.07, '#0a0d14')
        p.disc(0, 0, 1.0, p.shade(0, 1, 0, -1, [(0, '#24344e'), (1, '#101a2c')]))
        ring = [(math.cos(a), math.sin(a)) for a in np.linspace(0, 2 * math.pi, 90)]
        with p.clip(ring):
            top = mix(-1, 1, level)
            pts = [(x, top + .016 * math.sin(x * 9 + t * 3) + .012 * boil * math.sin(x * 25 + t * 17)) for x in np.linspace(-1.05, 1.05, 50)]
            p.poly(pts + [(1.1, -1.1), (-1.1, -1.1)], p.shade(0, top, 0, -1, [(0, tint(tone, 1.45)), (1, tint(tone, .5))]))
            if layers > 0:
                for k in range(7):
                    y = top - (k + .5) * (top + 1) / 7
                    p.poly([(-1.1, y + .10), (1.1, y + .10), (1.1, y - .10 + .02 * math.sin(k)), (-1.1, y - .10)], ('#bff0ff', '#0d3f73')[k % 2], .34 * layers)
            p.line(pts, '#e9fbff', .018, .9)
            for a, b, c, e in R[:int(120 * boil)]:
                u = (a + t * (.25 + .5 * e)) % 1
                p.disc(.28 + (b - .5) * (.5 + u) + .02 * math.sin(t * 6 + a * 40), mix(-.8, top, u), .010 + .026 * c, '#eafcff', .7 * (1 - u * .5))
            if heat > 0:
                p.lamp(.30, -.02, .62 + .10 * heat, (1, .42, .12), .85 * heat)
        # the measuring tube, the heater with its two fans, and the fill tube
        p.box(-.10, -.78, .02, .96, p.shade(-.1, 0, .02, 0, [(0, '#6d7889'), (.4, '#e9eef6'), (1, '#566074')]), edge='#0a0c12', ew=.012)
        for y in np.arange(-.70, .9, .16):
            p.disc(-.04, y, .018, '#0a0c12')
        hot = tint('#ff5a22', .6 + .6 * heat)
        p.box(.22, -.66, .38, .66, p.shade(.22, 0, .38, 0, [(0, '#7a6a5c'), (.4, '#e6d2bd'), (1, '#5a4c40')]) if heat < .05 else hot, edge='#0a0c12', ew=.012)
        for k in range(9):
            p.line([(.22, -.56 + k * .14), (.38, -.50 + k * .14)], '#ffd9a0' if heat > .3 else '#8a7462', .018, .9)
        for y in (.76, -.76):
            p.box(.20, y - .05, .40, y + .05, '#2a3140', edge='#0a0c12', ew=.012, r=.02)
            for k in range(3):
                x = .19 * math.cos(t * 13 * spin + k * 2.094)
                p.poly([(.30, y + .02), (.30 + x, y + .05), (.30 + x, y - .05), (.30, y - .02)], '#f4f7fb', .95, edge='#0a0c12', ew=.008)
        lx = .22 * loose
        with p.at(-.42 - lx * .3, .78 - .22 * loose, 9 * loose):
            p.line([(0, 0), (0, -1.36)], '#0a0c12', .085)
            p.line([(0, 0), (0, -1.36)], '#ffd166' if loose else '#c9d2df', .055)
        p.line([(-.42, 1.0), (-.42, .80)], '#0a0c12', .085)
        p.line([(-.42, 1.0), (-.42, .80)], '#c9d2df', .055)
        for k, (x, c) in enumerate(((.13, '#e8443a'), (.165, '#ffd166'), (.47, '#5fd08a'))):       # wires
            q = [(.05 + k * .02, 1.0), (x, .86 - .04 * k), (x + .012 * math.sin(k), .2), (x, -.45), (.26, -.70)]
            p.line(q, c, .024)
            if bare > 0:
                for y in np.arange(-.45, .72, .17):
                    p.line([(x, y + .02 * k), (x, y + .075 + .02 * k)], '#e08a4a', .012 + .016 * bare, bare)
                    p.lamp(x, y + .05, .05, (1, .6, .3), .5 * bare)
        p.box(.40, .16, .52, .34, '#d8dee8' if switch else '#ff5a22', edge='#0a0c12', ew=.012, r=.02)   # the safety switch
        if spark > 0:
            p.lamp(.15, .62, .55 * spark, (1, .95, .75), 1)
            for k in range(7):
                an = k * .9 + int(t * 24) * 1.7
                m = .10 + .16 * ((k * 7 + int(t * 24)) % 5) / 5
                p.line([(.15, .62), (.15 + m * .5 * math.cos(an) + .03, .62 + m * .5 * math.sin(an)), (.15 + m * math.cos(an), .62 + m * math.sin(an))], '#fffbe0', .014, spark)


def toggle(p, x, y, s, on, name=None):
    """One metal switch on a panel, in local units."""
    p.box(x - 60 * s, y - 95 * s, x + 60 * s, y + 95 * s, '#161c28', edge='#7f8ca2', ew=4 * s, r=12 * s)
    p.disc(x, y, 34 * s, '#8b97aa', edge='#0c1018', ew=4 * s)
    k = mix(-1, 1, on)
    p.line([(x, y), (x + 6 * s, y + 62 * s * k)], '#0c1018', 32 * s)
    p.line([(x, y), (x + 6 * s, y + 62 * s * k)], '#e9eef6', 24 * s)
    p.disc(x + 6 * s, y + 66 * s * k, 19 * s, '#ffffff', edge='#0c1018', ew=3 * s)


def hand(p, x, y, s=1., suit='#cfd9e6'):
    """A gloveless hand with one finger out, coming from the lower right. Plain shapes only."""
    for w, c in ((86, '#10131a'), (74, suit)):
        p.line([(x + 330 * s, y - 330 * s), (x + 150 * s, y - 130 * s)], c, w * s)
    for w, c in ((76, '#10131a'), (64, '#d9b594')):
        p.line([(x + 150 * s, y - 130 * s), (x + 92 * s, y - 72 * s)], c, w * s)
    for n, (dx, dy) in enumerate(((44, -92), (66, -112), (94, -126))):
        p.disc(x + dx * s, y + dy * s, 25 * s, '#c99f7c', edge='#10131a', ew=5 * s)
    for w, c in ((42, '#10131a'), (31, '#d9b594')):
        p.line([(x + 88 * s, y - 62 * s), (x + 8 * s, y - 4 * s)], c, w * s)


# --- the opening ----------------------------------------------------------------------
def lost_panel(p, x, y, turn, s=1.):
    """The 13-foot cover of bay 4, tumbling away."""
    with p.at(x, y, turn, s):
        p.poly([(-6.4, -1.7), (6.2, -2.1), (6.5, 1.9), (2.0, 2.3), (-1.0, 1.8), (-6.2, 2.1)], p.shade(0, 2, 0, -2, [(0, '#f6f9fc'), (.5, '#aab4c4'), (1, '#4b5567')]), edge='#141926', ew=.14)
        for k in range(1, 6):
            p.line([(-6.2 + 2.1 * k, -1.8), (-6.2 + 2.1 * k, 1.9)], '#6d7889', .07)
        p.line([(-6.2, .1), (6.3, 0)], '#6d7889', .07)


def s_open(f, i0):
    c = N
    i = f.i
    if i in (c('open4'),):
        f.view(0, 0, 1)
        space(f, haze=(.05, .10, .24))
        ball(f, 'earth', 250, 330, 104, .3)
        ball(f, 'moon', 1760, 330, 150)
        k = cl(f.since(i, 1.3) / 1.6)
        with f.world() as p:
            for n in range(27):
                x = mix(420, -560, n / 26)
                if n / 26 < k:
                    p.disc(x, 230, 7, GOLD, .5 + .5 * math.sin(f.t * 6 + n * .7))
        A.stack(f, 500, 230, -90, 'sm_hole', 'cm', 'lm', 3.6)
        for n, suit in enumerate(('#e9e6da', '#cfd9e6', '#e6d6b4')):
            a = ss(f.since(i, .15 + .28 * n) / .25)
            if a > 0:
                with f.world() as p:
                    A.man(p, -250 + 250 * n, -318 + 12 * math.sin(f.t * 1.6 + n), 360 * (.8 + .2 * a), 5 * math.sin(f.t + n * 2), suit, (30, 60), (-34, -40), (14, -20), (-10, -24), head=n)
        big(f, 'open4', '3 MEN', WHITE, 150, delay=.2) if f.since(i) < 1.25 else f.big(i, 'ALMOST 4 DAYS', 215, 140, GOLD, 'TO EARTH', 1.3)
        return
    cx, cy, z = f.track([(0, (3.6, -1.0, 30)), ((0, .5), (-1.0, -1.6, 38)), (c('open2'), (-5.8, -4.6, 58)), (c('open3'), (21.8, 0, 43)), (c('open5'), (4.6, .4, 29.5))], 1.5)
    f.view(cx, cy, z)
    f.shake(9 * max(0, 1 - f.t / 1.6))
    space(f, haze=(.18, .07, .14) if i < c('open3') else (.05, .10, .24))
    ball(f, 'moon', 1500 - (cx - 4) * 9, 300 + cy * 6, 380 * (z / 30) ** .18, .1)
    if i < c('open3'):
        ball(f, 'earth', 190 - cx * 5, 210, 34, .3)
    cut = i == c('open5')
    turn = -90 + 1.6 * math.sin(f.t * .7) + (3 if cut else 0)
    peel = f.k(c('open5'), .1, 1.1)
    boom = max(0, 1 - f.t / 2.6)
    lights = .45 + .55 * (math.sin(f.t * 23) * math.sin(f.t * 7.3) > -.2) if i == c('open2') else 1
    if cut:
        A.stack(f, 0, 0, turn, 'sm_hole', 'cm_empty', 'lm_three')
        if peel < 1:
            A.stack(f, 0, 0, turn, None, 'cm', 'lm', keep=(None, mix(17, -17, peel)))
    else:
        A.stack(f, 0, 0, turn, 'sm_hole', 'cm', 'lm' if i < c('open3') else 'lm_in', tone=(lights,) * 3 if lights < 1 else None)
    bx, by = A.spot(0, 0, turn, 4.6, -8)
    if boom > 0:
        with f.world() as p:
            p.lamp(bx, by - 1.5, 17 * (.5 + .5 * boom), (1, .72, .34), .95 * boom)
            p.lamp(bx, by - .5, 7, (1, .95, .8), boom)
        f.fire(bx, by - 4.5, 60, -9, 9, 2.6, boom * .8, rate=1.6)
        for n in range(4):
            f.burst(bx + 3 * (n - 1.5), by, -.55 + n * .12, 70, 30, ('#ffd98a', '#ffffff', '#ff9a4a', '#cfd9e6')[n], .20, 4.5, n + 1, 0, False)
    if i <= c('open2'):
        with f.world() as p:
            lost_panel(p, bx + 6 + 1.6 * f.t, by - 7.2 - 2.2 * f.t, -14 + 24 * f.t)
    gas(f, bx, by - .5, 1, 60 if i < c('open3') else 34, 1.5, 17, '#c4e8ff', .30)
    bits(f, bx, by - 3, 70, 30)
    f.bloom(.55, 165)
    if i == 0:
        f.big(0, 'THE SIDE BLEW OFF', 190, 150, WHITE, '200,000 MILES FROM EARTH', -.3)
    if i == c('open2'):
        f.view(0, 0, 1)
        u = f.since(i)
        meter(f, 560, -250, 120, 620, .82 - .13 * u, 'OXYGEN', SKY)
        meter(f, 790, -250, 120, 620, (.66 - .11 * u) * lights, 'POWER', GOLD)
    if i == c('open3'):
        big(f, 'open3', '2 MEN, 2 DAYS', GOLD, 150, delay=1.2)
    if cut:
        big(f, 'open5', 'HOW DID THEY GET HOME?', WHITE, 140, delay=.5)


# --- the three ships ------------------------------------------------------------------
def s_ship(f, i0):
    c = N
    i = f.i
    u = f.since(i)
    if i == i0:
        f.view(4.6, 1.2, mix(27, 29, cl(u / 4)))
        space(f)
        ball(f, 'moon', 1700, 330, 120)
        ball(f, 'earth', 60, 930, 330, .2)
        A.stack(f, mix(-9, 0, eo(u / 3.4)), 0, -90 + 1.2 * math.sin(f.t * .8))
        f.bloom(.4, 180)
        big(f, 'ship1', 'APOLLO 13', WHITE, 170, 'APRIL 11, 1970')
    elif i == c('ship2'):
        d, peel = 6.0 * f.k(i, 1.0, .9), f.k(i, 2.0, 1.1)
        f.view(4.6, 0, mix(29, 25.4, f.k(i, .8, 1)))
        space(f)
        for part, skin, off in (('sm_in', 'sm', -d), ('cm_in', 'cm', 0), ('lm_empty', 'lm', d)):
            key = {'sm': 'sm', 'cm': 'cm', 'lm': 'lm'}[skin]
            other = {k: None for k in ('sm', 'cm', 'lm')}
            if peel > 0:
                A.stack(f, off, 0, -90, **{**other, key: part})
            if peel < 1:
                A.stack(f, off, 0, -90, **{**other, key: skin}, keep=(None, mix(17, -17, peel)))
        f.bloom(.4, 180)
        for n, (x, name) in enumerate(((-9.5 - d, 'SERVICE MODULE'), (4.6, 'COMMAND MODULE'), (16.6 + d, 'LANDER'))):
            f.label(name, x, -9.0, 54, GOLD, f.k(i, 1.4 + .3 * n, .3), dy=20)
        big(f, 'ship2', '3 SHIPS', WHITE, 170, delay=1.2)
    elif i in (c('ship3'),):
        f.view(0, 4.4, mix(58, 63, cl(u / 4)), 575)
        space(f)
        A.stack(f, 0, 0, 0, 'sm_in', 'cm_in', 'lm_empty', cm_tone=None, tone=(.55, .58, .68), lm_tone=(.5, .52, .6))
        f.art(A.art('cm_in'), 0, 0)
        f.bloom(.4, 175)
        big(f, 'ship3', 'COMMAND MODULE', GOLD, 130)
        for n in range(3):
            ringed(f, -2.35 + 2.35 * n, 2.6, 1.05, 2.3, GOLD, f.k(i, 1.7 + .3 * n, .25), 6)
    elif i == c('ship4'):
        f.view(0, 4.0, 47 + u, 560)
        f.shake(3)
        room_light(f, '#ff9a4a', '#0b1230')
        f.sky([(-12, '#e07a3c'), (-2, '#8a3a4c'), (6, '#2c2350'), (18, '#070a1c')])
        f.puffs(0, 2, 40, 22, 20, 3.4, '#ffb066', .22, .9, seed=5)
        f.art(A.art('cm'), 0, 1.2, 4 * math.sin(f.t * 1.3), tone=(1, .86, .76))
        f.fire(0, -1.6, 90, 12, 17, 2.2, .9, rate=1.8)
        with f.world() as p:
            p.lamp(0, -1.2, 11, (1, .75, .35), .75)
        f.bloom(.7, 160)
        big(f, 'ship4', 'THE ONLY WAY DOWN', WHITE, 130)
        f.arrow((11.2, 2.6), (6.9, .3), GOLD, 13, f.k(i, 1.4, .4))
        f.label('HEAT SHIELD', 13.6, 3.2, 66, GOLD, f.k(i, 1.4, .3))
    elif i == c('ship5'):
        f.view(-10.2, 0, mix(48, 51, cl(u / 4)), 570)
        space(f)
        peel = f.k(i, .5, .9)
        A.stack(f, 0, 0, -90, 'sm_in', 'cm_in', None, cm_tone=(.5, .52, .6))
        if peel < 1:
            A.stack(f, 0, 0, -90, 'sm', None, None, keep=(None, mix(8, -8, peel)))
        f.bloom(.4, 180)
        big(f, 'ship5', 'SERVICE MODULE', GOLD, 125, y=165)
        f.tag('FUEL TANK', -8.4, 4.05, WHITE, f.k(i, 1.5, .3), 50, 'c')
        f.tag('BIG ENGINE', -20.3, 0, WHITE, f.k(i, 2.3, .3), 50, 'c')
    elif i in (c('ship6'), c('ship7')):
        a = c('ship7')
        cx, cy, z = f.track([(c('ship6'), (-8.3, -3.4, 92)), (a, (-8.3, -7.6, 70))], 1.0)
        f.view(cx, cy, z * (1 + .01 * f.since(c('ship6'))))
        space(f)
        A.stack(f, 0, 0, -90, 'sm_in', 'cm_in', None, tone=(.42, .44, .52))
        with f.world() as p:                                    # the slice alone stays bright
            p.c.save()
            p.c.rotate(math.radians(-90))
            A.bay(p)
            p.box(1.75, -14.6, 6.2, -2.1, None, edge=GOLD, ew=.10)
            p.c.restore()
        f.bloom(.5, 170)
        if i == c('ship6'):
            f.tag('OXYGEN', -7.35, -1.0, SKY, f.k(i, 1.7, .3), 60, 'c')
            f.tag('FUEL CELLS', -4.3, -1.0, GOLD, f.k(i, 2.6, .3), 60, 'c')
        else:
            for n, (name, tone) in enumerate((('POWER', GOLD), ('WATER', (.35, .62, 1)), ('AIR', SKY))):
                k = f.k(i, (.9, 1.6, 2.6)[n], .3)
                x, y = -14.2 + 5.9 * n, -10.3
                if k > 0:
                    f.arrow((-8.3 + 1.6 * (n - 1), -6.6), (x, y + 2.0), tone, 9, k)
                    with f.world() as p:
                        p.disc(x, y, 1.55 * k, '#0b1120', edge=tone, ew=.13)
                        if n == 0:
                            p.poly([(x + .25, y + 1.05), (x - .62, y - .12), (x - .05, y - .12), (x - .30, y - 1.05), (x + .62, y + .22), (x + .05, y + .22)], tone, k)
                        elif n == 1:
                            p.poly([(x + .72 * math.sin(q) * math.sin(q / 2) ** 1.3, y + .95 * math.cos(q) - .05) for q in np.linspace(0, 2 * math.pi, 40)], tone, k)
                        else:
                            for q in range(3):
                                p.line([(x - .8 + 1.6 * w, y + .5 - .5 * q + .16 * math.sin(w * 7 + f.t * 5 + q)) for w in np.linspace(0, 1, 16)], tone, .17, k)
                    f.label(name, x + 1.9, y, 58, tone, k, 'l', dy=20)
    elif i == c('ship8'):
        f.view(0, .9, mix(31.5, 33.5, cl(u / 5)), 565)
        space(f)
        ball(f, 'moon', 330, 640, 420)
        peel = f.k(i, 2.6, .9)
        if peel > 0:
            f.art(A.art('lm_in'), 0, 0)
        if peel < 1:
            f.art(A.art('lm'), 0, 0, keep=(None, mix(17, -17, peel)))
        f.bloom(.5, 180)
        big(f, 'ship8', 'THE LANDER', GOLD, 130, y=150) if peel < .5 else f.big(i, 'NO SEATS', 150, 130, WHITE, None, 3.0)
        k = f.k(i, 3.4, .3)
        ringed(f, 2.0, 3.8, 2.5, 3.6, GOLD, k, 7)
    elif i == c('ship9'):
        f.view(0, 1.2, 31 - .4 * u, 575)
        f.shake(3)
        f.sky([(-14, '#d8703a'), (-4, '#7a3148'), (6, '#291f4a'), (18, '#070a1c')])
        f.puffs(0, 0, 36, 24, 34, 4.4, '#ff9a5a', .22, .9, seed=5)
        k = ss(u / 2.6)
        f.art(A.art('lm'), 0, 0, 7 * math.sin(f.t * 2.1), tone=(1, mix(.9, .50, k), mix(.85, .32, k)))
        f.fire(0, -10, 110, 20, 30, 2.8, .5 + .5 * k, rate=1.7)
        f.bloom(.7, 160)
        big(f, 'ship9', 'NO HEAT SHIELD', RED, 140, delay=1.2, y=170)
    else:
        f.view(mix(3.6, -3, f.k(i, 0, 3)), mix(0, -2, f.k(i, 0, 3)), mix(29.5, 40, f.k(i, 0, 3)))
        space(f)
        A.stack(f, 0, 0, -90, 'sm_in', 'cm_in', 'lm_empty', tone=(.40, .42, .52))
        with f.world() as p:
            p.c.save()
            p.c.rotate(math.radians(-90))
            A.bay(p)
            p.c.restore()
        f.bloom(.6, 160)
        ringed(f, -8.3, -4.0, 8.0, 4.0, GOLD, f.k(i, .4, .4), 10)
        big(f, 'ship10', 'ONE SLICE', GOLD, 160, delay=.9)


# --- the bang -------------------------------------------------------------------------
def tv(f, x, y, w, h, show, on=1., wood='#7a4a28'):
    """A living-room television of the time. show(p) paints in units of the screen's half height."""
    with f.world() as p:
        for s in (-1, 1):
            p.line([(x + s * w * .40, y - h * .5), (x + s * w * .46, y - h * .72)], '#3a2414', 14)
        p.box(x - w / 2, y - h / 2, x + w / 2, y + h / 2, p.shade(0, y + h / 2, 0, y - h / 2, [(0, tint(wood, 1.4)), (1, tint(wood, .6))]), r=22, edge='#1a1008', ew=6)
        for s in (-1, 1):
            p.line([(x + s * 12, y + h / 2), (x + s * w * .24, y + h * .78)], '#c9ced6', 5)
        sx, sw, sh = x - w * .10, w * .36, h * .40
        p.box(sx - sw - 14, y - sh - 14, sx + sw + 14, y + sh + 14, '#14161c', r=34)
        with p.at(sx, y, 0, sh):
            q = sw / sh
            with p.clip([(q * math.copysign(abs(math.cos(a)) ** .22, math.cos(a)), math.copysign(abs(math.sin(a)) ** .22, math.sin(a))) for a in np.linspace(0, 2 * math.pi, 80)]):
                show(p, q)
                p.poly([(-q, 1), (-q * .2, 1), (-q * .9, -1), (-q, -1)], '#ffffff', .07)
        for k in range(2):
            p.disc(x + w * .40, y + h * (.24 - .24 * k), h * .075, '#d9d3c2', edge='#1a1008', ew=4)
        for k in range(5):
            p.line([(x + w * .35, y - h * (.20 + .045 * k)), (x + w * .45, y - h * (.20 + .045 * k))], '#1a1008', 4)
        p.lamp(sx, y, w * .8, (.6, .8, 1), .16 * on)


def porthole(f, hole_, dark=1.):
    """The lander's wall with its three-cornered window. Paint the view first."""
    wall = [(-1100, 700), (1100, 700), (1100, -700), (-1100, -700)]
    with f.world() as p:
        p.c.set_fill_rule(1)
        p.c.new_path()
        for pts in (wall, hole_):
            for n, q in enumerate(pts):
                (p.c.line_to if n else p.c.move_to)(*q)
            p.c.close_path()
        p.c.set_source(p.shade(-900, 500, 900, -500, [(0, tint('#5d6b7e', dark)), (.5, tint('#3a4556', dark)), (1, tint('#1c2330', dark))]))
        p.c.fill()
        p.c.set_fill_rule(0)
        p.poly(hole_, None, edge='#10141c', ew=44)
        p.poly(hole_, None, edge='#c9d2df', ew=20)
        for n in range(3):
            a, b = hole_[n], hole_[(n + 1) % 3]
            for k in np.linspace(.08, .92, 9):
                p.disc(mix(a[0], b[0], k), mix(a[1], b[1], k), 5, '#5c6779')


def s_bang(f, i0):
    c = N
    i = f.i
    u = f.since(i)
    if i == i0:
        f.view(0, mix(0, 14, cl(u / 4)), mix(1.0, 1.06, cl(u / 4)))

        def show(p):
            p.disc(-330, -20, 92, '#1f6fae', edge='#8fd0ff', ew=5)
            p.disc(350, 30, 42, '#b9bfc9', edge='#ffffff', ew=4)
            pts = [(-330 + 680 * q, -20 + 130 * math.sin(q * 3.0) + 20 * q) for q in np.linspace(0, .84, 40)]
            p.line(pts, GOLD, 6)
            x, y = pts[-1]
            p.disc(x, y, 11 + 4 * math.sin(f.t * 5), '#ffffff')
        houston(f, show)
        f.hud('HOUSTON', '9:05 PM', 'APRIL 13, 1970')
    elif i == c('bang2'):
        f.view(0, 20, mix(1, 1.12, cl(u / 3)))
        room_light(f, '#1a120e', '#2c2028')

        def show(p, q):
            p.box(-q, -1, q, 1, '#8d9aa8')
            for x in (-1.1, 0, 1.1):
                p.lamp(x, 1, 1.1, (1, .92, .7), .7)
            p.box(-q, -1, -q + .45, 1, '#3a4454')
            r = np.random.default_rng(2)
            for a, b, d in r.random((40, 3)):
                p.box(-q + .05 + .36 * a, -.9 + 1.7 * b, -q + .09 + .36 * a, -.86 + 1.7 * b, ('#ffd166', '#7fe3ff', '#ff8a6a')[int(d * 3)])
            for n, (x, y, turn) in enumerate(((-.62, -.95, 12), (.15, -.35, -58), (1.0, -1.0, 22))):
                A.man(p, x, y + .10 * math.sin(f.t * 1.4 + n * 2), 1.75, turn + 7 * math.sin(f.t * .9 + n), ('#e9e6da', '#cfd9e6', '#e6d6b4')[n], (60, 70), (-50, -60 - 30 * math.sin(f.t * 3 + n)), (24, -30), (-6, -40), head=n)
            for y in np.arange(-1, 1, .07):
                p.line([(-q, y), (q, y)], '#0a1020', .014, .35)
        tv(f, -190, -10, 1080, 610, show)
        f.bloom(.4, 175)
        f.hud('TV SHOW', '49 MIN', 'FROM SPACE', live=True)
    elif i == c('bang3'):
        f.view(0, 10, 1.0)
        room_light(f, '#1a120e', '#2c2028')

        def bars(p, q):
            for k, t in enumerate(('#d8d8d8', '#d6d23a', '#3ac6d0', '#3cbf4a', '#c548c0', '#cf3a34', '#3a4ac8')):
                p.box(-q + 2 * q * k / 7, -1, -q + 2 * q * (k + 1) / 7 + .01, 1, t)

        def snow(p, q):
            p.box(-q, -1, q, 1, '#50545c')
            for a, b, d in np.random.default_rng(int(f.t * 15)).random((260, 3)):
                p.box(-q + 2 * q * a, -1 + 2 * b, -q + 2 * q * a + .12, -.95 + 2 * b, '#ffffff' if d > .5 else '#101218', .8)

        def ballgame(p, q):
            p.box(-q, -1, q, 1, '#3f8a45')
            p.poly([(-q, .35), (q, .35), (q, 1), (-q, 1)], '#7fb7e0')
            p.poly([(0, -.9), (.9, -.2), (0, .3), (-.9, -.2)], '#b98a52')
            x = -.8 + 1.6 * ((f.t * .5) % 1)
            A.man(p, 0, -.75, .8, 0, '#f2f2f2', (40, 60), (-30, -40))
            p.disc(x, .1 + .7 * math.sin(math.pi * ((f.t * .5) % 1)), .06, '#ffffff')
        for n, show in enumerate((bars, ballgame, snow)):
            tv(f, -600 + 600 * n, -30, 520, 380, show, wood=('#7a4a28', '#5c3a22', '#8a5a34')[n])
        f.bloom(.35, 185)
        big(f, 'bang3', 'NOT ON TV', RED, 160, delay=.5)
    elif i == c('bang4'):
        f.view(0, 4.4, 62 + u, 575)
        space(f)
        A.stack(f, 0, 0, 0, 'sm_in', 'cm_in', 'lm_empty', tone=(.45, .47, .55))
        f.art(A.art('cm_in'), 0, 0)
        with f.world() as p:
            for n in range(4):
                v = (f.t * .6 + n / 4) % 1
                p.line([(-13 + 9 * v + 2.4 * math.cos(a), 9 - 5 * v + 2.4 * math.sin(a) * (1 + v)) for a in np.linspace(-1.2, .5, 14)], SKY, .14, 1 - v)
        f.bloom(.4, 175)
        f.big(i, '"STIR THE TANKS"', 200, 130, GOLD, None, 1.5)
    elif i in (c('bang5'), c('bang6')):
        spin = f.k(c('bang6'), .5, .9)
        f.view(*f.track([(c('bang5'), (.62, .08, 292)), (c('bang6'), (.42, .08, 305))], 1.0), 535)
        room_light(f, '#080c16', '#141c2e')
        tank_cut(f, .90, spin, layers=1 - f.k(c('bang6'), .8, 1.4))
        with f.world() as p:
            if spin > 0:
                for n in range(5):
                    a0 = f.t * 2.2 + n * 1.257
                    r = .40 + .10 * (n % 3)
                    p.line([(r * math.cos(a0 + q), .85 * r * math.sin(a0 + q)) for q in np.linspace(0, .9, 14)], '#eafcff', .022, .7 * spin)
        f.bloom(.35, 190)
        if i == c('bang5'):
            f.label('OXYGEN TANK', 1.5, .52, 74, WHITE, 1, 'l')
            f.label('CUT OPEN', 1.5, .30, 52, SKY, 1, 'l')
            for n in range(3):
                f.arrow((1.62, -.05 - .32 * n), (1.10 - .10 * n, -.05 - .32 * n), GOLD, 8, f.k(i, 1.7 + .2 * n, .3))
            f.label('LAYERS', 1.70, -.42, 66, GOLD, f.k(i, 1.7, .3), 'l')
        else:
            for s in (1, -1):
                f.arrow((1.42, .30 * s), (.56, .76 * s), GOLD, 11, f.k(i, .6, .3))
            f.label('FANS', 1.50, 0, 120, GOLD, f.k(i, .6, .3), 'l', dy=40)
    elif i == c('bang7'):
        f.view(0, 0, 1 + .02 * u)
        room_light(f, '#10151f', '#232c3b')
        on = f.k(i, 1.05, .09)
        with f.world() as p:
            plate(p, -900, -360, 900, 330, '#3a465a', 30)
            for n in range(4):
                toggle(p, -570 + 380 * n, -20, 1.5, on if n == 2 else 0)
                p.disc(-570 + 380 * n, 215, 24, '#ffd166' if n == 2 and on > .5 else '#3a3420', edge='#0c1018', ew=5)
            if on > .5:
                p.lamp(190, 215, 130, (1, .82, .4), .8)
            hx = mix(420, 0, ss(u / .8))
            hand(p, 215 + hx, mix(95, -75, on) - hx * .8, 1.25)
        for n, name in enumerate(('H2 TANK 1', 'H2 TANK 2', 'OXYGEN FANS', 'O2 TANK 1')):
            f.label(name, -570 + 380 * n, -245, 44, GOLD if n == 2 else (.75, .82, .95))
        f.bloom(.4, 180)
    elif i == c('bang8'):
        z = mix(420, 900, ss(u / 2.6))
        f.view(mix(.1, .16, ss(u / 2.6)), mix(.2, .60, ss(u / 2.6)), z, 540)
        room_light(f, '#080c16', '#141c2e')
        tank_cut(f, .90, 1., bare=.9, spark=cl((u - 1.5) / .8) * (.5 + .5 * (math.sin(f.t * 60) > 0)))
        f.bloom(.5, 170)
        end = f.q[c('bang9')][0] - f.q[i][0]
        f.hud('FANS ON', f'{int(93 * cl(u / (end - .2)))} SEC')
    elif i == c('bang9'):
        b = f.since(i, .12)
        f.view(*f.track([(i, (-3, -2.2, 33)), ((i, .3), (-1, -3.2, 27))], 2.2))
        f.shake(26 * max(0, 1 - b / 2.0) if b > 0 else 0)
        space(f, haze=(.18, .07, .14))
        A.stack(f, 0, 0, -90 + (3.5 * ss(b / 2.2) if b > 0 else 0), 'sm' if b < .04 else 'sm_hole', 'cm', 'lm')
        x, y = BAY[0], BAY[1]
        if b > 0:
            k = max(0, 1 - b / 2.4)
            with f.world() as p:
                lost_panel(p, x + 3.0 * b, y - 2 - 8.5 * b, 70 * b)
                p.lamp(x, y - 1.6, 26 * (.3 + .7 * eo(b / .3)), (1, .74, .36), .95 * k)
                p.lamp(x, y - 1, 12, (1, .97, .86), k)
            f.fire(x, y - 3, 90, -15 * eo(b / .5), 11, 3.4, k, rate=2.2)
            for n in range(5):
                f.burst(x + 2.6 * (n - 2), y, f.q[i][0] + .12 + .03 * n, 90, 44, ('#ffd98a', '#ffffff', '#ff9a4a', '#cfd9e6', '#ffe9b0')[n], .24, 3.4, n + 1, 0, False)
            gas(f, x, y - 1, 1, 60, 1.7, 20, '#d9eefc', .34 * cl(b / .5))
        f.bloom(.7, 150)
        f.veil('#fff4dc', max(0, 1 - b / .28) if b > 0 else 0)
        big(f, 'bang9', 'BANG', RED, 260, delay=.16, y=290)
    elif i == c('bang10'):
        f.view(0, 0, 1)
        space(f, haze=(.18, .07, .14))
        A.stack(f, -120, 215, -88 + 2 * math.sin(f.t), 'sm_hole', 'cm', 'lm', 13.0, tone=(.8, .8, .86))
        x, y = A.spot(-120, 215, -90, 4.4 * 13, -8 * 13)
        gas(f, x, y, 1, 40, 14, 150, '#c4e8ff', .32, drift=20)
        with f.world() as p:
            p.box(-820, -340, 820, -50, '#070b14', .80, r=40, edge='#2f7fb0', ew=4)
            with p.at(0, -195):
                wave(p, f.t, .25 + .75 * (u < 1.9), 1500, amp=150)
        f.bloom(.5, 165)
        f.hud('HOUSTON', '9:08 PM', 'APRIL 13, 1970', RED)
        if not f.clean:
            f.s.text('WHAT THEY REALLY SAID', 170, 120, 44, SKY, f.k(i, .1, .3), align='l')
    elif i in (c('bang11'), c('bang12'), c('bang13')):
        f.view(0, 0, 1)
        room_light(f, '#10151f', '#232c3b')
        jit = lambda n: .02 * math.sin(f.t * 21 + n * 2) + .012 * math.sin(f.t * 47 + n)
        t2 = .92 if i == c('bang11') else .92 * (1 - ss(f.since(c('bang12'), .5) / .5)) if i == c('bang12') else 0
        t1 = .84 - .02 * f.since(c('bang11')) if i < c('bang13') else .66 - .40 * ss((u - .3) / 2.2)
        with f.world() as p:
            plate(p, -930, -365, 930, 420, '#3a465a', 30)
        if i == c('bang11'):
            for n, (name, v) in enumerate((('O2 TANK 1', t1), ('O2 TANK 2', .92 - .5 * abs(math.sin(f.t * 5)) * ss(u / 2)), ('FUEL CELL 1', .5 - .32 * ss((u - .6) / 1.5)), ('FUEL CELL 3', .5 - .40 * ss((u - .9) / 1.5)))):
                dial(f, -675 + 450 * n, 20, 195, v + jit(n), name, (0, .22))
            with f.world() as p:
                for n in range(6):
                    on = math.sin(f.t * 8 + n * 1.1) > 0
                    p.box(-560 + 200 * n, 290, -420 + 200 * n, 360, '#ff4a34' if on else '#4a1a14', edge='#10141c', ew=5, r=8)
                    if on:
                        p.lamp(-490 + 200 * n, 325, 130, (1, .3, .2), .5)
            f.bloom(.5, 165)
        else:
            two = i == c('bang12')
            dial(f, -400, -45, 180 if two else 270, t1 + jit(1) * .5, 'O2 TANK 1', (0, .22), colour=GOLD if two else RED)
            dial(f, 360, -45, 270 if two else 180, t2, 'O2 TANK 2', (0, .22), colour=RED)
            f.bloom(.4, 175)
            big(f, 'bang12', 'ZERO', RED, 160, delay=.95, y=225)
            big(f, 'bang13', 'FALLING', RED, 150, delay=.8, y=225)
    elif i == c('bang14'):
        f.view(0, 0, 1)
        space(f, haze=(.05, .10, .24))
        ball(f, 'earth', 560, 260, 46, .3)
        gas(f, 260, -330, -1, 70, 60, 800, '#cfeaff', .34, drift=-420, seed=8)
        bits(f, 160, 0, 80, 800, 5, 1, 1., 4)
        porthole(f, [(-560, 420), (370, 380), (150, -335)])
        with f.world() as p:                                    # looking past Lovell, out of the lander's window
            for x, y, s in ((-830, 330, 1), (-830, 110, 1), (640, -120, 1), (640, 100, 1)):
                plate(p, x - 90, y - 90, x + 90, y + 90, '#2b3444', 12)
                for q in range(9):
                    p.box(x - 55 + 42 * (q % 3), y - 50 + 42 * (q // 3), x - 30 + 42 * (q % 3), y - 30 + 42 * (q // 3), ('#ffd166', '#7fe3ff', '#ff8a6a')[(q * 5) % 3], .5 + .4 * math.sin(f.t * 3 + q))
            A.man(p, -440 + 14 * math.sin(f.t), -900 + mix(-60, 0, eo(u / .8)), 1000, -6, '#e9e6da', (60, 70), (20, 30), head=0)
        f.bloom(.45, 170)
        f.hud('14 MINUTES LATER', '9:22 PM', 'OUT THE WINDOW')
    else:
        f.view(-7 + .5 * u, -7.5, 46 + 2 * u, 560)
        space(f, haze=(.05, .12, .26))
        ball(f, 'moon', 1650, 220, 170)
        A.stack(f, 0, 0, -90 + 1.5 * math.sin(f.t * .7), 'sm_hole', 'cm', None)
        gas(f, BAY[0], BAY[1] - 1, 1, 100, 1.5, 15, '#8fdcff', .42, seed=6)
        gas(f, BAY[0], BAY[1] - .5, 1, 40, .7, 11, '#ffffff', .4, seed=9)
        bits(f, BAY[0], BAY[1] - 4, 60, 20)
        f.bloom(.6, 160)
        f.label('OXYGEN', 5.2, -10.4, 190, SKY, f.k(i, .35, .25))


# --- into the lifeboat ------------------------------------------------------------------
def bolt(p, x, y, s, tone, a=1.):
    p.poly([(x + .25 * s, y + 1.05 * s), (x - .62 * s, y - .12 * s), (x - .05 * s, y - .12 * s), (x - .30 * s, y - 1.05 * s), (x + .62 * s, y + .22 * s), (x + .05 * s, y + .22 * s)], tone, a, edge='#10131a', ew=.07 * s)


def battery(p, x, y, w, h, v, tone):
    """v: how full. Lying on its side."""
    p.box(x + w / 2, y - h * .18, x + w / 2 + h * .16, y + h * .18, '#c9d2df', edge='#10131a', ew=h * .02)
    p.box(x - w / 2, y - h / 2, x + w / 2, y + h / 2, '#10151f', r=h * .12, edge='#c9d2df', ew=h * .05)
    q = h * .07
    if v > .01:
        p.box(x - w / 2 + q, y - h / 2 + q, x - w / 2 + q + (w - 2 * q) * cl(v), y + h / 2 - q, p.shade(0, y + h / 2, 0, y - h / 2, [(0, tint(tone, 1.3)), (1, tint(tone, .6))]), r=h * .07)


def dome(p, x, y, r, k=1., tones=('#ff7a3c', '#f4f1ea')):
    """One round parachute seen from the side, y is its rim."""
    n = 9
    for q in range(n):
        a, b = math.pi * (1 - q / n), math.pi * (1 - (q + 1) / n)
        pts = [(x + r * k * math.cos(v), y + r * .74 * math.sin(v)) for v in np.linspace(a, b, 5)]
        p.poly(pts + [(x + r * k * math.cos(b), y), (x + r * k * math.cos(a), y)], tones[q % 2], edge='#5a2a18', ew=r * .012)


def s_move(f, i0):
    c = N
    i = f.i
    u = f.since(i)
    if i == i0:
        f.view(-7.4 + .2 * u, -3.4, 84, 540)
        space(f, haze=(.18, .07, .14))
        A.stack(f, 0, 0, -90, 'sm_out', 'cm_in', None, tone=(.62, .62, .70), cm_tone=(mix(1, .35, ss((u - 2.2) / 1.2)),) * 3)
        with f.world() as p:
            for n, x in enumerate(A.CELLS):                     # one by one the fuel cells go out
                k = 1 - ss((u - .7 - .6 * n) / .35)
                k *= .75 + .25 * (math.sin(f.t * 31 + n) > -.3)
                p.c.save()
                p.c.rotate(math.radians(-90))
                A.cell(p, x, -5.95, 1.2, 3.35, k)
                p.lamp(x, -4.2, 2.0, (1, .8, .4), .6 * k)
                p.c.restore()
        f.bloom(.5, 165)
        big(f, 'move1', 'FUEL CELLS: DEAD', RED, 140, delay=2.3)
    elif i == c('move2'):
        f.view(0, 3.9, 62, 560)
        space(f)
        f.art(A.art('cm_in'), 0, 0, tone=(.62, .62, .68))
        with f.world() as p:
            for n in range(3):
                k = f.k(i, .7 + .22 * n, .25)
                p.lamp(-2.6 + 2.6 * n, .95, 1.9, (.45, 1, .62), .6 * k)
                battery(p, -2.6 + 2.6 * n, .95, 1.9, .95, .94, '#49d67c')
        f.bloom(.5, 170)
        big(f, 'move2', 'THE LAST BATTERIES', GREEN, 125, delay=.7) if u < 2.4 else f.big(i, 'FOR LANDING ONLY', 215, 125, GOLD, None, 2.4)
    elif i == c('move3'):
        f.view(0, 0, 1)
        f.sky([(-560, '#5a2a4a'), (-100, '#2a2150'), (560, '#070a1c')])
        v = 1 - ss((u - .2) / 1.5)
        y = 60 - 26 * u - 60 * max(0, u - 1.7) ** 2
        with f.world() as p:
            for n in range(3):
                x = -520 + 190 * (n - 1)
                k = mix(.16, 1, v) if v > .05 else .13
                for q in (-.7, 0, .7):
                    p.line([(x + q * 120 * k, y + 150), (-520, y - 40)], '#d9d3c2', 4, .8)
                dome(p, x, y + 150, 140, k)
        f.art(A.art('cm'), -520, y - 280, 5 * math.sin(f.t * 2) + 14 * ss((u - 1.6) / 1), 23)
        with f.world() as p:
            battery(p, 330, 40, 620, 270, v, '#49d67c' if v > .4 else '#ff5a3c')
        f.bloom(.35, 190)
        big(f, 'move3', 'NO BATTERIES, NO LANDING', RED, 120, delay=1.4)
    elif i == c('move4'):
        f.view(0, 0, 1)
        v = 1 - ss((u - .5) / 1.9) * .88

        def show(p):
            battery(p, 0, 0, 760, 270, v, '#ff5a3c' if v < .5 else '#ffd166')
        houston(f, show, 1)
        f.hud('POWER LEFT', '15 MIN', 'IN THE MOTHER SHIP', RED)
    elif i == c('move5'):
        f.view(mix(3.4, 6.5, cl(u / 3)), 0, 32 + u)
        space(f, haze=(.05, .10, .24))
        A.stack(f, 0, 0, -90, 'sm_hole', 'cm_in', 'lm_empty', cm_tone=(.62, .55, .55))
        gas(f, BAY[0], BAY[1] - .6, 1, 26, 1.3, 12, '#c4e8ff', .22)
        f.bloom(.5, 170)
        for n in range(3):
            v = (f.t * .8 + n / 3) % 1
            with f.world() as p:
                x = mix(5.5, 14.5, v)
                p.poly([(x, 1.0), (x + 1.3, 0), (x, -1.0), (x + .5, 0)], GOLD, math.sin(math.pi * v) * f.k(i, .4, .3))
        ringed(f, 17.6, 1.6, 4.6, 5.4, GOLD, f.k(i, 1.1, .3), 9)
        big(f, 'move5', 'ONLY ONE WAY', GOLD, 150, delay=.6)
    elif i == c('move6'):
        f.view(11.2 + .3 * u, 0, 100, 560)
        space(f)
        A.stack(f, 0, 0, -90, None, 'cm_empty', 'lm_empty', cm_tone=(.7, .6, .6))
        with f.world() as p:
            p.box(6.7, -1.0, 14.6, 1.0, p.shade(0, 1, 0, -1, [(0, '#2a2620'), (.5, '#c9ae7c'), (1, '#2a2620')]))
            for x in np.arange(6.9, 14.6, .7):
                p.line([(x, -1), (x, 1)], '#5a4a30', .05, .7)
            for n in range(3):
                x = mix(1.8, 19.5, cl((u + 1.9 - .95 * n) / 4.6))
                y = .10 * math.sin(f.t * 2 + n) + (1.1 * ss((x - 14) / 4))
                A.man(p, x, y, 4.6, -90 + 5 * math.sin(f.t * 2 + n), ('#e6d6b4', '#e9e6da', '#cfd9e6')[n], (165, 10), (150, -20), (10, -20 + 20 * math.sin(f.t * 4 + n)), (-8, -26), head=(2, 0, 1)[n])
        f.bloom(.35, 185)
        k = f.k(i, 1.2, .3)
        f.arrow((10.6, 2.6), (10.6, 1.05), GOLD, 9, k)
        f.arrow((10.6, -2.6), (10.6, -1.05), GOLD, 9, k)
        f.label('32 INCHES', 10.6, 3.0, 84, GOLD, k)
    elif i in (c('move7'), c('move8')):
        on = f.k(c('move7'), .5, .12) * (.7 + .3 * (math.sin(f.t * 40) > -.4 or f.since(c('move7')) > 1.1))
        off = f.k(c('move8'), .9, .15)
        f.view(*f.track([(c('move7'), (17.5, 0, 50)), (c('move8'), (8.6, 0, 47))], .9), 550)
        space(f)
        A.stack(f, 0, 0, -90, 'sm_hole', 'cm_empty' if off < .5 else 'cm_dark', 'lm_dark' if on < .4 else 'lm_in', tone=(.5, .5, .58), cm_tone=(1, 1, 1), lm_tone=(1, 1, 1))
        if on > .4:
            with f.world() as p:
                p.lamp(17.6, 1.8, 7, (1, .86, .55), .35)
                A.man(p, 19.8, -.4, 5.3, 84, '#cfd9e6', (60, 60), (-20, 50), (20, -30), (0, -30), head=1)
        f.bloom(.5, 165)
        big(f, 'move7', 'LANDER: ON', GREEN, 150, delay=.55)
        big(f, 'move8', 'MOTHER SHIP: OFF', RED, 140, delay=.95)
    else:
        f.view(0, 0, 1)
        space(f)
        ball(f, 'moon', 1390, 1010, 560, .1)
        A.stack(f, -330, 120 + 10 * math.sin(f.t), -90 + 3 * math.sin(f.t * .7), 'sm_hole', 'cm_dark', 'lm_three', 15.5)
        q = f.k(i, .3, 1.0)
        with f.world() as p:
            pts = [(170 + 300 * v, 120 - 40 * v - 190 * v * v) for v in np.linspace(0, q, 30)]
            if len(pts) > 1:
                p.line(pts, '#ffffff', 6, .8, dash=[16, 14])
            k = f.k(i, 1.2, .2)
            for s in (-1, 1):
                p.line([(470 - 62 * s, -110 - 62), (470 + 62 * s, -110 + 62)], '#10131a', 34, k)
                p.line([(470 - 62 * s, -110 - 62), (470 + 62 * s, -110 + 62)], RED, 22, k)
        f.bloom(.45, 175)
        big(f, 'move9', 'NO MOON LANDING', RED, 140, delay=1.1) if u < 2.7 else f.big(i, 'LIFEBOAT', 215, 190, GOLD, None, 2.7)


# --- the map ----------------------------------------------------------------------------
EA, MO = (-690, -20), (610, 40)                                 # centres of the Earth and the Moon on the map, in pixels. Not to scale.


@functools.lru_cache(None)
def _curve(pts):
    q = np.array(pts, float)
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
    return CubicSpline(s / s[-1], q)


OUT = _curve(((-640, -150), (-300, -165), (60, -60), (380, 110), (560, 150)))
ROUND = ((560, 150), (690, 132), (728, 40), (680, -58), (560, -66))
FREE = _curve(ROUND + ((330, -30), (0, 80), (-330, 160), (-560, 120), (-664, 40)))
MISS = _curve(ROUND + ((330, 20), (0, 180), (-330, 268), (-640, 262), (-1000, 150)))


def trail(p, curve, a, b, colour, w=6, dash=None, al=1.):
    if b > a:
        p.line([tuple(curve(v)) for v in np.linspace(a, b, 90)], colour, w, al, dash=dash)


def chart(f, stars=.6, moon=52, earth=118):
    f.view(0, 0, 1)
    space(f, '#050a16', '#0a1428', stars, (.05, .10, .22))
    with f.world() as p:
        for x in range(-900, 901, 100):
            p.line([(x, -560), (x, 560)], '#2f5f8a', 1.2, .28)
        for y in range(-500, 601, 100):
            p.line([(-960, y), (960, y)], '#2f5f8a', 1.2, .28)
    ball(f, 'earth', W / 2 + EA[0], MID - EA[1], earth, .3)
    ball(f, 'moon', W / 2 + MO[0], MID - MO[1], moon)
    f.label('EARTH', EA[0], EA[1] - earth - 46, 46, SKY)
    f.label('MOON', MO[0] - 122, MO[1] - 14, 46, WHITE)
    f.label('NOT TO SCALE', -800, -330, 26, (.6, .7, .85), .8, 'l')


def tiny(f, curve, v, s=2.1, glow=True, **k):
    """The three ships on the map, nose along the path."""
    x, y = curve(v)
    dx, dy = curve(v, 1)
    if glow:
        with f.world() as p:
            p.lamp(x, y, 60, (1, .9, .6), .55)
    A.stack(f, x, y, math.degrees(math.atan2(dy, dx)) - 90, 'sm_hole', 'cm', 'lm', s, **k)
    return x, y


def s_way(f, i0):
    c = N
    i = f.i
    u = f.since(i)
    if i in (i0, c('way2')):
        chart(f)
        with f.world() as p:
            trail(p, OUT, 0, .80, '#ffffff', 5, None, .55)
        x, y = tiny(f, OUT, .80 + .004 * f.since(i0), 2.6)
        if i == i0:
            f.arrow((x - 110, y + 40), (x - 420, y + 60), GOLD, 15, f.k(i, .5, .3))
            f.arrow((x + 90, y + 60), (x + 210, y + 130), GOLD, 15, f.k(i, .8, .3))
            f.label('?', x - 470, y + 60, 150, GOLD, f.k(i, .5, .3), dy=50)
            f.label('?', x + 250, y + 170, 150, GOLD, f.k(i, .8, .3), dy=50)
        else:
            f.arrow((x + 40, y + 60), (x + 200, y + 130), RED, 18, f.k(i, 1.3, .3) * (.7 + .3 * math.sin(f.t * 9)))
            f.hud('LEAVING EARTH AT', '2,100', 'MILES AN HOUR', RED)
    elif i in (c('way3'), c('way4')):
        b = f.since(c('way4'), .75)
        f.view(*f.track([(c('way3'), (-13.2, -.6, 56)), (c('way4'), (-15.5, -.5, 50))], 1.0), 555)
        f.shake(12 * max(0, 1 - b / 1.6) if b > 0 else 0)
        space(f, haze=(.18, .07, .14))
        lit = f.k(c('way4'), .15, .3) if i == c('way4') else 0
        if lit:
            with f.world() as p:
                p.lamp(-25, 0, 13, (1, .7, .35), .8 * lit)
                p.poly([(-24.2, 3.4), (-36, 5.6 + .6 * math.sin(f.t * 40)), (-36, -5.6), (-24.2, -3.4)], p.shade(-24, 0, -36, 0, [(0, '#fff2c8', .95 * lit), (1, '#ff7a2c', 0)]))
        A.stack(f, 0, 0, -90, 'sm_hole', 'cm', None)
        gas(f, BAY[0], BAY[1] - .6, 1, 30, 1.2, 12, '#c4e8ff', .22)
        if b > 0:
            k = max(0, 1 - b / 2.2)
            with f.world() as p:
                p.lamp(-14, -1, 24 * eo(b / .3), (1, .6, .28), .95 * k)
                p.lamp(-14, -1, 10, (1, .95, .8), k)
            for n in range(4):
                f.burst(-15 + 2 * n, -1, f.q[i][0] + .75, 90, 34, ('#ffd98a', '#ffffff', '#ff9a4a', '#cfd9e6')[n], .22, 3, n + 1, 0, False)
            f.hud('WHAT IF', 'BOOM', 'THIS DID NOT HAPPEN', RED)
        f.bloom(.6, 160)
        if i == c('way3'):
            f.tag('BIG ENGINE', -20.4, 0, GOLD, f.k(i, .9, .3), 56, 'c')
            ringed(f, -8.3, -4.0, 7.2, 3.4, RED, f.k(i, 2.2, .3), 9)
            f.tag('EXPLOSION', -8.3, -4.0, RED, f.k(i, 2.3, .3), 56, 'c')
    elif i in (c('way5'), c('way6')):
        chart(f)
        g = cl(f.since(c('way5'), .7) / 2.4) * .46 if i == c('way5') else mix(.46, 1, ss(u / 3.6))
        with f.world() as p:
            trail(p, OUT, 0, 1, '#ffffff', 5, None, .55)
            trail(p, FREE, 0, g, GOLD, 9)
            if i == c('way6'):
                for n in range(3):
                    v = (f.t * .7 + n / 3) % 1
                    p.disc(*MO, 70 + 130 * (1 - v), None, v * .8, edge=SKY, ew=5)
        tiny(f, FREE, max(.001, g * .98), 2.4)
        big(f, 'way5', 'THE LONG WAY', GOLD, 150, delay=1.4)
        big(f, 'way6', 'A FREE THROW HOME', GOLD, 130, delay=1.6)
    elif i == c('way7'):
        chart(f)
        g = ss((u - .8) / 2.2)
        with f.world() as p:
            trail(p, OUT, 0, 1, '#ffffff', 5, None, .55)
            trail(p, FREE, 0, 1, GOLD, 5, [14, 12], .5 * (1 - g))
            trail(p, MISS, 0, g, RED, 9)
        tiny(f, MISS, max(.001, g * .985), 2.4)
        f.bloom(.3, 190)
        big(f, 'way7', 'MISS', RED, 190, delay=2.4, y=235)
    elif i == c('way8'):
        f.view(0, 0, 1)
        space(f, haze=(.18, .07, .14))
        ball(f, 'earth', 860, 1010, 400, .3)
        x = mix(900, -520, ss(u / 2.6))
        with f.world() as p:
            p.line([(1000, 300), (-1000, 120)], RED, 8, .9, dash=[26, 16])
        A.stack(f, x, 210 + x * .09, 95, 'sm_hole', 'cm', 'lm', 7.0)
        k = f.k(i, .2, .4)
        f.arrow((130, 110), (130, 205), GOLD, 12, k)
        f.arrow((130, 40), (130, -28), GOLD, 12, k)
        f.label('THOUSANDS OF MILES', 170, 80, 76, GOLD, k, 'l', dy=20)
        f.bloom(.35, 185)
    elif i in (c('way9'),):
        f.view(mix(2, 4.5, cl(u / 3)), 0, 28, 565)
        space(f, drift=5)
        lit = f.k(i, .9, .3)
        x = -1.4 * max(0, u - 1) ** 1.4
        with f.world() as p:
            q = .5 * math.sin(f.t * 50)
            p.lamp(x + 33, 0, 11, (1, .72, .38), .8 * lit)
            p.poly([(x + 31.2, 2.4), (x + 42, 4.4 + q), (x + 42, -4.4 - q), (x + 31.2, -2.4)], p.shade(x + 31, 0, x + 42, 0, [(0, '#fff2c8', .95 * lit), (1, '#ff7a2c', 0)]))
        A.stack(f, x, 0, -90, 'sm_hole', 'cm_dark', 'lm_three')
        f.bloom(.55, 165)
        for n in range(3):
            f.arrow((x - 1.5 + 9 * n - 2, 9.6), (x - 6.5 + 9 * n - 2, 9.6), GOLD, 12, f.k(i, 1.4 + .15 * n, .3))
        big(f, 'way9', "THE LANDER'S ENGINE", GOLD, 120, delay=.5, y=150)
    elif i == c('way10'):
        chart(f)
        k = ss((u - .5) / 2.0)
        with f.world() as p:
            trail(p, OUT, 0, 1, '#ffffff', 5, None, .55)
            pts = [tuple(mix(np.array(MISS(v)), np.array(FREE(v)), k)) for v in np.linspace(0, 1, 100)]
            p.line(pts, tuple(mix(a, b, k) for a, b in zip(RED, GREEN)), 9)
            if k > .97:
                p.disc(*EA, 118 + 60 * ((f.t * .8) % 1), None, 1 - (f.t * .8) % 1, edge=GREEN, ew=7)
        x, y = tiny(f, OUT, .80, 2.6)
        with f.world() as p:
            p.lamp(x + 75, y + 38, 70, (1, .7, .3), .9 * (1 - ss((u - 2.4) / .4)))
        f.hud('ENGINE BURN', f'{34 * cl((u - .3) / 2.2):.0f} SEC', colour=GOLD if k < .97 else GREEN)
        big(f, 'way10', 'HOME', GREEN, 190, delay=2.5)
    elif i in (c('way11'), c('way12')):
        w = f.since(c('way11'))
        f.view(0, 0, 1)
        space(f, haze=(.06, .06, .16))
        if i == c('way11'):
            ball(f, 'earth', 250, 210, 34, .3)
            A.stack(f, mix(-480, 700, cl(w / 6)), 250 - 90 * cl(w / 6) ** 2, -90 - 8 * cl(w / 6), 'sm_hole', 'cm', 'lm', 6.5)
            ball(f, 'moon', 960, 1230, 760, .55)
            f.hud('FROM EARTH', f'{int(mix(236000, 248655, ss(w / 3.6))):,}', 'MILES', GOLD)
        else:
            ball(f, 'earth', 210, 560, 92, .3)
            ball(f, 'moon', 1560, 560, 60)
            with f.world() as p:
                p.line([(-640, 0), (670, 0)], '#ffffff', 5, .6, dash=[18, 14])
                p.line([(720, -110), (720, 130)], GOLD, 9)
                p.poly([(720, 130), (720, 60), (850, 95)], GOLD)
            A.stack(f, 664, 0, -90, 'sm_hole', 'cm', 'lm', 1.6)
            f.label('1970: APOLLO 13', 700, -170, 52, GOLD, 1, 'c')
            k = f.k(i, 2.4, .5)
            with f.world() as p:
                x = 720 + 96 * k
                p.line([(x, -40), (x, 200)], SKY, 9, k)
                p.poly([(x, 200), (x, 135), (x + 105, 168)], SKY, k)
            f.label('2026', 872, 215, 60, SKY, k)
        f.bloom(.4, 180)
        big(f, 'way12', 'FARTHEST FROM HOME', GOLD, 130, delay=.5)
    else:
        f.view(mix(2, 6, cl(u / 4)), mix(1, 0, cl(u / 4)), 26, 560)
        space(f, drift=40)
        ball(f, 'moon', 170, 860, 230)
        with f.world() as p:
            q = .6 * math.sin(f.t * 50)
            p.lamp(34, 0, 14, (1, .72, .38), .9)
            p.poly([(31.2, 2.5), (46, 5.6 + q), (46, -5.6 - q), (31.2, -2.5)], p.shade(31, 0, 46, 0, [(0, '#fff2c8', .95), (1, '#ff7a2c', 0)]))
        A.stack(f, 0, 0, -90, 'sm_hole', 'cm', 'lm')
        f.bloom(.55, 165)
        v = cl(u / 3) * 264
        f.hud('ENGINE BURN', f'{int(v // 60)}:{int(v % 60):02d}', 'MINUTES')
        big(f, 'way13', '10 HOURS SOONER', GREEN, 130, delay=1.7)
# --- running on almost nothing -------------------------------------------------------------
def vacuum(p, x, y, s, t):
    """An upright vacuum cleaner of the time."""
    with p.at(x, y, 0, s):
        p.line([(-10, 40), (-150, 440), (-190, 455)], '#10131a', 30)
        p.line([(-10, 40), (-150, 440), (-190, 455)], '#c9d2df', 18)
        sway = 5 * math.sin(t * 9)
        p.poly([(-20, 70), (-120, 380), (-60, 400), (30 + sway, 330), (75 + sway, 200), (60, 80)], p.shade(-120, 0, 80, 0, [(0, '#b8434a'), (.5, '#e0666a'), (1, '#7a2a34')]), edge='#10131a', ew=7)
        for k in (.25, .5, .75):
            p.line([(-20 - 92 * k, 70 + 300 * k), (62 + 6 * k + sway, 80 + 250 * k)], '#7a2a34', 5, .7)
        p.box(-70, 20, 90, 90, '#39465c', edge='#10131a', ew=7, r=24)
        p.poly([(-150, -30), (150, -30), (130, 40), (-90, 40)], '#e0a92c', edge='#10131a', ew=7)
        p.box(-150, -44, 150, -26, '#20242e', r=8)
        for q in (-100, 100):
            p.disc(q, -40, 17, '#20242e', edge='#c9d2df', ew=5)


def cup(p, x, y, s, fill=1., a=1.):
    if s < .01:
        return
    with p.at(x, y, 0, s):
        p.poly([(-60, 90), (60, 90), (44, -90), (-44, -90)], '#dfe9f5', .16 * a, edge='#dfe9f5', ew=6)
        if fill > 0:
            t = mix(-84, 78, fill)
            q = mix(42, 56, fill)
            p.poly([(-q, t), (q, t), (42, -84), (-42, -84)], p.shade(-50, 0, 50, 0, [(0, '#2f8dff'), (.4, '#8fd0ff'), (1, '#1f5fc0')]), .95 * a)


def bubbles(p, x0, y0, x1, y1, n, seed, a=1., grow=1.):
    """Drops of water on a cold wall."""
    for b, c, d, e in np.random.default_rng(seed).random((n, 4)):
        x, y, q = mix(x0, x1, b), mix(y0, y1, c), (4 + 13 * d * d) * grow
        p.disc(x, y, q, '#9fd4ff', .34 * a, edge='#dff1ff', ew=1.6)
        p.disc(x - q * .3, y + q * .35, q * .26, '#ffffff', .85 * a)


def s_cold(f, i0):
    c = N
    i = f.i
    u = f.since(i)
    if i <= c('cold2'):
        w = f.since(i0)
        f.view(0, 0, 1)
        space(f, haze=(.05, .10, .24))
        ball(f, 'earth', 1790, 200, 40, .3)
        f.art(A.art('lm_three'), -430, 40, 0, 27.5)
        g, h = ss((w - .6) / 1.3), f.k(c('cold2'), .15, .8)
        with f.world() as p:
            for x, v, tone in ((330, .5 * g, '#ffc83a'), (640, h, '#ff5a3c')):
                p.box(x - 100, -300, x + 100, 320, '#ffffff', .05, r=16, edge='#6f7f98', ew=3)
                if v > .01:
                    p.box(x - 100, -300, x + 100, -300 + 620 * v, p.shade(x - 100, 0, x + 100, 0, [(0, tint(tone, .7)), (.35, tint(tone, 1.2)), (1, tint(tone, .55))]), r=16)
        f.bloom(.35, 185)
        f.label('BUILT FOR', 330, -345, 44, WHITE, g)
        f.label(f'{int(45 * g)} H', 330, -300 + 310 * g, 90, GOLD, g, dy=-22)
        f.label('NEEDED', 640, -345, 44, WHITE, h)
        f.label(f'{int(90 * h)} H', 640, -300 + 620 * h, 90, RED, h, dy=-22)
    elif i == c('cold3'):
        a, b, d = part(f, i, .36), part(f, i, .55), part(f, i, .84)
        f.view(-.4, 4.7, 86, 560)
        space(f)
        k = 1 - .22 * a - .42 * b
        f.art(A.art('lm_three'), 0, 0, tone=(k, k * (1 + .06 * a), min(1, k * (1 + .22 * a + .2 * b))))
        with f.world() as p:
            p.lamp(-1.2, 7.6, 5, (1, .88, .6), .35 * (1 - b))
            p.lamp(4.4, 2.4, 2.2, (.5, .9, 1), .5 * (1 - d))
        f.bloom(.4, 175)
        for n, (name, v) in enumerate((('HEATERS', a), ('LIGHTS', b), ('COMPUTER', d))):
            y = 6.4 - 1.35 * n
            f.tag(name, -10.2, y, WHITE, 1, 62)
            if v > 0:
                f.tag('OFF', -6.6, y, RED, v, 62)
        f.hud('POWER USE', f'{int(mix(55, 12, (a + b + d) / 3))} AMPS', colour=RED if d < .5 else GREEN)
    elif i == c('cold4'):
        f.view(0, 0, 1)
        room_light(f, '#1b2333', '#2a3550')
        with f.world() as p:
            p.box(-960, -560, 960, -300, '#3a2f38')
            p.lamp(-480, 40, 480, (.5, .8, 1), .20)
            p.lamp(480, 40, 480, (1, .8, .5), .20)
        f.art(A.art('lm'), -460, -50, 0, 23)
        with f.world() as p:
            q = 26 * math.sin(f.t * 3.4)
            vacuum(p, 520 + q, -240, 1.12, f.t)
            k = f.k(i, 1.4, .25)
            for y in (-10, 60):
                p.box(-70 * k, y, 70 * k, y + 34, GOLD, k, r=8, edge='#10131a', ew=6)
        f.bloom(.3, 190)
        big(f, 'cold4', '12 AMPS', GOLD, 160, delay=1.6)
    elif i == c('cold5'):
        f.view(0, 0, 1)
        room_light(f, '#0a1020', '#15203a')
        v = .62 - .07 * u
        with f.world() as p:
            A.tank(p, -640, 0, 170, '#24344e', 560)
            with p.clip([(-795, -260), (-485, -260), (-485, mix(-260, 260, v)), (-795, mix(-260, 260, v))]):
                A.tank(p, -640, 0, 158, '#2f8dff', 530)
            snake = [(-470, -190), (-330, -190), (-330, 130), (-190, 130), (-190, -190), (-50, -190), (-50, 130), (90, 130), (90, -190), (230, -190), (230, 60), (420, 60)]
            for n in range(3):
                plate(p, -290 + 250 * n - 95, -90, -290 + 250 * n + 95, 40, '#6a3a34', 14, '#c98a6a', 4)
                p.lamp(-290 + 250 * n, -25, 170, (1, .45, .2), .40 + .15 * math.sin(f.t * 5 + n))
            p.line(snake, '#0c1018', 46)
            p.line(snake, '#5f7fa6', 34)
            p.line(snake, '#6fc4ff', 16, 1, dash=[34, 22])
            for q in range(26):                                 # the water running through
                z = (f.t * .12 + q / 26) % 1 * (len(snake) - 1)
                m = min(int(z), len(snake) - 2)
                p.disc(mix(snake[m][0], snake[m + 1][0], z - m), mix(snake[m][1], snake[m + 1][1], z - m), 8, '#eaf6ff')
        f.puffs(430, 60, 40, 90, 60, 44, '#dff1ff', .30, .5, 420, seed=4)
        f.bloom(.4, 175)
        f.label('WATER', -640, -330, 60, SKY)
        f.label('HOT MACHINES', -40, -330, 60, (1, .62, .45), f.k(i, 1.0, .3))
        f.label('STEAM, INTO SPACE', 640, -120, 52, WHITE, f.k(i, 2.0, .3))
        big(f, 'cold5', 'COOLING WATER', SKY, 130, delay=.6)
    elif i == c('cold6'):
        f.view(0, 0, 1)
        room_light(f, '#0a1020', '#15203a')
        with f.world() as p:
            p.box(-960, -560, 960, -215, '#2b3a55')
            p.line([(-960, -215), (960, -215)], '#6f86ad', 5)
            for n in range(5):
                k = f.k(i, .1 + .1 * n, .2)
                gone = f.k(i, 1.4 + .12 * (4 - n), .25) if n else 0
                cup(p, -600 + 300 * n, -40, 1.75 * k, 1 - gone, 1 - .65 * gone)
        f.bloom(.35, 185)
        f.label('A NORMAL DAY', 0, 190, 54, (.75, .85, 1), f.k(i, .4, .3) * (1 - f.k(i, 1.4, .3)))
        f.label('THEIR DAY', -600, 180, 60, GOLD, f.k(i, 2.2, .3))
        f.hud('PER MAN', '6 OUNCES', 'ONE FIFTH OF NORMAL', SKY, f.k(i, 1.4, .3))
    elif i == c('cold7'):
        f.view(0, 0, 1)
        k = ss((u - .6) / 3.0)
        space(f, haze=(.05, .10, .24))
        f.art(A.art('cm_dark'), 150, -265, 0, 53, tone=(mix(1, .75, k), 1, 1))
        with f.world() as p:
            v = mix(.80, .30, k)
            tone = tuple(mix(a, b, k) for a, b in zip((1, .42, .25), (.35, .70, 1)))
            p.box(-690, -250, -590, 400, '#0b0e15', r=50, edge='#dfe9f5', ew=8)
            p.disc(-640, -260, 86, '#0b0e15', edge='#dfe9f5', ew=8)
            p.disc(-640, -260, 66, tone)
            p.box(-668, -260, -612, mix(-200, 380, v), tone, r=26)
            for n in range(9):
                p.line([(-590, -140 + 60 * n), (-560 + 22 * (n % 2 == 0), -140 + 60 * n)], '#dfe9f5', 6)
            bubbles(p, -120, -240, 420, 40, 60, 3, k)
        for n in range(6):
            f.puffs(150, -150, 4, 60, 260, 40, '#cfe4ff', .10 * k, .2, seed=n + 3)
        f.bloom(.4, 180)
        f.hud('IN THE CABIN', f'{int(mix(75, 40, k))}\u00b0F', 'LIKE A REFRIGERATOR' if k > .8 else 'AND FALLING', SKY if k > .5 else GOLD)
    elif i == c('cold8'):
        f.view(0, 0, 1)
        room_light(f, '#0b1424', '#1d3048')
        with f.world() as p:
            for n in range(4):
                plate(p, -940 + 480 * n, -540, -490 + 480 * n, 540, '#22344e', 20, '#3a5478', 4)
            p.poly([(420, 330), (860, 290), (760, -40)], '#0a1428', edge='#a9bcd4', ew=16)
            for a, b in ((0, 1), (1, 2), (2, 0)):
                w = [(420, 330), (860, 290), (760, -40)]
                for v in np.linspace(.05, .95, 9):              # frost in the corners
                    p.disc(mix(w[a][0], w[b][0], v), mix(w[a][1], w[b][1], v), 30, '#e6f3ff', .22)
            bubbles(p, -920, -340, 920, 520, 210, 7, 1)
            x, y = -120, -210 + 16 * math.sin(f.t * 1.2)
            A.man(p, x + 210, y, 660, 62 + 3 * math.sin(f.t * .9), '#cfd9e6', (48, 100), (30, 112), (88, -96), (70, -90), head=1)
        f.puffs(-420, 100, 10, 90, 40, 26, '#dfeeff', .30, .35, -60, seed=4)
        for n in range(3):
            f.burst(-700 + 600 * n, 300, f.q[i][0] + .6 * n, 3, 30, '#bfe4ff', 9, 3, n, 160, False)
        f.veil('#050a18', .22)
        f.bloom(.4, 180)
        big(f, 'cold8', 'NO SLEEP', WHITE, 150, delay=1.6)
    else:
        f.view(0, 0, 1 + .05 * u)
        room_light(f, '#0a0d14', '#18202e')
        on = f.since(i, 1.0) > 0 and math.sin(f.since(i, 1.0) * 11) > -.35
        with f.world() as p:
            plate(p, -900, -350, 900, 420, '#2c3648', 30)
            for r_ in range(3):
                for q in range(6):
                    hot = (r_, q) == (1, 3)
                    x, y = -700 + 280 * q, 255 - 215 * r_
                    tone = '#ff3a28' if hot and on else '#3a2420' if hot else ('#33402e', '#3f3a26', '#2a3444')[(q + r_) % 3]
                    p.box(x - 115, y - 78, x + 115, y + 78, tone, edge='#10141c', ew=8, r=12)
                    if hot and on:
                        p.lamp(x, y, 420, (1, .28, .18), .75)
                        p.box(x - 115, y - 78, x + 115, y + 78, '#ff4a34', edge='#ffd0c4', ew=6, r=12)
        f.label('CO2', 140, 40, 110, WHITE if on else (.6, .4, .38), 1, dy=38)
        f.bloom(.6, 160)


# --- a square can and a round hole ------------------------------------------------------------
def square_can(p, x, y, s, turn=0.):
    with p.at(x, y, turn, s):
        p.poly([(-100, 100), (100, 100), (150, 140), (-50, 140)], '#c9d2df', edge='#10131a', ew=6)
        p.poly([(100, 100), (150, 140), (150, -60), (100, -100)], '#6f7f98', edge='#10131a', ew=6)
        p.box(-100, -100, 100, 100, '#a7b3c6', edge='#10131a', ew=6)
        p.box(-78, -78, 78, 78, '#5a6880', edge='#10131a', ew=4)
        for a in range(6):
            for b in range(6):
                p.disc(-62 + 25 * a, -62 + 25 * b, 7, '#1b2230')


def round_can(p, x, y, s, turn=0.):
    with p.at(x, y, turn, s):
        p.box(-95, -110, 95, 90, p.shade(-95, 0, 95, 0, [(0, '#4a5668'), (.3, '#e3eaf4'), (.6, '#aab6c8'), (1, '#39445a')]), edge='#10131a', ew=6)
        p.disc(0, -110, 95, '#6f7f98', edge='#10131a', ew=6, squash=.28)
        p.disc(0, 90, 95, '#d3dcea', edge='#10131a', ew=6, squash=.28)
        for q in range(16):
            a = q * math.pi / 8
            for w in (.42, .76):
                p.disc(95 * w * math.cos(a), 90 + 95 * .28 * w * math.sin(a), 5, '#1b2230')


def hose(p, pts, w=30, tone='#d9dee8'):
    p.line(pts, '#10131a', w + 10)
    p.line(pts, tone, w)
    q = np.array(pts, float)
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
    for v in np.arange(0, s[-1], w * .55):
        k = min(int(np.searchsorted(s, v, 'right')) - 1, len(q) - 2)
        d = (q[k + 1] - q[k]) / max(1e-6, s[k + 1] - s[k])
        m = q[k] + d * (v - s[k])
        p.line([tuple(m + w * .46 * np.array([-d[1], d[0]])), tuple(m - w * .46 * np.array([-d[1], d[0]]))], '#7d8798', w * .16, .9)


def bend(a, b, c_, d, n=26):
    t = np.linspace(0, 1, n)[:, None]
    a, b, c_, d = (np.array(v, float) for v in (a, b, c_, d))
    return [tuple(v) for v in (1 - t) ** 3 * a + 3 * t * (1 - t) ** 2 * b + 3 * t * t * (1 - t) * c_ + t ** 3 * d]


def tape(p, a, b, w=26):
    p.line([a, b], '#10131a', w * 1.25, 1, False)
    p.line([a, b], '#aeb5bf', w, 1, False)
    p.line([a, b], '#d6dbe2', w * .3, .8, False)


def mailbox(p, x, y, s, k=1.):
    """The fix: a square can in a bag, a stiff card, a suit hose and a lot of tape."""
    with p.at(x, y, 0, s):
        hose(p, bend((60, 60), (120, 330), (420, 330), (470, 60)), 44)
        square_can(p, 0, 0, 1.5)
        p.poly([(-178, 190), (-40, 236), (232, 226), (246, -60), (170, -176), (-170, -176)], '#dff1ff', .34, edge='#f4fbff', ew=5)
        for q in ((-120, 160, -60, 60), (40, 190, 90, 40), (180, 150, 200, -40)):
            p.line([q[:2], q[2:]], '#ffffff', 6, .55)
        p.poly([(-70, 218), (190, 214), (196, 176), (-76, 180)], '#c9a26a', edge='#10131a', ew=4)
        tape(p, (-182, 96), (252, 110))
        tape(p, (-178, -96), (226, -92))
        tape(p, (10, 40), (110, 96), 30)


def s_air(f, i0):
    c = N
    i = f.i
    u = f.since(i)
    if i == i0:
        f.view(-3.5, .8, 34 + .5 * u, 560)
        space(f, haze=(.05, .14, .20))
        f.art(A.art('lm_three'), 6.2, .4, tone=(.62, .64, .74))
        with f.world() as p:
            for x, y, r_, h in ((12.18, -1.1, .80, 0), (3.0, 6.6, .8, 0)):
                p.lamp(x, y, 4.2, (.35, .9, 1), .65 + .2 * math.sin(f.t * 4))
                A.tank(p, x, y, r_, '#39c6ff', h)
        f.bloom(.5, 170)
        ringed(f, 12.18, -1.1, 1.6, 1.6, SKY, f.k(i, .6, .3), 8)
        ringed(f, 3.0, 6.6, 1.6, 1.6, SKY, f.k(i, .8, .3), 8)
        f.view(0, 0, 1)
        meter(f, -700, -230, 170, 520, .86 * f.k(i, .3, .8), 'OXYGEN', SKY)
        big(f, 'air1', 'PLENTY', GREEN, 170, delay=1.9)
    elif i == c('air2'):
        f.view(0, 0, 1)
        room_light(f, '#1a2434', '#32455c')
        with f.world() as p:
            for n in range(5):
                plate(p, -940 + 400 * n, -540, -560 + 400 * n, 540, '#2c3b50', 20, '#46597a', 4)
            A.man(p, -470, -1130 + 8 * math.sin(f.t * 2), 1500, 4, '#e9e6da', (30, 30), (-18, 20), head=0)
        breath = .5 + .5 * math.sin(f.t * 2.4)
        f.puffs(-330, 236, 60, 60, 120, 60, '#9aa3ae', .34 + .14 * breath, .42, 1100, seed=5, grow=2.6)
        with f.world() as p:
            for n, (a, b, d, e) in enumerate(R[:44]):
                v = (a + f.t * (.10 + .12 * d)) % 1
                x, y = -320 + 1200 * v, 240 + (b - .5) * (40 + 460 * v) + 14 * math.sin(f.t * 2 + n)
                for dx, tone, q in ((-19, '#d94a3a', 13), (19, '#d94a3a', 13), (0, '#3a404a', 15)):
                    p.disc(x + dx, y, q, tone, .95 * min(1, v * 8) * (1 - v ** 4), edge='#10131a', ew=2)
        f.label('CARBON DIOXIDE', 420, -290, 92, RED, f.k(i, 1.1, .3))
    elif i == c('air3'):
        f.view(0, 0, 1)
        room_light(f, '#0e1626', '#1c2a42')
        with f.world() as p:
            for n, x in enumerate((-560, 560)):
                p.lamp(x, 0, 380, (1, .5, .3) if n == 0 else (.4, .9, 1), .28)
            for n, (a, b, d, e) in enumerate(R[:70]):
                v = (a + f.t * (.14 + .1 * d)) % 1
                x, y = -930 + 1860 * v, -20 + (b - .5) * mix(300, 170, 1 - abs(2 * v - 1))
                if x < -100 or x > 100:
                    dirty = x < 0 and n % 2 == 0
                    p.disc(x, y, 14 if dirty else 9, '#d94a3a' if dirty else '#9fe4ff', .9, edge='#10131a', ew=2)
            round_can(p, 0, -20, 2.3)
        f.arrow((-430, -290), (-250, -290), (1, .6, .5), 12, 1)
        f.arrow((250, -290), (430, -290), SKY, 12, 1)
        f.label('DIRTY', -560, -290, 60, (1, .6, .5), 1, dy=22)
        f.label('CLEAN', 560, -290, 60, SKY, 1, dy=22)
        f.bloom(.35, 185)
        big(f, 'air3', 'PACKED FOR TWO', GOLD, 140, delay=1.7, y=190)
    elif i == c('air4'):
        f.view(0, 0, 1)
        k = part(f, i, .40, 1.5)
        room_light(f, '#0e1626', tuple(mix(a, b, k) for a, b in zip((.11, .16, .26), (.36, .10, .10))))
        v = mix(5, 14.9, k)
        dial(f, 0, -20, 285, v / 20 + .006 * math.sin(f.t * 30), 'CARBON DIOXIDE', (.4, 1), marks=[(q / 20, str(q)) for q in (0, 4, 8, 12, 16, 20)], colour=GOLD if v < 8 else RED)
        f.arrow((-520, 262), (-150, 238), GOLD, 12, f.k(i, .5, .3))
        f.label('LIMIT', -610, 250, 86, GOLD, f.k(i, .5, .3), dy=30)
        with f.world() as p:
            for n in range(3):
                A.man(p, (560, 720, 860)[n], -330, 420, 4 * math.sin(f.t + n), ('#e9e6da', '#cfd9e6', '#e6d6b4')[n], (60, 90), (20, 60), face=-1, head=n)
        f.bloom(.4, 180)
        f.label('ALMOST 15', 640, 330, 110, RED, part(f, i, .84, .2))
    elif i == c('air5'):
        f.view(0, 0, 1)
        space(f)
        f.art(A.art('cm_dark'), -430, -330, 0, 60)
        with f.world() as p:
            for n in range(6):
                k = f.k(i, .5 + .14 * n, .25)
                if k > 0:
                    square_can(p, 270 + 260 * (n % 3), 90 - 280 * (n // 3), 1.0 * k)
        f.bloom(.35, 185)
        big(f, 'air5', 'SQUARE', GOLD, 170, delay=2.4)
    elif i == c('air6'):
        f.view(0, 0, 1)
        room_light(f, '#1a2434', '#32455c')
        v = abs(math.sin(max(0, u - .2) * 3.6))
        x = mix(-480, -150, v ** .6)
        f.shake(5 * (v > .97))
        with f.world() as p:
            plate(p, 60, -345, 900, 440, '#53637c', 30)
            p.disc(470, 30, 225, '#aab6c8', edge='#10131a', ew=8)
            p.disc(470, 30, 186, '#070a12', edge='#10131a', ew=6)
            for q in range(12):
                a = q * math.pi / 6
                p.disc(470 + 206 * math.cos(a), 30 + 206 * math.sin(a), 9, '#39445a')
            square_can(p, x - 60, 20, 1.95, 4 * (v > .9))
            if v > .9:
                for q in range(5):
                    a = 2.2 + q * .45
                    p.line([(110 + 46 * math.cos(a), 30 + 46 * math.sin(a)), (110 + 96 * math.cos(a), 30 + 96 * math.sin(a))], '#ffffff', 9)
        big(f, 'air6', "IT DOESN'T FIT", RED, 140, delay=.7, y=170)
    elif i == c('air7'):
        f.view(0, 0, 1)
        room_light(f, '#1a1c22', '#2b3240')
        with f.world() as p:
            p.box(-960, 60, 960, 560, '#323c4e')
            for x in (-700, 0, 700):
                p.box(x - 130, 440, x + 130, 470, '#fff6d8', r=8)
                p.lamp(x, 440, 520, (1, .93, .74), .30)
            for n in range(7):
                k = f.k(i, .08 * n, .3)
                A.man(p, -690 + 230 * n, -330 - 60 * (1 - k), 640 + 26 * math.sin(n * 2.4), 0, ('#e9e6da', '#a9b9cc', '#d9d3c2', '#8fa6c0')[n % 4], (42 + 14 * math.sin(f.t * 2.2 + n * 1.3), 52), (30, 50), face=1 if n < 4 else -1, head=n % 3)
            p.poly([(-860, -120), (860, -120), (930, -330), (-930, -330)], '#8a6238', edge='#10131a', ew=6)
            p.poly([(-930, -330), (930, -330), (930, -372), (-930, -372)], '#5c3f22', edge='#10131a', ew=6)
            square_can(p, -30, -175, .85)
            hose(p, bend((-420, -200), (-330, -120), (-260, -300), (-170, -205)), 24)
            p.disc(330, -205, 46, '#aeb5bf', edge='#10131a', ew=6, squash=.6)
            p.disc(330, -205, 20, '#6b4a2a', edge='#10131a', ew=5, squash=.6)
            p.poly([(480, -230), (640, -240), (660, -160), (510, -150)], '#dff1ff', .7, edge='#ffffff', ew=4)
        f.bloom(.3, 195)
        big(f, 'air7', "ONLY WHAT'S ON BOARD", GOLD, 120, delay=1.8, y=170)
    elif i == c('air8'):
        f.view(0, 0, 1)
        room_light(f, '#141b2a', '#243149')
        for n, (name, d) in enumerate((('BAGS', .02), ('CARDBOARD', .20), ('A SOCK', .36), ('HOSES', .50), ('TAPE', .80))):
            k = part(f, i, d, .22)
            x, y = -720 + 360 * n, 30
            if k <= 0:
                continue
            with f.world() as p:
                p.box(x - 160 * k, y - 270 * k, x + 160 * k, y + 250 * k, '#0b1120', .75, r=26, edge='#6f86ad', ew=4)
                q = 3 * math.sin(f.t * 2 + n)
                with p.at(x, y + 20, q, k):
                    if n == 0:
                        p.poly([(-95, 130), (95, 130), (112, -120), (-112, -120)], '#dff1ff', .5, edge='#ffffff', ew=6)
                        for a in (-50, 0, 48):
                            p.line([(a, 100), (a * 1.3 - 14, -90)], '#ffffff', 7, .6)
                    elif n == 1:
                        p.poly([(-115, 120), (105, 135), (118, -110), (-105, -125)], '#c9a26a', edge='#10131a', ew=6)
                        for a in range(5):
                            p.line([(-80, 80 - 40 * a), (60 + 20 * (a % 2), 88 - 40 * a)], '#7a5a30', 7, .8)
                    elif n == 2:
                        p.poly([(-55, 140), (25, 140), (32, -10), (105, -70), (92, -128), (20, -132), (-50, -60)], '#f2f2ee', edge='#10131a', ew=7)
                        for a in (118, 96):
                            p.line([(-54, a), (26, a)], '#d9534a', 10)
                    elif n == 3:
                        hose(p, bend((-90, 120), (150, 160), (-170, -120), (95, -120), 40), 38)
                    else:
                        p.disc(0, 0, 122, '#aeb5bf', edge='#10131a', ew=7)
                        p.disc(0, 0, 100, '#c6ccd4')
                        p.disc(0, 0, 56, '#8a6238', edge='#10131a', ew=6)
                        p.disc(0, 0, 44, '#0b1120')
                        p.poly([(118, -10), (190, -120), (160, -140), (84, -88)], '#aeb5bf', edge='#10131a', ew=6)
            f.label(name, x, y - 215, 54, GOLD, k)
    elif i == c('air9'):
        f.view(1.6 - .1 * u, 4.6, 88, 560)
        space(f)
        f.art(A.art('lm_empty'), 0, 0, tone=(.62, .70, .86))
        with f.world() as p:
            p.lamp(1.6, 5.0, 5, (1, .85, .55), .55)
            A.man(p, .0, .95, 5.7, 0, '#cfd9e6', (72 + 6 * math.sin(f.t * 3), 22), (50, 40), face=1, head=1)
            A.man(p, 3.6, .95, 5.7, 0, '#e9e6da', (70 + 6 * math.sin(f.t * 3 + 1), 26), (48, 40), face=-1, head=0)
            square_can(p, 1.75, 4.35, .0052, 4 * math.sin(f.t * 2))
            tape(p, (1.15, 4.62), (2.55, 4.70), .13)
            for n in range(4):
                v = (f.t * .7 + n / 4) % 1
                p.line([(-9.0 + 6 * v + 1.9 * math.cos(a), 7.6 - 2.0 * v + 1.9 * math.sin(a) * (1 + v)) for a in np.linspace(-1.2, .6, 14)], SKY, .10, 1 - v)
        f.bloom(.4, 175)
        f.tag('STEP BY STEP', -8.9, 3.6, SKY, f.k(i, .5, .3), 58)
    else:
        f.view(0, 0, 1)
        room_light(f, '#1a2434', '#32455c')
        k = part(f, i, .48, 1.1)
        with f.world() as p:
            plate(p, -930, -350, 930, 430, '#3a485e', 30)
            mailbox(p, -540, -60, 1.0)
        dial(f, 420, -20, 260, mix(14.9, .5, k) / 20, 'CARBON DIOXIDE', (.4, 1), marks=[(q / 20, str(q)) for q in (0, 4, 8, 12, 16, 20)], colour=RED if k < .5 else GREEN)
        with f.world() as p:
            p.lamp(420, -20, 480, (.4, 1, .6), .28 * k)
        f.bloom(.35, 185)
        big(f, 'air10', 'IT WORKS', GREEN, 160, delay=1.0)


# --- fourteen seconds --------------------------------------------------------------------------
def crosshair(p, x, y, r, tone='#8dffb0', w=5):
    p.disc(x, y, r, None, edge=tone, ew=w)
    p.disc(x, y, r * .5, None, .7, edge=tone, ew=w * .7)
    for a in range(4):
        an = a * math.pi / 2
        p.line([(x + r * .12 * math.cos(an), y + r * .12 * math.sin(an)), (x + r * 1.18 * math.cos(an), y + r * 1.18 * math.sin(an))], tone, w)
    for k in range(-5, 6):
        p.line([(x + r * k / 5, y - r * .05), (x + r * k / 5, y + r * .05)], tone, w * .7)


def approach(f, off, colour):
    """Earth close by, the wanted line in gold and the real one."""
    f.view(0, 0, 1)
    space(f, haze=(.05, .10, .24))
    ball(f, 'earth', 200, 760, 330, .3)
    want = bend((980, 330), (300, 330), (-300, 200), (-500, 40), 60)
    astray = bend((980, 330), (300, 330), (-300, 390), (-1000, 380), 60)
    real = [(mix(a[0], b[0], off), mix(a[1], b[1], off)) for a, b in zip(want, astray)]
    with f.world() as p:
        p.line(want, GOLD, 6, .75, dash=[20, 15])
        p.line(real, colour, 9)
    return real


def s_aim(f, i0):
    c = N
    i = f.i
    u = f.since(i)
    if i in (i0, c('aim9')):
        off = ss((u - .5) / 2.4) if i == i0 else 1 - ss((u - .2) / 1.0)
        real = approach(f, off, RED if off > .04 else GREEN)
        n = int(mix(12, 34, cl(u / 4)))
        x, y = real[n]
        dx, dy = real[n + 1][0] - x, real[n + 1][1] - y
        with f.world() as p:
            p.lamp(x, y, 150, (1, .9, .6), .35)
        A.stack(f, x, y, math.degrees(math.atan2(dy, dx)) - 90, 'sm_hole', 'cm_dark', 'lm', 5.4)
        f.bloom(.35, 185)
        if i == i0:
            for n in range(3):
                f.arrow((x - 90 + 80 * n, y - 210), (x - 90 + 80 * n, y - 110), RED, 12, f.k(i, 1.4 + .12 * n, .3))
            f.label('?', x - 10, y - 340, 160, RED, f.k(i, 1.6, .3))
        f.label('ON THE LINE', 330, -190, 150, GREEN, f.k(c('aim9'), .6, .3))
    elif i == c('aim2'):
        f.view(0, 0, 1)
        space(f, haze=(.05, .10, .24), low='#0a1a3a')
        cy, r_ = -1950, 1880
        with f.world() as p:
            for k in range(7):
                p.disc(0, cy, r_ + 150 - 20 * k, '#4aa6ff', .07 + .012 * k)
        ball(f, 'earth', W / 2, MID - cy, r_, .3, .5, (-.4, .8, .45), .001)
        f.s.dot(W / 2, MID - cy, r_, (.01, .04, .16), .52)
        pts = [(x, 175 - 190 * math.exp(-((x - 60) / 330) ** 2) + max(0, 60 - x) * .10 + max(0, x - 60) * .12) for x in np.linspace(960, -960, 90)]
        g = .93 * cl((u - .3) / 3.9)
        n = max(2, int(g * 88))
        with f.world() as p:
            p.line(pts[:n + 1], RED, 9)
        x, y = pts[n]
        hot = math.exp(-((x - 60) / 260) ** 2)
        with f.world() as p:
            p.lamp(x, y - 20, 220, (1, .6, .25), .9 * hot)
            p.lamp(x, y, 90, (1, .95, .8), hot)
        dx, dy = pts[min(n + 1, 89)][0] - pts[n - 1][0], pts[min(n + 1, 89)][1] - pts[n - 1][1]
        f.art(A.art('cm'), x, y, math.degrees(math.atan2(dy, dx)) + 90, 11)
        f.bloom(.5, 170)
        big(f, 'aim2', 'TOO SHALLOW', RED, 140, delay=.8) if u < 2.5 else f.big(i, 'LOST IN SPACE', 215, 140, RED, None, 2.5)
    elif i == c('aim3'):
        f.view(0, 0, 1)
        room_light(f, '#10151f', '#232c3b')
        k = 1 - f.k(i, 1.4, .12)
        with f.world() as p:
            plate(p, -560, -350, 560, 440, '#46546c', 34)
            p.box(-500, 60, 500, 390, '#070a10', edge='#10141c', ew=8, r=14)
            for r_ in range(5):
                for q in range(7):
                    x, y = -420 + 140 * q, -10 - 72 * r_
                    if r_ < 4:
                        p.box(x - 58, y - 30, x + 58, y + 30, '#222b3a', edge='#10141c', ew=5, r=8)
                        p.box(x - 22, y - 6, x + 22, y + 6, '#9fb2c8' if k > .5 else '#4a5668', r=4)
            if k > .5:
                p.lamp(0, 225, 520, (.4, 1, .6), .28)
        if not f.clean:
            for n, row in enumerate(('R1  00237', 'R2  14905', 'R3  88016')):
                f.s.text(row, W / 2 - 330, MID - 300 + 100 * n, 84, (.45, 1, .62) if k > .5 else (.10, .16, .13), 1, align='l', outline=0, shadow=False)
        f.bloom(.4, 170)
        f.label('COMPUTER', -770, 90, 62, WHITE)
        f.label('OFF', -770, -70, 130, RED, f.k(i, 1.4, .15))
        f.label('TO SAVE', 770, 70, 56, WHITE, f.k(i, 1.8, .3))
        f.label('POWER', 770, -36, 84, GOLD, f.k(i, 1.8, .3))
    elif i in (c('aim4'), c('aim5')):
        f.view(0, 0, 1)
        space(f, haze=(.05, .10, .24))
        g = ss((u - .5) / 1.9) if i == c('aim5') else 0
        if g > 0:
            ball(f, 'earth', mix(1700, 960, g), 420, 235, .3, .2, (-.95, .1, .30))
        bits(f, 0, 0, 170, 900, 6, 1, 1.4, 5.5)
        porthole(f, [(-560, 460), (560, 460), (0, -350)], .55)
        if i == c('aim4'):
            for n in range(4):
                x, y = ((-300, 330), (210, 250), (-90, 120), (70, 370))[n]
                k = f.k(i, .5 + .55 * n, .2)
                with f.world() as p:
                    p.disc(x, y, 46, None, k, edge=GOLD, ew=5)
                f.label('?', x + 62, y + 46, 76, GOLD, k)
        f.bloom(.45, 170)
        f.label('STARS?', -720, 40, 110, WHITE, f.k(c('aim4'), .5, .3) * (i == c('aim4')))
        f.label('OR JUNK?', 730, 40, 110, GOLD, part(f, c('aim4'), .55, .3) * (i == c('aim4')))
    elif i == c('aim6'):
        f.view(0, 0, 1)
        space(f, haze=(.05, .10, .24))
        k = ss((u - 1.2) / 1.8)
        ball(f, 'earth', 960 + 120 * (1 - k), 545 - 60 * (1 - k), 350, .3, .2, (-.98, .05, .16))
        with f.world() as p:
            p.line([(0, 510), (0, -345)], '#8dffb0', 7, .9)
            crosshair(p, 0, 15, 250)
        f.bloom(.35, 185)
        f.label('DAY', -560, 0, 100, GOLD, f.k(i, 2.6, .3), dy=30)
        f.label('NIGHT', 580, 0, 100, SKY, f.k(i, 2.9, .3), dy=30)
        f.shake(2)
    elif i == c('aim7'):
        f.view(1.3, 4.7, 86, 560)
        space(f)
        f.art(A.art('lm_empty'), 0, 0, tone=(.60, .68, .84))
        with f.world() as p:
            p.lamp(5.4, 5.6, 3.4, (.6, .85, 1), .7)
            j = 5 * math.sin(f.t * 7)
            A.man(p, 3.7, .95, 5.7, 3, '#e9e6da', (62 + j, 34), (40 - j, 44), head=0)
            A.man(p, 2.0, .95, 5.7, 3, '#e6d6b4', (58 - j, 34), (36 + j, 44), head=2)
            A.man(p, -.3, .95, 5.7, 0, '#cfd9e6', (52, 98), (-12, 20), head=1)
            clockface(p, .62, 5.12, .17, 1, 30, (f.t * 6) % 60)
        f.bloom(.35, 180)
        for x in (2.0, 3.7):
            f.label('STEER', x, 7.35, 44, GOLD, f.k(i, .5, .3))
        k = f.k(i, 1.7, .3)
        ringed(f, .62, 5.12, .50, .50, GOLD, k, 7)
        f.arrow((-3.8, 6.0), (-.05, 5.25), GOLD, 10, k)
        f.label('WRISTWATCH', -5.9, 6.0, 70, GOLD, k, dy=24)
    elif i == c('aim8'):
        f.view(0, 0, 1)
        end = .66 * (f.q[i][1] - f.q[i][0])
        n = 14 * cl((u - .05) / (end - .05))
        room_light(f, '#1a1410', '#3a2a1c')
        with f.world() as p:
            glow = 1 if n < 14 else max(0, 1 - (u - end) / .3)
            p.lamp(700, -100, 700, (1, .6, .28), .55 * glow)
            p.line([(-1000, -30), (1000, -30)], '#10131a', 250)
            p.line([(-1000, -30), (1000, -30)], '#23262e', 226)
            for y in (-120, 60):
                p.line([(-1000, y), (1000, y)], '#4a4e58', 5, .8, dash=[22, 16])
            p.disc(0, -10, 338, p.shade(-300, 300, 300, -300, [(0, '#f4f7fb'), (.5, '#8b97aa'), (1, '#39445a')]), edge='#10131a', ew=8)
            for y in (-90, 0, 90):
                p.box(330, y - 26, 372, y + 26, '#aab6c8', edge='#10131a', ew=6, r=8)
            clockface(p, 0, -10, 270, 10, 9, n, '#14171f')
            for k in range(60):
                a = k * math.pi / 30
                p.line([(236 * math.sin(a), -10 + 236 * math.cos(a)), (256 * math.sin(a), -10 + 256 * math.cos(a))], '#e8eef8', 4 if k % 5 else 9)
            pts = [(210 * math.sin(a), -10 + 210 * math.cos(a)) for a in np.linspace(0, n / 60 * 2 * math.pi, 30)]
            p.poly([(0, -10)] + pts, GOLD, .45)
            a = n / 60 * 2 * math.pi
            p.line([(-40 * math.sin(a), -10 - 40 * math.cos(a)), (236 * math.sin(a), -10 + 236 * math.cos(a))], '#ff5a3c', 10)
            for v, l, w in ((10 / 12 + 9 / 720, 130, 18), (9 / 60, 200, 13)):
                b = v * 2 * math.pi
                p.line([(0, -10), (l * math.sin(b), -10 + l * math.cos(b))], '#e8eef8', w)
            p.disc(0, -10, 16, '#e8eef8')
        f.bloom(.3, 195)
        f.shake(3 * glow)
        f.hud('ENGINE', f'{int(n)} SEC', 'ON' if n < 14 else 'STOP', GOLD if n < 14 else GREEN)
    else:
        f.view(-2 - .4 * u, .2, 31, 560)
        space(f)
        ball(f, 'earth', 300, 330, 150, .3)
        f.art(A.art('lm'), 2, 0, 5 * math.sin(f.t * .6))
        f.puffs(7.6, 6.2, 60, 5, 1.6, 1.3, '#eaf6ff', .42, .5, 15, seed=4, grow=3.2)
        f.bloom(.45, 175)
        k = f.k(i, 1.6, .3)
        f.label('STEAM', 16.5, 9.2, 120, SKY, f.k(i, .9, .3))
        for n in range(3):
            f.arrow((-9, 5.4 - 3.4 * n), (-14.5, 5.4 - 3.4 * n), GOLD, 13, k)
        f.label('PUSH', -17.8, 2.0, 100, GOLD, k, dy=34)


# --- what was missing ---------------------------------------------------------------------------
def s_loose(f, i0):
    c = N
    i = f.i
    u = f.since(i)
    if i == i0:
        f.view(4.6, 0, 28, 560)
        space(f, haze=(.05, .10, .24))
        ball(f, 'earth', 1330, 1330, 800, .2, .3)
        d = 9 * ss((u - 2.2) / 2.2)
        A.stack(f, -d, d * .15, -90 + 2 * d * .4, 'sm_hole', None, None)
        A.stack(f, d * .12, 0, -90, None, 'cm', 'lm')
        if 0 < u - 2.2 < 1.4:
            f.burst(-.5, 0, f.q[i][0] + 2.2, 40, 16, '#ffe2a8', .16, 1.3, 3, 0, False)
        f.bloom(.4, 180)
        f.hud('APRIL 17, 1970', '7:15 AM', 'HOUSTON', GOLD)
    elif i == c('loose2'):
        f.view(0, 0, 36 + 2 * u, 560)
        space(f, haze=(.05, .10, .24))
        ball(f, 'earth', 250, 1000, 420, .2, .3)
        k = eo(u / 2.2)
        t_ = -90 - 26 * k
        x, y = mix(26, 9.4, k), mix(3, -.6, k)
        f.art(A.art('sm_hole'), x, y, t_)
        gx, gy = A.spot(x, y, t_, 4.4, -8)
        bits(f, gx, gy, 50, 16)
        f.bloom(.45, 175)
    elif i == c('loose3'):
        f.view(0, 0, 1)
        space(f, haze=(.05, .10, .24))
        f.art(A.art('sm_hole'), -90 - 12 * u, 330, 22 - 3 * u, 25)
        bits(f, 0, 100, 60, 500, 6, 1, 1, 5)
        porthole(f, [(-600, 470), (600, 470), (20, -345)], .6)
        with f.world() as p:
            for n, (x, h_) in enumerate(((-640, 780), (650, 760), (860, 700))):
                A.man(p, x, -870 + 30 * n * (n < 2) + 8 * math.sin(f.t * 1.3 + n), h_, 0, ('#e9e6da', '#e6d6b4', '#cfd9e6')[n], (50, 80), (20, 30), face=1 if n == 0 else -1, head=(0, 2, 1)[n])
        f.bloom(.4, 180)
    elif i == c('loose4'):
        f.view(2.6, -9.2, 45 + .5 * u, 555)
        space(f, haze=(.05, .10, .24))
        f.art(A.art('sm_hole'), 0, 0)
        with f.world() as p:
            A.man(p, 11.2, -14.7, 5.8, 0, '#e9e6da', (25, 30), (-20, 20), head=1)
            p.line([(9.4, -14.75), (13.0, -14.75)], '#dfe9f5', .12)
        f.bloom(.4, 180)
        k = f.k(i, .4, .4)
        f.arrow((7.6, -8.4), (7.6, -2.0), GOLD, 11, k)
        f.arrow((7.6, -8.4), (7.6, -14.8), GOLD, 11, k)
        f.label('13 FEET', 13.6, -4.6, 130, GOLD, k)
        f.label('A PERSON', 13.4, -12.2, 52, WHITE, f.k(i, .7, .3), 'l')
    elif i == c('loose5'):
        f.view(mix(-6, -3.6, cl(u / 3)), -1.4, 66, 560)
        space(f, haze=(.18, .07, .14))
        A.stack(f, 0, 0, -90, 'sm_hole', 'cm_in', None, tone=(.72, .72, .80), cm_tone=(1, 1, 1))
        k = .5 + .5 * math.sin(f.t * 5)
        with f.world() as p:
            p.lamp(-7.4, -4.6, 5.2, (1, .45, .2), .65)
            pts = [(-1.62 * math.cos(a) - .35 + .35 * abs(math.sin(a)) ** 3, 6.1 * math.sin(a)) for a in np.linspace(-1.5, 1.5, 24)]
            p.line(pts, GOLD, .9, .20 + .14 * k)
            p.line(pts, GOLD, .28, .95)
        for n in range(3):
            f.arrow((-6.2, -4.6 + .5 * n), (-2.5, -4.6 + 1.9 * n), RED, 10, part(f, i, .35 + .1 * n, .3))
        f.tag('BLAST', -8.4, -4.4, RED, 1, 62, 'c')
        f.tag('HEAT SHIELD', 2.2, -5.4 + 11.2, GOLD, part(f, i, .6, .3), 62)
        f.bloom(.4, 180)
    else:
        f.view(0, 2.3, 58 + u, 560)
        room_light(f, '#1a1012', '#0a0e1f')
        space(f, haze=(.18, .07, .14))
        f.art(A.art('cm'), 0, 0, 3 * math.sin(f.t), tone=(.60, .62, .72))
        with f.world() as p:
            p.lamp(0, -1, 9, (1, .55, .25), .35 + .12 * math.sin(f.t * 4))
            r = np.random.default_rng(12)
            for n in range(5):
                k = part(f, i, .12 + .10 * n, .4)
                x, y = -4.6 + 2.3 * n, -.35
                pts = [(x, y)]
                for q in range(6):
                    x, y = x + r.uniform(-.45, .45), y - .16 - .03 * (2 - abs(n - 2))
                    pts.append((x, y))
                if k > 0:
                    p.line(pts[:max(2, int(7 * k))], '#ffd98a', .09, .9 * (.4 + .6 * abs(math.sin(f.t * 3 + n))), dash=[.22, .16])
        f.bloom(.5, 165)
        big(f, 'loose6', 'CRACKED?', GOLD, 170, delay=.5)


# --- the two-inch drop -----------------------------------------------------------------------------
def shelf(p, x, y, turn=0.):
    """The shelf with the two oxygen tanks, in feet."""
    with p.at(x, y, turn):
        p.box(-2.9, -.18, 2.9, .10, '#aeb6c4', edge='#10131a', ew=.05)
        for q in (-1.25, 1.25):
            A.tank(p, q, 1.18, 1.06, '#c9d2df')
            p.box(q - .16, 2.18, q + .16, 2.48, '#aab4c4', edge='#10131a', ew=.04)
        p.line([(-1.25, 2.4), (-.4, 2.75), (.4, 2.75), (1.25, 2.4)], '#e0a92c', .09)


def hall(f, low='#2a3340', high='#4b5a6e', floor=0.):
    """A clean factory hall."""
    f.sky([(f.cy - 540 / f.z, low), (f.cy + 540 / f.z, high)])
    wide = W / f.z
    with f.world() as p:
        step = wide / 9
        x0 = math.floor((f.cx - wide / 2) / step) * step
        for n in range(12):
            x = x0 + n * step
            p.line([(x, floor), (x, f.cy + 600 / f.z)], '#5f7088', step * .03, .5)
            p.lamp(x + step / 2, f.cy + 520 / f.z, step * 1.3, (1, .97, .86), .35)
        p.box(f.cx - wide, floor - 900 / f.z, f.cx + wide, floor, p.shade(0, floor, 0, floor - 400 / f.z, [(0, '#8894a6'), (1, '#4a5566')]))
        p.line([(f.cx - wide, floor), (f.cx + wide, floor)], '#c3cddc', 3 / f.z)


def breaker(f, gap, spark=0., hot=0., y=-30):
    """The safety switch: a springy arm between two contacts. gap 0 is closed."""
    with f.world() as p:
        for x0, x1 in ((-960, -330), (330, 960)):
            p.line([(x0, y), (x1, y)], '#10131a', 58, 1, False)
            p.line([(x0, y), (x1, y)], '#c8743a', 44, 1, False)
            p.line([(x0, y + 10), (x1, y + 10)], '#ffb27a', 10, .8, False)
        p.box(-430, y - 80, -300, y + 80, '#8b97aa', edge='#10131a', ew=8, r=14)
        p.box(300, y - 80, 430, y + 80, '#8b97aa', edge='#10131a', ew=8, r=14)
        end = (322, y + 34 + 190 * gap)
        arm = bend((-340, y + 30), (-120, y + 40), (120, y + 34 + 60 * gap), end)
        p.line(arm, '#10131a', 56)
        p.line(arm, '#e8c25a', 42)
        p.line([(a, b - 12) for a, b in arm], '#b0552e', 14)
        p.disc(end[0], end[1] - 20, 30, '#f4f7fb', edge='#10131a', ew=7)
        p.disc(350, y + 46, 30, tuple(mix(a, b, hot) for a, b in zip((.95, .97, 1), (1, .55, .2))), edge='#10131a', ew=7)
        if hot > 0:
            p.lamp(340, y + 40, 260, (1, .55, .2), .9 * hot)
            p.poly([(296, y + 20), (320, y + 66), (372, y + 66), (394, y + 22), (350, y + 4)], '#ffb03a', hot, edge='#7a2a10', ew=5)
        if spark > 0:
            p.lamp(340, y + 60, 420, (.75, .9, 1), spark)
            for k in range(9):
                an = k * .7 + int(f.t * 24) * 1.3
                m = 90 + 170 * ((k * 5 + int(f.t * 24)) % 7) / 7
                p.line([(336, y + 60), (336 + m * .5 * math.cos(an) + 16, y + 60 + m * .5 * math.sin(an)), (336 + m * math.cos(an), y + 60 + m * math.sin(an))], '#ffffff', 8, spark)


def s_why(f, i0):
    c = N
    i = f.i
    u = f.since(i)
    if i == i0:
        f.view(-1 + .4 * u, 11.0, 33, 560)
        hall(f)
        with f.world() as p:
            p.box(-7.6, 0, 7.6, 2.4, '#5c6b80', edge='#10131a', ew=.14)
            for x in (-6.4, 6.4):
                p.box(x - .4, 2.4, x + .4, 9.9, '#e0a92c', edge='#10131a', ew=.1)
        f.art(A.art('sm_in'), 0, 24.8, 0, tone=(.95, .95, .98))
        with f.world() as p:
            for n, x in enumerate((-15.5, -11.6, 10.6, 14.4, 18.6)):
                A.man(p, x + .5 * math.sin(f.t * .8 + n), 0, 5.8, 0, ('#f2f4f7', '#dfe6ee')[n % 2], (40 + 20 * math.sin(f.t * 1.7 + n), 50), (-10, 20), (6 + 5 * math.sin(f.t * 2 + n), 0), face=1 if x < 0 else -1, head=n % 3)
        f.bloom(.25, 205)
        f.hud('IN THE FACTORY', '1968', '18 MONTHS EARLIER')
    elif i in (c('why2'),):
        f.view(0, 4.4, 92, 560)
        hall(f)
        b = part(f, i, .80, .06)
        y = 3.4 + .9 * ss(u / 2.4) + .05 * math.sin(f.t * 2)
        drop = -.17 * eo(f.since(i, .80 * (f.q[i][1] - f.q[i][0])) / .16) if b > 0 else 0
        with f.world() as p:
            for x in (-3.6, 3.6):
                p.line([(x * .2, 10.5), (x * .2, 8.1)], '#10131a', .16)
            p.box(-3.1, y + 3.7, 3.1, y + 4.05, '#e0a92c', edge='#10131a', ew=.06)
            p.line([(0, y + 4.0), (0, 11)], '#c9d2df', .12)
            for x in (-2.6, 2.6):
                if x > 0 and b > 0:
                    p.line([(x, y + 3.7), (x + .1, y + 2.5)], '#c9d2df', .10)
                    p.line([(x, y + drop), (x + .25, y + 1.4 + drop)], '#c9d2df', .10)
                else:
                    p.line([(x, y + 3.7), (x, y)], '#c9d2df', .10)
            shelf(p, 0, y + drop, -3.5 * (drop < 0))
            for n, x in enumerate((-6.6, 6.6)):
                A.man(p, x, 0, 5.8, 0, '#f2f4f7', (100 + 6 * math.sin(f.t * 2), 20), (80, 20), face=1 if x < 0 else -1, head=n)
        f.burst(2.65, y + 2.3, f.q[i][0] + .80 * (f.q[i][1] - f.q[i][0]), 40, 9, '#ffe2a8', .05, .8, 4, 20, False)
        f.bloom(.3, 200)
        if b > 0:
            f.label('SNAP', 5.2, 7.2, 130, RED, b)
    elif i == c('why3'):
        d = f.since(i, .25)
        fall = 1 - eo(d / .14) if d > 0 else 1
        f.view(.55, .18, 620, 555)
        f.shake(9 * max(0, 1 - (d - .12) / .6) if d > .12 else 0)
        hall(f, floor=-.15)
        with f.world() as p:
            y = .1667 * fall
            p.box(-3, y, .62, y + .12, p.shade(0, y + .12, 0, y, [(0, '#e9eef6'), (1, '#8b97aa')]), edge='#10131a', ew=.012)
            with p.clip([(-3, y + .12), (.7, y + .12), (.7, 3), (-3, 3)]):
                A.tank(p, -.52, y + 1.14, 1.06, '#c9d2df')
            p.box(.86, -.15, 1.16, .60, '#ffd98a', edge='#10131a', ew=.010)     # a ruler
            for n in range(25):
                q = -.0 + n / 48
                p.line([(.86, q), (.86 + (.17 if n % 4 == 0 else .09), q)], '#10131a', .007)
        for n in range(1, 7):
            sx, sy = f.px(1.10, n / 12)
            f.s.text(str(n), sx, sy + 14, 38, (.08, .08, .12), 1, outline=0, shadow=False)
        if d > .1:
            f.puffs(-.3, -.02, 22, .12, 1.6, .10, '#e6ecf4', .35 * max(0, 1 - d / 1.4), .8, seed=4)
        with f.world() as p:
            p.line([(-.9, .1667), (.86, .1667)], RED, .010, .9, dash=[.04, .03])
        k = f.k(i, .5, .25)
        f.label('2 INCHES', -.36, .62, 170, GOLD, k)
    elif i in (c('why4'), c('why5'), c('why6')):
        f.view(*f.track([(c('why4'), (.62, .08, 292)), (c('why5'), (.70, .08, 280)), (c('why6'), (.55, .06, 300))], 1.0), 535)
        room_light(f, '#080c16', '#141c2e')
        k = part(f, c('why4'), .62, .5)
        lv = .30 if i == c('why4') else .92 - .06 * f.k(c('why5'), .6, 1.4) if i == c('why5') else mix(.86, .42, cl(u / 4))
        tank_cut(f, lv, 0, heat=.75 * f.k(c('why6'), .7, 1.0) if i == c('why6') else 0, loose=k, boil=f.k(c('why6'), 1.2, 1.0) if i == c('why6') else 0)
        f.bloom(.4, 175)
        if i == c('why4'):
            ringed(f, -.38, -.08, .24, .84, GOLD, k, 8)
            f.arrow((-1.72, .55), (-.80, .36), GOLD, 12, k)
            f.label('LOOSE TUBE', -1.95, .62, 84, GOLD, k, dy=26)
            f.label('LOOKS FINE', 1.98, .10, 92, (.75, .85, 1), f.k(i, .15, .3) * (1 - k), dy=30)
        elif i == c('why5'):
            with f.world() as p:
                p.line([(0, 1.36), (0, 1.52), (3.2, 1.52)], '#10131a', .15)
                p.line([(0, 1.36), (0, 1.52), (3.2, 1.52)], '#8b97aa', .11)
            f.hud('SHOULD BE EMPTY', '92% FULL', 'TANK NUMBER TWO', RED)
        else:
            f.arrow((1.42, .02), (.62, .02), RED, 12, f.k(i, .7, .3))
            f.label('HEATER ON', 2.05, .02, 100, (1, .6, .4), f.k(i, .7, .3), dy=34)
    elif i == c('why7'):
        f.view(0, 0, 1)
        room_light(f, '#10151f', '#232c3b')
        k = part(f, i, .72, .18)
        breaker(f, k, 0, 0)
        temp = int(mix(20, 80, cl(u / (.72 * (f.q[i][1] - f.q[i][0])))))
        f.hud('TANK HEATER', f'{temp}\u00b0F', 'POWER CUT' if k > .5 else 'HEATING', GREEN if k > .5 else GOLD)
        f.label('CUT AT 80\u00b0', -560, 330, 110, GREEN, k)
        f.label('SAFETY SWITCH', 0, -260, 80, WHITE)
        f.bloom(.3, 195)
    elif i == c('why8'):
        f.view(0, 0, 1)
        room_light(f, '#10151f', '#232c3b')
        a, b = part(f, i, 0, .8), part(f, i, .66, .5)
        with f.world() as p:
            for x, v, k, tone in ((-430, 28, a, '#49d67c'), (430, 65, b, '#ff5a3c')):
                h_ = 8.6 * v
                p.box(x - 190, -330, x + 190, -330 + max(2, h_ * k), p.shade(x - 190, 0, x + 190, 0, [(0, tint(tone, .55)), (.35, tint(tone, 1.2)), (1, tint(tone, .5))]), r=14)
                if k > .1:
                    bolt(p, x, -330 + h_ * k * .5, .42 * h_ * k, '#ffffff', .85)
                    p.lamp(x, -330 + h_ * k * .5, 340, tone, .22 * k)
        f.bloom(.35, 190)
        f.label('28 VOLTS', -430, -330 + 8.6 * 28 * a, 100, GREEN, a, dy=-30)
        f.label('WHAT IT WAS MADE FOR', -430, -330 + 8.6 * 28 * a, 40, WHITE, a, dy=-134)
        f.label('65 VOLTS', 430, -330 + 8.6 * 65 * b, 120, RED, b, dy=-30)
        f.label('WHAT IT GOT', 430, -330 + 8.6 * 65 * b, 40, WHITE, b, dy=-154)
    elif i == c('why9'):
        f.view(60 * ss(u / 1.5), 0, 1 + .22 * ss(u / 1.6))
        room_light(f, '#160f12', '#33211f')
        h_ = f.since(i, .45)
        f.shake(10 * max(0, 1 - h_ / .7) if h_ > 0 else 0)
        breaker(f, .5 * (1 - ss((u - .2) / .25)), max(0, 1 - h_ / .8) if h_ > 0 else 0, ss((h_ - .2) / .5))
        f.bloom(.6, 160)
        big(f, 'why9', 'WELDED SHUT', RED, 160, delay=.75)
    elif i == c('why10'):
        f.view(.30 + .02 * u, .02, 380 + 14 * u, 545)
        k = ss(u / 3.4)
        room_light(f, '#120a0c', '#2a1412')
        tank_cut(f, mix(.42, .02, k), 0, heat=.6 + .9 * k, boil=1 - .6 * k, loose=1, bare=.8 * ss((k - .4) / .6))
        with f.world() as p:
            p.lamp(.30, 0, 1.3, (1, .36, .12), .55 * k)
        f.bloom(.6, 155)
        f.hud('HEATER ON', f'{8 * k:.0f} HOURS', 'IT NEVER SHUTS OFF', RED)
        f.label('1,000\u00b0F', -1.44, .62, 84, (1, .55, .3), part(f, i, .72, .3))
    elif i == c('why11'):
        f.view(0, 0, 1)
        room_light(f, '#10151f', '#232c3b')
        with f.world() as p:
            plate(p, -930, -350, 180, 430, '#3a465a', 30)
            p.box(450, -250, 560, 420, '#0b0e15', r=54, edge='#dfe9f5', ew=8)
            h_ = mix(-180, 392, ss(u / 1.6))
            p.disc(505, -262, 86, '#0b0e15', edge='#dfe9f5', ew=8)
            p.disc(505, -262, 66, '#ff5a2c')
            p.box(476, -262, 534, h_, '#ff5a2c', r=26)
            p.lamp(505, 100, 420, (1, .35, .15), .5)
        dial(f, -370, 20, 260, .995 + .004 * math.sin(f.t * 40), 'TANK TEMPERATURE', None, marks=[(1, '80')])
        f.bloom(.45, 175)
        f.label('THE GAUGE SAYS', -370, 380, 50, WHITE)
        f.label('80\u00b0', -40, 180, 110, GOLD, f.k(i, .6, .3))
        f.label('THE TRUTH', 760, 210, 60, WHITE)
        f.label('1,000\u00b0', 760, 60, 120, RED, f.k(i, 1.0, .3))
    elif i == c('why12'):
        k = part(f, i, .5, .8)
        f.view(*f.track([(i, (.26, .30, 900)), ((i, .45 * (f.q[i][1] - f.q[i][0])), (.30, .06, 345))], 1.4), 545)
        room_light(f, '#080c16', '#141c2e')
        tank_cut(f, mix(.02, .92, k), 0, loose=1, bare=1)
        f.bloom(.4, 175)
        if u < .4 * (f.q[i][1] - f.q[i][0]):
            f.big(i, 'BURNED WIRES', 190, 140, RED, None, .3)
        else:
            f.label('PURE OXYGEN', -1.68, .50, 88, SKY, part(f, i, .80, .25))
    else:
        f.view(0, 0, 1 + .03 * u)
        room_light(f, '#0c0a10', '#1c1420')
        f.view(1.58, .06, 272, 545)
        tank_cut(f, .92, 0, loose=1, bare=1)
        f.view(0, 0, 1)
        with f.world() as p:
            plate(p, 170, -350, 780, 420, '#3a465a', 30)
            toggle(p, 420, 60, 2.2, 0)
            x = mix(500, 40, ss(u / 2.4))
            hand(p, 432 + x, -90 - x * .7, 1.3)
            p.line([(170, 250), (-60, 250), (-60, 410), (-430, 410), (-430, 370)], '#10131a', 26)
            p.line([(170, 250), (-60, 250), (-60, 410), (-430, 410), (-430, 370)], '#e8443a', 15)
        f.label('FAN', 420, 320, 110, GOLD, 1, dy=30)
        f.veil('#0a0205', .20 + .10 * math.sin(f.t * 5))
        f.bloom(.35, 185)


# --- the silence -----------------------------------------------------------------------------------
def fireball(f, x, y, r, k=1., turn=0., name='cm_burnt'):
    """The small ship inside its own glow. The air streams upward past it. r: pixels per foot."""
    z = f.z
    with f.world() as p:
        p.lamp(x, y + 2 * r / z, 34 * r / z, (1, .42, .16), .55 * k)
        p.lamp(x, y - 1 * r / z, 16 * r / z, (1, .72, .35), .8 * k)
    f.puffs(x, y + 6 * r / z, 60, 44 * r / z, 15 * r / z, 5 * r / z, '#ff9a4a', .30 * k, 1.3, seed=5, grow=2.4)
    f.art(A.art(name), x, y, turn, r / z, tone=(1, .84, .74))
    f.fire(x, y - 2.0 * r / z, 110, 17 * r / z, 17 * r / z, 2.4 * r / z, k, rate=2.4)


def s_fall(f, i0):
    c = N
    i = f.i
    u = f.since(i)
    if i == i0:
        f.view(0, 4.2, 60 + .8 * u, 555)
        space(f, haze=(.05, .10, .24))
        f.art(A.art('cm_dark'), 0, 0, tone=(.70, .92, 1))
        f.view(0, 0, 1)
        with f.world() as p:
            with p.clip([(-330, -175), (-110, 170), (110, 170), (330, -175)]):
                bubbles(p, -330, -175, 330, 170, 90, 11, .9, .8)
        f.bloom(.4, 180)
        f.hud('SWITCHED OFF FOR', '3 DAYS+', 'AND COLD', SKY)
    elif i in (c('fall2'), c('fall3')):
        f.view(0, 0, 1)
        room_light(f, '#10182a', '#22304a')
        k = ss((f.since(c('fall3')) - .15) / .9) if i == c('fall3') else 0
        n_on = int(90 * cl(f.since(c('fall2'), .5) / 2.4))
        with f.world() as p:
            for m in range(3):
                x0 = -870 + 600 * m
                p.box(x0 - 20, -290, x0 + 520, 300, '#f4f0e4', mix(1, .30, k) if m or k < .01 else 1, r=16, edge='#10131a', ew=6)
                p.box(x0 - 20, 235, x0 + 520, 300, '#c0392b', mix(1, .30, k) if m else 1, r=10)
                for q in range(30):
                    x, y = x0 + 84 * (q % 6), 145 - 88 * (q // 6)
                    day = m * 30 + q
                    lit = day < 3
                    a = mix(1, .16, k) if not lit else 1
                    p.box(x, y, x + 74, y + 76, '#ffffff' if day >= n_on and i == c('fall2') else '#ffc83a' if lit or i == c('fall2') else '#d8d2c2', a, r=8, edge='#8a8474', ew=3)
        f.bloom(.2, 215)
        big(f, 'fall2', '3 MONTHS', GOLD, 150, delay=1.6, y=195)
        big(f, 'fall3', '3 DAYS', GREEN, 190, delay=.5, y=205)
    elif i in (c('fall4'), c('fall5')):
        f.view(0, 0, 1 + .02 * f.since(c('fall4')))
        room_light(f, '#0e1622', '#1f2e42')
        w = f.since(c('fall5'))
        with f.world() as p:
            plate(p, -900, -350, 900, 420, '#31425a', 30)
            for n in range(5):
                on = ss((w - .15 - .34 * n) / .08) if i == c('fall5') else 0
                x = -640 + 320 * n
                toggle(p, x, 0, 1.45, on)
                p.disc(x, 230, 26, '#7dffa8' if on > .5 else '#1f3328', edge='#0c1018', ew=5)
                if on > .5:
                    p.lamp(x, 230, 140, (.45, 1, .6), .7)
            bubbles(p, -880, -330, 880, 400, 150, 21, 1, 1.1)
            for a, b, d, e in R[:9]:                            # drops that run together
                p.line([(-860 + 1700 * a, 380 - 300 * b), (-860 + 1700 * a + 8 * (d - .5), 300 - 300 * b - 60 * d)], '#bfe4ff', 7, .35)
            if i == c('fall5'):
                q = min(4., max(0., (w - .1) / .34))
                x = -640 + 320 * q
                hand(p, x + 14, 60 + 46 * abs(math.sin(q * math.pi)) - 70, 1.15)
            else:
                k = part(f, i, .62, .15) * (.5 + .5 * (math.sin(f.t * 43) > 0))
                for q in range(6):
                    an = q * 1.05 + int(f.t * 20)
                    p.line([(320, -160), (320 + 60 * math.cos(an) + 10, -160 + 60 * math.sin(an)), (320 + 130 * math.cos(an + .2), -160 + 130 * math.sin(an + .2))], '#fff6c8', 6, k)
                p.lamp(320, -160, 240, (1, .9, .5), .7 * k)
        f.bloom(.4, 180)
        if i == c('fall4'):
            f.label('?', 320, -100, 220, RED, part(f, i, .62, .2), dy=60)
    elif i == c('fall6'):
        on = [ss((u - .25 - .18 * n) / .06) for n in range(3)]
        k = sum(on) / 3 * (.85 + .15 * (math.sin(f.t * 37) > -.6 or u > 1))
        f.view(0, 4.2, 64 + u, 555)
        space(f)
        f.art(A.art('cm_in' if k > .3 else 'cm_dark'), 0, 0, tone=(mix(.5, 1, k),) * 3)
        with f.world() as p:
            for n in range(3):
                p.lamp(-2.2 + 2.2 * n, 6.0, 4.5, (1, .86, .55), .55 * on[n])
        f.bloom(.55, 165)
        big(f, 'fall6', 'NO SPARK', GREEN, 150, delay=.75)
    elif i == c('fall7'):
        d = 13 * ss((u - .60 * (f.q[i][1] - f.q[i][0])) / 1.6)
        f.view(mix(12.5, 15, cl(u / 4)), 0, 33, 560)
        space(f, haze=(.05, .10, .24))
        ball(f, 'earth', 900, 1500, 900, .2, .3)
        A.stack(f, 0, 0, -90, None, 'cm_in' if u > 1.7 else 'cm_empty', None)
        A.stack(f, d, 0, -90 - d * .5, None, None, 'lm_empty', lm_tone=(mix(1, .7, d / 13),) * 3)
        with f.world() as p:
            for n in range(3):
                q = cl((u + .4 - .35 * n) / 1.6)
                if q < 1:
                    A.man(p, mix(19, 3.4, q), .4 * math.sin(n * 2 + f.t), 4.4, 90, ('#e6d6b4', '#cfd9e6', '#e9e6da')[n], (165, 10), (150, -20), (10, -30 + 20 * math.sin(f.t * 5 + n)), (-8, -26), head=(2, 1, 0)[n])
        if d > .2:
            f.burst(10.8, 0, f.q[i][0] + .62 * (f.q[i][1] - f.q[i][0]), 46, 12, '#dff1ff', .12, 1.6, 5, 0, False)
        f.bloom(.4, 180)
    elif i == c('fall8'):
        f.view(0, 0, 1)
        space(f, haze=(.05, .10, .24))
        ball(f, 'earth', 330, 1280, 800, .2, .3)
        k = u / 4
        f.art(A.art('lm'), 300 + 90 * k, 70 + 50 * k, 24 + 10 * k, 22 * (1 - .22 * k))
        f.bloom(.5, 170)
        f.label('AQUARIUS', -480, 330, 92, GOLD, f.k(i, .3, .4))
        f.label('KEPT THEM ALIVE FOR 3 1/2 DAYS', -480, 250, 40, WHITE, f.k(i, .8, .4))
    elif i == c('fall9'):
        f.view(0, 0, 1)
        space(f, haze=(.05, .10, .24), drift=60)
        ball(f, 'earth', 960, 2060, 1500, .2, .35, (-.5, .7, .4))
        k = cl(u / 3.6)
        x, y = mix(-540, 60, ss(k)), mix(310, 60, ss(k))
        with f.world() as p:
            for n in range(5):
                q = R[20 + n]
                p.line([(x - 260 - 420 * q[0], y + 125 + 205 * q[0] + 130 * (q[1] - .5)), (x - 230, y + 110 + 130 * (q[1] - .5))], '#dfe9f5', 5, .45)
        f.art(A.art('cm'), x, y, 64 + 3 * math.sin(f.t * 3), 25)
        f.bloom(.4, 180)
        f.hud('SPEED', f'{int(mix(17000, 24689, ss(u / 3))):,}', 'MILES AN HOUR', RED)
    elif i == c('fall10'):
        f.view(0, 0, 1)
        f.shake(6)
        f.sky([(-560, '#6a2430'), (0, '#2a1638'), (560, '#070a1c')])
        fireball(f, 0, -90, 50, 1, 4 * math.sin(f.t * 2))
        f.bloom(.8, 150)
        f.hud('OUTSIDE', f'{int(mix(900, 5000, ss(u / 2.2))):,}\u00b0F', 'ABOUT', RED)
    elif i in (c('fall11'), c('fall12'), c('fall13')):
        f.view(*f.track([(c('fall11'), (0, 0, 1)), (c('fall12'), (-120, 120, 1.42)), (c('fall13'), (0, 0, 1.04))], 1.0))
        live = max(0, 1 - max(0, u - .35) / .5) if i == c('fall11') else 0
        late = f.since(c('fall13'), .1)

        def show(p):
            if i == c('fall12'):
                left = max(0, 3 - 3 * cl(f.since(i) / (f.q[c('fall13')][0] - f.q[i][0] - .1)))
                clockface(p, 0, 0, 180, 11, 57, 60 - left * 6 if left > 0 else 0)
                p.poly([(0, 0)] + [(170 * math.sin(v), 170 * math.cos(v)) for v in np.linspace(-left * .628, 0, 20)], GREEN, .5)
            else:
                wave(p, f.t, live, 960, SKY if live > .2 else RED, 130)
        houston(f, show, 1)
        if i == c('fall11'):
            f.hud('RADIO', 'SILENT' if live < .2 else 'ON', colour=RED if live < .2 else GREEN)
        elif i == c('fall12'):
            left = 180 * (1 - cl(f.since(i) / (f.q[c('fall13')][0] - f.q[i][0] - .1)))
            f.hud('SHOULD RETURN IN', f'{int(left // 60)}:{int(left % 60):02d}', 'ABOUT THREE MINUTES', GOLD)
        else:
            f.hud('LATE BY', f'0:{int(max(0, late) * 3.4):02d}', 'NO ANSWER', RED)
            f.veil('#02040a', .25)
    elif i == c('fall14'):
        f.view(0, 0, 1 + .02 * u)
        room_light(f, '#070a10', '#0d131e')
        with f.world() as p:
            p.box(-560, -130, 560, 330, '#05080f', edge='#50617e', ew=10, r=20)
            for y in range(-90, 331, 60):
                p.line([(-540, y), (540, y)], '#2f5f8a', 2, .35)
            wave(p, f.t, .012, 1060, RED, 100)
            p.lamp(0, 100, 700, (1, .25, .2), .16)
            p.box(-960, -560, 960, -250, '#141c29')
            for x, h_ in ((-620, 620), (0, 700), (640, 600)):
                p.box(x - 150, -620, x + 150, -560 + h_ * .62, '#05070c', r=100)
                p.disc(x, -560 + h_ * .62 + 56, 84, '#05070c')
                p.line([(x + 88 * math.cos(a), -560 + h_ * .62 + 56 + 88 * math.sin(a)) for a in np.linspace(.05, math.pi - .05, 20)], '#2b3950', 14)
        f.bloom(.4, 160)
        f.hud('LATE BY', f'0:{int(mix(12, 34, cl(u / (.75 * (f.q[i][1] - f.q[i][0]))))):02d}', 'NO ANSWER', RED)
    elif i == c('fall15'):
        f.view(0, 0, 1)
        f.sky([(-560, '#0b2038'), (-120, '#1a3350'), (560, '#03050c')])
        f.img = cv2.add(f.img, cv2.convertScaleAbs(star_plate(), alpha=.7))
        with f.world() as p:
            p.box(-960, -560, 960, -300, '#071726')
            p.line([(-960, -300), (960, -300)], '#2f5f86', 4)
            x, y = mix(250, -330, cl(u / 4)), mix(400, 120, cl(u / 4))
            tail = [(x + 700 * v, y + 310 * v) for v in np.linspace(0, 1, 20)]
            for w, a in ((60, .10), (30, .22), (12, .6)):
                for q in range(19):
                    p.line(tail[q:q + 2], (1, mix(.85, .3, q / 19), mix(.6, .1, q / 19)), w * (1 - q / 21), a * (1 - q / 19))
            p.lamp(x, y, 150, (1, .8, .45), .95)
            p.disc(x, y, 13, '#fffbe8')
        f.bloom(.6, 160)
        late = mix(46, 66, cl(u / (1.3 * (f.q[i][1] - f.q[i][0]))))
        f.hud('LATE BY', f'{int(late // 60)}:{int(late % 60):02d}', 'NO ANSWER', RED)
    elif i == c('fall16'):
        f.view(0, 0, 1)
        got = part(f, i, .80, .15)
        room_light(f, '#070a10', '#0d131e' if got < .5 else '#123024')
        with f.world() as p:
            p.box(-820, -330, 820, 215, '#05080f', edge='#50617e' if got < .5 else '#7dffa8', ew=8, r=30)
            for y in range(-270, 200, 60):
                p.line([(-800, y), (800, y)], '#2f5f8a', 2, .35)
            with p.at(0, -58):
                wave(p, f.t, max(.012, got), 1500, RED if got < .5 else GREEN, 230)
            p.lamp(0, 0, 900, (.3, 1, .5), .30 * got)
        f.bloom(.5, 160)
        f.hud('LATE BY', '1:27', "FLIGHT DIRECTOR'S LOG", RED if got < .5 else GREEN)
    elif i == c('fall17'):
        f.view(0, 0, 1)
        f.sky([(-560, '#cfe4f2'), (-100, '#8fc0e4'), (560, '#2f6cae')])
        f.puffs(0, -260, 24, 60, 1900, 170, '#ffffff', .32, .03, drift=70, seed=5)
        k = eo((u - .15) / .8)
        y = 40 - 16 * u
        sw = 14 * math.sin(f.t * 1.2)
        with f.world() as p:
            for n in range(3):
                x = sw + 330 * (n - 1) * k
                yy = y + 190 + (30 if n == 1 else 0)
                for q in (-.8, -.3, .3, .8):
                    p.line([(x + q * 225 * mix(.12, 1, k), yy), (sw * .4, y - 90)], '#5a6474', 3, .85)
                dome(p, x, yy, 230, mix(.12, 1, k))
        f.art(A.art('cm_burnt'), sw * .4, y - 270, 3 * math.sin(f.t * 1.4), 17)
        f.bloom(.15, 225)
    elif i == c('fall18'):
        f.view(0, 3.9, 74, 555)
        f.shake(2)
        f.sky([(-8, '#8fc0e4'), (16, '#2f6cae')])
        f.art(A.art('cm_in'), 0, 0)
        with f.world() as p:
            with p.clip([(-5.5, 1.0), (-1.9, 6.7), (1.9, 6.7), (5.5, 1.0), (5.3, .5), (-5.3, .5)]):
                for a, b, d, e in np.random.default_rng(3).random((170, 4)):
                    v = (a + f.t * (.7 + .5 * d)) % 1
                    x, y = -5.4 + 10.8 * b, 6.8 - 6.4 * v
                    p.line([(x, y), (x - .03, y + .34)], '#d6efff', .05 + .04 * e, .9)
        f.bloom(.35, 190)
        big(f, 'fall18', 'RAIN', SKY, 190, delay=2.4)
    else:
        f.view(0, 0, 1)
        f.sky([(-560, '#0f4a70'), (-121, '#2f8fb4'), (-120, '#d5e8f0'), (200, '#8fc0e4'), (560, '#3f7fc0')])
        f.puffs(200, 60, 18, 40, 1900, 150, '#ffffff', .30, .02, drift=60, seed=5)
        bob = 10 * math.sin(f.t * 1.5)
        with f.world() as p:
            with p.at(560, -120, 0, .95):                       # the rescue ship, a plain carrier
                p.poly([(-330, 58), (-300, 4), (290, 4), (340, 66), (-330, 66)], '#5f6b7a', edge='#2b3440', ew=5)
                p.box(-335, 62, 345, 76, '#7d8a9a', edge='#2b3440', ew=4)
                p.box(-30, 76, 70, 130, '#6b7888', edge='#2b3440', ew=4)
                p.box(0, 130, 40, 170, '#6b7888', edge='#2b3440', ew=4)
                p.line([(20, 170), (20, 235)], '#2b3440', 5)
            hx, hy = mix(420, -20, ss(u / 3)), 215 + 8 * math.sin(f.t * 3)
            p.disc(hx, hy, 46, '#e8edf2', edge='#2b3440', ew=5, squash=.62)
            p.poly([(hx + 30, hy + 12), (hx + 140, hy + 22), (hx + 150, hy + 48), (hx + 128, hy + 30), (hx + 30, hy - 12)], '#e8edf2', edge='#2b3440', ew=5)
            p.poly([(hx - 40, hy + 4), (hx - 14, hy + 22), (hx - 6, hy - 2)], '#2b4a66')
            r_ = 120 * abs(math.cos(f.t * 23)) + 20
            p.line([(hx - r_, hy + 40), (hx + r_, hy + 40)], '#2b3440', 6)
            q = [(x, -120 + 9 * math.sin(x * .012 + f.t * 1.6) + 5 * math.sin(x * .031 - f.t * 2)) for x in range(-980, 981, 20)]
        f.art(A.art('cm_burnt'), -330, -190 + bob, 7 * math.sin(f.t * 1.2), 27)
        with f.world() as p:
            q = [(x, -190 + 14 * math.sin(x * .010 + f.t * 1.7) + 7 * math.sin(x * .027 - f.t * 2.2)) for x in range(-980, 981, 20)]
            p.poly(q + [(980, -600), (-980, -600)], p.shade(0, -180, 0, -560, [(0, '#2f8fb4', .94), (1, '#0f4a70', 1)]))
            p.line(q, '#e8f6ff', 5, .8)
            for s in (-1, 1):                                   # the floating collar
                p.disc(-330 + s * 150, -205 + bob, 44, '#e0a92c', edge='#6a4a10', ew=6, squash=.55)
        with f.world() as p:                                    # the raft
            x, y = 40, -262 + 8 * math.sin(f.t * 1.5 + 1)
            for n in range(3):
                up = part(f, i, .66 + .05 * n, .25)
                A.man(p, x - 95 + 95 * n, y - 33, 200, 0, ('#e9e6da', '#cfd9e6', '#e6d6b4')[n], (mix(30, 158, up) + 12 * up * math.sin(f.t * 7 + n), 12), (mix(-20, -150, up), -10), head=n)
            p.box(x - 200, y - 40, x + 200, y + 26, '#ff7a3c', edge='#7a3010', ew=7, r=33)
            p.line([(x - 170, y - 2), (x + 170, y - 2)], '#ffb27a', 8)
        f.bloom(.15, 225)
        big(f, 'fall19', 'ALL 3 ALIVE', GREEN, 170, delay=2.4)


# --- the gauge that broke in time --------------------------------------------------------------------
X0, XH = -820, 13.2                                             # hour 0 and pixels per hour
HX = lambda h: X0 + XH * h
STIRS = [23.3, 46.7, 47.9, 51.1, 55.9]


def hours(f, normal=0, real=0, bang=None, a=1., view=(0, 0, 1)):
    """Hours of the flight as a line. normal: how many once-a-day stirs, real: how many real ones."""
    f.view(*view)
    room_light(f, '#0a1020', '#18243c')
    with f.world() as p:
        for d in range(5):
            p.box(HX(24 * d) + 4, -150, HX(24 * (d + 1)) - 4, 60, ('#1f2f4c', '#263a5c')[d % 2], r=10)
        p.line([(HX(0), -45), (HX(122), -45)], '#8fb4dc', 7)
        for d in range(6):
            p.line([(HX(24 * d), -78), (HX(24 * d), -12)], '#8fb4dc', 6)
    for d in range(5):
        f.label(f'DAY {d + 1}', HX(24 * d + 12), -122, 44, (.72, .82, 1), a, dy=14)

    def fan(p, x, y, s, tone, k):
        p.disc(x, y, 36 * s * k, '#0c1322', edge=tone, ew=6)
        for q in range(4):
            an = f.t * 5 + q * math.pi / 2
            p.line([(x, y), (x + 25 * s * k * math.cos(an), y + 25 * s * k * math.sin(an))], tone, 11 * s * k)
        p.disc(x, y, 7 * s * k, '#ffffff')
    with f.world() as p:
        for n in range(5):
            k = cl(normal - n)
            if k > 0:
                x = HX(24 * (n + 1))
                p.line([(x, -40), (x, 130)], GOLD, 5, .8 * k)
                fan(p, x, 160, 1.15, GOLD, eo(k))
            k = cl(real - n)
            if k > 0:
                x = HX(STIRS[n])
                y = (-215, -215, -275, -215, -275)[n]
                p.line([(x, -50), (x, y + 30)], RED, 5, .8 * k)
                fan(p, x, y, .95, RED, eo(k))
        if bang is not None:
            x, y, k = bang
            p.lamp(x, y, 260, (1, .6, .25), .9 * k)
            for q in range(12):
                an = q * math.pi / 6 + .2
                m = (66, 112)[q % 2] * k * (1 + .06 * math.sin(f.t * 11 + q))
                p.poly([(x + 30 * math.cos(an - .22), y + 30 * math.sin(an - .22)), (x + m * math.cos(an), y + m * math.sin(an)), (x + 30 * math.cos(an + .22), y + 30 * math.sin(an + .22))], '#ff7a2c')
            p.disc(x, y, 44 * k, '#ffe08a', edge='#ff7a2c', ew=7)


def s_luck(f, i0):
    c = N
    i = f.i
    u = f.since(i)
    if i == i0:
        hours(f, 0, 0, (HX(55.9), -45, eo((u - .15) / .3)), view=(mix(0, HX(55.9), ss(u / 2)), mix(20, 60, ss(u / 2)), mix(1, 1.2, ss(u / 2))))
        A.stack(f, HX(55.9) - 30, 330, -90 + 3 * math.sin(f.t), 'sm_hole', 'cm', 'lm', 7.0)
        gas(f, HX(55.9) - 86, 300, 1, 30, 8, 80, '#c4e8ff', .30, drift=10)
        f.bloom(.35, 185)
        f.label('HOUR 56', HX(55.9), 118, 110, GOLD, f.k(i, .25, .3))
    elif i == c('luck2'):
        hours(f, 5 * cl((u - .3) / 1.7) + .001, 0)
        f.bloom(.3, 190)
        f.label('ONE STIR A DAY', 0, 290, 110, GOLD, f.k(i, .1, .3), dy=30)
    elif i == c('luck3'):
        hours(f, 5, 0, (HX(120), 160, eo((u - .60 * (f.q[i][1] - f.q[i][0])) / .3)) if u > .60 * (f.q[i][1] - f.q[i][0]) else None)
        f.bloom(.4, 180)
        for n in range(5):
            f.label(str(n + 1), HX(24 * (n + 1)), 232, 92, RED if n == 4 else WHITE, part(f, i, .30 + .08 * n), dy=10)
        f.label('STIR NUMBER 5', -120, 390, 120, RED, part(f, i, .62, .2), dy=30)
    elif i == c('luck4'):
        f.view(0, 0, 1)
        hours(f, 5, 0, (HX(120), 160, 1))
        k = part(f, i, .25, .3)
        with f.world() as p:
            p.disc(HX(120), 160, 160 + 14 * math.sin(f.t * 6), None, k, edge=GOLD, ew=12)
        f.arrow((HX(120) - 460, 300), (HX(120) - 190, 210), GOLD, 15, k)
        f.label('SHOULD HAVE BEEN HERE', HX(120) - 900, 325, 78, GOLD, k, dy=24)
        f.bloom(.4, 180)
    elif i == c('luck5'):
        f.view(0, 0, 1)
        space(f, '#03040a', '#070a16', 1, None)
        ball(f, 'earth', 330, 190, 58, .3)
        with f.world() as p:
            hill = [(x, -215 + 26 * math.sin(x * .004 + 1) + 12 * math.sin(x * .013)) for x in range(-980, 981, 20)]
            p.poly(hill + [(980, -600), (-980, -600)], p.shade(0, -180, 0, -560, [(0, '#a9adb5'), (1, '#4e525a')]))
            for a, b, d, e in R[:26]:
                x, y = -940 + 1880 * a, -260 - 260 * b
                p.disc(x, y, 16 + 60 * d * b + 10, '#7d818a', .8, squash=.32)
                p.disc(x + 3, y - 4, 12 + 52 * d * b + 8, '#6a6e77', .9, squash=.30)
        f.art(A.art('lm'), 170, -2, 0, 21)
        with f.world() as p:
            for n, x in enumerate((-240, -420)):                # two men on the ground, in suits
                hop = 10 * abs(math.sin(f.t * 2 + n))
                A.man(p, x + 10 * math.sin(f.t + n), -246 + hop, 190, 0, '#f4f6f8', (40, 40), (-24, 20), (14, -8), (-12, 0), face=1 - 2 * n, head=1)
                p.disc(x + 10 * math.sin(f.t + n), -246 + hop + 172, 26, '#f4f6f8', edge='#10131a', ew=5)
                p.disc(x + 10 * math.sin(f.t + n) + 7 * (1 - 2 * n), -246 + hop + 172, 17, '#e0a92c', edge='#10131a', ew=4)
        k = part(f, i, .55, .2)
        x = 640
        A.stack(f, x, 330, -90, 'sm_hole' if k > .5 else 'sm', 'cm', None, 7.5)
        with f.world() as p:
            p.lamp(x - 60, 300, 230 * k, (1, .6, .25), .9 * k)
            p.lamp(x - 60, 300, 80 * k, (1, .95, .8), k)
        f.burst(x - 60, 300, f.q[i][0] + .55 * (f.q[i][1] - f.q[i][0]), 60, 170, '#ffd98a', 3.4, 2.4, 4, 0, False)
        f.bloom(.5, 170)
        f.label('NO LIFEBOAT', 610, 150, 90, RED, part(f, i, .66, .2))
        f.label('THIS DID NOT HAPPEN', -640, 60, 44, SKY, f.k(i, .3, .3))
    elif i == c('luck6'):
        f.view(0, 0, 1 + .02 * u)
        room_light(f, '#10151f', '#232c3b')
        k = part(f, i, .45, .1)
        with f.world() as p:
            plate(p, -900, -350, 380, 440, '#3a465a', 30)
        dial(f, -260, 10, 290, (.62 if k < .5 else .985) + .004 * math.sin(f.t * 33), 'OXYGEN IN TANK 2', None, colour=GOLD if k < .5 else RED)
        if k > 0:
            with f.world() as p:
                rr = np.random.default_rng(5)
                for q in range(7):
                    an, pt = q * .9 + .3, [(-190, 90)]
                    for m in range(4):
                        an += rr.uniform(-.35, .35)
                        pt.append((pt[-1][0] + 62 * math.cos(an), pt[-1][1] + 62 * math.sin(an)))
                    p.line([w for w in pt if math.hypot(w[0] + 260, w[1] - 10) < 282], '#eaf6ff', 5, .85 * k)
        f.shake(8 * max(0, 1 - f.since(i, .45 * (f.q[i][1] - f.q[i][0])) / .4) * (k > 0))
        f.bloom(.35, 185)
        f.hud('DAY 2', 'BROKEN' if k > .5 else 'HOUR 46', 'IT ONLY SHOWS FULL' if k > .5 else '', RED if k > .5 else GOLD)
    elif i == c('luck7'):
        hours(f, 5, 5 * cl((u - .3) / 1.6) + .001)
        f.bloom(.35, 185)
        f.label('EXTRA STIRS', HX(52), 300, 110, RED, f.k(i, .7, .3), dy=26)
        f.arrow((HX(52), 250), (HX(51), 60), RED, 12, f.k(i, 1.0, .3))
        f.label('THE PLAN', HX(108), 240, 48, GOLD, 1)
    elif i == c('luck8'):
        f.view(mix(2, 6, cl(u / 3)), 0, 29, 560)
        space(f, haze=(.18, .07, .14))
        A.stack(f, 0, 0, -90 + 1.5 * math.sin(f.t), 'sm_hole', 'cm_empty', 'lm_three', tone=(.8, .8, .86), cm_tone=(1, 1, 1), lm_tone=(1, 1, 1))
        with f.world() as p:
            p.lamp(BAY[0], BAY[1] - 1.5, 10, (1, .62, .28), .7 + .2 * math.sin(f.t * 9))
        gas(f, BAY[0], BAY[1] - .6, 1, 40, 1.4, 13, '#ffcf9a', .26)
        f.bloom(.5, 165)
        ringed(f, 22, 0, 12.4, 9.4, GREEN, part(f, i, .5, .3), 11)
        f.hud('DAY 3', 'HOUR 56', 'FIFTH STIR', RED)
        f.label('STILL ATTACHED', 21.5, -11.4, 76, GREEN, part(f, i, .6, .3))
    elif i == c('luck9'):
        f.view(0, 0, 1)
        k = ss((u - 1.0) / 1.5)
        room_light(f, '#181206', '#3a2c10')
        with f.world() as p:
            for q in range(18):
                an = q * math.pi / 9 + f.t * .12
                p.poly([(-380, 0), (-380 + 1500 * math.cos(an), 1500 * math.sin(an)), (-380 + 1500 * math.cos(an + .17), 1500 * math.sin(an + .17))], '#ffd166', .07 * k)
            p.lamp(-380, 0, 560, (1, .82, .4), .45 * k)
        dial(f, -380, 0, 235, .985, 'BROKEN GAUGE', None, colour=RED)
        with f.world() as p:
            p.line([(-420, 120), (-370, 60), (-400, 10), (-330, -40)], '#eaf6ff', 5, .85)
            for n in range(3):
                A.man(p, 300 + 190 * n, -300 + 8 * math.sin(f.t * 2 + n), 520 * (.86 + .14 * eo((u - 1.2 - .15 * n) / .3)), 0, ('#e9e6da', '#cfd9e6', '#e6d6b4')[n], (30, 40), (-24, 20), head=n)
        f.arrow((-110, 0), (150, 0), GOLD, 20, k)
        f.bloom(.35, 190)
    else:
        f.view(mix(18, 16, cl(u / 5)), .5, mix(47, 43, cl(u / 5)), 575)
        space(f, haze=(.05, .10, .24))
        ball(f, 'moon', 1640, 260, 150)
        ball(f, 'earth', 200, 220, 44, .3)
        A.stack(f, 0, 0, -90 + 1.2 * math.sin(f.t * .7), None, 'cm_dark', 'lm_three')
        with f.world() as p:
            p.lamp(17.6, 1.8, 7.5, (1, .86, .55), .40)
        f.bloom(.5, 170)
        f.big(i, '"A BETTER TIME"', 185, 130, GOLD, None, .45 * (f.q[i][1] - f.q[i][0]))


# --- the end -------------------------------------------------------------------------------------------
def s_end(f, i0):
    c = N
    i = f.i
    u = f.since(i)
    if i == i0:
        f.view(-8.0, 0, 54, 555)
        hall(f, floor=-60)
        A.stack(f, 0, 0, -90, 'sm_in', None, None)
        k = f.k(i, .7, .35)
        with f.world() as p:
            p.box(-14.55, 2.05, -8.7, 6.2, '#1b2436', max(.01, k), edge='#9aa3b2', ew=.2)
            p.lamp(-11.6, 4.1, 3.0, (.35, .9, 1), .8 * k)
            A.tank(p, -11.6, 4.1, 1.5 * k, '#39c6ff')
        f.bloom(.35, 185)
        ringed(f, -11.6, 4.1, 2.7, 2.7, GREEN, k, 9)
        f.tag('NEW', -15.0, 4.1, GREEN, k, 70, 'r')
        f.tag('OLD', -7.35, -1.2, SKY, f.k(i, 1.6, .3), 54, 'c')
        
    elif i == c('end2'):
        f.view(0, 0, 1)
        room_light(f, '#10151f', '#26324a')
        k = ss((u - 1.0) / 1.6)
        with f.world() as p:
            for n, (y, tone) in enumerate(((190, '#e8443a'), (20, '#ffd166'), (-150, '#5fd08a'))):
                p.line([(-960, y), (960, y)], '#10131a', 74, 1, False)
                p.line([(-960, y), (960, y)], tone, 58, 1, False)
                p.line([(-960, y + 15), (960, y + 15)], '#ffffff', 9, .4, False)
                x = mix(-960, 960, cl(k * 1.15 - .07 * n))
                if x > -950:
                    p.line([(-960, y), (x, y)], '#10131a', 112, 1, False)
                    p.poly([(-960, y + 49), (x, y + 49), (x, y - 49), (-960, y - 49)], p.shade(0, y + 49, 0, y - 49, [(0, '#6f7b8d'), (.3, '#f4f7fb'), (.6, '#9aa6b8'), (1, '#3b4454')]))
                    for q in np.arange(-940, x - 10, 46):
                        p.line([(q, y + 47), (q + 16, y - 47)], '#5c6779', 5, .6)
                    p.disc(x, y, 49, '#dfe6ef', edge='#10131a', ew=6, squash=1)
                    p.disc(x, y, 29, tone, edge='#10131a', ew=4)
        f.bloom(.25, 205)
        big(f, 'end2', 'STEEL', WHITE, 170, delay=1.7, y=205)
    elif i in (c('end3'), c('end4')):
        w = f.since(c('end3'))
        f.view(0, *f.track([(c('end3'), (0, .98)), (c('end4'), (-70, 1.16))], .9))
        room_light(f, '#3a2a1c', '#5a4028')
        with f.world() as p:
            for q in range(-9, 10):
                p.line([(q * 120, -600), (q * 120 + 30, 600)], '#2c1f14', 4, .5)
            with p.at(0, mix(-900, 0, eo(w / .7))):
                p.box(-416, -396, 424, 404, '#10131a', .35, r=8)
                p.box(-420, -390, 420, 410, '#f6f1e2', r=6, edge='#b9b09a', ew=4)
                p.box(-420, 320, 420, 410, '#d8cfb6')
                for n, y in enumerate((110, 60, 10, -40)):         # the small print
                    p.box(-370, y, -370 + (430, 520, 350, 470)[n], y + 16, '#b9b09a', r=8)
                    p.box(280, y, 370, y + 16, '#b9b09a', r=8)
                p.line([(-370, -110), (370, -110)], '#3a3428', 6)
        if not f.clean and w > .6:
            a = ss((w - .6) / .3)
            put = lambda t, x, y, s_, tone, al='l': f.s.text(t, *f.px(x, y), s_ * f.z, tone, a, align=al, outline=0, shadow=False)
            ink = (.16, .14, .11)
            put('BILL (A JOKE)', -380, 338, 62, ink)
            put('FOR TOWING', -370, 190, 96, ink)
            put('TOTAL', -370, -190, 62, ink)
            k = f.k(c('end4'), .1, .25) if i == c('end4') else 0
            if k:
                put('$312,421.24', 370, -212, 104 * (1.4 - .4 * k), (.78, .10, .08), 'r')
        f.bloom(.1, 235)
    elif i == c('end5'):
        f.view(0, 7.6, 46 + .5 * u, 560)
        f.sky([(-4, '#1c1a24'), (20, '#38324a')])
        with f.world() as p:
            p.poly([(-30, 0), (30, 0), (34, -20), (-34, -20)], '#5a4c40')
            p.line([(-30, 0), (30, 0)], '#8a7862', .10)
            p.box(-7.6, 0, 7.6, 1.4, '#2b3040', edge='#10131a', ew=.1)
            for x in (-4.6, 4.6):
                p.poly([(x - .3, 1.4), (x + .3, 1.4), (x * .9 + .2, 3.4), (x * .9 - .2, 3.4)], '#c9d2df', edge='#10131a', ew=.05)
            for x in (-9, 9):
                p.poly([(x, 19), (x * .25 - 5, 1.4), (x * .25 + 5, 1.4)], (1, .95, .8), .08)
        f.art(A.art('cm_burnt'), 0, 4.0)
        with f.world() as p:
            for n, x in enumerate((-15.5, -12.4, -10.0, 10.4, 13.2, 15.4)):
                h_ = (5.8, 5.5, 3.7, 5.7, 3.9, 5.6)[n]
                A.man(p, x, 0, h_, 0, ('#4a6a8a', '#a34a4a', '#e0b23a', '#4a7a5a', '#c06a3a', '#6a5a8a')[n], (24 + (90 if n in (2, 4) else 0), 14), (-10, 14), face=1 if x < 0 else -1, head=n % 3)
            p.line([(-8.6, 0), (-8.6, 2.6)], '#caa24a', .16)
            p.line([(8.6, 0), (8.6, 2.6)], '#caa24a', .16)
        f.bloom(.35, 185)
        f.label('HUTCHINSON, KANSAS', 0, 16.1, 72, GOLD, f.k(i, .8, .3), dy=10)
    elif i == c('end6'):
        f.view(0, 0, 1)
        f.sky([(-560, '#02060c'), (-200, '#04121f'), (560, '#0a3350')])
        for a, b, d, e in R[:200]:
            f.s.dot(a * W, (b * H + f.t * (7 + 9 * e)) % H, 1.3 + 2 * e, (.75, .9, 1), .35)
        with f.world() as p:
            p.poly([(200, 560), (520, 560), (120, -330), (-560, -330)], (.5, .8, 1), .06)
            sand = [(x, -270 + 24 * math.sin(x * .006) + 9 * math.sin(x * .02)) for x in range(-980, 981, 20)]
            p.poly(sand + [(980, -600), (-980, -600)], p.shade(0, -250, 0, -560, [(0, '#3f4a4a'), (1, '#12181a')]))
        one, two = A.torn()
        f.art(one, -330, -165, 38, 24, tone=(.34, .50, .56))
        f.art(two, 130, -190, -52, 24, tone=(.34, .50, .56))
        with f.world() as p:
            low = [(x, y - 26) for x, y in sand]
            p.poly(low + [(980, -600), (-980, -600)], p.shade(0, -250, 0, -560, [(0, '#3f4a4a'), (1, '#12181a')]))
            rr = np.random.default_rng(6)
            for a, b, d in rr.random((40, 3)):
                x, y = -760 + 1500 * a, -262 - 30 * b
                p.poly([(x, y), (x + 14 + 34 * d, y + 22 * (d - .3)), (x + 20, y + 26)], ('#8a6a2c', '#4a5a60', '#6a5a30')[int(d * 3)], edge='#0a1214', ew=3)
        f.puffs(-150, -190, 14, 60, 700, 60, '#7fa0a8', .10, .06, seed=9)
        f.bloom(.3, 170)
        f.label('IN PIECES', 620, 160, 100, SKY, f.k(i, 1.2, .5))
    else:
        w = f.since(c('end7'))
        k = f.k(c('end8'), .2, .6)
        f.view(0, .8, 31 - .22 * w, 555)
        space(f, haze=(.05, .10, .24))
        ball(f, 'earth', 1920 - 60 * w, 1250 - 40 * w, 760, .2, .3)
        f.art(A.art('lm_empty'), 0, 0, 0)
        with f.world() as p:
            p.lamp(1.6, 5.4, 8, (1, .86, .55), .30 + .20 * k)
            A.man(p, 1.2, .95, 5.5, 0, '#e9e6da', (20, 20), (-10, 20), head=0)
            A.man(p, 3.3, .95, 5.5, 0, '#e6d6b4', (20, 20), (-10, 20), face=-1, head=2)
            if k > 0:
                A.man(p, 2.25, mix(4.0, 1.1, k), 5.5, 0, '#cfd9e6', (20, 20), (-10, 20), head=1)
        f.bloom(.5, 170)
        big(f, 'end7', 'BUILT FOR 2 DAYS', WHITE, 130, delay=1.0, y=165)
        big(f, 'end8', '3 1/2 DAYS', GOLD, 170, delay=.9, y=185)


SHOTS = [('open1', s_open), ('ship1', s_ship), ('bang1', s_bang), ('move1', s_move), ('way1', s_way), ('cold1', s_cold), ('air1', s_air), ('aim1', s_aim),
         ('loose1', s_loose), ('why1', s_why), ('fall1', s_fall), ('luck1', s_luck), ('end1', s_end)]


def draw(f):
    shot, first = shot_of(N, SHOTS, f.i)
    shot(f, first)
    u = f.since(first, -.04)
    if first and u < .3:                                        # a short breath between chapters
        f.veil('#02040a', 1 - u / .3)


def cover(f):
    f.view(6.2, 4.2, 33, 560)
    space(f, haze=(.20, .07, .12))
    ball(f, 'moon', 1660, 900, 420, .1)
    ball(f, 'earth', 110, 640, 62, .3)
    A.stack(f, 0, 0, -84, 'sm_hole', 'cm_empty', 'lm_three')
    bx, by = A.spot(0, 0, -84, 4.4, -8)
    with f.world() as p:
        p.lamp(bx, by - 2.5, 14, (1, .62, .26), .85)
        p.lamp(bx, by - 2.0, 6.5, (1, .95, .8), 1)
    f.fire(bx, by - 4, 70, -10, 9, 3.0, .9)
    for n in range(4):
        f.burst(bx + 2.5 * (n - 1.5), by - 1, -.42, 46, 34, ('#ffd98a', '#ffffff', '#ff9a4a', '#cfd9e6')[n], .22, 4.5, n + 1, 0, False)
    f.bloom(.6, 160)
    f.s.text('HOW DID THEY', 60, 236, 225, WHITE, outline=.07, fit=1180, align='l')
    f.s.text('GET HOME?', 60, 462, 225, GOLD, outline=.07, fit=1180, align='l')


def sound(m):
    at = lambda key, d=0.: m.at(N(key), d)
    mid = lambda key, share: m.q[N(key)][0] + share * (m.q[N(key)][1] - m.q[N(key)][0])
    parts = [('open1', 'fire', 1.), ('ship1', 'time', .6), ('ship9', 'deep', .7), ('bang1', 'machine', .45), ('bang4', 'night', .3), ('bang9', 'fire', 1.), ('bang11', 'deep', .7), ('move1', 'deep', .9),
             ('move9', 'space', .3), ('way1', 'space', .6), ('way9', 'machine', .9), ('way11', 'space', .2), ('cold1', 'night', .4), ('cold7', 'space', 0.), ('air1', 'machine', .5), ('air7', 'time', .8),
             ('aim1', 'desert', .5), ('aim7', 'machine', .9), ('aim9', 'earth', .5), ('loose1', 'space', .2), ('why1', 'desert', .4), ('why7', 'machine', .7), ('why10', 'fire', .8), ('fall1', 'night', .3), ('fall6', 'time', .7),
             ('fall9', 'fire', 1.), ('fall11', 'space', 0.), ('fall17', 'earth', .9), ('luck1', 'time', .4), ('luck5', 'deep', .6), ('luck9', 'earth', .5), ('end1', 'time', .5), ('end5', 'earth', .3), ('end7', 'space', 0.)]
    for (key, mood, energy), nxt in zip(parts, parts[1:] + [None]):
        a, b = max(0, at(key) - .2), at(nxt[0]) - .2 if nxt else m.seconds
        hush = [(at('bang8'), at('bang9'))] if key == 'bang4' else [(at('fall13'), mid('fall16', .78))] if key == 'fall11' else []
        m.score(mood, a, b, energy, hush)
    for key, _ in SHOTS[1:]:
        m.fx(m.whoosh(.9, 250, 4200), max(0, at(key) - .45), .30)

    def blast(t, k=1.):
        m.fx(m.explosion(4), t, .85 * k)
        m.fx(m.boom(3.2, 30), t, .8 * k)
        m.fx(m.crack(), t, .6 * k)
        m.fx(m.groan(3, 110, 46), t + .15, .9 * k)

    def beeps(t, n, gap=.17, f=1100, k=.4):
        for q in range(n):
            m.fx(m.tick(f), t + q * gap, k)

    def burn(t, d, k=.8):
        m.fx(m.rumble(d, 110), t, .45 * k)
        m.fx(m.rush(d, 120, 900), t, .5 * k)

    blast(0, .9)
    m.fx(m.rush(at('open3') - .4, 500, 5000), .4, .30)
    m.fx(m.whoosh(1.2), at('open2') - .3, .3)
    for n in range(5):
        m.fx(m.alarm(.22, 520), at('open2', .3 + .5 * n), .5)
    m.fx(m.whoosh(1.4), at('open3') - .2, .4)
    m.fx(m.ping(74), at('open3', 1.3), .3)
    for n in range(3):
        m.fx(m.knock(150 + 30 * n), at('open4', .2 + .28 * n), .7)
    beeps(at('open4', 1.4), 14, .11, 1500, .22)
    m.fx(m.boom(2.4, 38), at('open5', .5), .9)
    # three ships
    m.fx(m.rush(4, 120, 700), at('ship1'), .14)
    for n in range(3):
        m.fx(m.clank(230 + 60 * n), at('ship2', 1.0 + .22 * n), .35)
    m.fx(m.whoosh(1.3, 250, 6000), at('ship2', 2.0), .45)
    for n in range(3):
        m.fx(m.ping(72 + 3 * n), at('ship3', 1.7 + .3 * n), .26)
    m.fx(m.flames(at('ship5') - at('ship4')), at('ship4'), .5)
    m.fx(m.whoosh(1.2, 250, 6000), at('ship5', .4), .4)
    m.fx(m.ping(76), at('ship5', 1.5), .22)
    m.fx(m.clank(120), at('ship5', 2.3), .5)
    m.fx(m.ping(79), at('ship6', 1.7), .3)
    m.fx(m.ping(83), at('ship6', 2.6), .3)
    for n, x in enumerate((.9, 1.6, 2.6)):
        m.fx(m.ping(67 + 5 * n, 1.5), at('ship7', x), .38)
    m.fx(m.whoosh(1.2, 250, 6000), at('ship8', 2.5), .45)
    m.fx(m.flames(at('ship10') - at('ship9')), at('ship9'), .5)
    m.fx(m.boom(2, 40), at('ship9', 1.2), .9)
    m.fx(m.boom(2, 46), at('ship10', .4), .7)
    # the bang
    m.fx(m.crowd(at('bang2') - at('bang1')), at('bang1'), .35)
    beeps(at('bang1', .3), 8, .33, 900, .16)
    m.fx(m.knock(420), at('bang2') - .05, .5)
    m.fx(m.rush(at('bang4') - at('bang2'), 1800, 7000), at('bang2'), .05)
    for n in range(3):
        m.fx(m.knock(380), at('bang3', .05 + .06 * n), .4)
    m.fx(m.boom(1.4, 60), at('bang3', .5), .6)
    m.fx(m.ping(88, .6), at('bang4', .1), .3)
    m.fx(m.ping(88, .6), at('bang4', 1.4), .3)
    m.fx(m.rush(at('bang7') - at('bang5'), 200, 1100), at('bang5'), .25)
    m.fx(m.rush(at('bang7') - at('bang6') - .5, 500, 1700), at('bang6', .5), .3)
    m.fx(m.tick(700), at('bang7', 1.05), 1.4)
    m.fx(m.knock(240), at('bang7', 1.05), .9)
    m.fx(m.rush(at('bang9') - at('bang7') - 1.1, 500, 1700), at('bang7', 1.1), .25)
    d = at('bang9') - at('bang8')
    for n in range(int(d / .25)):
        m.fx(m.tick(1500 if n % 2 else 1900), at('bang8') + n * .25, .35)
    for n in range(5):
        m.fx(m.crack(), at('bang8', 1.6) + n * .13, .10 + .03 * n)
    blast(at('bang9', .10), 1.1)
    for n in range(3):
        m.fx(m.ping(90, .35), at('bang10', -.45 + .12 * n), .2)
    m.fx(m.rush(at('bang11') - at('bang10'), 900, 3600), at('bang10'), .07)
    for n in range(7):
        m.fx(m.alarm(.3, 440 if n % 2 else 560), at('bang11', .15 + .42 * n), .55)
    m.fx(m.whoosh(.8, 300, 3000, False), at('bang12', .5), .5)
    m.fx(m.boom(2.4, 34), at('bang12', .95), 1.1)
    m.fx(m.whoosh(1.8, 200, 1500, False), at('bang13', .4), .5)
    m.fx(m.boom(1.8, 40), at('bang13', .8), .7)
    m.fx(m.heart(), at('bang14', .2), .8)
    m.fx(m.rush(at('move1') - at('bang14') - .6, 700, 6000), at('bang14', 1.0), .3)
    m.fx(m.boom(2, 38), at('bang15', .3), .8)
    # into the lifeboat
    for n in range(3):
        m.fx(m.whoosh(.6, 200, 1200, False), at('move1', .7 + .6 * n), .4)
        m.fx(m.boom(1.2, 60 - 8 * n), at('move1', .8 + .6 * n), .7)
        m.fx(m.ping(76 + 2 * n), at('move2', .7 + .22 * n), .3)
    m.fx(m.boom(2, 38), at('move3', 1.4), .9)
    d = at('move5') - at('move4')
    for n in range(int(d / .5)):
        m.fx(m.tick(1200), at('move4') + n * .5, .5)
    m.fx(m.boom(2.2, 34), mid('move4', .6), 1.0)
    m.fx(m.ping(79, 1.6), at('move5', 1.0), .35)
    for n in range(5):
        m.fx(m.clank(170 + 25 * n), at('move6', .3 + .55 * n), .18)
    for n in range(3):
        m.fx(m.tick(800), at('move7', .3 + .1 * n), .8)
    m.fx(m.rush(1.6, 200, 1200), at('move7', .5), .25)
    m.fx(m.ping(83, 1.6), at('move7', .55), .4)
    m.fx(m.whoosh(1.2, 120, 1500, False), at('move8', .7), .6)
    m.fx(m.boom(2.4, 34), at('move8', .92), 1.0)
    m.fx(m.boom(1.6, 48), at('move9', 1.2), .7)
    m.fx(m.ping(74, 2), at('move9', 2.7), .4)
    # the way home
    m.fx(m.ping(76), at('way1', .5), .3)
    m.fx(m.ping(79), at('way1', .8), .3)
    m.fx(m.whoosh(1.6, 200, 2600), at('way2', 1.1), .4)
    m.fx(m.boom(1.4, 52), at('way3', 2.2), .6)
    burn(at('way4', .15), .7, 1)
    blast(at('way4', .75), .9)
    m.fx(m.whoosh(2.4, 250, 2200), at('way5', .7), .35)
    m.fx(m.whoosh(3.2, 200, 3600), at('way6', .2), .4)
    m.fx(m.whoosh(1.9, 300, 3000, False), at('way7', .8), .4)
    m.fx(m.boom(2.2, 36), at('way7', 2.4), 1.0)
    m.fx(m.whoosh(2.0, 400, 2400), at('way8', .1), .5)
    burn(at('way9', .9), at('way10', 2.6) - at('way9', .9), 1)
    for n in range(12):
        m.fx(m.tick(1500 + 40 * n), at('way10', .3 + n * .18), .3)
    m.fx(m.bell(2.4, 660), at('way10', 2.5), .6)
    m.fx(m.rush(at('way13') - at('way11'), 80, 420), at('way11'), .25)
    m.fx(m.ping(67, 2.4), at('way12', .5), .4)
    m.fx(m.ping(74, 2.0), at('way12', 2.4), .4)
    burn(at('way13'), 3.4, .9)
    # almost nothing
    m.fx(m.boom(1.6, 54), at('cold1', 1.6), .6)
    m.fx(m.boom(2.2, 38), at('cold2', .7), .9)
    for share in (.36, .55, .84):
        m.fx(m.knock(200), mid('cold3', share), .9)
        m.fx(m.whoosh(.9, 120, 1200, False), mid('cold3', share), .35)
    m.fx(m.rush(2.6, 240, 2200), at('cold4', 1.3), .45)
    m.fx(m.rush(at('cold6') - at('cold5'), 500, 2600), at('cold5'), .2)
    for n in range(4):
        m.fx(m.ping(84 - 3 * n, .6), at('cold6', 1.4 + .12 * n), .25)
    m.fx(m.rush(at('cold9') - at('cold7'), 200, 1000), at('cold7'), .20)
    m.fx(m.groan(3.2, 70, 56), at('cold7', .4), .6)
    for n in range(9):
        m.fx(m.ping(88 + (n * 5) % 7, .4), at('cold8', .3 + n * .43), .14, (n % 3 - 1) * .7)
    for n in range(4):
        m.fx(m.alarm(.38, 620), at('cold9', 1.0 + n * .57), .8)
    # clean air
    m.fx(m.ping(79, 1.6), at('air1', 1.9), .4)
    m.fx(m.whoosh(1.7, 250, 1400, False), at('air2', .2), .6)
    m.fx(m.rush(at('air4') - at('air3'), 700, 2600), at('air3'), .16)
    m.fx(m.whoosh(1.7, 200, 2400), mid('air4', .40), .4)
    m.fx(m.boom(2, 40), mid('air4', .84), .8)
    for n in range(4):
        m.fx(m.heart(), at('air4', .2 + .95 * n), .5)
    for n in range(6):
        m.fx(m.knock(160 + 12 * n), at('air5', .5 + .14 * n), .6)
    for n in range(3):
        m.fx(m.clank(150), at('air6', .62 + .87 * n), .8)
    m.fx(m.crowd(at('air8') - at('air7')), at('air7'), .45)
    for n, share in enumerate((.02, .20, .36, .50, .80)):
        m.fx(m.knock(210 + 30 * n), mid('air8', share), .8)
        m.fx(m.ping(72 + 2 * n, .8), mid('air8', share), .25)
    m.fx(m.rush(at('air10') - at('air9'), 1000, 3600), at('air9'), .06)
    for n in range(4):
        m.fx(m.crack(), at('air9', .4 + .7 * n), .10)
    m.fx(m.whoosh(1.2, 200, 1800, False), mid('air10', .48), .4)
    m.fx(m.bell(2.2, 784), at('air10', 1.0), .5)
    # fourteen seconds
    m.fx(m.groan(3, 58, 74), at('aim1', .6), .8)
    m.fx(m.whoosh(2.0, 300, 5200), at('aim2', 1.2), .7)
    m.fx(m.boom(1.8, 40), at('aim2', 2.5), .8)
    m.fx(m.knock(200), at('aim3', 1.4), 1.0)
    m.fx(m.whoosh(1, 120, 1500, False), at('aim3', 1.4), .4)
    for n in range(12):
        m.fx(m.ping(86 + (n * 4) % 9, .5), at('aim4', .2 + n * .33), .16, (n % 5 - 2) * .4)
    m.fx(m.ping(67, 2.6), at('aim5', 1.2), .45)
    beeps(at('aim6', 1.2), 9, .2, 1300, .28)
    m.fx(m.ping(81, 1.6), at('aim6', 3.0), .4)
    d = mid('aim8', .66) - at('aim7', 1.6)
    for n in range(int(d / .2)):
        m.fx(m.tick(2100 if n % 2 else 2500), at('aim7', 1.6) + n * .2, .4)
    burn(at('aim8'), mid('aim8', .72) - at('aim8'), 1.1)
    m.fx(m.boom(1.4, 60), mid('aim8', .66), .6)
    m.fx(m.bell(2.2, 784), at('aim9', .6), .5)
    m.fx(m.rush(at('loose1') - at('aim10') - .8, 900, 6500), at('aim10', .8), .3)
    # what was missing
    m.fx(m.crack(), at('loose1', 2.2), .9)
    m.fx(m.clank(110), at('loose1', 2.2), .8)
    m.fx(m.groan(3.4, 64, 48), at('loose2'), .8)
    m.fx(m.boom(2.4, 34), at('loose3', .1), .9)
    m.fx(m.whoosh(.9, 300, 3000), at('loose4', .3), .4)
    m.fx(m.boom(2, 42), at('loose5', 1.0), .8)
    for n in range(5):
        m.fx(m.crack(), mid('loose6', .12 + .10 * n), .16)
    m.fx(m.heart(), at('loose6', .4), .8)
    m.fx(m.heart(), at('loose6', 2.2), .8)
    # the two-inch drop
    m.fx(m.crowd(at('why3') - at('why1')), at('why1'), .22)
    for n in range(6):
        m.fx(m.clank(300 + 50 * (n % 3)), at('why1', .5 + .62 * n), .16, (n % 3 - 1) * .7)
    m.fx(m.groan(2.4, 130, 150), at('why2', .3), .5)
    m.fx(m.crack(), mid('why2', .80), 1.1)
    m.fx(m.clank(200), mid('why2', .80), .9)
    m.fx(m.boom(2.4, 36), at('why3', .37), 1.3)
    m.fx(m.clank(95), at('why3', .37), 1.1)
    m.fx(m.clank(620), mid('why4', .62), .6)
    m.fx(m.rush(at('why6') - at('why5'), 250, 1200), at('why5'), .2)
    m.fx(m.rush(at('why7') - at('why6') - .7, 300, 1700), at('why6', .7), .35)
    m.fx(m.tick(700), mid('why7', .72), 1.2)
    m.fx(m.knock(260), mid('why7', .72), .9)
    m.fx(m.ping(79), mid('why7', .74), .3)
    m.fx(m.ping(67, 1.4), mid('why8', .06), .4)
    m.fx(m.boom(2, 46), mid('why8', .68), .9)
    for n in range(4):
        m.fx(m.crack(), at('why9', .42 + .10 * n), .9 - .18 * n)
    m.fx(m.boom(2.2, 38), at('why9', .75), .9)
    m.fx(m.flames(at('why11') - at('why10')), at('why10'), .5)
    m.fx(m.whoosh(3, 120, 1800), at('why10', .4), .4)
    m.fx(m.boom(1.8, 40), at('why11', 1.0), .7)
    m.fx(m.crack(), at('why12', .3), .3)
    m.fx(m.rush(2.4, 300, 1800), mid('why12', .5), .35)
    for n in range(3):
        m.fx(m.heart(), at('why13', .2 + 1.05 * n), .9)
    # the silence
    m.fx(m.rush(at('fall2') - at('fall1'), 200, 900), at('fall1'), .2)
    for n in range(22):
        m.fx(m.tick(1100 + 25 * n), at('fall2', .5 + n * .11), .22)
    m.fx(m.bell(2, 660), at('fall3', .5), .5)
    for n in range(4):
        m.fx(m.ping(90, .4), at('fall4', .3 + n * .5), .18)
    m.fx(m.crack(), mid('fall4', .62), .5)
    for n in range(5):
        m.fx(m.tick(700), at('fall5', .15 + .34 * n), 1.2)
        m.fx(m.knock(230 + 20 * n), at('fall5', .15 + .34 * n), .8)
    for n in range(3):
        m.fx(m.ping(72 + 4 * n, 1.8), at('fall6', .25 + .18 * n), .4)
    m.fx(m.clank(120), mid('fall7', .62), .8)
    m.fx(m.whoosh(1.4, 250, 3000), mid('fall7', .62), .5)
    m.fx(m.ping(62, 3), at('fall8', .3), .4)
    m.fx(m.whoosh(3.2, 150, 4200), at('fall9', .3), .6)
    m.fx(m.rumble(at('fall11', .8) - at('fall9'), 100), at('fall9'), .40)
    m.fx(m.flames(at('fall11', .7) - at('fall10')), at('fall10'), .45)
    m.fx(m.rush(.9, 900, 5000), at('fall11', .1), .5)
    d = at('fall13') - at('fall12')
    for n in range(int(d / .5)):
        m.fx(m.tick(1200), at('fall12') + n * .5, .4)
    m.fx(m.bell(1.6, 520), at('fall13', .05), .5)
    beat = np.arange(at('fall13', .9), mid('fall16', .72), 1.12)
    for t in beat:
        m.fx(m.heart(), t, .9)
    m.fx(m.rush(at('fall16') - at('fall13'), 1200, 5000), at('fall13'), .05)
    m.fx(m.rush(1.2, 700, 4200), mid('fall16', .76), .6)
    m.fx(m.ping(76, 2.4), mid('fall16', .82), .6)
    m.fx(m.whoosh(.8, 200, 2600), at('fall17', .1), .7)
    m.fx(m.boom(1.6, 60), at('fall17', .45), .8)
    m.fx(m.rush(at('fall19') - at('fall17'), 150, 900), at('fall17'), .22)
    m.fx(m.rush(at('fall19') - at('fall18') - 1.4, 2200, 9000), at('fall18', 1.4), .3)
    m.fx(m.rush(1.8, 200, 3200), at('fall19'), .7)
    m.fx(m.horn(2.8, 110), at('fall19', 1.2), .5)
    m.fx(m.crowd(3), at('fall19', 2.2), .8)
    # the gauge
    m.fx(m.boom(2, 40), at('luck1', .2), .9)
    for n in range(5):
        m.fx(m.ping(70 + 2 * n, .8), at('luck2', .4 + .34 * n), .3)
        m.fx(m.ping(70 + 2 * n, .6), mid('luck3', .30 + .08 * n), .22)
    m.fx(m.boom(2.2, 36), mid('luck3', .62), 1.0)
    m.fx(m.ping(74), mid('luck4', .25), .4)
    blast(mid('luck5', .55), .6)
    m.fx(m.crack(), mid('luck6', .45), .8)
    m.fx(m.clank(700), mid('luck6', .45), .5)
    for n in range(5):
        m.fx(m.knock(200 + 20 * n), at('luck7', .4 + .32 * n), .6)
    m.fx(m.boom(2.2, 38), at('luck8', .2), .8)
    m.fx(m.bell(2, 660), mid('luck8', .55), .45)
    m.fx(m.ping(67, 2.6), at('luck9', 1.2), .5)
    m.fx(m.ping(74, 2.6), at('luck10', 1.4), .4)
    # the end
    m.fx(m.ping(79), at('end1', .7), .35)
    m.fx(m.whoosh(1.6, 400, 5000), at('end2', 1.0), .4)
    m.fx(m.clank(260), at('end2', 1.7), .4)
    m.fx(m.whoosh(.7, 500, 3000), at('end3', .05), .4)
    m.fx(m.knock(160), at('end3', .62), .6)
    m.fx(m.bell(1.4, 1050), at('end4', .15), .6)
    m.fx(m.crowd(at('end6') - at('end5')), at('end5'), .3)
    m.fx(m.rush(at('end7') - at('end6'), 80, 500), at('end6'), .3)
    m.fx(m.groan(3, 56, 44), at('end6', .4), .6)
    m.fx(m.ping(62, 3), at('end7', 1.0), .45)
    m.fx(m.ping(69, 4), at('end8', .9), .55)
