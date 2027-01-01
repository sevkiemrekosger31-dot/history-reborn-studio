"""Shackleton's Endurance. A long film: a ship that ice could squeeze, and how everybody who sailed in her got home. Units are feet, y = 0 is the sea; maps use their own units."""
import functools
import math

import cv2
import numpy as np

from films import endurance_ship as E
from studio.cut import GOLD, GREEN, H, MID, RED, SKY, W, WHITE, Art, Script, cl, eo, mix, shot_of, ss, tint

ID = 'endurance'
TOPIC = "Shackleton's Endurance"
TITLE = "Ice Crushed Shackleton's Ship. How Did All 28 Men Get Home?"
ABOUT = ('In October 1915, sea ice crushed the Endurance and left 28 men on a frozen ocean, with three lifeboats and no way to call for help. Every one of them got home. '
         'This film cuts the ship open to show her weak spot, then follows the men: across the ice, over 800 miles of open sea in a lifeboat with a canvas lid, and across mountains nobody had ever crossed. '
         'Room layouts are simplified, and maps show the route roughly. Three men of a second team, on the far side of Antarctica, did die.')
TAGS = ['Shackleton', 'Endurance', 'Antarctica', 'Survival Story', 'How It Happened', 'Cutaway', 'Shipwreck', '1915', 'Documentary']
SOURCES = [
    ('Engine room the weakest place, one full deck beam, no diagonal beams, keel torn off; ice events of 1915; ships compared', 'https://www.cambridge.org/core/product/6CC2C2D56087035A94DEB50930B81980/core-reader'),
    ('Shackleton advised diagonal beams for the Deutschland, which survived the same sea; built for tourists and polar bear hunts; Fram rises out of the ice', 'https://www.history.com/articles/shackleton-endurance-ship-doomed'),
    ('Letter to his wife: would exchange her for the old Nimrod any day; why he sailed may never be known', 'https://www.smithsonianmag.com/smart-news/explorer-ernest-shackleton-may-have-known-his-ship-endurance-wasnt-equipped-to-survive-the-antarctic-ice-180987453/'),
    ('Shackleton, South: one day of cutting, 79 days without sun, the Ritz, two pounds each, 573 miles of drift, sandbags and rocks, the great wave, the slide, the war, the hut, "the Boss may come to-day"', 'https://gutenberg.org/cache/epub/5199/pg5199-images.html'),
    ('The plan: 1,800 miles by way of the Pole', 'https://standardebooks.org/ebooks/ernest-shackleton/south/text/preface'),
    ('Dates: trapped January 18, 1915; abandoned October 27; sank November 21; landed on Elephant Island; rescue attempts; August 30, 1916', 'https://www.pbs.org/wgbh/nova/shackletonexped/1914/timeline.html'),
    ('Seven and a half miles in seven days, fourteen months on the ice, half a degree would have missed the island', 'https://dipsy.pbs.org/wgbh/nova/transcripts/2906_shacklet.html'),
    ('Only four sightings of the sun', 'https://www.pbs.org/wgbh/nova/shackletonexped/navigate/escape.html'),
    ('One day short of the coast, 28 men, 69 dogs, the cat, a 22.5-foot boat', 'https://www.amnh.org/exhibitions/shackleton/the-expedition'),
    ('"Like an almond in the middle of a chocolate bar", 497 days, 80 hours without sleep, 128 days', 'https://www.history.com/articles/shackleton-endurance-survival'),
    ('144 feet long, bow timbers 52 inches thick, 350 horsepower, black paint', 'https://en.wikipedia.org/wiki/Endurance_(1912_ship)'),
    ('Polar bear hunting cruises for wealthy tourists; the wreck stands upright', 'https://www.rmg.co.uk/stories/maritime-history/curatorial/what-endurance-shipwreck-discovery-tells-us-about-ships-final'),
    ('The banjo, a "mental tonic"', 'https://www.rmg.co.uk/collections/objects/rmgc-object-6273'),
    ('Hurley dove for his pictures, kept 120 plates and smashed 400', 'https://www.antarctica.gov.au/about-antarctica/history/people/frank-hurley/'),
    ('The stowaway in the locker, and his toes', 'https://www.spri.cam.ac.uk/museum/shackleton/biographies/Blackborow,_Perce/'),
    ('A radio receiver, but no transmitter', 'https://www.geojohn.org/Radios/MyRadios/Shackleton/Shackleton.html'),
    ('Canvas deck, paint, lamp wick and seal blood', 'https://en.wikipedia.org/wiki/Voyage_of_the_James_Caird'),
    ('Coiled rope, 900 feet in two to three minutes, a snowbank', 'https://www.pbs.org/wgbh/nova/shackletonexped/dispatches/20000413.html'),
    ('Yelcho: no radio, no heating, must not be risked in ice; the fourth attempt', 'https://assets.publishing.service.gov.uk/media/5a7f5c46e5274a2e87db562c/Pardo_and_Shackleton_Article__UKAHT__Antarctic_Times.pdf'),
    ('The Ross Sea party laid depots for the crossing; three men died', 'https://www.pbs.org/wgbh/nova/shackletonexped/1914/lostmen.html'),
    ('3,008 meters down, four miles south of the position the captain wrote down', 'https://endurance22.org/endurance-is-found'),
    ('Found 100 years to the day after the burial; cold, dark water without wood-eating worms', 'https://phys.org/news/2022-03-explorer-shackleton-ship-century.html'),
]
N = Script([
    ('open1', 'Ice is crushing this ship to pieces.|And every single man on board will *live.*', None, .30),
    ('open2', 'There are *twenty-eight* of them,|standing on a frozen *ocean.*', None, .30),
    ('open3', 'They have no way to call for help.|And nobody knows where they *are.*', None, .30),
    ('open4', 'A rescue ship|is still *ten months* away.', None, .35),
    ('open5', 'So how did *all* of them|get home?', None, .60),

    ('plan1', "*August, 1914.* Ernest Shackleton's ship|leaves England. His goal: cross *Antarctica.*", "August, nineteen fourteen. Ernest Shackleton's ship leaves England. His goal: cross Antarctica.", .30),
    ('plan2', 'Eighteen hundred miles, past the *South Pole.*|Nobody has ever done it.', None, .30),
    ('plan3', 'This is his ship. The *Endurance.*|A hundred forty-four feet of oak and pine.', None, .30),
    ('plan4', "Let's cut her open. At the front,|the wood is more than *four feet* thick.", None, .30),
    ('plan5', 'Behind it: bunks for the sailors,|and a hold full of *food and coal.*', None, .30),
    ('plan6', 'Then the boiler. And the steam engine,|in the biggest *open space* on the ship.', None, .30),
    ('plan7', 'On deck: *sixty-nine* dogs.|One cat. And a banjo.', None, .30),
    ('plan8', 'And in a *locker,*|one stowaway.', None, .35),
    ('plan9', 'But she was never built for *this* trip.|She was built for *tourists.*', None, .30),
    ('plan10', 'Rich ones, who wanted to hunt polar bears|along the *edge* of the Arctic ice.', None, .30),
    ('plan11', 'The edge.|He is taking her to the *middle.*', None, .60),

    ('trap1', '*January, 1915.* For six weeks,|she has pushed her way through broken ice.', 'January, nineteen fifteen. For six weeks, she has pushed her way through broken ice.', .30),
    ('trap2', 'The coast is now|only *one day* away.', None, .35),
    ('trap3', 'Then a storm blows|all that ice *together.*', None, .30),
    ('trap4', 'And overnight, it *closes.*', None, .45),
    ('trap5', 'One man writes that she is stuck,|"like an *almond* in the middle of a chocolate bar."', None, .30),
    ('trap6', 'They go at the ice with saws and picks.|For *twenty-four hours.*', None, .30),
    ('trap7', 'That gets them a third of the way|to open water. Then they *stop.*', None, .40),
    ('trap8', 'And here is the strange part. All this ice|is *moving.* And it takes the ship along.', None, .30),
    ('trap9', 'Frozen in place, she will travel|more than *five hundred miles.*', None, .30),
    ('trap10', 'In May, the sun goes down.|It stays away for *seventy-nine days.*', None, .30),
    ('trap11', 'So they build ice houses for the dogs,|and play *soccer* on the sea.', None, .30),
    ('trap12', 'They move into the warm part of the hold.|They call it the *Ritz.*', None, .30),
    ('trap13', 'And then, in July,|they hear noises. From *under* the ship.', None, .60),

    ('weak1', 'How does ice kill a ship?|Not by *hitting* her.', None, .30),
    ('weak2', 'Endurance can take a hit.|That is what the thick nose is *for.*', None, .30),
    ('weak3', 'What she cannot take|is a *squeeze.*', None, .35),
    ('weak4', 'Here is a ship that can. The *Fram,*|from Norway. Her belly is round, like a bowl.', None, .30),
    ('weak5', 'Squeeze her, and she slides *up.*|Right out of the ice.', None, .35),
    ('weak6', 'Endurance is long and slim,|with a *keel* sticking out below.', None, .30),
    ('weak7', 'So the only thing that holds her sides apart|is a row of thick *beams.*', None, .30),
    ('weak8', 'Except here. In the *engine room.*', None, .30),
    ('weak9', 'The engine needs the space,|so the beams are cut *short.*', None, .30),
    ('weak10', 'Only *one* goes|all the way across.', None, .40),
    ('weak11', 'In *2025,* an ice engineer from Finland|went through the plans, and the old diaries.', 'In twenty twenty-five, an ice engineer from Finland went through the plans, and the old diaries.', .30),
    ('weak12', 'And he found something uncomfortable.|Shackleton already *knew.*', None, .35),
    ('weak13', 'Three years earlier, he had told the builders|of *another* ship to add extra beams.', None, .30),
    ('weak14', 'That ship froze into the *same sea.*|She survived.', None, .35),
    ('weak15', 'And about Endurance, he wrote to his wife|that he would *trade her* for his old ship.', None, .30),
    ('weak16', 'He sailed anyway.|We may never know *why.*', None, .60),

    ('crush1', '*October, 1915.* Spring is coming.|And the ice begins to *push.*', 'October, nineteen fifteen. Spring is coming. And the ice begins to push.', .30),
    ('crush2', 'Beams bend. Steel plates buckle.|The whole ship leans *thirty degrees.*', None, .40),
    ('crush3', 'Then the ice lifts her tail,|and rips the *rudder* off.', None, .30),
    ('crush4', 'It tears out part of the keel.|Her *backbone.*', None, .35),
    ('crush5', 'The sea comes in,|and the pumps cannot keep *up.*', None, .40),
    ('crush6', "Five o'clock in the afternoon.|Shackleton gives the order. Everybody *out.*", None, .50),
    ('crush7', 'It is eight degrees below *zero.*', None, .30),
    ('crush8', 'Each man may keep|*two pounds* of his own things.', None, .30),
    ('crush9', 'So *gold coins* go into the snow.|Family photographs stay.', None, .30),
    ('crush10', 'And one thing breaks the rule. The *banjo.*|Shackleton calls it a "mental tonic."', None, .30),
    ('crush11', 'The photographer dives|into the flooded ship to save his *pictures.*', None, .30),
    ('crush12', 'He keeps a hundred twenty glass plates,|and has to smash *four hundred.*', None, .40),
    ('crush13', '*November 21.* The stern goes up.|And the ice closes *over* her.', 'November twenty-first. The stern goes up. And the ice closes over her.', .80),

    ('floe1', 'Now their home is a sheet of ice,|floating on almost *two miles* of water.', None, .30),
    ('floe2', 'They try to *walk.*|But they need the boats, and each one weighs a ton.', None, .30),
    ('floe3', 'Seven days of pulling.|Seven and a half *miles.*', None, .40),
    ('floe4', 'So Shackleton does the hardest thing of all.|He *stops.*', None, .30),
    ('floe5', 'They call the place *Patience Camp.*|They stay for more than three months.', None, .30),
    ('floe6', 'Because the ice is drifting *north.*|The camp itself is the ride.', None, .30),
    ('floe7', 'They eat seals and penguins,|and burn the *fat* to cook.', None, .30),
    ('floe8', 'And when the food runs low,|they have to shoot the *dogs.*', None, .50),
    ('floe9', 'Then, in April,|the floe *cracks.* Right under their boats.', None, .40),
    ('floe10', 'After fourteen months in the ice,|it is time to *row.*', None, .60),

    ('isle1', 'Three open boats.|*Seven days.*', None, .30),
    ('isle2', 'The captain goes|without sleep for *eighty hours.*', None, .35),
    ('isle3', 'And then: *rock.*|A place called Elephant Island.', None, .30),
    ('isle4', 'It is the first solid ground|under their feet in *497 days.*', 'It is the first solid ground under their feet in four hundred ninety-seven days.', .40),
    ('isle5', "You'd think it ends here.|But *nobody lives* on this island.", None, .30),
    ('isle6', 'Nobody will come looking, either.|So somebody has to go and *get help.*', None, .30),
    ('isle7', 'From a whaling station,|*eight hundred miles* away. In a lifeboat.', None, .60),

    ('boat1', 'This is the *James Caird.*|Twenty-two and a half feet long.', None, .30),
    ('boat2', 'The carpenter makes her sides higher,|and gives her a lid of *canvas.*', None, .30),
    ('boat3', 'He seals the gaps with paint,|lamp wick, and *seal blood.*', None, .30),
    ('boat4', "Sandbags and rocks go in the bottom,|so she won't roll *over.*", None, .30),
    ('boat5', 'Then *six* men squeeze in.|Three on watch. Three under the lid, in the dark.', None, .30),
    ('boat6', 'Twenty-two stay on the beach,|and *wait.*', None, .50),
    ('boat7', 'Now look at the target.|This *tiny* island.', None, .30),
    ('boat8', 'One small mistake in the math, and they miss it.|Behind it, there is only *ocean.*', None, .30),
    ('boat9', 'To know where he is,|the captain has to measure the *sun.*', None, .30),
    ('boat10', 'From a jumping boat, under solid cloud.|On the whole trip, he gets *four* clear looks.', None, .35),
    ('boat11', 'The spray freezes. The boat gets so heavy|that she floats like a *log.*', None, .30),
    ('boat12', 'So they crawl out onto the ice,|and *chop.*', None, .40),
    ('boat13', 'One night, Shackleton sees a line|of *clear sky* behind them.', None, .40),
    ('boat14', "It isn't the sky.|It is the top of a *wave.*", None, .90),
    ('boat15', 'They bail for their *lives.*|And the little boat stays up.', None, .40),
    ('boat16', 'Then, after two weeks:|black cliffs. *South Georgia.*', None, .30),
    ('boat17', 'They made it.|And they are on the *wrong side.*', None, .60),

    ('climb1', 'The whalers are on the other coast.|By sea, a hundred fifty miles. The boat is *finished.*', None, .30),
    ('climb2', 'So three men will *walk.*|Straight over the top.', None, .30),
    ('climb3', 'Nobody has ever crossed this island.|The map has *no middle.*', None, .30),
    ('climb4', 'They twist *screws* from the boat|into the soles of their boots.', None, .30),
    ('climb5', 'They take fifty feet of rope.|No tent. No *sleeping bags.*', None, .35),
    ('climb6', 'By evening, they are stuck on a ridge.|Fog behind them. And below... they *cannot see.*', None, .35),
    ('climb7', 'If they stay, they freeze.|So they coil the rope, sit on it, and *let go.*', None, .70),
    ('climb8', 'Nine hundred feet.|In about *three minutes.*', None, .40),
    ('climb9', 'They land in a pile|of soft *snow.*', None, .40),
    ('climb10', "At seven o'clock in the morning,|they hear a *steam whistle.*", None, .30),
    ('climb11', 'The first sound of other people|in *seventeen months.*', None, .40),
    ('climb12', 'Thirty-six hours after they started,|they reach the station. Two boys see them, and *run.*', None, .30),
    ('climb13', 'The manager opens his door.|He has no idea *who they are.*', None, .30),
    ('climb14', 'And Shackleton asks: "Tell me,|when was the *war* over?"', 'And Shackleton asks: Tell me, when was the war over?', .50),
    ('climb15', '"The war is *not* over.|Millions are being killed. The world is mad."', 'The war is not over. Millions are being killed. The world is mad.', .70),

    ('wait1', 'And back on Elephant Island,|twenty-two men live *under* two boats.', None, .30),
    ('wait2', 'Two stone walls. Two hulls, upside down.|It is too low to *stand up.*', None, .30),
    ('wait3', 'In here, the doctors take off|the stowaway\'s frozen *toes.*', "In here, the doctors take off the stowaway's frozen toes.", .35),
    ('wait4', 'And day after day, Frank Wild says it again: "Get your|things ready, boys. The *boss* may come today."', 'And day after day, Frank Wild says it again: Get your things ready, boys. The boss may come today.', .35),
    ('wait5', 'The boss is *trying.* Ice stops his first ship.|And the second. And the third.', None, .35),
    ('wait6', 'The fourth is a small ship, borrowed from *Chile.*|No radio. No heat.', None, .30),
    ('wait7', 'And one condition:|she must not go *into ice.*', None, .40),
    ('wait8', '*August 30.* There is a gap in the ice.|And a ship.', 'August thirtieth. There is a gap in the ice. And a ship.', .30),
    ('wait9', 'Shackleton shouts across the water:|"Are you all *well?*"', 'Shackleton shouts across the water: Are you all well?', .45),
    ('wait10', '"We are all well, *boss.*"', 'We are all well, boss.', .60),
    ('wait11', 'After a hundred twenty-eight days,|*twenty-two* out of twenty-two.', None, .70),

    ('truth1', 'There is a part of this story|that often gets *left out.*', None, .30),
    ('truth2', 'On the far side of Antarctica,|a *second* team was putting out food for him.', None, .30),
    ('truth3', 'They hauled it for months.|For a crossing that never *came.*', None, .35),
    ('truth4', '*Three* of those men died.', None, .80),

    ('found1', 'Shackleton went south once more.|His heart gave out at *South Georgia.*', None, .30),
    ('found2', 'He was buried there|on *March 5, 1922.*', 'He was buried there on March fifth, nineteen twenty-two.', .45),
    ('found3', 'And then, in our time,|a *robot* went down under the ice.', None, .30),
    ('found4', 'Almost two miles deep,|she is *standing upright.*', None, .40),
    ('found5', 'It is so cold and dark down there|that you can still *read her name.*', None, .35),
    ('found6', 'She lay four miles from the spot|her captain had worked out, *from the sun.*', None, .35),
    ('found7', 'And the day they found her?|*March 5, 2022.*', 'And the day they found her? March fifth, twenty twenty-two.', .40),
    ('found8', 'One hundred years after his burial.|To the *day.*', None, .70),

    ('end1', 'So how did twenty-eight men|get home?', None, .30),
    ('end2', 'Not because of the ship.|She was made for *tourists.*', None, .30),
    ('end3', 'It took a canvas lid. Boot screws.|And a *banjo.*', None, .35),
    ('end4', 'And a boss who gave up his ship, and his dream,|but kept coming *back.*', None, .50),
    ('end5', 'The ship was called Endurance.|But it was the *men* who had it.', None, 1.00),
])
LINES = N.lines
CHAPTERS = {N('open1'): 'Crushed by ice', N('plan1'): 'A ship built for tourists', N('trap1'): 'One day from land', N('weak1'): 'The weak spot', N('crush1'): 'Everybody out',
            N('floe1'): 'Camping on the sea', N('isle1'): '497 days', N('boat1'): 'A lifeboat with a canvas lid', N('climb1'): 'The island with no middle', N('wait1'): 'Under two boats',
            N('truth1'): 'The part that gets left out', N('found1'): 'To the day', N('end1'): 'Why all 28 got home'}
