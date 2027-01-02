"""Did a Cow Really Burn Down Chicago? A long film told as a line-up of suspects. Units are feet, y = 0 is the street, the wind blows to the right."""
import functools
import math

import numpy as np

from films import chicago_city as K
from studio.cut import GOLD, GREEN, H, INK, ORANGE, RED, SKY, W, WHITE, Art, Script, cl, eo, mix, shot_of, ss

ID = 'chicago-fire'
TOPIC = 'Great Chicago Fire'
TITLE = 'Did a Cow REALLY Burn Down Chicago? Inside the Great Fire'
ABOUT = ('In October 1871 a fire started behind a small cottage and burned nearly a third of Chicago. Everybody blamed a cow. But the cottage survived, the cow was never proven guilty, and the real story is a chain of small failures: '
         'a city of wood, a wrong alarm number, burning boards flying over a river, and a waterworks with a wooden roof. This film cuts the city open and questions the suspects one by one. '
         'Room layouts, street scenes and maps are simplified, and accounts of the night differ in some times and numbers.')
TAGS = ['Great Chicago Fire', 'Chicago History', 'American History', 'Mrs O\'Leary', 'How It Happened', 'Cutaway', '1871', 'Peshtigo', 'Documentary']
SOURCES = [
    ('The O\'Learys, the barn, five cows, the party in front, the cottage that survived, the 1911 column about the invented cow, she avoided reporters', 'https://greatchicagofire.org/oleary-legend/'),
    ('Her own testimony: in bed, two tons of hay, two washtubs that kept the little house wet', 'https://greatchicagofire.org/oleary-legend-library/%E2%80%9Ckate-barn-afire%E2%80%9D'),
    ('Official report: cause unknown, Box 342 a mile past the fire, wooden cornices, tar roofs, wood-roofed pumping works', 'https://greatchicagofire.org/oleary-legend-library/official-report/'),
    ('172 alarm boxes, fewer than 200 firemen, the operator refused to send the correction, the fire of the night before', 'https://greatchicagofire.org/great-conflagration/eve-of-disaster/'),
    ('Around nine in the evening, courthouse about 1:30, the waterworks roof by 3:30, jammed bridges, lakeshore, rain', 'https://greatchicagofire.org/great-conflagration/'),
    ('50 witnesses, nine days, "unable to determine", cleared in 1997', 'https://www.smithsonianmag.com/history/what-or-who-caused-the-great-chicago-fire-61481977/'),
    ('Newspaper story without proof, state-of-the-art alarm system, wind toward downtown', 'https://www.history.com/articles/what-started-great-chicago-fire'),
    ('185 firemen, about twenty fires in a week, 11:30 p.m. river crossing, gasworks, prisoners, burning State Street bridge', 'https://www.pbs.org/wgbh/americanexperience/features/chicago-fire'),
    ('Watchman, refused correction, alarm that did not work, courthouse thought fireproof, from 200 people in 1833 to almost 300,000, houses built quickly', 'https://www.wttw.com/node/10780'),
    ('Almost 45 minutes, fire devils, half a mile, the kerosene car, 5,000 temporary buildings in a week, more than a million people by 1890', 'https://mag.uchicago.edu/law-policy-society/great-fire-chicago-1871'),
    ('More than two thirds of the buildings wood, 17,500 destroyed, burning timber on the waterworks roof', 'https://en.wikipedia.org/wiki/Great_Chicago_Fire'),
    ('More than 50 miles of streets paved with wood, nearly a third of the city ruined, 100,000 homeless', 'https://blogs.loc.gov/maps/2021/10/the-city-which-would-not-be-cowed-the-great-chicago-fire-of-1871/'),
    ('Dry since July, strong southwest wind, about 300 dead, 17,500 buildings, Peshtigo at least 1,200', 'https://www.weather.gov/lot/1871fire'),
    ('Hollow walls from the foundation to the roof, the chimney effect', 'https://www.firerescue1.com/building-construction/balloon-frame-construction-americas-building-revolution-creates-firefighter-nightmare'),
    ('Courthouse: tower balcony 120 feet up, bell of 10,849 pounds, more than five hours of ringing, jail in the basement', 'https://greatchicagofire.org/landmarks/court-house'),
    ('LaSalle Street tunnel, opened July 4, 1871, an escape route', 'https://www.greatchicagofire.org/landmarks/lasalle-street-tunnel/'),
    ('Red snow: the memory of Bessie Bradwell, thirteen years old', 'https://public.websites.umich.edu/~eng217/student_projects/chicago%20fire/First%20Person%20Accounts%20During.htm'),
    ('Joseph and Anna Hudlin, the Board of Trade records, five families, melted teacups and fused marbles', 'https://www.wttw.com/node/10784'),
    ('Tens of thousands of people on the run', 'https://hiddentruths.northwestern.edu/factors/fire.html'),
    ('People in the lake', 'https://www.chicagomag.com/chicago-magazine/october-2021/inside-the-great-chicago-fire/'),
    ('Only one pumping station, almost twenty hours without water, street lights out', 'https://press.uchicago.edu/Misc/Chicago/735486.html'),
    ('Water Tower 154 feet, engine room 142 by 60 feet, smokestack 131 feet, the wooden roof', 'https://www.chicago.gov/content/dam/city/depts/zlup/Historic_Preservation/Publications/old_chicago_water_tower_district.pdf'),
    ('Water from a crib nearly two miles out in the lake', 'https://www.architecture.org/online-resources/buildings-of-chicago/chicago-water-tower'),
    ('The department had asked for hydrants, larger mains and two fireboats', 'https://www.govtech.com/public-safety/Rising-From-the-Ashes.html'),
    ('About thirty hours, the barn 16 by 20 feet, the site today', 'https://www.chicago.gov/content/dam/city/depts/zlup/Historic_Preservation/Publications/Site_of_Chicago_Fire.pdf'),
    ('Three engine companies came from Milwaukee by rail', 'https://www.fireengineering.com/firefighting/the-great-conflagration-that-swept-through-chicago/'),
    ('The bell was melted into souvenirs', 'https://greatchicagofire.org/souvenirs/selling-history/'),
    ('Fire Prevention Week, Peshtigo gone within an hour', 'https://www.scott.af.mil/News/Article/160385/fire-prevention-week-has-ties-to-great-chicago-fire/'),
    ('Peshtigo, the same night, the deadliest', 'https://www.weather.gov/grb/peshtigofire2'),
    ('Peshtigo about 200 miles north, overshadowed by Chicago', 'https://daily.jstor.org/peshtigo-the-nations-deadliest-fire'),
    ('Home Insurance Building, 1885, ten stories, 138 feet, metal frame', 'https://www.architecture.org/online-resources/buildings-of-chicago/home-insurance-building'),
    ('The fire academy on the spot, where firefighters train', 'https://chicagoliteraryhof.org/literary_chicago_map/landmark/robert-j-quinn-chicago-fire-academy'),
]
N = Script([
    ('open1', 'This fire burned nearly a third of Chicago.|But not the house *it started behind.*', None, .30),
    ('open2', 'More than *seventeen thousand* buildings, gone.|This little cottage? *Still standing.*', None, .35),
    ('open3', 'And everyone knows who did it.|A *cow* kicked over a lantern.', None, .35),
    ('open4', "There's just one problem.|She was probably *framed.*", None, .40),
    ('open5', "So who really burned down Chicago?|Let's cut the city open, and *line up the suspects.*", None, .60),

    ('cow1', 'Suspect number one: *the cow.*', None, .35),
    ('cow2', "*October 8,* 1871. A Sunday night, around nine.|This is Catherine O'Leary's place.", "October eighth, eighteen seventy-one. A Sunday night, around nine. This is Catherine O'Leary's place.", .30),
    ('cow3', 'She rents out the front rooms.|Tonight, the neighbors are having a *party.*', None, .30),
    ('cow4', 'She, her husband, and five children|are in the back. *In bed.*', None, .30),
    ('cow5', "Behind the house, there's a barn.|A horse, a calf, *five cows...*", None, .15),
    ('cow6', '...and *two tons* of dry hay.', 'and two tons of dry hay.', .35),
    ('cow7', 'The legend says she was milking,|and a cow *kicked the lantern.*', None, .35),
    ('cow8', 'A newspaper printed it.|With *no proof at all.*', None, .30),
    ('cow9', 'So the city held an inquiry.|*Fifty* witnesses. *Nine* days.', None, .30),
    ('cow10', 'The verdict?|*"Unable to determine."*', 'The verdict? Unable to determine.', .40),
    ('cow11', 'Years later, a Chicago newspaper said|three reporters had *made up* the cow.', None, .30),
    ('cow12', 'And in 1997, the city officially|*cleared her name.* And the cow.', 'And in nineteen ninety-seven, the city officially cleared her name. And the cow.', .40),
    ('cow13', 'To this day,|*nobody knows* how it started.', None, .40),
    ('cow14', "But here's what's strange.|Chicago had about *twenty fires* that same week.", None, .30),
    ('cow15', 'None of them ate the city.|So why did *this* one?', None, .60),

    ('wood1', 'Suspect number two:|*the city itself.*', None, .30),
    ('wood1b', 'In less than forty years, a village of *200* people|became a city of *300,000.*', 'In less than forty years, a village of two hundred people became a city of three hundred thousand.', .30),
    ('wood1c', 'So it was built *fast.*', None, .30),
    ('wood2', 'More than *two thirds* of its buildings|are made of *wood.*', None, .30),
    ('wood3', 'The sidewalks are wood.|Miles of streets are *paved* with wood.', None, .30),
    ('wood4', 'Now cut open a house.|The walls are *hollow.*', None, .30),
    ('wood5', 'The gaps run from the ground|all the way *to the roof.*', None, .30),
    ('wood6', 'To a fire,|every one of them is a *chimney.*', None, .40),
    ('wood7', 'And the grand stone buildings downtown?|*Wooden trim. Roofs of tar.*', None, .30),
    ('wood8', 'Now take away the rain.|Since July, there has been *very little.*', None, .30),
    ('wood9', 'And add a strong, hot wind,|blowing straight *at downtown.*', None, .30),
    ('wood10', 'All it needs now|is one *mistake.*', None, .60),

    ('alarm1', 'Suspect number three: *the alarm.*', None, .30),
    ('alarm2', 'On paper, Chicago is ready.|Its alarm system is *state of the art.*', None, .30),
    ('alarm3', '*172* boxes on the streets,|all wired to one tower in the *courthouse.*', 'One hundred seventy-two boxes on the streets, all wired to one tower in the courthouse.', .30),
    ('alarm4', 'Up there, a watchman|sees a *glow* in the dark.', None, .30),
    ('alarm5', 'He calls down a number.|*Box 342.*', 'He calls down a number. Box three forty-two.', .40),
    ('alarm6', "It's the *wrong* number.|That box is about *a mile* from the fire.", None, .35),
    ('alarm7', 'He looks again. He sees his mistake.|He asks to send the *right* one.', None, .30),
    ('alarm8', 'And the telegraph operator|says... *no.*', 'And the telegraph operator says, no.', .50),
    ('alarm9', 'The engines will *pass* the fire|on the way, he says.', None, .35),
    ('alarm10', 'Meanwhile, a shopkeeper near the barn|sent an alarm, too. It *never arrived.*', None, .35),
    ('alarm11', 'By one account, the first firemen|need almost *45 minutes.*', 'By one account, the first firemen need almost forty-five minutes.', .30),
    ('alarm12', "And they're *exhausted.*|The night before, they fought another huge fire.", None, .30),
    ('alarm13', '*185* firemen.|For a city of *300,000* people.', 'One hundred eighty-five firemen. For a city of three hundred thousand people.', .35),
    ('alarm14', 'By the time the hoses are running,|the fire is *bigger* than they are.', None, .35),
    ('alarm15', 'But between the fire and downtown,|there is still a *river.*', None, .60),

    ('wind1', 'Suspect number four: *the wind.*', None, .30),
    ('wind2', 'The river bends around downtown|like a *moat.*', None, .30),
    ('wind3', "And fire can't swim.|But it can *fly.*", None, .40),
    ('wind4', 'Hot air shoots up.|Cold air *rushes in* below.', None, .30),
    ('wind5', 'And the flames start to *spin.*|They were called *fire devils.*', None, .30),
    ('wind6', 'They pick up burning boards,|and throw them up to *half a mile.*', None, .30),
    ('wind7', 'One girl said it was like a snowstorm.|Only the flakes were *red.*', None, .40),
    ('wind8', 'Around *11:30,* the fire lands|on the *other side.*', 'Around eleven thirty, the fire lands on the other side.', .30),
    ('wind9', 'First, a neighborhood of wooden shacks.|Then, the *gasworks.*', None, .30),
    ('wind10', 'It *explodes.* All over the city,|the street lights go out.', None, .40),
    ('wind11', 'Now the only thing lighting Chicago|is *the fire.*', None, .60),

    ('court1', 'After one in the morning,|it reaches the *courthouse.*', None, .30),
    ('court2', "It's supposed to be *fireproof.*", None, .30),
    ('court3', 'In the tower, a bell of *ten thousand pounds*|has been ringing for hours.', None, .30),
    ('court4', 'And in the basement:|the city *jail.*', None, .30),
    ('court5', 'The tower catches.|The cells fill with *smoke.*', None, .30),
    ('court6', 'So the mayor gives an order.|*Open the doors.*', None, .35),
    ('court7', 'The prisoners run.|And then, the *bell...*', 'The prisoners run. And then, the bell', .25),
    ('court8', '...falls through *the whole building.*', 'falls through the whole building.', .70),
    ('court9', 'Later, they melt it down|and sell it. As *souvenirs.*', None, .60),
    ('run1', 'Tens of thousands of people|are now *running.*', None, .30),
    ('run2', 'The bridges are *jammed.*|Some of them are on fire.', None, .30),
    ('run3', 'But *under* the river, there is a tunnel.|It opened just *three months* ago.', None, .30),
    ('run4', "It was built for wagons.|Tonight, it's the *way out.*", None, .40),
    ('hud1', 'One man goes the *other* way.|Joseph Hudlin, a janitor.', None, .30),
    ('hud2', 'He once escaped from slavery.|Now he runs into a *burning* building...', 'He once escaped from slavery. Now he runs into a burning building', .20),
    ('hud3', '...to save the records|of the *Board of Trade.*', 'to save the records of the Board of Trade.', .30),
    ('hud4', 'Then he and his wife, Anna,|take in *five families* who lost everything.', None, .40),
    ('lake1', 'Thousands of others run|until there is no more *land.*', None, .30),
    ('lake2', 'They stand in *Lake Michigan,*|and watch the city burn.', None, .60),

    ('north1', 'Then the fire jumps the river *again.*|And hits a train car full of *kerosene.*', None, .30),
    ('north2', 'Now it has the *north side,* too.', None, .40),

    ('water1', 'But one place up here|could still *save Chicago.*', None, .30),
    ('water2', 'The *waterworks.*|The only pumping station in the city.', None, .30),
    ('water3', 'A tunnel brings in clean water|from almost *two miles* out in the lake.', None, .30),
    ('water4', 'Giant engines push it|to *every hydrant* in Chicago.', None, .30),
    ('water5', 'Stone walls. A stone tower.|It was built to *last.*', None, .30),
    ('water6', 'Except for suspect number five.|*The roof.*', None, .45),
    ('water7', "It's made of *wood.*", None, .45),
    ('water8', 'Some time after *three,*|a burning timber lands on it.', None, .35),
    ('water9', 'The roof crashes down|onto the *engines.*', None, .45),
    ('water10', 'And all over Chicago,|the hoses *go limp.*', None, .45),
    ('help1', 'Milwaukee sends three fire engines|*by train.*', None, .25),
    ('help2', 'They roll into a city|where the hydrants are *dry.*', None, .40),
    ('water11', 'For almost *twenty hours,*|nobody can fight the fire *at all.*', None, .35),
    ('melt1', 'The heat *melts* teacups.|It fuses marbles into *one lump.*', None, .35),
    ('water12', "And here's what hurts.|The fire department had *seen it coming.*", None, .30),
    ('water13', 'They had asked for more hydrants,|bigger pipes, and *two fireboats.*', None, .30),
    ('water14', 'The city said no.|It was afraid of *higher taxes.*', None, .60),

    ('end1', 'The fire burns for|about *thirty hours.*', None, .30),
    ('end2', 'It only stops at the edge of the city,|when it runs out of *houses...*', 'It only stops at the edge of the city, when it runs out of houses', .25),
    ('end3', '...and it finally starts to *rain.*', 'and it finally starts to rain.', .45),
    ('end4', '*100,000* people have no home.|About *three hundred* are dead.', 'A hundred thousand people have no home. About three hundred are dead.', .80),
    ('house1', 'And back where it began,|right next to the *ashes...*', 'And back where it began, right next to the ashes', .25),
    ('house2', "...the O'Leary cottage|is *still there.*", "the O'Leary cottage is still there.", .40),
    ('house3', 'What saved it?|*Two washtubs.*', None, .40),
    ('house4', 'Some men filled them at the hydrants,|and kept the little house *wet.*', None, .30),
    ('house5', 'And the wind was blowing|the *other way.*', None, .35),
    ('house6', 'A whole fire department lost the city.|Two washtubs *saved a house.*', None, .45),
    ('house7', 'But a house that survives|looks *guilty.*', None, .30),
    ('house8', 'And a poor Irish immigrant|was easy to *blame.*', None, .30),
    ('house9', 'She avoided reporters|for *the rest of her life.*', None, .70),

    ('pesh1', "And here's what almost nobody knows.|Chicago wasn't the *worst* fire that night.", None, .35),
    ('pesh2', 'Same Sunday. Same dry summer.|About two hundred miles *north.*', None, .30),
    ('pesh3', 'A logging town in Wisconsin,|called *Peshtigo.*', None, .30),
    ('pesh3b', 'The town is gone|within *an hour.*', None, .35),
    ('pesh4', 'That fire killed|at least *twelve hundred* people.', None, .40),
    ('pesh5', "It's still the *deadliest wildfire*|in American history.", None, .30),
    ('pesh6', 'But the whole country|was looking at *Chicago.*', None, .60),

    ('new1', 'Within a *week,* Chicago puts up|about *five thousand* temporary buildings.', None, .30),
    ('new1b', 'In less than twenty years,|*a million* people live here.', None, .30),
    ('new2', 'And in 1885,|it tries something *new.*', 'And in eighteen eighty-five, it tries something new.', .25),
    ('new3', 'A building that hangs|on a *metal skeleton.*', None, .30),
    ('new4', "Many call it|the world's first *skyscraper.*", None, .60),

    ('last1', 'So, who burned down *Chicago?*', None, .35),
    ('last2', 'A city made of *wood.*|A *wrong* number.', None, .30),
    ('last3', 'A wooden *roof.*|And a warning nobody wanted to *pay for.*', None, .40),
    ('last4', 'Maybe a cow lit the match.|But it took a *city* to burn like that.', None, .50),
    ('last4b', 'Every October, America still marks that night.|It\'s called *Fire Prevention Week.*', "Every October, America still marks that night. It's called Fire Prevention Week.", .40),
    ('last5', 'The cottage is gone today.|But go to that *exact spot...*', 'The cottage is gone today. But go to that exact spot', .25),
    ('last6', "...and you'll find the school|where Chicago trains its *firefighters.*", "and you'll find the school where Chicago trains its firefighters.", .60),
])
LINES = N.lines
CHAPTERS = {N('open1'): 'The house that survived', N('cow1'): 'Suspect 1: the cow', N('wood1'): 'Suspect 2: a city of wood', N('alarm1'): 'Suspect 3: the wrong number',
            N('wind1'): 'Suspect 4: fire that flies', N('court1'): 'The fireproof courthouse', N('run1'): 'The tunnel under the river', N('water1'): 'Suspect 5: the wooden roof',
            N('end1'): 'Two washtubs', N('pesh1'): 'The worse fire nobody knows', N('new1'): 'What grew from the ashes', N('last1'): 'The verdict'}
R = K.R
SPOT = [(-760 + 380 * k) for k in range(5)]
NAMES = ['THE COW', 'THE CITY', 'THE ALARM', 'THE WIND', 'THE ROOF']


# --- time and words ------------------------------------------------------------------
def at(f, key, share=0.):
    """The moment a share of a line has been spoken, so pictures stay with the words at any reading speed."""
    a, b = f.q[N(key)]
    return a + share * (b - a)


def part(f, key, share, span=.3):
    return ss((f.t - at(f, key, share)) / span)


def big(f, key, text, colour=GOLD, size=150, sub=None, share=0., y=205, until=None, back=False):
    i = N(key)
    f.big(i, text, y, size, colour, sub, at(f, key, share) - f.q[i][0] + .05, None if until is None else N(until), back)


def stand(f, cx, z, y=885, g=0.):
    """Point the camera so that the ground (height g) lies y pixels down the screen, above the captions."""
    f.view(cx, g + (y - 560) / z, z, 560)


def on(f, *keys):
    return f.i in [N(k) for k in keys]


def stamp(f, text, x, y, size, colour=RED, turn=-9, k=1.):
    """A rubber stamp, in screen pixels."""
    if k <= 0:
        return
    s, c = f.s, f.s.c
    size = size * (1 + .9 * (1 - eo(k)))
    w = s.width(text, size)
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    for col_, lw in (((.05, .03, .03), size * .17), (colour, size * .09)):
        c.rectangle(-w / 2 - size * .32, -size * .72, w + size * .64, size * 1.42)
        c.set_source_rgba(*col_, .95 * min(1, k * 2))
        c.set_line_width(lw)
        c.stroke()
    s.text(text, 0, size * .38, size, colour, min(1, k * 2), outline=.10, shadow=False)
    c.restore()


def note(p, x, y, s=1., colour='#ffe7a8', a=1.):
    p.disc(x, y, .32 * s, colour, a, squash=.8)
    p.line([(x + .28 * s, y), (x + .28 * s, y + 1.3 * s), (x + .8 * s, y + 1.05 * s)], colour, .12 * s, a)


def inferno(f, x0=-300, n=3, seed=1, high=58, kind='hot', front=True, back=True, a=1., sky=True, size=9., smoke=True):
    """A burning street in two rows."""
    if sky:
        f.sky(K.HOT, .25)
        K.ground(f, kind)
    wide = 240 * n
    if back:
        K.street(f, 'blaze', x0 - 40, n, seed + 1, 0, 1.18, tone=(.42, .26, .26))
        K.flames(f, x0, x0 + wide, 16, high * 1.15, .75 * a, seed + 3, size * 1.1)
    if front:
        K.street(f, 'blaze', x0, n, seed)
        K.flames(f, x0, x0 + wide, 5, high, a, seed, size)
    if smoke:
        K.smoke(f, x0, x0 + wide, high * .8, 130, .30, seed, 30, 30)


# --- the line-up -------------------------------------------------------------------------
def suspect(f, k, t, hidden=False):
    """One suspect on its own mark. World units are pixels here."""
    x, y = SPOT[k], -235
    with f.world() as p:
        p.disc(x, y - 4, 165, '#000000', .35, squash=.12)
        if k == 0:
            K.cow(p, x - 8, y, 37, t=t, nod=5 * math.sin(t * 1.3))
        elif k == 1:
            with p.at(x, y, 0, 11):
                K.house(p, -11.5, 23, 2, 'skin', 11, tone='#b98a5a')
        elif k == 2:
            K.alarmbox(p, x, y + 130, 112, crank=t * .6, post=1.16)
        elif k == 4 and not hidden:
            with p.at(x - 142, y + 20, 0, 2.0):
                p.c.translate(0, 6)
                K.pumphouse(p, True, 0.)
                K.timber_roof(p, True)
        elif k == 4:
            q = [(x - 140, y)] + [(x - 128 + 256 * u, y + 250 + 26 * math.sin(u * 9 + .5) - 120 * abs(u - .5) ** 1.6) for u in np.linspace(0, 1, 24)] + [(x + 140, y)]
            p.poly(q, '#8c8f9c', edge=INK, ew=5)
            for u in np.linspace(.08, .92, 9):
                p.line([(x - 128 + 256 * u, y + 235 - 110 * abs(u - .5) ** 1.5), (x - 138 + 276 * u + 8 * math.sin(u * 30), y)], '#6a6d7c', 7, .8)
    if k == 3:
        K.devil(f, x - 26, y, 350, t, .95, .24)
    if k == 4 and hidden:
        f.label('?', x, y + 74, 190, GOLD)


def lineup(f, zoom=None, lit=(1, 1, 1, 1, 1), hidden=True, k=1., look=None):
    """A police line-up. zoom is the number of the suspect the camera goes to. A suspect is either in the dark or under its lamp."""
    names = zoom is None
    if look:
        stand(f, look[0], look[1], 790, -235)
    elif zoom is None:
        f.view(0, -35, 1.0, 560)
    else:
        z = mix(1.2, 1.72, k)
        stand(f, mix(SPOT[zoom] * .55, SPOT[zoom] * .96, k), z, mix(800, 885, k), -235)
    f.sky([(-900, '#0c0f1a'), (-236, '#151a2a'), (-235, '#323b55'), (200, '#3d4864'), (620, '#232a40')])
    with f.world() as p:
        for n in range(9):
            y = -235 + 92 * n
            p.line([(-1400, y), (1400, y)], '#8c98b4', 2.5, .45)
    for n in range(5):
        if lit[n] <= .5:
            suspect(f, n, f.t, hidden and n == 4)
    f.veil('#04060d', .80 if min(lit) <= .5 else 0.)
    with f.world() as p:
        for n in range(5):
            if lit[n] > .5:
                x = SPOT[n]
                p.poly([(x - 26, 760), (x + 26, 760), (x + 185, -235), (x - 185, -235)], '#fff2c4', .17)
                p.disc(x, -238, 185, '#fff2c4', .30, squash=.13)
    for n in range(5):
        if lit[n] > .5:
            suspect(f, n, f.t, hidden and n == 4)
    if names:
        for n in range(5):
            if lit[n] > .5 and 110 < f.px(SPOT[n], 0)[0] < W - 110:
                f.label(f'{n + 1}', SPOT[n], -235, 62, GOLD, dy=74 if not look else 68)
                f.label('?' if hidden and n == 4 else NAMES[n], SPOT[n], -235, 46, WHITE, dy=128 if not look else 116)


# --- chapter 1: the house and the cow ----------------------------------------------------
def s_open(f, i0):
    i = f.i
    if i == N('open1'):
        u = f.t / 4.4
        stand(f, mix(25, 30, u), mix(22, 18.5, eo(u)), 880)
        f.sky(K.HOT, .2)
        K.ground(f, 'hot')
        K.street(f, 'blaze', -130, 2, 2, 0, 1.45, tone=(.55, .34, .3))
        K.flames(f, -60, 130, 8, 52, 1., 5, 9, 1.5)
        K.smoke(f, -50, 120, 36, 60, .30, 3, 22, 15, drift=40)
        f.art(K.place('burned'), 0, 0, tone=(1, .86, .78))
        K.flames(f, 62, 94, 0, 30, .9, 9, 6, 1.6)
        with f.world() as p:
            p.lamp(24, 12, 42, (1, .5, .2), .16)
        f.bloom(.5, 175)
        K.embers(f, 90, 1.3, top=44, size=3.2)
        big(f, 'open1', 'THIS HOUSE SURVIVED', WHITE, 150, share=-.15, y=185)
        f.arrow((24, 34), (24, 20), GOLD, 20, part(f, 'open1', .55))
    elif i == N('open2'):
        cut = at(f, 'open2', .56)
        if f.t < cut:
            u = f.since(i0 + 1)
            stand(f, mix(20, 70, u / 3), mix(10, 7, eo(u / 2.6)), 880)
            inferno(f, -240, 3, 1, 78, size=11)
            f.bloom(.5, 170)
            K.embers(f, 110, 1.2, top=110)
            f.hud('BUILDINGS GONE', f'{int(17500 * eo(u / 2.1)):,}', colour=RED)
        else:
            u = f.t - cut
            stand(f, mix(36, 30, eo(u / 2)), mix(14, 21, eo(u / 1.6)), 870)
            ash(f)
            big(f, 'open2', 'STILL STANDING', GREEN, 150, share=.70)
            f.veil('#fff0d0', .8 * (1 - u / .25))
    elif i == N('open3'):
        kick = part(f, 'open3', .74, .22)
        milking(f, kick, at(f, 'open3', .74), kate=False)
        big(f, 'open3', 'THE COW', WHITE, 150, share=.42)
    elif i == N('open4'):
        u = f.since(i)
        f.view(0, 30, 1.0, 560)
        f.sky([(-900, '#171b2a'), (-231, '#171b2a'), (-230, '#4a5673'), (600, '#2c3450')])
        with f.world() as p:
            for n in range(9):
                p.line([(-1000, -230 + 92 * n), (1000, -230 + 92 * n)], '#9aa6c2', 2.5, .6)
            p.disc(0, -232, 380, '#000000', .3, squash=.10)
            K.cow(p, -20, -230, 82, t=f.t, nod=-6 + 3 * math.sin(f.t * 2))
            p.line([(150, 160), (70, 20)], '#2a211c', 5)
            p.line([(240, 160), (270, 20)], '#2a211c', 5)
            p.box(40, -90, 300, 28, '#1c1f28', edge='#e8e2d0', ew=5)
        f.label('MRS O\'LEARY\'S COW', 170, -6, 30, WHITE, dy=2)
        f.label('1871', 170, -66, 62, GOLD)
        k = part(f, 'open4', .76, .28)
        if k > 0:                                               # she is framed
            s = mix(2.2, 1., eo(k))
            with f.world() as p:
                for w, tone in ((74, INK), (62, '#9a6a1e'), (44, '#ffcc4a'), (20, '#c98f2a')):
                    p.box(-440 * s, -262 * s, 440 * s, 330 * s, None, k, edge=tone, ew=w)
            big(f, 'open4', 'FRAMED', GOLD, 170, share=.78, y=175)
    else:
        u = [part(f, 'open5', .50 + .09 * n, .18) for n in range(5)]
        lineup(f, None, [.16 + .84 * v for v in u])
        big(f, 'open5', 'WHO DID IT?', WHITE, 150, share=.0)


def ash(f, sky=K.ASH, back=True, kind='burned', wet=0.):
    """The morning after: the cottage whole, everything behind it gone."""
    f.sky(sky, 0)
    K.ground(f, 'ash')
    if back:
        K.street(f, 'ruin', -250, 2, 5, 0, 1.3, tone=(.72, .70, .70))
    K.smoke(f, 50, 170, 4, 50, .22, 4, 16, 11, '#5a5654', 30)
    f.art(K.place(kind), 0, 0)
    K.smoke(f, 66, 88, 2, 30, .35, 8, 10, 5, '#6a6664', 18)


def milking(f, kick, t0, kate=True, lit=True):
    """Close in the barn. The lantern tips over at t0."""
    u = max(0., f.t - t0 - .08)
    stand(f, 0, 92 if kate else 98, 890)
    f.shake(3 * max(0, 1 - u * 3) * (u > 0))
    K.stall(f)
    lx, ly = mix(-4.5, -7.2, eo(u / .5)), .5 * 9 * max(0, u * (.5 - u)) if u < .5 else 0
    with f.world() as p:
        p.lamp(-4.6, 2, 15, (1, .74, .36), .55)
        K.cow(p, 0, 0, 1.15, kick=kick * (1 - .6 * ss((u - .3) / .4)), t=f.t, nod=4 * math.sin(f.t))
        if kate:
            K.stool(p, -5.6, 0)
            K.folk(p, -5.55, -.75, 5.4, 'kate', arm=(62, 18), arm2=(54, 22), leg=(72, -70), leg2=(64, -66), lean=12)
            p.poly([(-3.0, 0), (-2.0, 0), (-1.8, 1.25), (-3.2, 1.25)], '#a9b2bd', edge=INK, ew=.07)
            p.disc(-2.5, 1.25, .7, '#f6f2e8', edge=INK, ew=.05, squash=.2)
        K.lantern(p, lx, ly, 1.0, 1, -88 * eo(u / .4))
    if u > .35:
        f.fire(lx - .3, 0, 26, 3.4 * eo((u - .35) / 1.2), 1.6 + 2.2 * eo((u - .35) / 1.4), 1.0, 1, 4)
        f.fire(lx - 1, 0, 18, 1.6, 4 * eo((u - .35) / 1.4), .8, 1, 6)
    f.bloom(.6, 165)


def s_cow(f, i0):
    i, c = f.i, N
    t = f.t
    if i == c('cow1'):
        lineup(f, 0, (1, .12, .12, .12, .12), k=f.k(i, 0, 1.2))
        big(f, 'cow1', 'SUSPECT 1', GOLD, 160, 'THE COW')
    elif i == c('cow2'):
        u = f.since(i)
        stand(f, mix(36, 40, eo(u / 5)), mix(15, 18.6, eo(u / 4)), 880)
        f.sky(K.CALM, 1)
        K.ground(f)
        K.street(f, 'skin', -200, 2, 3, 0, 1.15, tone=(.34, .38, .58))
        f.art(K.place('night'), 0, 0, tone=(.80, .82, .95))
        with f.world() as p:
            K.streetlamp(p, -6, 1.5)
            for x in (5.5, 16.5):
                p.lamp(x, 6, 9, (1, .8, .45), .35)
        f.bloom(.5, 165)
        f.hud('OCTOBER 8, 1871', '9 PM', 'SUNDAY NIGHT')
        f.tag('THE COTTAGE', 23, 23.5, WHITE, part(f, 'cow2', .62), 46, 'c')
        f.tag('THE BARN', 76, 25, GOLD, part(f, 'cow2', .80), 46, 'c')
    elif i in (c('cow3'), c('cow4')):
        front = i == c('cow3')
        u = f.since(c('cow3'))
        x, z = f.track([(c('cow3'), (11, 52)), (c('cow4'), (35, 52))], 1.1)[:2]
        stand(f, x, z, 905)
        f.sky(K.CALM, 1)
        K.ground(f)
        f.art(K.place('both'), 0, 0)
        with f.world() as p:
            p.lamp(12, 9.5, 13, (1, .84, .5), .6)
            p.line([(12, 12.2), (12, 10.4)], '#2a1c14', .1)
            p.disc(12, 10.1, .42, '#fff0c0', edge=INK, ew=.06)
            beat = math.sin(t * 7)
            K.folk(p, 4.0, 1.95, 5.5, 'work', arm=(70, 62), arm2=(72 + 12 * beat, 30), leg=(8, -4), hair=3)      # the fiddler
            p.disc(5.25, 6.0, .42, '#9a5526', edge=INK, ew=.06, squash=.7)
            p.line([(5.3, 6.0), (6.3, 6.35)], '#4a2812', .13)
            p.line([(4.9 + .3 * beat, 6.9), (6.0 + .3 * beat, 5.4)], '#f0e6d0', .06)
            for n, (q, w, w2) in enumerate(((9.6, 'shirt', 'green'), (15.6, 'blue', 'plum'))):
                s = .5 * math.sin(t * 3.5 + n * 2)
                hop = .22 * abs(math.sin(t * 7 + n))
                K.folk(p, q - .9 + s, 1.95 + hop, 5.6, w, arm=(78, 10), arm2=(60, 20), skin=n, hair=n, leg=(14 * beat, -8), leg2=(-14 * beat, -8))
                K.folk(p, q + 1.3 + s, 1.95 + hop, 5.3, w2, face=-1, arm=(78, 10), arm2=(60, 20), skin=0, hair=4 - n, sway=beat)
            p.box(19.2, 1.95, 22.4, 4.3, '#7a5030', edge=INK, ew=.08)
            for q in (19.8, 20.7, 21.6):
                p.box(q, 4.3, q + .45, 5.0, '#e9dfc8', edge=INK, ew=.05)
            for n in range(5):
                v = (t * .35 + n / 5) % 1
                note(p, 6 + 13 * ((n * .37) % 1) + math.sin(v * 9) * .4, 6.8 + 4.2 * v, .8, a=math.sin(math.pi * v))
            p.box(REAR0 + .8, 1.95, 45.2, 10.5, '#0a1030', .42)                 # the back is dark
            K.bed(p, 25.3, 1.95, 6.2, 2, t=t)
            K.bed(p, 32.3, 1.95, 5.6, 3, blanket='#8a6a5a', t=t)
            K.bed(p, 38.9, 1.95, 5.6, 2, blanket='#6a8a6a', t=t)
            p.box(28.6, 7.1, 31.4, 9.8, '#16204a', edge='#a27a4c', ew=.22)
            p.disc(30.6, 9.0, .42, '#f3eed8')
        f.bloom(.45, 175)
        if not front:
            for n in range(3):
                v = (t * .38 + n / 3) % 1
                for q in (26.9, 33.9, 40.5):
                    f.label('Z', q + 1.5 * v, 4.6 + 3 * v, 26 + 26 * v, SKY, (1 - v) * .8)
        big(f, 'cow3', 'IN FRONT: A PARTY', GOLD, 120, share=.45)
        big(f, 'cow4', 'IN THE BACK: ASLEEP', SKY, 120, share=.35)
    elif i in (c('cow5'), c('cow6')):
        y, z = f.track([(c('cow5'), (900, 50)), (c('cow6'), (1390, 64))], .9)[:2]
        stand(f, 76, z, y)
        f.sky(K.CALM, 1)
        K.ground(f)
        with f.world() as p:
            K.fence(p, 47, 65)
            K.barn(p, True)
            p.lamp(76, 7, 15, (1, .78, .42), .42)
            K.horse(p, 74.6, 1.6, .98, 1, harness=False)
            K.herd(p, t)
            K.cow(p, 79.6, .15, .48, -1, '#d9a070', '#a86a40', calf=True, horns=False, t=t)
        f.bloom(.4, 180)
        if i == c('cow5'):
            for n, (x, h) in enumerate(((69.4, 4.1), (78.0, 5.5), (83.9, 4.7), (74.0, 3.1), (80.6, 3.3))):
                k = part(f, 'cow5', .70 + .05 * n, .15)
                f.label(str(n + 1), x, h, 74, GOLD, k, dy=26)
            big(f, 'cow5', '5 COWS', GOLD, 130, share=.72, y=150)
        else:
            big(f, 'cow6', '2 TONS OF HAY', GOLD, 150, share=.10, y=170)
    elif i == c('cow7'):
        kick = part(f, 'cow7', .74, .22)
        milking(f, kick, at(f, 'cow7', .74))
        f.veil('#7a4a1a', .22)
        f.hud('THE LEGEND', '?')
    elif i == c('cow8'):
        f.view(0, 0, 10, 560)
        desk(f)
        u = f.since(i)
        with f.world() as p:
            with p.at(0, mix(-90, -7, eo(u / .5)), mix(14, -3, eo(u / .6)), 1):
                K.sheetpaper(p, 0, 0, 74, 98, 0, 20, head=.52)
                p.box(-30, 9, 30, 32, '#d9cba4', edge=INK, ew=.5)
                K.cow(p, -4, 11, 3.4, kick=1, tone='#efe5c9', spot='#4a443a', line=.2)
                K.lantern(p, -21, 13, 3, 0, 60)
                p.line([(-33, 47.3), (33, 47.3)], INK, .5)
                p.line([(-33, 35.6), (33, 35.6)], INK, .5)
        sx, sy = f.px(1.4, mix(-90, 31.2, eo(u / .5)))
        f.s.text('THE GREAT FIRE', sx, sy, 92, (.10, .08, .06), outline=0, shadow=False, fit=620)
        stamp(f, 'NO PROOF', 1240, 640, 150, RED, -10, part(f, 'cow8', .62, .2))
    elif i == c('cow9'):
        u = f.since(i)
        stand(f, 0, 21, 900, -1.4)
        f.sky([(-20, '#3a2a1e'), (0, '#6a4e36'), (44, '#8f6e4c')])
        with f.world() as p:
            for x in (-36, -18, 0, 18, 36):
                p.box(x - 4, 22, x + 4, 42, '#bcd3de', edge='#4a3424', ew=.7)
                p.line([(x, 22), (x, 42)], '#4a3424', .5)
            p.box(-60, -30, 60, 0, '#3a2a1e')
            shown = int(50 * eo(f.t and (f.t - at(f, 'cow9', .40)) / 1.3)) if f.t > at(f, 'cow9', .40) else 0
            for r_ in range(4, -1, -1):                       # fifty witnesses on five benches
                for n in range(10):
                    if r_ * 10 + n < shown:
                        x, y = -41 + 6.1 * n + 1.5 * r_, 1.2 + 3.0 * r_
                        wear = ('shirt', 'dress', 'coat', 'green', 'work', 'plum', 'blue', 'gent')[(n * 3 + r_ * 5) % 8]
                        K.folk(p, x, y, 6.4, wear, skin=(n + r_) % 4 if (n + r_) % 5 else 2, hair=(n * r_) % 5, hat='' if wear in ('coat', 'gent', 'shirt') else None, arm=(30, 50), nod=4 * math.sin(f.t * 2 + n))
                p.box(-45 + 1.5 * r_, 3.0 * r_ - 1.4, 22 + 1.5 * r_, 3.0 * r_ + 2.8, K.tint('#7a5030', .8 + .07 * (4 - r_)), edge=INK, ew=.14)
            p.box(30, 0, 47, 7.4, '#5a3a24', edge=INK, ew=.2)
            p.box(28.6, 7.4, 48, 8.4, '#8a5f36', edge=INK, ew=.16)
            for n in range(2):
                K.folk(p, 35 + n * 7, 5, 6.8, 'gent', face=-1, hat='', arm=(60, 40), hair=4)
            p.box(-60, -30, 60, -1.4, '#2a1d14')
        if shown:
            f.hud('WITNESSES', str(shown), colour=GOLD)
        big(f, 'cow9', '9 DAYS', WHITE, 150, share=.80)
    elif i == c('cow10'):
        f.view(0, 0, 10, 560)
        desk(f)
        with f.world() as p:
            K.sheetpaper(p, 0, -4, 92, 104, 2, 22, head=.2)
            K.quill(p, 52, -14, 1.2)
        stamp(f, 'UNABLE TO DETERMINE', 960, 590, 128, RED, -7, part(f, 'cow10', .42, .2))
        big(f, 'cow10', 'THE VERDICT', WHITE, 130, y=170)
    elif i == c('cow11'):
        stand(f, 1.2, 68, 905)
        f.sky([(-20, '#241a14'), (0, '#3c2c20'), (16, '#4f3a2a')])
        with f.world() as p:
            p.box(-24, -20, 24, 0, '#2a1d14')
            for x in range(-4, 5):
                p.line([(x * 4, 0), (x * 4, 18)], '#3a2a1e', .1)
            p.lamp(0, 10, 15, (1, .84, .5), .62)
            p.line([(0, 18), (0, 12.2)], '#15100c', .12)
            p.poly([(-1.7, 11.2), (1.7, 11.2), (.7, 12.4), (-.7, 12.4)], '#3f7a5a', edge=INK, ew=.1)
            K.folk(p, -4.9, 0, 6.2, 'coat', arm=(62, 34), arm2=(40, 60), nod=8 + 4 * math.sin(f.t * 5), hair=1)
            K.folk(p, .4, .5, 6.1, 'sleeve', arm=(40, 62 + 6 * math.sin(f.t * 11)), arm2=(-30, 90), face=1, nod=14, hair=0)
            K.folk(p, 5.6, 0, 6.2, 'gent', face=-1, hat='bowler', arm=(70, 40), arm2=(30, 60), nod=6 * math.sin(f.t * 5 + 1), hair=3)
            p.box(-5.2, 0, -4.6, 2.9, '#5a3a24', edge=INK, ew=.07)
            p.box(4.6, 0, 5.2, 2.9, '#5a3a24', edge=INK, ew=.07)
            p.box(-6.2, 2.8, 6.2, 3.3, '#8a5f36', edge=INK, ew=.08)
            k = part(f, 'cow11', .58, .4)
            if k > 0:                                           # what they are thinking up
                for x, y, r_ in ((7.0, 6.9, .22), (7.8, 7.5, .34), (8.9, 8.2, .5)):
                    p.disc(x, y, r_ * k, '#f4efe2', edge=INK, ew=.05)
                p.disc(11.3, 9.9, 2.9 * k, '#f4efe2', edge=INK, ew=.1, squash=.62)
                K.cow(p, 11.1, 8.65, .5 * k, kick=.5 + .5 * math.sin(f.t * 8), line=.2)
        f.bloom(.4, 180)
        big(f, 'cow11', 'MADE UP?', GOLD, 150, share=.66, y=190)
    elif i == c('cow12'):
        stand(f, 0, 82, 900)
        f.sky([(-20, '#1f3a5f'), (0, '#3a6ea0'), (16, '#7fb0d6')])
        k = part(f, 'cow12', .52, .3)
        with f.world() as p:
            for n in range(24):
                a = n * 2 * math.pi / 24 + f.t * .12
                p.poly([(0, 5), (30 * math.cos(a), 5 + 30 * math.sin(a)), (30 * math.cos(a + .13), 5 + 30 * math.sin(a + .13))], '#ffffff', .12)
            p.box(-20, -20, 20, 0, '#274a6c')
            p.box(-7.4, 0, 6.6, 1.5, '#c9bda5', edge=INK, ew=.1)
            K.cow(p, .6, 1.5, 1.05, t=f.t, nod=-5 + 4 * math.sin(f.t * 2))
            K.folk(p, -5.4, 1.5, 5.5, 'kate', arm=(60 + 10 * math.sin(f.t * 4), 40), nod=-3)
            if k > 0:
                p.disc(1.0, 4.9, 1.15 * k, '#2f9a52', edge=INK, ew=.1)
                p.line([(.45, 4.9), (.85, 4.45), (1.6, 5.4)], '#ffffff', .24 * k)
                for n, (a, b, c_, d) in enumerate(R[:90]):
                    y = 13 - ((b + f.t * .22 * (.6 + c_)) % 1) * 14
                    with p.at(-12.5 + 25 * a + .4 * math.sin(f.t * 3 + d * 9), y, 300 * f.t * (d - .5)):
                        p.box(-.14, -.07, .14, .07, ('#ffcc38', '#ff5c47', '#73dbff', '#73ff9e')[n % 4], k)
        f.hud('CITY COUNCIL', '1997')
        big(f, 'cow12', 'CLEARED', GREEN, 170, share=.52)
    elif i == c('cow13'):
        f.view(0, 4.6, 92, 640)
        K.stall(f)
        f.veil('#03040a', .66)
        sw = 5 * math.sin(f.t * 1.5)
        with f.world() as p:
            p.line([(0, 10.6), (.5 * math.sin(f.t * 1.5), 5.6)], '#2a211a', .07)
            K.lantern(p, .5 * math.sin(f.t * 1.5), 3.7, 1.5, 1, sw)
        f.bloom(.6, 160)
        for n, x in enumerate((-6, 6)):
            f.label('?', x, 3.4, 300, GOLD, part(f, 'cow13', .35 + .15 * n) * (.75 + .25 * math.sin(f.t * 3 + n)))
        big(f, 'cow13', 'NOBODY KNOWS', WHITE, 150, share=.30)
    else:
        last = i == c('cow15')
        cx, cy, z = f.track([(c('cow14'), (-26, 0, 6.2)), (c('cow15'), (-30, -48, 13))], 1.6)
        f.view(cx, cy, z, 560)
        f.art(K.chart())
        f.veil('#0a1230', .46)
        if last:
            K.burn(f, mix(0, 120, f.since(i, .8) / 3.4))
        n_, lit = 20, 0
        spots = [(-30 - 60 * a + 50 * b, -84 + 190 * c_) for a, b, c_, _ in R[30:30 + n_]]
        for n, (x, y) in enumerate(spots):
            u = f.t - at(f, 'cow14', .30 + .034 * n)
            if u > 0:
                lit += 1
                k = ss(u / .2) * (1 - ss((u - .9) / .5))
                if k > 0:
                    f.fire(x, y - 1, 14, 7 * k, 4, 2.4, k, n, 1.4)
                    with f.world() as p:
                        p.lamp(x, y + 1, 9, (1, .5, .15), .6 * k)
                elif not last:
                    with f.world() as p:
                        p.disc(x, y, 1.5, '#1b1512', edge='#6a5a4a', ew=.4)
        if not last:
            f.hud('FIRES THAT WEEK', f'{lit}' if lit < 20 else 'ABOUT 20')
        else:
            x, y = K.PLACE['barn']
            f.fire(x, y, 30, 9, 5, 2.4, 1, 3)
            f.bloom(.4, 180)
            f.tag("O'LEARY'S BARN", x - 5, y + 1, WHITE, f.k(i, .8, .3), 46, 'r')
            big(f, 'cow15', 'WHY THIS ONE?', RED, 160, share=.55)


REAR0 = 24


def desk(f):
    """A dark wooden table top seen from above."""
    f.sky([(-60, '#2c1c12'), (60, '#4a3222')])
    with f.world() as p:
        for y in np.arange(-60, 60, 11):
            p.line([(-100, y), (100, y)], '#20140c', .5)
        for a, b, c_, d in R[:60]:
            p.line([(-100 + 200 * a, -56 + 112 * b), (-100 + 200 * a + 14 + 20 * c_, -56 + 112 * b + .6 * d)], '#5f432e', .25, .6)
        p.lamp(0, 6, 95, (1, .85, .6), .22)


# --- chapter 2: a city of wood -------------------------------------------------------------
def studs(f, hot=None, up=None):
    """The front wall of a house without its boards: the hollow gaps run from the ground to the roof."""
    x0, x1, top = -13., 13., 20.5
    gaps = [(x0 + .5 + k * 1.95, x0 + .5 + (k + 1) * 1.95) for k in range(13)]
    with f.world() as p:
        for q in np.arange(x0 + .4, x1, 4.1):
            p.box(q, 0, q + .8, 1.6, '#3a2c20')
        p.poly([(x0, 1.6), (x1, 1.6), (x1, top), (0, top + 9.5), (x0, top)], '#1a100a')
        if hot:
            for k, (a, b) in enumerate(gaps):
                u = cl(hot * 1.5 - abs(k - 6) * .07)
                if u > 0:
                    p.box(a, 1.7, b, mix(1.7, top, u), p.shade(0, 1.7, 0, mix(1.8, top, u), [(0, '#fff3b0'), (.5, '#ffad2e'), (1, '#e8521a', .15)]))
    if hot:
        for k, (a, b) in enumerate(gaps):
            u = cl(hot * 1.5 - abs(k - 6) * .07)
            if u > 0:
                f.fire((a + b) / 2, 1.7, 16, (top + 2) * u, 1.2, 1.7, .95, k, 2.2)
    with f.world() as p:
        for k in range(14):
            x = x0 + .5 + k * 1.95
            p.box(x - .22, 1.6, x + .22, top, '#c99a62', edge=INK, ew=.07)
        for y in (11.2,):
            p.box(x0, y - .3, x1, y - .05, '#a27a4c', .5)
        p.box(x0 - .2, 1.3, x1 + .2, 1.9, '#a27a4c', edge=INK, ew=.1)
        p.box(x0 - .2, top - .2, x1 + .2, top + .4, '#a27a4c', .9 if not hot else .5, edge=INK, ew=.1)
        for k in range(-6, 7):
            x = k * 1.95
            p.line([(x, top + .3), (x, top + 9.2 * (1 - abs(x) / 13))], '#c99a62', .34)
        p.line([(x0 - 1.4, top - .8), (0, top + 10.4), (x1 + 1.4, top - .8)], INK, 1.5)
        p.line([(x0 - 1.4, top - .8), (0, top + 10.4), (x1 + 1.4, top - .8)], '#6a543c', 1.05)


@functools.lru_cache(None)
def villa(kind):
    return Art(-2, 0, 28, 34, 30, lambda p: K.house(p, 0, 26, 2, kind, 21, tone='#a98a5e'))