DAY = [(0, '#cfe0e9'), (24, '#a8cadb'), (110, '#6ba0c3'), (300, '#467ba6')]
GRAY = [(0, '#b4c2cc'), (40, '#8c9fae'), (150, '#61768a'), (300, '#46596c')]
LOW = [(0, '#f4c894'), (16, '#dfa383'), (62, '#8790ad'), (200, '#40598a')]
DUSK = [(0, '#dd8a5e'), (20, '#b0647a'), (80, '#514a7c'), (200, '#20264e')]
NIGHT = [(0, '#20365e'), (36, '#121f42'), (150, '#090f28'), (400, '#040817')]
STORM = [(0, '#5f7180'), (50, '#43535f'), (150, '#2c3843'), (300, '#1c252e')]
LIGHT = dict(day=(DAY, 0., 1.), gray=(GRAY, .16, .94), low=(LOW, .12, 1.), dusk=(DUSK, .48, .96), night=(NIGHT, .86, .9), storm=(STORM, .42, .82))      # sky, how blue the ice is, how bright
DIM = dict(day=None, gray=(.92, .94, .98), low=(1., .93, .86), dusk=(.80, .66, .74), night=(.36, .44, .70), storm=(.60, .66, .74))                       # what the light does to a ship
R = np.random.default_rng(1915).random((500, 4))


# --- tools --------------------------------------------------------------------------
def big(f, key, text, colour=GOLD, size=150, sub=None, delay=.1, y=215, until=None, back=False):
    f.big(N(key), text, y, size, colour, sub, delay, None if until is None else N(until), back)


def part(f, i, share, span=.16):
    """0 to 1 at a share of line i's own length, so pictures stay with the words at any reading speed."""
    a, b = f.q[i]
    return ss((f.t - a - share * (b - a)) / span)


def when(f, key, share=0.):
    """Seconds from the start of a line to a share of its length: a delay for big()."""
    a, b = f.q[N(key)]
    return share * (b - a)


def outdoors(f, light='day', ice=True, stars=None, near=1., seed=3):
    """Sky, sea and the far ice."""
    sky, cold, tone = LIGHT[light]
    f.sky(E.water(f, cold) + sky, (1. if light == 'night' else .25 if light == 'dusk' else 0.) if stars is None else stars)
    if ice:
        E.plain(f, cold, tone, seed, near)


def sheet(f, x0, x1, light='day', **k):
    _, cold, tone = LIGHT[light]
    E.floe(f, x0, x1, cold=cold, tone=tone, **k)


def heap(f, x, y, w, h, light='day', seed=1, size=4., n=None):
    _, cold, tone = LIGHT[light]
    with f.world() as p:
        E.ridge(p, x, y, w, h, seed, tone, cold, size, n)


def snowing(f, n=150, a=.8, wind=6., fall=.06, size=1.):
    """Snowflakes in pixels."""
    for u, v, s, q in R[:n]:
        y = (v + f.t * (fall + .06 * s)) % 1 * (H + 20) - 10
        x = (u * W + f.t * wind * 9 * (.4 + s) + 26 * math.sin(f.t * 1.1 + q * 9)) % W
        f.s.dot(x, y, (1.4 + 3. * s * q) * size, (.95, .98, 1), a * (.4 + .6 * q))


def ring(f, x, y, rx, ry, colour=RED, k=1., w=9):
    """A hand-drawn looking ring that closes around a world point. Radii in pixels."""
    if k <= 0 or f.clean:
        return
    c, (sx, sy) = f.s.c, f.px(x, y)
    for extra, tone in ((7, (0, 0, 0)), (0, colour)):
        c.save()
        c.translate(sx, sy)
        c.scale(rx, ry)
        c.new_path()
        c.arc(0, 0, 1, -2.2, -2.2 + 6.4 * eo(k))
        c.restore()
        c.set_source_rgba(*tone[:3], .95 if extra == 0 else .5)
        c.set_line_width(w + extra)
        c.stroke()


def span(f, a, b, text='', colour=GOLD, k=1., size=64, w=9, dy=-24, dx=0., align='c'):
    """A measuring arrow with two heads between two world points."""
    if k <= 0:
        return
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    f.arrow(m, a, colour, w, k)
    f.arrow(m, b, colour, w, k)
    if text:
        f.label(text, *m, size, colour, k, dy=dy, dx=dx, align=align)


def panels(f, painters, ks, gap=16):
    """Pictures side by side, each with its own camera; ks slide them in."""
    f._bake()
    n = len(painters)
    wide = (W - gap * (n - 1)) // n
    out = np.zeros((H, W, 3), np.uint8)
    out[:] = (40, 26, 12)
    for j in range(1, n):
        out[:, j * (wide + gap) - gap:j * (wide + gap)] = 10
    for j, (paint, k) in enumerate(zip(painters, ks)):
        if k <= 0:
            continue
        g = type(f)(f.scene, f.t, 30)
        g.clean = f.clean
        paint(g)
        g._bake()
        x, shift = j * (wide + gap), int((1 - eo(k)) * H * (-1 if j % 2 else 1))
        y0, y1 = max(0, shift), min(H, H + shift)
        if y1 > y0:
            m = (W - wide) // 2
            out[y0:y1, x:x + wide] = g.img[y0 - shift:y1 - shift, m:m + wide]
    f.img = out


def chart(f, x, y, z, dim=0.):
    """The map. x, y in degrees from the pole, the Weddell Sea on top."""
    f.view(x, y, z, 540)
    f.sky([(-900, '#123a56'), (900, '#123a56')])
    f.art(E.chart())
    f.veil('#04121e', dim)


def pin(f, name, text='', colour=RED, k=1., size=56, dx=0., dy=-44, r=13, align='c', pulse=True):
    """A place on the map."""
    if k <= 0:
        return
    q = E.polar(*(E.PLACE[name] if isinstance(name, str) else name))
    sx, sy = f.px(*q)
    if pulse:
        u = f.t * .9 % 1
        f.s.ring(sx, sy, r + 46 * u, colour, (1 - u) * .8 * k, 5)
    f.s.dot(sx, sy, r + 4, (.02, .03, .05), k)
    f.s.dot(sx, sy, r, colour, k)
    if text:
        f.label(text, *q, size, WHITE, k, align=align, dx=dx, dy=dy)


def crew(p, xs, y, t, h=5.8, step=0., face=1, seed=0, light='day', **k):
    """Several men in different clothes."""
    wear = ('wool', 'smock', 'tan', 'green', 'boss', 'coat', 'grime2', 'grime')
    for n, x in enumerate(xs):
        a = 5 * math.sin(t * 1.3 + n * 2 + seed)
        limbs = E.stride(t, step, 5., n * 1.7) if step else dict(arm=(14 + a, 20), arm2=(-10, 16))
        E.sailor(p, x, y(x) if callable(y) else y, h * (1 - .05 * ((n * 7 + seed) % 3)), wear[(n * 3 + seed) % 8] if light != 'shade' else 'shade', face=face if isinstance(face, int) else face[n % len(face)], skin=(n + seed) % 4, hair=(n * 3 + seed) % 4, **{**limbs, **k})


def figures(f, n, cols, x, y, dx, dy, h, colour, k=None):
    """A row of standing men as a count. k(i) is 0 to 1 per man; colour(i) his tint."""
    for i in range(n):
        a = 1. if k is None else k(i)
        if a <= 0:
            continue
        r, q = divmod(i, cols)
        c, sx, sy = colour(i), x + q * dx, y + r * dy
        s = h * (.7 + .3 * eo(a))
        for extra, tone in ((7, (.02, .03, .05)), (0, c)):
            f.s.dot(sx, sy - s * .88, s * .105 + extra / 2, tone, a)
            f.s.c.set_line_cap(1)
            f.s.c.set_source_rgba(*tone[:3], a)
            for pts, w in ((((0, .70), (0, .42)), .24), (((-.055, .42), (-.055, .04)), .105), (((.055, .42), (.055, .04)), .105), (((-.155, .70), (-.175, .42)), .075), (((.155, .70), (.175, .42)), .075)):
                f.s.c.set_line_width(s * w + extra)
                f.s.c.move_to(sx + s * pts[0][0], sy - s * pts[0][1])
                f.s.c.line_to(sx + s * pts[1][0], sy - s * pts[1][1])
                f.s.c.stroke()


def crack(p, pts, k=1., w=.9, seed=1, light='#8fd0ea'):
    """A jagged split that opens along a line."""
    if k <= 0:
        return
    r = np.random.default_rng(seed).random((60, 2)) - .5
    line = []
    for a, b in zip(pts, pts[1:]):
        for j in range(5):
            u, n = j / 5, len(line)
            line.append((mix(a[0], b[0], u) + 1.0 * r[n % 60][0], mix(a[1], b[1], u) + 1.0 * r[n % 60][1]))
    line = line[:max(2, int(len(line) * eo(k)))]
    m = len(line)
    wide = [w * k * (.35 + .65 * math.sin(math.pi * (j + .6) / (m + .2))) * (.7 + .8 * abs(r[j % 60][0])) for j in range(m)]
    body = [(x - q * .5, y + q * .12) for (x, y), q in zip(line, wide)] + [(x + q * .5, y - q * .12) for (x, y), q in zip(line[::-1], wide[::-1])]
    p.poly(body, '#06080c', edge=light, ew=.16)


def splinters(p, x, y, n=9, s=1.6, seed=2, tone='#d29a57'):
    for a, b, c, e in np.random.default_rng(seed).random((n, 4)):
        q = 2 * math.pi * a
        u, v = x + 1.2 * s * (b - .5), y + 1.2 * s * (c - .5)
        l = s * (.6 + e)
        p.poly([(u - .16 * math.sin(q), v + .16 * math.cos(q)), (u + .16 * math.sin(q), v - .16 * math.cos(q)), (u + l * math.cos(q), v + l * math.sin(q))], tint(tone, .8 + .4 * b), edge=E.INK, ew=.06)


def jets(f, pts, n=22, reach=7., seed=1, colour='#cfeefc'):
    """Water shooting in through holes: pts are (x, y, direction)."""
    with f.world() as p:
        for m, (x, y, d) in enumerate(pts):
            for a, b, c, e in np.random.default_rng(seed + m).random((n, 4)):
                u = (a + f.t * (1.3 + .5 * b)) % 1
                p.disc(x + d * reach * u * (.6 + .6 * c), y + .5 * (b - .5) - reach * .8 * u * u, .14 + .34 * e, colour, .9 * (1 - u))


def crushed(f, turn, x=0., y=0., k=1.):
    """The wounds of the ship while the ice breaks her."""
    with f.world() as p:
        with p.at(x, y, turn):
            crack(p, [(-46, 7.6), (-43, 1), (-45, -5), (-41, -11.5)], k, 1.5, 3)
            crack(p, [(-29, 8), (-31, 2), (-27.5, -4), (-30, -11.5)], k, 1.3, 5)
            crack(p, [(4, 7), (6, 1), (3, -5), (5, -11.5)], k * .9, .9, 7)
            crack(p, [(58, 11), (55, 4), (58, -3)], k * .8, .8, 9)
            for n, (u, v) in enumerate(((-45, 5.6), (-42, -9), (-30, 5.5), (-28, -8.5), (5, -9.5))):
                splinters(p, u, v, int(10 * k), 2.2, 11 + n)


# --- shots --------------------------------------------------------------------------
def s_open(f, i0):
    c, i, t = N, f.i, f.t
    if i == c('open1'):
        u = min(t, 5)
        turn, lift = -8.5 - .5 * u, 5.0 + .35 * u
        f.view(mix(6, 2, ss(u / 4)), mix(18, 15, ss(u / 4)), mix(9.6, 11.2, ss(u / 4.5)), 590)
        f.shake(2.6 + 2.2 * abs(math.sin(t * 1.7)))
        outdoors(f, 'dusk')
        heap(f, -36, -18, 58, 15, 'dusk', 21, 6.5, 26)           # ice underneath lifts the stern
        sheet(f, -400, -60, 'dusk', deep=10)
        sheet(f, 64 - .6 * u, 420, 'dusk', deep=10, seed=4)
        heap(f, -92, 2, 52, 15, 'dusk', 5, 6)
        E.place(f, 'inside', 0, lift, turn)
        crushed(f, turn, 0, lift, .75 + .05 * u)
        jets(f, [(*E.at(-43.5, -3, 0, lift, turn), 1), (*E.at(-29, -5, 0, lift, turn), -1), (*E.at(5, -7, 0, lift, turn), 1)], 24, 7)
        heap(f, 88 - .8 * u, 1, 58, 20, 'dusk', 8, 6.5)
        heap(f, 66 - .6 * u, -7, 22, 12, 'dusk', 9, 6)
        with f.world() as p:
            for n, x in enumerate((116, 126, 139, 150)):
                E.sailor(p, x + 9 * u, 1.9, 5.9, ('wool', 'smock', 'green', 'coat')[n], lean=14, skin=n, hair=n, **E.stride(t, 1.1, 9, n))
            for n, x in enumerate((24, 36)):
                q = E.at(x + 2.2 * u, 6.9 + E.sheer(x), 0, lift, turn)
                E.sailor(p, *q, 5.9, ('tan', 'wool')[n], lean=10, skin=n, **E.stride(t, 1., 9, n))
        for n in range(3):
            f.burst(*E.at((-44, -29, 58)[n], (0, 3, 2)[n], 0, lift, turn), .5 + .9 * n, 26, 34, '#e9c38c', 1., 1.2, seed=n, up=True)
        f.bloom(.55, 165)
        snowing(f, 120, .7, 10)
        f.big(0, 'CRUSHED BY ICE', 205, 165, WHITE, None, -.3)
    elif i == c('open2'):
        u = f.since(i)
        f.view(mix(108, 116, ss(u / 4)), 9, mix(17, 14.5, ss(u / 4)), 620)
        outdoors(f, 'dusk')
        sheet(f, 60, 420, 'dusk', deep=9, seed=4)
        E.place(f, 'skin', 0, 6.5, -11, tone=DIM['dusk'])
        heap(f, 84, 0, 40, 15, 'dusk', 8, 6)
        with f.world() as p:
            p.lamp(128, 3, 34, (1, .74, .42), .30)
            crew(p, [101 + 2.75 * n for n in range(20)], 1.7, t, face=(-1, -1, 1, -1, 1))
            crew(p, [105 + 5.4 * n for n in range(8)], .5, t, 6.2, face=(1, -1, -1), seed=3)
        f.bloom(.5, 170)
        snowing(f, 130, .7, 8)
        f.hud('ON THE ICE', str(int(28 * eo(f.since(i, .1) / 1.1))), 'MEN')
    elif i == c('open3'):
        q = E.polar(*E.PLACE['lost'])
        chart(f, mix(q[0] + 3, q[0] + 6, f.k(i, 0, 4)), mix(q[1] + 1, q[1] + 4, f.k(i, 0, 4)), mix(46, 24, f.k(i, -.1, 2.6)))
        with f.world() as p:
            for n in range(3):
                u = (t * .55 + n / 3) % 1
                p.disc(*q, 7 * u, None, .8 * (1 - u), edge=RED, ew=5 / f.z)
        f.s.dot(*f.px(*q), 15, (.02, .03, .05))
        f.s.dot(*f.px(*q), 11, RED)
        k = part(f, i, .58)
        f.label('?', q[0], q[1], 230, GOLD, k, dy=-70)
        big(f, 'open3', 'NO WAY TO CALL', WHITE, 140, delay=.5)
    elif i == c('open4'):
        u = f.since(i)
        f.view(0, 10.4, 20 + .3 * u, 640)
        outdoors(f, 'low')
        sheet(f, -400, 400, 'low', deep=8)
        with f.world() as p:
            p.lamp(-6, 4, 44, (1, .80, .5), .7)
            p.disc(-6, 4.4, 2.6, '#fff0cf')
            crew(p, [-40, -35.5, -30.5, -26, -21], 1.6, t, 6.4, light='shade')
            a = .75 + .25 * math.sin(t * 3)                      # a ship that is not there yet
            hull = [(10, 6), (12.5, 1.5), (38, 1.5), (42, 7), (32, 6.2), (15, 6.2)]
            for colour, more in (('#3a2a4a', .30), ('#ffffff', 0)):
                for q, w in ((hull + hull[:1], .34), ([(19, 6.2), (19, 9.6), (29, 9.6), (29, 6.2)], .34), ([(22.5, 9.6), (22.5, 14), (25.5, 14), (25.5, 9.6)], .34), ([(14.5, 6), (14.5, 17)], .28), ([(35, 6), (35, 17)], .28)):
                    p.line(q, colour, w + more, a, dash=[1.1, .9])
        f.bloom(.55, 165)
        months = ('OCTOBER 1915', 'NOVEMBER 1915', 'DECEMBER 1915', 'JANUARY 1916', 'FEBRUARY 1916', 'MARCH 1916', 'APRIL 1916', 'MAY 1916', 'JUNE 1916', 'JULY 1916', 'AUGUST 1916')
        f.hud('HELP ARRIVES', months[int(10 * cl(f.since(i, .1) / 1.5))].split()[0], months[int(10 * cl(f.since(i, .1) / 1.5))].split()[1])
        big(f, 'open4', '10 MONTHS', GOLD, 170, delay=when(f, 'open4', .55))
    else:
        f.sky([(-600, '#071624'), (600, '#12324a')])
        for a, b, e, g in R[:60]:
            f.s.dot(a * W, b * H, 2 + 2 * g, (.7, .9, 1), .25)
        k = lambda n: cl((f.since(i) - .035 * n) / .2)
        figures(f, 28, 14, 220, 560, 114, 320, 250, lambda n: GOLD if part(f, i, .35 + .012 * n) > .5 else (.55, .66, .76), k)
        big(f, 'open5', 'HOW DID ALL 28 GET HOME?', GOLD, 130, delay=when(f, 'open5', .3), y=190)


def paint_white(f, k):
    """The ship as she was first painted: white and gold."""
    f.art(E.ship('sail'), tone=(1., 1., 1.))
    with f.world() as p:
        out = E.hull()
        with p.clip([(x, max(y, .1)) for x, y in out]):
            p.poly(out, '#f3eee0', k)
            for y in np.arange(0, 14, 1.25):
                p.line([(x, y + E.sheer(x) * max(0, (y + 11) / 20)) for x in np.linspace(-75, 76, 40)], '#b9b09a', .10, .8 * k)
            p.line([(x, E.rail(x) - 1.5) for x in np.linspace(-74, 76, 40)], '#c9982f', .6, k)
            p.line([(x, 1.2) for x in np.linspace(-74, 76, 10)], '#c9982f', .35, k)
        p.poly(out, None, k, edge=E.INK, ew=.35)


def s_plan(f, i0):
    c, i, t = N, f.i, f.t
    if i == c('plan1'):
        u = f.since(i)
        f.view(mix(-26, 14, ss(u / 6)), 27, 8.3, 640)
        outdoors(f, 'day', ice=False)
        f.puffs(-130, 60, 10, 14, 620, 46, '#ffffff', .5, .02, drift=70, seed=5)
        b = .8 * math.sin(t * 1.3)
        E.place(f, 'sail', -6 + 3.4 * u, .5 + .5 * math.sin(t * 1.6), b * .7)
        waves(f, 1.1)
        big(f, 'plan1', 'AUGUST 1914', WHITE, 140, 'GOAL: CROSS ANTARCTICA')
    elif i == c('plan2'):
        chart(f, 0, 3.5, mix(17, 19.5, f.k(i, 0, 5)))
        a, b = (-35.2, -77.8), (166.5, -77.7)
        k = part(f, i, .05, (f.q[i][1] - f.q[i][0]) * .5)
        line = [a, (-36, -84), (-36, -89.7), (166, -87), b]
        q = E.dotted(f, line, k, GOLD, 12)
        pin(f, 'pole', 'SOUTH POLE', WHITE, part(f, i, .30), 54, dx=36, dy=18, align='l', pulse=False)
        pin(f, a, '', GOLD, 1, pulse=False)
        f.s.dot(*f.px(*q), 15, GOLD)
        big(f, 'plan2', '1,800 MILES', GOLD, 160, 'ON FOOT, WITH DOGS', delay=.2)
    elif i <= c('plan6'):
        cx, cy, z = f.track([(c('plan3'), (10, 20, 8.6)), (c('plan4'), (60, 5.5, 33)), (c('plan5'), (26, 2.2, 23)), (c('plan6'), (-31, 1.6, 29))], 1.5)
        f.view(cx + .5 * math.sin(t * .5) * 8 / z, cy, z, 570)
        outdoors(f, 'day', ice=False)
        peel = f.k(c('plan4'), -.1, 1.1)
        E.place(f, 'inside')
        if peel < 1:
            E.place(f, 'skin', keep=(None, mix(104, -80, peel)), rough=1.2)
        if i >= c('plan5'):
            with f.world() as p:
                E.sailor(p, 9, -1, 5.6, 'wool', arm=(50 + 8 * math.sin(t * 2), 40), arm2=(20, 40), hair=1)
                E.sailor(p, 15.5, -1, 5.6, 'tan', face=-1, arm=(40, 50), arm2=(15, 30), skin=1, hair=2)
                E.sailor(p, -25.8, -8, 5.6, 'grime', arm=(40 + 20 * math.sin(t * 4), 20), arm2=(30 + 20 * math.sin(t * 4), 10), lean=14, skin=2)
        if peel < 1:
            waves(f, .8, front=.10)
        else:
            waves(f, .8, front=.10, x1=-60.5)
            waves(f, .8, front=.10, x0=66)
        f.bloom(.4, 180)
        if i == c('plan3'):
            k = part(f, i, .42, .3)
            span(f, (-73, -14.6), (73.5, -14.6), '', GOLD, k, w=11)
            f.tag('144 FEET', 0, -14.6, GOLD, k, 84, 'c')
            big(f, 'plan3', 'ENDURANCE', WHITE, 150)
        elif i == c('plan4'):
            k = part(f, i, .55, .3)
            span(f, (64.9, 1.6), (69.9, .2), '', GOLD, k, w=12)
            f.label('4 FEET +', 72.5, 5.2, 110, GOLD, k, 'l')
            f.label('OF SOLID OAK', 72.5, 2.6, 56, WHITE, k, 'l')
        elif i == c('plan5'):
            f.label('BUNKS', 45, 12.2, 84, GOLD, part(f, i, .15))
            f.label('FOOD AND COAL', 16, 12.2, 84, GOLD, part(f, i, .62))
        else:
            k = part(f, i, .58, .3)
            f.label('BOILER', -17.5, 9.7, 78, WHITE, part(f, i, .08))
            f.label('ENGINE', -40, 9.7, 78, WHITE, part(f, i, .30))
            with f.world() as p:
                p.box(E.ENGINE[0] + .2, -8.6, E.ENGINE[1] - .2, 7.0, GOLD, .10 * k, edge=GOLD, ew=.35 * k + .001)
            big(f, 'plan6', 'ONE BIG OPEN SPACE', GOLD, 130, delay=when(f, 'plan6', .58), y=180)
    elif i == c('plan7'):
        u = f.since(i)
        f.view(mix(21, 24, ss(u / 4)), 11.2, 46, 590)
        outdoors(f, 'day', ice=False)
        E.place(f, 'skin')
        y = lambda x: E.DECK + E.sheer(x) + 2.5
        with f.world() as p:
            p.box(-20, 2, 90, 8.7, '#8a6136')                     # the near rail is cut away
            for x in np.arange(-20, 90, 1.5):
                p.line([(x, 2), (x, 8.7)], '#5f3e20', .10)
            p.box(-20, 8.3, 90, 9.0, '#a9733c', edge=E.INK, ew=.10)
            for n, x in enumerate((8.5, 13.5, 27.5, 32, 36.5)):
                E.dog(p, x + .3 * math.sin(t * 2 + n), 9, 1.02, face=(1, -1, 1, -1, -1)[n], t=t + n, tone=('#8c8378', '#4c443e', '#c9bfae', '#6e5a48', '#a89a88')[n], sit=n in (1, 3))
            E.sailor(p, 21, 9, 5.9, 'boss', arm=(36 + 12 * math.sin(t * 9), 70), arm2=(-20, 130), nod=8)
            E.banjo(p, 21.7, 11.6, .80, -58)
            x, q = 17.2, 9                                         # the cat
            p.poly([(x - .8, q), (x - .7, q + .9), (x, q + 1.2), (x + .5, q + 1.0), (x + .6, q)], '#4a433e', edge=E.INK, ew=.06)
            p.disc(x + .7, q + 1.35, .36, '#4a433e', edge=E.INK, ew=.06)
            for s in (-.2, .2):
                p.poly([(x + .7 + s - .12, q + 1.58), (x + .7 + s + .12, q + 1.58), (x + .7 + s, q + 1.95)], '#4a433e', edge=E.INK, ew=.04)
            p.line([(x - .75, q + .1), (x - 1.5, q + .3), (x - 1.6, q + 1.0 + .2 * math.sin(t * 3))], E.INK, .22)
            p.line([(x - .75, q + .1), (x - 1.5, q + .3), (x - 1.6, q + 1.0 + .2 * math.sin(t * 3))], '#4a433e', .14)
        f.hud('DOGS', str(int(69 * eo(f.since(i, .1) / 1.0))), 'ON DECK')
        f.label('1 CAT', 17.2, 11.6, 64, WHITE, part(f, i, .48))
        f.label('1 BANJO', 24.4, 15.6, 64, GOLD, part(f, i, .72))
    elif i == c('plan8'):
        u = f.since(i)
        f.view(0, 4.2, 92 + 2 * u, 560)
        f.sky([(-20, '#3c2818'), (20, '#6d4b2e')])
        with f.world() as p:
            for y in np.arange(-3, 13, 1.1):
                p.line([(-12, y), (12, y)], '#3a2616', .06, .8)
            p.box(-12, -4, 12, 0, '#4a3220', edge=E.INK, ew=.08)
            for n, x in enumerate((-6.6, -2.2, 2.2)):
                open_ = n == 1
                p.box(x, 0, x + 4.1, 8.4, '#8f6238' if not open_ else '#1a120c', edge=E.INK, ew=.10)
                if not open_:
                    p.box(x + .5, .6, x + 3.6, 3.8, '#7c532e', edge=E.INK, ew=.06)
                    p.box(x + .5, 4.4, x + 3.6, 7.8, '#7c532e', edge=E.INK, ew=.06)
                    p.disc(x + 3.3, 4.1, .16, '#d8ae52', edge=E.INK, ew=.05)
            p.line([(-1.9, 7.6), (1.6, 7.6)], '#9aa0aa', .10)
            for n, (x, tone) in enumerate(((-1.5, '#3b4a2e'), (-.6, '#55513a'), (.4, '#2f3a4c'), (1.2, '#4a4030'))):
                s = .08 * math.sin(t * 1.4 + n)
                p.poly([(x - .55, 7.5), (x + .55, 7.5), (x + .78 + s, 2.4), (x - .72 + s, 2.2)], tone, edge=E.INK, ew=.07)
            w = .10 * math.sin(t * 6) * ss(u - .4)
            for s in (-.62, .52):                                 # two boots under the coats
                p.line([(s, 2.5), (s, .9)], E.INK, .82)
                p.line([(s, 2.5), (s, .9)], '#54402c', .66)
                p.poly([(s - .42, 0), (s - .42, 1.0), (s + .36, 1.0), (s + .52, .55), (s + 1.15 + w, .42), (s + 1.2 + w, 0)], '#54402c', edge=E.INK, ew=.07)
                p.box(s - .44, -.02, s + 1.2 + w, .14, '#1d1612')
            a = mix(4.2, 1.1, ss(u / .5))                          # the door swings open
            p.poly([(-2.2, 0), (-2.2 - a * .6, -.6), (-2.2 - a * .6, 8.9), (-2.2, 8.4)], '#a87443', edge=E.INK, ew=.10)
            p.lamp(4.8, 9.6, 9, (1, .8, .46), .5)
        f.arrow((3.6, 1.9), (1.9, .8), GOLD, 15, part(f, i, .5))
        big(f, 'plan8', 'STOWAWAY', GOLD, 160, delay=when(f, 'plan8', .5))
    elif i == c('plan9'):
        u = f.since(i)
        k = f.k(i, .2, .9)
        f.view(mix(8, 4, ss(u / 4)), 22, 9.4, 600)
        outdoors(f, 'day', ice=False)
        f.puffs(-130, 60, 10, 14, 620, 46, '#ffffff', .5, .02, drift=70, seed=5)
        paint_white(f, k)
        waves(f, .8)
        big(f, 'plan9', 'BUILT FOR TOURISTS', GOLD, 145, 'HER FIRST NAME: POLARIS', delay=when(f, 'plan9', .62), y=190)
    elif i == c('plan10'):
        u = f.since(i)
        f.view(mix(4, 7, ss(u / 5)), 7.0, 31, 600)
        outdoors(f, 'day', ice=False, near=.6)
        E.plain(f, 0, 1, 9, .7)
        f.sky  # the ship's rail on the left, the ice on the right
        with f.world() as p:
            p.poly([(-34, -8), (-7.4, -8), (-5.6, 3), (-4.6, 9.2), (-34, 8.2)], '#f3eee0', edge=E.INK, ew=.22)
            for y in np.arange(-6, 8, 1.25):
                p.line([(-34, y), (-6.6 + y * .16, y + .6)], '#b9b09a', .09, .8)
            p.line([(-34, 6.9), (-5.0, 7.8)], '#c9982f', .5)
            p.line([(-34, 8.4), (-4.6, 9.3)], '#8b5a2e', .5)
            for x in np.arange(-33, -5, 3.2):
                p.line([(x, 8.5), (x, 11.4)], '#8b5a2e', .22)
            p.line([(-34, 11.4), (-5, 12.1)], '#8b5a2e', .34)
            E.sailor(p, -10.2, 8.9, 5.9, 'guest', arm=(70, 85), arm2=(66, 90), beard=False)
            p.box(-8.9, 13.6, -7.9, 14.0, '#22252c', edge=E.INK, ew=.05)
            E.sailor(p, -15.6, 8.8, 5.7, 'suit', arm=(100, -10), arm2=(14, 30), hat='flat', skin=2, hair=1)
            E.sailor(p, -21, 8.7, 5.6, 'guest', arm=(40, 90), arm2=(-10, 20), beard=False, skin=1, hair=3)
            p.poly([(-19.1, 12.2), (-18.7, 13.1), (-19.5, 13.1)], '#dff1fa', edge=E.INK, ew=.05)
        sheet(f, 9, 300, 'day', top=1.4, deep=5)
        with f.world() as p:
            bear(p, 20 - .5 * u, 1.3, 1.15, -1, t)
        waves(f, .5)
        f.label('THE EDGE', 2.2, 7.6, 84, GOLD, part(f, i, .60))
        f.arrow((3.4, 6.9), (8.6, 2.2), GOLD, 13, part(f, i, .60))
        big(f, 'plan10', 'POLAR BEAR CRUISES', WHITE, 130, delay=.3)
    else:
        q = E.polar(-20, -66)
        k = f.k(i, 0, 3.4)
        chart(f, mix(6, 3, k), mix(21, 18, k), mix(44, 50, k))
        a, b = E.polar(-18, -61.5), E.polar(-33, -74.0)
        f.label('THE EDGE', *a, 84, WHITE, f.k(i, 0, .3), dy=-50, dx=60)
        f.s.dot(*f.px(*a), 13, WHITE)
        f.arrow(a, b, RED, 18, part(f, i, .35, .9))
        f.label('THE MIDDLE', *b, 100, RED, part(f, i, .62), dy=96)
        del q