def s_wood(f, i0):
    i, c, t = f.i, N, f.t
    u = f.since(i)
    if i == c('wood1'):
        lineup(f, 1, (.1, 1, .1, .1, .1), k=f.k(i, 0, 1.2))
        big(f, 'wood1', 'SUSPECT 2', GOLD, 160, 'THE CITY')
    elif i == c('wood1b'):
        g = part(f, 'wood1b', .46, 1.9)
        stand(f, 30, mix(11.6 + .55 * min(u, 3), 6.2, g), 880)
        f.sky(K.NOON, 0)
        K.ground(f, 'dry')
        with f.world() as p:                                    # 1833: a few cabins on the prairie
            for x, s_ in ((-26, 5), (2, 9), (34, 13), (64, 17)):
                K.house(p, x, 15, 1, 'skin', s_, tone='#8a6a48')
            for n in range(6):
                K.folk(p, -34 + 21 * n, 0, 5.6, ('shirt', 'dress', 'blue', 'green', 'work', 'plum')[n], face=1 if n % 2 else -1, arm=(20, 30))
        if g > 0:
            lim = mix(-190, 330, g)
            for n in range(3):
                x = -210 + 190 * n
                f.art(K.downtown('skin', 2 + n, lit=.1), x, 0, scale=.72, tone=(.86, .84, .82), keep=(None, (lim - x) / .72))
            for n in range(3):
                x = -200 + 240 * n
                f.art(K.row('skin', 1 + n), x, 0, keep=(None, lim - x))
            with f.world() as p:
                K.crowd(p, -150, 200, -.4, int(60 * g), t, .5, 1, 4, speed=5, load=.1)
        n = 200 * (300000 / 200) ** g
        f.hud('PEOPLE', f'{int(round(n, -2)):,}' if n > 1000 else f'{int(n)}', '1833' if g < .5 else '1871')
    elif i == c('wood1c'):
        stand(f, 0, 27, 885)
        f.sky(K.NOON, 0)
        K.ground(f, 'dry')
        K.street(f, 'skin', -250, 2, 8, 0, 1.1, tone=(.8, .8, .8))
        studs(f)
        with f.world() as p:
            for n, (x, y, fc) in enumerate(((-16.4, 0, 1), (-6, 11.1, 1), (5.4, 11.1, -1), (16.8, 0, -1))):
                a = math.sin(t * 13 + n * 2)
                K.folk(p, x, y, 5.9, ('work', 'shirt', 'blue', 'shirt')[n], face=fc, arm=(95 + 30 * a, 30), arm2=(70, 30), skin=n % 2, hair=n,
                       hold=lambda q: (q.line([(0, 0), (.02, .17)], '#8a6642', .03), q.box(-.06, .15, .09, .21, '#5a626c', edge=INK, ew=.012)))
            k = (t * .7) % 1
            p.box(-11, 21 + 2 * k, 11, 21.5 + 2 * k, '#d9b27c', .0)
        big(f, 'wood1c', 'BUILT FAST', GOLD, 160, share=.25)
    elif i == c('wood2'):
        stand(f, mix(96, 126, eo(u / 4)), 7.4, 880)
        f.sky(K.DUSK, .2)
        K.ground(f, 'dry')
        K.street(f, 'skin', -80, 2, 4, 0, 1.3, tone=(.42, .36, .44))
        k = part(f, 'wood2', .22, .5)
        x = 0.
        with f.world() as p:
            for n in range(9):                                   # two of every three are wood
                wood = n % 3 != 2
                w = 24 if wood else 30
                if wood:
                    K.house(p, x, w, 1 + n % 2, 'skin', 40 + n, tone=('#a98a5e', '#b08a5e', '#a5744c')[n % 3])
                    if k > 0:
                        h = 1.6 + 9.2 * (1 + n % 2)
                        p.poly([(x, 1.6), (x + w, 1.6), (x + w, h), (x + w / 2, h + w * .42), (x, h)], GOLD, .42 * k, edge=GOLD, ew=.7)
                else:
                    K.palace(p, x, w, 2, 'skin', 50 + n)
                    p.box(x, 0, x + w, 34, '#3a4258', .50 * k)
                x += w + 4
        big(f, 'wood2', 'MORE THAN 2/3 WOOD', GOLD, 150, share=.30)
    elif i == c('wood3'):
        stand(f, mix(-6, 4, eo(u / 4.5)), 46, 636)
        f.sky(K.DUSK, .1)
        K.ground(f, 'dry', -1.3)
        f.art(K.row('skin', 2), -60, 0, scale=1.)
        with f.world() as p:
            p.box(-60, -1.3, -6, 0, '#4a3828')
            K.walk(p, -60, -5, 0, 1.7, '#b98a54')
            for n, x in enumerate(np.arange(-4.6, 40, .78)):      # blocks of pine, standing on end
                p.box(x, -1.25, x + .7, .0, K.tint('#b5824a', .82 + .3 * R[n % 300][0]), edge=INK, ew=.05)
                for y in (-.9, -.5):
                    p.line([(x + .08, y), (x + .62, y + .05)], '#7c5730', .035)
            p.box(-60, -2.2, 40, -1.25, '#8a6a42', edge=INK, ew=.05)
            K.crowd(p, -26, -5.5, 1.75, 6, t, .45, 1, 11, load=.1, speed=2)
            x = -14 + 5.5 * u
            K.horse(p, x + 13, 0, 1.05, 1, run=.35, t=t * .6)
            p.line([(x + 15, 3.9), (x + 2, 3.0)], '#6a4a2c', .2)
            p.box(x - 5, 2.6, x + 5, 4.6, '#7c3a2a', edge=INK, ew=.1)
            K.folk(p, x + 2.4, 3.5, 5.2, 'gent', leg=(70, -66), leg2=(64, -60), arm=(64, 20))
            for q in (x - 3, x + 3.4):
                K.wheel(p, q, 1.7, 1.7, -t * 2.4, '#b08a5e')
        ka, kb = part(f, 'wood3', .18), part(f, 'wood3', .62)
        f.arrow((-10.5, -3.9), (-10.5, -.1), GOLD, 14, ka)
        f.label('WOODEN SIDEWALK', -10.5, -3.9, 64, GOLD, ka, dy=62)
        f.arrow((12.5, -3.9), (12.5, -2.3), GOLD, 14, kb)
        f.label('WOODEN STREET', 12.5, -3.9, 64, GOLD, kb, dy=62)
    elif i == c('wood4'):
        stand(f, mix(0, -3.5, eo(u / 3.5)), mix(24, 27, eo(u / 3.5)), 880)
        f.sky(K.DUSK, .2)
        K.ground(f, 'dry')
        K.street(f, 'skin', -260, 2, 9, 0, 1.1, tone=(.5, .42, .48))
        peel = part(f, 'wood4', .12, 1.0)
        f.art(villa('inside'), -13, 0)
        if peel < 1:
            f.art(villa('skin'), -13, 0, keep=(None, mix(28, -2, peel)))
        f.bloom(.3, 185)
        k = part(f, 'wood4', .64)
        with f.world() as p:
            for x in (-12.55, 12.55):
                p.line([(x, 1.8), (x, 20)], GOLD, .7 * k, .75 * k)
        f.arrow((-23, 14), (-13.4, 12), GOLD, 18, k)
        f.label('HOLLOW', -23.5, 14, 110, GOLD, k, align='c', dy=-26)
    elif i in (c('wood5'), c('wood6')):
        hot = ss((f.t - f.q[c('wood6')][0] + .1) / 1.5) if i == c('wood6') else 0
        stand(f, 0, mix(27, 29, f.k(c('wood5'), 0, 5)), 890)
        f.sky(K.DUSK if not hot else K.HOT, .2)
        K.ground(f, 'dry' if not hot else 'hot')
        K.street(f, 'skin', -260, 2, 9, 0, 1.1, tone=(.42, .34, .40))
        studs(f, hot)
        if hot > .5:
            K.flames(f, -13, 13, 19, 15 * (hot - .4) / .6, 1, 5, 4.5, 2.4)
            K.embers(f, 60, 1.2, top=40)
        f.bloom(.45, 170)
        if not hot:
            for n in range(6):
                k = part(f, 'wood5', .15 + .06 * n, .7)
                x = -13 + .5 + 1.95 * (2 * n + 1.5)
                f.arrow((x, 2.4), (x, mix(3, 19.4, k)), GOLD, 11, min(1, k * 4))
        big(f, 'wood6', 'A CHIMNEY', RED, 170, share=.62)
    elif i == c('wood7'):
        stand(f, mix(14, 24, eo(u / 4)), mix(11, 13, eo(u / 4)), 890)
        f.sky(K.NOON, 0)
        K.ground(f, 'dry')
        f.art(K.downtown('skin', 3, lit=.1), -140, 0, scale=.9, tone=(.78, .78, .80))
        k = part(f, 'wood7', .52)
        with f.world() as p:
            K.palace(p, -12, 56, 4, 'skin', 8, lit=.15, mark=k > .5)
            if k > 0:
                p.box(-15, 52.4, 47, 58.9, None, k, edge=GOLD, ew=.5)
                kk = part(f, 'wood7', .74)
                p.box(-11.4, 58.6, 43.4, 60.4, '#08070a', kk, edge=RED, ew=.5)
            for n in range(5):
                K.folk(p, -20 + 15 * n, 0, 5.7, ('gent', 'dress', 'coat', 'plum', 'gent')[n], face=1 if n % 2 else -1, **K.stride(t, .5, 5, n))
        f.tag('WOODEN TRIM', 50, 55.4, GOLD, k, 54)
        f.tag('ROOF OF TAR', 50, 61.4, RED, part(f, 'wood7', .74), 54)
    elif i == c('wood8'):
        stand(f, 0, 36, 850)
        f.sky([(-60, '#7a5a34'), (0, '#ffe2a0'), (9, '#f2c27a'), (26, '#d99a62')], 0)
        K.ground(f, 'dry')
        with f.world() as p:
            p.lamp(21, 17, 16, (1, .96, .75), .95)
            p.disc(21, 17, 2.5, '#fff8dc')
            for n, (a, b, c_, d) in enumerate(R[:34]):            # cracked ground
                x = -27 + 54 * a
                q = [(x, 0), (x + 1.2 * (b - .5), -1.2), (x + 2.6 * (c_ - .5), -2.5), (x + 3.2 * (d - .5), -4 - 2 * a)]
                p.line(q, '#2f2013', .13)
            for n, (a, b, c_, d) in enumerate(R[40:100]):
                x = -27 + 54 * a
                for w in (-.5, 0, .5):
                    p.line([(x, 0), (x + w + .5 * math.sin(t * 2 + d * 8), 1.1 + 1.1 * b)], '#c99a4a', .09)
            p.box(-15.4, 0, -15.1, 9.2, '#6a4a2c', edge=INK, ew=.06)          # the rain gauge
            p.box(-17, 2.6, -13.5, 12.4, '#dff1f7', .55, edge=INK, ew=.14, r=.3)
            lvl = mix(9.4, .9, ss(u / 2.6))
            p.box(-16.85, 2.75, -13.65, 2.75 + lvl, '#3f9ac6', .9)
            for k in range(1, 10):
                p.line([(-13.5, 2.6 + k * .95), (-14.3, 2.6 + k * .95)], INK, .09)
        for n, m_ in enumerate(('JUL', 'AUG', 'SEP', 'OCT')):
            k = part(f, 'wood8', .40 + .09 * n, .2)
            x = 620 + 250 * n
            if k > 0:
                f.s.pill(x - 104, 330, 208, 200, (.97, .93, .84), k, 16)
                f.s.pill(x - 104, 330, 208, 62, (.72, .14, .10), k, 16)
                f.s.text(m_, x, 378, 46, WHITE, k, outline=0, shadow=False)
                f.s.text('DRY', x, 486, 74, (.45, .22, .10), k, outline=0, shadow=False)
        big(f, 'wood8', 'ALMOST NO RAIN', RED, 140, share=.40, y=215)
    elif i == c('wood9'):
        f.view(mix(-30, -18, eo(u / 4)), -26, 10.6, 540)
        f.art(K.chart())
        f.veil('#3a1c0a', .30)
        with f.world() as p:
            for n, (a, b, c_, d) in enumerate(R[:90]):            # streaks of wind from the southwest
                v = (a + t * (.20 + .2 * c_)) % 1
                s_ = -150 + 300 * v
                o = -110 + 220 * b
                x, y = s_ * .62 - o * .78 - 18, s_ * .78 + o * .62 - 26
                q = [(x + k * 1.9, y + k * 2.4 + .6 * math.sin(k * .9 + t * 5)) for k in range(6)]
                p.line(q, '#ffffff', .55, .55 * math.sin(math.pi * v))
        k = part(f, 'wood9', .35, .6)
        bx, by = K.PLACE['barn']
        f.arrow((bx + 2, by + 4), (bx + 23, by + 42), RED, 30, k)
        K.spot(f, bx, by, RED, 1.9)
        K.spot(f, 0, 0, SKY, 1.9)
        f.tag("O'LEARY'S BARN", bx - 4, by, WHITE, 1, 50, 'r')
        f.tag('DOWNTOWN', 5, 1, SKY, part(f, 'wood9', .60), 56)
    else:
        stand(f, mix(50, 72, eo(u / 2.4)), mix(13, 24, eo(u / 2.4)), 885)
        f.sky(K.CALM, 1)
        K.ground(f)
        K.street(f, 'skin', -200, 2, 3, 0, 1.15, tone=(.20, .22, .36))
        f.art(K.place('barn'), 0, 0, tone=(.55, .55, .72))
        k = part(f, 'wood10', .30, 1.2)
        with f.world() as p:
            p.lamp(71, 1.4, 7 + 9 * k, (1, .55, .15), .55 + .4 * k)
        f.fire(71, .9, 30, 3 + 6 * k, 1.5 + 4 * k, 1.5, 1, 4)
        f.bloom(.5, 170)
        big(f, 'wood10', 'ONE MISTAKE', RED, 165, share=.55)


# --- chapter 3: the wrong number ------------------------------------------------------------
def engine_dot(f, x, y, k=1., n=3):
    """A fire engine on the map."""
    with f.world() as p:
        for q in range(n):
            p.box(x - 1.1 - 2.9 * q, y - .7, x + 1.1 - 2.9 * q, y + .7, '#ffcc38', k, edge=INK, ew=.25, r=.3)