def waves(f, amp=1., front=.34, light='day', x0=None, x1=None):
    """The waterline and a thin veil of water in front."""
    a, b = f.cx - (W / 2 + 20) / f.z, f.cx + (W / 2 + 20) / f.z
    a, b = a if x0 is None else max(a, x0), b if x1 is None else min(b, x1)
    if b <= a:
        return
    _, cold, tone = LIGHT[light]
    q = [(x, amp * (.34 * math.sin(x * .22 + f.t * 1.5) + .2 * math.sin(x * .55 - f.t * 2.2) + .10 * math.sin(x * 1.3 + f.t * 3))) for x in np.linspace(a, b, 160)]
    deep = f.cy - H / f.z if x0 is None and x1 is None else -6.5
    with f.world() as p:
        p.poly(q + [(b, deep), (a, deep)], tuple(mix(u, v, cold) for u, v in zip((.06, .42, .54), (.02, .12, .24))), front)
        p.line(q, tuple(mix(u, v, cold) for u, v in zip((.90, .98, 1.), (.45, .62, .86))), max(2.4 / f.z, .12), .85)


def bear(p, x, y, s=1., face=1, t=0.):
    """A polar bear walking along the edge of the ice."""
    with p.at(x, y, 0, s, sx=s * face):
        sw = math.sin(t * 3.2)
        for q, k, tone in ((-2.4, sw, '#cfcab9'), (2.2, -sw, '#cfcab9'), (-3.2, -sw, '#ece8db'), (1.4, sw, '#ece8db')):
            p.line([(q, 3.2), (q + .5 * k, 1.6), (q + .9 * k + .1, .45)], E.INK, 1.42)
            p.line([(q, 3.2), (q + .5 * k, 1.6), (q + .9 * k + .1, .45)], tone, 1.18)
        p.poly(E.smooth([(-4.2, 2.6), (-4.5, 4.2), (-3.2, 5.5), (-.6, 5.3), (1.8, 5.6), (3.4, 5.5), (5.0, 5.9), (6.2, 5.6), (7.4, 4.8), (7.3, 4.3), (6.0, 4.2), (4.6, 3.9), (3.2, 2.6), (.4, 2.1), (-2.6, 2.0), (-4.2, 2.6)]), '#f3f0e6', edge=E.INK, ew=.14)
        p.disc(4.95, 6.0, .32, '#ece8db', edge=E.INK, ew=.10)
        p.disc(7.35, 4.65, .22, E.INK)
        p.disc(6.15, 5.18, .12, E.INK)
        p.line([(6.4, 4.45), (7.1, 4.5)], E.INK, .08)


@functools.lru_cache(None)
def floes_from_above():
    """Ice floes seen from above: a loose jigsaw of polygons around the origin, each as (centre, outline, tint)."""
    from scipy.spatial import Voronoi
    r = np.random.default_rng(12)
    pts = np.array([(x + r.uniform(-15, 15), y + r.uniform(-15, 15)) for x in range(-260, 261, 42) for y in range(-170, 171, 42)], float)
    v, out = Voronoi(pts), []
    for k, q in enumerate(pts):
        reg = v.regions[v.point_region[k]]
        if reg and -1 not in reg:
            out.append((q, v.vertices[reg], r.random()))
    return out


def from_above(f, gap, light='day', hole=(80, 17), turn=0., drift=0.):
    """Draw the floes with a share `gap` of open water between them, and leave room for the ship."""
    _, cold, tone = LIGHT[light]
    c = lambda u, v: tuple(mix(i, j, cold) * tone for i, j in zip(u, v))
    f.sky([(-900, c((.04, .26, .36), (.02, .10, .19))), (900, c((.05, .32, .43), (.03, .14, .25)))])
    co, si = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    with f.world() as p:
        for n, (q, pts, e) in enumerate(floes_from_above()):
            a = .9 * math.sin(f.t * .7 + n) * gap * 3
            m = []
            for x, y in pts:
                u, v = q[0] + (x - q[0]) * (1 - gap) + a + drift, q[1] + (y - q[1]) * (1 - gap) + a * .6
                s, t_ = u * co + v * si, -u * si + v * co           # in the ship's own frame
                d = math.hypot(s / hole[0], t_ / hole[1])
                if d < 1:                                            # pushed out to the edge of her hole
                    s, t_ = s / max(d, .05), t_ / max(d, .05)
                    u, v = s * co - t_ * si, s * si + t_ * co
                m.append((u, v))
            p.poly([(x + 1.6, y - 2.2) for x, y in m], c((.02, .14, .22), (.01, .05, .12)), .8)
            p.poly(m, c((.90 + .08 * e, .95 + .04 * e, .98), (.48 + .1 * e, .60 + .08 * e, .82)), edge=c((.55, .76, .86), (.26, .38, .60)), ew=1.0)
            for k in range(3):
                x, y = q[0] + 11 * math.cos(n * 2 + k * 2.1), q[1] + 9 * math.sin(n * 2 + k * 2.1)
                if math.hypot((x * co + y * si) / (hole[0] + 8), (-x * si + y * co) / (hole[1] + 8)) > 1:
                    p.line([(x - 5, y), (x + 2, y + 1.6), (x + 6, y + .6)], c((.68, .84, .92), (.36, .48, .70)), .8, .7)


def deck_plan(p, x, y, turn=0., s=1., kind='ship'):
    """The ship from above, the bow to the right."""
    with p.at(x, y, turn, s):
        q = [(-72, 0), (-70, 6), (-58, 10.6), (-30, 12.5), (10, 12.5), (40, 11.2), (58, 7.6), (68, 3.4), (74, 0)]
        out = E.smooth(q + [(a, -b) for a, b in q[::-1][1:]])
        p.poly(out, '#26282e', edge=E.INK, ew=.9)
        p.poly([(a * .965, b * .90) for a, b in out], '#a97a48')
        with p.clip([(a * .965, b * .90) for a, b in out]):
            for k in np.arange(-12, 13, 1.6):
                p.line([(-74, k), (76, k)], '#7d5630', .22)
        for x0, x1, h in ((-44, -25, 6.4), (-10, 1.5, 6.4)):
            p.box(x0, -h, x1, h, '#d9d2c2', edge=E.INK, ew=.5)
        p.disc(E.FUNNEL, 0, 3.1, '#3b3e46', edge=E.INK, ew=.5)
        p.disc(E.FUNNEL, 0, 1.9, '#0c0d10')
        for x0 in (-34, -4):
            for v in (-8.6, 8.6):
                p.poly(E.smooth([(x0 - 9, v), (x0 - 4, v + 2.3), (x0 + 4, v + 2.3), (x0 + 9, v), (x0 + 4, v - 2.3), (x0 - 4, v - 2.3), (x0 - 9, v)]), '#efe8d6', edge=E.INK, ew=.4)
        for (m, _) in E.MASTS:
            p.disc(m, 0, 1.3, '#a9733c', edge=E.INK, ew=.4)
        for k, half in ((44, 21), (44.8, 14)):
            p.line([(k - 2.5, -half), (k + 2.5, half)], E.INK, 1.5)
            p.line([(k - 2.5, -half), (k + 2.5, half)], '#cfc7b4', 1.0)
        for m, l in ((7, 30), (-47, 21)):
            p.line([(m, 0), (m - l, 1.5)], '#cfc7b4', 1.3)
        p.line([(68, 0), (98, 0)], '#a9733c', 1.4)


def drifting(f, speed, light='day', n=26, seed=2, y=0., size=6., x0=-400, x1=400, span_=520):
    """Loose blocks of ice that slide past the ship. speed in feet a second, to the left."""
    _, cold, tone = LIGHT[light]
    r = np.random.default_rng(seed).random((n, 5))
    with f.world() as p:
        for k, (a, b, c, e, g) in enumerate(r):
            x = f.cx - span_ / 2 + (a * span_ - f.t * speed * (.85 + .3 * b)) % span_
            if x0 < x < x1:
                s = size * (.5 + 1.0 * c)
                E.chunk(p, x, y - .25 * s + .5 * math.sin(f.t * 1.4 + k), s * 1.9, s * .72, 8 * math.sin(f.t * .9 + k), 300 + k, tone, cold)


def saw(p, x, y, s=1., t=0.):
    """A long ice saw."""
    with p.at(x, y + .8 * math.sin(t * 5), 0, s):
        p.poly([(-.28, 0), (.28, 0), (.16, -7.5), (-.10, -7.5)], '#b9c0c8', edge=E.INK, ew=.07)
        for k in range(12):
            p.poly([(.24, -.4 - k * .58), (.50, -.66 - k * .58), (.24, -.92 - k * .58)], '#b9c0c8', edge=E.INK, ew=.04)
        p.line([(-1.1, .3), (1.1, .3)], E.INK, .46)
        p.line([(-1.1, .3), (1.1, .3)], '#8b5a2e', .32)
        p.line([(0, 0), (0, .4)], '#8b5a2e', .3)


def pick(p, x, y, turn=0., s=1.):
    with p.at(x, y, turn, s):
        p.line([(0, 0), (0, 3.4)], E.INK, .30)
        p.line([(0, 0), (0, 3.4)], '#a9733c', .19)
        p.line([(-1.3, 3.0), (-.5, 3.45), (.5, 3.45), (1.3, 3.0)], E.INK, .36)
        p.line([(-1.3, 3.0), (-.5, 3.45), (.5, 3.45), (1.3, 3.0)], '#9aa2ad', .24)


def dogloo(p, x, y, s=1., t=0., tone=('#dcecf6', '#a9c6d8'), dog=0):
    """A kennel of ice blocks."""
    with p.at(x, y, 0, s):
        p.poly([(2.5 * math.cos(a), 2.75 * math.sin(a)) for a in np.linspace(0, math.pi, 20)], tone[0], edge=E.INK, ew=.14)
        for k in range(1, 4):
            h = 2.7 * math.sin(k * .36)
            w = 2.5 * math.cos(k * .36)
            p.line([(-w, h), (w, h)], tone[1], .09)
            for q in np.linspace(-w, w, 7 - k)[1:-1]:
                p.line([(q + .2 * (k % 2), h), (q * .93, h - .9)], tone[1], .08)
        p.poly([(.2 + 1.05 * math.cos(a), 1.55 * math.sin(a)) for a in np.linspace(0, math.pi, 14)], '#16202e', edge=E.INK, ew=.12)
        if dog:
            E.dog(p, 1.9, .02, .74, 1, t, ('#8c8378', '#c9bfae', '#5d524a')[dog % 3], sit=True)