def along(pts, u):
    d = [0.]
    for a, b in zip(pts, pts[1:]):
        d.append(d[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    s = cl(u) * d[-1]
    return float(np.interp(s, d, [q[0] for q in pts])), float(np.interp(s, d, [q[1] for q in pts]))


def night_map(f, cx, cy, z, mid=560, dark=.52, minutes=None):
    f.view(cx, cy, z, mid)
    f.art(K.chart())
    f.veil('#0a1230', dark)
    if minutes is not None:
        K.burn(f, minutes)


def watchtower(f, x, z, y=885):
    """The balcony, 120 feet up, with the sleeping city behind it."""
    stand(f, x, z, y, 120)
    f.sky([(a + 119, b) for a, b in K.CALM], 1)
    with f.world() as p:                                        # the roofs of the city, far away
        p.box(-200, 60, 200, 119.4, '#0c1126')
        for n, (a, b, c_, d) in enumerate(R[:190]):
            q, h = -44 + 80 * a, 119.2 + 1.3 * b
            p.poly([(q, 116), (q, h), (q + .45, h + .45), (q + .9, h), (q + .9, 116)], ('#121a36', '#18214a', '#0f1630')[n % 3])
            if d > .6:
                p.box(q + .3, h - .6, q + .5, h - .25, '#ffd27a', .9)
        K._dome(p, False)


def telegraph(f, x, y, t, no=0.):
    """The fire alarm office: key, wires, little bells."""
    with f.world() as p:
        for n in range(9):                                       # a wall of circuits
            p.box(x - 7 + 1.6 * n, y + 5.2, x - 6.1 + 1.6 * n, y + 9.4, '#8a5f36', edge=INK, ew=.05)
            p.disc(x - 6.55 + 1.6 * n, y + 8.5, .32, '#ffd98a', edge=INK, ew=.05)
            p.line([(x - 6.55 + 1.6 * n, y + 8.1), (x - 6.55 + 1.6 * n, y + 5.6)], '#c9a24a', .07)
            p.line([(x - 6.55 + 1.6 * n, y + 9.4), (x - 6.55 + 1.6 * n, y + 13)], '#15110e', .05)
        p.box(x - 7.5, y + 2.7, x + 7.5, y + 3.1, '#8a5f36', edge=INK, ew=.08)
        for q in (x - 7, x + 6.6):
            p.box(q, y, q + .4, y + 2.7, '#6a4428', edge=INK, ew=.06)
        p.box(x + 1.6, y + 3.1, x + 3.6, y + 3.35, '#3a2c20', edge=INK, ew=.05)
        p.line([(x + 1.8, y + 3.6 + .08 * math.sin(t * 30) * (1 - no)), (x + 3.5, y + 3.55)], '#e0b04a', .12)
        p.disc(x + 1.85, y + 3.7 + .08 * math.sin(t * 30) * (1 - no), .17, '#1c1512')


def s_alarm(f, i0):
    i, c, t = f.i, N, f.t
    u = f.since(i)
    BARN, BOX, HALL = K.PLACE['barn'], K.PLACE['box'], K.PLACE['court']
    if i == c('alarm1'):
        lineup(f, 2, (.1, .1, 1, .1, .1), k=f.k(i, 0, 1.2))
        big(f, 'alarm1', 'SUSPECT 3', GOLD, 160, 'THE ALARM')
    elif i == c('alarm2'):
        stand(f, mix(3.6, 3.1, eo(u / 4)), mix(86, 98, eo(u / 4)), 890)
        f.sky(K.DUSK, .2)
        K.ground(f)
        f.art(K.downtown('skin', 2), -60, 0, scale=.8, tone=(.62, .56, .62))
        with f.world() as p:
            K.walk(p, -14, 14, 0, .9)
            K.streetlamp(p, -6.6, .9, .9)
            K.alarmbox(p, .8, 4.0, 1.9, crank=3.2 * t, post=1.7, lit=.5)
            K.folk(p, -2.0, .9, 5.9, 'coat', arm=(92, -14), arm2=(20, 20))
            K.folk(p, 5.9, .9, 5.5, 'dress', face=-1, arm=(30, 60), hair=3)
        f.bloom(.4, 175)
        f.hud('FIRE ALARM', 'NEW', 'STATE OF THE ART', GREEN)
    elif i == c('alarm3'):
        night_map(f, mix(-20, -16, eo(u / 4)), mix(14, 6, eo(u / 4)), mix(5.2, 6.4, eo(u / 4)))
        spots = [(-108 + 126 * a, -104 + 236 * b) for a, b, _, _ in R[:300]]
        spots = [(x, y) for x, y in spots if x < np.interp(y, [-120, -60, 6, 12, 19, 30, 66, 100, 150], [20, 14, 15, 27, 29, 21, 12, 0, -12])][:172]
        shown = int(172 * cl((t - at(f, 'alarm3', .02)) / 1.3))
        wire = part(f, 'alarm3', .46, 1.3)
        with f.world() as p:
            for n, (x, y) in enumerate(spots[:shown]):
                v = cl(wire * 1.6 - (n % 17) / 17 * .6)
                if v > 0:
                    p.line([(x, y), (mix(x, 0, v), mix(y, 0, v))], GOLD, .22, .45)
            for x, y in spots[:shown]:
                p.disc(x, y, 1.15, RED, edge=INK, ew=.3)
        K.spot(f, 0, 0, GOLD, 3.2, part(f, 'alarm3', .46))
        f.tag('COURTHOUSE', 6, 2, GOLD, part(f, 'alarm3', .70), 56)
        f.hud('ALARM BOXES', str(shown), colour=RED)
    elif i in (c('alarm4'), c('alarm7')):
        again = i == c('alarm7')
        watchtower(f, -9.5 if not again else -11, mix(42, 46, eo(u / 3)) if not again else 62)
        glow = .75 + .25 * math.sin(t * 7)
        with f.world() as p:
            x = -23.5
            p.lamp(x, 120.5, 8, (1, .48, .12), .9 * glow)
            p.lamp(x, 120, 2.2, (1, .85, .5), .9 * glow)
            fx = -7.6
            K.folk(p, fx, 120, 6.0, 'coat', face=-1, arm=(97, -4), arm2=(92, 8), lean=5, hair=2)
            p.line([(fx - 1.9, 124.65), (fx - 4.0, 124.45)], INK, .46)            # the spyglass
            p.line([(fx - 1.9, 124.65), (fx - 3.1, 124.53)], '#c9913a', .30)
            p.line([(fx - 3.1, 124.53), (fx - 4.0, 124.45)], '#ffd98a', .36)
        K.smoke(f, -24.5, -22.5, 120.5, 8, .32, 3, 12, 1.6, '#3a2a30', 5)
        f.bloom(.6, 160)
        if again:
            k = part(f, 'alarm7', .18)
            f.label('342', -17.6, 127.4, 170, WHITE, k, dy=50)
            kk = part(f, 'alarm7', .36, .2)
            if kk > 0:
                f.arrow((-20.2, 125.8), (mix(-20.2, -15.0, kk), mix(125.8, 128.9, kk)), RED, 18, 1)
            big(f, 'alarm7', 'NOT THAT ONE!', RED, 130, share=.42, y=170)
        else:
            f.hud('WATCHMAN', '120 FEET UP')
            big(f, 'alarm4', 'A GLOW', ORANGE, 150, share=.55)
    elif i == c('alarm5'):
        stand(f, 6, mix(7.6, 8.2, eo(u / 3)), 905, 24)
        f.sky(K.CALM, 1)
        f.art(K.court('inside'), 0, 0)
        v = part(f, 'alarm5', .30, .7)
        with f.world() as p:
            K.folk(p, -9, 120, 6.4, 'coat', face=1, arm=(110, 30), arm2=(30, 30))
            p.line([(-4, 124), (-4, 62), (-4, 60), (-22, 60)], INK, 1.6)              # the speaking tube
            p.line([(-4, 124), (-4, 62), (-4, 60), (-22, 60)], '#d9a640', 1.0)
            p.poly([(-5.6, 125.6), (-2.4, 125.6), (-3.4, 123.4), (-4.6, 123.4)], '#ffd98a', edge=INK, ew=.2)
            p.box(-46, 44.2, -19, 57.4, '#6a4f38', edge=GOLD, ew=.7)
            p.lamp(-32, 54, 11, (1, .84, .5), .6)
            K.folk(p, -35, 44.3, 7.2, 'sleeve', arm=(60, 30), hair=1)
            p.box(-30, 47.2, -21, 47.8, '#8a5f36', edge=INK, ew=.14)
            p.box(-27, 47.8, -23.6, 48.4, '#e0b04a', edge=INK, ew=.1)
            if 0 < v < 1:
                x, y = along([(-4, 124), (-4, 60), (-22, 60)], v)
                p.lamp(x, y, 7, (1, .95, .6), 1)
        f.bloom(.35, 185)
        f.tag('FIRE ALARM OFFICE', -48, 53, WHITE, 1, 44, 'r')
        f.label('BOX 342', 62, 92, 190, GOLD, part(f, 'alarm5', .55, .2))
    elif i == c('alarm6'):
        night_map(f, mix(-34, -40, eo(u / 4)), mix(-50, -62, eo(u / 4)), mix(9, 11.4, eo(u / 4)), minutes=14)
        f.fire(*BARN, 20, 6, 4, 2.2, 1, 3)
        K.spot(f, *BOX, SKY, 2.2)
        f.tag('THE FIRE', BARN[0] + 5, BARN[1] + 1, RED, 1, 58)
        f.tag('BOX 342', BOX[0] - 5, BOX[1], SKY, 1, 58, 'r')
        k = part(f, 'alarm6', .45, .5)
        f.arrow(((BARN[0] + BOX[0]) / 2, (BARN[1] + BOX[1]) / 2), (BARN[0] - 1.6, BARN[1] - 3.6), GOLD, 11, k)
        f.arrow(((BARN[0] + BOX[0]) / 2, (BARN[1] + BOX[1]) / 2), (BOX[0] + 1.6, BOX[1] + 3.6), GOLD, 11, k)
        f.label('ABOUT A MILE', -33, -72, 84, GOLD, k, align='l', dy=20)
        big(f, 'alarm6', 'WRONG NUMBER', RED, 160, share=.04)
    elif i == c('alarm8'):
        f.view(0, 6.0, 86, 600)
        stand(f, 0, 86, 905)
        f.sky([(-20, '#1d1712'), (0, '#4a3828'), (14, '#6a5038')])
        with f.world() as p:
            p.box(-20, -20, 20, 0, '#2a1d14')
            for x in np.arange(-14, 15, 2.4):
                p.line([(x, 0), (x, 14)], '#3f2e20', .08)
        telegraph(f, 0, 0, t, 1)
        no = part(f, 'alarm8', .68, .2)
        with f.world() as p:
            p.lamp(0, 11, 12, (1, .84, .5), .5)
            sh = .6 * math.sin((t - at(f, 'alarm8', .68)) * 14) * math.exp(-max(0, t - at(f, 'alarm8', .68)) * 2) if no else 0
            K.folk(p, -2.6 + sh * .1, 0, 6.3, 'sleeve', arm=(38 + 20 * no, 96), arm2=(30, 100), nod=-4 + sh * 14, hair=1)
            p.line([(-8.2, 14), (-8.2, 7.2), (-5.9, 6.5)], INK, .5)
            p.line([(-8.2, 14), (-8.2, 7.2), (-5.9, 6.5)], '#d9a640', .32)
            p.poly([(-6.1, 7.2), (-5.9, 5.8), (-5.0, 5.4), (-4.9, 7.3)], '#ffd98a', edge=INK, ew=.1)
        f.bloom(.35, 185)
        big(f, 'alarm8', 'NO.', RED, 260, share=.68, y=300)
    elif i == c('alarm9'):
        night_map(f, -24, -50, 8.6, 530, minutes=18)
        f.fire(*BARN, 24, 7, 5, 2.4, 1, 3)
        road = [HALL, (-14, -6), (-22, -20), (-27, -40), (-34, -54), (-40, -70), BOX]
        v = cl((t - f.q[i][0]) / max(.5, f.q[i][1] - f.q[i][0])) ** .9
        with f.world() as p:
            p.line(road, INK, 1.7, .8)
            p.line(road, GOLD, 1.0, .95, dash=[2.2, 1.9])
        x, y = along(road, v)
        engine_dot(f, x, y)
        K.spot(f, *BOX, SKY, 2.0)
        f.tag('BOX 342', BOX[0] + 5, BOX[1], SKY, 1, 54)
        f.tag('THE FIRE', BARN[0] + 6, BARN[1] + 1, RED, 1, 54)
        f.tag('ENGINES', x + 4, y + 3, GOLD, 1, 46)
        big(f, 'alarm9', 'JUST DRIVE PAST?', WHITE, 130, share=.45, y=170)
    elif i == c('alarm10'):
        dead = part(f, 'alarm10', .68, .2)
        stand(f, mix(-3.4, -2.2, eo(u / 4)), 62, 890)
        f.sky(K.CALM, 1)
        K.ground(f)
        K.street(f, 'skin', -210, 2, 3, 0, 1.1, tone=(.40, .42, .60))
        with f.world() as p:
            p.box(-17, 0, -5.4, 13, '#7c5a3c', edge=INK, ew=.14)
            p.box(-16, 1.4, -11.6, 9.0, K.GLOW, edge='#e6dcc4', ew=.3)
            for n in range(6):
                p.box(-15.6 + .68 * n, 4.2, -15.2 + .68 * n, 5.4, ('#5aa0a8', '#b0603a', '#6a8a4a')[n % 3], edge=INK, ew=.05)
            p.line([(-15.8, 4.1), (-11.8, 4.1)], '#6a4428', .14)
            p.box(-10.2, 0, -6.8, 8.2, '#4a3224', edge=INK, ew=.1)
            K.walk(p, -20, 12, 0, .9)
            K.alarmbox(p, 2.0, 4.1, 1.5, crank=6 * t, post=2.1)
            K.folk(p, -.5, .9, 5.8, 'sleeve', arm=(88 + 7 * math.sin(t * 8), -6), arm2=(20, 30), hair=4)
            q = [(2, 7.1), (2, 11.5), (9, 11.0), (17, 11.5)]
            p.line(q, INK, .2)
            v = (t * 1.1) % 1
            if not dead:
                x, y = along(q, v * .62)
                p.lamp(x, y, 1.7, (1, .9, .4), .9)
            p.box(8.8, 0, 9.3, 12, '#4a3a2c', edge=INK, ew=.06)
            if dead:
                for n in range(7):
                    a = n * .9 + t * 5
                    p.line([(9, 11.1), (9 + 1.1 * math.cos(a), 11.1 + 1.1 * math.sin(a))], '#ffd24a', .09, .5 + .5 * math.sin(t * 30 + n))
            p.lamp(-21, 7, 17, (1, .45, .12), .55)
        f.bloom(.5, 170)
        f.label("DRUG STORE", -11.2, 10.6, 50, WHITE, dy=10)
        big(f, 'alarm10', 'NEVER ARRIVED', RED, 150, share=.70)
    elif i == c('alarm11'):
        stand(f, 0, 44, 890)
        f.sky(K.HOT, .2)
        K.ground(f, 'hot')
        sx = -(t * 34) % 264
        for n in range(3):
            f.art(K.row('skin', 1), -396 + sx + 264 * n, 0, scale=1.1, tone=(.46, .32, .36))
        with f.world() as p:
            p.lamp(24, 8, 26, (1, .48, .14), .7)
            b = .12 * abs(math.sin(t * 12))
            K.steamer(p, -8, b, 1.0, 1, t, -t * 9, 0)
            K.folk(p, -2.2, 4.0 + b, 5.6, 'fire', leg=(74, -60), leg2=(66, -56), arm=(72 + 8 * math.sin(t * 12), 20), arm2=(64, 24))
            K.folk(p, -14.2, 3.2 + b, 5.6, 'fire', arm=(60, 40), lean=10)
            for n, (x, tone) in enumerate(((6.6, '#8c8378'), (8.0, '#5a3a28'), (14.6, '#6b4630'))):
                K.horse(p, x, b * (1 - n * .4) + (.35 if n == 0 else 0), 1.0, 1, tone, 1, t, phase=n * 1.7)
            p.line([(-1, 7.0), (9, 4.4)], '#2a1c14', .08)
            for n in range(9):
                v = (t * 2.2 + n / 9) % 1
                p.disc(-12 - 7 * v, .3 + .8 * R[n][1] * v, .25 + .5 * v, '#8a6a52', .5 * (1 - v))
        K.smoke(f, -12, -10, 9.5, 12, .55, 3, 18, 2.2, '#b9a79a', -26)
        K.embers(f, 50, 1.2, top=22)
        f.bloom(.45, 170)
        m = 45 * ss((t - at(f, 'alarm11', .10)) / (.75 * (f.q[i][1] - f.q[i][0])))
        f.hud('SINCE THE FIRE BEGAN', f'{int(m)} MIN', colour=RED if m > 30 else GOLD)
    elif i == c('alarm12'):
        stand(f, mix(3, 0, eo(u / 4)), 40, 890)
        f.sky([(-60, '#1a1210'), (0, '#8a4a30'), (9, '#5a3838'), (26, '#2a2440'), (60, '#12142c')], .4)
        K.ground(f, 'ash')
        K.street(f, 'ruin', -240, 2, 4, 0, .8, tone=(.62, .52, .50))
        K.smoke(f, -24, 24, 2, 20, .30, 5, 20, 5, '#4a4040', 12)
        with f.world() as p:
            K.steamer(p, 9, 0, 1.15, 1, t, .3, 0)
            K.folk(p, -14, .0, 5.9, 'fire', leg=(82, -84), leg2=(74, -78), arm=(40, 70), arm2=(36, 76), nod=26 + 2 * math.sin(t * 1.5), lean=12)
            K.folk(p, -7.6, 0, 5.9, 'fire', arm=(20, 90), arm2=(14, 30), nod=20, lean=14, hair=3, hat='')
            K.folk(p, -1.2, 0, 5.9, 'fire', leg=(84, -86), leg2=(78, -80), arm=(44, 66), arm2=(40, 70), nod=30 + 2 * math.sin(t * 1.3 + 1), lean=10, hair=1)
            p.box(-15.8, 0, -13.2, 1.5, '#4a3424', edge=INK, ew=.08)
            p.box(-3.0, 0, -.4, 1.5, '#4a3424', edge=INK, ew=.08)
            p.disc(-6.0, .25, .8, None, edge='#c9a24a', ew=.4, squash=.5)
        f.hud('THE NIGHT BEFORE', '4 BLOCKS', 'BURNED DOWN')
        big(f, 'alarm12', 'EXHAUSTED', RED, 150, share=.10)
    elif i == c('alarm13'):
        f.view(0, 0, 1, 560)
        f.sky([(-600, '#0a0f20'), (600, '#1a2444')])
        cols = 60
        shown = int(1620 * eo((t - at(f, 'alarm13', .36)) / 1.5)) if t > at(f, 'alarm13', .36) else 0
        x_ = f.s
        for n in range(shown):
            r_, q = divmod(n, cols)
            x_.dot(706 + q * 18.6, 264 + r_ * 20.6, 5.6, (.62, .72, .92), .85)
        with f.world() as p:
            p.disc(-560, -262, 190, '#000000', .3, squash=.1)
            K.folk(p, -560, -260, 520, 'fire', arm=(20, 30), arm2=(-14, 20))
        f.label('1 FIREMAN', -560, -262, 64, GOLD, dy=76)
        f.label('ABOUT 1,600 PEOPLE', 302, -262, 64, WHITE, part(f, 'alarm13', .55), dy=76)
        big(f, 'alarm13', '185 FIREMEN', GOLD, 140, share=.0, y=180)
    elif i == c('alarm14'):
        stand(f, 8, mix(13, 10.5, eo(u / 4)), 890)
        inferno(f, -2, 1, 1, 84, size=13)
        K.flames(f, 0, 120, 10, 70, .9, 21, 14, 1.3)
        f.bloom(.45, 175)
        with f.world() as p:
            for n, x in enumerate((-46, -41.5)):
                K.folk(p, x, 0, 6.2, 'shade', arm=(80, 6), arm2=(70, 20), lean=-6, hat='helmet')
            K.folk(p, -58, 0, 6.2, 'shade', arm=(80, 30), hat='helmet')
            K.steamer(p, -74, 0, 1.1, 1, t, .4, 1)
            p.line([(-69, 3.5), (-60, .6), (-50, 1.2), (-46, 4.3), (-38.6, 5.3)], INK, .9)
            p.line([(-69, 3.5), (-60, .6), (-50, 1.2), (-46, 4.3), (-38.6, 5.3)], '#b9a684', .5)
            pts = [(-38.6 + 34 * v, 5.3 + 24 * v - 23 * v * v) for v in np.linspace(0, 1, 20)]
            p.line(pts, '#a9e2ff', .9, .85)
            for a, b, c_, d in R[:70]:
                v = (a + t * 1.3) % 1
                p.disc(-38.6 + 34 * v + 1.5 * (b - .5), 5.3 + 24 * v - 23 * v * v + 2.4 * (c_ - .5) * v, .3 + .4 * d, '#d9f3ff', .8)
        K.embers(f, 70, 1.3, top=80)
        big(f, 'alarm14', 'TOO BIG', RED, 190, share=.58)
    else:
        stand(f, mix(-26, 20, eo(u / 4)), 5.4, 800)
        f.sky(K.CALM, 1)
        K.ground(f)
        riverside(f, 1.)
        f.bloom(.45, 170)
        K.embers(f, 60, 1, top=120, x0=-400, x1=-60)
        big(f, 'alarm15', 'THE RIVER', SKY, 180, share=.72)


def riverside(f, burning=1., east='skin', hot=.35, ship=True, glow=True):
    """The fire on the left bank, downtown still whole on the right bank, the river between x = -70 and 70."""
    if burning > 0:
        if glow:
            with f.world() as p:
                p.lamp(-170, 20, 190, (1, .40, .10), .55 * burning)
        K.street(f, 'blaze', -320, 1, 2, 0, 1.03)
        K.flames(f, -320, -76, 5, 62 * burning, burning, 3, 10)
        K.smoke(f, -320, -80, 46, 90, .30, 3, 22, 24)
    else:
        K.street(f, 'skin', -320, 1, 2, 0, 1.03, tone=(.6, .6, .78))
    f.art(K.downtown(east, 1), 76, 0, tone=(.66, .68, .86) if east == 'skin' else None)
    K.water(f, -70, 70, hot=hot)
    if ship:
        with f.world() as p:
            K.schooner(p, 12, t=f.t, s=.8)


# --- chapter 4: fire that flies -----------------------------------------------------------------
def s_wind(f, i0):
    i, c, t = f.i, N, f.t
    u = f.since(i)
    if i == c('wind1'):
        lineup(f, 3, (.1, .1, .1, 1, .1), k=f.k(i, 0, 1.2))
        f.bloom(.5, 165)
        big(f, 'wind1', 'SUSPECT 4', GOLD, 160, 'THE WIND')
    elif i == c('wind2'):
        night_map(f, mix(-14, -8, eo(u / 3)), mix(-22, -20, eo(u / 3)), mix(8.6, 10, eo(u / 3)), minutes=125)
        k = part(f, 'wind2', .10, 1.2)
        ring = K.SOUTH[::-1][4:] + K.MAIN[1:]
        pts = [along(ring, k * v) for v in np.linspace(0, 1, 60)]
        with f.world() as p:
            for w, a in ((8.5, .22), (5.6, .45), (3.0, 1)):
                p.line(pts, SKY, w, a)
        f.label('DOWNTOWN', -1, -10, 84, WHITE, 1)
        f.tag('THE FIRE', -38, -40, RED, 1, 54, 'r')
        big(f, 'wind2', 'A MOAT', SKY, 180, share=.62)
    elif i == c('wind3'):
        fly = at(f, 'wind3', .60)
        stand(f, mix(-40, 6, eo((t - fly + .4) / 1.6)), mix(7.6, 6.2, eo((t - fly + .4) / 1.6)), 790)
        f.sky(K.CALM, 1)
        K.ground(f)
        riverside(f, 1., ship=False, hot=.6)
        f.bloom(.45, 170)
        v = t - fly
        if v > 0:
            with f.world() as p:
                for n in range(7):
                    w = cl((v - .16 * n) / 1.7)
                    if 0 < w < 1:
                        x, y = -84 + (150 + 14 * n) * w, 24 + (130 + 15 * n) * w * (1 - w) + 18 * w
                        for q in range(6):
                            w2 = max(0, w - .02 * q)
                            p.disc(-84 + (150 + 14 * n) * w2, 24 + (130 + 15 * n) * w2 * (1 - w2) + 18 * w2, 1.6 - .2 * q, '#ff9a2e', .5 - .07 * q)
                        K.plank(p, x, y, 9, 400 * w + 50 * n)
            K.embers(f, 70, 1.6, top=110, low=10)
        big(f, 'wind3', "CAN'T SWIM", SKY, 150, share=.10) if v < 0 else f.big(i, 'CAN FLY', 205, 190, RED, None, fly - f.q[i][0])
    elif i == c('wind4'):
        stand(f, 0, mix(9.6, 11, eo(u / 3.5)), 890)
        f.sky(K.HOT, .2)
        K.ground(f, 'hot')
        K.street(f, 'skin', -290, 1, 2, 0, 1., tone=(.42, .28, .30))
        K.street(f, 'skin', 52, 1, 3, 0, 1., tone=(.42, .28, .30))
        f.art(K.row('blaze', 1), -48, 0, keep=(None, 98))
        K.flames(f, -46, 46, 5, 62, 1, 4, 11, 1.5)
        K.smoke(f, -36, 36, 52, 50, .34, 5, 20, 16, drift=8)
        f.bloom(.45, 170)
        a, b = part(f, 'wind4', .08, .5), part(f, 'wind4', .52, .5)
        for x in (-24, 0, 24):
            y = 30 + 5 * math.sin(t * 5 + x)
            f.arrow((x, y), (x, y + 34), RED, 30, a)
        for s_ in (-1, 1):
            for y in (7, 19):
                w = 5 * math.sin(t * 5 + y)
                f.arrow((s_ * (80 + w), y), (s_ * (51 + w), y + 1), SKY, 26, b)
        f.label('HOT AIR', -44, 62, 80, RED, a, 'r')
        f.label('COLD AIR', -67, 27, 70, SKY, b, 'c')
        f.label('COLD AIR', 67, 27, 70, SKY, b, 'c')
    elif i == c('wind5'):
        g = eo((u + .2) / 2.2)
        stand(f, mix(0, 6, g), mix(10.5, 8.6, g), 890)
        inferno(f, -250, 2, 1, 44, size=8, back=False)
        K.devil(f, 2, 0, mix(26, 76, g), t, 1, .24)
        f.bloom(.5, 165)
        with f.world() as p:
            K.folk(p, -46, 0, 6, 'shade', **K.stride(t, 1, 9), lean=12)
            K.folk(p, -52, 0, 5.6, 'shadeskirt', **K.stride(t, 1, 9, 1), lean=12)
        K.embers(f, 90, 1.6, top=90)
        big(f, 'wind5', 'FIRE DEVIL', RED, 170, share=.62)
    elif i == c('wind6'):
        f.view(1440, 420, .62, 560)
        f.sky([(a * 2.6, b) for a, b in K.HOT], .5)
        with f.world() as p:
            p.box(-800, -900, 3400, 0, '#2a1810')
        for n in range(-2, 13):
            hot = n < 1
            f.art(K.row('blaze' if hot else 'skin', 1 + n % 3), n * 240, 0, scale=1., tone=None if hot else (.38, .27, .33))
        for n in range(3):
            f.art(K.downtown('skin', 1 + n, lit=.2), 1760 + 420 * n, 0, tone=(.44, .35, .43))
        f.art(K.court('skin'), 2440, 0, tone=(.50, .40, .46))
        K.flames(f, -500, 240, 10, 330, 1, 3, 62, 1.3)
        K.devil(f, 130, 0, 690, t, 1, .24)
        f.bloom(.5, 160)
        with f.world() as p:
            for n in range(11):
                w = ((t * .34 + n / 11) % 1)
                far = 1500 + 1290 * R[n][0]
                x, y = 250 + (far - 250) * w, 560 + (720 + 300 * R[n][1]) * w * (1 - w) - 560 * w * w
                K.plank(p, x, y, 92, 700 * w + 60 * n)
            k = part(f, 'wind6', .52, .7)
            if k > 0:
                p.line([(150, -70), (mix(150, 2790, k), -70)], GOLD, 13)
                for q in (150, mix(150, 2790, k)):
                    p.line([(q, -112), (q, -28)], GOLD, 13)
        big(f, 'wind6', 'UP TO 1/2 MILE', GOLD, 150, share=.55)
    elif i == c('wind7'):
        stand(f, 0, mix(50, 56, eo(u / 4)), 890)
        f.sky([(-60, '#180c10'), (0, '#5a2018'), (8, '#3a1620'), (30, '#150d1c')], .3)
        K.ground(f, 'hot')
        f.art(K.row('skin', 1), -66, 0, scale=1.25, tone=(.30, .20, .26))
        with f.world() as p:
            p.lamp(-22, 6, 30, (1, .40, .12), .42)
            K.folk(p, -6.4, 0, 6.0, 'gent', arm=(38, 50), arm2=(30, 40), nod=-10)
            K.folk(p, 4.6, 0, 5.6, 'plum', face=-1, arm=(44, 50), arm2=(36, 30), nod=-8)
            K.folk(p, -1.0, 0, 4.6, 'green', arm=(118, 20), arm2=(70, 40), nod=-20, hair=3, sway=math.sin(t * 2))
        x_ = f.s
        for n, (a, b, c_, d) in enumerate(R[:330]):
            v = (a + t * (.10 + .10 * d)) % 1
            sx, sy = (b * 1.25 - .25 + .24 * v + .012 * math.sin(t * 3 + d * 30)) * W, v * 930 - 20
            r = 2.5 + 6.5 * c_ ** 2
            x_.dot(sx, sy, r * 2.4, (1, .20, .05), .20)
            x_.dot(sx, sy, r, (1, mix(.25, .62, d), .12), .95)
        f.bloom(.5, 165)
        big(f, 'wind7', 'RED SNOW', RED, 180, share=.62)
    elif i == c('wind8'):
        stand(f, mix(60, 128, eo(u / 3)), 8.4, 860)
        f.sky(K.CALM, 1)
        K.ground(f)
        K.street(f, 'blaze', -320, 1, 2, 0, 1.03)
        K.flames(f, -320, -76, 5, 62, 1, 3, 10)
        K.water(f, -70, 70, hot=.6)
        f.art(K.row('skin', 7), 78, 0, tone=(.62, .58, .74))
        hit = [(92, .20), (134, .36), (168, .46), (206, .58), (118, .66), (232, .72)]
        for n, (x, s_) in enumerate(hit):
            v = t - at(f, 'wind8', s_)
            if v > -1.1:
                w = cl((v + 1.1) / 1.1)
                if w < 1:
                    with f.world() as p:
                        K.plank(p, mix(-60, x, w), 40 + 150 * w * (1 - w) - 20 * w, 7, 500 * w + n * 40)
                else:
                    f.fire(x, 12, 46, 30 * ss(v / 1.2) + 4, 12 + 16 * ss(v / 1.6), 6.4, 1, 20 + n)
        f.bloom(.5, 165)
        K.embers(f, 90, 1.5, top=90, low=8)
        f.hud('AROUND', '11:30 PM', 'IT CROSSES THE RIVER', RED)
    elif i == c('wind9'):
        x = f.track([(i, (-62,)), ((i, .52 * (f.q[i][1] - f.q[i][0])), (48,))], 1.0)[0]
        stand(f, x, 9.6, 890)
        f.sky(K.HOT, .3)
        K.ground(f, 'hot')
        f.art(K.row('blaze', 7), -170, 0, scale=.72)
        K.flames(f, -170, 2, 3, 46, 1, 8, 8.5, 1.2)
        K.smoke(f, -160, 0, 36, 70, .3, 8, 20, 18)
        with f.world() as p:
            K.gasholder(p, 62)
            p.lamp(8, 12, 50, (1, .45, .12), .35)
            K.streetlamp(p, 118)
            K.crowd(p, -40, 40, 0, 12, t, 1, 1, 3, flat=True, speed=18)
        f.bloom(.45, 170)
        K.embers(f, 80, 1.5, top=90)
        big(f, 'wind9', 'SHACKS', ORANGE, 150, share=.10) if t < at(f, 'wind9', .5) else big(f, 'wind9', 'THE GASWORKS', RED, 150, share=.66)
    elif i == c('wind10'):
        cut = at(f, 'wind10', .36)
        if t < cut:
            v = u + .05
            stand(f, 0, 8.4, 890)
            f.shake(16 * max(0, 1 - v / .9))
            f.sky(K.HOT, .3)
            K.ground(f, 'hot')
            with f.world() as p:
                if v < .15:
                    K.gasholder(p, 0)
                for a, b, c_, d in R[:26]:
                    an = math.pi * a
                    q = 34 + 150 * eo(v / 1.3) * (.4 + .6 * b)
                    with p.at(q * math.cos(an), 20 + q * math.sin(an), 700 * v * (c_ - .5)):
                        p.poly([(-6, -3), (7, -4), (5, 4), (-4, 3)], '#4a5260', edge=INK, ew=.4)
            r = 30 + 70 * eo(v / 1.1)
            balls = [(r * .8 * (a - .5) * 1.9, 26 + r * .75 * b, r * (.30 + .30 * c_)) for a, b, c_, _ in R[:44]]
            f.cloud(balls, '#fff0a0', '#c93a10', .9)
            f.fire(0, 6, 90, 95 * eo(v / .8), 120 * eo(v / .7), 22, 1, 4)
            f.bloom(.8, 150)
            f.veil('#fff4d8', .95 * max(0, 1 - v / .3))
        else:
            v = t - cut
            stand(f, 0, 14, 890)
            f.sky(K.CALM, 1)
            K.ground(f)
            gone = [cl(v * 3.4 - n * .62 - .5) for n in range(7)]
            f.art(K.downtown('skin', 2, lit=.75), -210, 0, scale=1., tone=(.40, .42, .60))
            with f.world() as p:
                p.box(-90, -1, 90, 70, '#04060f', .62 * ss(v / 2))
                K.walk(p, -90, 90, 0, 1)
                for n in range(7):
                    K.streetlamp(p, -60 + 20 * n, 1, (1 - gone[n]) * (1 if gone[n] < .05 or (t * 20) % 1 < .5 else .5))
                for n in range(6):
                    K.folk(p, -52 + 21 * n, 1, 5.8, ('gent', 'dress', 'shirt', 'plum', 'coat', 'green')[n], face=-1, nod=-8, arm=(20, 20))
            f.bloom(.5, 165)
            big(f, 'wind10', 'LIGHTS OUT', SKY, 170, share=.66)
    else:
        stand(f, mix(0, 24, u / 3), 3.5, 880)
        f.sky(K.HOT, .1)
        K.ground(f, 'hot')
        K.flames(f, -310, 330, 24, 190, .95, 5, 30, 1.3)
        K.smoke(f, -300, 300, 120, 150, .36, 4, 34, 60, drift=60)
        for n, x in enumerate((-330, 130)):
            f.art(K.downtown('skin', 1 + n), x, 0, scale=1., tone=(.10, .06, .07))
        f.art(K.court('skin'), 62, 0, tone=(.10, .06, .07))
        f.bloom(.4, 180)
        K.embers(f, 120, 1.3, top=220)


# --- chapter 5: the fireproof courthouse -----------------------------------------------------------------
def sky_of_fire(f):
    f.sky(K.HOT, .2)
    K.ground(f, 'hot')


def inmates(p, t, run=0.):
    """The jail in the basement: one or two men to a cell, behind bars."""
    n = 0
    for x in np.arange(K.HALL[0] + 4, K.HALL[1] - 6, 14):
        if -18 < x + 7 < 18:
            continue
        K.folk(p, x + 8.4, 1, 6.2, 'jail', face=1 if n % 2 else -1, arm=(70, 30) if run else (20, 20), arm2=(64, 40) if run else (10, 10), skin=n % 4 if n % 5 else 2, hair=n % 5, nod=6 * math.sin(t * 3 + n))
        for q in np.arange(x + .5, x + 12.4, 1.15):
            p.line([(q, 1), (q, 11.6)], '#9aa2ad', .34)
        for y in (3.9, 8.4):
            p.line([(x, y), (x + 12.6, y)], '#9aa2ad', .34)
        n += 1


def s_court(f, i0):
    i, c, t = f.i, N, f.t
    u = f.since(i)
    swing = 20 * math.sin(t * 3.4)
    if i == c('court1'):
        stand(f, mix(-30, 0, eo(u / 3.5)), mix(4.6, 5.1, eo(u / 3.5)), 890)
        sky_of_fire(f)
        K.flames(f, -420, -150, 8, 130, 1, 3, 20, 1.2)
        f.art(K.downtown('blaze', 1), -540, 0)
        f.art(K.downtown('skin', 2, lit=.1), 120, 0, tone=(.50, .36, .36))
        K.flames(f, -430, -130, 30, 110, 1, 7, 17)
        K.smoke(f, -400, -100, 80, 110, .32, 4, 26, 40)
        f.art(K.court('skin'), 0, 0, tone=(.95, .74, .62))
        with f.world() as p:
            K.crowd(p, -170, 180, 0, 26, t, 1, 1, 5, flat=True, speed=16)
        f.bloom(.45, 175)
        K.embers(f, 110, 1.5, top=170)
        f.hud('AROUND', '1:30 AM', 'MONDAY')
    elif i == c('court2'):
        stand(f, mix(-4, 4, u / 2.4), mix(9.2, 10.4, eo(u / 2.4)), 900)
        sky_of_fire(f)
        K.flames(f, -330, -112, 8, 90, 1, 3, 15)
        f.art(K.court('skin'), 0, 0, tone=(1, .84, .74))
        with f.world() as p:
            p.lamp(-100, 24, 90, (1, .42, .12), .34)
        f.bloom(.4, 180)
        K.embers(f, 110, 1.6, top=90)
        stamp(f, 'FIREPROOF', 960, 420, 190, GREEN, -6, part(f, 'court2', .55, .2))
    elif i == c('court3'):
        stand(f, mix(-5, 5, u / 4), mix(19, 21, eo(u / 4)), 900, 82)
        f.sky([(a + 70, b) for a, b in K.HOT], .3)
        K.flames(f, -140, -24, 66, 46, .9, 3, 12)
        f.art(K.court('inside'), 0, 0, tone=(1, .86, .74))
        with f.world() as p:
            p.box(-11, 101.4, 11, 102.8, '#6a4a2c', edge=INK, ew=.2)
            K.bell(p, 0, 101.2, 2.0, swing)
            for s_ in (-1, 1):
                a = max(0, s_ * math.sin(t * 3.4))
                for n in range(3):
                    r = 9 + 4 * n + 5 * a
                    q = [(r * math.cos(v) * s_, 92 + r * math.sin(v)) for v in np.linspace(-.5, .5, 9)]
                    p.line(q, GOLD, .5, a * (.8 - .2 * n))
            p.line([(0, 88), (.6 * math.sin(t * 3.4), 82)], '#c9a06a', .3)
        f.bloom(.4, 180)
        f.hud('THE BELL', '5+ HOURS', 'OF RINGING')
        big(f, 'court3', '10,000 POUNDS', GOLD, 140, share=.25)
    elif i == c('court4'):
        stand(f, -52, mix(20, 27, eo(u / 1.4)), 905, mix(60, 1, eo((u + .1) / 1.1)))
        sky_of_fire(f)
        with f.world() as p:
            K.courthouse(p, 'inside', False)
            inmates(p, t)
        f.bloom(.3, 190)
        big(f, 'court4', 'THE JAIL', WHITE, 170, share=.58)
    elif i == c('court5'):
        x, z, g, yy = f.track([(i, (0, 8.6, 46, 900)), ((i, .50 * (f.q[i][1] - f.q[i][0])), (-66, 44, 1, 900))], .8)
        stand(f, x, z, yy, g)
        sky_of_fire(f)
        if z < 24:
            f.art(K.court('inside'), 0, 0, tone=(1, .86, .76))
        with f.world() as p:
            if z >= 24:
                K.courthouse(p, 'inside', False)
            K.bell(p, 0, 101, 1.3, swing)
            inmates(p, t, 1)
        K.flames(f, -12, 12, 104, 40, 1, 6, 8, 2.6)
        K.flames(f, -16, 16, 64, 30, .8, 8, 6, 2)
        K.smoke(f, -96, -4, 9.5, -7, .55, 9, 60, 5.5, '#4a4442', 6)
        K.smoke(f, -96, -4, 12, -5, .4, 19, 40, 7, '#2a2524', -6)
        f.bloom(.45, 170)
        big(f, 'court5', 'SMOKE', WHITE, 170, share=.72)
    elif i == c('court6'):
        stand(f, -52, 46, 905, 1)
        sky_of_fire(f)
        with f.world() as p:
            K.courthouse(p, 'inside', False)
        op = part(f, 'court6', .60, .5)
        with f.world() as p:
            K.folk(p, -58.5, 1, 6.2, 'jail', arm=(70, 30), arm2=(60, 40), hair=2)
            K.folk(p, -63.0, 1, 6.0, 'jail', arm=(70, 30), arm2=(60, 40), skin=1, hair=1)
            for q in np.arange(-67.5, -54.6, 1.15):               # the sliding door
                x = q - 11.5 * op
                if x > -69.5:
                    p.line([(x, 1), (x, 11.6)], '#aab2bd', .34)
            for y in (3.9, 8.4):
                p.line([(-69, y), (-55 - 11.5 * op, y)], '#aab2bd', .34)
            p.box(-54.9, 1, -53.9, 11.8, '#8a929d', edge=INK, ew=.1)
            K.folk(p, -51.4, 1, 6.2, 'blue', face=-1, arm=(74, 10), arm2=(20, 30), hair=3)
            K.folk(p, -45.4, 1, 6.3, 'gent', face=-1, arm=(98, -4), arm2=(12, 10), hair=4)
            p.disc(-53.7, 4.9, .34, None, edge='#d9b04a', ew=.16)
            p.lamp(-48, 9, 12, (1, .84, .5), .45)
        K.smoke(f, -78, -28, 10.6, -3, .5, 9, 40, 4.5, '#4a4442', 4)
        f.bloom(.3, 190)
        big(f, 'court6', 'LET THEM OUT', GREEN, 160, share=.58)
    elif i == c('court7'):
        y_, z, g = f.track([(i, (895, 20, 0)), ((i, .52 * (f.q[i][1] - f.q[i][0])), (900, 18, 80))], .8)
        stand(f, mix(34, 0, ss(g / 80)), z, y_, g)
        sky_of_fire(f)
        f.art(K.court('inside'), 0, 0, tone=(1, .84, .74))
        shake = part(f, 'court7', .60, .4)
        with f.world() as p:
            K.bell(p, .5 * math.sin(t * 40) * shake, 101.2, 2.0, swing * (1 - shake) + 9 * math.sin(t * 31) * shake, 1)
            for n in range(14):
                x = -14 + ((n * 7.3 + t * 15) % 110)
                K.folk(p, x, 0, 5.9, 'jail', skin=n % 4 if n % 5 else 2, hair=n % 5, lean=12, **K.stride(t, 1, 11, n * 1.3))
        K.flames(f, -13, 13, 83, 40, 1, 6, 8, 2.4)
        f.bloom(.45, 170)
        K.embers(f, 60, 1.6, top=100)
    elif i == c('court8'):
        t0 = f.q[i][0] - .25
        v = max(0, t - t0)
        drop = min(98., 16 * v * v * 2.2)
        y = 101.2 - drop
        landed = drop >= 97.9
        tl = t0 + math.sqrt(98 / 35.2)
        cam = mix(84, 4, ss((v - .1) / 1.5))
        stand(f, 0, mix(15, 11.5, ss(v / 1.4)), 890, max(0, cam - 4))
        f.shake(16 * max(0, 1 - (t - tl) / .8) * landed + 2)
        sky_of_fire(f)
        f.art(K.court('inside'), 0, 0, tone=(1, .84, .74))
        with f.world() as p:
            for q in (80, 62, 47.8, 36, 24.2, 12.4):               # broken floors
                if y < q:
                    p.box(-7.5, q - 1.4, 7.5, q + 1.4, '#160d0a')
                    for s_ in (-1, 1):
                        p.line([(s_ * 7.5, q), (s_ * 4, q - 4)], '#a67c4e', 1.0)
            K.bell(p, 0, max(y, 11.4), 1.9, 20 * math.sin(v * 7) * (1 - landed) + 24 * landed, 1)
        for q in (80, 62, 47.8, 36, 24.2, 12.4):
            f.burst(0, q, t0 + math.sqrt((101.2 - q) / 35.2), 26, 30, '#d9a86a', .7, 1.0, seed=int(q))
        K.flames(f, -16, 16, 70, 40, 1, 6, 8, 2.4)
        if landed:
            f.burst(0, 4, tl, 90, 60, '#ffc36a', .8, 1.4, seed=4)
            K.smoke(f, -24, 24, 2, 22, .5, 6, 26, 8, '#8a7a6a', 0)
        f.bloom(.45, 170)
        big(f, 'court8', 'CRASH', RED, 220, share=.62, y=240) if landed else None
    else:
        f.view(0, 0, 10, 560)
        desk(f)
        with f.world() as p:
            p.box(-46, -30, 46, -24, '#5a3a24', edge=INK, ew=.4)
            for n in range(4):
                k = eo((u - .14 * n) / .35)
                if k > 0:
                    x = -34.5 + 23 * n
                    K.bell(p, x, mix(30, 0, k) - 24 + 5.6 * 3.3, 3.3, 5 * math.sin(t * 6 + n) * max(0, 1 - u / 2.2))
                    p.line([(x, -3.2), (x + 5, 3.0)], '#e9dfc8', .3)
                    p.poly([(x + 4, .5), (x + 15, .5), (x + 17, 4), (x + 15, 7.5), (x + 4, 7.5)], '#f4ecd8', k, edge=INK, ew=.35)
        for n in range(4):
            sx, sy = f.px(-34.5 + 23 * n + 9.8, 4)
            f.s.text('1871', sx, sy + 16, 44, (.16, .10, .06), eo((u - .14 * n) / .35), outline=0, shadow=False)
        big(f, 'court9', 'SOUVENIRS', GOLD, 160, share=.62)


# --- chapter 6: the tunnel, the janitor, the lake --------------------------------------------------------------
def tunnel_line(x):
    """Floor of the tunnel: down one ramp, under the river, up the other."""
    return -54 * ss((min(x + 300, 300 - x)) / 185)


def s_run(f, i0):
    i, c, t = f.i, N, f.t
    u = f.since(i)
    if i == c('run1'):
        stand(f, 0, mix(26, 22, eo(u / 3)), 895)
        f.sky(K.HOT, .2)
        K.ground(f, 'hot')
        K.street(f, 'blaze', -190, 2, 1, 0, 1.25, tone=(.62, .42, .38))
        K.flames(f, -60, 20, 10, 44, .9, 3, 8, 1.4)
        f.bloom(.45, 170)
        with f.world() as p:
            K.crowd(p, -50, 50, 1.2, 22, t, 1, 1, 6, speed=14, load=.5)
            x = (t * 13) % 130 - 62
            K.horse(p, x + 12, .2, 1.1, 1, '#4a3226', 1, t)
            p.line([(x + 14, 4.2), (x + 2, 3.2)], '#6a4a2c', .3)
            p.box(x - 7, 2.8, x + 5, 4.4, '#7c5a3a', edge=INK, ew=.14)
            for n in range(5):
                p.box(x - 6.6 + 2.2 * n, 4.4, x - 4.7 + 2.2 * n, 6.4 + 1.3 * R[n][2], ('#b9a06a', '#8a4a34', '#6d7f8c', '#c9bfa8', '#5d4a78')[n], edge=INK, ew=.12)
            for q in (x - 4.6, x + 3):
                K.wheel(p, q, 2, 2, -t * 7, '#b08a5e')
            K.crowd(p, -50, 50, -.6, 16, t, 1, 1, 16, speed=16, load=.6, h=5.9)
        K.embers(f, 90, 1.5, top=36)
        big(f, 'run1', 'RUN', RED, 230, share=.55, y=260)
    elif i == c('run2'):
        stand(f, mix(-20, 14, eo(u / 3.5)), mix(9.6, 8.6, eo(u / 3.5)), 800)
        f.sky(K.HOT, .2)
        K.ground(f, 'hot')
        K.street(f, 'blaze', -330, 1, 1, 0, 1.)
        K.flames(f, -300, -90, 6, 70, 1, 3, 11)
        K.street(f, 'skin', 102, 1, 3, 0, 1., tone=(.45, .32, .34))
        K.water(f, -92, 92, hot=.9)
        with f.world() as p:
            K.truss(p, -98, 98, 2.2, 17, part(f, 'run2', .5, 1.5) * .8)
            K.crowd(p, -98, 98, 4.0, 60, t, .5, 1, 8, speed=4, load=.45, h=5.6)
            K.crowd(p, -98, 98, 3.4, 34, t, .5, 1, 18, speed=3, load=.5, h=5.8)
        k = part(f, 'run2', .50, 1.0)
        if k > 0:
            K.flames(f, -96, mix(-90, -20, k), 15, 34 * k, 1, 5, 6, 2)
        f.bloom(.45, 170)
        K.embers(f, 90, 1.5, top=70)
        big(f, 'run2', 'JAMMED', RED, 180, share=.25) if t < at(f, 'run2', .5) else big(f, 'run2', 'ON FIRE', RED, 180, share=.62)
    elif i == c('run3'):
        stand(f, mix(-30, 0, eo(u / 4)), mix(3.6, 3.15, eo(u / 4)), 500)
        f.sky(K.HOT, .2)
        K.ground(f, 'hot')
        K.street(f, 'blaze', -600, 2, 1, 0, 1.)
        K.flames(f, -560, -130, 6, 78, 1, 3, 13)
        K.street(f, 'skin', 118, 2, 3, 0, 1., tone=(.45, .34, .38))
        K.water(f, -100, 100, top=-5, deep=-26, hot=.7)
        xs = np.linspace(-300, 300, 90)
        k = part(f, 'run3', .14, .8)
        with f.world() as p:
            K.truss(p, -104, 104, 2.2, 15, .8)
            floor = [(x, tunnel_line(x)) for x in xs]
            roof = [(x, min(4, tunnel_line(x) + 17)) for x in xs]
            p.poly(floor + roof[::-1], '#8a7a62', edge=INK, ew=3.2)
            p.poly([(x, y + 1.2) for x, y in floor] + [(x, y - 1.6) for x, y in roof[::-1]], '#33281f')
            for x in np.arange(-270, 271, 30):
                y = tunnel_line(x) + 13
                p.lamp(x, y, 17, (1, .78, .4), .75 * k)
                p.disc(x, y, 1.1, '#fff0c0')
            for n in range(54):
                x = -296 + ((n * 12.3 + t * 11) % 592)
                K.folk(p, x, tunnel_line(x) + 1.2, 9.5, ('shirt', 'dress', 'coat', 'green', 'blue', 'plum', 'work')[n % 7], lean=8, skin=n % 4, hair=n % 5, **K.stride(t, .8, 7, n))
        f.bloom(.4, 180)
        K.flames(f, -40, 60, 14, 26, .9, 9, 7, 1.2)
        f.hud('TUNNEL OPENED', 'JULY 4', '1871')
        f.tag('UNDER THE RIVER', 0, -72, GOLD, part(f, 'run3', .22), 60, 'c')
    elif i == c('run4'):
        stand(f, 0, 48, 895)
        f.sky([(-20, '#120d0a'), (0, '#1a130e'), (20, '#1a130e')])
        with f.world() as p:
            p.box(-24, 0, 24, 15, '#5a4838')
            for y in np.arange(0, 15, .7):                          # brick
                p.line([(-24, y), (24, y)], '#3a2c22', .06)
                for x in np.arange(-24 + (y * 10 // 7 % 2) * .8, 24, 1.6):
                    p.line([(x, y), (x, y + .7)], '#3a2c22', .05)
            p.box(-24, 13.4, 24, 18, '#2a2019', edge=INK, ew=.1)
            p.box(-24, -12, 24, 0, '#241a13')
            for x in np.arange(-20 - (t * 0), 25, 10):
                p.lamp(x, 10.6, 9, (1, .78, .38), .75 + .1 * math.sin(t * 9 + x))
                p.line([(x, 13.4), (x, 11.4)], '#15100c', .1)
                K.lantern(p, x, 10, .8, .4)
            K.crowd(p, -27, 27, 1.1, 15, t, .8, 1, 26, speed=6, load=.55)
            x = (t * 5.5) % 74 - 34
            K.horse(p, x + 12, .2, 1.05, 1, '#8c8378', .5, t * .7)
            p.box(x - 7, 2.8, x + 5, 4.4, '#7c5a3a', edge=INK, ew=.1)
            for n in range(4):
                p.box(x - 6.6 + 2.7 * n, 4.4, x - 4.3 + 2.7 * n, 6.2 + 1.3 * R[n + 9][2], ('#b9a06a', '#8a4a34', '#6d7f8c', '#c9bfa8')[n], edge=INK, ew=.1)
            for q in (x - 4.6, x + 3):
                K.wheel(p, q, 2, 2, -t * 2.7, '#b08a5e')
            K.crowd(p, -27, 27, -.3, 11, t, .8, 1, 36, speed=7, load=.6, h=5.9)
        f.bloom(.35, 180)
        big(f, 'run4', 'THE WAY OUT', GOLD, 160, share=.62)
    elif i == c('hud1'):
        x = mix(11, -1, cl(u / 3.2))
        stand(f, 0, 38, 895)
        f.sky(K.HOT, .2)
        K.ground(f, 'hot')
        f.art(K.downtown('blaze', 1), -120, 0, scale=.62, tone=(.66, .46, .40))
        K.flames(f, -34, 4, 10, 32, .9, 3, 7, 1.5)
        f.bloom(.4, 178)
        with f.world() as p:
            K.crowd(p, -30, 30, 1.1, 13, t, 1, 1, 7, speed=15, load=.5)
            p.lamp(x, 3.4, 8, (1, .9, .6), .5)
            K.folk(p, x, -.3, 6.3, 'sleeve', face=-1, skin=2, hair=2, hat='', lean=11, **K.stride(t, 1, 10))
        K.embers(f, 70, 1.5, top=24)
        f.tag('JOSEPH HUDLIN', x, 8.0, GOLD, part(f, 'hud1', .46), 56, 'c')
    elif i == c('hud2'):
        stand(f, mix(-6, -2, eo(u / 4)), mix(11, 13.5, eo(u / 4)), 890)
        f.sky(K.HOT, .2)
        K.ground(f, 'hot')
        f.art(K.downtown('blaze', 3), -290, 0, tone=(.8, .6, .55))
        f.art(K.downtown('blaze', 2), 52, 0, tone=(.8, .6, .55))
        with f.world() as p:
            K.palace(p, -44, 90, 4, 'skin', 14, lit=.2, mark=1)
            for q in (1, 2, 3):
                for n in range(0, 11, 2):
                    p.lamp(-40 + 8.2 * n, 2 + 13 * q + 5, 6, (1, .55, .16), .9)
            p.box(-5, 2, 5, 13, '#1c120d', edge='#e0d3b8', ew=.8)
        for n, (x, y) in enumerate(((-36, 21), (-20, 47), (12, 34), (34, 21), (28, 48))):
            K.flames(f, x - 3, x + 3, y, 15, 1, 30 + n, 4, 2.4)
        K.flames(f, -44, 46, 58, 34, 1, 3, 10, 1.6)
        v = cl(u / (.92 * (f.q[i][1] - f.q[i][0])))
        with f.world() as p:
            K.folk(p, mix(46, 2, v), 0 + 2 * ss((v - .85) / .1), 6.4, 'sleeve', face=-1, skin=2, hair=2, hat='', lean=11, **K.stride(t, 1, 10))
        f.bloom(.45, 170)
        K.embers(f, 80, 1.4, top=80)
        f.tag('BOARD OF TRADE', 0, 15.6, (.98, .92, .78), 1, 46, 'c')
    elif i == c('hud3'):
        stand(f, 0, 58, 905)
        f.sky([(-20, '#1a100b'), (0, '#4a2a18'), (16, '#7a3a18')])
        with f.world() as p:
            p.box(-20, -20, 20, 0, '#2a1a12')
            for n in range(5):                                        # shelves of ledgers
                x = -14.5 + 6.2 * n
                p.box(x - 2.6, 0, x + 2.6, 12, '#4a2e1c', edge=INK, ew=.14)
                for q in range(5):
                    p.box(x - 2.3, .6 + 2.25 * q, x + 2.3, 2.6 + 2.25 * q, '#2a1a10')
                    for m in range(6):
                        if (n, q) in ((2, 1), (2, 2)) and m > 1:
                            continue
                        p.box(x - 2.2 + .74 * m, .6 + 2.25 * q, x - 1.56 + .74 * m, 2.1 + 2.25 * q + .3 * R[(n * 30 + q * 6 + m) % 300][1], ('#8a3b2f', '#3d5a6a', '#b08a3c', '#4f6a48')[(m * 3 + q + n) % 4], edge=INK, ew=.04)
        K.flames(f, -18, -9, 0, 15, 1, 3, 3.4, 3)
        K.flames(f, -18, 18, 13.4, 5, .9, 5, 3, 1.6)
        K.smoke(f, -16, 16, 12, -4, .45, 5, 26, 4.5, '#3a2a26', 3)
        x = mix(-.6, 7.4, ss((u - .8) / 2.4))
        with f.world() as p:
            def books(q):
                for n in range(5):
                    q.box(-.02, -.06 + .055 * n, .24, -.01 + .055 * n, ('#8a3b2f', '#3d5a6a', '#b08a3c', '#4f6a48', '#8a3b2f')[n], edge=INK, ew=.010)
            K.folk(p, x, 0, 6.4, 'sleeve', skin=2, hair=2, hat='', lean=7, **{**K.stride(t, .7, 9), 'arm': (46, 50), 'arm2': (50, 46)}, hold=books)
        f.bloom(.45, 165)
        big(f, 'hud3', 'SAVE THE RECORDS', GOLD, 150, share=.05)
    elif i == c('hud4'):
        stand(f, 15, mix(29, 31, eo(u / 4)), 890)
        f.sky(K.CALM, 1)
        K.ground(f)
        K.street(f, 'skin', -210, 2, 3, 0, 1.0, tone=(.30, .30, .46))
        with f.world() as p:
            p.lamp(-24, 12, 26, (1, .42, .12), .4)
            K.house(p, -6, 42, 2, 'inside', 31)
            n = 0
            for fl in range(2):
                for g_ in range(3):
                    for m in range(3):
                        x = -2.6 + 13.8 * g_ + 2.7 * m
                        kid = m == 1
                        K.folk(p, x, 2.0 + 9.2 * fl, 3.6 if kid else 5.4, ('shirt', 'green', 'dress', 'blue', 'plum', 'work', 'kate')[n % 7], face=1 if n % 2 else -1, skin=(0, 1, 2, 3)[(g_ + fl) % 4] if g_ != 1 else 2, hair=n % 5, arm=(30, 40), nod=3 * math.sin(t * 2 + n))
                        n += 1
            K.folk(p, -11.5, 0, 5.8, 'dress', skin=2, hair=2, hat='bun', arm=(64, 20 + 8 * math.sin(t * 4)))
            K.folk(p, -19.5, 0, 5.6, 'plum', face=1, arm=(40, 50), lean=6)
            K.folk(p, -22.3, 0, 3.6, 'green', face=1)
        f.bloom(.4, 178)
        big(f, 'hud4', '5 FAMILIES', GREEN, 160, share=.50)
    elif i == c('lake1'):
        stand(f, mix(-36, -5, eo(u / 3)), 20, 820)
        f.sky([(-60, '#14101c'), (0, '#7a2f1a'), (24, '#3a1a20'), (80, '#150f1e'), (300, '#080912')], .5)
        K.street(f, 'blaze', -270, 1, 2, 2, .9)
        K.flames(f, -240, -48, 5, 60, 1, 3, 10, 1.2)
        K.smoke(f, -220, -50, 40, 60, .3, 4, 20, 20)
        lake(f, 8, 140)
        with f.world() as p:
            p.poly([(-300, 2), (-44, 2), (14, 1.0), (30, -3), (46, -12), (52, -90), (-300, -90)], '#6a4a34', edge='#8a6648', ew=.3)
            p.lamp(-40, 6, 60, (1, .45, .12), .35)
        with f.world() as p:
            K.crowd(p, -66, 14, 1.3, 26, t, 1, 1, 9, speed=11, load=.35)
        f.bloom(.4, 176)
        K.embers(f, 80, 1.5, top=50)
        big(f, 'lake1', 'NO MORE LAND', SKY, 160, share=.60)
    else:
        stand(f, mix(4, 0, u / 4), mix(22, 24, eo(u / 4)), 700)
        f.sky([(-60, '#14101c'), (0, '#a8401a'), (9, '#6a2418'), (26, '#2a141e'), (80, '#0c0a14')], .3)
        K.flames(f, -60, 60, 1.5, 24, 1, 3, 6, 1.3)
        with f.world() as p:
            for n, (a, b, c_, d) in enumerate(R[:46]):
                x = -50 + 100 * a
                p.box(x, 0, x + 2 + 2.4 * b, 1.6 + 5.4 * c_ ** 2, '#180c0e')
            p.box(-60, -1, 60, .5, '#150c0e')
        f.bloom(.4, 172)
        lake(f, -70, 70, hot=1, level=0.)
        people = [(-34 + 5.1 * n + 2 * R[n][0], -1.6 - 3.8 * R[n][1], n) for n in range(14)]
        with f.world() as p:
            for x, y, n in sorted(people, key=lambda q: -q[1]):
                wear = ('shirt', 'dress', 'plum', 'blue', 'green', 'gent', 'kate')[n % 7]
                base = y - 3.1 - 1.2 * R[n][2]
                p.c.save()
                p.c.rectangle(x - 6, y, 12, 14)
                p.c.clip()
                K.folk(p, x, base, 6.3, wear, face=-1 if n % 3 == 0 else 1, skin=n % 4, hair=n % 5, arm=(60, 50), arm2=(50, 60), nod=-4, hat='' if wear == 'gent' else None)
                p.c.restore()
                w = .2 * math.sin(t * 3 + n)
                p.disc(x, y, 1.9 + w, None, .7, edge='#ffb98a', ew=.14, squash=.16)
                p.disc(x, y, 3.0 + w, None, .35, edge='#ffb98a', ew=.10, squash=.16)
        big(f, 'lake2', 'IN LAKE MICHIGAN', SKY, 150, share=.10)


def lake(f, x0, x1, hot=.6, level=-1.2):
    """Open water to the right edge, mirroring the fire."""
    t = f.t
    bottom = f.cy - (H - f.mid) / f.z - 2
    with f.world() as p:
        q = [(x, level + .18 * math.sin(x * .5 + t * 2) + .12 * math.sin(x * 1.3 - t * 2.7)) for x in np.linspace(x0, x1, 90)]
        p.poly(q + [(x1, bottom), (x0, bottom)], p.shade(0, level, 0, bottom, [(0, K.mixc('#2f6a8c', '#b2481e', .62 * hot)), (.4, K.mixc('#173f5c', '#4a2028', .5 * hot)), (1, '#0a1a2c')]), .97)
        for n, (a, b, c_, d) in enumerate(R[:130]):
            x = x0 + (x1 - x0) * a
            y = mix(level - .4, bottom, b ** 1.5)
            w = (1.4 + 3.4 * c_) * (1 + 1.5 * b)
            p.line([(x, y), (x + w, y)], K.mixc('#9fd2ea', '#ffab5a', hot), .09 + .10 * b, .25 + .45 * (.5 + .5 * math.sin(t * 2.4 + d * 9)))


# --- chapter 7: the wooden roof ---------------------------------------------------------------------------
PUMPS = (27, 71, 115)


def waterworks(f, kind='inside', run=1., hot=.5, near=True, pumps=True, tone=None):
    """Tower and engine house, with the fire coming up from the left."""
    f.sky(K.HOT if hot > .7 else [(a, K.mixc(b, c_, hot)) for (a, b), (_, c_) in zip(K.CALM, K.HOT)], .5)
    K.ground(f, 'city' if hot < .7 else 'hot')
    if near:
        K.street(f, 'skin', -360, 1, 2, 0, 1., tone=(.45, .38, .50))
        K.street(f, 'skin', 172, 1, 3, 0, 1., tone=(.45, .38, .50))
    f.art(K.works(kind), 0, 0, tone=tone)
    if kind != 'skin' and pumps:
        with f.world() as p:
            for n, x in enumerate(PUMPS):
                K.pump(p, x, f.t + n * .7, run)


def s_water(f, i0):
    i, c, t = f.i, N, f.t
    u = f.since(i)
    if i == c('north1'):
        boom = at(f, 'north1', .88)
        x, z = f.track([(i, (-30, 6.4)), ((i, .5 * (f.q[i][1] - f.q[i][0])), (96, 9.6))], 1.2)[:2]
        stand(f, x, z, 800)
        f.sky(K.HOT, .2)
        K.ground(f, 'hot')
        f.art(K.downtown('blaze', 1), -500, 0)
        K.flames(f, -460, -84, 20, 96, 1, 3, 16)
        K.water(f, -78, 46, hot=.9)
        f.art(K.downtown('skin', 4, lit=.2), 150, 0, tone=(.48, .36, .40))
        v = t - boom
        with f.world() as p:
            p.box(54, 0, 300, 1.0, '#4a3a2c')
            p.line([(54, 1.2), (300, 1.2)], '#8a929d', .5)
            if v < .12:
                for n in range(2):                                # a tank car of the time: wooden flat, iron tank
                    q = 72 + 46 * n
                    for w in (4, 10, 28, 34):
                        K.wheel(p, q + w, 3, 1.7, 0, '#5a626c')
                    p.box(q, 4.2, q + 38, 6, '#6a4428', edge=INK, ew=.25)
                    p.box(q + 2, 6, q + 36, 15.5, p.shade(0, 6, 0, 15.5, [(0, '#2c3a44'), (.6, '#7f97a5'), (1, '#4a5f6c')]), edge=INK, ew=.3, r=3)
                    p.box(q + 16, 15.5, q + 22, 18.5, '#5f7886', edge=INK, ew=.25)
            for n in range(6):
                w = cl((t - boom + 1.25 + .27 * (5 - n)) / 1.25)       # the last one lands when the car blows up
                if 0 < w < 1:
                    K.plank(p, -70 + (168 + 9 * n) * w, 40 + 120 * w * (1 - w) - 24 * w, 8, 500 * w + 40 * n)
        f.bloom(.4, 175)
        for n in range(2):
            if v < .12:
                f.label('KEROSENE', 91 + 46 * n, 9.2, 5.6 * f.z, (1, .93, .78), fit=30 * f.z)
        if v > 0:
            f.shake(10 * max(0, 1 - v / .6))
            r = 16 + 46 * eo(v / .7)
            f.cloud([(112 + r * .9 * (a - .5) * 1.9, 12 + r * .8 * b, r * (.3 + .3 * c_)) for a, b, c_, _ in R[:36]], '#fff0a0', '#c93a10', .9)
            f.fire(112, 2, 70, 66 * eo(v / .5), 70 * eo(v / .4), 14, 1, 4)
            f.veil('#fff4d8', .8 * max(0, 1 - v / .22))
        K.embers(f, 90, 1.6, top=90)
    elif i == c('north2'):
        night_map(f, mix(-8, -4, eo(u / 2.4)), mix(18, 34, eo(u / 2.4)), mix(6, 7, eo(u / 2.4)), 560, minutes=mix(338, 372, u / 2.4))
        f.tag('NORTH SIDE', -18, 62, RED, part(f, 'north2', .30), 66, 'r')
        f.hud('AROUND', '2:30 AM', 'MONDAY', RED)
    elif i == c('water1'):
        stand(f, mix(0, 24, eo(u / 3)), mix(4.6, 5.3, eo(u / 3)), 880)
        waterworks(f, 'skin', hot=.35)
        with f.world() as p:
            p.lamp(-230, 20, 170, (1, .42, .12), .5)
            p.lamp(20, 40, 130, (.5, .8, 1), .16)
        f.bloom(.4, 175)
        K.embers(f, 60, 1.2, top=130)
        big(f, 'water1', 'ONE HOPE', SKY, 170, share=.45)
    elif i == c('water2'):
        stand(f, mix(18, 30, eo(u / 3)), mix(5.4, 6.1, eo(u / 3)), 870)
        peel = part(f, 'water2', .08, 1.1)
        waterworks(f, 'inside', hot=.35)
        if peel < 1:
            f.art(K.works('skin'), 0, 0, keep=(None, mix(152, -96, peel)))
        f.bloom(.35, 180)
        f.tag('THE ONLY PUMPS IN THE CITY', 71, 62, SKY, part(f, 'water2', .52), 56, 'c')
    elif i == c('water3'):
        f.view(mix(150, 0, eo(u / 3.6)), 0, 1.0, 560)
        f.sky([(-600, '#08121e'), (-60, '#123048'), (210, '#1a2650'), (600, '#0a0f26')], .6)
        with f.world() as p:
            bed = [(x, 90 - 190 * ss((x + 430) / 700)) for x in np.linspace(-440, 1100, 60)]
            p.poly([(-440, 90)] + [(-430, 90), (1100, 90)] + bed[::-1], p.shade(0, 90, 0, -110, [(0, '#3f93ba'), (1, '#123f5c')]))
            q = [(x, 90 + 3 * math.sin(x * .03 + t * 2)) for x in np.linspace(-430, 1100, 90)]
            p.line(q, '#bfe8fa', 4)
            p.poly([(-1400, 100), (-440, 92)] + bed + [(1100, -900), (-1400, -900)], '#4a3626', edge='#8a6a48', ew=3)
            p.line([(-700, 96), (-700, -210), (640, -236), (640, 60)], INK, 50)
            p.line([(-700, 96), (-700, -210), (640, -236), (640, 60)], '#8a6a52', 40)
            p.line([(-700, 96), (-700, -210), (640, -236), (640, 60)], '#1f6f9c', 26)
            path = [(640, 40), (640, -236), (-700, -210), (-700, 110)]
            for n in range(40):
                x, y = along(path, (n / 40 + t * .07) % 1)
                p.disc(x, y, 6, '#a9e8ff', .9)
            p.box(580, 20, 700, 130, '#7a5a3c', edge=INK, ew=5)            # the crib
            p.box(566, 130, 714, 146, '#a27a4c', edge=INK, ew=4)
            p.poly([(600, 146), (680, 146), (680, 196), (640, 224), (600, 196)], '#c9b79a', edge=INK, ew=4)
            p.box(630, 150, 650, 184, '#ffd27a', edge=INK, ew=3)
            with p.at(-786, 96, 0, 1.95):
                p.c.translate(70, 0)
                K.standpipe(p, True)
            with p.at(-690, 96, 0, 1.62):
                K.pumphouse(p, True, 1.)
        f.label('THE CRIB', 640, 244, 54, WHITE, dy=0)
        k = part(f, 'water3', .52, .6)
        f.arrow((0, -330), (-690, -330), SKY, 14, k)
        f.arrow((0, -330), (632, -330), SKY, 14, k)
        f.label('ALMOST 2 MILES', 0, -330, 84, SKY, k, dy=-22)
    elif i == c('water4'):
        x, z = f.track([(i, (70, 11.5)), ((i, .50 * (f.q[i][1] - f.q[i][0])), (256, 11.5))], 1.5)[:2]
        stand(f, x, z, 740)
        f.sky(K.CALM, .6)
        K.ground(f)
        K.street(f, 'skin', 172, 1, 3, 0, 1., tone=(.60, .62, .82))
        f.art(K.works('inside'), 0, 0)
        with f.world() as p:
            for n, x in enumerate(PUMPS):
                K.pump(p, x, t + n * .7, 1)
            p.line([(6, -12), (420, -12)], INK, 7)
            p.line([(6, -12), (420, -12)], '#7d8a94', 5.6)
            p.line([(6, -12), (420, -12)], '#1f6f9c', 3.6)
            for n in range(70):
                q = 6 + ((n * 6 + t * 42) % 414)
                p.disc(q, -12 + .9 * math.sin(n * 2.1), .55, '#bff0ff', .95)
            for n in range(5):                                       # hydrants on the main
                q = 176 + 37 * n
                p.line([(q, -10), (q, 0)], INK, 2.2)
                p.line([(q, -10), (q, 0)], '#1f6f9c', 1.2)
                K.hydrant(p, q, 0, 2.3, False)
                for a, b, c_, d in R[n * 9:n * 9 + 16]:
                    v = (a + t * 1.4) % 1
                    p.disc(q + 1.9 + 10 * v, 3.9 + 4 * v - 9.5 * v * v + b * v, .24 + .25 * c_, '#bff0ff', .9 * (1 - .5 * v))
        f.bloom(.35, 180)
        if t < at(f, 'water4', .5):
            big(f, 'water4', 'STEAM POWER', WHITE, 150, share=.06)
        else:
            big(f, 'water4', 'EVERY HYDRANT', SKY, 160, share=.62)
    elif i == c('water5'):
        g = mix(0, 66, eo((u - .3) / 2.4))
        stand(f, mix(-52, -60, eo(u / 3)), 9.4, 880, g)
        f.sky([(a + 20, K.mixc(b, c_, .3)) for (a, b), (_, c_) in zip(K.CALM, K.HOT)], .8)
        K.ground(f)
        f.art(K.works('skin'), 0, 0)
        with f.world() as p:
            for n in range(3):
                K.folk(p, -104 + 8 * n, 0, 5.8, ('gent', 'dress', 'shirt')[n], nod=-16, face=1)
        f.bloom(.3, 185)
        big(f, 'water5', 'BUILT TO LAST', WHITE, 150, share=.55)
    elif i == c('water6'):
        off = part(f, 'water6', .70, .5)
        lineup(f, 4, (.1, .1, .1, .1, 1), hidden=off < .5, k=f.k(i, 0, 1.2))
        if 0 < off < 1:
            f.veil('#ffffff', .7 * (1 - abs(2 * off - 1)))
        big(f, 'water6', 'SUSPECT 5', GOLD, 160, share=.04)
        if off >= .5:
            x = SPOT[4]
            with f.world() as p:
                k = .55 + .45 * math.sin(t * 7)
                with p.at(x - 142, -215, 0, 2.0):
                    p.c.translate(0, 6)
                    p.line([(-3, 38), (27, 50), (115, 50), (145, 38), (-3, 38)], GOLD, 3.4, k)
            f.label('THE ROOF', x, -88, 74, GOLD)
    elif i in (c('water7'), c('water8')):
        fall = i == c('water8')
        stand(f, mix(62, 76, eo(u / 4)) if not fall else mix(66, 84, eo(u / 3)), 11.4 if not fall else 8.6, 870, 10 if not fall else 0)
        waterworks(f, 'open', hot=.35 if not fall else .8, near=fall)
        with f.world() as p:
            K.timber_roof(p, True, 1)
            if not fall:
                k = .6 + .4 * math.sin(t * 6)
                p.line([(-3, 38), (27, 50), (115, 50), (145, 38), (-3, 38)], GOLD, 1.3, k)
        f.bloom(.35, 180)
        if not fall:
            big(f, 'water7', 'WOOD', RED, 220, share=.45, y=240)
        else:
            hit = at(f, 'water8', .78)
            w = cl((t - hit + 1.5) / 1.5)
            x, y = mix(-70, 74, w), 66 + 150 * w * (1 - w) - 12 * w
            if w < 1:
                with f.world() as p:
                    K.plank(p, x, y, 15, 420 * w)
                f.fire(x - 2, y, 20, 7, 9, 2.6, 1, 6)
            else:
                v = t - hit
                f.burst(74, 52, hit, 50, 30, '#ffb04a', .5, 1.1, seed=2)
                K.flames(f, 74 - 6 - 22 * ss(v / 2), 74 + 6 + 22 * ss(v / 2), 49, 12 + 16 * ss(v / 1.5), 1, 5, 5, 2)
                f.shake(5 * max(0, 1 - v / .4))
            K.embers(f, 90, 1.5, top=90)
            f.hud('SOME TIME AFTER', '3 AM', 'MONDAY', RED)
    elif i == c('water9'):
        t0 = at(f, 'water9', .34)
        v = max(0, t - t0)
        dy = -min(25., 46 * v * v)
        land = dy <= -24.9
        stand(f, 72, mix(9.2, 11.2, eo(u / 2)), 890)
        f.shake((1.5 if not land else 14 * max(0, 1 - (v - .74) / .8)))
        waterworks(f, 'open', run=0 if land else 1, hot=.9, pumps=False)
        with f.world() as p:
            for n, x in enumerate(PUMPS):
                K.pump(p, x, t + n * .7 if not land else t0 + .74 + n * .7, 1 if not land else .7, 1. if land else 0)
            if not land:
                K.timber_roof(p, True, 1, dy, .6)
            else:
                for n, (a, b, c_, d) in enumerate(R[60:92]):           # broken beams over the engines
                    x = 6 + 130 * a
                    p.line([(x, 1 + 17 * b), (x + 17 * (c_ - .5), 4 + 17 * b + 9 * (d - .3))], INK, 1.7)
                    p.line([(x, 1 + 17 * b), (x + 17 * (c_ - .5), 4 + 17 * b + 9 * (d - .3))], '#4a2412', 1.15)
        K.flames(f, 8, 134, 40 + dy if not land else 3, 32, 1, 5, 7, 1.7)
        if land:
            K.flames(f, 10, 132, 14, 34, .9, 15, 7, 1.2)
            f.burst(71, 14, t0 + .74, 120, 60, '#ffb04a', .6, 1.4, seed=8)
            K.smoke(f, 6, 136, 20, 60, .4, 6, 26, 15)
        f.bloom(.5, 170)
        big(f, 'water9', 'THE ENGINES STOP', RED, 150, share=.62)
    elif i == c('water10'):
        dry = part(f, 'water10', .45, 1.1)
        stand(f, mix(0, -2.5, eo(u / 3)), 45, 890)
        f.sky(K.HOT, .2)
        K.ground(f, 'hot')
        K.street(f, 'blaze', 8, 1, 1, 0, 1.)
        K.flames(f, 12, 60, 4, 30, 1, 3, 5.5, 2)
        f.bloom(.45, 172)
        with f.world() as p:
            p.lamp(16, 8, 30, (1, .45, .12), .5)
            sag = mix(0, 1, dry)
            hose = [(-34, .5), (-22, .45), (-15, .5), (-11.5, mix(3.2, 2.2, sag)), (-8.6, 3.7), (-5.8, mix(4.1, 3.2, sag))]
            p.line(hose, INK, mix(1.0, .5, sag))
            p.line(hose, '#c9b48a', mix(.72, .26, sag))
            for n, (x, h) in enumerate(((-13.6, 6.0), (-9.6, 6.1))):
                K.folk(p, x, 0, h, 'fire', arm=(mix(70, 46, sag), 20), arm2=(56, 30), nod=mix(0, 22, sag), lean=mix(-6, 4, sag), hair=n)
            K.folk(p, -18.5, 0, 6.0, 'fire', arm=(mix(40, 120, sag), 40), arm2=(20, 20), hair=3)
            force = 1 - dry
            for a, b, c_, d in R[:int(90 * force) + 5]:
                v = (a + t * 1.3) % 1
                if force > .04:
                    p.disc(-5.6 + 21 * v * force ** .5, 4.1 - .9 * sag + 13 * v * force - (9 + 5 * sag) * v * v + .9 * (b - .5) * v, .13 + .2 * d, '#d2f2ff', .9)
            if dry > .9:
                for n in range(3):
                    v = (t * 1.2 + n / 3) % 1
                    p.disc(-5.7, 3.1 - 3 * v * v, .14, '#9fdcf5', .9)
        K.embers(f, 70, 1.5, top=28)
        big(f, 'water10', 'NO WATER', RED, 190, share=.55)
    elif i == c('help1'):
        stand(f, 0, mix(17, 15.5, eo(u / 3)), 880)
        f.sky(K.CALM, 1)
        K.ground(f)
        sx = -(t * 46) % 84
        with f.world() as p:
            for n in range(5):                                        # poles and far trees rush by
                x = -130 + sx + 84 * n
                p.line([(x, 0), (x, 22)], '#1b1f33', .8)
                p.line([(x - 3, 20), (x + 3, 20)], '#1b1f33', .6)
            p.lamp(66, 9, 40, (1, .88, .55), .5)
            p.poly([(44, 9.6), (100, 15), (100, 1)], '#ffeeb0', .22)
            p.box(-100, 0, 100, 1.1, '#3a3028')
            p.line([(-100, 1.3), (100, 1.3)], '#aab2bd', .4)
            b = .1 * math.sin(t * 26)
            train(p, 20, 1.5 + b, t)
            for n in range(3):
                x = -8 - 25 * n
                p.box(x - 11, 3.4, x + 11, 4.5, '#6a4428', edge=INK, ew=.16)
                for q in (-8, 8):
                    K.wheel(p, x + q, 2.9, 1.4, -t * 20, '#6a727c')
                p.line([(x + 11, 3.9), (x + 14, 3.9)], INK, .4)
                K.steamer(p, x - .6, 4.5 + b, .98, 1, t, .2 * n, 0)
                K.folk(p, x + 9, 4.5 + b, 5.6, 'fire', face=1, arm=(20, 30), hair=n)
        K.smoke(f, 33, 36, 17, 20, .55, 3, 26, 4, '#aeb4c4', -50)
        f.bloom(.4, 172)
        big(f, 'help1', 'FROM MILWAUKEE', GOLD, 140, share=.05)
    elif i == c('help2'):
        stand(f, mix(.6, 0, eo(u / 3)), mix(58, 64, eo(u / 3)), 890)
        f.sky([(-60, '#2a1c1a'), (0, '#c9784a'), (6, '#8a5a58'), (18, '#4a3c5c')], .0)
        K.ground(f, 'ash')
        K.street(f, 'ruin', -200, 2, 5, 0, .8, tone=(.60, .50, .50))
        K.smoke(f, -16, 16, 1, 12, .25, 5, 18, 3, '#4a4040', 6)
        with f.world() as p:
            K.steamer(p, -11.4, 0, 1.05, 1, t, .3, 0)
            K.hydrant(p, 1.2, 0, 1.6, False)
            p.line([(-6.4, 3.4), (-3.6, .3), (-.6, .3), (.4, 1.6), (.7, 2.7)], INK, .5)
            p.line([(-6.4, 3.4), (-3.6, .3), (-.6, .3), (.4, 1.6), (.7, 2.7)], '#c9b48a', .26)
            K.folk(p, 4.2, 0, 6.0, 'fire', face=-1, arm=(58 + 14 * math.sin(t * 6), 40), arm2=(50, 40), lean=14, nod=16)
            K.folk(p, 8.6, 0, 6.1, 'fire', face=-1, arm=(128, 42), arm2=(10, 16), hair=3, nod=4)
            p.line([(2.2, 4.4), (3.3, 4.2)], '#5a626c', .22)
            v = (t * .9) % 1
            if v < .8:
                p.disc(2.75, 2.6 - 2.5 * (v / .8) ** 2, .13, '#9fdcf5', .95)
        big(f, 'help2', 'DRY', RED, 230, share=.72, y=250)
    elif i == c('water11'):
        m = mix(385, 1480, eo(u / (1.05 * (f.q[i][1] - f.q[i][0]))) ** 1.2)
        night_map(f, mix(-6, -12, eo(u / 4)), mix(40, 56, eo(u / 4)), mix(5.6, 4.9, eo(u / 4)), 560, .46, m)
        clock = 21 * 60 + m
        h, mm = int(clock // 60) % 24, int(clock % 60)
        f.hud('MONDAY, OCTOBER 9', f'{h % 12 or 12}:{mm // 10 * 10:02d} {"PM" if h >= 12 else "AM"}', 'NO WATER', RED)
        K.spot(f, *K.PLACE['works'], SKY, 3)
        f.tag('WATERWORKS', K.PLACE['works'][0] + 6, K.PLACE['works'][1], SKY, 1 - part(f, 'water11', .5), 48)
    elif i == c('melt1'):
        f.view(0, 0, 10, 560)
        f.sky([(-60, '#1a0d0a'), (-31, '#3a1a10'), (-30, '#5a2414'), (60, '#1c0c0a')])
        k = part(f, 'melt1', .10, 1.6)
        g = part(f, 'melt1', .58, 1.0)
        with f.world() as p:
            p.box(-100, -60, 100, -28, '#2a1a14', edge=INK, ew=.6)
            p.lamp(0, -20, 70, (1, .42, .12), .5)
            for n, x in enumerate((-60, -36)):                      # two cups, sagging
                d = k * (1 - .2 * n)
                body = [(x - 9, 0 - 7 * d), (x + 9, 1 - 11 * d), (x + 8 + 3 * d, -16 - 3 * d), (x + 5 + 5 * d, -27), (x - 5 - 5 * d, -27), (x - 8 - 2 * d, -15 - 4 * d)]
                p.line([(x + 8, -5 - 6 * d), (x + 14 - 3 * d, -8 - 7 * d), (x + 9 + 2 * d, -17 - 5 * d)], INK, 3.4)
                p.line([(x + 8, -5 - 6 * d), (x + 14 - 3 * d, -8 - 7 * d), (x + 9 + 2 * d, -17 - 5 * d)], K.mixc('#f4efe2', '#ffb36a', .7 * k), 2)
                p.poly(body, K.mixc('#f4efe2', '#ffb36a', .7 * k), edge=INK, ew=.7)
                p.line([(x - 8.4, -5 - 6 * d), (x + 8.6, -5 - 10 * d)], '#3d6a9a', 1.1)
                p.box(x - 13, -28.6, x + 13, -27, K.mixc('#f4efe2', '#ffb36a', .6 * k), edge=INK, ew=.5)
            for n in range(9):                                      # marbles becoming one
                a, b = R[n][0], R[n][1]
                x0, y0 = 20 + 6.6 * n, -24.5
                x1, y1 = 45 + (n % 4 - 1.5) * 6.2, -24 + (n // 4) * 5.6
                x, y = mix(x0, x1, g), mix(y0, y1, g)
                p.disc(x, y, 3.5 + .5 * g, ('#4aa0c8', '#c9423a', '#4aa85a', '#d9b04a')[n % 4], edge=INK, ew=.5 * (1 - .6 * g))
                p.disc(x - 1, y + 1.2, .9, '#ffffff', .8)
                if g > .4:
                    p.lamp(x, y, 7, (1, .5, .15), .5 * (g - .4))
        K.flames(f, -96, 96, -29, 13, .8, 4, 5, .8)
        f.bloom(.5, 170)
        f.label('TEACUPS', -46, 17, 80, GOLD, part(f, 'melt1', .16))
        f.label('MARBLES', 46, 17, 80, GOLD, part(f, 'melt1', .60))
    elif i in (c('water12'), c('water14')):
        f.view(0, 0, 10, 560)
        desk(f)
        no = i == c('water14')
        with f.world() as p:
            K.sheetpaper(p, 0, -4, 92, 104, -2 if not no else 2, 16, head=.34)
            if not no:
                K.quill(p, 58, -14, 1.2)
            else:
                for n in range(7):                                  # the money that was not spent
                    k = eo((t - at(f, 'water14', .60) - .07 * n) / .3)
                    if k > 0:
                        x, y = 64 + 6 * math.sin(n * 2.4), -34 + 5.2 * n + 30 * (1 - k)
                        p.disc(x, y, 9, '#d9a640', k, edge=INK, ew=.6, squash=.36)
                        p.disc(x, y + .8, 7, '#ffdf94', k, squash=.34)
        sx, sy = f.px(0, 37)
        f.s.text('FIRE DEPARTMENT', sx, sy, 84, (.12, .09, .06), outline=0, shadow=False, fit=780)
        f.s.text('TO THE CITY OF CHICAGO', sx, sy + 62, 44, (.30, .22, .16), outline=0, shadow=False, fit=780)
        if not no:
            stamp(f, 'WARNING', 960, 620, 150, ORANGE, -8, part(f, 'water12', .62, .2))
        else:
            stamp(f, 'NO', 960, 600, 300, RED, -10, part(f, 'water14', .16, .2))
            f.label('HIGHER TAXES?', 64, 14, 62, GOLD, part(f, 'water14', .66), fit=540)
    else:                                                           # water13: what they asked for
        f.view(0, 0, 1, 560)
        f.sky([(-600, '#0d2338'), (600, '#163a58')])
        with f.world() as p:
            for x in range(-960, 961, 60):
                p.line([(x, -560), (x, 560)], '#3f6f94', 1.2, .35)
            for y in range(-540, 541, 60):
                p.line([(-960, y), (960, y)], '#3f6f94', 1.2, .35)
            k = [part(f, 'water13', v, .35) for v in (.22, .46, .70)]
            if k[0] > 0:
                for n in range(3):
                    K.hydrant(p, -690 + 120 * n, -150 - 20 * (n == 1), 76 * k[0], True)
            if k[1] > 0:
                for n, r_ in enumerate((60, 118)):
                    x = -110 + 200 * n
                    p.disc(x, -30, r_ * k[1], '#8a949e', edge=INK, ew=6)
                    p.disc(x, -30, r_ * .78 * k[1], '#1f6f9c', edge=INK, ew=4)
            if k[2] > 0:
                for n in range(2):
                    with p.at(640, 30 - 190 * n + 6 * math.sin(t * 2 + n), 2 * math.sin(t * 1.5 + n), 4.3 * k[2]):
                        p.poly([(-42, 7), (-36, -6), (34, -6), (46, 9)], '#9a3a2c', edge=INK, ew=1)
                        p.box(-24, 7, 12, 18, '#efe6cf', edge=INK, ew=.9)
                        p.box(-10, 18, -2, 34, '#33363e', edge=INK, ew=.9)
                        p.line([(22, 9), (28, 16)], '#d9a640', 2.4)
                        for q in range(12):
                            v = (q / 12 + t * 1.1) % 1
                            p.disc(28 + 20 * v, 16 + 16 * v - 17 * v * v, 1.3, '#bff0ff', .9)
        for n, (x, text) in enumerate(((-570, 'MORE HYDRANTS'), (0, 'BIGGER PIPES'), (620, '2 FIREBOATS'))):
            f.label(text, x, -290, 66, GOLD, k[n])
        big(f, 'water13', 'THEY HAD ASKED', WHITE, 140, share=.02)


def train(p, x, y, t):
    """A small wood-burning locomotive, nose to the right at about x + 26."""
    for q, r_ in ((2, 2.9), (9, 2.9), (18, 1.6), (23, 1.6)):
        K.wheel(p, x + q, y + r_ - .2, r_, -t * 12, '#a8322a', 12)
    a = t * 12
    p.line([(x + 2 + 1.6 * math.cos(-a), y + 2.7 + 1.6 * math.sin(-a)), (x + 9 + 1.6 * math.cos(-a), y + 2.7 + 1.6 * math.sin(-a))], '#d9dde3', .5)
    p.box(x + 3, y + 5, x + 25, y + 10, p.shade(0, y + 5, 0, y + 10, [(0, '#16181d'), (.6, '#5a6470'), (1, '#2a2f38')]), edge=INK, ew=.2)
    p.box(x - 5, y + 3.6, x + 4, y + 13, '#7c2f28', edge=INK, ew=.2)
    p.box(x - 3.4, y + 8, x + 2, y + 11.6, '#ffd27a', edge=INK, ew=.16)
    p.box(x - 6.2, y + 13, x + 5.2, y + 14, '#2a1c16', edge=INK, ew=.16)
    p.box(x + 11, y + 10, x + 13.4, y + 12.6, '#d9a640', edge=INK, ew=.14)
    p.poly([(x + 20, y + 10), (x + 22.6, y + 10), (x + 24.6, y + 15.6), (x + 18, y + 15.6)], '#23262d', edge=INK, ew=.2)
    p.poly([(x + 25, y + .2), (x + 31, y + .2), (x + 25, y + 4.6)], '#a8322a', edge=INK, ew=.2)
    p.box(x + 23.6, y + 10, x + 26.4, y + 12.4, '#d9a640', edge=INK, ew=.16)
    p.disc(x + 26.4, y + 11.2, .9, '#fff6d0', edge=INK, ew=.12)


# --- chapter 8: two washtubs ------------------------------------------------------------------------------
def mourning(f, t, lights=46):
    """Dusk on the prairie: small lights, one for many."""
    f.sky([(-60, '#0c0f1a'), (0, '#3a3450'), (7, '#232744'), (26, '#0f1430'), (60, '#080b1c')], .9)
    with f.world() as p:
        p.box(-80, -60, 80, 0, '#12131c')


def refugees(p, t, x0, x1, n=9, y=0.):
    """Families resting in the open with what they carried."""
    for k in range(n):
        x = x0 + (x1 - x0) * (k + .5) / n
        a, b, c_, d = R[k + 11]
        if k % 3 == 1:                                              # a sheet over two poles
            p.poly([(x - 5, y), (x, y + 6.4), (x + 5, y)], ('#b9ac90', '#9aa0a8', '#a98f72')[k % 2], edge=INK, ew=.14)
            p.poly([(x - 1.5, y), (x, y + 4.2), (x + 1.5, y)], '#2a2430', edge=INK, ew=.1)
        else:
            p.box(x - 3.4, y, x - .9, y + 1.9, '#7a5638', edge=INK, ew=.1)
            p.disc(x + 2.9, y + .9, 1.0, '#a08a62', edge=INK, ew=.1, squash=.8)
            K.folk(p, x - 2.1, y + .2, 5.5, ('shirt', 'dress', 'plum', 'coat', 'green')[k % 5], leg=(82, -84), leg2=(74, -78), arm=(30, 60), arm2=(26, 50), nod=16 + 3 * math.sin(t * 1.3 + k), skin=k % 4, hair=k % 5)
            K.folk(p, x + .9, y, 3.5, ('green', 'blue')[k % 2], face=-1, arm=(40, 40), skin=k % 4, hair=(k + 2) % 5, nod=8)


def s_end(f, i0):
    i, c, t = f.i, N, f.t
    u = f.since(i)
    L_ = f.q[i][1] - f.q[i][0]
    if i == c('end1'):
        v = eo(u / 2.0)
        night_map(f, -6, 50, 3.5, 520, .40, mix(0, 1560, v))
        f.hud('BURNING FOR ABOUT', f'{int(round(30 * v))} HOURS', colour=RED)
        K.spot(f, *K.PLACE['barn'], GOLD, 3.4)
        f.tag("O'LEARY'S BARN", -36, -55, GOLD, 1, 46, 'r')
        k = part(f, 'end1', .66, .3)
        f.tag('CITY LIMITS', -24, 152, WHITE, k, 46, 'r')
    elif i == c('end2'):
        stand(f, mix(-16, 22, eo(u / 4)), 12.5, 880)
        f.sky(K.HOT, .5)
        K.ground(f, 'hot')
        f.art(K.row('ruin', 5), -268, 0, scale=1.2, tone=(.6, .45, .42))
        with f.world() as p:
            K.house(p, -8, 22, 1, 'blaze', 9)
            for n, (a, b, c_, d) in enumerate(R[:110]):               # the prairie begins
                x = 24 + 130 * a
                for w in (-.6, .1, .7):
                    p.line([(x, 0), (x + w + .8 + .6 * math.sin(t * 2.4 + d * 9), 1.4 + 1.8 * b)], '#6a5a34', .2)
            for n, x in enumerate((46, 68, 82)):
                p.line([(x, 0), (x, 8 + 2 * n % 3)], '#2a1c16', 1.0)
                for a, b, c_, d in R[n * 9:n * 9 + 9]:
                    p.disc(x + 9 * (a - .5), 10 + 5 * b, 2.4, K.mixc('#3a4430', '#5a5a34', c_), edge=INK, ew=.14)
        low = mix(1, .35, cl(u / L_))
        K.flames(f, -12, 18, 3, 34 * low, 1, 3, 6.5 * mix(.8, 1, low), 2)
        K.smoke(f, -60, 16, 14, 46, .34, 4, 26, 11, '#3a2a28', 20)
        f.bloom(.45, 172)
        K.embers(f, 50, 1, top=44)
        big(f, 'end2', 'NOTHING LEFT TO BURN', GOLD, 140, share=.55)
    elif i == c('end3'):
        stand(f, 0, mix(21, 24, eo(u / 2.6)), 890)
        f.sky([(-60, '#15161c'), (0, '#59606c'), (20, '#3a414e'), (60, '#232834')], 0)
        K.ground(f, 'ash')
        K.street(f, 'ruin', -250, 2, 4, 0, 1.0, tone=(.66, .68, .74))
        K.smoke(f, -50, 50, 2, 24, .30, 5, 30, 7, '#8a8f98', 5)
        with f.world() as p:
            for n, x in enumerate((-22, -13.5, -7.5, 6, 11.5, 22)):
                K.folk(p, x, 0, 5.8 if n != 2 else 3.8, ('shirt', 'dress', 'green', 'fire', 'work', 'plum')[n], nod=-24, arm=(118, 30) if n in (0, 3, 5) else (30, 30), arm2=(104, 40) if n in (0, 3) else (10, 20), face=1 if n % 2 else -1, skin=n % 4, hair=n % 5)
            for n, (a, b, c_, d) in enumerate(R):
                y = 41 - ((b + t * (1.3 + .5 * c_)) % 1) * 42
                x = -42 + 84 * a + .5
                p.line([(x, y), (x - .25, y + 1.7)], '#cfe0ee', .07, .75)
        big(f, 'end3', 'RAIN', SKY, 210, share=.58, y=240)
    elif i == c('end4'):
        half = at(f, 'end4', .52)
        stand(f, mix(-4, 4, eo(u / 5)), 25, 870)
        mourning(f, t)
        with f.world() as p:
            for a, b, c_, d in R[:26]:                                # the glow of the city behind them
                p.lamp(-44 + 88 * a, .4, 3 + 4 * b, (1, .5, .2), .22)
            refugees(p, t, -40, 40, 9)
            for n in range(5):
                x = -32 + 16 * n
                K.lantern(p, x, 0, 1.1, 1)
        if t > half:
            f.veil('#04050a', .70 * ss((t - half) / .7))
        f.bloom(.4, 172)
        big(f, 'end4', '100,000 HOMELESS', GOLD, 140, share=.03) if t < half else f.big(i, 'ABOUT 300 DEAD', 470, 130, WHITE, None, half - f.q[i][0] + .15)
    elif i in (c('house1'), c('house2')):
        two = i == c('house2')
        x = f.track([(c('house1'), (92,)), (c('house2'), (29,))], 1.5)[0]
        stand(f, x, mix(23, 21, ss((92 - x) / 60)), 880)
        ash(f)
        with f.world() as p:
            a, b = K.BARN
            p.lamp(a + 10, 2, 11, (1, .45, .15), .35 + .1 * math.sin(t * 3))
        f.bloom(.3, 185)
        if two:
            big(f, 'house2', 'STILL THERE', GREEN, 170, share=.58)
        else:
            f.tag('THE BARN', 77, 10, WHITE, part(f, 'house1', .45), 50, 'c')
    elif i == c('house3'):
        stand(f, 0, mix(112, 124, eo(u / 2)), 880)
        f.sky(K.ASH, 0)
        K.ground(f, 'ash')
        f.art(K.place('day'), -12, 0, scale=1.)
        with f.world() as p:
            p.box(-20, -.05, 20, 14, '#1a1412', .34)
            k = [part(f, 'house3', .44, .25), part(f, 'house3', .62, .25)]
            for n, x in enumerate((-3.0, 3.0)):
                if k[n] > 0:
                    K.tub(p, x, 4 * (1 - eo(k[n])), 1.35, 1, t)
            for a, b, c_, d in R[:30]:
                v = (a + t * .5) % 1
                if k[1] >= 1:
                    p.disc((-3.0 if b < .5 else 3.0) + 2 * (c_ - .5), 2.2 + 1.2 * math.sin(math.pi * v) * d, .05, '#d2f2ff', .9 * (1 - v))
        big(f, 'house3', '2 WASHTUBS', SKY, 180, share=.52)
    elif i == c('house4'):
        stand(f, mix(20, 26, eo(u / 4)), mix(19.5, 21, eo(u / 4)), 890)
        f.sky(K.HOT, .2)
        K.ground(f, 'hot')
        K.street(f, 'blaze', 84, 1, 2, 0, 1.3)
        K.flames(f, 52, 120, 5, 46, 1, 3, 8, 1.5)
        f.art(K.place('burned'), 0, 0, tone=(1, .88, .80))
        K.flames(f, 64, 90, 0, 24, 1, 9, 5, 1.8)
        with f.world() as p:
            p.box(0, 1.5, 24, 12.2, '#4aa8d8', .14)
            p.box(24, 1.5, 46, 10.6, '#4aa8d8', .14)
            for n, (a, b, c_, d) in enumerate(R[:70]):
                x = .6 + 45 * a
                y = (16 if x < 24 else 14) - ((b + t * .35) % 1) * 13
                p.line([(x, y), (x, y - .9)], '#bfeaff', .11, .8)
            K.hydrant(p, -15.5, 0, 1.3)
            K.tub(p, -11.8, 0, 1.15, 1, t)
            K.hydrant(p, 17.0, 0, 1.3)
            K.tub(p, 20.7, 0, 1.15, 1, t)
            for n, (x, top) in enumerate(((.6, 13), (9.6, 15), (26.4, 13), (36.4, 13))):
                a = (t * .95 + n * .27) % 1
                th = ss(a / .35) * (1 - ss((a - .55) / .4))
                def pail(q):
                    q.poly([(-.05, -.14), (.05, -.14), (.07, 0), (-.07, 0)], '#8a949e', edge=INK, ew=.012)
                K.folk(p, x, 0, 5.8, ('shirt', 'work', 'blue', 'coat')[n], arm=(40 + 90 * th, 16), arm2=(30 + 80 * th, 20), lean=-8 * th, hair=n, skin=n % 2, hold=pail)
                if .28 < a < .95:
                    w = (a - .28) / .67
                    for b, c_, d, e in R[n * 40:n * 40 + 40]:
                        v = cl(w * 1.25 - .25 * e)
                        y = 7.4 + (top + 2.5) * v * 1.55 - (top + 2.5) * v * v * 1.05 + 1.5 * (c_ - .5) * (.4 + v)
                        p.disc(x + 1.9 + (1.0 + 5.2 * b) * v, y, .20 + .30 * d, ('#d2f2ff', '#8fdcff')[int(e * 2)], .95 * (1 - .35 * v))
        f.bloom(.4, 178)
        K.embers(f, 70, 1.4, top=40, x0=40, x1=90)
        big(f, 'house4', 'KEEP IT WET', SKY, 160, share=.55)
    elif i == c('house5'):
        stand(f, mix(38, 44, eo(u / 3)), 16.5, 890)
        f.sky(K.HOT, .2)
        K.ground(f, 'hot')
        K.street(f, 'skin', -250, 1, 2, 0, 1.0, tone=(.42, .30, .32))
        f.art(K.place('burned'), 0, 0, tone=(1, .88, .80))
        K.smoke(f, 84, 104, 22, 30, .34, 4, 26, 9, drift=50)
        for n in range(5):                                           # the flames lean away from the house
            f.fire(74 + 7 * n, 1 + 4.5 * n, 46, 20, 13, 5.5, 1, n + 1, 1.5)
        f.bloom(.45, 172)
        K.embers(f, 70, 2, top=46, x0=62, x1=130)
        k = part(f, 'house5', .30, .5)
        for n, y in enumerate((23, 31)):
            w = 3 * math.sin(t * 4 + n)
            f.arrow((7 + w + 4 * n, y), (47 + w + 4 * n, y), SKY, 26, k)
        f.label('WIND', -11, 27, 110, SKY, k, 'l', dy=38)
    elif i == c('house6'):
        second = t > at(f, 'house6', .52)
        f.view(0, 0, 1, 560)
        f.sky([(-600, '#10131c'), (600, '#1c2233')])
        with f.world() as p:
            p.box(-960, -560, -6, 560, '#3a1a14')
            p.box(6, -560, 960, 560, '#173246' if second else '#0e141d')
            for n in range(17):                                      # seventeen engines
                r_, q = divmod(n, 6)
                K.steamer(p, -835 + 140 * q, 130 - 118 * r_, 8.4, 1, t, .2 * n, 1)
        with f.world() as p:
            p.lamp(-480, -240, 420, (1, .42, .12), .5)
        f.fire(-480, -300, 70, 210, 880, 50, 1, 4, 1.2)
        k = part(f, 'house6', .54, .3)
        if k > 0:
            with f.world() as p:
                with p.at(480 - 23 * 13.5, -215, 0, 13.5):
                    K.cottage(p, 0, .6, t, False)
                for n in range(2):
                    K.tub(p, 330 + 300 * n, -290, 62 * eo(k), 1, t)
        with f.world() as p:
            p.box(-6, -560, 6, 560, '#05070c')
        f.label('17 ENGINES', -480, 300, 92, RED, dy=0)
        f.label('CITY LOST', -480, 300, 64, WHITE, dy=76)
        f.label('2 WASHTUBS', 480, 300, 92, SKY, k)
        f.label('HOUSE SAVED', 480, 300, 64, GREEN, k, dy=76)
    elif i == c('house7'):
        stand(f, mix(4, 10, eo(u / 3)), 24, 885)
        ash(f)
        with f.world() as p:
            p.box(-60, 0, 120, 60, '#241a18', .22)
            for n in range(9):
                x = -33 + 3.5 * n
                K.folk(p, x, -.5 - .25 * (n % 3), 5.8 - .3 * (n % 2), ('gent', 'dress', 'shirt', 'plum', 'work', 'coat', 'green', 'blue', 'gent')[n], arm=(92 + 5 * math.sin(t * 5 + n), 0) if n % 2 == 0 else (30, 40), arm2=(10, 20), lean=5, hair=n % 5, skin=n % 4, nod=3 * math.sin(t * 4 + n))
        big(f, 'house7', 'GUILTY?', RED, 190, share=.55)
    elif i == c('house8'):
        stand(f, 0, mix(74, 80, eo(u / 3)), 895)
        f.sky([(-60, '#14141c'), (0, '#3a3a48'), (14, '#1e1f2c')], 0)
        K.ground(f, 'ash')
        with f.world() as p:
            p.poly([(-1.4, 16), (1.4, 16), (5.4, 0), (-5.4, 0)], '#fff2c4', .15)
            K.folk(p, 0, 0, 5.9, 'kate', arm=(30, 88), arm2=(24, 96), nod=22, hair=0)
            for n in range(8):                                       # everyone points at her
                left = n < 4
                x = (-11.6 + 2.3 * n) if left else (4.8 + 2.3 * (n - 4))
                K.folk(p, x, -.3, 6.3 + .3 * (n % 2), 'shade' if n % 2 else 'shadeskirt', face=1 if left else -1, arm=(94 + 4 * math.sin(t * 5 + n * 2), 0), arm2=(20, 20), lean=6, hat=('top', 'bonnet', 'bowler', 'bonnet')[n % 4])
        for n, w in enumerate(('POOR', 'IRISH', 'IMMIGRANT')):
            k = part(f, 'house8', .18 + .16 * n, .2)
            stamp(f, w, (420, 960, 1500)[n], 250, 92, RED if n % 2 else ORANGE, (-7, 4, 8)[n], k)
    elif i == c('house9'):
        stand(f, 1.5, 62, 895)
        f.sky(K.CALM, .7)
        K.ground(f)
        with f.world() as p:
            p.box(-7, 0, 20, 30, '#7c5c40', edge=INK, ew=.16)
            for y in np.arange(.6, 20, .75):
                p.line([(-7, y), (20, y)], '#5f442e', .07)
            p.box(-5, 0, 0, 8.4, '#3a2618', edge='#e6dcc4', ew=.4)
            p.box(-4.4, 4.6, -.6, 7.8, '#4c3422', edge=INK, ew=.08)
            p.box(-4.4, .7, -.6, 4.0, '#4c3422', edge=INK, ew=.08)
            p.disc(-.55, 4.2, .22, '#d9b04a', edge=INK, ew=.05)
            p.box(5, 3.4, 10.6, 9.8, '#ffcf7a', edge='#e6dcc4', ew=.45)       # curtains drawn, a figure behind them
            p.c.save()
            p.c.rectangle(5, 3.4, 5.6, 6.4)
            p.c.clip()
            K.folk(p, 7.9, 1.5, 6.6, 'shadeskirt', face=-1, hat='bun', arm=(20, 30))
            p.c.restore()
            p.poly([(5.2, 9.7), (7.1, 9.7), (6.5, 3.5), (5.2, 3.5)], '#b9a684', .96, edge=INK, ew=.07)
            p.poly([(10.4, 9.7), (8.5, 9.7), (9.1, 3.5), (10.4, 3.5)], '#b9a684', .96, edge=INK, ew=.07)
            p.lamp(7.8, 6.6, 8, (1, .82, .45), .28)
            kn = .5 + .5 * math.sin(t * 9)
            K.folk(p, -7.6, 0, 6.0, 'coat', arm=(92 + 12 * kn, 24), arm2=(30, 70), hair=1)
            K.folk(p, -10.9, 0, 6.1, 'gent', hat='bowler', arm=(50, 60), arm2=(40, 70), hair=3)
            for x, y in ((-5.5, 4.0), (-8.9, 4.0)):
                p.box(x - .5, y - .1, x + .6, y + 1.2, '#f4ecd8', edge=INK, ew=.05)
        f.bloom(.35, 180)
        big(f, 'house9', 'NO COMMENT', WHITE, 150, share=.30)


# --- chapter 9: the worse fire --------------------------------------------------------------------------------
@functools.lru_cache(None)
def region():
    """Lake Michigan and its shores, in miles from Chicago, north is up. Simplified."""
    west = [(6, -60), (2, -20), (0, 0), (-8, 40), (-9, 85), (-8, 120), (-2, 150), (10, 182), (24, 208), (36, 228), (40, 240), (30, 236), (18, 214), (4, 190), (-9, 176), (-20, 182), (-12, 205), (0, 226), (14, 252), (30, 280), (60, 300)]
    east = [(120, 300), (128, 260), (110, 220), (92, 190), (84, 150), (80, 110), (72, 60), (52, 10), (34, -14), (14, -26)]

    def paint(p):
        p.box(-380, -140, 430, 340, '#4f6b46')
        for a, b, c_, d in R[:380]:
            x, y = -380 + 810 * a, -140 + 480 * b
            p.poly([(x - 4, y), (x, y + 9 + 4 * c_), (x + 4, y)], K.mixc('#3f5a3c', '#2f4a36', d))
        p.poly(west[2:] + east + [(14, -26), (2, -14)], '#6fa9c6', edge='#2f5a72', ew=2)
        for a, b, c_, d in R[:60]:
            x, y = 10 + 56 * a, 5 + 220 * b
            p.line([(x, y), (x + 6 + 5 * c_, y)], '#a3d2e6', .8)
    return Art(-380, -140, 430, 340, 4, paint, grain=.05, seed=6)


CHI, PESH = (-3, 0), (-16, 208)


def sawtown(f, t, lit=True, burning=0.):
    with f.world() as p:
        if not burning:
            K.house(p, -52, 30, 2, 'skin', 77, tone='#8a6a48')
            K.house(p, -16, 18, 1, 'skin', 78, tone='#7c6a50')
            K.house(p, 8, 20, 1, 'skin', 79, tone='#94806a')
            p.box(-40, 30, -37, 46, '#6a4a3a', edge=INK, ew=.2)
            for n in range(15):                                       # logs, sawn and waiting
                r_ = 0 if n < 6 else 1 if n < 11 else 2
                q = n if n < 6 else n - 6 if n < 11 else n - 11
                x, y = 38 + 3.9 * q + 1.95 * r_, 1.9 + 3.3 * r_
                p.disc(x, y, 1.9, '#b98a54', edge=INK, ew=.2)
                p.disc(x, y, 1.1, None, edge='#8a5f34', ew=.16)
                p.disc(x, y, .5, None, edge='#8a5f34', ew=.14)
            for n in range(5):
                K.folk(p, -22 + 13 * n, 0, 5.7, ('work', 'dress', 'shirt', 'green', 'work')[n], face=1 if n % 2 else -1, **K.stride(t, .5, 5, n))


def s_pesh(f, i0):
    i, c, t = f.i, N, f.t
    u = f.since(i)
    if i in (c('pesh1'), c('pesh2')):
        two = i == c('pesh2')
        k = part(f, 'pesh1', .55, .8)
        cy, z = f.track([(c('pesh1'), (40, 4.4)), ((c('pesh1'), .5 * (f.q[c('pesh1')][1] - f.q[c('pesh1')][0])), (110, 2.75)), (c('pesh2'), (112, 2.85))], 1.4)[:2]
        f.view(30, cy, z, 545)
        f.art(region())
        f.veil('#060c20', .62)
        with f.world() as p:
            p.lamp(*CHI, 30, (1, .5, .14), .95)
            if k > 0:
                p.lamp(*PESH, 62 * k, (1, .36, .08), .95)
        f.fire(CHI[0], CHI[1] - 4, 26, 18, 9, 5.5, 1, 3)
        if k > 0:
            f.fire(PESH[0], PESH[1] - 10, 60, 40 * k, 34, 11, k, 7)
        f.bloom(.5, 165)
        f.tag('CHICAGO', CHI[0] - 14, CHI[1] + 2, WHITE, 1, 56, 'r')
        if not two:
            f.label('?', PESH[0] - 58, PESH[1] - 12, 190, GOLD, k, dy=66)
            big(f, 'pesh1', 'NOT THE WORST', RED, 120, share=.60, y=150)
        else:
            a = part(f, 'pesh2', .50, .6)
            f.arrow((30, 100), (30, 14), GOLD, 13, a)
            f.arrow((30, 100), (30, 196), GOLD, 13, a)
            f.label('ABOUT 200 MILES', 44, 104, 84, GOLD, a, 'l', dy=28)
            f.hud('THE SAME NIGHT', 'OCTOBER 8', '1871')
    elif i == c('pesh3'):
        stand(f, mix(-2, 6, eo(u / 3)), mix(13.4, 14.6, eo(u / 3)), 885)
        f.sky([(-60, '#2a1c1c'), (0, '#b9653a'), (20, '#7a4450'), (70, '#2c2a52'), (200, '#12163a')], .6)
        K.ground(f, 'dry')
        f.art(K.woods(), -170, 0, scale=1., tone=(.72, .62, .66))
        sawtown(f, t)
        K.smoke(f, -39, -38, 46, 22, .3, 4, 14, 4, '#8a7f84', 20)
        big(f, 'pesh3', 'PESHTIGO', WHITE, 170, 'WISCONSIN', share=.50, y=190)
    elif i == c('pesh3b'):
        stand(f, mix(0, 12, eo(u / 2.5)), 8.6, 890)
        f.sky([(a * 1.1, b) for a, b in K.HOT], .1)
        K.ground(f, 'hot')
        f.art(K.woods(True), -170, 0, scale=1.15)
        f.art(K.row('blaze', 2), -120, 0, scale=.9)
        K.flames(f, -130, 150, 6, 130, 1, 3, 17, 1.4)
        K.devil(f, -46, 0, 112, t, 1, .22)
        K.devil(f, 62, 0, 96, t + 2, .9, .20, lean=.22)
        K.smoke(f, -100, 120, 90, 60, .4, 4, 24, 26)
        f.bloom(.5, 165)
        K.embers(f, 130, 2.4, top=120)
        f.hud('THE TOWN IS GONE WITHIN', '1 HOUR', colour=RED)
    elif i == c('pesh4'):
        stand(f, mix(0, 6, eo(u / 4)), 10.5, 880)
        f.sky([(-60, '#121216'), (0, '#6a6a70'), (24, '#43444c'), (90, '#26272e')], 0)
        K.ground(f, 'ash')
        f.art(K.woods(True), -190, 0, scale=1.1, tone=(1.5, 1.6, 1.7))
        f.art(K.woods(True), -60, 0, scale=.8, tone=(2.2, 2.3, 2.4))
        K.smoke(f, -90, 90, 2, 40, .28, 5, 30, 16, '#8a8c94', 14)
        big(f, 'pesh4', 'AT LEAST 1,200 DEAD', WHITE, 130, share=.45, y=240)
    elif i == c('pesh5'):
        f.view(0, 0, 1, 560)
        f.sky([(-600, '#120c10'), (600, '#241820')])
        x_ = f.s
        for n, (name, count, tone, x0) in enumerate((('CHICAGO', 30, (1, .80, .22), 300), ('PESHTIGO', 120, (1, .36, .28), 900))):
            shown = int(count * eo((u - .3 * n) / 1.5)) if u > .3 * n else 0
            for q in range(shown):                                     # one light for ten people
                r_, k = divmod(q, 5 if n == 0 else 12)
                sx, sy = x0 + 62 * k, 720 - 50 * r_
                x_.dot(sx, sy, 24, tone, .18)
                x_.dot(sx, sy, 13, tone, .95)
        f.label('CHICAGO', -536, -222, 62, GOLD, dy=18)
        f.label('PESHTIGO', 280, -222, 62, RED, dy=18)
        f.label('ONE LIGHT = 10 LIVES', 0, -316, 42, WHITE, .9, dy=6)
        big(f, 'pesh5', 'THE DEADLIEST', RED, 150, share=.35, y=190)
    else:
        f.view(0, 0, 10, 560)
        desk(f)
        with f.world() as p:
            for n, (x, y, a) in enumerate(((-62, 2, 7), (-22, -3, -4), (20, 3, 5), (62, -2, -6))):
                k = eo((u - .16 * n) / .35)
                if k > 0:
                    with p.at(x, mix(70, y, k), a):
                        K.sheetpaper(p, 0, 0, 38, 62, 0, 12, head=.50)
                        p.box(-15, -1, 15, 14, '#4a2a1c', edge=INK, ew=.4)
                        for q in range(6):
                            h = 4 + 6 * R[n * 6 + q][1]
                            p.box(-14 + 4.8 * q, -.6, -10.4 + 4.8 * q, h * .8, '#150c0a')
                        p.lamp(0, 4, 13, (1, .55, .15), .7)
        for n, (x, y, a) in enumerate(((-62, 2, 7), (-22, -3, -4), (20, 3, 5), (62, -2, -6))):
            k = eo((u - .16 * n) / .35)
            if k > .5:
                c__, (sx, sy) = f.s.c, f.px(x, y + 20.6)
                c__.save()
                c__.translate(sx, sy)
                c__.rotate(math.radians(-a))
                f.s.text('CHICAGO', 0, 18, 78, (.12, .09, .06), outline=0, shadow=False)
                c__.restore()


# --- chapter 10: what grew from the ashes --------------------------------------------------------------------------
def s_new(f, i0):
    i, c, t = f.i, N, f.t
    u = f.since(i)
    if i == c('new1'):
        stand(f, mix(0, 10, eo(u / 4)), 11.4, 885)
        f.sky(K.NOON, 0)
        K.ground(f, 'ash')
        f.art(K.downtown('ruin', 2), -230, 0, tone=(.95, .93, .92))
        n_ = 0
        with f.world() as p:
            for n in range(12):                                      # sheds of new pine
                k = eo((u - .25 - .17 * n) / .35)
                if k > 0:
                    x = -84 + 15.4 * n
                    w, h = 11.5, 8.2 * k
                    K.boards(p, [(x, 0), (x + w, 0), (x + w, h), (x, h + 2.4 * k)], '#e0b878', 1.0)
                    p.line([(x - .8, h + 2.7 * k), (x + w + .8, h + .2)], INK, .9)
                    p.line([(x - .8, h + 2.7 * k), (x + w + .8, h + .2)], '#b58a50', .55)
                    p.box(x + 4, 0, x + 7, 6.4 * k, '#5a3a26', edge=INK, ew=.12)
                    n_ += 1
            for n in range(9):
                a = math.sin(t * 13 + n * 2)
                K.folk(p, -76 + 20.6 * n, 0, 5.8, ('work', 'shirt', 'blue')[n % 3], face=1 if n % 2 else -1, arm=(95 + 30 * a, 30), arm2=(60, 30), hair=n % 5, skin=n % 4,
                       hold=lambda q: (q.line([(0, 0), (.02, .17)], '#8a6642', .03), q.box(-.06, .15, .09, .21, '#5a626c', edge=INK, ew=.012)))
        f.hud('NEW SHEDS', f'{int(5000 * eo(u / 2.6)):,}', 'IN ONE WEEK', GREEN)
    elif i == c('new1b'):
        g = eo(u / 2.6)
        stand(f, mix(0, 40, g), mix(6.4, 4.6, g), 880)
        f.sky(K.DUSK, .2)
        K.ground(f, 'dry')
        for n in range(4):
            f.art(K.downtown('skin', 1 + n, lit=.5), -420 + 300 * n, 0, scale=1.15, tone=(.70, .62, .68), keep=(None, 420 * cl(g * 1.5 - .12 * n)))
        for n in range(4):
            f.art(K.downtown('skin', 3 + n, lit=.6), -360 + 240 * n, 0, scale=.72, keep=(None, 420 * cl(g * 1.7 - .14 * n)))
        with f.world() as p:
            K.crowd(p, -220, 260, -.5, int(70 * g), t, .5, 1, 4, speed=5, load=.05)
        f.hud('PEOPLE IN CHICAGO', f'{int(round(mix(300000, 1000000, g), -4)):,}', '1890')
    elif i in (c('new2'), c('new3'), c('new4')):
        t2, t3, t4 = f.q[c('new2')][0], f.q[c('new3')][0], f.q[c('new4')][0]
        rise = cl((t - t2) / (t3 - t2 + .6)) * .34 + .66 * ss((t - t3) / max(.5, (t4 - t3) * .72)) if i != c('new4') else 1.
        x, z = f.track([(c('new2'), (0, 8.6)), (c('new3'), (-14, 5.1)), (c('new4'), (0, 4.9))], 1.0)[:2]
        stand(f, x, z, 885)
        f.sky(K.NOON, 0)
        K.ground(f, 'dry')
        for n, x0 in enumerate((-470, 84)):
            f.art(K.downtown('skin', 2 + n, lit=.1), x0, 0, scale=.9, tone=(.80, .80, .82))
        with f.world() as p:
            K.skeleton(p, 138, 138, 10, rise)
            if i != c('new4'):
                top = 138 * rise
                for n in range(6):
                    fl = max(0, int(top / 13.8) - (n % 3))
                    K.folk(p, -58 + 23 * n, fl * 13.8 + .8, 6.4, ('work', 'shirt', 'blue')[n % 3], face=1 if n % 2 else -1, arm=(60 + 30 * math.sin(t * 6 + n), 30), hair=n % 5)
                cx = 76                                              # a derrick lifts the next beam
                p.line([(cx, 0), (cx, top + 34)], INK, 2.2)
                p.line([(cx, 0), (cx, top + 34)], '#8a6642', 1.5)
                jx = 76 - 60 * (.6 + .3 * math.sin(t * .8))
                p.line([(cx, top + 6), (jx, top + 32)], INK, 2)
                p.line([(cx, top + 6), (jx, top + 32)], '#8a6642', 1.3)
                p.line([(cx, top + 34), (jx, top + 32), (jx, top + 16)], '#2a2420', .4)
                p.box(jx - 11, top + 13, jx + 11, top + 16, '#d98560', edge=INK, ew=.4)
            for n in range(7):
                K.folk(p, -100 + 32 * n, 0, 5.9, ('gent', 'dress', 'work', 'coat', 'plum', 'shirt', 'gent')[n], face=1 if n % 2 else -1, nod=-14, **K.stride(t, .3, 4, n))
        if i == c('new4'):
            k = eo((t - t4 + .1) / 1.5)
            f.art(K.tower_block(), 0, 0, keep=(None, mix(-78, 78, k)))
            f.bloom(.25, 190)
            f.hud('HEIGHT', '138 FEET', '10 STORIES')
            big(f, 'new4', 'SKYSCRAPER', GOLD, 150, share=.60)
        elif i == c('new3'):
            big(f, 'new3', 'METAL SKELETON', GOLD, 150, share=.45)
        else:
            f.hud('CHICAGO', '1885')


# --- chapter 11: the verdict ------------------------------------------------------------------------------------------
def verdict(f, n, text, k, colour=RED):
    if k > 0:
        sx, sy = f.px(SPOT[n], 24 if n < 4 else -90)
        stamp(f, text, sx, sy, 62 * f.z, colour, (-10, 8, -8, 9, -7)[n], k)


def s_last(f, i0):
    i, c, t = f.i, N, f.t
    u = f.since(i)
    if i <= c('last3'):
        look = f.track([(c('last1'), (0, 1.0)), (c('last2'), (-190, 1.72)), (c('last3'), (640, 1.72))], .9)
        lineup(f, None, [float(part(f, 'last1', .05 + .07 * n, .1)) for n in range(5)] if i == c('last1') else (1, 1, 1, 1, 1), hidden=False, look=look if i > c('last1') else None)
        verdict(f, 1, 'GUILTY', part(f, 'last2', .36, .2))
        verdict(f, 2, 'GUILTY', part(f, 'last2', .82, .2))
        verdict(f, 3, 'HELPED', part(f, 'last2', .95, .2), ORANGE)
        verdict(f, 4, 'GUILTY', part(f, 'last3', .28, .2))
        k = eo((t - at(f, 'last3', .46)) / .4) if t > at(f, 'last3', .46) else 0
        if k > 0:                                                    # the unpaid warning falls in front of them
            with f.world() as p:
                with p.at(742, mix(560, 122, k), 4, 1):
                    K.sheetpaper(p, 0, 0, 250, 166, 0, 4, head=.46)
            sx, sy = f.px(742, mix(590, 156, k))
            f.s.text('WARNING', sx, sy, 84, (.12, .09, .06), outline=0, shadow=False)
            stamp(f, 'NOT PAID', sx, f.px(0, 90)[1], 72, RED, -7, part(f, 'last3', .80, .2))
        big(f, 'last1', 'THE VERDICT', WHITE, 160)
    elif i == c('last4'):
        cut = at(f, 'last4', .44)
        if t < cut:
            stand(f, 0, mix(66, 72, u / 1.6), 890)
            K.stall(f)
            f.veil('#05060c', .52)
            with f.world() as p:
                p.lamp(3.4, 3.0, 11, (1, .72, .34), .75)
                K.cow(p, -1.6, 0, 1.15, t=t, nod=-4 + 4 * math.sin(t * 2))
                p.line([(4.4, 4.3), (4.9, 5.0)], '#e0b878', .16)
                p.poly([(4.72, 5.0), (4.9, 5.7 + .1 * math.sin(t * 20)), (5.1, 5.0), (4.9, 4.8)], '#ffd24a', edge='#ff8a24', ew=.06)
                p.lamp(4.9, 5.2, 2.2, (1, .8, .4), .95)
            f.bloom(.6, 160)
            big(f, 'last4', 'MAYBE', WHITE, 170, share=.06)
        else:
            v = t - cut
            stand(f, mix(0, 50, v / 3), 4.6, 880)
            inferno(f, -380, 4, 1, 110, size=15)
            K.devil(f, 96, 0, 128, t, 1, .22)
            for n, x0 in enumerate((-330, 120)):
                f.art(K.downtown('blaze', 1 + n), x0, 0, tone=(.8, .6, .5))
            K.flames(f, -330, 420, 20, 120, 1, 23, 15, 1.2)
            f.bloom(.5, 168)
            K.embers(f, 120, 1.5, top=170)
            f.big(i, 'IT TOOK A CITY', 205, 160, RED, None, cut - f.q[i][0] + .1)
    elif i == c('last4b'):
        stand(f, 0, mix(40, 42, eo(u / 4)), 890)
        f.sky(K.NOON, 0)
        K.ground(f, 'dry')
        with f.world() as p:
            p.box(-30, 0, 30, 15.5, '#b9705a', edge=INK, ew=.2)
            for y in np.arange(.8, 15.5, .8):
                p.line([(-30, y), (30, y)], '#9a5a48', .05)
            for n in range(6):
                p.box(-23.4 + 8.6 * n, 5.6, -18.2 + 8.6 * n, 11.6, '#bfe3f5', edge='#f3efe4', ew=.4)
            p.box(-30, 14.6, 30, 15.8, '#e9e2d0', edge=INK, ew=.14)
            K.truck(p, 10.6, 0, .80, -1, t)
            K.folk(p, -4.2, 0, 6.1, 'modern', face=-1, arm=(118 + 10 * math.sin(t * 5), 20), arm2=(20, 20))
            for n in range(6):
                hop = .25 * abs(math.sin(t * 5 + n * 1.3))
                K.folk(p, -20.4 + 2.35 * n, hop, 3.9 + .3 * (n % 3), ('blue', 'green', 'dress', 'shirt', 'plum', 'work')[n], skin=n % 4 if n != 4 else 2, hair=n % 5, hat='', arm=(130 + 20 * math.sin(t * 6 + n), 10), arm2=(20, 20))
        big(f, 'last4b', 'FIRE PREVENTION WEEK', GOLD, 130, share=.55, y=190)
    elif i == c('last5'):
        gone = part(f, 'last5', .20, .9)
        stand(f, mix(30, 24, eo(u / 4)), mix(20, 17, eo(u / 4)), 885)
        f.sky(K.NOON, 0)
        f.art(K.skyline(), -60, 0, scale=.5, a=max(.02, gone))
        K.ground(f, 'dry')
        f.art(K.place('day'), 0, 0, a=max(.0, 1 - gone), tone=(1, .97, .9))
        if gone > 0:                                                  # only the outline of the cottage stays
            with f.world() as p:
                for a, b, top in ((0, 24, 12.2), (24, 46, 10.6)):
                    p.line([(a, 0), (a, top), (a - 1.2, top - .5), (a + 2.4, top + 5.4), (b - 2.4, top + 5.4), (b + 1.2, top - .5), (b, top), (b, 0)], '#ffffff', .32, .8 * gone, dash=[1.1, .8])
        k = part(f, 'last5', .62, .4)
        f.arrow((24, 34), (24, 20), GOLD, 20, k)
        f.hud('558 W DEKOVEN ST', 'TODAY')
    else:
        stand(f, mix(-12, -4, eo(u / 4)), mix(9.6, 8.7, eo(u / 4)), 885)
        f.sky(K.NOON, 0)
        f.art(K.skyline(), -210, 0, scale=1.)
        K.ground(f, 'dry')
        with f.world() as p:
            K.academy(p)
            K.truck(p, -48, 0, 1, 1, t)
            p.line([(70, 0), (58.5, 56)], INK, 1.5)                    # recruits on the ladder
            p.line([(70, 0), (58.5, 56)], '#d9dde3', .9)
            for n in range(4):
                v = (.12 + .21 * n + t * .035) % .96
                x, y = mix(70, 58.5, v), 56 * v
                K.folk(p, x + 1.8, y - .6, 6.4, 'modern', face=-1, arm=(128 + 16 * math.sin(t * 5 + n), 20), arm2=(112 - 16 * math.sin(t * 5 + n), 20), leg=(40 + 16 * math.sin(t * 5 + n), -44), leg2=(28 - 16 * math.sin(t * 5 + n), -36))
            for n in range(5):
                K.folk(p, -22 + 6.4 * n, 0, 6.3, 'modern', arm=(74, 6) if n == 4 else (30 + 6 * math.sin(t * 4 + n), 40), hair=n, skin=n % 4)
            for a, b, c_, d in R[:90]:
                v = (a + t * 1.2) % 1
                p.disc(5.6 + 32 * v, 4.4 + 50 * v - 27 * v * v + 2 * (b - .5) * v, .28 + .35 * d, '#a9e2ff', .9)
        K.flames(f, 44, 54, 31.8, 8, .9, 4, 3, 1.8)
        big(f, 'last6', 'THE FIRE ACADEMY', GOLD, 160, share=.45, y=190)


SHOTS = [('open1', s_open), ('cow1', s_cow), ('wood1', s_wood), ('alarm1', s_alarm), ('wind1', s_wind), ('court1', s_court), ('run1', s_run), ('north1', s_water), ('end1', s_end), ('pesh1', s_pesh), ('new1', s_new), ('last1', s_last)]


def draw(f):
    shot, first = shot_of(N, SHOTS, f.i)
    shot(f, first)
    u = f.since(first, -.04)
    if first and u < .3:                                        # a short breath between the shots
        f.veil('#02040a', 1 - u / .3)


def cover(f):
    """One big cow, one burning city, one question."""
    stand(f, 10, 11.5, 1000)
    inferno(f, -250, 2, 1, 74, size=10)
    K.flames(f, -90, 110, 30, 62, .9, 23, 10, 1.2)
    K.smoke(f, -90, 110, 52, 40, .5, 5, 26, 16)
    f.bloom(.45, 180)
    f.view(0, 0, 1, 540)
    with f.world() as p:
        p.box(-960, -540, 960, 540, p.shade(0, 540, 0, 40, [(0, '#12060a', .78), (1, '#12060a', 0)]))
        p.disc(300, -440, 620, '#1c0c08', .85, squash=.09)
        K.cow(p, 270, -445, 131, t=2.1, nod=2, line=.17)
        for q in ((432, 130), (700, 180)):                     # the placard of a police photograph
            p.line([q, (q[0] - 12 if q[0] < 600 else q[0] + 4, 10)], '#1d1712', 12)
        p.box(352, -205, 780, 18, '#14171f', edge='#f2ecdc', ew=11, r=8)
        K.lantern(p, -690, -452, 180, 1)
    f.s.text('CHICAGO', 1526, 636, 84, WHITE, outline=0, shadow=False, fit=370)
    f.s.text('1871', 1526, 728, 94, GOLD, outline=0, shadow=False, fit=370)
    f.s.text('GUILTY?', 50, 326, 330, GOLD, outline=.08, align='l', fit=1000)


def moo(m, d=1.5, f0=150., f1=104.):
    """A cow, built from a buzzing tone and two slow filters."""
    q = np.arange(int(d * 48000)) / 48000
    u = q / d
    f = f0 + (f1 - f0) * u + 26 * np.sin(np.pi * u) + 1.6 * np.sin(2 * np.pi * 5.5 * q)
    ph = 2 * np.pi * np.cumsum(f) / 48000
    x = sum(np.sin(ph * k + k * k) / k ** .75 for k in range(1, 15))
    from studio.sound import bp, lp
    return (lp(x, 420) * 1.0 + bp(x, 500, 1000) * (.25 + .75 * np.sin(np.pi * u) ** 2)) * np.sin(np.pi * u) ** .45 * .22


def sound(m):
    at = lambda key, d=0.: m.at(N(key), d)

    def share(key, u):
        a, b = m.q[N(key)]
        return m.at(N(key), u * (b - a))

    def end(key):
        return m.q[N(key)][1]

    hit = lambda t, g=1., f=36: m.fx(m.boom(2.2, f), t, g)
    ping = lambda t, n=76, g=.3: m.fx(m.ping(n, 1.3), t, g)

    def steps(a, b, gap=.3, g=.25, f=120):
        for n in range(max(0, int((b - a) / gap))):
            m.fx(m.knock(f + 14 * (n % 3)), a + n * gap, g, .3 * (-1) ** n)

    def blaze(a, b, g=.30):
        if b - a > .6:
            x = m.flames(b - a)                                          # the sparks must not jump out of the mix
            m.fx(np.tanh(x * 1.4) / 1.4, a, g)

    def wind(a, b, g=.12, lo=160, hi=900):
        if b - a > .6:
            m.fx(m.rush(b - a, lo, hi), a, g)

    def hammer(a, b, g=.3):
        for n in range(max(0, int((b - a) / .21))):
            m.fx(m.knock(420 + 90 * (n * 7 % 5)), a + n * .21 + .05 * (n % 2), g * (.6 + .4 * (n % 3 == 0)), (n * 5 % 7 - 3) / 4)

    def ticks(a, b, n=20, g=.22, f=1500):
        for k in range(n):
            m.fx(m.tick(f + 14 * k), a + (b - a) * k / n, g)

    def clapper(t, g=.5, f=147.):
        x = m.bell(2.6, f)
        x[:400] *= np.linspace(0, 1, 400)                                # a soft edge, so the encoder does not overshoot
        m.fx(x, t, g)

    parts = [('open1', 'fire', 1.), ('cow1', 'time', .55), ('cow7', 'night', .4), ('cow8', 'time', .6), ('cow13', 'space', .1), ('cow14', 'machine', .5), ('wood1', 'earth', .7), ('wood4', 'time', .5), ('wood6', 'fire', .9), ('wood7', 'earth', .6),
             ('wood8', 'desert', .4), ('wood9', 'deep', .7), ('alarm1', 'machine', .7), ('alarm4', 'night', .3), ('alarm6', 'machine', .8), ('alarm8', 'night', 0.), ('alarm9', 'machine', .7), ('alarm11', 'fire', .9), ('alarm12', 'night', .1), ('alarm13', 'time', .4),
             ('alarm14', 'deep', .9), ('wind1', 'machine', .8), ('wind3', 'fire', .9), ('wind7', 'space', 0.), ('wind8', 'fire', 1.), ('wind11', 'deep', .5), ('court1', 'deep', .9), ('court9', 'time', .3), ('run1', 'fire', 1.), ('run3', 'machine', .8), ('hud1', 'earth', .8),
             ('lake1', 'night', .3), ('north1', 'fire', .9), ('water1', 'earth', .6), ('water6', 'time', .3), ('water8', 'deep', .9), ('water10', 'night', 0.), ('help1', 'machine', .9), ('help2', 'night', 0.), ('water11', 'deep', .5), ('water12', 'time', .45),
             ('end1', 'deep', .6), ('end3', 'space', 0.), ('house1', 'space', .2), ('house3', 'earth', .7), ('house7', 'night', .3), ('pesh1', 'deep', .6), ('pesh3b', 'fire', 1.), ('pesh4', 'space', 0.), ('pesh6', 'night', .3), ('new1', 'earth', .8), ('new2', 'machine', .7),
             ('last1', 'time', .6), ('last4', 'fire', .9), ('last4b', 'earth', .7), ('last5', 'space', .2), ('last6', 'earth', .85)]
    for (key, mood, energy), nxt in zip(parts, parts[1:] + [None]):
        m.score(mood, max(0, at(key) - .2), at(nxt[0]) - .2 if nxt else m.seconds, energy, [(at('court8'), end('court8') + .6)] if key == 'court1' else ())
    for key, _ in SHOTS[1:]:
        m.fx(m.whoosh(.8, 250, 4200), max(0, at(key) - .42), .28)

    # the house, the cow, the line-up
    hit(0, 1., 32)
    blaze(0, share('open2', .55), .62)
    m.fx(m.groan(2.4, 62, 48), .2, .6)
    ticks(at('open2'), share('open2', .48), 22, .22)
    m.fx(m.whoosh(1., 300, 6000, False), share('open2', .52), .5)
    ping(share('open2', .72), 79, .4)
    m.fx(moo(m), at('open3', .25), .8)
    for key in ('open3', 'cow7'):
        m.fx(m.clank(620), share(key, .74), .8)
        m.fx(m.whoosh(.9, 300, 3800), share(key, .74) + .35, .5)
        blaze(share(key, .74) + .4, end(key) + .6, .5)
    m.fx(m.clank(190), share('open4', .76) + .1, 1.0)
    hit(share('open4', .76) + .1, .8)
    for n in range(5):
        m.fx(m.clank(260 + 20 * n), share('open5', .50 + .09 * n) + .05, .55, n / 2.5 - .8)
    for key, k in (('cow1', 0), ('wood1', 1), ('alarm1', 2), ('wind1', 3), ('water6', 4)):
        m.fx(m.clank(230 + 18 * k), at(key, .05), .7)
        hit(at(key, .08), .7, 40)
    m.fx(moo(m, 1.1, 165, 120), at('cow1', .55), .6, -.2)
    wind(at('cow2'), end('cow2'), .14)
    jig = [74, 76, 78, 81, 78, 76, 74, 71, 74, 76, 78, 76, 74, 69, 71, 74, 78, 81, 83, 81, 78, 76, 74, 74]     # our own little tune
    for n, note in enumerate(jig):
        q = np.arange(int(.19 * 48000)) / 48000
        v = sum(np.sin(2 * np.pi * 440 * 2 ** ((note - 69) / 12) * k * q) / k ** 1.3 for k in range(1, 8))
        t = at('cow3', .1) + n * .165
        m.fx(v * np.sin(np.pi * q / .19) ** .6 * .15, t, .8 if t < at('cow4') else .28)
    steps(at('cow3'), at('cow4'), .33, .3, 90)
    wind(at('cow4'), end('cow4'), .06, 90, 400)
    for n in range(5):
        ping(share('cow5', .70 + .05 * n), 69 + 2 * n, .22)
    m.fx(moo(m, .9, 140, 100), share('cow5', .30), .5, .3)
    m.fx(m.whoosh(1.1, 900, 7000), at('cow6', .05), .3)
    m.fx(m.whoosh(.5, 900, 6000), at('cow8', .05), .4)
    for key, u in (('cow8', .62), ('cow10', .42), ('court2', .55), ('water12', .62), ('water14', .16), ('last2', .36), ('last2', .82), ('last2', .95), ('last3', .28), ('last3', .80), ('house8', .18), ('house8', .34), ('house8', .50)):
        m.fx(m.knock(80), share(key, u) + .12, 1.2)
        hit(share(key, u) + .12, .55, 46)
    steps(share('cow9', .40), share('cow9', .40) + 1.3, .11, .22, 140)
    m.fx(m.crowd(max(.7, end('cow9') - at('cow9'))), at('cow9'), .35)
    for n in range(12):
        m.fx(m.tick(900), at('cow11', .2 + n * .17), .25)
    ping(share('cow11', .58), 81, .35)
    ping(share('cow12', .52), 76, .45)
    ping(share('cow12', .52) + .14, 83, .4)
    m.fx(moo(m, 1., 170, 130), share('cow12', .80), .5, .2)
    hit(share('cow13', .35), .5, 30)
    for n in range(20):
        m.fx(m.whoosh(.25, 700, 4200), share('cow14', .30 + .034 * n), .24, (n % 5 - 2) / 3)
    blaze(at('cow15'), end('cow15') + .3, .3)
    hit(share('cow15', .55), .9)

    # a city of wood
    ticks(share('wood1b', .46), share('wood1b', .46) + 1.7, 24, .25, 1000)
    hammer(at('wood1b', 1.5), end('wood1c'), .32)
    for n in range(6):
        m.fx(m.knock(300 + 40 * n), share('wood2', .22) + n * .09, .4, n / 3 - .9)
    steps(at('wood3'), end('wood3'), .24, .34, 260)
    m.fx(m.whoosh(1.2, 250, 5200), share('wood4', .10), .5)
    for n in range(6):
        m.fx(m.ping(60 + 3 * n, .8), share('wood5', .15 + .06 * n), .24, n / 3 - .9)
    m.fx(m.whoosh(1.7, 180, 6500), at('wood6'), 1.)
    blaze(at('wood6', .2), end('wood6') + .5, .7)
    hit(share('wood6', .62), .9)
    steps(at('wood7'), share('wood7', .5), .4, .15, 200)
    ping(share('wood7', .52), 67, .35)
    ping(share('wood7', .74), 62, .35)
    wind(at('wood8'), end('wood8'), .14, 200, 700)
    for n in range(4):
        m.fx(m.knock(150), share('wood8', .40 + .09 * n), .6)
    wind(at('wood9'), end('wood9'), .42, 200, 1600)
    m.fx(m.whoosh(1.2, 200, 4200), share('wood9', .35), .7)
    blaze(at('wood10'), end('wood10') + .5, .35)
    hit(share('wood10', .55), 1.)

    # the wrong number
    for n in range(5):
        m.fx(m.clank(700), at('alarm2', .3 + .42 * n), .22)
    ticks(at('alarm3', .05), at('alarm3', 1.35), 26, .24, 1300)
    m.fx(m.whoosh(1.3, 400, 7000), share('alarm3', .46), .4)
    wind(at('alarm4'), end('alarm5'), .18)
    hit(share('alarm4', .55), .7, 32)
    m.fx(m.whoosh(.8, 300, 2600, False), share('alarm5', .30), .5)
    for n in range(9):                                                 # three, four, two on the big bell
        clapper(share('alarm5', .55) + n * .19 + .3 * (n > 2) + .3 * (n > 6), .22, 392)
    m.fx(m.boom(2.4, 30), at('alarm6', .05), 1.2)
    ping(share('alarm6', .45), 64, .35)
    wind(at('alarm7'), end('alarm7'), .18)
    m.fx(m.whoosh(.3, 900, 5200), share('alarm7', .36), .5)
    for n in range(10):
        m.fx(m.tick(1100), at('alarm8', .1 + .13 * n), .35)
    hit(share('alarm8', .68), 1.5, 28)
    steps(at('alarm9'), end('alarm9'), .17, .30, 210)
    for n in range(7):
        m.fx(m.clank(640), at('alarm10', .1 + .36 * n), .2)
    m.fx(m.crack(), share('alarm10', .68), .5)
    hit(share('alarm10', .70), .7)
    steps(at('alarm11'), end('alarm11') + .3, .105, .45, 170)
    m.fx(m.horn(1.2, 330), at('alarm11', .15), .35)
    for n in range(8):
        m.fx(m.bell(.5, 880), at('alarm11', .1 + .36 * n), .22)
    blaze(at('alarm12'), end('alarm12'), .18)
    m.fx(m.groan(1.4, 60, 46), at('alarm12', .2), .5)
    ticks(share('alarm13', .36), share('alarm13', .36) + 1.5, 26, .2, 1600)
    blaze(at('alarm14', -.1), end('alarm14') + .5, 1.)
    m.fx(m.rush(max(.7, end('alarm14') - at('alarm14')), 700, 5200), at('alarm14'), .28)
    hit(share('alarm14', .58), 1.1, 30)
    blaze(at('alarm15'), end('alarm15') + .5, .35)
    wind(at('alarm15'), end('alarm15') + .5, .15, 120, 600)

    # fire that flies
    m.fx(m.whoosh(2., 120, 2600), at('wind1', .2), .9)
    m.fx(m.rush(max(.7, end('wind2') - at('wind2')), 200, 1200), at('wind2'), .2)
    for n in range(7):
        m.fx(m.whoosh(1.4, 220, 3600), share('wind3', .60) + .16 * n, .34, -.8 + .22 * n)
    blaze(at('wind3'), end('wind4') + .4, .55)
    m.fx(m.whoosh(1.1, 200, 5200), share('wind4', .08), .6)
    m.fx(m.whoosh(1.1, 200, 3200, False), share('wind4', .52), .6, -.6)
    m.fx(m.whoosh(1.1, 200, 3200, False), share('wind4', .52) + .1, .6, .6)
    m.fx(m.rumble(max(1., end('wind6') - at('wind5')), 110), at('wind5'), .9)
    for n in range(7):
        m.fx(m.whoosh(.9, 160 + 40 * n, 2400 + 300 * n), at('wind5', .45 * n), .5, .7 * (-1) ** n)
    for n in range(8):
        m.fx(m.whoosh(.7, 300, 3600), at('wind6', .1 + .36 * n), .3, -.9 + .25 * n)
    wind(at('wind7'), end('wind7') + .3, .16, 300, 2200)
    for n in range(10):
        m.fx(m.ping(83 + [0, 3, 7, 10, 12][n % 5], 1.2), at('wind7', .2 + .34 * n), .10, .8 * (-1) ** n)
    for u in (.20, .36, .46, .58, .66, .72):
        m.fx(m.boom(1.2, 60), share('wind8', u), .6)
        m.fx(m.whoosh(.5, 300, 4200), share('wind8', u), .4)
    blaze(share('wind8', .2), at('wind10') - .05, .6)
    m.fx(m.groan(1.8, 52, 78), share('wind9', .55), .9)
    m.fx(m.explosion(4.), at('wind10', -.05), 1.7)
    m.fx(m.crack(), at('wind10', -.05), .9)
    for n in range(7):
        m.fx(m.clank(900 - 70 * n), share('wind10', .36) + .2 + n * .18, .28, n / 3.5 - .9)
    hit(share('wind10', .66), .8, 30)
    blaze(at('wind11'), end('wind11') + .5, .5)
    wind(at('wind11'), end('wind11') + .5, .2, 100, 500)

    # the courthouse
    blaze(at('court1', -.1), at('court9') - .3, .5)
    t, n = at('court1', .3), 0
    while t < share('court7', .6):
        clapper(t, .62 if at('court3') <= t < at('court4') else .36)
        t, n = t + .92, n + 1
    m.fx(m.clank(150), at('court4', .1), .8)
    m.fx(m.clank(190), share('court4', .6), .5)
    m.fx(m.whoosh(1.6, 200, 4200), at('court5', .1), .8)
    m.fx(m.rush(2.2, 200, 1200), share('court5', .5), .35)
    m.fx(m.clank(210), share('court6', .60), 1.)
    m.fx(m.groan(.8, 150, 230), share('court6', .60), .7)
    steps(at('court7'), share('court7', .6), .12, .4, 130)
    m.fx(m.groan(1.6, 90, 60), share('court7', .58), 1.3)
    for n in range(6):
        m.fx(m.crack(), at('court8', -.25) + [.78, 1.05, 1.22, 1.36, 1.48, 1.58][n], .7)
        m.fx(m.clank(120), at('court8', -.25) + [.78, 1.05, 1.22, 1.36, 1.48, 1.58][n], .6)
    m.fx(m.explosion(3.4), at('court8', -.25) + 1.66, 1.3)
    m.fx(m.bell(4., 98), at('court8', -.25) + 1.66, 1.5)
    for n in range(4):
        m.fx(m.bell(1.4, 1180 + 150 * n), at('court9', .1 + .14 * n), .4, n / 2 - .7)
    for n in range(4):
        m.fx(m.bell(1.2, 1180 + 150 * (3 - n)), share('court9', .62) + .12 * n, .3, .7 - n / 2)

    # the way out
    m.fx(m.crowd(max(1., at('run3') - at('run1'))), at('run1'), 1.0)
    steps(at('run1'), at('run3'), .13, .36, 110)
    blaze(at('run1'), at('run3'), .5)
    hit(share('run1', .55), 1., 30)
    m.fx(m.groan(2.2, 84, 60), share('run2', .5), 1.)
    m.fx(m.rush(max(1., end('run3') - at('run3')), 120, 800), at('run3'), .3)
    m.fx(m.crowd(max(1., end('run4') - at('run3'))), at('run3'), .55)
    steps(at('run4'), end('run4'), .21, .5, 84)
    steps(at('hud1'), share('hud2', .9), .16, .5, 150)
    blaze(at('hud1'), at('hud4') - .2, .6)
    hit(at('hud2', .1), .6)
    for n in range(4):
        m.fx(m.knock(180), at('hud3', .5 + .4 * n), .5)
    m.fx(m.crack(), share('hud3', .7), .5)
    for n, q in enumerate((67, 71, 74, 79, 83)):
        ping(share('hud4', .50) + .10 * n, q, .26)
    m.fx(m.crowd(max(.8, end('lake1') - at('lake1'))), at('lake1'), .7)
    steps(at('lake1'), end('lake1'), .15, .3, 90)
    m.fx(m.rush(max(1., end('lake2') - at('lake1') + .4), 250, 1500), at('lake1'), .24)
    blaze(at('lake2'), end('lake2') + .4, .35)

    # the wooden roof
    for n in range(6):
        m.fx(m.whoosh(.9, 260, 3800), share('north1', .88) - 1.1 - .27 * (5 - n), .34, -.8 + .3 * n)
    m.fx(m.explosion(3.8), share('north1', .88), 1.6)
    blaze(share('north1', .88), end('north2') + .3, .6)
    hit(share('north2', .30), .8)
    m.fx(m.horn(2., 147), at('water1', .1), .35)
    m.fx(m.whoosh(1.2, 250, 5200), share('water2', .06), .5)

    def engines(a, b, g=.5):
        for n in range(max(0, int((b - a) / .44))):
            m.fx(m.knock(64 + 8 * (n % 2)), a + n * .44, g)
            m.fx(m.rush(.34, 700, 3600), a + n * .44 + .2, g * .22, .4 * (-1) ** n)
    engines(share('water2', .4), end('water2'), .4)
    m.fx(m.rush(max(1., end('water3') - at('water3')), 200, 1600), at('water3'), .42)
    for n in range(7):
        m.fx(m.ping(64 + [0, 3, 7, 10][n % 4], .7), at('water3', .2 + .42 * n), .14, .8 - .25 * n)
    engines(at('water4'), share('water4', .55), .8)
    m.fx(m.rush(1.9, 500, 5200), share('water4', .5), .5)
    ping(share('water5', .55), 72, .35)
    m.fx(m.whoosh(.6, 300, 7000), share('water6', .70), .8)
    hit(share('water6', .74), 1.1, 30)
    engines(at('water7'), end('water7'), .5)
    hit(share('water7', .45), 1.1, 28)
    wind(at('water8'), end('water8'), .2)
    m.fx(m.whoosh(1.5, 200, 4200), share('water8', .78) - 1.4, .8)
    m.fx(m.crack(), share('water8', .78), 1.)
    blaze(share('water8', .78), at('water10') - .1, .8)
    m.fx(m.groan(1.2, 110, 60), at('water9', .05), 1.4)
    m.fx(m.explosion(3.6), share('water9', .34) + .74, 1.6)
    m.fx(m.groan(2.4, 72, 34), share('water9', .34) + .9, 1.2)
    a, b = at('water10'), share('water10', .45)
    m.fx(m.rush(max(.8, b - a + .9), 700, 5200), a, .5)
    blaze(at('water10'), end('water10') + .3, .3)
    for n in range(4):
        m.fx(m.ping(88, .5), share('water10', .72) + .32 * n, .2)
    for f_ in (277., 330., 415.):
        m.fx(m.horn(1.5, f_), at('help1', .1), .16)
    for n in range(int((end('help1') - at('help1')) / .15)):
        m.fx(m.rush(.13, 500, 2600), at('help1', .15 * n), .5 if n % 4 == 0 else .28)
    m.fx(m.groan(.8, 210, 170), share('help2', .35), .7)
    for n in range(3):
        m.fx(m.ping(90, .5), at('help2', .6 + .9 * n), .26)
    hit(share('help2', .72), .9, 30)
    d = end('water11') - at('water11')
    for n in range(int(d / .25)):
        m.fx(m.tick(1500 if n % 2 else 1900), at('water11', n * .25), .3)
    blaze(at('water11'), end('melt1') + .2, .4)
    m.fx(m.clank(1500), share('melt1', .14), .3, -.4)
    for n in range(7):
        m.fx(m.ping(86 + n, .5), share('melt1', .58) + .11 * n, .2, .4)
    for n in range(3):
        m.fx(m.knock(220), share('water13', (.22, .46, .70)[n]) + .1, .7)
        ping(share('water13', (.22, .46, .70)[n]) + .1, 69 + 4 * n, .28)
    for n in range(7):
        m.fx(m.bell(.7, 1900 + 90 * n), share('water14', .60) + .07 * n, .22, .5)

    # two washtubs
    ticks(at('end1'), at('end1', 2.), 30, .22, 1100)
    blaze(at('end1'), end('end2') + .2, .4)
    m.fx(m.rush(max(1.5, at('end4') - at('end3') + .8), 900, 8000), at('end3', .05), .5)
    m.fx(m.boom(3.2, 30), share('end3', .2), .6)
    hit(share('end4', .52), .9, 28)
    wind(at('house1'), end('house2'), .12)
    ping(share('house2', .58), 79, .4)
    for u in (.44, .62):
        m.fx(m.knock(110), share('house3', u) + .2, 1.)
        m.fx(m.rush(.7, 500, 4200), share('house3', u) + .22, .5)
    blaze(at('house4'), end('house5') + .2, .4)
    for n in range(5):
        m.fx(m.rush(.6, 600, 5200), at('house4', .3 + .62 * n), .5, .6 * (-1) ** n)
    m.fx(m.whoosh(1.8, 180, 3200), share('house5', .25), .9)
    blaze(at('house6'), share('house6', .5), .4)
    ping(share('house6', .54), 74, .35)
    ping(share('house6', .54) + .13, 81, .35)
    m.fx(m.crowd(max(1., end('house8') - at('house7'))), at('house7'), .7)
    for n in range(3):
        m.fx(m.knock(140), at('house9', .3 + .2 * n), .9)
        m.fx(m.knock(140), share('house9', .6) + .2 * n, .7)

    # the worse fire, and what grew afterwards
    m.fx(m.whoosh(1.6, 120, 3200), share('pesh1', .50), .8)
    hit(share('pesh1', .60), 1.1, 28)
    ping(share('pesh2', .50), 67, .3)
    for n in range(6):
        m.fx(m.groan(.34, 300, 380), at('pesh3', .2 + .42 * n), .25)
    steps(at('pesh3'), end('pesh3'), .5, .25, 200)
    m.fx(m.explosion(3.2), at('pesh3b', -.05), 1.2)
    blaze(at('pesh3b', -.1), end('pesh3b') + .35, 1.1)
    m.fx(m.rumble(max(1.5, end('pesh3b') - at('pesh3b') + .4), 120), at('pesh3b', -.1), 1.2)
    wind(at('pesh4'), end('pesh4') + .3, .22, 120, 600)
    hit(share('pesh4', .45), .6, 28)
    ticks(at('pesh5'), at('pesh5', 1.8), 24, .2, 800)
    for n in range(4):
        m.fx(m.whoosh(.35, 700, 5200), at('pesh6', .16 * n), .4, n / 2 - .7)
    hammer(at('new1'), end('new1'), .4)
    m.fx(m.whoosh(2.2, 200, 4200), at('new1b'), .4)
    ticks(at('new1b', .1), at('new1b', 2.4), 26, .2, 1200)
    for n in range(int((end('new3') - at('new2')) / .36)):
        m.fx(m.clank(330 + 60 * (n * 3 % 5)), at('new2', .36 * n), .30, (n % 5 - 2) / 3)
    m.fx(m.whoosh(1.5, 300, 6000), at('new4', .0), .5)
    for n, q in enumerate((60, 64, 67, 72, 76)):
        ping(share('new4', .60) + .07 * n, q, .24)

    # the verdict
    for n in range(5):
        m.fx(m.clank(240 + 20 * n), at('last1', .05 + .05 * n), .4, n / 2.5 - .8)
    m.fx(m.whoosh(.5, 700, 4200), share('last3', .46), .4)
    m.fx(moo(m, 1., 150, 112), at('last4', .15), .7, .1)
    m.fx(m.explosion(3.2), share('last4', .44), 1.1)
    blaze(share('last4', .44), end('last4') + .4, .9)
    m.fx(m.crowd(max(1., end('last4b') - at('last4b'))), at('last4b'), .35)
    m.fx(m.horn(.7, 392), at('last4b', .3), .3)
    m.fx(m.whoosh(1.4, 300, 5200), share('last5', .18), .45)
    ping(share('last5', .62), 74, .35)
    m.fx(m.rush(max(1., end('last6') - at('last6')), 700, 5200), at('last6'), .2)
    for n, q in enumerate((60, 64, 67, 72, 76, 79)):
        ping(share('last6', .45) + .10 * n, q, .28)
    hit(end('last6') + .25, .9, 32)
    np.multiply(np.tanh(m.effects / 1.9), 1.9, out=m.effects)              # soft ceiling for explosions that fall together