def s_trap(f, i0):
    c, i, t = N, f.i, f.t
    if i in (c('trap1'), c('trap2')):
        u = f.t - f.q[i0][0]
        land = f.k(c('trap2'), -.1, 2.2)
        f.view(*f.track([(c('trap1'), (18, 16, 9.0)), (c('trap2'), (96, 22, 6.2))], 2.2), 590)
        outdoors(f, 'day')
        if land > 0:                                              # the ice cliffs of the coast
            x = mix(330, 205, land)
            with f.world() as p:
                q = [(x, -3), (x - 4, 26), (x + 14, 31), (x + 60, 30), (x + 130, 36), (x + 300, 42), (x + 300, -3)]
                p.poly(q, p.shade(0, 36, 0, 0, [(0, '#f6fbfe'), (.25, '#d2e6f1'), (1, '#8fbcd4')]), edge='#4d7f9b', ew=.5)
                for k in range(26):
                    p.line([(x - 3 + k * 9 + 2 * math.sin(k), 26 + .05 * k), (x - 1 + k * 9, 4 * (k % 3))], '#9cc4d9', .5, .8)
        f.puffs(E.FUNNEL, 27, 14, 34, 6, 7, '#4a4f58', .34, .2, drift=-70, seed=2)
        rock = .8 * math.sin(t * 1.1)
        E.place(f, 'skin', 0, .3 * math.sin(t * 1.7), rock)
        drifting(f, 11, n=34, size=7)
        for k in range(5):
            f.burst(70, 1, f.q[i0][0] + .2 + 1.3 * k, 22, 22, '#eefaff', .7, 1.1, seed=k)
        waves(f, .9)
        if i == c('trap1'):
            f.hud('IN THE ICE FOR', f'{1 + int(5 * cl(f.since(i, .3) / 2.6))} WEEKS' if f.since(i, .3) > .6 else '1 WEEK', 'JANUARY 1915')
        else:
            k = part(f, i, .45)
            f.arrow((92, 30), (196, 30), GOLD, 15, k)
            f.label('1 DAY TO GO', 142, 36, 120, GOLD, k)
            f.label('ANTARCTICA', 214, 38, 64, WHITE, f.k(i, .2, .4))
        return
    if i == c('trap3'):
        u = f.since(i)
        f.view(4, 18, 8.4, 590)
        f.shake(2.5)
        outdoors(f, 'storm')
        g = 26 * (1 - ss(u / 2.6))
        sheet(f, -420, -74 - g, 'storm', deep=7)
        sheet(f, 75 + g, 420, 'storm', deep=7, seed=4)
        E.place(f, 'skin', 0, .6 * math.sin(t * 2), 2.2 * math.sin(t * 1.5), tone=DIM['storm'])
        drifting(f, 30, 'storm', n=14, size=6, x0=-74 - g, x1=75 + g, span_=300)
        waves(f, 1.5, light='storm', x0=-74 - g, x1=75 + g)
        snowing(f, 420, .85, 62, .10, 1.2)
        k = f.k(i, .5, .3)
        f.arrow((-96 - g, 20), (-80 - g, 20), WHITE, 22, k)
        f.arrow((98 + g, 20), (82 + g, 20), WHITE, 22, k)
        big(f, 'trap3', 'PUSHED TOGETHER', WHITE, 140, delay=when(f, 'trap3', .5))
    elif i == c('trap4'):
        k = ss(f.since(i, .1) / 1.5)
        f.view(0, 0, mix(4.9, 5.6, ss(f.since(i) / 3)), 540)
        from_above(f, mix(.34, .015, k), 'night' if k < .5 else 'gray', turn=-16)
        with f.world() as p:
            deck_plan(p, -6, 0, -16, 1.)
        if k < .5:
            f.veil('#04081a', .42 * (1 - 2 * k))
        big(f, 'trap4', 'CLOSED', RED, 200, delay=when(f, 'trap4', .55), y=230)
    elif i == c('trap5'):
        u = f.since(i)
        f.view(0, 0, 1 + .012 * u, 540)
        f.sky([(-600, '#b9d6e4'), (600, '#e6f1f6')])
        brown, hi, lo = '#5a3018', '#7d4a28', '#371a0b'
        with f.world() as p:
            with p.at(0, -6, -5 + .6 * math.sin(t * .7)):
                p.box(-806, -256, 806, 256, '#1b0d06', .35, r=34)
                p.box(-790, -240, 790, 250, brown, edge=E.INK, ew=7, r=26)
                for a in range(6):
                    for b in range(3):
                        x0, y0 = -776 + a * 260, -226 + b * 157
                        p.box(x0, y0, x0 + 250, y0 + 148, hi, r=12)
                        p.box(x0 + 9, y0, x0 + 250, y0 + 139, lo, r=12)
                        p.box(x0 + 14, y0 + 12, x0 + 238, y0 + 134, brown, r=8)
                k = ss((u - .9) / .5)
                p.poly(E.smooth([(-190, 0), (-130, 66), (0, 92), (130, 52), (212, 0), (120, -58), (-10, -84), (-140, -60), (-190, 0)]), lo, k)
                for e in (1,):
                    p.poly(E.smooth([(-172, 4), (-118, 56), (0, 78), (118, 44), (196, 2), (110, -48), (-8, -70), (-126, -48), (-172, 4)]), '#c98a4c', k, edge=E.INK, ew=6)
                    for n in range(7):
                        v = -46 + n * 16
                        p.line([(-150 + 6 * n, v * .6), (0, v), (170 - 9 * n, v * .5)], '#9a5f2c', 4, k)
            if u > 2.2:
                a = ss((u - 2.2) / .4)
                with p.at(6, -4, -5):
                    deck_plan(p, 0, 0, 0, 2.1 * a)
        big(f, 'trap5', 'LIKE AN ALMOND', GOLD, 140, 'IN A CHOCOLATE BAR', delay=when(f, 'trap5', .45), y=180)
    elif i == c('trap6'):
        u = f.since(i)
        f.view(mix(92, 96, ss(u / 4)), 7, 24, 600)
        outdoors(f, 'gray')
        sheet(f, 40, 300, 'gray', deep=7, seed=4)
        E.place(f, 'skin', 0, 0, 0, tone=DIM['gray'])
        with f.world() as p:
            p.poly([(82.5, 2.4), (85.5, 2.4), (85.1, -2.2), (82.9, -2.2)], '#124a60')
            p.poly([(101, 2.4), (103.2, 2.4), (102.9, -1.4), (101.3, -1.4)], '#124a60')
            saw(p, 84, 5.4, 1., t)
            E.sailor(p, 81.4, 1.7, 5.9, 'wool', arm=(64 + 10 * math.sin(t * 5), 16), arm2=(58 + 10 * math.sin(t * 5), 16), lean=14)
            E.sailor(p, 86.8, 1.7, 5.9, 'smock', face=-1, arm=(64 + 10 * math.sin(t * 5), 16), arm2=(58 + 10 * math.sin(t * 5), 16), lean=14, skin=1, hair=1)
            for n, x in enumerate((94, 107, 116)):
                a = 60 + 70 * max(0, math.sin(t * 4 + n * 2))
                E.sailor(p, x, 1.7, 5.9, ('tan', 'green', 'boss')[n], arm=(a, 20), arm2=(a - 8, 24), lean=16 - a * .08, skin=n, hair=n)
                pick(p, x + 2.2 + 1.1 * math.cos(math.radians(a - 90)), 4.6 + .045 * (a - 60), -70 + (a - 60) * .9, .95)
                f.burst
        for n, x in enumerate((97.4, 110.4, 119.4)):
            for m in range(3):
                f.burst(x, 2, f.q[i][0] + .3 * n + m * 1.57, 12, 12, '#ffffff', .28, .8, seed=n * 7 + m)
        snowing(f, 80, .7, 5)
        f.hud('NON-STOP', f'{int(24 * cl(f.since(i, .2) / 2.6))} HOURS', 'FEBRUARY 1915')
    elif i == c('trap7'):
        f.view(150, -6, 3.1, 540)
        _, cold, tone = LIGHT['gray']
        f.sky([(-900, '#cfdee6'), (900, '#e6eef3')])
        k = part(f, i, .08, 1.0)
        with f.world() as p:
            for n, (a, b, e, g) in enumerate(R[:150]):
                x, y = -190 + 620 * a, -180 + 360 * b
                p.line([(x - 9, y), (x + 3, y + 3 * g), (x + 10, y + 1)], '#a9c2d0', 1.4, .8)
            p.poly([(360, -220), (372, -120), (352, -40), (368, 40), (350, 110), (366, 220), (900, 220), (900, -220)], '#1c6079', edge='#7fb0c4', ew=3)
            p.poly([(-90, -26), (60, -30), (84, -14), (86, 14), (60, 30), (-90, 26)], '#1c6079', edge='#7fb0c4', ew=2)
            p.box(80, -13, mix(80, 176, k), 13, '#1c6079')
            p.line([(80, 13), (mix(80, 176, k), 13)], '#7fb0c4', 2)
            p.line([(80, -13), (mix(80, 176, k), -13)], '#7fb0c4', 2)
            p.line([(184, 0), (350, 0)], RED, 3.4, part(f, i, .45), dash=[11, 8])
            deck_plan(p, 0, 0, 0, 1.)
        f.label('CUT', 128, 34, 84, GREEN, k)
        f.label('400 YARDS TO GO', 268, 26, 84, RED, part(f, i, .45))
        f.label('OPEN WATER', 405, 2, 64, WHITE, 1, dy=20)
        big(f, 'trap7', 'THEY STOP', RED, 160, delay=when(f, 'trap7', .78))
    elif i == c('trap8'):
        u = f.since(i)
        f.view(0, mix(14, -36, f.k(i, .1, 1.6)), mix(8.4, 5.0, f.k(i, .1, 1.6)), 540)
        outdoors(f, 'day')
        with f.world() as p:                                      # the sea floor slides by underneath
            d = 16 * u
            pts = [(x, -122 + 7 * math.sin((x + d) * .035) + 4 * math.sin((x + d) * .09 + 1)) for x in np.arange(-230, 231, 6)]
            p.poly([(-230, -240)] + pts + [(230, -240)], '#24333a', edge='#3f5660', ew=.6)
            for a, b, e, g in R[:50]:
                x = -230 + (a * 460 - d) % 460
                p.disc(x, -128 - 8 * b, .8 + 1.8 * g, '#3a4d56', squash=.6)
            for n in range(9):
                x = -210 + (n * 52 + d * 1.0) % 470
                y = -34 - 22 * (n % 3)
                p.line([(x, y), (x + 15, y + 2.5), (x + 30, y)], '#8fd6ea', .7, .55)
        sheet(f, -420, -62, 'day', deep=8)
        sheet(f, 70, 420, 'day', deep=8, seed=4)
        heap(f, -86, 1, 30, 8, 'day', 5, 5)
        heap(f, 96, 1, 30, 9, 'day', 8, 5)
        E.place(f, 'inside')
        k = part(f, i, .45, .3)
        for x in (-130, 120):
            f.arrow((x - 24, 24), (x + 30, 24), GOLD, 20, k)
        big(f, 'trap8', 'THE ICE IS MOVING', GOLD, 145, delay=when(f, 'trap8', .5))
    elif i == c('trap9'):
        k = part(f, i, .0, (f.q[i][1] - f.q[i][0]) * .85)
        q = E.polar(-43, -73)
        chart(f, q[0] + 2, q[1] + .6, mix(50, 46, f.k(i, 0, 4)))
        a = E.dotted(f, E.DRIFT, k, RED, 13)
        pin(f, 'beset', 'FROZEN IN', WHITE, 1, 60, dx=30, dy=20, align='l', pulse=False)
        with f.world() as p:
            deck_plan(p, *a, 118, .011)
        f.hud('DRIFTING', f'{int(573 * k)} MILES', 'JANUARY TO OCTOBER 1915')
    elif i == c('trap10'):
        u = f.since(i)
        d = ss(u / 1.5)
        f.view(8, 27, 7.6, 640)
        sky = [tuple(mix(a, b, d) for a, b in zip(DUSK[n], NIGHT[n])) if False else (DUSK[n][0], tuple(mix(a, b, d) for a, b in zip(hexa(DUSK[n][1]), hexa(NIGHT[n][1])))) for n in range(4)]
        f.sky(E.water(f, mix(.5, .86, d)) + sky, d)
        with f.world() as p:
            with p.clip([(-120, .5), (-30, .5), (-30, 40), (-120, 40)]):
                p.disc(-74, mix(5, -9, d), 6, '#ffd9a0')
            p.lamp(-74, mix(5, -9, d), 60, (1, .6, .35), .8 * (1 - d))
        E.plain(f, mix(.5, .86, d), .92)
        for n in range(3):                                        # southern lights
            aurora(f, n, d)
        E.floe(f, -420, -62, cold=mix(.5, .86, d), tone=.92, deep=8)
        E.floe(f, 70, 420, cold=mix(.5, .86, d), tone=.92, deep=8, seed=4)
        E.place(f, 'skin', tone=tuple(mix(a, b, d) for a, b in zip(DIM['dusk'], DIM['night'])))
        heap(f, -88, 1, 30, 9, 'night' if d > .5 else 'dusk', 5, 5)
        heap(f, 98, 1, 30, 10, 'night' if d > .5 else 'dusk', 8, 5)
        with f.world() as p:
            for x in (-42, -37, -32, -28, -7, -3):                # lit portholes
                p.lamp(x, 12.2, 5, (1, .78, .4), .7)
                p.disc(x, 12.2, .8, '#ffe2a6')
        f.bloom(.5, 165)
        f.hud('DAYS WITHOUT SUN', str(int(79 * eo(f.since(i, .6) / 2.4))), colour=SKY)
    elif i == c('trap11'):
        u = f.since(i)
        f.view(mix(30, 34, ss(u / 4)), 7.5, 23.5, 620)
        outdoors(f, 'dusk', stars=.7)
        sheet(f, -400, 400, 'dusk', deep=8)
        with f.world() as p:
            for n, x in enumerate((3, 10.5, 18)):
                dogloo(p, x, 1.6, 1.05, t, ('#c3cfe6', '#8795b8'), n + 1)
            bx = 46 + 13 * math.sin(u * 1.35)
            by = 2.3 + 5.5 * abs(math.sin(u * 2.7))
            for n, x in enumerate((33, 41, 52, 60, 67)):
                face = 1 if bx > x else -1
                near = abs(bx - x) < 6
                E.sailor(p, x + 1.5 * math.sin(t * 1.3 + n), 1.5, 5.9, ('wool', 'smock', 'green', 'boss', 'tan')[n], face=face, skin=n % 4, hair=n % 4, **({**E.stride(t, 1., 8, n), 'leg': (58, -14)} if near else E.stride(t, .9, 8, n)))
            p.disc(bx, by, .55, '#b06a35', edge=E.INK, ew=.10)
            p.line([(bx - .4, by + .1), (bx + .4, by - .1)], E.INK, .07)
            for x in (28.5, 72):
                for s in (0, 2.6):
                    p.line([(x + s, 1.4), (x + s, 7.6)], '#8b5a2e', .3)
                p.line([(x, 7.5), (x + 2.6, 7.5)], '#8b5a2e', .3)
            p.lamp(72, 9, 10, (1, .8, .45), .6)
        f.bloom(.45, 170)
        snowing(f, 60, .6, 3)
        f.label('ICE HOUSES FOR DOGS', 10.5, 7.0, 64, WHITE, part(f, i, .1))
        big(f, 'trap11', 'SOCCER ON THE SEA', GOLD, 130, delay=when(f, 'trap11', .62), y=190)
    elif i == c('trap12'):
        u = f.since(i)
        f.view(mix(10, 13, ss(u / 4)), 2.3, mix(50, 53, ss(u / 4)), 560)
        f.sky(E.water(f, .8) + NIGHT, 1)
        E.place(f, 'inside')
        with f.world() as p:
            for n, x in enumerate((2.0, 6.2, 15.6, 22.4)):
                E.sailor(p, x, -.15, 5.4, ('tan', 'green', 'boss', 'coat')[n], sit=True, leg=(82, -82), leg2=(74, -74), arm=((50 + 10 * math.sin(t * 3 + n)), 60), arm2=(26, 50), face=(1, 1, -1, -1)[n], nod=4 * math.sin(t * 2.4 + n), skin=n, hair=n)
            E.sailor(p, 10.9, -1, 5.7, 'wool', arm=(30 + 14 * math.sin(t * 9), 72), arm2=(-18, 128), nod=6 * math.sin(t * 2.4), hair=3)
            E.banjo(p, 11.6, 1.6, .78, -56)
            p.box(3, 1.5, 21, 1.85, '#b27f48', edge=E.INK, ew=.08)
            for k in (4.5, 8, 14, 17.4, 19.6):
                p.box(k, 1.85, k + .5, 2.5, '#dfe5ea', edge=E.INK, ew=.05)
            for k in range(3):
                v = (t * .5 + k / 3) % 1
                notes(p, 13.6 + 1.6 * math.sin(k * 2 + v * 4), 3.0 + 2.6 * v, .32, 1 - v)
            for k in (0, 12, 24):
                p.lamp(k, 5.5, 5, (1, .84, .5), .5 + .06 * math.sin(t * 13 + k))
        f.bloom(.5, 170)
        big(f, 'trap12', 'THE RITZ', GOLD, 170, delay=when(f, 'trap12', .7), y=190)
    else:
        u = f.since(i)
        f.view(mix(-6, 2, ss(u / 4)), mix(-4, -9, ss(u / 4)), mix(13.5, 11.5, ss(u / 4)), 540)
        f.shake(2.2 * max(0, math.sin(u * 2.2)) ** 4)
        outdoors(f, 'night')
        sheet(f, -420, -62, 'night', deep=10)
        sheet(f, 69, 420, 'night', deep=10, seed=4)
        heap(f, 4, -21.5 + 2.0 * ss(u / 3), 120, 11, 'night', 33, 8, 44)
        E.place(f, 'inside')
        with f.world() as p:
            for n, x in enumerate((-36, 4, 40)):
                for m in range(3):
                    v = (t * .7 + m / 3 + n * .2) % 1
                    q = [(x + 15 * v * math.sin(a), -12 + 15 * v * math.cos(a)) for a in np.linspace(-.8, .8, 12)]
                    p.line(q, RED, .5, (1 - v) * part(f, i, .5))
            for n, x in enumerate((5.5, 12, 19)):
                E.sailor(p, x, -1, 5.6, ('wool', 'tan', 'boss')[n], nod=-16, arm=(12, 20), skin=n, face=(1, -1, -1)[n])
        f.bloom(.45, 170)
        big(f, 'trap13', 'NOISES FROM BELOW', RED, 140, 'JULY 1915', delay=when(f, 'trap13', .5))


def hexa(c):
    return tuple(int(c[k:k + 2], 16) / 255 for k in (1, 3, 5))


def notes(p, x, y, s=.3, a=1.):
    """A music note."""
    p.disc(x, y, s * .62, '#fff2cc', a, squash=.8)
    p.line([(x + s * .5, y), (x + s * .5, y + s * 2.6), (x + s * 1.3, y + s * 2.0)], '#fff2cc', s * .26, a)


def aurora(f, n, a=1.):
    """A curtain of southern light."""
    if a <= 0:
        return
    with f.world() as p:
        for k in range(44):
            x = f.cx - 120 + k * 5.6
            y = 62 + 9 * n + 9 * math.sin(k * .16 + f.t * .35 + n * 2) + 4 * math.sin(k * .43 - f.t * .5)
            h = 20 + 8 * math.sin(k * .7 + n + f.t * .8)
            g = p.shade(0, y, 0, y + h, [(0, (.35, 1., .68), 0), (.18, (.35, 1., .68), .22 * a), (1, (.45, .55, 1.), 0)])
            p.box(x, y, x + 5.8, y + h, g)


# --- the weak spot ----------------------------------------------------------------------
def front(f, kind='full', x=0., y=0., turn=0., squeeze=0., tone=1., mast=True, **k):
    """The ship cut across, seen from the front, with a mast above."""
    with f.world() as p:
        with p.at(x, y, turn):
            if mast:
                for s in (-1, 1):
                    for b in (.0, 2.2):
                        p.line([(s * 11.6, 9 - b * .2), (s * (1.2 + b), 52)], '#2c2a2e', .14)
                p.line([(0, 6), (0, 62)], E.INK, 1.75)
                p.line([(0, 6), (0, 62)], '#a9733c', 1.35)
                p.line([(.35, 6), (.35, 62)], '#d89e5e', .28, .7)
                for h, w in ((30, 20), (44, 16)):
                    p.line([(-w, h), (w, h)], E.INK, 1.1)
                    p.line([(-w, h), (w, h)], '#8b5a2e', .75)
                    p.line([(-w * .9, h + .8), (w * .9, h + .8)], '#cfc7b4', 1.0)
            E.section(p, kind, squeeze, t=f.t, **k)


def jaws(f, w, light='day', deep=8., high=0., shove=0.):
    """Two floes that hold something between them. w is half the gap; high is how far the ice has piled up."""
    sheet(f, -420, -w, light, deep=deep, seed=2)
    sheet(f, w, 420, light, deep=deep, seed=4)
    if high > 0:
        heap(f, -w - high * .9 - 1, .6, high * 2.4, high, light, 15, 3.6)
        heap(f, w + high * .9 + 1, .6, high * 2.4, high, light, 18, 3.6)


def push(f, x0, x1, y, k=1., colour=RED, w=24, move=True):
    """A pair of arrows pressing from both sides."""
    d = .6 * math.sin(f.t * 6) if move else 0
    f.arrow((-x0 - d, y), (-x1 - d, y), colour, w, k)
    f.arrow((x0 + d, y), (x1 + d, y), colour, w, k)


def desk(f, tone='#5a3d26', lamp=True):
    """A table top from above. Pixels around the middle."""
    f.view(0, 0, 1, 540)
    f.sky([(-600, tint(tone, .7)), (600, tone)])
    with f.world() as p:
        for n in range(9):
            p.line([(-960, -500 + 126 * n), (960, -490 + 126 * n)], tint(tone, .55), 5, .7)
        for a, b, e, g in R[:40]:
            x, y = -960 + 1920 * a, -540 + 1080 * b
            p.line([(x, y), (x + 90 + 160 * e, y + 3)], tint(tone, .8), 2, .6)
        if lamp:
            p.lamp(-560, 460, 900, (1, .8, .46), .42)


def paper(p, x, y, w, h, turn=0., tone='#efe4c8', lines=0, seed=1, ink='#3a3226'):
    """A sheet of paper, with lines of handwriting nobody can read."""
    with p.at(x, y, turn):
        p.box(-w / 2 + 12, -h / 2 - 14, w / 2 + 12, h / 2 - 14, '#0b0704', .35)
        p.box(-w / 2, -h / 2, w / 2, h / 2, tone, edge='#8a7448', ew=3)
        r = np.random.default_rng(seed)
        for n in range(lines):
            yy = h / 2 - 54 - n * (h - 90) / max(1, lines)
            x0, end = -w / 2 + 44, w / 2 - 50 - 90 * r.random()
            while x0 < end:
                l = 24 + 60 * r.random()
                p.line([(x0 + q * l / 6, yy + 7 * math.sin(q * 2.2 + n + x0) * (.5 + r.random())) for q in range(7)], ink, 3.2, .85)
                x0 += l + 15


def s_weak(f, i0):
    c, i, t = N, f.i, f.t
    if i in (c('weak1'), c('weak2')):
        u = f.t - f.q[i0][0]
        hit = f.q[c('weak2')][0] + (.9 if i == c('weak2') else 0) if i == c('weak2') else f.q[i0][0] + 1.0
        v = f.t - hit
        if i == c('weak1'):
            f.view(70, 12, mix(11.5, 12.5, ss(u / 3)), 600)
        else:
            f.view(64, 3, 31, 560)
        outdoors(f, 'day')
        dx = mix(-16, 0, ss((v + 1.0) / 1.0)) if v < 0 else -2.2 * math.exp(-v * 2) * math.sin(v * 7)
        split = 5 * eo(v / 1.2) if v > 0 else 0
        f.shake(5 * math.exp(-v * 3) if v > 0 else 0)
        sheet(f, 71.5 + .6 * split, 96 + split, 'day', deep=6, seed=8)
        sheet(f, 96.5 + 2.2 * split, 420, 'day', deep=6, seed=4)
        E.place(f, 'skin' if i == c('weak1') else 'inside', dx, 0, 1.1 * math.exp(-max(0, v) * 1.5) * (v > 0))
        for n in range(3):
            f.burst(70 + 2 * n, 1.5, hit + .05 * n, 40, 30, ('#ffffff', '#cfeefc')[n % 2], .6, 1.5, seed=n)
        waves(f, .7, x1=62, front=.12)
        if i == c('weak1'):
            k = part(f, i, .72)
            for a, b in (((60, -1.5), (84, 20)), ((60, 20), (84, -1.5))):
                glow(f, a, b, RED, 15, k)
            big(f, 'weak1', 'NOT LIKE THIS', RED, 150, delay=when(f, 'weak1', .72))
        else:
            with f.world() as p:
                k = part(f, i, .45)
                with p.at(dx, 0):
                    p.poly([(56, -9), (69.6, 7), (73.4, 16), (66, 14), (63.5, 4), (59.5, -2), (53.5, -7)], GREEN, .30 * k, edge=GREEN, ew=.3 * k + .001)
            big(f, 'weak2', 'BUILT TO HIT', GREEN, 160, delay=when(f, 'weak2', .5))
        return
    if i == c('weak3'):
        u = f.since(i)
        k = part(f, i, .5, .7)
        f.view(0, 7.5, mix(21, 23, ss(u / 3)), 560)
        f.shake(3 * k)
        outdoors(f, 'gray')
        w = 12.5 - 2.4 * k
        front(f, 'full', squeeze=.72 * k)
        jaws(f, w, 'gray', high=5 * k + 1)
        push(f, 33, 19, 8, f.k(i, .1, .3))
        big(f, 'weak3', 'A SQUEEZE', RED, 170, delay=when(f, 'weak3', .5), y=200)
    elif i in (c('weak4'), c('weak5')):
        up = ss((f.since(c('weak5')) - .9) / 1.5)
        f.view(0, 4.4, 20.5, 560)
        outdoors(f, 'low')
        w = mix(19.5, 15.0, up)
        front(f, 'fram', y=8.6 * up, x=0)
        jaws(f, w, 'low', high=1 + 3 * up)
        f.bloom(.35, 190)
        if i == c('weak4'):
            k = part(f, i, .62, .6)
            with f.world() as p:
                half = E.shape('fram')
                pts = [(-x, y) for x, y in half[::-1]] + half[1:]
                n = max(2, int(len(pts) * k))
                p.line([(x * 1.03, y * 1.02 - .2) for x, y in pts[3:-3]][:n], GOLD, .5, k)
            f.label('ROUND', 30, -12.0, 92, GOLD, part(f, i, .72))
            f.arrow((25, -11.2), (15.2, -8.2), GOLD, 13, part(f, i, .72))
            big(f, 'weak4', 'FRAM', WHITE, 180, "NANSEN'S SHIP, 1893", delay=when(f, 'weak4', .30), y=180)
        else:
            push(f, 31, 21, 5.5, f.k(i, .1, .3))
            f.arrow((0, -13), (0, -5.2), GREEN, 26, part(f, i, .45))
            big(f, 'weak5', 'UP SHE GOES', GREEN, 150, delay=when(f, 'weak5', .55), y=180)
    elif i == c('weak6'):
        k = part(f, i, .55, .4)
        f.view(0, 2, 11.2, 540)
        f.sky([(-60, '#062234'), (60, '#0f4a63')])
        for a, b, e, g in R[:70]:
            f.s.dot(a * W, (b * H - t * 8) % H, 1.4 + 2 * g, (.7, .9, 1), .25)
        with f.world() as p:
            for y, name, l, w, tone in ((21, 'FRAM', 128, 36, '#7a5738'), (-15, 'ENDURANCE', 144, 25, '#8a4a32')):
                q = [(-l / 2, 0), (-l / 2 + 3, w * .30), (-l * .34, w * .47), (-l * .1, w / 2), (l * .18, w * .49), (l * .36, w * .36), (l * .46, w * .15), (l / 2, 0)]
                out = E.smooth(q + [(a, -b) for a, b in q[::-1][1:]])
                p.poly([(a, b + y) for a, b in out], tone, edge=E.INK, ew=.5)
                with p.clip([(a, b + y) for a, b in out]):
                    for n in np.linspace(-w / 2, w / 2, 13):
                        p.line([(a, y + n * math.cos(a / l * 2.7)) for a in np.linspace(-l / 2, l / 2, 24)], tint(tone, .68), .22)
                if name == 'ENDURANCE':
                    p.box(-l * .47, y - .9, l * .42, y + .9, '#4a2618', edge=E.INK, ew=.25)
                    if k > 0:
                        p.box(-l * .47, y - 1.3, mix(-l * .47, l * .42, k), y + 1.3, RED, .85, edge='#ffffff', ew=.18)
                else:
                    p.box(-l * .44, y - .28, l * .38, y + .28, tint(tone, .6))
        f.label('FRAM FROM BELOW', -60, 42, 62, WHITE, 1, 'l')
        f.label('ENDURANCE FROM BELOW', -60, -1.0, 62, GOLD, 1, 'l')
        f.label('KEEL', 62, -26.5, 110, RED, k, dy=10)
        f.arrow((50, -24), (40, -17), RED, 14, k)
    elif i == c('weak7'):
        u = f.since(i)
        f.view(0, 3.2, mix(25, 26.5, ss(u / 4)), 560)
        outdoors(f, 'gray')
        front(f, 'full', squeeze=.12 + .05 * math.sin(t * 6))
        jaws(f, 12.1, 'gray', high=3)
        k = part(f, i, .55)
        with f.world() as p:
            for y in (7.0, -1.4):
                for w, a in ((3.0, .16), (2.0, .25)):
                    p.line([(-10.5, y), (10.5, y)], GOLD, w, a * k * (.8 + .2 * math.sin(t * 8)), False)
                p.line([(-10.6, y), (10.6, y)], GOLD, 1.25, .9 * k, False)
        push(f, 29, 18, 7, f.k(i, .1, .3))
        big(f, 'weak7', 'BEAMS', GOLD, 180, delay=when(f, 'weak7', .6), y=190)
    elif i == c('weak8'):
        k = f.k(i, .0, 1.4)
        f.view(mix(0, -38, k), mix(14, 1.5, k), mix(9.5, 33, k), 560)
        outdoors(f, 'gray')
        sheet(f, -420, -62, 'gray', deep=8)
        sheet(f, 70, 420, 'gray', deep=8, seed=4)
        E.place(f, 'inside')
        a = part(f, i, .62)
        with f.world() as p:
            p.box(E.ENGINE[0] + .3, -8.3, E.ENGINE[1] - .3, 6.9, RED, .14 * a * (.8 + .2 * math.sin(t * 7)), edge=RED, ew=.35 * a + .001)
        f.bloom(.35, 185)
        big(f, 'weak8', 'THE ENGINE ROOM', RED, 145, delay=when(f, 'weak8', .62))
    elif i == c('weak9'):
        u = f.since(i)
        f.view(0, 2.4, mix(27, 29, ss(u / 3)), 560)
        outdoors(f, 'gray')
        front(f, 'engine', squeeze=.06)
        jaws(f, 12.3, 'gray', high=2)
        k = part(f, i, .6)
        with f.world() as p:
            for s in (-1, 1):
                p.line([(s * 11.0, 7), (s * 4.6, 7)], RED, 1.3, .85 * k, False)
                p.line([(s * 4.6, 5.9), (s * 4.6, 8.1)], '#ffffff', .30, k)
        f.label('CUT', -15.6, 10.4, 84, RED, k)
        f.label('CUT', 15.6, 10.4, 84, RED, k)
        big(f, 'weak9', 'BEAMS CUT SHORT', RED, 145, delay=when(f, 'weak9', .6), y=190)
    elif i == c('weak10'):                                       # the beams of the engine room from above
        u = f.since(i)
        f.view(0, 0, 27, 560)
        f.sky([(-30, '#10212c'), (30, '#1d3a4b')])
        with f.world() as p:
            p.box(-17, -12.4, 17, 12.4, '#3a281a', edge=E.INK, ew=.3)
            for y in (-12.4, 11):
                p.box(-19, y, 19, y + 1.4, '#8a5f34', edge=E.INK, ew=.2)
                p.line([(-19, y + .7), (19, y + .7)], '#4a2f1a', .12)
            for q, w in ((-5.2, 2.3), (-.4, 3.1), (4.9, 4.0)):    # the engine in the gap
                p.disc(q, 0, w * .62, '#7f9a80', edge=E.INK, ew=.16)
                p.disc(q, 0, w * .30, '#c9a24a', edge=E.INK, ew=.10)
            for n, x in enumerate((-14, -8.6, -3.2, 2.2, 7.6, 13)):
                k = cl((u - .06 * n) / .25)
                full = n == 5
                hot = part(f, i, .5) if full else 0
                tone = '#c98f4c' if not hot else tuple(mix(a, b, hot) for a, b in zip((.79, .56, .30), GOLD))
                if full:
                    p.box(x - .65, -11.2 * k, x + .65, 11.2 * k, tone, edge=E.INK, ew=.18)
                else:
                    for s in (-1, 1):
                        p.box(x - .65, s * 11.1, x + .65, s * mix(11.1, 4.6, k), '#8d6a44', edge=E.INK, ew=.18)
                        p.line([(x - .9, s * 4.6), (x + .9, s * 4.6)], RED, .32, k)
        f.label('ENGINE ROOM', -26.6, 1.2, 62, WHITE, 1)
        f.label('FROM ABOVE', -26.6, -1.4, 62, WHITE, 1)
        f.arrow((17.2, 4.5), (14.1, 2.2), GOLD, 13, part(f, i, .5))
        big(f, 'weak10', 'ONLY ONE', GOLD, 170, delay=when(f, 'weak10', .4), y=175)
    elif i == c('weak11'):
        u = f.since(i)
        desk(f, '#4a4e57')
        with f.world() as p:
            with p.at(-300, 30, 3):                               # the ship's plan
                p.box(-560 + 12, -300 - 14, 560 + 12, 300 - 14, '#05080c', .4)
                p.box(-560, -300, 560, 300, '#1f5d86', edge='#0f3550', ew=4)
                for x in range(-540, 541, 45):
                    p.line([(x, -296), (x, 296)], '#3d7ca6', 1.2, .7)
                for y in range(-270, 271, 45):
                    p.line([(-556, y), (556, y)], '#3d7ca6', 1.2, .7)
                out = [(x * 6.7, y * 6.7 - 30) for x, y in E.hull()]
                p.line(out + out[:1], '#eaf5ff', 4)
                inn = [(x * 6.7, y * 6.7 - 30) for x, y in E.inner()]
                p.line(inn + inn[:1], '#eaf5ff', 2)
                for x in (E.ENGINE[0], E.ENGINE[1], -9, 33):
                    p.line([(x * 6.7, -80), (x * 6.7, 8)], '#eaf5ff', 2.4)
                for x, h in E.MASTS:
                    p.line([(x * 6.7, 15), (x * 6.7, 40 + h * 2.4)], '#eaf5ff', 3)
                k = part(f, i, .55, .4)
                p.box(E.ENGINE[0] * 6.7, -84, E.ENGINE[1] * 6.7, 18, RED, .35 * k, edge=RED, ew=6 * k + .01)
            with p.at(560, -60, -7):                               # an old diary
                p.box(-250, -210, 250, 214, '#5a2f1c', edge=E.INK, ew=5, r=14)
            paper(p, 438, -46, 236, 392, -7, '#f0e6cc', 9, 3)
            paper(p, 676, -75, 236, 392, -7, '#eadfc2', 9, 5)
            with p.at(mix(900, 330, ss(u / 1.1)) + 22 * math.sin(t * 1.3), mix(-500, -150, ss(u / 1.1)), 0):     # a magnifying glass
                p.line([(64, -64), (190, -190)], E.INK, 42)
                p.line([(64, -64), (190, -190)], '#23272f', 30)
                p.disc(0, 0, 96, '#cfeaf7', .22, edge=E.INK, ew=22)
                p.disc(0, 0, 96, None, edge='#9aa4b2', ew=12)
        f.hud('THE STUDY', '2025', 'ENGINEER: JUKKA TUHKURI')
    elif i == c('weak12'):
        u = f.since(i)
        f.view(0, 5.2, 68 + u, 560)
        f.sky([(-20, '#1e140e'), (20, '#3d2a1b')])
        with f.world() as p:
            for x in np.arange(-15, 16, 1.5):
                p.line([(x, 0), (x, 16)], '#2a1b10', .07)
            p.box(-16, -5, 16, 0, '#2a1a0f', edge=E.INK, ew=.08)
            p.box(3.4, 5.4, 9.8, 10.2, '#8fb0c4', edge='#5b3c20', ew=.45)      # a picture of a ship in the ice
            p.poly([(3.6, 5.6), (9.6, 5.6), (9.6, 6.6), (3.6, 6.9)], '#eaf3f8')
            p.poly([(5.2, 6.6), (5.0, 7.2), (8.4, 7.2), (8.0, 6.6)], '#20242c')
            for x in (5.8, 6.7, 7.6):
                p.line([(x, 7.2), (x, 9.3)], '#20242c', .09)
            p.box(-6.2, 2.5, 3.0, 2.85, '#7a4e2a', edge=E.INK, ew=.08)
            for x in (-5.8, 2.6):
                p.line([(x, 0), (x, 2.5)], '#5b3c20', .3)
            p.lamp(-1.4, 5.2, 8, (1, .8, .46), .7)
            with p.at(-1.6, 2.85, 0, .046):                         # a model of the ship on the table
                p.poly(E.hull(), '#26282e', edge=E.INK, ew=2)
                p.c.translate(0, 0)
                for x, h in E.MASTS:
                    p.line([(x, 8), (x, h)], '#c98f52', 2.4)
                p.line([(66, 12), (98, 22)], '#c98f52', 2.4)
            E.sailor(p, -7.4, 0, 6.2, 'suit', arm=(46, 22), arm2=(30, 40), nod=12, beard=False, hat='none', hair=2)
            p.box(-.5, 4.9, .3, 5.0, '#1a1512')
        f.bloom(.5, 170)
        big(f, 'weak12', 'HE KNEW', RED, 200, delay=when(f, 'weak12', .68), y=230)
    elif i == c('weak13'):
        u = f.since(i)
        f.view(0, 4.6, 24, 560)
        f.sky([(-16, '#6d6150'), (-13.2, '#8a7c66'), (-13, '#c9d8df'), (6, '#a9c8d8'), (60, '#6f9fbd')])
        with f.world() as p:
            p.poly([(-50, -13), (-44, 1), (-36, -3), (-28, 3), (-18, -1), (-10, -13)], '#7d93a0', .8)        # a fjord behind the yard
            p.poly([(12, -13), (22, 4), (31, 0), (42, 6), (52, -13)], '#6c8493', .8)
            p.box(-60, -40, 60, -12.6, p.shade(0, -12, 0, -24, [(0, '#8a7c66'), (1, '#4d4436')]))
            for s in (-1, 1):
                for q in (17, 24):
                    p.line([(s * q, -12.6), (s * q, 15)], '#7a5a3a', .8)
                for h in (-4, 4, 11):
                    p.box(s * 15.5, h, s * 26, h + .6, '#a08057', edge=E.INK, ew=.10)
                p.poly([(s * 3, -12.6), (s * 9, -12.6), (s * 7.6, -9.4)], '#5b4630', edge=E.INK, ew=.12)
        front(f, 'full', mast=False)
        k = part(f, i, .52, .5)
        with f.world() as p:
            for s in (-1, 1):
                for a, b in (((s * .9, -7.4), (s * 9.8, -2.0)), ((s * .9, -.8), (s * 9.8, 6.0))):
                    q = (mix(a[0], b[0], k), mix(a[1], b[1], k))
                    if k > 0:
                        p.line([a, q], E.INK, 1.35)
                        p.line([a, q], GOLD, 1.0)
            for s, h in ((-1, 4.6), (1, -3.4), (1, 11.6), (-1, 11.6)):
                E.sailor(p, s * 18.4, h, 5.6, ('wool', 'tan', 'green', 'coat')[int(h) % 4], face=-s, hat='flat', arm=(64 + 26 * math.sin(t * 7 + h), 20), arm2=(20, 30), skin=int(h) % 3)
        f.hud('FOR ANOTHER SHIP', '1911', 'THE DEUTSCHLAND', a=f.k(i, .1, .3))
        big(f, 'weak13', 'ADD THESE BEAMS', GOLD, 140, delay=when(f, 'weak13', .58), y=180)
    elif i == c('weak14'):
        u = f.since(i)
        f.view(0, 7, 21, 560)
        f.shake(2)
        outdoors(f, 'night')
        aurora(f, 0, .6)
        front(f, 'full', squeeze=.05 + .04 * math.sin(t * 7), tone=1)
        with f.world() as p:
            for s in (-1, 1):
                for a, b in (((s * .9, -7.4), (s * 9.6, -2.0)), ((s * .9, -.8), (s * 9.6, 6.0))):
                    p.line([a, b], E.INK, 1.35)
                    p.line([a, b], GOLD, 1.0)
        jaws(f, 12.3, 'night', high=7)
        push(f, 33, 21, 12, f.k(i, .1, .3))
        f.bloom(.4, 180)
        f.hud('THE DEUTSCHLAND', 'STUCK', 'IN THE SAME SEA', WHITE)
        big(f, 'weak14', 'SURVIVED', GREEN, 180, delay=when(f, 'weak14', .66), y=200)
    elif i == c('weak15'):
        u = f.since(i)
        desk(f)
        with f.world() as p:
            paper(p, 30, -60, 1180, 800, -2.5 + .3 * math.sin(t * .6), '#efe4c8', 0)
            with p.at(30, -60, -2.5 + .3 * math.sin(t * .6)):
                for n in range(3):
                    q = -540
                    while q < 480 - 200 * (n == 2):
                        l = 40 + 70 * R[n * 20 + int(q) % 17][0]
                        p.line([(q + k * l / 6, 250 - n * 66 + 9 * math.sin(k * 2.1 + q)) for k in range(7)], '#4a3f30', 4, .55)
                        q += l + 20
            with p.at(mix(640, 560, ss(u / 1)), -250 + 10 * math.sin(t * 2), -36):
                p.box(-9, 0, 9, 330, '#20242c', edge=E.INK, ew=3)
                p.poly([(-9, 0), (9, 0), (0, -46)], '#c9a24a', edge=E.INK, ew=3)
        if not f.clean:
            k1, k2 = part(f, i, .35), part(f, i, .62)
            x = f.s
            x.text('"...I would exchange her', 560, 600, 88, (.16, .13, .10), k1, 'Fira Sans SemiBold', 'l', 0, False)
            x.text('for the old Nimrod', 560, 712, 88, (.62, .10, .08), k2, 'Fira Sans SemiBold', 'l', 0, False)
            x.text('any day now..."', 560, 824, 88, (.16, .13, .10), k2, 'Fira Sans SemiBold', 'l', 0, False)
    else:
        u = f.since(i)
        f.view(mix(-10, 40, ss(u / 5)), 24, mix(7.4, 5.2, ss(u / 4)), 620)
        outdoors(f, 'dusk')
        f.puffs(E.FUNNEL + 9 * u, 27, 14, 34, 6, 7, '#3a3444', .4, .2, drift=-70, seed=2)
        E.place(f, 'sail', 9 * u - 12, .4 * math.sin(t * 1.6), .7 * math.sin(t * 1.1), tone=(.50, .42, .52))
        drifting(f, 7, 'dusk', n=30, size=7)
        waves(f, .9, light='dusk')
        f.bloom(.4, 180)
        big(f, 'weak16', 'WHY?', WHITE, 220, delay=when(f, 'weak16', .5), y=260)


def glow(f, a, b, colour=RED, w=6, k=1.):
    """A bright line between two world points, drawn as far as k."""
    if k <= 0:
        return
    b = (mix(a[0], b[0], eo(k)), mix(a[1], b[1], eo(k)))
    with f.world() as p:
        p.line([a, b], '#05080e', (w + 8) / f.z, .7)
        p.line([a, b], colour, w / f.z)


# --- the end of the ship ------------------------------------------------------------------
def tent(p, x, y, s=1., tone='#cfc39f', lit=0.):
    """A pyramid-shaped tent with a round door."""
    with p.at(x, y, 0, s):
        p.poly([(-4.2, 0), (-.4, 7.0), (.4, 7.0), (4.2, 0)], tone, edge=E.INK, ew=.16)
        p.poly([(-4.2, 0), (-.4, 7.0), (-.1, 7.0), (-1.6, 0)], tint(tone, .78))
        p.line([(0, 7.0), (0, 7.9)], '#8b5a2e', .22)
        p.disc(.9, 1.7, 1.25, '#3a3226' if not lit else '#ffcf7a', edge=E.INK, ew=.10, squash=1.2)
        for k in (-5.6, 5.6):
            p.line([(0, 6.6), (k, 0)], '#3a352c', .07)
        if lit:
            p.lamp(0, 2.4, 7, (1, .76, .4), .5 * lit)


def sled(p, x, y, l=15., load=True):
    p.box(x, y + 1.0, x + l, y + 1.35, '#b98a54', edge=E.INK, ew=.08)
    p.line([(x - .4, y + .15), (x + l, y + .15), (x + l + 1.4, y + 1.2)], E.INK, .36)
    p.line([(x - .4, y + .15), (x + l, y + .15), (x + l + 1.4, y + 1.2)], '#8b5a2e', .24)
    for k in np.linspace(x + .5, x + l - .5, 5):
        p.line([(k, y + .2), (k, y + 1.1)], '#8b5a2e', .2)
    if load:
        for n, (a, w, h) in enumerate(((1, 3.4, 2.0), (4.8, 3, 1.5), (8.2, 4.2, 2.3))):
            E.crate(p, x + a, y + 1.35, w, h, n + 4)


def lantern(p, x, y, s=1., r=16, a=.8):
    p.box(x - .3 * s, y, x + .3 * s, y + .9 * s, '#ffd98a', edge=E.INK, ew=.08)
    p.box(x - .4 * s, y + .85 * s, x + .4 * s, y + 1.05 * s, '#3b3e46')
    p.lamp(x, y + .5 * s, r, (1, .74, .40), a)


def wreck(f, light='dusk', masts=True):
    """The broken ship lying in the ice, for the background."""
    E.place(f, 'skin', 0, 2, -13, tone=DIM[light])
    heap(f, 62, 0, 60, 18, light, 8, 7)
    heap(f, -58, 0, 46, 12, light, 5, 6)


def s_crush(f, i0):
    c, i, t = N, f.i, f.t
    if i == c('crush1'):
        u = f.since(i)
        k = ss(u / 4)
        f.view(4, 20, mix(8.2, 8.8, k), 590)
        f.shake(1.5 + 2.5 * max(0, math.sin(u * 2.4)) ** 3)
        outdoors(f, 'low')
        sheet(f, -420, -60 + 2 * k, 'low', deep=9)
        sheet(f, 71 - 2 * k, 420, 'low', deep=9, seed=4)
        E.place(f, 'inside', 0, 1.6 * k, -.8 * k)
        heap(f, -84 + 3 * k, 0, 44, 4 + 12 * k, 'low', 5, 6, 26)
        heap(f, 92 - 3 * k, 0, 46, 4 + 14 * k, 'low', 8, 6, 28)
        a = f.k(i, .6, .3)
        d = 1.6 * math.sin(t * 5)
        f.arrow((-98 - d, 30), (-72 - d, 30), RED, 26, a)
        f.arrow((110 + d, 30), (84 + d, 30), RED, 26, a)
        big(f, 'crush1', 'OCTOBER 1915', WHITE, 150, delay=.15)
    elif i == c('crush2'):
        u = f.since(i)
        k = ss((u - .8) / 1.9)
        f.view(0, 8, 19.5, 590)
        f.shake(3 + 2 * abs(math.sin(u * 5)))
        outdoors(f, 'dusk')
        front(f, 'engine', -2 * k, 2.4 * k, 30 * k, squeeze=.75 * k)
        jaws(f, 12.2 - 1.2 * k, 'dusk', high=2 + 6 * k)
        with f.world() as p:
            with p.at(-2 * k, 2.4 * k, 30 * k):
                crack(p, [(-10.4, 3), (-8.6, -.5), (-9.8, -4)], k, .9, 4)
                crack(p, [(10.2, 2), (8.8, -1.5), (9.6, -5)], k, .9, 6)
                splinters(p, -9, 5.8, int(9 * k), 1.6, 3)
                splinters(p, 9, 5.8, int(9 * k), 1.6, 5)
            q = [(0 + 27 * math.sin(math.radians(-a)), -2 + 27 * math.cos(math.radians(-a))) for a in np.linspace(0, 30 * k, 14)]
            p.line([(0, 18), (0, 30)], WHITE, .18, .8, dash=[.9, .7])
            p.line(q, GOLD, .45, k)
        f.bloom(.45, 170)
        f.hud('LEANING', f'{int(round(30 * k))} DEGREES', colour=RED)
    elif i == c('crush3'):
        u = f.since(i)
        k = ss((u - 1.0) / 1.2)
        f.view(-58, 1.0, 29, 560)
        f.shake(4 * max(0, 1 - abs(u - 1.5)))
        outdoors(f, 'dusk')
        lift = 2.4 * ss(u / 1.4)
        sheet(f, -420, -69, 'dusk', deep=11, top=2.6)
        heap(f, -48, -19 + lift, 44, 7, 'dusk', 21, 5.5, 20)
        E.place(f, 'torn', 0, lift, -2 * ss(u / 1.4))
        with f.world() as p:
            x, y = E.at(-64, 2, 0, lift, -2)
            with p.at(x - 5 * k, y - 9 * k * k, 24 * k):            # the rudder comes away
                p.poly([(-2.4, .4), (1.6, .4), (2.2, -12.8), (-2.8, -12.4)], '#5a3526', edge=E.INK, ew=.25)
                for h in (-10, -6, -2):
                    p.box(-2.5, h, 2.3, h + .5, '#777d88')
            splinters(p, x + 2, y - 1, int(14 * k), 2.6, 4)
            splinters(p, x + 2.5, y - 8, int(12 * k), 2.4, 9)
        f.burst(-64, -2, f.q[i][0] + 1.2, 60, 26, '#e9c38c', .5, 1.4, seed=3, up=False)
        f.burst(-64, 2, f.q[i][0] + 1.2, 40, 24, '#eaf7ff', .6, 1.2, seed=4)
        f.bloom(.4, 175)
        f.label('RUDDER', -73.6, 9.8, 92, RED, part(f, i, .62))
        f.arrow((-73.6, 9.2), (-70.4, -2.6 - 3 * k), RED, 15, part(f, i, .62))
    elif i == c('crush4'):
        u = f.since(i)
        k = ss((u - .5) / 1.6)
        f.view(-6, -3, 12.2, 540)
        f.shake(4 * max(0, 1 - abs(u - 1.0)))
        outdoors(f, 'dusk')
        sheet(f, -420, -62, 'dusk', deep=11)
        sheet(f, 70, 420, 'dusk', deep=11, seed=4)
        E.place(f, 'torn', 0, 3, -3)
        crushed(f, -3, 0, 3, .7)
        with f.world() as p:
            a = E.at(-59.5, -11.6, 0, 3, -3)
            with p.at(a[0], a[1] - 8.5 * k, -3 - 7 * k):             # a long piece of the keel
                p.poly([(0, 0), (64, 0), (66.5, -1.1), (63, -1.9), (65, -2.8), (0, -2.8)], '#6b4526', edge=E.INK, ew=.3)
                p.line([(0, -1.3), (64, -1.3)], '#3f2715', .18)
                for q in np.arange(3, 62, 6):
                    p.disc(q, -1.4, .3, '#9aa0aa')
                p.poly([(0, 0), (64, 0), (66.5, -1.1), (63, -1.9), (65, -2.8), (0, -2.8)], RED, .35 * k)
            for n in range(6):
                splinters(p, *E.at(-52 + 10 * n, -12.4, 0, 3, -3), int(7 * k), 2.2, 30 + n)
        for n in range(4):
            f.burst(-46 + 16 * n, -10, f.q[i][0] + .6 + .1 * n, 26, 22, '#e9c38c', .7, 1.4, seed=n, up=False)
        f.bloom(.4, 175)
        big(f, 'crush4', 'HER BACKBONE', RED, 150, delay=when(f, 'crush4', .62))
    elif i == c('crush5'):
        u = f.since(i)
        f.view(-36, -.4, 41, 560)
        f.shake(2.4)
        outdoors(f, 'dusk')
        E.place(f, 'inside')
        y = mix(-7.6, -3.4, ss(u / 3.6))
        with f.world() as p:
            p.box(-48.2, -8, -46.8, -3.4, '#5d636d', edge=E.INK, ew=.10)      # men at the pump
            a = 22 * math.sin(t * 6)
            with p.at(-47.5, -3.2, a):
                p.line([(-3.0, 0), (3.0, 0)], E.INK, .42)
                p.line([(-3.0, 0), (3.0, 0)], '#9aa4b2', .28)
            E.sailor(p, -50.4, -7.9, 5.8, 'grime', arm=(66 - a, 26), arm2=(56 - a, 30), lean=10, skin=1)
            E.sailor(p, -44.6, -7.9, 5.8, 'wool', face=-1, arm=(66 + a, 26), arm2=(56 + a, 30), lean=10, hair=1)
            E.sailor(p, -28.4, -7.9, 5.8, 'green', face=-1, arm=(70 + 20 * math.sin(t * 5), 20), arm2=(50, 30), skin=2)
            E.crate(p, -32.6, -5.0 - .0, 1.6, 1.7, 9)
            crack(p, [(-41.4, 6.4), (-40.2, 2), (-41.8, -3), (-40, -8)], 1, .8, 3)
            crack(p, [(-31, 6.2), (-32.4, 1), (-30.4, -3), (-31.6, -8)], 1, .7, 5)
            q = [(x, y + .22 * math.sin(x * 1.1 + t * 4) + .1 * math.sin(x * 2.9 - t * 6)) for x in np.linspace(E.ENGINE[0] + .35, E.ENGINE[1] - .35, 50)]
            p.poly(q + [(E.ENGINE[1] - .35, -8), (E.ENGINE[0] + .35, -8)], '#1f6f8c', .62)
            p.line(q, '#dff4ff', .16, .95)
        jets(f, [(-40.8, 0, 1), (-41.4, -4, -1), (-31.4, 1.5, -1), (-30.6, -3.5, 1)], 26, 6, colour='#dff4ff')
        f.bloom(.4, 180)
        big(f, 'crush5', 'THE PUMPS LOSE', RED, 150, delay=when(f, 'crush5', .5))
    elif i == c('crush6'):
        u = f.since(i)
        f.view(mix(78, 84, ss(u / 5)), 12, 14.5, 620)
        f.shake(1.2)
        outdoors(f, 'dusk')
        sheet(f, 52, 420, 'dusk', deep=9, seed=4)
        E.place(f, 'torn', 0, 6, -10)
        crushed(f, -10, 0, 6, .8)
        heap(f, 62, 0, 22, 8, 'dusk', 8, 5)
        ax, ay = E.at(60, 15.5, 0, 6, -10)
        with f.world() as p:
            p.line([(ax, ay), (96, 1.9)], E.INK, 1.1)                   # a plank down to the ice
            p.line([(ax, ay), (96, 1.9)], '#b98a54', .8)
            for n in range(9):
                v = (u * .34 - n * .17)
                if v < 0:
                    continue
                if v < 1:
                    x, y = mix(ax, 96, v), mix(ay, 1.9, v) + .5
                else:
                    x, y = 96 + 30 * (v - 1), 1.7
                E.sailor(p, x, y, 5.9, ('wool', 'tan', 'smock', 'green', 'boss', 'coat', 'grime', 'grime2', 'wool')[n], lean=8, skin=n % 4, hair=n % 4, **E.stride(t, 1., 8, n))
            E.sailor(p, 103, 1.7, 6.1, 'boss', face=-1, arm=(96, 8), arm2=(10, 20), skin=0, hair=0)
            sled(p, 112, 1.6)
            for n, x in enumerate((109, 131, 134)):
                E.dog(p, x, 1.6, 1., 1 if n else -1, t + n, ('#8c8378', '#4c443e', '#c9bfae')[n])
        f.bloom(.45, 170)
        snowing(f, 110, .7, 8)
        f.hud('OCTOBER 27', '5:00 PM', '1915', RED)
        big(f, 'crush6', 'EVERYBODY OUT', WHITE, 140, delay=when(f, 'crush6', .62))
    elif i == c('crush7'):
        u = f.since(i)
        f.view(mix(118, 122, ss(u / 3)), 8, 17, 620)
        outdoors(f, 'night')
        sheet(f, 30, 420, 'night', deep=8, seed=4)
        wreck(f, 'night')
        with f.world() as p:
            tent(p, 118, 1.5, 1.15, '#a9a58f', 1)
            tent(p, 131, 1.4, 1.05, '#9c9a88', .8)
            for n, x in enumerate((104, 109.5)):
                E.sailor(p, x + .1 * math.sin(t * 22 + n), 1.5, 5.8, ('wool', 'smock')[n], arm=(40, 95), arm2=(44, 90), lean=8, nod=10, face=1 if n == 0 else -1, skin=n)
            lantern(p, 107, 1.6)
        x, y = 1620, 330
        k = eo(f.since(i, .1) / 1.1)                                     # a thermometer
        f.s.pill(x - 62, y - 90, 124, 590, (.03, .05, .09), .8, 62)
        f.s.pill(x - 22, y - 58, 44, 450, (.86, .92, .96), 1, 22)
        f.s.dot(x, y + 420, 46, (.95, .30, .24))
        top = mix(y + 60, y + 275, k)
        f.s.pill(x - 12, top, 24, y + 420 - top, (.95, .30, .24), 1, 12)
        for n in range(9):
            f.s.c.set_source_rgba(1, 1, 1, .9)
            f.s.c.rectangle(x + 26, y - 30 + n * 50, 20 if n % 2 else 30, 5)
            f.s.c.fill()
        f.s.text('0', x + 92, y + 190, 54, WHITE, 1)
        f.bloom(.5, 170)
        snowing(f, 120, .7, 10)
        big(f, 'crush7', '8 BELOW ZERO', SKY, 170, delay=when(f, 'crush7', .5))
    elif i == c('crush8'):
        u = f.since(i)
        f.view(0, 0, 1, 540)
        f.sky([(-600, '#6f87a8'), (-120, '#a9bcd6'), (-110, '#8b7f9c'), (600, '#3c3a62')])
        k = ss(u / .9)
        b = 3.2 * math.sin(u * 3.4) * math.exp(-u * .9)
        with f.world() as p:
            p.box(-960, -560, 960, -250, p.shade(0, -250, 0, -540, [(0, '#dfe9f4'), (1, '#93a9c8')]))
            p.box(-26, -270, 26, 250, '#8b5a2e', edge=E.INK, ew=6)
            p.poly([(-170, -270), (170, -270), (110, -226), (-110, -226)], '#6d4526', edge=E.INK, ew=6)
            with p.at(0, 236, b):
                p.box(-430, -12, 430, 12, '#a9733c', edge=E.INK, ew=6)
                for s in (-1, 1):
                    for q in (-120, 120):
                        p.line([(s * 410, 0), (s * 410 + q, -250)], '#2a2622', 5)
                    p.poly([(s * 410 - 150, -250), (s * 410 + 150, -250), (s * 410 + 96, -300), (s * 410 - 96, -300)], '#c9a24a', edge=E.INK, ew=6)
                for q in (-60, 62):                                       # two one-pound weights
                    p.poly([(410 + q - 50, -250), (410 + q + 50, -250), (410 + q + 38, -150), (410 + q - 38, -150)], '#4c5059', edge=E.INK, ew=5)
                    p.disc(410 + q, -140, 15, '#4c5059', edge=E.INK, ew=5)
                x = -410                                                  # a pipe, a spoon, a photograph, a diary, tobacco
                p.box(x - 128, -250, x - 32, -214, '#7a3a2a', edge=E.INK, ew=4)
                p.box(x - 122, -214, x - 26, -182, '#3c5272', edge=E.INK, ew=4)
                with p.at(x + 30, -248, 8):
                    p.box(-44, 0, 44, 116, '#efe4c8', edge=E.INK, ew=4)
                    p.box(-34, 22, 34, 106, '#8a7a62')
                    p.disc(0, 70, 17, '#e6c6a2')
                    p.poly([(-28, 24), (28, 24), (18, 54), (-18, 54)], '#5a4a3c')
                p.line([(x + 84, -240), (x + 124, -240), (x + 136, -196)], E.INK, 22)
                p.line([(x + 84, -240), (x + 124, -240), (x + 136, -196)], '#7a4a2a', 13)
        for n, q in enumerate((-60, 62)):
            f.label('1 LB', 410 + q, 30, 40, WHITE, 1, dy=6)
        snowing(f, 70, .6, 4)
        big(f, 'crush8', '2 POUNDS EACH', GOLD, 160, delay=when(f, 'crush8', .42))
        del k
    elif i == c('crush9'):
        u = f.since(i)
        f.view(0, 3.0, 84, 600)
        f.sky([(-4, '#8b7f9c'), (1, '#b58a94'), (12, '#4a4472')])
        with f.world() as p:
            p.poly([(-14, -6), (-14, 1.2)] + [(x, .7 + .18 * math.sin(x * 1.3)) for x in np.linspace(-14, 14, 60)] + [(14, -6)], p.shade(0, 1, 0, -3, [(0, '#eef4fb'), (1, '#9db2d2')]))
            E.sailor(p, -5.0, .5, 6.6, 'boss', arm=(72, 4), arm2=(-6, 12), nod=8)
            for n in range(26):                                          # gold coins
                v = (u - .07 * n - .15) / .62
                x = -2.9 + .16 * (n % 5) + .30 * min(1, max(0, v)) * (1 + 1.3 * ((n * 7) % 5 - 1.6))
                if v > 0:
                    y = max(.95 + .13 * ((n * 3) % 4), 4.0 - 3.0 * v * v)
                    sq = abs(math.cos(t * 11 + n)) if v < 1 else .5
                    p.disc(x, y, .25, '#ffd24a', edge='#8a5a10', ew=.05, squash=max(.3, sq))
            k = part(f, i, .60, .3)
            with p.at(4.2, 3.4 + .1 * math.sin(t * 1.5), -7, .55 + .45 * k):
                if k > 0:
                    p.box(-1.9, -1.9, 1.9, 2.1, '#f3ead4', k, edge=E.INK, ew=.08)
                    p.box(-1.55, -1.2, 1.55, 1.8, '#b7a27c', k)
                    for x, h, w in ((-.65, .9, '#4a4038'), (.55, .75, '#6b5040'), (-.05, .35, '#55483c')):
                        p.poly([(x - .42, -1.2), (x + .42, -1.2), (x + .30, h - .25), (x - .30, h - .25)], w, k)
                        p.disc(x, h, .27, '#e6c6a2', k)
        f.label('GONE', -1.9, .2, 84, RED, part(f, i, .3), dy=44)
        f.label('KEPT', 4.2, .2, 84, GREEN, part(f, i, .72), dy=44)
        snowing(f, 60, .6, 4)
    elif i == c('crush10'):
        u = f.since(i)
        f.view(mix(0, 1.0, ss(u / 4)), 5.2, 46, 620)
        outdoors(f, 'night')
        aurora(f, 1, .8)
        sheet(f, -400, 400, 'night', top=.6, deep=8)
        with f.world() as p:
            p.lamp(0, 2, 17, (1, .68, .32), .42)
            for n, x in enumerate((-13.5, -9.6, -5.6, 6.8, 10.6, 14.6)):
                a = 8 * math.sin(t * 2.4 + n)
                E.crate(p, x - 1.2, .5, 2.4, 1.3, n + 2)
                E.sailor(p, x, 1.8, 5.8, ('wool', 'smock', 'grime', 'green', 'coat', 'tan')[n], sit=True, leg=(74, -70), leg2=(64, -60), arm=(40 + a, 70), arm2=(30 - a, 70), face=1 if x < 0 else -1, nod=a * .7, skin=n % 4, hair=n % 4)
            E.sailor(p, .2, .5, 6.1, 'wool', arm=(30 + 15 * math.sin(t * 9), 72), arm2=(-18, 128), nod=7 * math.sin(t * 2.4), hair=3, hat='knit3')
            E.banjo(p, .95, 3.3, .84, -56)
            lantern(p, -2.9, .6, 1.1, 6, .45)
            lantern(p, 3.9, .6, 1.1, 6, .45)
            for k in range(5):
                v = (t * .4 + k / 5) % 1
                notes(p, 2.4 + 2.6 * math.sin(k * 2.2 + v * 3), 6.0 + 4.0 * v, .40, 1 - v)
        f.bloom(.5, 165)
        big(f, 'crush10', '"A MENTAL TONIC"', GOLD, 140, delay=when(f, 'crush10', .68), y=190)
    elif i == c('crush11'):
        u = f.since(i)
        f.view(mix(8, 12, ss(u / 4)), -3.6, 44, 560)
        f.sky(E.water(f, .8) + DUSK)
        E.place(f, 'empty', 0, 0, 0)
        y = 3.0
        with f.world() as p:
            p.box(-9 + .35, -8, 33 - .35, 6, '#0c4a66', .46)
            q = [(x, y + .14 * math.sin(x * 1.3 + t * 2.6)) for x in np.linspace(-8.6, 32.6, 60)]
            p.poly(q + [(32.6, -8), (-8.6, -8)], '#0f5f80', .50)
            p.line(q, '#dff4ff', .14, .95)
            x, b = mix(3.5, 13.2, ss(u / 2.6)), mix(1.5, -4.4, ss(u / 2.0))
            tilt = mix(-60, -104, ss(u / 1.8))
            E.sailor(p, x, b, 5.9, 'wool', turn=tilt, arm=(166, 6), arm2=(160, 8), leg=(10 + 16 * math.sin(t * 7), -16), leg2=(-10 - 16 * math.sin(t * 7), -16), hat='none', nod=-24)
            for n, (cx, cy) in enumerate(((20.4, -6.3), (22.6, -6.3), (21.5, -5.0))):     # tins with the pictures
                p.box(cx - 1, cy - .6, cx + 1, cy + .6, '#c9ced6', edge=E.INK, ew=.08, r=.1)
                p.box(cx - .7, cy - .3, cx + .7, cy + .25, '#f3ead4', edge=E.INK, ew=.04)
            p.lamp(21.5, -5.6, 5.5, (1, .9, .6), .55)
            for a, b_, e, g in R[:30]:
                v = (a + t * .5) % 1
                p.disc(x + 2.0 + 1.2 * (b_ - .5), b + .4 + (y - b) * v, .05 + .10 * e, '#dff4ff', .8 * (1 - v))
        f.bloom(.35, 185)
        f.label('PICTURES', 21.5, -3.1, 74, GOLD, part(f, i, .45))
    elif i == c('crush12'):
        u = f.since(i)
        f.view(0, 0, 1, 540)
        f.sky([(-600, '#a9bcd6'), (600, '#dfe9f4')])
        for a, b, e, g in R[:70]:
            f.s.dot(a * W, b * H, 3 + 8 * g, (.80, .87, .94), .5)
        cut_ = part(f, i, .50, .1)
        t0 = when(f, 'crush12', .52)
        with f.world() as p:
            n = 0
            for r in range(13):                                          # 520 plates, each small square is one
                for q in range(40):
                    x, y = -858 + q * 44, 214 - r * 41
                    keep = n < 120
                    d = max(0, (f.since(i) - t0 - .0016 * (n - 120))) if not keep else 0
                    if d <= 0:
                        p.box(x - 17, y - 17, x + 17, y + 17, '#2b3038' if not keep else '#4a3a1c', edge='#9fb4c8' if not keep else GOLD, ew=3)
                        p.poly([(x - 12, y - 13), (x + 12, y - 13), (x + 12, y - 2), (x - 2, y + 4), (x - 12, y - 4)], '#7f93a8' if not keep else '#ffd98a', .9)
                    else:
                        for m in range(3):
                            a = R[(n * 3 + m) % 500]
                            xx = x + (a[0] - .5) * 130 * min(d, 1.2)
                            yy = max(-345 + 150 * a[1] * a[3] + 40 * math.sin(xx * .006), y - 700 * d * d * (.5 + a[1]) + 60 * d)
                            s_ = 9 + 11 * a[2]
                            p.poly([(xx - s_, yy), (xx + s_ * .6, yy + s_), (xx + s_, yy - s_ * .8)], ('#8fb0c6', '#dff0fa', '#5f7f98')[(n + m) % 3], .95, edge='#33506a', ew=1.5)
                    n += 1
        f.hud('GLASS PLATES', '120 KEPT' if cut_ > .5 else '520', '' if cut_ <= .5 else '400 SMASHED', GREEN if cut_ > .5 else GOLD)
    else:
        u = f.since(i)
        k = ss((u - .9) / 3.0)
        f.view(-20, mix(16, 10, k), 11, 620)
        outdoors(f, 'gray')
        turn, x, y = mix(-30, -62, k), mix(0, 8, k), mix(10, -62, k ** 1.6)
        f._bake()
        E.place(f, 'hulk', x, y, turn, tone=DIM['gray'])
        g = mix(34, 1.5, ss((u - 2.8) / 1.6))                              # the hole closes
        sheet(f, -420, -24 - g, 'gray', deep=9)
        sheet(f, -24 + g, 420, 'gray', deep=9, seed=4)
        heap(f, -28 - g, 0, 26, 9, 'gray', 5, 5)
        heap(f, -20 + g, 0, 26, 8, 'gray', 8, 5)
        with f.world() as p:
            for n, q in enumerate((38, 43, 48.5, 54)):
                E.sailor(p, q, 1.7, 5.9, ('boss', 'wool', 'coat', 'smock')[n], face=-1, skin=n, hair=n, nod=6)
        for n in range(3):
            f.burst(-24, 1, f.q[i][0] + 2.2 + .5 * n, 40, 26, '#eaf7ff', .8, 1.6, seed=n)
        snowing(f, 120, .7, 7)
        f.hud('NOVEMBER 21', '1915', 'ENDURANCE SINKS', WHITE)


SHOTS = [('open1', s_open), ('plan1', s_plan), ('trap1', s_trap), ('weak1', s_weak), ('crush1', s_crush)]


def draw(f):
    shot, first = shot_of(N, SHOTS, f.i)
    shot(f, first)
    u = f.since(first, -.04)
    if first and u < .3:                                        # a short breath between chapters
        f.veil('#04080e', 1 - u / .3)
