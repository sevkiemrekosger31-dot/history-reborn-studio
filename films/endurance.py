"""Shackleton's Endurance. A long film: a ship that ice could squeeze, and how everybody who sailed in her got home. Units are feet, y = 0 is the sea; maps use their own units."""
import functools
import math

import numpy as np

from films import endurance_ship as E
from studio.cut import GOLD, GREEN, H, RED, SKY, W, WHITE, Art, Script, cl, eo, mix, shot_of, ss, tint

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
    f.art(island_map(), *E.polar(-36.9, -54.42), turn=-5.2, scale=1 / E.MILES)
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
        f.view(mix(6, 2, ss(u / 4)), mix(18, 15, ss(u / 4)), mix(10.6, 12.0, ss(u / 4.5)), 600)
        f.shake(2.6 + 2.2 * abs(math.sin(t * 1.7)))
        outdoors(f, 'dusk')
        heap(f, -36, -14.5, 60, 17, 'dusk', 21, 6.5, 32)         # ice underneath lifts the stern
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
        f.hud('STILL WAITING', months[int(10 * cl(f.since(i, .1) / 1.5))].split()[0], months[int(10 * cl(f.since(i, .1) / 1.5))].split()[1])
        big(f, 'open4', '10 MONTHS', GOLD, 170, delay=when(f, 'open4', .55))
    else:
        f.sky([(-600, '#071624'), (600, '#12324a')])
        for a, b, e, g in R[:60]:
            f.s.dot(a * W, b * H, 2 + 2 * g, (.7, .9, 1), .25)
        k = lambda n: cl((f.since(i, -.25) - .008 * n) / .2)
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
        with f.world() as p:                                       # the ship's rail on the left, the ice on the right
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
    """Draw the floes with a share `gap` of open water between them, and leave room for the ship. light: a name, or (how blue, how bright)."""
    cold, tone = LIGHT[light][1:] if isinstance(light, str) else light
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
        from_above(f, mix(.34, .015, k), (mix(.86, .16, k), mix(.72, .94, k)), turn=-16)
        with f.world() as p:
            deck_plan(p, -6, 0, -16, 1.)
        f.veil('#04081a', .30 * (1 - k))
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
        sky = [(DUSK[n][0], tuple(mix(a, b, d) for a, b in zip(hexa(DUSK[n][1]), hexa(NIGHT[n][1])))) for n in range(4)]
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
            f.burst(70 + 2 * n, 1.5, hit + .05 * n, 40, 30, ('#ffffff', '#cfeefc')[n % 2], .32, 1.5, seed=n)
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
                for x, h in E.MASTS:
                    p.line([(x, 8), (x, h)], '#c98f52', 2.4)
                p.line([(66, 12), (98, 22)], '#c98f52', 2.4)
            E.sailor(p, -7.4, 0, 6.2, 'suit', arm=(46, 22), arm2=(30, 40), nod=12, beard=False, hat='none', hair=2)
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
        f.burst(-64, -2, f.q[i][0] + 1.2, 44, 26, '#e9c38c', .24, 1.4, seed=3, up=False)
        f.burst(-64, 2, f.q[i][0] + 1.2, 30, 24, '#eaf7ff', .28, 1.2, seed=4)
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


# --- on the floe, and the first rock ---------------------------------------------------------
def haulers(p, xs, y, t, x1, y1):
    """Men in harness, and the ropes that run back to the load at (x1, y1)."""
    for n, x in enumerate(xs):
        p.line([(x - .2, y + 3.4), (x1, y1)], '#c9b88a', .13)
    for n, x in enumerate(xs):
        E.sailor(p, x, y, 5.9, ('wool', 'smock', 'green', 'tan', 'grime2', 'coat', 'boss')[n % 7], lean=24, skin=n % 4, hair=(n * 3) % 4, **E.stride(t, .9, 5.5, n * 1.3))


def boat_on_sled(p, x, y, turn=0.):
    with p.at(x, y, turn):
        sled(p, -9.5, 0, 19, load=False)
        E.lifeboat(p, 0, 1.5)
        E.crate(p, -4, 3.9, 3, 1.5, 3)
        E.crate(p, .2, 3.9, 3.8, 1.3, 5)


def s_floe(f, i0):
    c, i, t = N, f.i, f.t
    if i == c('floe1'):
        k = f.k(i, .7, 2.2)
        f.view(0, mix(6, -58, k), mix(17, 6.2, k), 540)
        outdoors(f, 'gray')
        f.sky([(-900, '#010407'), (-130, '#020a12'), (-60, '#05202e'), (-12, '#0b4358'), (-.01, '#16697f')] + GRAY)
        E.plain(f, .16, .94)
        with f.world() as p:
            pts = [(x, -128 + 5 * math.sin(x * .05) + 3 * math.sin(x * .13)) for x in np.arange(-170, 171, 5)]
            p.poly([(-170, -260)] + pts + [(170, -260)], '#1c2528', edge='#3a4a50', ew=.6)
        E.place(f, 'hulk', 52, -116, 5, scale=.42, tone=(.34, .46, .52))
        sheet(f, -420, 420, 'gray', deep=7)
        with f.world() as p:
            for n, x in enumerate((-25, -14, 15, 26)):
                tent(p, x, 1.5, 1.1, ('#cfc39f', '#b9b08c')[n % 2])
            crew(p, (-5, 0, 5.5, 33), 1.5, t)
        for a, b, e, g in R[:60]:
            x, y = a * W, (b * H + t * 9) % H
            if y > f.px(0, -9)[1]:
                f.s.dot(x, y, 1.2 + 2 * g, (.7, .9, 1), .25)
        a = part(f, i, .55, .4)
        span(f, (-52, -8), (-52, -122), '', GOLD, a, w=12)
        f.label('ALMOST', -46, -43, 76, WHITE, a, 'l')
        f.label('2 MILES', -46, -66, 130, GOLD, a, 'l')
    elif i == c('floe2'):
        u = f.since(i)
        f.view(mix(2, 8, ss(u / 5)), 6.4, 19.5, 620)
        outdoors(f, 'gray')
        sheet(f, -400, 400, 'gray', deep=8)
        with f.world() as p:
            p.poly([(-60, .2)] + [(x, 2.0 + .35 * math.sin(x * .5)) for x in np.arange(-60, 70, 2)] + [(70, .2)], '#f4f9fd')
            x = -22 + 1.5 * u
            boat_on_sled(p, x, 1.6, 1.2 * math.sin(t * 2))
            haulers(p, [x + 17 + 5.0 * n for n in range(7)], 1.5, t, x + 10.5, 2.8)
            E.sailor(p, x - 15, 1.5, 5.9, 'coat', arm=(70, 10), arm2=(64, 14), lean=18, **{k: v for k, v in E.stride(t, .8, 5.5).items() if k.startswith('leg')})
        snowing(f, 120, .7, 9)
        big(f, 'floe2', 'MORE THAN A TON', GOLD, 150, delay=when(f, 'floe2', .68))
    elif i == c('floe3'):
        u = f.since(i)
        f.view(0, 8, 9.6, 600)
        outdoors(f, 'low')
        sheet(f, -400, 400, 'low', deep=8)
        k = part(f, i, .0, (f.q[i][1] - f.q[i][0]) * .7)
        x = mix(-62, 44, k)
        with f.world() as p:
            tent(p, -74, 1.5, 1.1)
            E.crate(p, -66, 1.5, 4, 3, 2)
            E.crate(p, -63, 4.5, 3, 2.4, 4)
            for q in np.arange(-60, x - 12, 2.4):                       # the track they leave
                p.line([(q, 1.75), (q + 1.2, 1.75)], '#7f93b4', .5)
            boat_on_sled(p, x, 1.4)
            haulers(p, [x + 17 + 4.6 * n for n in range(5)], 1.4, t, x + 10.5, 2.7)
        a = part(f, i, .5, .4)
        span(f, (-74, 17), (44, 17), '', GOLD, a, w=12)
        f.label('7 1/2 MILES', -15, 17, 130, GOLD, a, dy=-26)
        f.hud('PULLING', f'DAY {1 + int(6.01 * k)}', 'HUNDREDS OF MILES TO GO')
    elif i == c('floe4'):
        u = f.since(i)
        f.view(mix(0, 1.5, ss(u / 4)), 5.6, 34, 620)
        outdoors(f, 'low')
        sheet(f, -400, 400, 'low', deep=8)
        k = part(f, i, .72, .3)
        with f.world() as p:
            E.sailor(p, 3.5, 1.5, 6.3, 'boss', face=-1, arm=(mix(12, 118, k), 10), arm2=(-8, 14), nod=-4 * k)
            for n, x in enumerate((-7, -12.5, -18)):
                E.sailor(p, x, 1.5, 5.9, ('wool', 'smock', 'green')[n], lean=mix(18, 2, k), arm=(30, 20), skin=n, hair=n)
                p.line([(x - .2, 4.8), (-30, 3.2)], '#c9b88a', .13)
            E.dog(p, 12, 1.5, 1.05, -1, t, '#8c8378', sit=True)
            tent(p, 19, 1.5, 1.)
        f.bloom(.35, 185)
        big(f, 'floe4', 'HE STOPS', GOLD, 200, delay=when(f, 'floe4', .72), y=240)
    elif i == c('floe5'):
        u = f.since(i)
        f.view(mix(-4, 4, ss(u / 5)), 8.4, 17, 620)
        d = .5 + .5 * math.sin(u * 2.6)                                  # days and nights go by
        outdoors(f, 'gray')
        sheet(f, -400, 400, 'gray', deep=8)
        with f.world() as p:
            for n, x in enumerate((-40, -28, 21, 33, 45)):
                tent(p, x, 1.5, 1.15, ('#cfc39f', '#b9b08c', '#c4b892')[n % 3], lit=.8 * (1 - d))
            p.line([(-8.4, 1.4), (-8.4, 6.2)], '#8b5a2e', .4)
            p.line([(8.4, 1.4), (8.4, 6.2)], '#8b5a2e', .4)
            p.box(-10.5, 6.0, 10.5, 9.8, '#c9a06a', edge=E.INK, ew=.18)
            boat_on_sled(p, -58, 1.4)
            E.crate(p, -3.4, 1.5, 2.6, 1.5, 3)
            for n, (x, face) in enumerate(((-5.2, 1), (1.8, -1))):        # a game of cards
                E.sailor(p, x, 1.9, 5.7, ('wool', 'tan')[n], sit=True, leg=(70, -66), leg2=(60, -58), arm=(44 + 8 * math.sin(t * 2 + n), 50), arm2=(34, 50), face=face, skin=n)
            p.line([(13.5, 1.5), (13.5, 7), (19, 6.4), (19, 1.5)], '#8b5a2e', .18)   # clothes on a line
            for n, x in enumerate((14.3, 16, 17.6)):
                p.poly([(x, 6.9 - .1 * n), (x + 1.1, 6.8 - .1 * n), (x + 1.2 + .2 * math.sin(t * 3 + n), 4.6), (x + .1 + .2 * math.sin(t * 3 + n), 4.7)], ('#3c5272', '#8c3a30', '#e9e2cf')[n], edge=E.INK, ew=.07)
            E.sailor(p, -16, 1.5, 5.9, 'smock', nod=-10, face=-1)
        if not f.clean:
            q = f.px(0, 7.9)
            f.s.text('PATIENCE CAMP', q[0], q[1] + 20, 56, (.17, .11, .07), 1, outline=0, shadow=False)
        f.veil('#081030', .52 * (1 - d))
        f.bloom(.4, 180)
        snowing(f, 70, .6, 5)
        f.hud('WAITING', f'{int(104 * cl(f.since(i, .2) / 3.2))} DAYS', colour=GOLD)
    elif i == c('floe6'):
        k = part(f, i, .05, (f.q[i][1] - f.q[i][0]) * .85)
        q = E.polar(-50, -65.5)
        chart(f, q[0] + 3, q[1] + .2, mix(66, 62, k))
        E.dotted(f, E.DRIFT, 1, (.62, .30, .28), 9)
        a = E.dotted(f, E.FLOAT, k, GOLD, 15)
        pin(f, 'sank', 'SHIP LOST', WHITE, 1, 54, dx=30, dy=18, align='l', pulse=False)
        with f.world() as p:
            p.poly([(a[0] - 1.1, a[1] - .5), (a[0] + 1.1, a[1] - .5), (a[0] + .9, a[1] - .75), (a[0] - .9, a[1] - .75)], '#eef6fb', edge=E.INK, ew=.05)
            tent(p, a[0], a[1] - .5, .17)
        f.arrow((a[0] + 3.2, a[1] - 1.4), (a[0] + 2.4, a[1] + 2.6), GOLD, 20, part(f, i, .35))
        f.label('NORTH', a[0] + 3.4, a[1] + .6, 96, GOLD, part(f, i, .35), 'l', dx=14)
        big(f, 'floe6', 'THE CAMP IS THE RIDE', WHITE, 130, delay=when(f, 'floe6', .6), y=180)
    elif i == c('floe7'):
        u = f.since(i)
        f.view(mix(0, 2, ss(u / 4)), 4.9, 38, 620)
        outdoors(f, 'dusk')
        sheet(f, -400, 400, 'dusk', deep=8, top=.8)
        with f.world() as p:
            p.box(-2.0, .8, 2.0, 1.2, '#3b3e46', edge=E.INK, ew=.08)     # the blubber stove
            p.box(-1.5, 1.2, 1.5, 4.0, p.shade(-1.5, 0, 1.5, 0, [(0, '#2a2d34'), (.35, '#6a707b'), (1, '#1b1d22')]), edge=E.INK, ew=.10)
            p.box(-.8, 1.7, .8, 2.9, '#ff8a2a', edge=E.INK, ew=.08)
            p.poly([(-1.5, 4.1), (1.5, 4.1), (1.25, 5.5), (-1.25, 5.5)], '#4c5059', edge=E.INK, ew=.09)
            p.line([(-1.25, 5.4), (0, 6.3), (1.25, 5.4)], E.INK, .10)
            p.line([(1.1, 3.6), (1.9, 3.9), (1.9, 7.8)], E.INK, .5)
            p.line([(1.1, 3.6), (1.9, 3.9), (1.9, 7.8)], '#4c5059', .34)
            E.sailor(p, -5.0, .8, 6.0, 'grime', arm=(66 + 8 * math.sin(t * 3), 16), arm2=(20, 30), lean=6)
            E.sailor(p, 6.4, .8, 5.9, 'grime2', face=-1, arm=(50, 50), arm2=(44, 54), skin=1, hair=1)
            p.lamp(0, 2.3, 9, (1, .55, .18), .6)
            E.seal(p, -15, .8, 1.15, 1, t)
            for n, x in enumerate((12, 15, 18.2, 21.2)):
                E.penguin(p, x - .25 * u, .8, 2.7, t + n, -1)
        f.fire(0, 1.8, 12, 1.2, 1.1, .42, .8, seed=2)
        f.puffs(1.9, 8, 14, 9, 1.2, 1.0, '#22242a', .5, .3, drift=5, seed=4)
        f.bloom(.45, 170)
        f.label('SEAL', -15, 5.0, 74, WHITE, part(f, i, .1))
        f.label('PENGUIN', 15.5, 5.0, 74, WHITE, part(f, i, .28))
        f.label('BURNING FAT', 0, 9.0, 84, GOLD, part(f, i, .7), dx=-170)
    elif i == c('floe8'):
        u = f.since(i)
        f.view(mix(-2, 1, ss(u / 4)), 4.2, 36, 600)
        outdoors(f, 'dusk')
        sheet(f, -400, 400, 'dusk', deep=8, top=.8)
        with f.world() as p:
            for n, x in enumerate((-17, -10.5, -4)):                       # empty kennels, empty collars on a wire
                dogloo(p, x, .8, 1.15, t, ('#b9c3dc', '#7f8cb0'), 0)
            p.line([(-1, 3.4), (22, 3.0)], '#2a2622', .10)
            for x in (-.6, 21.6):
                p.line([(x, .6), (x, 3.6)], '#8b5a2e', .24)
            for n, x in enumerate((2.4, 6.4, 10.4, 14.4, 18.4)):
                s = .25 * math.sin(t * 1.1 + n)
                p.line([(x, 3.25), (x + s, 2.3)], '#2a2622', .07)
                p.disc(x + s, 1.85, .48, None, edge='#7a4a2a', ew=.20)
                p.disc(x + s, 1.37, .10, '#c9a24a')
        snowing(f, 150, .75, 4, .04, 1.1)
        f.veil('#0a0c1c', .22 * f.k(i, .5, 2))
    elif i == c('floe9'):
        u = f.since(i)
        v = max(0, f.t - when(f, 'floe9', .40) - f.q[i][0])
        g = 9.5 * eo(v / 1.6)
        f.view(0, 5.4, 21, 600)
        f.shake(7 * math.exp(-v * 2) * (v > 0))
        outdoors(f, 'dusk')
        sheet(f, -400, -.4 - g * .5, 'dusk', deep=7)
        sheet(f, .4 + g * .5, 400, 'dusk', deep=7, seed=4)
        with f.world() as p:
            E.lifeboat(p, -13.5 - g * .5, 1.5, 22.5)
            E.lifeboat(p, 14.5 + g * .5, 1.5, 22.5, '#d6cbb0')
            E.lifeboat(p, 38 + g * .5, 1.5, 21, '#cfc0a0')
            tent(p, -35 - g * .5, 1.5, 1.1)
            for n, x in enumerate((-7.5, -4.2, 4.6, 8.0)):
                s_ = -1 if x < 0 else 1
                E.sailor(p, x + s_ * (g * .5 + 2.2 * min(v, 1.4)), 1.6, 5.9, ('wool', 'boss', 'smock', 'green')[n], face=s_ if v > 0 else -s_, lean=14 if v > 0 else 0, skin=n, hair=n, **E.stride(t, 1. if v > 0 else .1, 9, n))
            if v <= 0:
                crack(p, [(0, 1.8), (.5, -2), (-.3, -6.6)], part(f, i, .2, .6), .5, 3)
        f.burst(0, 1, f.q[i][0] + when(f, 'floe9', .40), 60, 26, '#eaf7ff', .6, 1.5, seed=4)
        if g > .2:
            with f.world() as p:
                p.box(-g * .5 - .4, -7, g * .5 + .4, .7, p.shade(0, .7, 0, -7, [(0, '#2a7088'), (1, '#0c3348')]))
        waves(f, .6, light='dusk', x0=-g * .5, x1=g * .5)
        big(f, 'floe9', 'IT CRACKS', RED, 180, delay=when(f, 'floe9', .44), y=230)
    else:
        u = f.since(i)
        f.view(mix(0, 8, ss(u / 4)), 7.5, 15.5, 600)
        outdoors(f, 'low', near=.8)
        with f.world() as p:
            for n, (x, s_) in enumerate(((38, .74), (-36, .80))):
                E.rowing(p, x + 2.2 * u, -.3 + .2 * math.sin(t * 1.6 + n), t + n, 4, s_, seed=n + 1, tone=('#d6cbb0', '#cfc0a0')[n])
        drifting(f, 2.2, 'low', n=14, seed=8, size=7)
        with f.world() as p:
            E.rowing(p, 2 + 2.6 * u, -.6 + .35 * math.sin(t * 1.5), t, 5, 1.25)
        drifting(f, 3.4, 'low', n=12, seed=5, size=6)
        waves(f, .8, light='low')
        f.hud('APRIL 9, 1916', '14 MONTHS', 'IN THE ICE')
        big(f, 'floe10', 'ROW', GOLD, 210, delay=when(f, 'floe10', .72), y=240)


def island(f, light='gray', x=0., scale=1.):
    """Elephant Island: black cliffs, hanging ice and a strip of stones."""
    _, cold, tone = LIGHT[light]
    with f.world() as p:
        with p.at(x, 0, 0, scale):
            d = 1 - tone * (1 - .45 * cold)
            E.massif(p, -150, 210, -2, 120, 5, ('#8795a3', '#55616e'), '#e4eef6', d * .6, .55)
            E.massif(p, -90, 130, -2, 74, 8, ('#5f6975', '#323a45'), '#eef5fb', d, .40, 1.3)


def beach(f, light='gray', y=0., x0=-400, x1=400, seed=3):
    """Gray stones with old snow between them, in section."""
    _, cold, tone = LIGHT[light]
    c = lambda a: tuple(v * tone * (1 - .42 * cold) for v in hexa(a))
    lo, hi = max(x0, f.cx - W / 2 / f.z - 3), min(x1, f.cx + W / 2 / f.z + 3)
    with f.world() as p:
        top = [(x, y + .25 * math.sin(x * .7) + .14 * math.sin(x * 1.9)) for x in np.linspace(lo, hi, 120)]
        slope = [(hi + 3, y - 1.5), (hi + 9, y - 7), (hi + 30, y - 60)] if x1 < 400 else [(hi, y - 60)]
        p.poly([(lo, y - 60)] + top + slope, p.shade(0, y, 0, y - 12, [(0, c('#6f757e')), (1, c('#2f343c'))]), edge=c('#20252d') if x1 < 400 else None, ew=.15)
        r = np.random.default_rng(seed).random((420, 4))
        wide = hi - lo
        for a, b, e, g in r:
            x = lo + ((a * 997 - lo / wide) % 1) * wide
            p.disc(x, y - .1 - 9 * b * b, .22 + .5 * e, c(('#8b929c', '#565d68', '#a3a9b1', '#454c57')[int(g * 4)]), edge=c('#20252d'), ew=.05, squash=.7)
        for a, b, e, g in r[:26]:
            x = lo + a * wide
            p.disc(x, y + .12, 1.2 + 2.6 * e, c('#eaf1f8'), squash=.13)


def s_isle(f, i0):
    c, i, t = N, f.i, f.t
    if i == c('isle1'):
        u = f.since(i)
        f.view(mix(-4, 6, ss(u / 3)), 9, 11.5, 600)
        f.sky(E.water(f, .8) + STORM)
        E.rollers(f, 4.6, 60, .55, .95, front=False)
        with f.world() as p:
            for n, (x, s_) in enumerate(((52, .85), (-54, .95), (0, 1.25))):
                y, a = E.swell(x, t, 4.6, 60)
                E.rowing(p, x, y + 1.0, t + n, 4, s_, turn=a * .8, seed=n, lit=1, tone=('#d6cbb0', '#cfc0a0', '#e9e2d0')[n])
        E.rollers(f, 4.6, 60, .55, .95, back=False)
        f.bloom(.5, 165)
        snowing(f, 200, .6, 50, .10)
        f.hud('OPEN BOATS', f'DAY {1 + int(6.01 * cl(f.since(i, .1) / 1.3))}', 'APRIL 1916')
    elif i == c('isle2'):
        u = f.since(i)
        f.view(-5, 5.0, 52 + 1.5 * u, 590)
        f.sky(E.water(f, .9) + NIGHT, .6)
        E.rollers(f, 1.9, 30, .75, .95, front=False)
        y, a = E.swell(0, t, 1.2, 40)
        with f.world() as p:
            with p.at(0, .2 + .5 * y, a * .35):
                p.line([(-11.3, 4.7), (-6.9, 5.3)], E.INK, .36)
                p.line([(-11.3, 4.7), (-6.9, 5.3)], '#8a5f34', .24)
                E.sailor(p, -8.6, 2.5, 6.4, 'coat', sit=True, leg=(76, -66), leg2=(66, -60), arm=(38, 62), arm2=(20, 56), hat='cap', hair=1, nod=-3)
                for n, x in enumerate((-3.0, .6, 4.2, 7.8)):              # the others have fallen asleep
                    E.sailor(p, x - .8, 2.2, 5.9, ('wool', 'smock', 'tan', 'green')[n], sit=True, leg=(88, -40), leg2=(84, -40), arm=(40, 60), arm2=(30, 66), lean=22, nod=34, skin=n, hair=n)
                E.lifeboat(p, 0, 0, 24.5)
                lantern(p, -5.4, 3.2, 1.2, 7, .42)
                for n in range(22):                                          # ice on the planks
                    q = R[n]
                    p.poly([(-10.5 + 21 * q[0], 2.9 + .3 * abs(q[0] - .5) * 2), (-10.3 + 21 * q[0], 2.9), (-10.4 + 21 * q[0], 2.0 - .8 * q[1])], '#e9f7fd', .9)
        E.rollers(f, 1.3, 40, .75, .95, back=False)
        f.bloom(.5, 165)
        snowing(f, 160, .6, 40, .1)
        f.hud('NO SLEEP FOR', f'{int(80 * eo(f.since(i, .2) / 2.0))} HOURS', 'CAPTAIN FRANK WORSLEY', RED)
    elif i == c('isle3'):
        u = f.since(i)
        f.view(0, 34, mix(7.6, 8.2, ss(u / 4)), 620)
        outdoors(f, 'gray', ice=False)
        island(f, 'gray', 0, mix(.94, 1.0, ss(u / 4)))
        f.puffs(0, 14, 24, 10, 320, 26, '#c9d3da', mix(.42, .12, ss(u / 2)), .04, drift=30, seed=3)
        E.rollers(f, 2.2, 44, .2, .95, front=False)
        with f.world() as p:
            for n, x in enumerate((-58, -24, 14)):
                y, a = E.swell(x, t, 2.2, 44)
                E.rowing(p, x + 2 * u, y + .6, t + n, 4, .95, turn=a * .7, seed=n, tone=('#d6cbb0', '#cfc0a0', '#e9e2d0')[n])
        E.rollers(f, 2.2, 44, .2, .95, back=False)
        big(f, 'isle3', 'ELEPHANT ISLAND', WHITE, 140, delay=when(f, 'isle3', .42), y=190)
    elif i == c('isle4'):
        u = f.since(i)
        f.view(mix(0, 1.5, ss(u / 4)), 4.4, 37, 610)
        outdoors(f, 'gray', ice=False)
        island(f, 'gray', -10, .30)
        beach(f, 'gray')
        with f.world() as p:
            E.sailor(p, -13.5, .2, 5.9, 'smock', arm=(150 + 14 * math.sin(t * 7), 10), arm2=(150 - 14 * math.sin(t * 7), 8), skin=1)
            E.sailor(p, -6.2, .2, 5.9, 'wool', leg=(88, -88), leg2=(10, -100), arm=(52 + 12 * math.sin(t * 3), 30), arm2=(20, 30), lean=18, nod=14)     # on one knee, stones in his hand
            for n in range(7):
                v = (t * 1.2 + n * .14) % 1
                p.disc(-3.6 + .18 * (n % 3), 2.5 - 2.2 * v * v, .13, '#8b929c', edge=E.INK, ew=.03)
            E.sailor(p, 1.8, .2, 5.9, 'green', arm=(74, 20), arm2=(150, 10), skin=2, hair=2)
            E.sailor(p, 5.4, .2, 5.9, 'tan', face=-1, arm=(70, 24), arm2=(12, 20), hair=3)
            with p.at(12.5, 1.1):
                E.sailor(p, 0, 0, 5.9, 'grime2', turn=90, arm=(150, 30), arm2=(-20, 10), skin=3)      # flat on his back
            E.lifeboat(p, 27, .3, 22.5)
            E.penguin(p, -18.5, .2, 2.3, t, 1)
        f.hud('LAST STOOD ON LAND', f'{int(497 * eo(f.since(i, .3) / 2.2))} DAYS', 'AGO')
    elif i == c('isle5'):
        u = f.since(i)
        f.view(0, mix(12, 16, ss(u / 4)), mix(19, 14.5, ss(u / 4)), 640)
        outdoors(f, 'gray', ice=False)
        island(f, 'gray', 8, .78)
        beach(f, 'gray')
        with f.world() as p:
            for n in range(26):
                x = -84 + 6.9 * n + 2.2 * math.sin(n * 7)
                E.penguin(p, x + 1.1 * math.sin(t * .8 + n), .1, 2.5, t + n, 1 if math.cos(t * .8 + n) > 0 else -1)
        snowing(f, 90, .6, 12)
        big(f, 'isle5', 'NOBODY LIVES HERE', WHITE, 140, delay=when(f, 'isle5', .5), y=200)
    elif i == c('isle6'):
        u = f.since(i)
        f.view(0, 5.6, 27, 620)
        outdoors(f, 'low', ice=False)
        E.rollers(f, .7, 26, .1, 1., front=False)
        waves(f, .5, light='low')
        beach(f, 'low', .6, x1=8)
        with f.world() as p:
            p.lamp(28, 2, 26, (1, .8, .5), .7)
            crew(p, (-27, -22.4, -18, -13.6), .8, t)
            k = part(f, i, .45, .3)
            E.sailor(p, -5.0, .8, 6.3, 'boss', arm=(mix(12, 92, k), 2), arm2=(-10, 14))
            E.lifeboat(p, 11, -.2 + .2 * math.sin(t * 1.5), 22.5)
        f.bloom(.4, 180)
        big(f, 'isle6', 'SOMEBODY HAS TO GO', GOLD, 135, delay=when(f, 'isle6', .5), y=200)
    else:
        k = part(f, i, .15, (f.q[i][1] - f.q[i][0]) * .6)
        q = E.polar(-46, -57.8)
        chart(f, q[0] + .3, q[1] + 1.4, mix(70, 66, k))
        a = E.dotted(f, E.CROSSING, k, GOLD, 16)
        pin(f, 'elephant', 'ELEPHANT ISLAND', WHITE, 1, 62, dx=-34, dy=10, align='r')
        pin(f, 'georgia', 'WHALING STATION', GREEN, part(f, i, .05), 62, dx=36, dy=20, align='l')
        f.s.dot(*f.px(*a), 15, GOLD)
        big(f, 'isle7', '800 MILES', GOLD, 160, 'IN A LIFEBOAT', delay=when(f, 'isle7', .40), y=180)


# --- the lifeboat with a canvas lid ---------------------------------------------------------
@functools.lru_cache(None)
def island_map():
    """South Georgia from above, 100 miles long. Units are miles; outline simplified."""
    coast = [(-52, 18), (-46, 21), (-39, 17), (-33, 20), (-28, 14), (-24, 17), (-18, 15), (-14, 17.5), (-8, 11), (-3, 14), (2, 10), (6, 12.5), (11, 6), (17, 7.5), (22, 1), (29, 1.5), (34, -6), (41, -9), (47, -16),
             (46, -21), (40, -20), (35, -16), (29, -17), (24, -11.5), (18, -12), (13, -6), (7, -7), (2, -2), (-4, -3.5), (-9, 2), (-15, 1), (-19, 6), (-22, 8.6), (-26, 5), (-32, 9), (-38, 7.5), (-43, 12), (-50, 13)]

    def paint(p):
        r = np.random.default_rng(5)
        ring_ = E.smooth(coast + coast[:1], 1)
        p.poly(ring_, None, edge='#4f8cab', ew=3.4, a=.5)
        p.poly(ring_, '#c9d4dc', edge='#22333f', ew=.55)
        with p.clip(ring_):
            for a, b, c, e in r.random((420, 4)):                     # ridges and glaciers
                x, y = -52 + 100 * a, -22 + 44 * b
                s = 1.1 + 2.8 * c
                p.poly([(x - s, y - s * .5), (x, y + s * .8), (x + s, y - s * .5)], '#f4f8fb' if e > .4 else '#dbe5ec', edge='#8fa3b2', ew=.12)
                p.poly([(x, y + s * .8), (x + s, y - s * .5), (x + s * .1, y - s * .3)], '#8d9fae', .8)
    return Art(-58, -28, 54, 28, 24, paint, grain=.04)


LAND_AT, CAMP_AT, STATION = (-24.5, 6.6), (-20.4, 8.4), (-4.0, 12.6)        # the cove, the camp at the head of the bay, Stromness


def isle_chart(f, x, y, z):
    f.view(x, y, z, 540)
    f.sky([(-300, '#123a56'), (300, '#15425f')])
    with f.world() as p:
        for k in range(-90, 91, 15):
            p.line([(k, -80), (k + 8, 80)], '#2b617f', 2 / f.z, .6)
            p.line([(-120, k), (120, k + 6)], '#2b617f', 2 / f.z, .6)
    f.art(island_map())


def route(f, pts, k, colour=GOLD, w=12):
    d = [0.]
    for a, b in zip(pts, pts[1:]):
        d.append(d[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    us = np.linspace(0, cl(k) * d[-1], 60)
    q = [(float(np.interp(u, d, [v[0] for v in pts])), float(np.interp(u, d, [v[1] for v in pts]))) for u in us]
    with f.world() as p:
        p.line(q, '#05080e', (w + 7) / f.z, .8)
        p.line(q, colour, w / f.z, 1, dash=[24 / f.z, 16 / f.z])
    return q[-1]


def storm_sea(f, x, y, z, amp, length, light='storm', cold=.45, tone=.9):
    f.view(x, y, z, 590)
    f.sky(E.water(f, .8) + dict(storm=STORM, night=NIGHT, dusk=DUSK, gray=GRAY, low=LOW)[light], .7 if light == 'night' else 0)
    E.rollers(f, amp, length, cold, tone, front=False)


def afloat(f, x, amp, length, s=1., lift=0., **k):
    """The James Caird on the front wave."""
    y, a = E.swell(x, f.t, amp, length)
    with f.world() as p:
        with p.at(x, y + lift, a * .75, s):
            E.caird(p, f.t, **k)
    return y, a


def s_boat(f, i0):
    c, i, t = N, f.i, f.t
    if i in (c('boat1'), c('boat2'), c('boat4')):
        u = f.since(i)
        f.view(0, 4.6, mix(40, 42.5, ss(u / 4)), 590)
        outdoors(f, 'gray', ice=False)
        island(f, 'gray', 6, .24)
        beach(f, 'gray', -2.1)
        with f.world() as p:
            for x in (-7, 7):                                            # she stands on blocks
                p.poly([(x - 1.2, -2.2), (x + 1.2, -2.2), (x + .8, -.9), (x - .8, -.9)], '#8a6136', edge=E.INK, ew=.08)
            if i == c('boat1'):
                E.caird(p, t, canvas=0, men=0, sail=-1, raised=0, ballast=0)
                E.sailor(p, 15.2, -2.0, 5.9, 'boss', face=-1, arm=(40, 30), skin=0)
                E.sailor(p, -15.4, -2.0, 5.9, 'coat', arm=(20, 30), skin=1, hair=1)
            elif i == c('boat2'):
                k1, k2 = part(f, i, .15, .9), part(f, i, .55, 1.0)
                E.caird(p, t, canvas=k2, men=0, sail=-1, raised=k1, ballast=0)
                h = 60 + 46 * max(0, math.sin(t * 8))
                E.sailor(p, -14.2, -2.0, 5.9, 'green', arm=(h, 20), arm2=(60, 30), lean=8, skin=2, hair=3)
                with p.at(-11.9 + .012 * (h - 60), 2.5 + .03 * (h - 60), -60 + (h - 60)):
                    p.line([(0, 0), (0, 1.2)], '#a9733c', .14)
                    p.box(-.32, 1.1, .32, 1.45, '#9aa2ad', edge=E.INK, ew=.05)
                E.sailor(p, 14.6, -2.0, 5.9, 'tan', face=-1, arm=(96, 20), arm2=(88, 26), skin=1)
            else:
                k = part(f, i, .05, 1.4)
                E.caird(p, t, cut=1, canvas=1, men=0, sail=-1, below=False, ballast=k)
                for n in range(9):
                    v = (u * .8 + n / 9) % 1
                    if u < 2.3:
                        q = -6.6 + 1.6 * n
                        if n % 2:
                            p.poly([(q - .9, 6.5 - 6 * v), (q - .7, 7.1 - 6 * v), (q + .7, 7.1 - 6 * v), (q + .9, 6.5 - 6 * v)], '#b39b70', .9, edge=E.INK, ew=.07)
                        else:
                            p.disc(q, 6.8 - 6 * v, .5, '#8a8f96', .9, edge=E.INK, ew=.07, squash=.8)
        if i == c('boat1'):
            k = part(f, i, .5, .4)
            span(f, (-11.4, 5.4), (11.4, 5.4), '', GOLD, k, w=12)
            f.label('22 1/2 FEET', 0, 5.4, 110, GOLD, k, dy=-26)
            big(f, 'boat1', 'JAMES CAIRD', WHITE, 140, delay=.2, y=180)
        elif i == c('boat2'):
            f.label('HIGHER SIDES', -4, 6.2, 76, WHITE, part(f, i, .15))
            big(f, 'boat2', 'A CANVAS LID', GOLD, 150, delay=when(f, 'boat2', .62), y=190)
        else:
            big(f, 'boat4', 'HALF A TON OF BALLAST', GOLD, 135, 'SAND AND ROCKS', delay=when(f, 'boat4', .25), y=185)
    elif i == c('boat3'):
        u = f.since(i)
        f.view(0, 0, 1, 540)
        f.sky([(-600, '#8f826a'), (600, '#b5a98c')])
        k = cl(u / 2.6)
        with f.world() as p:
            for n in range(5):                                            # planks, close
                y = -560 + n * 220
                p.box(-960, y, 960, y + 212, p.shade(0, y + 212, 0, y, [(0, '#d9c9a4'), (1, '#b7a47c')]), edge='#3a3020', ew=4)
                for q in range(9):
                    p.line([(-960 + q * 230 + 40 * n, y + 60 + 30 * math.sin(q + n)), (-800 + q * 230 + 40 * n, y + 70 + 30 * math.sin(q + n))], '#a18d64', 3, .7)
                for q in range(8):
                    p.disc(-880 + q * 250, y + 24, 9, '#8a6a3c', edge=E.INK, ew=3)
            x = mix(-700, 380, ss(k))
            p.line([(-960, 75), (960, 75)], '#1d1812', 22)                   # the open seam
            for q in range(40):                                           # lamp wick pushed into it
                a = -950 + q * 48
                if a < x:
                    p.line([(a, 66 + 9 * (q % 2)), (a + 46, 84 - 9 * (q % 2))], '#efe6cf', 13)
            if x > -690:
                p.line([(a, 75 + 5 * math.sin(a * .05)) for a in np.linspace(-950, x, 60)], '#8c2f28', 34, .88)
            with p.at(x, 82, -32 + 4 * math.sin(t * 7)):                     # the brush
                p.poly([(-30, 0), (30, 0), (24, 92), (-24, 92)], '#5b4630', edge=E.INK, ew=5)
                p.poly([(-30, 0), (30, 0), (27, 34), (-27, 34)], '#8c2f28')
                p.box(-26, 90, 26, 130, '#c9a24a', edge=E.INK, ew=5)
                p.poly([(-17, 130), (17, 130), (12, 400), (-12, 400)], '#a9733c', edge=E.INK, ew=5)
            for n, (q, tone, top) in enumerate(((-560, '#c9ced6', '#e9e2cf'), (0, '#a9865a', '#efe6cf'), (560, '#7d8794', '#7a1f1a'))):
                a = part(f, i, .18 + .28 * n)
                with p.at(q, -215, 0, max(.01, .7 + .3 * a)):
                    p.poly([(-92, -90), (92, -90), (104, 90), (-104, 90)], tone, a, edge=E.INK, ew=6)
                    p.disc(0, 90, 104, top, a, edge=E.INK, ew=6, squash=.24)
        for n, word in enumerate(('PAINT', 'LAMP WICK', 'SEAL BLOOD')):
            f.s.text(word, 400 + 560 * n, 625, 84, (WHITE, WHITE, RED)[n], part(f, i, .18 + .28 * n))
    elif i == c('boat5'):
        u = f.since(i)
        storm_sea(f, 0, 4.2, mix(46, 44, ss(u / 4)), .9, 34, 'gray', .15)
        afloat(f, 0, .8, 34, 1., 0, cut=1, men=3)
        with f.world() as p:
            xs = np.linspace(-26, 26, 90)
            q = [(x, E.swell(x, t, .8, 34)[0]) for x in xs]
            a, b = [v for v in q if v[0] <= -9.6], [v for v in q if v[0] >= 9.6]
            under = [(x, -1.75 + 3.4 * max(0, abs(x / 11.2) - .55) ** 1.6 * 2.6) for x in np.linspace(-9.4, 9.4, 24)]
            p.poly(a + under + b + [(26, -40), (-26, -40)], '#15506a', .55)
            p.line(a, '#e9f8ff', .14, .95)
            p.line(b, '#e9f8ff', .14, .95)
        f.label('3 ON WATCH', -15.6, 9.2, 84, WHITE, part(f, i, .40))
        f.arrow((-13.6, 8.5), (-9.8, 6.6), WHITE, 12, part(f, i, .40))
        f.label('3 BELOW', 16.4, 7.4, 84, GOLD, part(f, i, .66))
        f.arrow((15.0, 6.8), (9.6, 1.4), GOLD, 12, part(f, i, .66))
    elif i == c('boat6'):
        u = f.since(i)
        f.view(0, 9, 13.5, 620)
        outdoors(f, 'low', ice=False)
        E.rollers(f, 1.3, 30, .12, 1., front=False)
        x = mix(34, 52, ss(u / 4))
        afloat(f, x, 1.0, 30, .78, .6, men=3)
        waves(f, .7, light='low')
        beach(f, 'low', .7, x1=14)
        with f.world() as p:
            p.lamp(62, 3, 40, (1, .8, .5), .4)
            wear = ('wool', 'smock', 'tan', 'green', 'grime', 'coat', 'grime2')
            for n in range(22):
                x = -66 + 3.45 * n
                w = 138 + 18 * math.sin(t * 6 + n * 1.3)
                up = n % 3 != 1
                E.sailor(p, x, .9 - .35 * (n % 2), 5.8 - .2 * (n % 3), wear[(n * 3) % 7], arm=(w, 12) if up else (14, 20), arm2=(-10, 14), skin=n % 4, hair=(n * 3) % 4)
        f.bloom(.4, 180)
        f.hud('LEFT BEHIND', f'{int(22 * eo(f.since(i, .1) / 1.1))} MEN', 'APRIL 24, 1916')
    elif i in (c('boat7'), c('boat8')):
        a, b = E.polar(*E.PLACE['elephant']), E.polar(*E.PLACE['georgia'])
        if i == c('boat7'):
            k = f.k(i, .2, 1.8)
            chart(f, mix(mix(a[0], b[0], .5), b[0], k), mix(mix(a[1], b[1], .5), b[1] + .2, k), mix(66, 250, k))
            E.dotted(f, E.CROSSING, 1, GOLD, 12)
            ring(f, b[0], b[1], 290, 200, RED, part(f, i, .6, .4), 12)
            f.label('SOUTH GEORGIA', *b, 88, WHITE, part(f, i, .5), dy=-240)
        else:
            k = f.k(i, .0, 1.2)
            chart(f, mix(b[0], b[0] + 2.0, k), mix(b[1], b[1] - .2, k), mix(250, 60, k))
            E.dotted(f, E.CROSSING[:3], 1, GOLD, 13)
            g = part(f, i, .28, 1.4)
            q = E.polar(*E.CROSSING[2])
            bad = [q, (q[0] + 2.4, q[1] + 1.3), (q[0] + 5.6, q[1] + 2.1), (q[0] + 11.5, q[1] + 2.6), (q[0] + 17, q[1] + 2.2)]
            route(f, bad, g, RED, 13)
            pin(f, 'georgia', 'SOUTH GEORGIA', GREEN, 1, 54, dy=-40)
            f.label('ONLY OCEAN', b[0] + 10.5, b[1] - 4.4, 120, WHITE, part(f, i, .7))
            big(f, 'boat8', 'MISSED', RED, 180, delay=when(f, 'boat8', .42), y=210)
    elif i == c('boat9'):
        u = f.since(i)
        storm_sea(f, 6, 7.0, 31, 1.3, 40, 'low', .15, 1.)
        sun_ = (22, 15.5)
        y, a = E.swell(-9, t, 1.1, 40)
        with f.world() as p:
            p.disc(*sun_, 2.1, '#fff2c8')
            p.lamp(*sun_, 15, (1, .86, .55), .8)
            with p.at(-9, y + .2, a * .6, 1.28):
                E.caird(p, t, men=2, sail=-1)
                E.sailor(p, 2.6, 3.4, 5.7, 'coat', leg=(86, -86), leg2=(-16, -74), arm=(100, 44), arm2=(70, 80), hair=1, nod=-8)       # kneeling on the lid
            k = part(f, i, .35, .6)
            eye = E.at(2.6 * 1.28 + 1.3, 7.6 * 1.28 * .93, -9, y + .2, a * .6)
            p.poly([(eye[0] + .2, eye[1] - .7), (eye[0] + 1.7, eye[1] - .9), (eye[0] + .9, eye[1] + .7)], None, edge='#c9a24a', ew=.22)      # the sextant
            p.disc(eye[0] + 1.0, eye[1] - .9, .22, '#c9a24a')
            h = (30, .6)
            p.line([eye, (mix(eye[0], sun_[0], k), mix(eye[1], sun_[1], k))], GOLD, .20, .95, dash=[.9, .6])
            p.line([eye, (mix(eye[0], h[0], k), mix(eye[1], h[1], k))], SKY, .20, .95, dash=[.9, .6])
            g1, g2 = math.atan2(sun_[1] - eye[1], sun_[0] - eye[0]), math.atan2(h[1] - eye[1], h[0] - eye[0])
            p.line([(eye[0] + 10 * math.cos(v), eye[1] + 10 * math.sin(v)) for v in np.linspace(g2, mix(g2, g1, part(f, i, .6, .4)), 20)], WHITE, .30, part(f, i, .6))
        E.rollers(f, 1.1, 40, .15, 1., back=False, foam=.6)
        f.bloom(.5, 170)
        f.label('SUN', sun_[0], sun_[1] + 3.0, 66, GOLD, 1)
        f.label('HORIZON', 27, 2.0, 60, SKY, part(f, i, .5))
        big(f, 'boat9', 'WHERE ARE WE?', WHITE, 130, delay=.3, y=190)
    elif i == c('boat10'):
        u = f.since(i)
        storm_sea(f, 0, 12, 15, 4.2, 62, 'storm', .4)
        r = np.random.default_rng(4).random((46, 4))
        f.cloud([(-74 + 150 * a, 33 + 12 * b, 8 + 9 * e) for a, b, e, g in r], '#8d9aa6', '#46535f', .95)
        afloat(f, -4, 4.2, 62, 1.25, .8, men=3, ice=.15)
        E.rollers(f, 4.2, 62, .4, .9, back=False)
        snowing(f, 220, .55, 60, .12)
        if not f.clean:
            for n in range(17):                                           # 17 days, four with a glimpse of the sun
                hot = n in (1, 5, 10, 12)
                k = cl((f.since(i, .15) - .06 * n) / .2)
                x = 240 + n * 90
                f.s.dot(x, 128, 34 * k + .1, (.05, .08, .12), .85)
                f.s.dot(x, 128, 27 * k + .1, (1, .80, .25) if hot and part(f, i, .5) > .5 else (.40, .47, .54), 1)
                if hot and part(f, i, .5) > .5:
                    for m in range(8):
                        an = m * math.pi / 4 + t * .5
                        f.s.c.set_source_rgba(1, .80, .25, 1)
                        f.s.c.set_line_width(6)
                        f.s.c.move_to(x + 33 * math.cos(an), 128 + 33 * math.sin(an))
                        f.s.c.line_to(x + 45 * math.cos(an), 128 + 45 * math.sin(an))
                        f.s.c.stroke()
        f.label('17 DAYS, 4 LOOKS AT THE SUN', f.cx, 17.6, 84, GOLD, part(f, i, .6))
    elif i in (c('boat11'), c('boat12')):
        u = f.since(c('boat11'))
        k = ss(u / 3.2) if i == c('boat11') else 1 - .35 * ss(f.since(i) / 3)
        if i == c('boat11'):
            storm_sea(f, 0, 5, 33, 1.7, 44, 'night', .7)
        else:
            storm_sea(f, 1, 6.6, 46, 1.2, 44, 'night', .7)
        amp = 1.7 if i == c('boat11') else 1.0
        y, a = E.swell(0, t, amp, 44)
        with f.world() as p:
            with p.at(0, y + .5 - 1.5 * k, a * .6):
                E.caird(p, t, men=3 if i == c('boat11') else 1, sail=-1 if i == c('boat12') else 1, ice=1.15 * k)
                if i == c('boat12'):
                    for n, x in enumerate((0.4, 6.0)):
                        h = 40 + 80 * max(0, math.sin(t * 5 + n * 2.2))
                        E.sailor(p, x, 3.5, 5.6, ('wool', 'smock')[n], leg=(78, -84), leg2=(-10, -80), arm=(h, 14), arm2=(h - 12, 18), lean=24 - h * .12, skin=n, hair=n)
                        with p.at(x + 2.2, 5.6 + .02 * (h - 40), -96 + h * .9):
                            p.line([(0, -.2), (0, 1.9)], '#a9733c', .2)
                            p.poly([(-.1, 1.7), (.75, 1.5), (.85, 2.3), (-.1, 2.2)], '#b9c0c8', edge=E.INK, ew=.07)
        if i == c('boat12'):
            for n, x in enumerate((2.8, 8.2)):
                for m in range(4):
                    f.burst(x, 4.6, f.q[i][0] + .2 + .45 * n + 1.256 * m, 18, 12, '#e9f7fd', .20, .9, seed=n * 9 + m)
        E.rollers(f, amp, 44, .7, .9, back=False)
        f.bloom(.35, 185)
        snowing(f, 220, .6, 46, .1)
        if i == c('boat11'):
            big(f, 'boat11', 'LIKE A LOG', SKY, 170, delay=when(f, 'boat11', .66), y=210)
        else:
            big(f, 'boat12', 'CHOP', WHITE, 200, delay=when(f, 'boat12', .7), y=230)
    elif i == c('boat13'):
        u = f.since(i)
        f.view(-4, 6.4, mix(44, 40, ss(u / 3)), 620)
        f.sky(E.water(f, .9) + [(0, '#0c1830'), (9, '#0d1a34'), (30, '#0a1428')])
        y, a = E.swell(0, t, .9, 44)
        k = part(f, i, .45, .5)
        with f.world() as p:                                              # a pale line, far too straight, far too high
            line = [(x, 13.6 + .25 * math.sin(x * .5 + t)) for x in np.linspace(-30, 20, 40)]
            p.line(line, '#cfe3f5', 1.5, .20 * k)
            p.line(line, '#eef7ff', .55, .95 * k)
        E.rollers(f, .9, 44, .85, .8, front=False, back=True)
        with f.world() as p:
            with p.at(0, y + .1, a * .5):
                p.line([(-11.0, 3.9), (-7.4, 4.4)], '#8a5f34', .22)
                E.sailor(p, -8.6, 2.1, 5.9, 'boss', sit=True, leg=(80, -70), leg2=(70, -66), arm=(36, 46), arm2=(16, 46), face=1 if k < .2 else -1, nod=-14 * k)
                E.caird(p, t, men=0, sail=-1, ice=.25)
                p.lamp(4, 3.4, 6, (1, .7, .35), .35)
        E.rollers(f, .9, 44, .85, .8, back=False)
        f.label('CLEAR SKY?', -2, 15.6, 110, SKY, part(f, i, .6))
    elif i == c('boat14'):
        u = f.since(i)
        k = ss((u + .3) / 2.4)
        f.view(mix(8, 2, k), mix(14, 24, k), mix(16, 9.0, k), 660)
        f.shake(3 * k)
        f.sky(E.water(f, .9) + [(0, '#0c1830'), (40, '#0d1a34'), (120, '#070e20')], .5)
        d = mix(-66, -38, ss(u / 3.4))                                    # the wave, coming from the left
        with f.world() as p:
            p.poly([(x, E.swell(x, t, 1.6, 44)[0] + 6 * math.exp(-((x - d - 24) / 26) ** 2)) for x in np.linspace(-130, 130, 120)] + [(130, -90), (-130, -90)], p.shade(0, 4, 0, -24, [(0, '#12425c'), (1, '#04101c')]))
            crest = [(d - 110, -8), (d - 84, 10), (d - 56, 32), (d - 30, 50), (d - 8, 60), (d + 6, 61), (d + 16, 57), (d + 20, 50), (d + 15, 47), (d + 10, 42), (d + 9, 33), (d + 13, 22), (d + 22, 11), (d + 36, 3), (d + 58, -3)]
            q = E.smooth(crest, 2)
            p.poly(q + [(d + 58, -6), (d - 110, -6)], p.shade(0, 62, 0, -6, [(0, '#3f86a4'), (.25, '#1d5876'), (.7, '#0f3a52'), (1, '#0d3045')]))
            for n in range(9):                                            # the face of the wave
                v = n / 9
                p.line([(d + mix(13, 46, v) - 2 * math.sin(w * 3) + 5 * w * w, mix(44, 4, v) + 6 * w) for w in np.linspace(-.6, .7, 8)], '#6fb3cf', .30, .5)
            top = [v for v in q if v[1] > 41 and v[0] > d - 34]
            p.line(top, '#f2fbff', 2.2)
            for a, b, e, g in R[:120]:
                v = (a + t * .7) % 1
                p.disc(d + 18 * b + 9 * v - 2, 60 - 26 * v * v - 6 * g, .35 + .8 * e, '#f2fbff', .85 * (1 - v))
        y, a = E.swell(30, t, 1.6, 44)
        xs = np.linspace(f.cx - W / 2 / f.z - 3, f.cx + W / 2 / f.z + 3, 120)
        q = [(x, E.swell(x, t, 1.6, 44)[0] + 6 * math.exp(-((x - d - 24) / 26) ** 2)) for x in xs]
        with f.world() as p:
            with p.clip([(x, v - .5) for x, v in q] + [(xs[-1], 140), (xs[0], 140)]):
                with p.at(mix(25, 24, k), y + 1.4 + 1.2 * k, 9 + a * .4, 1.35):
                    E.caird(p, t, men=3, sail=-1, ice=.2)
            right = [v for v in q if v[0] > d + 46]
            p.line(right, '#cfe6f5', .35, .9)
        snowing(f, 160, .6, 60, .12)
        big(f, 'boat14', 'A WAVE', WHITE, 220, delay=when(f, 'boat14', .55), y=250)
    elif i == c('boat15'):
        u = f.since(i)
        storm_sea(f, 0, 5.4, 41, 1.7, 40, 'night', .75)
        y, a = E.swell(0, t, 1.5, 40)
        with f.world() as p:
            with p.at(0, y - .5, a * .7):
                E.caird(p, t, cut=1, men=0, sail=-1, below=False, ice=.1)
                q = [(x, 1.1 + .16 * math.sin(x * 1.4 + t * 5) - a * .012 * x) for x in np.linspace(-10.2, 10.2, 40)]
                p.poly([(x, max(v, -1.0)) for x, v in q] + [(8.8, -.6), (6, -1.2), (-6, -1.2), (-8.8, -.6)], '#2a86a6', .62)
                p.line(q, '#e9f8ff', .12)
                for n, x in enumerate((-8.4, -3.4, 1.4, 6.0)):
                    h = 30 + 90 * max(0, math.sin(t * 6 + n * 1.6))
                    E.sailor(p, x, .2, 5.5, ('boss', 'wool', 'smock', 'coat')[n], arm=(h, 20), arm2=(h - 14, 20), lean=20 - .1 * h, skin=n, hair=n, face=1 if n % 2 else -1)
                    s_ = 1 if n % 2 else -1
                    p.poly([(x + s_ * 1.7, 3.0 + .02 * h), (x + s_ * 2.6, 3.0 + .02 * h), (x + s_ * 2.5, 2.3 + .02 * h), (x + s_ * 1.8, 2.3 + .02 * h)], '#8d97a3', edge=E.INK, ew=.07)
        for n in range(4):
            for m in range(4):
                f.burst(-9 + 6 * n, 5, f.q[i][0] + .1 + .26 * n + 1.05 * m, 16, 13, '#dff4ff', .22, 1., seed=n * 7 + m)
        E.rollers(f, 1.5, 40, .75, .9, back=False)
        snowing(f, 160, .6, 50, .1)
        big(f, 'boat15', 'STILL AFLOAT', GREEN, 170, delay=when(f, 'boat15', .66), y=210)
    elif i == c('boat16'):
        u = f.since(i)
        f.view(0, 27, mix(9.0, 9.6, ss(u / 4)), 640)
        f.sky(E.water(f, .3) + GRAY)
        with f.world() as p:
            E.massif(p, -60, 190, -2, 88, 21, ('#79838e', '#454d58'), '#e9f1f7', .22, .5)
            E.massif(p, 4, 170, -2, 50, 11, ('#3f4650', '#1d2229'), '#dfe9f1', .12, .22, 1.5)
        f.puffs(40, 20, 26, 16, 240, 24, '#aab7c2', mix(.5, .2, ss(u / 2)), .05, drift=-30, seed=3)
        E.rollers(f, 2.6, 46, .3, .9, front=False)
        afloat(f, -52 + 3 * u, 2.6, 46, 1.35, .8, men=3)
        E.rollers(f, 2.6, 46, .3, .9, back=False)
        f.hud('MAY 8, 1916', '14 DAYS', 'AT SEA')
        big(f, 'boat16', 'LAND', GREEN, 190, delay=when(f, 'boat16', .45), y=230)
    else:
        u = f.since(i)
        isle_chart(f, mix(-12, -8, ss(u / 4)), 7, mix(18, 19, ss(u / 4)))
        route(f, [(-78, -6), (-60, 0), (-44, 2), (-34, 5.4), LAND_AT], part(f, i, .0, .9), GOLD, 13)
        f.s.dot(*f.px(*LAND_AT), 17, GOLD)
        k = part(f, i, .55, .3)
        f.label('THEY ARE HERE', -31, -8.2, 76, GOLD, part(f, i, .2))
        f.arrow((-29, -5.4), (-25.0, 4.2), GOLD, 12, part(f, i, .2))
        f.s.dot(*f.px(*STATION), 17, GREEN, k)
        f.label('WHALERS ARE HERE', 22, 20.5, 76, GREEN, k)
        f.arrow((15, 18.8), (-2.2, 13.4), GREEN, 12, k)
        big(f, 'boat17', 'WRONG SIDE', RED, 170, delay=when(f, 'boat17', .66), y=185)


# --- over the mountains ---------------------------------------------------------------------
TRIO = ('boss', 'coat', 'smock')                                          # Shackleton, Worsley, Crean


def station(p, x=0., t=0., s=1., steam=True, lit=0.):
    """A whaling station: wooden sheds, tall chimneys and a flagpole."""
    with p.at(x, 0, 0, s):
        for a, b, h, tone in ((-46, -24, 12, '#8a4438'), (-22, -4, 16, '#a0513f'), (-2, 20, 11, '#7d6a52'), (22, 40, 14, '#8a4438')):
            p.box(a, 0, b, h, tone, edge=E.INK, ew=.3)
            for q in np.arange(a + 1, b, 1.3):
                p.line([(q, 0), (q, h)], tint(tone, .78), .14)
            p.poly([(a - 1.4, h), ((a + b) / 2, h + 7), (b + 1.4, h)], '#4a5160', edge=E.INK, ew=.3)
            p.poly([(a - 1.4, h), ((a + b) / 2, h + 7), ((a + b) / 2, h + 5.8), (a + .6, h)], '#e9f1f7')
            for q in np.arange(a + 3.5, b - 2, 6):
                p.box(q, h * .42, q + 2.6, h * .42 + 3.2, '#ffd98a' if lit else '#33424e', edge='#efe6d2', ew=.35)
        for q, h in ((-34, 34), (30, 38)):
            p.box(q - 1.6, 12, q + 1.6, h, '#7a4a3c', edge=E.INK, ew=.25)
            p.box(q - 2.0, h - 1.4, q + 2.0, h, '#3b2a24', edge=E.INK, ew=.2)
        for q in (8, 13):                                                # oil tanks
            p.box(q - 2.2, 0, q + 2.2, 7, '#b9bec6', edge=E.INK, ew=.2)


def s_climb(f, i0):
    c, i, t = N, f.i, f.t
    if i == c('climb1'):
        u = f.since(i)
        f.view(mix(0, 2, ss(u / 5)), 7.2, 27, 620)
        outdoors(f, 'gray', ice=False)
        with f.world() as p:
            E.massif(p, -60, 70, 0, 34, 31, ('#7f8994', '#4a525d'), '#e9f1f7', .1, .5)
        beach(f, 'gray')
        with f.world() as p:
            E.stones(p, -11, -8, 0, 2.4, 3)
            E.stones(p, 8, 11, 0, 2.4, 5)
            E.upturned(p, 0, 2.5, 22.5)
            crack(p, [(-3, 5.4), (-2.2, 4.2), (-3.2, 3.0)], 1, .7, 4, '#8a6136')
            crack(p, [(4.5, 5.2), (5.4, 4.0), (4.9, 2.9)], 1, .6, 8, '#8a6136')
            splinters(p, -2.6, 4.2, 9, 1.1, 5)
            splinters(p, 5.1, 4.0, 8, 1.0, 9)
            for n, (x, sit) in enumerate(((-16.5, True), (-20.5, True), (15, False))):
                if sit:
                    p.disc(x, .7, 1.1, '#565d68', edge=E.INK, ew=.1, squash=.7)
                    E.sailor(p, x, 1.3, 5.7, ('wool', 'green')[n], sit=True, leg=(70, -64), leg2=(62, -58), arm=(40, 60), lean=18, nod=26, skin=n, hair=n, face=1)
                else:
                    E.sailor(p, x, .1, 6.0, 'boss', face=-1, arm=(60, 30), arm2=(10, 20))
        snowing(f, 70, .6, 6)
        f.hud('BY SEA', '150 MILES', 'TO THE WHALERS', RED)
        big(f, 'climb1', 'NO MORE BOAT', RED, 145, delay=when(f, 'climb1', .72), y=210)
    elif i == c('climb2'):
        u = f.since(i)
        f.view(0, 24, 9.8, 640)
        outdoors(f, 'dusk', ice=False, stars=.6)
        with f.world() as p:
            p.lamp(54, 46, 40, (.9, .95, 1), .4)
            p.disc(54, 46, 4.4, '#f4f7ff')
            E.massif(p, -96, 104, 0, 62, 12, ('#7d84a6', '#40456a'), '#dfe6f6', .1, .6)
            p.poly([(-110, -60), (-110, 2)] + [(x, 2 + 1.6 * math.sin(x * .05)) for x in np.arange(-110, 111, 5)] + [(110, -60)], '#cfd9ee')
            for n in range(3):
                x = -66 + 5.6 * n + 2.4 * u
                E.sailor(p, x, 1.4 + 1.6 * math.sin(x * .05) + .6, 8.4, TRIO[n], skin=n, hair=n, **E.stride(t, .9, 5, n))
            k = part(f, i, .5, .9)
            q = [(mix(-42, 78, v), 12 + 52 * math.sin(math.pi * v)) for v in np.linspace(0, k, 40)]
            if k > 0:
                p.line(q, '#05080e', 1.9, .7)
                p.line(q, GOLD, 1.1, 1, dash=[3, 2])
        f.bloom(.4, 180)
        big(f, 'climb2', 'STRAIGHT OVER', GOLD, 150, delay=when(f, 'climb2', .5), y=200)
    elif i == c('climb3'):
        u = f.since(i)
        desk(f)
        with f.world() as p:
            paper(p, 0, 16, 1640, 820, -1.5, '#ecdfbd', 0)
            with p.at(10, -14, -1.5, 14.6):
                q = E.smooth([(-52, 18), (-46, 21), (-39, 17), (-33, 20), (-28, 14), (-24, 17), (-18, 15), (-14, 17.5), (-8, 11), (-3, 14), (2, 10), (6, 12.5), (11, 6), (17, 7.5), (22, 1), (29, 1.5), (34, -6), (41, -9), (47, -16),
                              (46, -21), (40, -20), (35, -16), (29, -17), (24, -11.5), (18, -12), (13, -6), (7, -7), (2, -2), (-4, -3.5), (-9, 2), (-15, 1), (-19, 6), (-22, 8.6), (-26, 5), (-32, 9), (-38, 7.5), (-43, 12), (-50, 13), (-52, 18)], 1)
                p.poly(q, '#f8f1da', edge='#3a2f22', ew=.42)
                p.line([(x * 1.0, y) for x, y in q], '#8fb0b8', .9, .35)
                for n in range(0, len(q) - 1, 2):                          # only the coast has been drawn
                    x0, y0 = q[n]
                    m = (-3.0, 2.2)
                    d = math.hypot(m[0] - x0, m[1] - y0)
                    p.line([(x0, y0), (x0 + (m[0] - x0) / d * 1.5, y0 + (m[1] - y0) / d * 1.5)], '#6a5a42', .16)
                for (x, y), tone in ((CAMP_AT, '#a02018'), (STATION, '#1f6a3a')):
                    p.disc(x, y, .9, tone, edge='#2a2118', ew=.2)
        k = part(f, i, .5)
        f.s.text('?', W / 2 + 190, 700, 300 * (.7 + .3 * eo(k)), (.63, .13, .09), k, outline=.03, shadow=False)
        f.label('US', *[v for v in ((CAMP_AT[0] * 14.6 - 30), (CAMP_AT[1] * 14.6 - 6))], 52, WHITE, f.k(i, .1, .3), dy=70)
        f.label('WHALERS', STATION[0] * 14.6 + 30, STATION[1] * 14.6 - 14, 52, GREEN, f.k(i, .3, .3), dy=-34)
        big(f, 'climb3', 'NEVER CROSSED', WHITE, 130, delay=when(f, 'climb3', .2), y=165)
    elif i == c('climb4'):
        u = f.since(i)
        f.view(0, 0, 1, 540)
        f.sky([(-600, '#58647a'), (600, '#8fa0b6')])
        with f.world() as p:
            with p.at(-40, -50, 8):
                sole = E.smooth([(-620, -20), (-600, 130), (-470, 178), (-300, 130), (-140, 112), (60, 168), (300, 196), (500, 140), (600, 10), (560, -130), (380, -196), (140, -168), (-120, -112), (-300, -140), (-470, -178), (-600, -130), (-620, -20)])
                p.poly([(x + 14, y - 20) for x, y in sole], '#0d0f14', .5)
                p.poly(sole, '#3a2a1e', edge=E.INK, ew=10)
                p.poly([(x * .94 - 2, y * .88) for x, y in sole], '#6b4c34', edge='#8a6748', ew=5)
                p.poly([(-590, -30), (-576, 110), (-470, 150), (-330, 118), (-330, -126), (-470, -152), (-576, -116)], '#4a3424', edge=E.INK, ew=6)
                for n in range(40):
                    x, y = sole[n % len(sole)]
                    p.disc(x * .97, y * .94, 5, '#c9a878')
                spots = [(-500, 70), (-500, -70), (-400, 0), (60, 70), (60, -80), (220, 0), (360, 100), (360, -100), (490, 0)]
                for n, (x, y) in enumerate(spots):
                    v = cl((f.since(i, .15) - .22 * n) / .34)
                    if v <= 0:
                        continue
                    s_, turn = mix(2.0, 1, eo(v)), 540 * (1 - eo(v))
                    p.disc(x + 6, y - 9, 34, '#120c08', .5 * v)
                    p.disc(x, y, 31 * s_, p.shade(x - 30, y + 30, x + 30, y - 30, [(0, '#f1f4f8'), (.5, '#9aa4b0'), (1, '#5b636e')]), v, edge=E.INK, ew=5)
                    with p.at(x, y, turn + 30 * n):
                        p.box(-24 * s_, -4.5 * s_, 24 * s_, 4.5 * s_, '#23272f', v)
            a = t * 7
            n = min(8, max(0, int((f.since(i, .15)) / .22)))
            x, y = [( -500, 70), (-500, -70), (-400, 0), (60, 70), (60, -80), (220, 0), (360, 100), (360, -100), (490, 0)][n]
            x, y = E.at(x, y, -40, -50, 8)
            with p.at(x, y, -38):                                            # the screwdriver
                w = 9 + 3 * abs(math.sin(a))
                p.box(-w, 30, w, 210, '#b9c0c8', edge=E.INK, ew=5)
                p.box(-30, 205, 30, 420, '#a8452e', edge=E.INK, ew=6, r=16)
                p.line([(-10 + 16 * math.sin(a), 220), (-10 + 16 * math.sin(a), 405)], '#7c2f1e', 7)
        big(f, 'climb4', 'SCREWS FROM THE BOAT', GOLD, 130, delay=when(f, 'climb4', .2), y=165)
    elif i == c('climb5'):
        u = f.since(i)
        f.view(0, 0, 1, 540)
        f.sky([(-600, '#cfdbe8'), (600, '#eef4f9')])
        for a, b, e, g in R[:80]:
            f.s.dot(a * W, b * H, 4 + 12 * g, (.82, .88, .94), .5)
        with f.world() as p:
            k = part(f, i, .0, .3)
            for n in range(6):                                              # fifty feet of rope
                p.disc(-560, 40, (190 - 22 * n) * k + 1, None, edge=E.INK, ew=22)
                p.disc(-560, 40, (190 - 22 * n) * k + 1, None, edge=('#d6b679', '#bf9c5e')[n % 2], ew=14)
            p.line([(-380, 70), (-330, 110), (-250, 84)], E.INK, 22, k)
            p.line([(-380, 70), (-330, 110), (-250, 84)], '#d6b679', 14, k)
            for n, (x, kk) in enumerate(((90, part(f, i, .56)), (600, part(f, i, .74)))):
                if kk <= 0:
                    continue
                if n == 0:
                    with p.at(x, -90, 0, 34):
                        tent(p, 0, 0, 1)
                else:
                    with p.at(x + 150, -40, 0, 56):
                        E.lying(p, 0, 0, 5.4, bag='#8a6f4e')
                        p.disc(.1, .72, .5, '#cfdbe8')                         # nobody in it
        for n, (x, kk) in enumerate(((90, part(f, i, .62)), (600, part(f, i, .80)))):
            glow(f, (x - 150, -130), (x + 150, 180), RED, 24, kk)
            glow(f, (x - 150, 180), (x + 150, -130), RED, 24, kk)
        f.label('50 FEET OF ROPE', -560, -230, 74, (1, .80, .22), part(f, i, .1), dy=0)
        f.label('NO TENT', 90, -230, 74, RED, part(f, i, .62), dy=0)
        f.label('NO SLEEPING BAG', 600, -230, 74, RED, part(f, i, .80), dy=0)
        big(f, 'climb5', 'THAT IS ALL', WHITE, 140, delay=when(f, 'climb5', .1), y=200)
    elif i in (c('climb6'), c('climb7')):
        u = f.since(c('climb6'))
        go = max(0, f.since(c('climb7')) - when(f, 'climb7', .86))
        if i == c('climb6'):
            f.view(mix(-2, 3, ss(u / 5)), mix(6, 2, ss(u / 4)), mix(15, 13.5, ss(u / 5)), 560)
        else:
            f.view(mix(1, 4, ss(f.since(i) / 4)) + 30 * go * go, 1.6 - 26 * go * go, 34, 560)
        f.sky([(-90, '#0c1630'), (-20, '#182750'), (20, '#2a3764'), (80, '#121a3a'), (200, '#070c20')], .8)
        with f.world() as p:
            E.massif(p, -150, 10, -30, 74, 15, ('#4b5478', '#252b4a'), '#9fb0d6', .15, .5)
            edge_ = [(-90, -6), (-50, -2.4), (-24, -.6), (-8, 0), (.5, .2), (5, -1.6), (16, -11), (34, -29), (70, -66), (130, -128)]
            q = E.smooth(edge_, 2)
            p.poly([(-90, -260)] + q + [(130, -260)], p.shade(-20, 4, 40, -60, [(0, '#dfe8f8'), (.5, '#8ea3cc'), (1, '#33436f')]), edge='#1a2442', ew=.2)
            p.line(q, '#f6faff', .5)
            for a, b, e, g in R[:50]:
                x = -60 + 120 * a
                y = np.interp(x, [v[0] for v in q], [v[1] for v in q]) - 2 - 30 * b
                p.line([(x, y), (x + 3, y - (2 if x > 4 else .3))], '#b9c8e6', .12, .5)
        if i == c('climb6'):
            with f.world() as p:
                for n, x in enumerate((-11.5, -6.2, -1.2)):
                    E.sailor(p, x, -.15 if n else -.3, 6.0, TRIO[(n + 1) % 3], skin=n, hair=n, arm=(20 + 60 * (n == 2), 20), nod=14 if n == 2 else 0)
            f.puffs(-34, -2, 30, 9, 34, 10, '#aab6d6', .5 * f.k(i, .3, 1.2), .05, drift=8, seed=4)
            f.puffs(38, -44, 34, 12, 60, 18, '#5a6896', .5, .04, drift=-6, seed=8)
            f.label('FOG', -26, 11, 92, WHITE, part(f, i, .30))
            f.label('?', 33, -14, 260, GOLD, part(f, i, .66), dy=60)
            f.hud('STUCK AT', '4,500 FEET', 'MAY 19, 1916', RED)
        else:
            s_ = go * go * 46
            with f.world() as p:
                x0 = -1.4 + s_
                y0 = float(np.interp(x0, [v[0] for v in q], [v[1] for v in q]))
                tilt = -46 * ss(go * 1.6)
                with p.at(x0, y0, tilt):
                    for n in range(3):                                         # the coil they sit on
                        p.disc(-2.0 + 2.3 * n, .45, 1.15, '#d6b679', edge=E.INK, ew=.14, squash=.42)
                        p.disc(-2.0 + 2.3 * n, .48, .6, '#8a6a36', edge=E.INK, ew=.10, squash=.36)
                    for n in range(3):
                        x = -2.2 + 2.2 * n
                        E.sailor(p, x, .75, 5.8, TRIO[2 - n], sit=True, leg=(80, -8), leg2=(74, -10), arm=(64, 30), arm2=(58, 30), lean=4 - 14 * ss(go * 2), skin=2 - n, hair=2 - n)
                for a, b, e, g in R[:40]:
                    v = (a + t * 2.2) % 1
                    if go > 0:
                        p.disc(x0 - 3 - 9 * v, y0 + 1 + 5 * b * v + 7 * v, .15 + .4 * e, '#f6faff', .9 * (1 - v))
            f.puffs(-16, 1, 16, 9, 12, 7, '#aab6d6', .4, .05, drift=5, seed=4)
            f.label('ROPE', -8.6, 3.4, 80, GOLD, part(f, i, .36) * (1 - min(1, go * 4)))
            f.arrow((-7.2, 3.0), (-4.6, 1.2), GOLD, 12, part(f, i, .36) * (1 - min(1, go * 4)))
            big(f, 'climb7', 'LET GO', WHITE, 210, delay=when(f, 'climb7', .86), y=240)
    elif i == c('climb8'):
        u = f.since(i)
        f.view(0, 0, 21, 540)
        f.shake(5)
        f.sky([(-30, '#1b2a54'), (30, '#0a1028')], .6)
        with f.world() as p:
            s_ = t * 74
            slope = lambda x: -.72 * x - 2
            p.poly([(-60, slope(-60)), (60, slope(60)), (60, -90), (-60, -90)], p.shade(0, 0, -24, -34, [(0, '#e6eefb'), (1, '#5c70a4')]))
            p.line([(-60, slope(-60)), (60, slope(60))], '#ffffff', .5)
            for a, b, e, g in R[:80]:                                          # the slope rushes past
                x = -56 + (a * 112 - s_ * .8) % 112
                y = slope(x) - 1.2 - 26 * b
                l = 5 + 8 * g
                p.line([(x, y), (x - l, y + .72 * l)], '#ffffff' if e > .4 else '#8fa3d0', .18 + .2 * e, .7)
            with p.at(-1.5, slope(-1.5) + .15 + .25 * abs(math.sin(t * 15)), -35.8):
                for n in range(3):
                    p.disc(-2.4 + 2.5 * n, .45, 1.15, '#d6b679', edge=E.INK, ew=.14, squash=.42)
                    E.sailor(p, -2.6 + 2.4 * n, .75, 6.2, TRIO[2 - n], sit=True, leg=(84, -6), leg2=(76, -8), arm=((150 if n == 2 else 64) + 10 * math.sin(t * 13 + n), 10), arm2=((140 if n == 0 else 58), 20), lean=-14, skin=2 - n, hair=2 - n, scarf=('#a8452e', '#3c6a8a', '#c9a24a')[n])
            for a, b, e, g in R[:140]:                                         # snow flying up behind them
                v = (a + t * 1.9) % 1
                x = -4.5 - 15 * v * (.5 + b)
                p.disc(x, slope(x) + .6 + 9 * v * (1 - v) * (1 + e) * 1.3, .2 + .75 * g, '#ffffff', .9 * (1 - v))
        f.hud('DOWN', f'{int(900 * cl(f.since(i, .05) / (f.q[i][1] - f.q[i][0])))} FEET', 'IN ABOUT 3 MINUTES')
    elif i == c('climb9'):
        u = f.since(i)
        f.view(0, 5.5, 32, 620)
        f.sky([(-20, '#1b2a54'), (0, '#33437a'), (14, '#1b274f'), (60, '#090f26')], .9)
        with f.world() as p:
            E.massif(p, -70, 60, 0, 44, 19, ('#4b5478', '#252b4a'), '#b9c8e8', .1, .62)
            p.disc(20, 18, 2.2, '#f4f7ff')
            p.lamp(20, 18, 16, (.8, .88, 1), .5)
            hill = lambda x: 1.0 + 3.0 * math.exp(-((x + 1) / 7.5) ** 2)
            k = eo(u / .8)
            for n, x in enumerate((-5.4, -.4, 4.8)):
                E.sailor(p, x, hill(x) - mix(6.2, 1.9, k), 6.2, TRIO[n], arm=(mix(20, 128 + 12 * math.sin(t * 6 + n), k), 16), arm2=(mix(10, 120 - 12 * math.sin(t * 6 + n), k), 14), skin=n, hair=n, scarf=('#a8452e', '#3c6a8a', '#c9a24a')[2 - n])
            p.poly([(-40, -20)] + [(x, hill(x)) for x in np.linspace(-40, 40, 90)] + [(40, -20)], p.shade(0, 4, 0, -7, [(0, '#f6faff'), (1, '#7d93c4')]), edge='#33437a', ew=.10)
            for n in range(9):
                E.chunk(p, -15 + 3.8 * n + math.sin(n * 5), hill(-15 + 3.8 * n) - .1, 1.0 + .6 * (n % 3), .7, n * 31, n + 60, 1, .5)
        for n in range(4):
            f.burst(-6 + 4 * n, 3.0, f.q[i][0] - .05 + .05 * n, 46, 17, '#ffffff', .30, .85, seed=n)
        f.bloom(.35, 185)
        big(f, 'climb9', 'ALIVE', GREEN, 200, delay=when(f, 'climb9', .5), y=230)
    elif i == c('climb10'):
        u = f.since(i)
        f.view(8, 26, mix(9.6, 10.4, ss(u / 4)), 640)
        f.sky(E.water(f, .2) + [(0, '#f0c9a0'), (20, '#d6a998'), (70, '#8a95b4'), (200, '#4c6790')])
        with f.world() as p:
            E.massif(p, -110, 130, -2, 74, 27, ('#8f8fa4', '#535872'), '#f3ece8', .05, .6)
            p.poly([(-120, -3)] + [(x, 3.4 + 1.3 * math.sin(x * .07)) for x in np.arange(-120, 71, 5)] + [(74, -1), (74, -40), (-120, -40)], '#d5dce6', edge='#5d6b7c', ew=.25)
            with p.at(2, 3.4):
                station(p, 0, t, .92, lit=1)
            p.box(70, 1.2, 96, 2.0, '#8b5a2e', edge=E.INK, ew=.2)                  # the jetty
            for q in (74, 82, 90):
                p.line([(q, 1.4), (q, -7)], '#5b3c20', .9)
        for n, (x, y) in enumerate(((-29, 35), (30, 39))):
            f.puffs(x, y, 12, 20, 2, 4, '#5a5560', .35, .2, drift=14, seed=n)
        on = f.since(i, when(f, 'climb10', .55))
        if on > 0:
            f.puffs(-11, 27, 34, 16, 3, 3.4, '#ffffff', .8, 1.1, drift=8, seed=7)
            with f.world() as p:
                for n in range(4):
                    v = (on * .8 + n / 4) % 1
                    p.disc(-11, 28, 42 * v, None, .8 * (1 - v), edge='#ffffff', ew=.8)
        waves(f, .5, light='low', x0=74)
        f.bloom(.35, 190)
        f.hud('MAY 20, 1916', '7:00 AM', 'STROMNESS')
        f.label('STEAM WHISTLE', -11, 46, 84, GOLD, part(f, i, .6))
    elif i == c('climb11'):
        u = f.since(i)
        f.view(mix(0, 1, ss(u / 3)), 7.0, 38, 620)
        f.sky([(-20, '#c9d3e2'), (0, '#f0c9a0'), (10, '#d6a998'), (40, '#7c88ac')])
        with f.world() as p:
            E.massif(p, -50, 60, -6, 28, 33, ('#8f8fa4', '#535872'), '#f3ece8', .0, .7)
            p.poly([(-40, -20)] + [(x, .6 + .5 * math.sin(x * .25)) for x in np.linspace(-40, 40, 60)] + [(40, -20)], p.shade(0, 1, 0, -6, [(0, '#f4f6fb'), (1, '#9fb0cc')]), edge='#5d6b8c', ew=.10)
            for n, x in enumerate((-10.5, -5.2, .4)):
                E.sailor(p, x, .5 + .5 * math.sin(x * .25), 6.1, TRIO[(n + 1) % 3], arm=((132, 42) if n == 2 else (20, 20)), arm2=(-8, 16), skin=(n + 1) % 3, hair=(n + 1) % 3, nod=-4)
            for n in range(4):
                v = (t * .55 + n / 4) % 1
                q = [(22 - 25 * v * math.cos(a), 5 + 25 * v * math.sin(a)) for a in np.linspace(-.35, .42, 14)]
                p.line(q, '#ffffff', .32, .9 * (1 - v))
        f.hud('FIRST SOUND OF OTHERS IN', f'{int(17 * eo(f.since(i, .2) / 1.6))} MONTHS', 'SINCE DECEMBER 1914')
    elif i == c('climb12'):
        u = f.since(i)
        f.view(mix(0, 3, ss(u / 5)), 6.2, 27, 620)
        f.sky([(-20, '#8c98a8'), (0, '#e2d3c4'), (20, '#a9b4c6'), (60, '#6f86a4')])
        with f.world() as p:
            E.massif(p, -60, 70, 0, 36, 27, ('#8f949f', '#565d6a'), '#eef3f7', .0, .6)
            with p.at(12, 0):
                station(p, 0, t, .82, lit=0)
            p.poly([(-60, -30), (-60, .2)] + [(x, .2 + .1 * math.sin(x)) for x in np.arange(-60, 61, 1.5)] + [(60, -30)], p.shade(0, 0, 0, -5, [(0, '#b5b0a6'), (1, '#5d5a55')]), edge='#3a3834', ew=.10)
            for a, b, e, g in R[:80]:
                p.disc(-50 + 100 * a, -.4 - 6 * b, .14 + .2 * g, '#8a857c', squash=.6)
            for n in range(3):
                x = -27 + 4.6 * n + 1.3 * u
                E.sailor(p, x, .1, 6.1, ('grime2', 'grime', 'grime2')[n], skin=n, hair=n, lean=8, **E.stride(t, .7, 4, n))
            for n in range(2):
                x = 4 + 3.6 * n + 6.6 * max(0, u - 1.9)
                run = u > 1.9
                E.sailor(p, x, .1, 4.4 - .3 * n, 'boy', face=1 if run else -1, beard=False, skin=n, hair=2 + n, lean=14 if run else 0, **(E.stride(t, 1.2, 11, n) if run else dict(arm=(10, 10))))
        f.hud('THE CROSSING', '36 HOURS', 'WITHOUT A REAL STOP')
        f.label('!', 5.8, 7.4, 150, RED, ss((u - 1.3) / .2) * (1 - ss((u - 2.6) / .3)))
    elif i in (c('climb13'), c('climb14')):
        u = f.since(c('climb13'))
        f.view(*(f.track([(c('climb13'), (0, 5.2, 50)), (c('climb14'), (-2.2, 6.4, 74))], 1.2)), 600)
        f.sky([(-20, '#7c8796'), (40, '#a9b4c6')])
        k = ss((u - .2) / .8)
        with f.world() as p:
            p.box(-30, 0, 30, 16, '#8a4438')
            for x in np.arange(-30, 30, 1.25):
                p.line([(x, 0), (x, 16)], '#6b3329', .10)
            p.box(-30, -8, 30, 0, p.shade(0, 0, 0, -6, [(0, '#b5b0a6'), (1, '#5d5a55')]), edge=E.INK, ew=.1)
            p.box(-.4, .0, 7.4, .8, '#8f959d', edge=E.INK, ew=.10)
            p.box(.2, .8, 6.8, 11.2, '#efe6d2', edge=E.INK, ew=.14)
            p.box(.8, .8, 6.2, 10.6, '#3a2a1c', edge=E.INK, ew=.10)
            p.lamp(3.6, 7, 8.5, (1, .8, .46), .85 * k)
            E.sailor(p, 3.7, .85, 6.0, 'suit', face=-1, beard=False, hat='none', hair=1, skin=2, arm=(14, 20) if i == c('climb13') else (40, 70), arm2=(-8, 14))
            w = mix(5.4, 1.1, k)
            p.poly([(6.2, .8), (6.2 - w, .8 - .25 * (1 - k)), (6.2 - w, 10.6 + .2 * (1 - k)), (6.2, 10.6)], '#33503f', edge=E.INK, ew=.12)
            p.disc(6.2 - w + .4, 5.2, .16, '#d8ae52', edge=E.INK, ew=.04)
            p.box(10.5, 4.6, 16, 9.6, '#efe6d2', edge=E.INK, ew=.14)
            p.box(11, 5.1, 15.5, 9.1, '#33424e', edge=E.INK, ew=.10)
            p.line([(13.25, 5.1), (13.25, 9.1)], '#efe6d2', .24)
            for n, x in enumerate((-4.6, -9.0, -13.2)):
                a = 46 + 10 * math.sin(t * 3) if n == 0 and i == c('climb14') else 12
                E.sailor(p, x, 0, 6.2 - .2 * n, ('grime2', 'grime', 'grime2')[n], skin=(0, 1, 2)[n], hair=(0, 1, 2)[n], arm=(a, 40 if a > 20 else 16), arm2=(-9, 14), lean=4)
        f.bloom(.35, 180)
        if i == c('climb13'):
            f.label('?', 3.6, 12.4, 190, GOLD, part(f, i, .55), dy=10)
        elif not f.clean:
            a = part(f, i, .30)
            f.s.pill(110, 110, 900, 190, (.98, .96, .90), .96 * a, 40)
            f.s.poly([(560, 296), (640, 296), (650, 350)], (.98, .96, .90), .96 * a)
            f.s.text('"When was the war over?"', 560, 230, 76, (.14, .12, .10), a, 'Fira Sans SemiBold', outline=0, shadow=False, fit=830)
    else:
        u = f.since(i)
        f.view(0, 18, 11, 640)
        f.sky([(-60, '#050506'), (0, '#5a1f16'), (14, '#3a1a20'), (50, '#15101c'), (120, '#08070e')], .3)
        r = np.random.default_rng(6).random((60, 4))
        with f.world() as p:
            for n in range(7):                                                   # flashes far behind the horizon
                v = (t * (.5 + .13 * n) + n * .37) % 1
                if v < .28:
                    p.lamp(-76 + 25 * n, 3, 30, (1, .62, .28), .9 * (1 - v / .28))
            p.poly([(-100, -40), (-100, 3)] + [(-96 + 4 * k, 2 + 2.6 * r[k][0]) for k in range(50)] + [(106, -40)], '#0c0a0e')
            for k in range(14):                                                  # dead trees and wire
                x, h = -84 + 12.6 * k + 5 * r[k][1], 7 + 13 * r[k][2]
                p.line([(x, 1), (x + 1.4 * (r[k][3] - .5) * 3, h)], '#0c0a0e', .9)
                p.line([(x, h * .6), (x + 3.4, h * .78)], '#0c0a0e', .5)
            for k in range(16):
                x = -90 + 12 * k
                p.line([(x, 0), (x + 1, 6.4)], '#0c0a0e', .5)
                p.line([(x + 1, 5.6), (x + 7, 4.0), (x + 13, 5.6)], '#0c0a0e', .22)
        f.puffs(-30, 6, 20, 40, 180, 16, '#2a1c1c', .4, .08, drift=18, seed=2)
        f.bloom(.5, 160)
        big(f, 'climb15', 'THE WAR IS NOT OVER', RED, 150, 'MAY 1916', delay=.15, y=250)


# --- the hut, and the ship that came ------------------------------------------------------------
def hut(f, cut=True, lit=1.):
    """Two lifeboats side by side, keel up, on walls of stone four feet high. We look at them from the long side."""
    t = f.t
    with f.world() as p:
        if cut:
            p.box(-11.2, 0, 11.2, 4.4, p.shade(0, 4.4, 0, 0, [(0, '#4a3626'), (1, '#20160f')]))
            for x in np.arange(-10.5, 11, 1.5):
                p.line([(x, 0), (x, 4.2)], '#2a1c12', .10, .6)
        E.stones(p, -12.6, -9.4, 0, 4.0, 3)
        E.stones(p, 9.4, 12.6, 0, 4.0, 5)
        E.upturned(p, 0, 4.0, 24, cut)
        if not cut:
            p.poly([(-9.6, 4.0), (9.6, 4.0), (9.9, 0), (-9.9, 0)], '#b5a67f', edge=E.INK, ew=.14)          # tent cloth
            for x in np.arange(-8.4, 9, 2.1):
                p.line([(x, 4), (x + .2 * math.sin(t * 2 + x), 0)], '#8f7d56', .10)
            p.box(-1.1, 0, 1.1, 2.6, '#2a1c12', edge=E.INK, ew=.10)
        p.box(5.8, 6.0, 6.5, 9.4, '#4c5059', edge=E.INK, ew=.10)
        for k in range(5):
            E.stones(p, -8 + 3.6 * k, -6.6 + 3.6 * k, 7.1 - .04 * abs(k - 2), 7.7 - .04 * abs(k - 2), 7 + k, .7) if not cut else None


def oil_stove(p, x, y, t, lit=1.):
    p.box(x - .75, y, x + .75, y + 1.5, p.shade(x - .75, 0, x + .75, 0, [(0, '#2a2d34'), (.35, '#6a707b'), (1, '#1b1d22')]), edge=E.INK, ew=.08)
    p.box(x - .4, y + .35, x + .4, y + .95, '#ff8a2a', edge=E.INK, ew=.05)
    p.lamp(x, y + .8, 7.5 + .3 * math.sin(t * 13), (1, .58, .20), .62 * lit)


def yelcho(p, x, y=0., s=1., t=0.):
    """A small steamer, 120 feet long."""
    with p.at(x, y, .5 * math.sin(t * 1.2), s):
        for m, h in ((-26, 46), (34, 48)):
            p.line([(m, 6), (m, h)], E.INK, 1.1)
            p.line([(m, 6), (m, h)], '#b98a54', .75)
            p.line([(m, h - 2), (m + 22 * (1 if m < 0 else -1), 9)], '#2c2a2e', .18)
            p.line([(m, h - 2), (m - 24 * (1 if m < 0 else -1), 9)], '#2c2a2e', .18)
        p.line([(-26, 45), (34, 47)], '#2c2a2e', .16)
        p.box(-20, 7, 12, 14, '#efe9da', edge=E.INK, ew=.3)
        p.box(-4, 14, 10, 20, '#a8733f', edge=E.INK, ew=.3)
        for q in (-1.5, 2.5, 6.5):
            p.box(q, 15.6, q + 2.6, 18.6, '#33424e', edge=E.INK, ew=.16)
        p.box(-5.4, 20, 11.4, 21, '#d9d2c2', edge=E.INK, ew=.2)
        p.box(-15, 14, -9.6, 32, p.shade(-15, 0, -9.6, 0, [(0, '#8a6a2c'), (.35, '#e0b04a'), (1, '#7a5a20')]), edge=E.INK, ew=.3)
        p.box(-15.3, 28.5, -9.3, 32, '#1b1d22', edge=E.INK, ew=.2)
        for q in (-17, -12, -7):
            p.disc(q, 10.6, .9, '#ffd98a', edge=E.INK, ew=.2)
        p.poly(E.smooth([(-60, 10), (-58, 3), (-52, -5), (-40, -8), (48, -8), (55, 0), (61, 12), (40, 7.6), (0, 6.4), (-40, 7.6), (-60, 10)], 1), p.shade(0, 10, 0, -8, [(0, '#2b323c'), (.55, '#1a1f27'), (.57, '#7a2f24'), (1, '#45190f')]), edge=E.INK, ew=.4)
        p.line([(-59, 9.0), (-40, 6.8), (0, 5.6), (40, 6.8), (60, 11)], '#e9e2cf', .4)
        p.line([(-58, 10), (-58, 19)], '#b98a54', .3)                                 # flag of Chile
        w = .5 * math.sin(t * 4)
        p.poly([(-58, 19), (-67, 19 + w), (-67, 16 + w), (-58, 16)], '#f2efe6', edge=E.INK, ew=.1)
        p.poly([(-58, 16), (-67, 16 + w), (-67, 13 + w), (-58, 13)], '#c8322a', edge=E.INK, ew=.1)
        p.poly([(-58, 19), (-61.2, 19 + w * .3), (-61.2, 16 + w * .3), (-58, 16)], '#24479a')
        star(p, -59.6, 17.5 + w * .15, 1.0, '#ffffff')


def star(p, x, y, r, tone='#ffffff', a=1., edge=None, ew=.1):
    q = []
    for k in range(10):
        an, s_ = math.pi / 2 + k * math.pi / 5, r if k % 2 == 0 else r * .40
        q.append((x + s_ * math.cos(an), y + s_ * math.sin(an)))
    p.poly(q, tone, a, edge=edge, ew=ew)


def s_wait(f, i0):
    c, i, t = N, f.i, f.t
    if i == c('wait1'):
        u = f.since(i)
        f.view(mix(-3, 2, ss(u / 4)), 9.0, mix(21, 23, ss(u / 4)), 620)
        outdoors(f, 'dusk', ice=False)
        island(f, 'dusk', 4, .36)
        beach(f, 'dusk')
        hut(f, False)
        with f.world() as p:
            E.sailor(p, 17, .1, 5.8, 'grime', face=-1, arm=(40, 60), arm2=(30, 60), skin=1)
            E.sailor(p, -19, .1, 5.8, 'grime2', arm=(20, 20), skin=2, hair=1)
            for n, x in enumerate((-30, -27, -24.4, 26, 29.5)):
                E.penguin(p, x, .1, 2.5, t + n, 1 if n < 3 else -1)
            p.lamp(0, 1.4, 6, (1, .66, .3), .6)
        f.puffs(6.1, 9.6, 14, 12, 1, 1.3, '#2a2830', .5, .25, drift=8, seed=4)
        f.bloom(.4, 180)
        snowing(f, 160, .75, 12)
        f.hud('IN THIS HUT', '22 MEN', 'MADE OF 2 BOATS')
    elif i in (c('wait2'), c('wait3')):
        u = f.since(c('wait2'))
        f.view(*f.track([(c('wait2'), (2.8, 3.6, 52)), (c('wait3'), (-2.6, 2.4, 96))], 1.4), 560)
        outdoors(f, 'night', ice=False)
        beach(f, 'night')
        hut(f, True)
        with f.world() as p:
            for n, x in enumerate((-4.8, 1.0, 6.9)):                             # some sleep up in the boat
                E.lying(p, x + 1.6, 4.55, 4.9, face=1, bag=('#8a6f4e', '#7b6446', '#9a7d58')[n], skin=n, hair=n, breath=.05 * math.sin(t * 1.5 + n))
            for x in (-7.2, -1.2, 4.8):
                p.box(x - 1.6, 4.3, x + 5.0, 4.5, '#8a5f34', edge=E.INK, ew=.05)
            oil_stove(p, 6.6, 0, t, .9)
            for n, (x, face) in enumerate(((-8.4, 1), (4.4, 1), (8.6, -1))):
                E.crate(p, x - .9, 0, 1.8, 1.0, n + 20)
                E.sailor(p, x, .95, 4.8, ('grime2', 'grime', 'tan')[n], sit=True, leg=(84, -84), leg2=(74, -72), arm=(46, 60), arm2=(36, 60), lean=16, nod=20, face=face, skin=n, hair=n)
            E.lying(p, 1.1, .05, 4.9, face=1, bag='#9a7d58', skin=1, hair=2, breath=.05 * math.sin(t * 1.5))      # the patient
            a = 8 * math.sin(t * 2.4)
            for n, (x, face) in enumerate(((-6.0, 1), (-1.8, -1))):                   # two doctors on their knees
                E.sailor(p, x, .05, 5.0, ('wool', 'green')[n], leg=(84, -88), leg2=(10, -98), arm=(58 + a * (n == 0), 30), arm2=(44, 40), lean=26, nod=26, face=face, skin=n, hair=n + 1, hat='none' if n else '')
            lantern(p, -5.9, 4.0 - .9, .7, 4.5, .5)
        f.puffs(6.1, 9.6, 14, 12, 1, 1.3, '#2a2830', .5, .25, drift=8, seed=4)
        f.bloom(.4, 175)
        if i == c('wait2'):
            k = part(f, i, .62, .4)
            span(f, (14.4, .1), (14.4, 4.3), '', GOLD, k, w=11)
            f.label('4 1/2 FEET', 15.0, 2.0, 74, GOLD, k, 'l')
            big(f, 'wait2', 'TOO LOW TO STAND', WHITE, 135, delay=when(f, 'wait2', .62), y=180)
        else:
            f.label('THE STOWAWAY', .4, 2.1, 62, WHITE, part(f, i, .5), dx=60)
    elif i == c('wait4'):
        u = f.since(i)
        d = (u * .9) % 1                                                           # mornings come and go
        f.view(mix(0, 3, ss(u / 6)), 7.4, 28, 620)
        outdoors(f, 'low', ice=False)
        island(f, 'low', -16, .3)
        beach(f, 'low')
        with f.world() as p:
            p.lamp(24, 3 + 5 * d, 26, (1, .82, .5), .6)
            p.c.save()
            p.c.translate(-13, 0)
            E.stones(p, -12.6, -9.4, 0, 4.0, 3)
            E.stones(p, 9.4, 12.6, 0, 4.0, 5)
            E.upturned(p, 0, 4.0, 24)
            p.poly([(-9.6, 4.0), (9.6, 4.0), (9.9, 0), (-9.9, 0)], '#b5a67f', edge=E.INK, ew=.14)
            p.box(-1.1, 0, 1.1, 2.6, '#2a1c12', edge=E.INK, ew=.10)
            p.c.restore()
            E.sailor(p, 2.0, .1, 6.2, 'coat', face=-1, arm=(104, 30), arm2=(40, 90), skin=0, hair=3)          # Frank Wild
            for n, x in enumerate((8.2, 12.6, 17.0)):
                E.sailor(p, x, .1, 5.8, ('grime', 'wool', 'smock')[n], face=(-1, 1, 1)[n], arm=(60 + 8 * math.sin(t * 3 + n), 30), arm2=(54, 30), lean=14, nod=10, skin=n, hair=n)
                s_ = (-1, 1, 1)[n]
                p.disc(x + s_ * 2.6, 2.4, .95, '#8a6f4e', edge=E.INK, ew=.12)                                    # a rolled sleeping bag
                p.disc(x + s_ * 2.6, 2.4, .5, None, edge='#5d4a32', ew=.14)
                p.disc(x + s_ * 2.6, 2.4, .2, '#5d4a32')
        f.veil('#0a1230', .55 * max(0, 1 - 5 * d if u > 1 else 0, (d - .82) / .18))
        f.bloom(.35, 185)
        f.hud('DAY', str(1 + int(127 * cl(f.since(i, .1) / (f.q[i][1] - f.q[i][0])))), 'OF WAITING')
        if not f.clean:
            a = part(f, i, .40)
            f.s.pill(150, 170, 1000, 170, (.98, .96, .90), .96 * a, 40)
            f.s.poly([(880, 336), (960, 336), (985, 392)], (.98, .96, .90), .96 * a)
            f.s.text('"The Boss may come today."', 650, 282, 78, (.14, .12, .10), a, 'Fira Sans SemiBold', outline=0, shadow=False, fit=930)
    elif i == c('wait5'):
        q = E.polar(*E.PLACE['elephant'])
        chart(f, q[0] + 2.0, q[1] + 3.9, mix(50, 52, f.k(i, 0, 4)))
        r = np.random.default_rng(8).random((150, 4))
        with f.world() as p:                                                          # the winter ice around the island
            for a, b, e, g in r:
                an, d = a * 6.283, .7 + 3.1 * b ** .7
                s_ = .16 + .34 * e
                with p.at(q[0] + d * math.cos(an) * 1.5, q[1] - .9 + d * math.sin(an) * .82, 360 * g):
                    p.poly([(-s_, -s_ * .5), (-s_ * .2, s_ * .8), (s_, s_ * .5), (s_ * .6, -s_ * .7)], '#e6f2f9', .9, edge='#7fa9c2', ew=.03)
        pin(f, 'elephant', '22 MEN', GOLD, 1, 62, dy=-30, pulse=False)
        for n, (src, stop, share) in enumerate((((-36.7, -54.2), (-49.8, -59.9), .30), ((-57.6, -51.8), (-55.6, -58.6), .60), ((-68.6, -53.6), (-60.5, -58.4), .80))):
            k = part(f, i, share, .7)
            e = route(f, [E.polar(*src), E.polar(*stop)], k, WHITE, 11)
            if k > .97:
                glow(f, (e[0] - .4, e[1] - .4), (e[0] + .4, e[1] + .4), RED, 16, 1)
                glow(f, (e[0] - .4, e[1] + .4), (e[0] + .4, e[1] - .4), RED, 16, 1)
            a = E.polar(*src)
            f.label(str(n + 1), *a, 92, WHITE, min(1, k * 4), dy=-22)
        big(f, 'wait5', 'STOPPED. 3 TIMES.', RED, 130, delay=when(f, 'wait5', .84), y=160)
    elif i == c('wait6'):
        u = f.since(i)
        f.view(mix(-6, 4, ss(u / 4)), 15, 11.6, 620)
        outdoors(f, 'day', ice=False)
        E.rollers(f, 1.2, 46, .05, 1., front=False, foam=.6)
        f.puffs(-12 + 2 * u, 34, 16, 26, 3, 5, '#3f444d', .5, .25, drift=-44, seed=2)
        with f.world() as p:
            yelcho(p, 2 * u - 3, .4 + .5 * math.sin(t * 1.3), 1, t)
        waves(f, 1.2)
        k1, k2 = part(f, i, .68), part(f, i, .86)
        f.label('NO RADIO', -44, 40, 92, RED, k1)
        f.label('NO HEAT', 48, 40, 92, RED, k2)
        big(f, 'wait6', 'YELCHO', WHITE, 160, delay=.3, y=190)
    elif i == c('wait7'):
        u = f.since(i)
        f.view(mix(2, 10, ss(u / 3)), 13, 12.4, 620)
        outdoors(f, 'gray')
        E.rollers(f, .6, 40, .15, .95, front=False, foam=0)
        f.puffs(-34, 34, 14, 22, 3, 5, '#3f444d', .45, .25, drift=-20, seed=2)
        with f.world() as p:
            yelcho(p, -26 + 1.4 * u, .2, 1, t)
        sheet(f, 52, 400, 'gray', deep=8, top=2.2)
        heap(f, 62, 1, 30, 10, 'gray', 8, 5)
        heap(f, 92, 1, 40, 14, 'gray', 5, 6)
        waves(f, .7, light='gray', x1=52)
        x, y = f.px(51, 31)
        k = part(f, i, .45, .25)                                                       # a stop sign
        if k > 0 and not f.clean:
            f.s.dot(x, y, 128 * eo(k), (.97, .97, .97), k)
            f.s.dot(x, y, 116 * eo(k), (.80, .13, .10), k)
            f.s.text('NO ICE', x, y + 26, 74 * eo(k), WHITE, k, outline=0, shadow=False)
    elif i == c('wait8'):
        u = f.since(i)
        f.view(mix(6, 12, ss(u / 4)), 13, 14.5, 640)
        outdoors(f, 'gray', ice=False)
        E.rollers(f, .7, 40, .15, .97, front=False, foam=0)
        x = mix(70, 53, ss(u / 4.5))
        f.puffs(x + 4.4, 12.4, 12, 11, 2, 2.4, '#3f444d', .5, .25, drift=10, seed=2)
        with f.world() as p:
            with p.at(x, .2, 0, .36, sx=-.36):
                yelcho(p, 0, 0, 1, t)
        drifting(f, .8, 'gray', n=16, seed=6, size=5, x0=12, x1=46)
        waves(f, .5, light='gray')
        beach(f, 'gray', 5.4, x1=-9)
        with f.world() as p:
            k = part(f, i, .55)
            for n, xx in enumerate((-33, -27, -19.5, -14)):
                E.sailor(p, xx, 5.6, 6.2, ('grime', 'coat', 'grime2', 'smock')[n], arm=((mix(14, 96, k), 4) if n == 3 else (mix(14, 130 + 14 * math.sin(t * 8 + n), k), 10)), skin=n, hair=n)
        f.puffs(40, 1, 16, 7, 120, 16, '#d5dde3', .35, .04, drift=-14, seed=6)
        f.hud('AUGUST 30', '1916')
        k = part(f, i, .72)
        f.label('A SHIP', 50, 25.5, 110, GOLD, k)
        f.arrow((50, 24.6), (50, 18.6), GOLD, 15, k)
    elif i == c('wait9'):
        u = f.since(i)
        f.view(mix(0, 3, ss(u / 3)), 6.0, 37, 620)
        outdoors(f, 'gray', ice=False)
        f.puffs(-50, 10, 12, 10, 120, 16, '#d5dde3', .4, .04, drift=14, seed=6)
        with f.world() as p:
            with p.at(-20, 1, 0, .34):
                yelcho(p, 0, 0, 1, t)
        E.rollers(f, .8, 30, .15, .97, front=False, foam=.5)
        y, a = E.swell(2, t, .7, 30)
        with f.world() as p:
            x = -1 + 1.0 * u
            with p.at(x, y, a * .5, 1.06):
                E.sailor(p, 5.6, 1.5, 6.2, 'boss', arm=(128, 62), arm2=(120, 70), lean=4, skin=0, hair=0)        # hands around his mouth
            E.rowing(p, x, y, t, 4, 1.06, turn=a * .5, seed=2, steer=True)
        drifting(f, 1.2, 'gray', n=7, seed=3, size=2.2)
        E.rollers(f, .7, 30, .15, .97, back=False, foam=.5)
        if not f.clean:
            a = part(f, i, .52)
            f.s.pill(1080, 150, 700, 180, (.98, .96, .90), .96 * a, 40)
            f.s.poly([(1290, 324), (1380, 324), (1300, 392)], (.98, .96, .90), .96 * a)
            f.s.text('"Are you all well?"', 1430, 266, 80, (.14, .12, .10), a, 'Fira Sans SemiBold', outline=0, shadow=False, fit=620)
    elif i == c('wait10'):
        u = f.since(i)
        f.view(mix(-2, 2, ss(u / 3)), 6.0, 26, 620)
        outdoors(f, 'low', ice=False)
        island(f, 'low', 0, .34)
        beach(f, 'low')
        with f.world() as p:
            p.lamp(-30, 6, 40, (1, .82, .5), .5)
            wear = ('grime', 'wool', 'grime2', 'smock', 'tan', 'green', 'coat')
            for n in range(22):
                back = n % 2
                x = -31 + 2.95 * n
                w = 140 + 18 * math.sin(t * 9 + n * 1.7)
                j = .5 * abs(math.sin(t * 7 + n * 2))
                E.sailor(p, x, .5 * back + j * (n % 3 == 0), 5.9 - .25 * (n % 3), wear[(n * 3) % 7], arm=(w, 8), arm2=(w - 20, 10), skin=n % 4, hair=(n * 3) % 4, face=1 if n % 4 else -1)
        f.bloom(.35, 185)
        snowing(f, 50, .6, 4)
        big(f, 'wait10', '"ALL WELL, BOSS"', GREEN, 160, delay=when(f, 'wait10', .3), y=210)
    else:
        f.sky([(-600, '#0a2a26'), (600, '#12423a')])
        f.view(0, 0, 1)
        for a, b, e, g in R[:60]:
            f.s.dot(a * W, b * H, 2 + 2 * g, (.7, 1, .85), .25)
        figures(f, 22, 11, 260, 600, 140, 290, 245, lambda n: GREEN if f.since(i) - when(f, 'wait11', .45) > .045 * n else (.22, .42, .37), lambda n: cl((f.since(i, -.25) - .008 * n) / .2))
        f.hud('RESCUED AFTER', f'{int(128 * eo(f.since(i, .1) / 1.4))} DAYS', colour=GOLD)
        big(f, 'wait11', '22 OUT OF 22', GREEN, 170, delay=when(f, 'wait11', .72), y=215)


# --- what is left out, and what was found ----------------------------------------------------
DEPOTS = [(168.5, -79.0), (169.5, -80.0), (170, -81.0), (170.5, -82.0), (171, -83.0), (171.5, -83.6)]


def cross(p, x, y, s=1., turn=0.):
    with p.at(x, y, turn, s):
        for w, tone in ((.62, E.INK), (.42, '#8b5a2e')):
            p.line([(0, 0), (0, 7.2)], tone, w)
            p.line([(-2.0, 5.2), (2.0, 5.2)], tone, w)


def s_truth(f, i0):
    c, i, t = N, f.i, f.t
    if i == c('truth1'):
        u = f.since(i)
        desk(f)
        k = part(f, i, .45, .5)
        with f.world() as p:
            with p.at(0, -6, -1):
                p.box(-800 + 16, -372 - 18, 800 + 16, 372 - 18, '#0b0704', .4)
                p.box(-800, -372, 800, 372, '#5a2f1c', edge=E.INK, ew=7, r=18)
                p.box(-770, -346, -6, 346, p.shade(-770, 0, -6, 0, [(0, '#efe4c8'), (.9, '#e6d8b6'), (1, '#b9a67c')]), edge='#8a7448', ew=3)
                p.box(6, -346, 770, 346, p.shade(6, 0, 770, 0, [(0, '#b9a67c'), (.1, '#e6d8b6'), (1, '#efe4c8')]), edge='#8a7448', ew=3)
                with p.at(-392, -60, 0, 3.55):                                        # the picture everybody knows
                    p.box(-94, -36, 96, 104, '#a9c6d6', edge='#3a3226', ew=1.1)
                    p.poly([(-94, -36), (-94, -2), (-60, 6), (-20, -2), (30, 4), (96, 0), (96, -36)], '#eef5fa')
                    with p.at(-4, 6, -9):
                        p.poly([(x, max(y, -4)) for x, y in E.hull()], '#26282e', edge=E.INK, ew=1)
                        for x, h in E.MASTS:
                            p.line([(x, 8), (x, h)], '#5a3d26', 1.7)
                        p.line([(66, 12), (96, 21)], '#5a3d26', 1.5)
                for n in range(3):
                    p.line([(-690, -236 - 30 * n), (-120 - 120 * (n == 2), -236 - 30 * n)], '#6a5a42', 5, .7)
                for n in range(11):
                    p.line([(80, 290 - 56 * n), (700 - 160 * (n % 4 == 3), 290 - 56 * n)], '#6a5a42', 6, .7)
                r = np.random.default_rng(3).random(40)
                tear = [(60 + 24 * r[n], 346 - n * 692 / 17) for n in range(18)]
                with p.at(0, -900 * k * k, -16 * k):                                    # a page comes loose
                    p.poly(tear + [(770, -346), (770, 346)], '#f3e9d0', 1, edge='#8a7448', ew=3)
                    for n in range(11):
                        p.line([(130, 290 - 56 * n), (700 - 160 * (n % 4 == 1), 290 - 56 * n)], '#6a5a42', 6, .7)
                if k > .1:
                    p.box(66, -340, 764, 340, '#1a120c', .55 * k)
                    p.poly([(6, 346)] + tear + [(6, -346)], '#e6d8b6', k, edge='#8a7448', ew=3)
        f.s.text('LEFT OUT', W / 2 + 410, 590, 150, RED, k, fit=620)
    elif i == c('truth2'):
        k = f.k(i, 0, 2.2)
        chart(f, mix(0, -2.2, k), mix(7, -5.6, k), mix(20, 42, k))
        pin(f, 'lost', 'SHACKLETON', WHITE, 1 - k, 58)
        base = (166.5, -77.7)
        for n, d in enumerate([base] + DEPOTS):
            a = cl((part(f, i, .42, 1.2) * 7 - n))
            if a <= 0:
                continue
            x, y = E.polar(*d)
            with f.world() as p:
                if n:
                    q = E.polar(*([base] + DEPOTS)[n - 1])
                    p.line([q, (x, y)], '#05080e', 15 / f.z, .7)
                    p.line([q, (x, y)], GREEN, 8 / f.z, 1, dash=[16 / f.z, 11 / f.z])
                    p.line([(x, y), (x, y + 1.15)], E.INK, .16)
                    p.poly([(x, y + 1.15), (x + .85, y + .88), (x, y + .6)], '#14161c', a, edge=WHITE, ew=.05)
                    p.box(x - .30, y - .2, x + .30, y + .24, '#b98a54', edge=E.INK, ew=.06)
                else:
                    p.disc(x, y, .42, GREEN, edge=E.INK, ew=.10)
        q = E.polar(*DEPOTS[2])
        f.label('FOOD STORES', q[0] + 3.0, q[1] + .2, 84, GREEN, part(f, i, .62), 'l')
        q = E.polar(*base)
        f.label('SECOND TEAM', q[0] - 1.2, q[1] - 2.0, 78, WHITE, part(f, i, .38))
        f.label('SOUTH POLE', 1.0, .2, 60, WHITE, k, 'l')
        f.s.dot(*f.px(0, 0), 11, WHITE)
    elif i == c('truth3'):
        u = f.since(i)
        f.view(mix(0, 4, ss(u / 4)), 6.2, 25, 620)
        outdoors(f, 'gray')
        sheet(f, -400, 400, 'gray', deep=9, top=.8)
        with f.world() as p:
            E.ridge(p, 20, .4, 9, 5.4, 41, .96, .14, 2.3, 16)
            for n, (x, y) in enumerate(((16.6, 1.0), (19.6, 1.0), (22.8, 1.0), (18.2, 3.0), (21.2, 3.0))):
                E.crate(p, x, y, 2.9, 2.0, n + 30)
            p.line([(21, 5), (21, 15)], E.INK, .36)
            p.line([(21, 5), (21, 15)], '#8b5a2e', .22)
            w = .6 * math.sin(t * 6)
            p.poly([(21, 15), (17.6, 14.4 + w), (14.8, 14.0 - w), (14.6, 12.0 - w), (17.6, 12.2 + w), (21, 12.4)], '#14161c', edge=E.INK, ew=.1)
            x = -27 + 1.5 * u
            sled(p, x, .8, 11)
            for n in range(3):
                p.line([(x + 15 + 5 * n, 4.1), (x + 12.4, 2.0)], '#c9b88a', .12)
                E.sailor(p, x + 15 + 5 * n, .8, 5.9, ('grime', 'grime2', 'tan')[n], lean=26, skin=n, hair=n, **E.stride(t, .75, 4.4, n * 1.3))
        snowing(f, 380, .8, 70, .10, 1.1)
        f.veil('#c9d5de', .16)
        big(f, 'truth3', 'HE NEVER CAME', RED, 160, delay=when(f, 'truth3', .62), y=210)
    else:
        u = f.since(i)
        f.view(mix(-1, 1, ss(u / 4)), 6.0, 32, 620)
        outdoors(f, 'dusk', near=1.2)
        sheet(f, -400, 400, 'dusk', deep=8, top=.8)
        with f.world() as p:
            p.lamp(0, 2, 30, (1, .6, .4), .35)
            for n, x in enumerate((-13, 0, 13)):
                k = ss((f.since(i) + .25 - .42 * n) / .4)
                p.c.push_group()
                E.ridge(p, x, .5, 7.4, 2.5, 50 + n, .92, .45, 1.9, 12)
                cross(p, x, 2.0, 1.0, (-2, 1, 3)[n])
                p.c.pop_group_to_source()
                p.c.paint_with_alpha(k)
        snowing(f, 110, .7, 3, .03)
        for n, (x, name) in enumerate(((-13, 'SPENCER-SMITH'), (0, 'MACKINTOSH'), (13, 'HAYWARD'))):
            f.label(name, x, -2.6, 54, WHITE, ss((f.since(i) - .15 - .42 * n) / .3))


def robot(p, x, y, t, s=1., face=1):
    """A yellow underwater robot."""
    with p.at(x, y + .3 * math.sin(t * 1.3), 2 * math.sin(t), s, sx=s * face):
        p.box(-7, -1.5, 7, 1.7, p.shade(0, 1.7, 0, -1.5, [(0, '#ffd24a'), (1, '#b97f16')]), edge=E.INK, ew=.22, r=1.2)
        p.box(-6, -2.4, 6.4, -1.3, '#2b3038', edge=E.INK, ew=.18, r=.4)
        for q in (-4, 0, 4):
            p.disc(q, -1.9, .42, '#8d97a3', edge=E.INK, ew=.1)
        p.disc(7, .1, .95, '#dfe9f2', edge=E.INK, ew=.18)
        p.disc(7.2, .1, .5, '#14161c')
        p.poly([(-7, .6), (-9.4, 2.0), (-9.4, -1.6), (-7, -.6)], '#2b3038', edge=E.INK, ew=.18)
        p.box(6.0, 1.5, 7.4, 2.5, '#fffbe6', edge=E.INK, ew=.12)


def abyss(f, floor=None, specks=90):
    """The sea floor, two miles down."""
    f.sky([(f.cy - 540 / f.z, '#03090e'), (f.cy + 540 / f.z, '#07202c')])
    if floor is not None:
        with f.world() as p:
            a, b = f.cx - W / 2 / f.z - 4, f.cx + W / 2 / f.z + 4
            q = [(x, floor + .8 * math.sin(x * .09) + .4 * math.sin(x * .23)) for x in np.linspace(a, b, 90)]
            p.poly([(a, floor - 200)] + q + [(b, floor - 200)], p.shade(0, floor, 0, floor - 26, [(0, '#5b6a66'), (1, '#1a2526')]), edge='#7d8f88', ew=.15)
            for m, (u, v, e, g) in enumerate(R[:70]):
                x = a + (b - a) * u
                p.disc(x, floor - 1 - 16 * v, .3 + .8 * g, ('#6f807a', '#43524f')[m % 2], squash=.5)
    for a, b, e, g in R[:specks]:
        f.s.dot((a * W + 20 * math.sin(f.t * .4 + b * 9)) % W, (b * H + f.t * 7 * (1 + e)) % H, 1.2 + 2.0 * g, (.75, .95, 1), .30)


def beam(f, x, y, x1, y1, half=.3, a=.22):
    """A cone of light in world units."""
    d, l = math.atan2(y1 - y, x1 - x), math.hypot(x1 - x, y1 - y)
    with f.world() as p:
        for k in (1., .72, .45):
            p.poly([(x, y), (x + l * math.cos(d - half * k), y + l * math.sin(d - half * k)), (x + l * 1.04 * math.cos(d), y + l * 1.04 * math.sin(d)), (x + l * math.cos(d + half * k), y + l * math.sin(d + half * k))],
                   p.shade(x, y, x1, y1, [(0, (1, .98, .86), a), (1, (1, .98, .86), 0)]))
        p.lamp(x, y, 6, (1, .98, .86), .9)


def nameplate(f, x, y, s, k=1.):
    """The stern seen from behind: ENDURANCE in an arc, and the star of her first name."""
    with f.world() as p:
        with p.at(x, y, 0, s):
            q = E.smooth([(-13.4, 9.5), (-12.6, 4), (-10.4, -1.5), (-6, -6), (0, -8.2), (6, -6), (10.4, -1.5), (12.6, 4), (13.4, 9.5)], 2)
            p.poly(q + [(0, 11.2)], p.shade(-12, 8, 12, -8, [(0, '#1b2a30'), (.5, '#33474e'), (1, '#10191d')]), edge=E.INK, ew=.4)
            with p.clip(q + [(0, 11.2)]):
                for n in range(13):
                    p.line([(-14, 9.5 - 1.5 * n), (0, 10.6 - 1.5 * n), (14, 9.5 - 1.5 * n)], '#0a1114', .16)
                for a, b, e, g in R[:40]:                                       # sea lilies and rust
                    p.disc(-12 + 24 * a, -7 + 17 * b, .10 + .2 * g, '#5f7d80', .6)
            p.line([(-13.4, 9.5), (0, 11.2), (13.4, 9.5)], '#4a5f63', .9)
            for n in range(13):
                u = -12.6 + n * 2.1
                p.line([(u, 10.9 - abs(u) * .12), (u, 14.4 - abs(u) * .12)], '#3a4c50', .42)
            p.line([(-13, 12.9), (0, 14.5), (13, 12.9)], '#4a5f63', .8)
            star(p, 0, -1.6, 2.5, '#d9b45a', 1, E.INK, .2)
    if k <= 0:
        return
    f._bake()
    c = f.s.c
    for n, ch in enumerate('ENDURANCE'):                                         # letters bent along an arc
        a = (n - 4) * 9.6
        r_ = 15.5
        wx, wy = x + s * r_ * math.sin(math.radians(a)), y + s * (-10.6 + r_ * math.cos(math.radians(a)))
        sx, sy = f.px(wx, wy)
        c.save()
        c.translate(sx, sy)
        c.rotate(math.radians(a))
        f.s.text(ch, 0, 0, 2.9 * s * f.z, (.93, .78, .42), k, outline=.07)
        c.restore()


def harbor(f, light='dusk'):
    """Grytviken: mountains around a quiet bay."""
    outdoors(f, light, ice=False, stars=.5)
    with f.world() as p:
        E.massif(p, -130, 40, -2, 62, 41, ('#6a6f92', '#353a5e'), '#d3dbf0', .05, .55)
        E.massif(p, -20, 150, -2, 48, 44, ('#5a6086', '#2c3154'), '#c6d0ea', .05, .5)


def s_found(f, i0):
    c, i, t = N, f.i, f.t
    if i == c('found1'):
        u = f.since(i)
        f.view(mix(-4, 4, ss(u / 4)), 15, 12.5, 640)
        harbor(f)
        k = part(f, i, .55, .6)
        with f.world() as p:                                                     # the Quest, a small sealing ship
            with p.at(4, .2 + .25 * math.sin(t), .4 * math.sin(t * .9), .74):
                for m, h in ((-22, 52), (26, 58)):
                    p.line([(m, 6), (m, h)], E.INK, 1.2)
                    p.line([(m, 6), (m, h)], '#7a5638', .8)
                    for q in (-9, 9):
                        p.line([(m, h - 6), (m + q, 8)], '#15161c', .2)
                p.line([(30, 8), (64, 18)], '#7a5638', 1.0)
                p.box(-16, 7, 6, 14, '#3b3f52', edge=E.INK, ew=.3)
                p.box(-9, 14, -4, 27, '#23252f', edge=E.INK, ew=.3)
                for n, q in enumerate((-13, -8, -3, 2)):
                    on = 1 if n != 2 else 1 - k
                    p.disc(q, 10.6, 1.1, '#2a2f40', edge=E.INK, ew=.2)
                    p.disc(q, 10.6, .9, '#ffd98a', on)
                    p.lamp(q, 10.6, 9, (1, .78, .4), (.55 if n != 2 else .9) * on)
                p.poly(E.smooth([(-50, 12), (-48, 4), (-43, -4), (-32, -8), (36, -8), (44, -1), (50, 13), (30, 8), (0, 6.6), (-30, 8), (-50, 12)], 1), '#1f2230', edge=E.INK, ew=.4)
                p.line([(-49, 11), (-30, 7), (0, 5.6), (30, 7), (49, 12)], '#6d7396', .35)
        waves(f, .35, light='dusk')
        f.bloom(.5, 165)
        f.hud('JANUARY 5', '1922', 'HE WAS 47')
    elif i in (c('found2'), c('found8')):
        u = f.since(i)
        if i == c('found8'):
            def old(g):
                grave(g, t)

            def new_(g):
                g.view(0, 2, 30, 560)
                abyss(g)
                nameplate(g, 0, 1, 1)
                beam(g, -26, 15, -2, 1, .30, .20)
            panels(f, (old, new_), (1, part(f, i, .0, .4)))
            for n, (d, y) in enumerate((('MARCH 5', '1922'), ('MARCH 5', '2022'))):
                x = 475 + n * 970
                f.s.pill(x - 220, 660, 440, 210, (.01, .01, .04), .72, 30)
                f.s.text(d, x, 740, 72, WHITE, 1)
                f.s.text(y, x, 846, 104, GOLD, 1)
            big(f, 'found8', '100 YEARS, TO THE DAY', WHITE, 135, delay=when(f, 'found8', .5), y=200, back=True)
            return
        grave(f, t, mix(38, 41, ss(u / 4)))
        f.hud('BURIED', 'MARCH 5', '1922')
    elif i == c('found3'):
        u = f.since(i)
        k = ss((u - .8) / 2.1)
        f.view(0, mix(8, -52, k), mix(10.5, 9.0, k), 540)
        f.sky([(-900, '#010407'), (-130, '#020a12'), (-60, '#05202e'), (-12, '#0b4358'), (-.01, '#16697f')] + DAY)
        E.plain(f, 0, 1)
        sheet(f, -420, -4, 'day', deep=6)
        sheet(f, 4, 420, 'day', deep=6, seed=4)
        y = mix(-6, -78, ss((u - .8) / 2.2))
        with f.world() as p:
            with p.at(-46, 0, 0, .92):                                               # a red icebreaker
                p.poly(E.smooth([(-48, 15), (-47, 2), (-40, -6), (28, -6), (40, 3), (46, 17), (20, 13), (-48, 13)], 1), p.shade(0, 15, 0, -6, [(0, '#d8382c'), (.62, '#a92018'), (.64, '#3a1512'), (1, '#250d0b')]), edge=E.INK, ew=.4)
                p.box(-34, 13, 12, 22, '#f2f4f6', edge=E.INK, ew=.3)
                p.box(-26, 22, 8, 31, '#f2f4f6', edge=E.INK, ew=.3)
                p.box(-20, 31, 6, 38, '#f2f4f6', edge=E.INK, ew=.3)
                for a, b, y0 in ((-32, 10, 16), (-24, 6, 25), (-18, 4, 33)):
                    for q in np.arange(a, b, 3.4):
                        p.box(q, y0, q + 2.1, y0 + 2.6, '#33506a', edge=E.INK, ew=.1)
                p.box(-42, 13, -36, 30, '#d8382c', edge=E.INK, ew=.3)
                p.line([(-8, 38), (-8, 50)], '#8d97a3', .7)
                p.line([(14, 13), (36, 30), (50, 27)], E.INK, 1.5)
                p.line([(14, 13), (36, 30), (50, 27)], '#e0a92c', 1.0)
            p.box(-5, -7, 5, .6, p.shade(0, .6, 0, -7, [(0, '#2f8ba0'), (1, '#0f4f66')]))
            p.line([(0, 24.8), (0, y + 2)], '#e8ecf0', .25)
            robot(p, 0, y, t, .9)
        beam(f, 6.4, y, 40, y - 16, .24, .30)
        for a, b, e, g in R[:80]:
            sx, sy = a * W, (b * H - t * 60 * k) % H
            if sy > f.px(0, -7)[1]:
                f.s.dot(sx, sy, 1.2 + 2 * g, (.75, .95, 1), .3)
        f.bloom(.35, 180)
        f.hud('DEPTH', f'{int(9869 * ss((u - .8) / 2.2)):,} FEET', '2022', SKY)
    elif i == c('found4'):
        u = f.since(i)
        f.view(mix(8, 0, ss(u / 4)), 4, mix(9.6, 10.4, ss(u / 4)), 560)
        abyss(f, -12.5)
        x = mix(-92, -70, ss(u / 3.4))
        beam(f, x + 7, 20, 10, 2, .36, .30)
        E.place(f, 'hulk', 2, -4.6, 1.6, tone=(.56, .70, .72))
        with f.world() as p:
            p.poly([(-130, -90)] + [(q, -11.0 + .8 * math.sin(q * .2) + 1.4 * math.exp(-((q - 4) / 60) ** 4)) for q in np.linspace(-130, 136, 90)] + [(136, -90)], p.shade(0, -9, 0, -34, [(0, '#5b6a66'), (1, '#1a2526')]), edge='#7d8f88', ew=.12)
            for (a, b), l, an in (((6, 14), 64, 6), ((44, 15), 52, 172), ((-46, 14), 40, 9)):       # the masts lie across the deck
                p.line([(a, b), (a + l * math.cos(math.radians(an)), b + l * math.sin(math.radians(an)))], E.INK, 1.7)
                p.line([(a, b), (a + l * math.cos(math.radians(an)), b + l * math.sin(math.radians(an)))], '#6d7a72', 1.15)
            robot(p, x, 20, t, .9)
        beam(f, x + 7, 20, 20, -2, .30, .12)
        f.bloom(.4, 170)
        big(f, 'found4', 'STANDING UPRIGHT', GOLD, 145, delay=when(f, 'found4', .5), y=210)
    elif i == c('found5'):
        u = f.since(i)
        f.view(mix(-2, 0, ss(u / 4)), mix(4, 2.6, ss(u / 4)), mix(33, 37, ss(u / 4)), 560)
        abyss(f, -10.5)
        nameplate(f, 0, 0, 1.06)
        with f.world() as p:
            robot(p, mix(-27, -19.5, ss(u / 2.6)), 12.2, t, .55)
        beam(f, mix(-27, -19.5, ss(u / 2.6)) + 4, 12.2, 3, 0, .34, .26)
        f.bloom(.45, 170)
    elif i == c('found6'):
        u = f.since(i)
        f.view(0, 0, 130, 560)
        f.sky([(-10, '#0c2e45'), (10, '#123f5c')])
        with f.world() as p:
            for k in np.arange(-9, 10, 1):
                p.line([(k, -6), (k, 6)], '#2b617f', .02, .8)
                p.line([(-9, k), (9, k)], '#2b617f', .02, .8)
            sweep = (t * .35) % 1
            p.box(-4.5, -2.9, -4.5 + 9 * sweep, 2.6, '#3f8fb0', .08)
            p.box(-4.5, -2.9, 4.5, 2.6, None, edge='#5fb4d4', ew=.04)
        a, b = (-1.1, 1.75), (.5, -1.95)
        glow(f, (a[0] - .3, a[1] - .3), (a[0] + .3, a[1] + .3), WHITE, 16, f.k(i, .1, .25))
        glow(f, (a[0] - .3, a[1] + .3), (a[0] + .3, a[1] - .3), WHITE, 16, f.k(i, .2, .25))
        f.label("THE CAPTAIN'S SPOT", a[0] + .55, a[1] - .12, 72, WHITE, f.k(i, .2, .3), 'l')
        k = part(f, i, .05, .3)
        with f.world() as p:
            with p.at(*b, 70, .0125 * max(.01, k)):
                deck_plan(p, 0, 0, 0, .95)
        f.label('THE WRECK', b[0] + 1.1, b[1] + .05, 72, GOLD, k, 'l')
        span(f, (a[0] + .12, a[1] - .45), (b[0] - .25, b[1] + 1.0), '', GOLD, part(f, i, .28, .4), w=12)
        f.label('4 MILES', -2.4, -.1, 130, GOLD, part(f, i, .28, .4))
        big(f, 'found6', 'DONE WITH A SEXTANT', WHITE, 110, delay=when(f, 'found6', .7), y=150)
    else:
        u = f.since(i)
        desk(f, '#3f4a57', False)
        with f.world() as p:
            for n, (x, k) in enumerate(((-400, 1.), (400, part(f, i, .45, .35)))):
                if k <= 0:
                    continue
                with p.at(x, mix(900, 0, eo(k)) - 20, (-3, 2)[n]):
                    p.box(-290 + 14, -330 - 18, 290 + 14, 330 - 18, '#05080c', .45)
                    p.box(-290, -330, 290, 330, ('#efe2c2', '#f8f8f6')[n], edge=E.INK, ew=6)
                    p.box(-290, 190, 290, 330, ('#7a2a20', '#c8322a')[n], edge=E.INK, ew=6)
                    for q in (-180, 180):
                        p.disc(q, 300, 15, '#2a2f38', edge=E.INK, ew=4)
        for n, (x, k) in enumerate(((560, 1.), (1360, part(f, i, .60, .2)))):
            f.s.text('MARCH', x, 350, 96, WHITE, k, outline=0, shadow=False)
            f.s.text('5', x, 700, 330, (.16, .14, .12), k, outline=0, shadow=False)
            f.s.text(('1922', '2022')[n], x, 830, 104, ((.48, .16, .12), (.78, .20, .16))[n], k, outline=0, shadow=False)
        f.label('BURIED', -400, 358, 72, WHITE, 1)
        f.label('FOUND', 400, 358, 72, GOLD, part(f, i, .7))


def grave(f, t, z=38):
    f.view(0, 5.4, z, 620)
    outdoors(f, 'low', ice=False)
    with f.world() as p:
        E.massif(p, -46, 14, .6, 15, 41, ('#8088a4', '#4d5474'), '#e6ecf7', .0, .55)
        E.massif(p, -8, 48, .6, 11, 44, ('#6f7796', '#40476a'), '#d9e1f2', .0, .5)
        p.lamp(-14, 7, 22, (1, .8, .5), .5)
        p.poly([(-40, -20), (-40, 1)] + [(x, 1 + .5 * math.sin(x * .2 + 1)) for x in np.linspace(-40, 40, 50)] + [(40, -20)], p.shade(0, 1.5, 0, -7, [(0, '#8b9a74'), (1, '#3f4a38')]), edge='#2e3628', ew=.1)
        for a, b, e, g in R[:120]:
            x = -30 + 60 * a
            y = 1 + .5 * math.sin(x * .2 + 1) - 5 * b * b
            p.line([(x, y), (x + .2 * math.sin(t + a * 9), y + .5 + .5 * e)], '#6f8058', .07)
        for x in np.arange(-13, 13.1, 1.3):                                       # a white fence
            if abs(x) > 3.2:
                p.box(x - .22, .8, x + .22, 4.0, '#f3f5f7', edge=E.INK, ew=.06)
                p.poly([(x - .22, 4.0), (x + .22, 4.0), (x, 4.5)], '#f3f5f7', edge=E.INK, ew=.05)
        for y in (1.7, 3.3):
            for a, b in ((-13.4, -3.0), (3.0, 13.4)):
                p.box(a, y, b, y + .32, '#f3f5f7', edge=E.INK, ew=.06)
        p.poly([(-2.3, .9), (2.3, .9), (2.0, 9.0), (1.4, 9.9), (-1.2, 10.1), (-2.0, 9.2)], p.shade(-2, 0, 2, 0, [(0, '#b9bec4'), (.5, '#8f959d'), (1, '#666c75')]), edge=E.INK, ew=.14)
        star(p, 0, 7.9, 1.0, '#4a5058')
        for n, q in enumerate((-.9, 0, .8)):
            p.disc(-3.8 + n * .8, 1.5, .34, ('#f3f0e6', '#c8433a', '#f0c75c')[n], edge=E.INK, ew=.05)
            p.line([(-3.8 + n * .8, 1.3), (-3.6 + n * .6, .8)], '#4a6a3a', .1)
    s, (x, y) = f.z / 38, f.px(0, 5.6)
    for text, dy, size in (('ERNEST', -4, 34), ('SHACKLETON', 36, 32), ('1922', 96, 34)):
        f.s.text(text, x, y + dy * s, size * s, (.20, .22, .26), outline=0, shadow=False)


def s_end(f, i0):
    c, i, t = N, f.i, f.t
    if i == c('end1'):
        u = f.since(i)
        f.view(mix(-3, 3, ss(u / 3)), 11, 13.2, 640)
        outdoors(f, 'low')
        sheet(f, -420, 420, 'low', deep=8)
        with f.world() as p:
            p.lamp(0, 9, 74, (1, .80, .48), .75)
            p.disc(0, 9, 7.5, '#fff0cc')
            for n in range(28):
                x = -65 + 4.8 * n + .9 * u
                E.sailor(p, x, 1.6, 6.1 - .3 * (n % 3), 'shade', hat=('knit', 'cap', 'balaclava', 'knit2')[n % 4] if n % 4 in (0, 3) else 'knit', **E.stride(t, .7, 4.6, n * 1.7))
        f.bloom(.55, 165)
        big(f, 'end1', 'HOW?', WHITE, 230, delay=when(f, 'end1', .3), y=250)
    elif i == c('end2'):
        u = f.since(i)
        k = part(f, i, .30, 1.3)
        f.view(4, 18, 8.6, 620)
        f.sky(E.water(f, .1) + LOW)
        f.art(E.ship('sail'), 0, -46 * k * k, -9 * k, a=1 - .25 * k)
        with f.world() as p:
            p.box(-140, -90, 140, 0, '#0d4a60', .66)
            p.box(-140, -90, 140, -26, '#052030', .35)
        waves(f, .9, light='low')
        for n in range(3):
            f.burst(-50 + 50 * n, 0, f.q[i][0] + when(f, 'end2', .3) + .3 * n, 30, 20, '#f2fbff', .8, 1.4, seed=n)
        big(f, 'end2', 'NOT THE SHIP', RED, 170, delay=when(f, 'end2', .3), y=215)
    elif i == c('end3'):
        def lid(g):
            g.view(2.2, 3.0, 62, 560)
            g.sky(E.water(g, .1) + GRAY)
            with g.world() as p:
                E.caird(p, t, men=0, sail=-1)
            waves(g, .25, light='gray')

        def boot(g):
            g.view(0, 0, 1, 540)
            g.sky([(-600, '#58647a'), (600, '#8fa0b6')])
            with g.world() as p:
                with p.at(-20, 10, 74, .92):
                    sole = E.smooth([(-420, -20), (-400, 100), (-300, 130), (-150, 90), (20, 84), (200, 130), (360, 110), (430, 0), (380, -110), (200, -136), (20, -90), (-150, -96), (-300, -130), (-400, -100), (-420, -20)])
                    p.poly(sole, '#3a2a1e', edge=E.INK, ew=9)
                    p.poly([(x * .92, y * .86) for x, y in sole], '#6b4c34')
                    for n, (x, y) in enumerate(((-330, 50), (-330, -50), (-250, 0), (120, 60), (120, -60), (240, 0), (340, 54), (340, -54))):
                        p.disc(x, y, 25, p.shade(x - 25, y + 25, x + 25, y - 25, [(0, '#f1f4f8'), (1, '#5b636e')]), edge=E.INK, ew=4)
                        with p.at(x, y, 35 * n):
                            p.box(-19, -3.6, 19, 3.6, '#23272f')

        def tune(g):
            g.view(0, 1.6, 138, 560)
            g.sky([(-8, '#5b3418'), (8, '#a8632c')])
            with g.world() as p:
                p.lamp(0, 2, 6, (1, .8, .4), .5)
                E.banjo(p, -.2, .1, 1.35, -14 + 3 * math.sin(t * 3))
                for k in range(3):
                    v = (t * .5 + k / 3) % 1
                    notes(p, 1.1 + .35 * math.sin(k * 2 + v * 4), .2 + 3.2 * v, .26, 1 - v)
        ks = (1, part(f, i, .40), part(f, i, .70))
        panels(f, (lid, boot, tune), [cl((f.since(i) + .30 - .12 * n) / .3) for n in range(3)])
        for n, word in enumerate(('A LID', 'SCREWS', 'A BANJO')):
            f.s.pill(645 * n, 0, 629, H, (.02, .03, .06), .72 * (1 - ks[n]), .1)
            f.s.text(word, 315 + 645 * n, 170, 112, GOLD, ks[n], fit=560)
    elif i == c('end4'):
        u = f.since(i)
        f.view(mix(-4, 2, ss(u / 5)), 8.2, 19, 640)
        outdoors(f, 'low', ice=False)
        with f.world() as p:
            p.lamp(-14, 6, 56, (1, .82, .5), .7)
            p.disc(-14, 6, 4.4, '#fff2d0')
        E.rollers(f, 1.0, 34, .08, 1., front=False, foam=.4)
        y, a = E.swell(-8, t, .9, 34)
        with f.world() as p:
            x = mix(-20, -7, ss(u / 5))
            with p.at(x, y, a * .5, 1.35):
                E.sailor(p, 6.4, 1.6, 6.2, 'boss', arm=(150 + 12 * math.sin(t * 5), 10), lean=4)
            E.rowing(p, x, y, t, 4, 1.35, turn=a * .5, seed=2)
        E.rollers(f, .9, 34, .08, 1., back=False, foam=.4)
        beach_right(f, 24)
        with f.world() as p:
            for n, xx in enumerate((31, 35, 39.5, 44)):
                E.sailor(p, xx, 1.2, 6.1, ('grime', 'wool', 'grime2', 'coat')[n], face=-1, arm=(146 + 16 * math.sin(t * 8 + n), 8), arm2=(130 - 16 * math.sin(t * 8 + n), 10), skin=n, hair=n)
        f.bloom(.4, 180)
        if not f.clean:
            for n in range(4):
                k = part(f, i, .50 + .10 * n, .14)
                x = 630 + 220 * n
                ok = n == 3
                f.s.dot(x, 190, 82 * k + .1, (.02, .03, .05), .9 * k)
                f.s.dot(x, 190, 72 * k + .1, (.20, .66, .34) if ok else (.78, .14, .11), k)
                f.s.text(str(n + 1), x, 232, 118, WHITE, k, outline=0, shadow=False)
    else:
        u = f.since(i)
        k = f.k(i, when(f, 'end5', .32), 1.7)
        f.view(0, mix(-103, 5, k), mix(17, 12.5, k), 560)
        f.sky([(-900, '#02080d'), (-130, '#041019'), (-60, '#062a3a'), (-12, '#0f5268'), (-.01, '#1f7f92')] + LOW)
        with f.world() as p:
            q = [(x, -118 + .8 * math.sin(x * .09)) for x in np.linspace(-110, 110, 60)]
            p.poly([(-110, -240)] + q + [(110, -240)], '#33423f', edge='#6a7c76', ew=.2)
        if k < .9:
            nameplate(f, 0, -107, 1.25)
            beam(f, -46, -84, 0, -106, .32, .22)
        if k > .05:
            E.plain(f, .12, 1)
            sheet(f, -420, 420, 'low', deep=8)
            with f.world() as p:
                p.lamp(0, 10, 76, (1, .80, .48), .7)
                p.disc(0, 9, 7, '#fff0cc')
                wear = ('wool', 'smock', 'tan', 'green', 'coat', 'grime2', 'grime')
                for n in range(28):
                    x = -68 + 5.05 * n
                    w = 138 + 14 * math.sin(t * 5 + n * 1.3)
                    E.sailor(p, x, 1.5 + .3 * (n % 2), 6.2 - .25 * (n % 3), 'boss' if n == 14 else wear[(n * 3) % 7], arm=(w, 10) if n % 3 != 1 else (14, 20), arm2=(-10, 14), skin=n % 4, hair=(n * 3) % 4, face=1 if n < 14 else -1)
        for a, b, e, g in R[:80]:
            sx, sy = a * W, (b * H - 700 * k) % H
            if sy > f.px(0, -8)[1]:
                f.s.dot(sx, sy, 1.2 + 2 * g, (.75, .95, 1), .3)
        f.bloom(.5, 165)
        big(f, 'end5', 'THEY ENDURED', WHITE, 170, delay=when(f, 'end5', .80), y=230)


def beach_right(f, x0):
    with f.world() as p:
        q = [(x0 - 9, -7), (x0 - 3, -1.5), (x0, .6)] + [(x, 1.1 + .25 * math.sin(x * .7)) for x in np.linspace(x0 + 2, x0 + 70, 40)]
        p.poly([(x0 - 30, -60)] + q + [(x0 + 70, -60)], p.shade(0, 1, 0, -11, [(0, '#7f756e'), (1, '#3a3532')]), edge='#201c1a', ew=.15)
        for a, b, e, g in R[:170]:
            x = x0 + 1 + 60 * a
            p.disc(x, .4 - 9 * b * b, .22 + .5 * e, ('#9a9088', '#665d57', '#b3a89e', '#544c47')[int(g * 4)], edge='#201c1a', ew=.05, squash=.7)


SHOTS = [('open1', s_open), ('plan1', s_plan), ('trap1', s_trap), ('weak1', s_weak), ('crush1', s_crush), ('floe1', s_floe), ('isle1', s_isle), ('boat1', s_boat), ('climb1', s_climb), ('wait1', s_wait), ('truth1', s_truth), ('found1', s_found), ('end1', s_end)]


def draw(f):
    shot, first = shot_of(N, SHOTS, f.i)
    shot(f, first)
    u = f.since(first, -.04)
    if first and u < .3:                                        # a short breath between chapters
        f.veil('#04080e', 1 - u / .3)


def cover(f):
    """The ship between the jaws of the ice, and the one thing nobody expects."""
    turn, lift = -9, 4
    f.view(9, 9, 12.3, 670)
    outdoors(f, 'dusk')
    heap(f, -34, -14.5, 70, 17, 'dusk', 21, 8, 34)
    sheet(f, -400, -59, 'dusk', deep=10)
    sheet(f, 63, 420, 'dusk', deep=10, seed=4)
    heap(f, -86, 2, 48, 19, 'dusk', 5, 7)
    E.place(f, 'inside', 0, lift, turn)
    crushed(f, turn, 0, lift, 1)
    heap(f, 84, 1, 50, 23, 'dusk', 8, 7.5)
    heap(f, 62, -7, 24, 12, 'dusk', 9, 7)
    f.bloom(.5, 170)
    f.s.text('ALL 28 LIVED', W / 2, 292, 300, GOLD, outline=.07, fit=1700)
    w = f.s.width('HOW?', 190) + 110
    f.s.pill(70, 800, w, 236, (.78, .10, .08), 1, 40)
    f.s.text('HOW?', 70 + w / 2, 985, 190, WHITE, outline=0, shadow=False)


# --- sound --------------------------------------------------------------------------------
def pluck(note, d=.9, bright=.5):
    """One string of a banjo: a short burst of noise that rings in a loop."""
    from studio.sound import R as rate, hz
    n = int(rate / hz(note))
    buf = np.random.default_rng(note).uniform(-1, 1, n)
    out = np.zeros(int(d * rate))
    for k in range(0, len(out), n):                              # one turn of the loop at a time
        m = min(n, len(out) - k)
        out[k:k + m] = buf[:m]
        buf = .992 * (bright * buf + (1 - bright) * np.roll(buf, 1))
    return out * np.exp(-np.arange(len(out)) / rate * 3.4) * .5


def whistle(d=2.4):
    """A steam whistle."""
    from studio.sound import R as rate, bp, ramp
    q = np.arange(int(d * rate)) / rate
    tone = sum(a * np.sin(2 * np.pi * k * q + .6 * np.sin(2 * np.pi * 5 * q)) for k, a in ((587, .5), (740, .4), (880, .28), (1174, .12)))
    return ramp(tone * .32 + bp(np.random.default_rng(7).normal(size=len(q)), 900, 5200) * .35, .10, .5)


TUNE = [62, 67, 71, 74, 71, 67, 69, 72, 76, 72, 69, 66, 67, 71, 74, 79, 74, 71, 67, 62]      # our own little tune


def sound(m):
    at = lambda key, d=0., share=0.: m.q[N(key)][0] + d + share * (m.q[N(key)][1] - m.q[N(key)][0])
    parts = [('open1', 'deep', 1.), ('plan1', 'earth', .8), ('plan8', 'time', .5), ('trap1', 'earth', .55), ('trap3', 'deep', .8), ('trap5', 'time', .5), ('trap8', 'space', .35), ('trap13', 'night', .3), ('weak1', 'machine', .8),
             ('weak11', 'time', .45), ('weak16', 'night', .2), ('crush1', 'fire', .7), ('crush3', 'fire', 1.), ('crush7', 'night', .2), ('crush11', 'deep', .6), ('crush13', 'space', .2), ('floe1', 'space', .4), ('floe4', 'time', .4), ('floe8', 'space', 0.),
             ('floe9', 'deep', 1.), ('isle1', 'fire', .7), ('isle3', 'earth', .5), ('isle6', 'time', .6), ('boat1', 'earth', .7), ('boat7', 'machine', .6), ('boat11', 'night', .5), ('boat13', 'night', 0.), ('boat14', 'fire', 1.), ('boat16', 'earth', .8),
             ('climb1', 'time', .6), ('climb6', 'night', .4), ('climb8', 'machine', 1.), ('climb9', 'earth', .5), ('climb13', 'time', .3), ('climb15', 'deep', .3), ('wait1', 'night', .35), ('wait5', 'deep', .6), ('wait8', 'earth', .9),
             ('truth1', 'night', .2), ('truth4', 'space', 0.), ('found1', 'space', .2), ('found3', 'space', .5), ('found7', 'time', .5), ('end1', 'earth', .6), ('end5', 'earth', .9)]
    for (key, mood, energy), nxt in zip(parts, parts[1:] + [None]):
        a, b = max(0, at(key) - .2), at(nxt[0]) - .2 if nxt else m.seconds
        if b - a > 1.2:
            m.score(mood, a, b, energy, [(at('boat13', 0, .6), at('boat14'))] if key == 'boat13' else ())
    for key, _ in SHOTS[1:]:
        m.fx(m.whoosh(.9, 250, 4200), max(0, at(key) - .45), .30)
    wind = lambda a, b, g=.10, lo=220, hi=1100: m.fx(m.rush(at(b) - at(a), lo, hi), at(a), g)
    for a, b, g in (('open1', 'open4', .12), ('trap3', 'trap5', .22), ('trap6', 'trap8', .08), ('trap10', 'trap12', .08), ('crush6', 'crush8', .14), ('floe2', 'floe4', .12), ('floe8', 'floe9', .10), ('isle5', 'isle6', .10),
                    ('climb1', 'climb3', .10), ('climb6', 'climb8', .18), ('truth3', 'truth4', .20), ('truth4', 'found1', .08), ('wait1', 'wait2', .12)):
        wind(a, b, g)
    for a, b, g in (('plan1', 'plan2', .10), ('isle1', 'isle3', .20), ('boat5', 'boat7', .12), ('boat9', 'boat13', .16), ('boat15', 'boat17', .16), ('wait6', 'wait8', .10), ('wait9', 'wait10', .10), ('end4', 'end5', .10)):
        wind(a, b, g, 140, 1900)
    crack_ = lambda key, d=0., g=1., share=0.: (m.fx(m.crack(), at(key, d, share), g), m.fx(m.boom(1.8, 40), at(key, d, share), g * .8))
    ping = lambda key, d=0., note=76, g=.3, share=0.: m.fx(m.ping(note, 1.2), at(key, d, share), g)
    boom = lambda key, d=0., g=.9, f=38, share=0.: m.fx(m.boom(2., f), at(key, d, share), g)

    # the opening
    m.fx(m.boom(3, 32), 0, 1.0)
    m.fx(m.groan(3.4, 120, 60), .05, 1.5)
    for d, g in ((.45, .9), (1.5, .7), (2.3, .8)):
        m.fx(m.crack(), d, g)
    m.fx(m.groan(2.6, 76, 50), 2.4, 1.0)
    boom('open2', .2, .7)
    for n in range(7):
        m.fx(m.ping(64 + 2 * n, .6), at('open2', .1 + n * .15), .16)
    for n in range(3):
        m.fx(m.ping(86, .9), at('open3', .3 + n * .8), .22)
    boom('open3', 0, .8, 40, .58)
    for n in range(10):
        m.fx(m.tick(1300), at('open4', .2 + n * .15), .35)
    boom('open4', 0, .8, 42, .55)
    for n in range(14):
        m.fx(m.ping(60 + n % 7 * 2, .5), at('open5', .04 * n * 2), .10, n / 7 - 1)
    boom('open5', 0, 1., 36, .32)
    # the ship
    m.fx(m.horn(2.6, 104), at('plan1', .1), .5)
    ping('plan2', .2)
    boom('plan3', .1, .6, 50)
    m.fx(m.whoosh(1.4, 250, 6000), at('plan4', -.1), .5)
    boom('plan4', 0, .7, 44, .55)
    ping('plan5', 0, 74, .22, .15)
    ping('plan5', 0, 78, .22, .62)
    m.fx(m.flames(at('plan7') - at('plan6')), at('plan6'), .28)
    for n in range(8):
        m.fx(m.knock(72), at('plan6', .3 + n * .46), .4)
    boom('plan6', 0, .6, 46, .58)
    for n, note in enumerate(TUNE[:9]):
        m.fx(pluck(note), at('plan7', 1.0 + n * .17), .55, .2)
    for n in range(5):                                              # dogs, far away
        q = np.arange(int(.14 * 48000)) / 48000
        m.fx(np.tanh(3 * np.sin(2 * np.pi * (520 - 1500 * q) * q)) * np.sin(np.pi * q / .14) * .3, at('plan7', .1 + .23 * n), .5, .5 * (-1) ** n)
    m.fx(m.groan(1.2, 210, 170), at('plan8', .05), .5)
    m.fx(m.knock(140), at('plan8', .5), .8)
    boom('plan8', 0, .7, 44, .5)
    for n in range(6):
        m.fx(m.ping(72 + [0, 4, 7, 12, 16, 19][n], .8), at('plan9', .2 + n * .1), .18)
    boom('plan9', 0, .6, 48, .62)
    ping('plan10', .3, 79)
    boom('plan11', 0, .9, 36, .55)
    # trapped
    for n in range(6):
        m.fx(m.crack(), at('trap1', .4 + n * .72), .26, .4 * (-1) ** n)
    ping('trap2', 0, 79, .35, .45)
    m.fx(m.rumble(3, 80), at('trap3'), .45)
    boom('trap3', 0, .8, 36, .5)
    m.fx(m.groan(2.0, 90, 50), at('trap4', .1), 1.1)
    boom('trap4', 0, 1.2, 32, .55)
    m.fx(m.crack(), at('trap5', .9), .35)
    ping('trap5', 0, 74, .3, .45)
    for n in range(9):
        m.fx(m.whoosh(.34, 1600, 5200, n % 2 == 0), at('trap6', .1 + n * .4), .22)
    for n in range(7):
        m.fx(m.clank(620 + 40 * (n % 3)), at('trap6', .35 + n * .52), .22, .5 * (-1) ** n)
    boom('trap7', 0, .8, 40, .78)
    m.fx(m.groan(3.4, 52, 62), at('trap8', .2), .8)
    for n in range(12):
        m.fx(m.tick(900 + 60 * n), at('trap9', .2 + n * .22), .25)
    m.fx(m.ping(67, 2.4), at('trap10', .4), .3)
    for n in range(4):
        m.fx(m.knock(120), at('trap11', .5 + n * .9), .5, .4 * (-1) ** n)
    m.fx(m.crowd(at('trap12') - at('trap11')), at('trap11'), .25)
    m.fx(m.crowd(at('trap13') - at('trap12')), at('trap12'), .30)
    for n, note in enumerate(TUNE):
        m.fx(pluck(note), at('trap12', .2 + n * .19), .6, .15)
    for d in (.9, 1.9, 2.7):
        m.fx(m.boom(1.6, 34), at('trap13', d), .9)
        m.fx(m.groan(1.4, 58, 44), at('trap13', d + .1), .8)
    # the weak spot
    crack_('weak1', 1.0, .9)
    boom('weak1', 0, .7, 40, .72)
    crack_('weak2', .9, 1.)
    ping('weak2', 0, 79, .35, .5)
    m.fx(m.groan(2.4, 70, 110), at('weak3', .5), 1.3)
    boom('weak3', 0, .9, 36, .5)
    ping('weak4', 0, 74, .3, .30)
    m.fx(m.groan(1.4, 60, 70), at('weak5', .2), .7)
    m.fx(m.whoosh(1.2, 260, 3200), at('weak5', .9), .5)
    ping('weak5', 0, 82, .4, .55)
    boom('weak6', 0, .7, 42, .55)
    for n in range(2):
        m.fx(m.clank(190), at('weak7', .1 + .2 * n, .55), .6)
    m.fx(m.whoosh(1.2, 250, 4200), at('weak8'), .4)
    boom('weak8', 0, .9, 36, .62)
    for n in range(2):
        m.fx(m.crack(), at('weak9', .12 * n, .6), .6)
    for n in range(6):
        m.fx(m.clank(240 + 30 * n), at('weak10', .06 * n * 4), .22)
    ping('weak10', 0, 79, .4, .5)
    m.fx(m.whoosh(.8, 900, 5200), at('weak11', .1), .25)
    ping('weak11', 0, 74, .3, .55)
    boom('weak12', 0, 1.1, 34, .68)
    for n in range(5):
        m.fx(m.knock(210), at('weak13', .5 + n * .55), .5, .5 * (-1) ** n)
    ping('weak13', 0, 76, .3, .58)
    m.fx(m.groan(2.2, 60, 50), at('weak14', .1), .9)
    ping('weak14', 0, 82, .4, .66)
    for n in range(8):
        m.fx(m.whoosh(.22, 2600, 7000), at('weak15', .2 + n * .33), .12)
    boom('weak16', 0, .8, 34, .5)
    # crushed
    m.fx(m.groan(3.4, 54, 74), at('crush1', .2), 1.2)
    for d in (1.2, 2.5):
        m.fx(m.crack(), at('crush1', d), .5)
    m.fx(m.groan(3.2, 80, 130), at('crush2', .3), 1.5)
    for d in (.8, 1.5, 2.2):
        m.fx(m.crack(), at('crush2', d), .8)
    crack_('crush3', 1.1, .9)
    m.fx(m.groan(2.0, 130, 60), at('crush3', .9), 1.5)
    crack_('crush4', .5, .9)
    m.fx(m.explosion(3), at('crush4', .6), .4)
    m.fx(m.rush(at('crush6') - at('crush5') + .6, 260, 3200), at('crush5'), .42)
    for n in range(5):
        m.fx(m.clank(160), at('crush5', .2 + n * .52), .3)
    for n in range(3):
        m.fx(m.bell(), at('crush6', .1 + n * .5), .5)
    m.fx(m.crowd(at('crush7') - at('crush6')), at('crush6'), .35)
    m.fx(m.ping(91, 2.), at('crush7', .2), .25)
    m.fx(m.clank(900), at('crush8', .1), .3)
    for n in range(12):
        m.fx(m.ping(88 + (n * 5) % 7, .5), at('crush9', .35 + n * .11), .16, .3)
    for n, note in enumerate(TUNE):
        m.fx(pluck(note), at('crush10', .15 + n * .21), .7, .1)
    m.fx(m.flames(at('crush11') - at('crush10')), at('crush10'), .2)
    m.fx(m.rush(1.0, 400, 4200), at('crush11', .7), .7)
    m.fx(m.rumble(2.6, 120), at('crush11', 1.2), .6)
    for n in range(26):
        m.fx(m.ping(90 + (n * 7) % 13, .35), at('crush12', .035 * n, .53), .16, (n % 7) / 3.5 - 1)
    m.fx(m.crack(), at('crush12', 0, .52), .9)
    m.fx(m.groan(3.4, 64, 42), at('crush13', .5), 1.2)
    m.fx(m.rush(3.6, 160, 1900), at('crush13', 1.0), .42)
    boom('crush13', 3.9, 1.1, 30)
    # on the ice
    m.fx(m.whoosh(2.4, 120, 1500, False), at('floe1', .7), .45)
    for n in range(7):
        m.fx(m.knock(90), at('floe2', .2 + n * .58), .35)
    m.fx(m.groan(2.0, 84, 76), at('floe2', .6), .4)
    for n in range(7):
        m.fx(m.tick(1000), at('floe3', .2 + n * .3), .4)
    boom('floe4', 0, .8, 40, .72)
    for n in range(10):
        m.fx(m.tick(1500 if n % 2 else 1200), at('floe5', .3 + n * .33), .25)
    ping('floe6', 0, 76, .3, .35)
    m.fx(m.flames(at('floe8') - at('floe7')), at('floe7'), .5)
    m.fx(m.ping(55, 3.), at('floe8', .6), .25)
    m.fx(m.ping(52, 3.), at('floe8', 2.0), .25)
    crack_('floe9', 0, .9, .40)
    m.fx(m.explosion(3), at('floe9', .02, .40), .5)
    for n in range(4):
        m.fx(m.rush(.7, 500, 3600), at('floe10', .3 + n * .85), .4, .3 * (-1) ** n)
    m.fx(m.boom(2, 42), at('isle1', .1), .6)
    for n in range(8):
        m.fx(m.tick(1400 if n % 2 else 1100), at('isle2', .2 + n * .25), .28)
    m.fx(m.horn(2.0, 88), at('isle3', .2), .25)
    ping('isle3', 0, 79, .35, .42)
    m.fx(m.crowd(2.6), at('isle4', .1), .45)
    for n in range(7):
        m.fx(m.tick(2200 + 100 * (n % 3)), at('isle4', 1.0 + n * .13), .3)
    boom('isle5', 0, .7, 38, .5)
    boom('isle6', 0, .7, 42, .5)
    for n in range(8):
        m.fx(m.ping(64 + 2 * n, .6), at('isle7', .4 + n * .24), .16)
    boom('isle7', 0, .8, 40, .40)
    # the boat
    ping('boat1', 0, 76, .3, .5)
    for n in range(7):
        m.fx(m.knock(260), at('boat2', .2 + n * .39), .5, -.4)
    for n in range(4):
        m.fx(m.whoosh(.5, 700, 2600, n % 2 == 0), at('boat3', .1 + n * .62), .22)
    for n in range(3):
        m.fx(m.knock(150), at('boat3', 0, .18 + .28 * n), .5)
    for n in range(8):
        m.fx(m.knock(80 + 12 * (n % 3)), at('boat4', .2 + n * .24), .55)
    ping('boat5', 0, 74, .25, .40)
    ping('boat5', 0, 70, .25, .66)
    m.fx(m.crowd(at('boat7') - at('boat6')), at('boat6'), .4)
    m.fx(m.whoosh(1.8, 300, 5200), at('boat7', .1), .4)
    ping('boat7', 0, 79, .3, .6)
    boom('boat8', 0, .9, 36, .42)
    ping('boat9', 0, 76, .3, .35)
    for n in range(17):
        m.fx(m.tick(1200), at('boat10', .15 + n * .06), .22)
    for n in range(4):
        m.fx(m.ping(79 + 2 * n, .7), at('boat10', n * .12, .5), .22)
    m.fx(m.groan(2.6, 62, 46), at('boat11', .4), .8)
    for n in range(6):
        m.fx(m.clank(760 + 60 * (n % 3)), at('boat12', .2 + n * .5), .35, .4 * (-1) ** n)
        m.fx(m.crack(), at('boat12', .22 + n * .5), .25)
    m.fx(m.rumble(at('boat15') - at('boat13'), 70), at('boat13'), .6)
    ping('boat13', 0, 83, .25, .45)
    m.fx(m.rush(at('boat15') - at('boat14') + .5, 90, 1400), at('boat14'), .55)
    boom('boat14', 0, .9, 28, .55)
    m.fx(m.explosion(4), at('boat15', -.55), .34)
    m.fx(m.rush(2.6, 300, 4200), at('boat15', -.4), .38)
    for n in range(6):
        m.fx(m.rush(.45, 600, 4200), at('boat15', .5 + n * .42), .35, .5 * (-1) ** n)
    ping('boat15', 0, 79, .35, .66)
    m.fx(m.horn(2.4, 98), at('boat16', .3), .3)
    ping('boat16', 0, 82, .4, .45)
    boom('boat17', 0, 1.1, 34, .66)
    # the mountains
    m.fx(m.crack(), at('climb1', .2), .4)
    boom('climb1', 0, .8, 38, .72)
    for n in range(8):
        m.fx(m.ping(60 + 3 * n, .6), at('climb2', .12 * n, .5), .18)
    boom('climb3', 0, .8, 40, .5)
    for n in range(9):
        m.fx(m.groan(.26, 300 + 30 * n, 420 + 30 * n), at('climb4', .15 + .22 * n), .5)
        m.fx(m.clank(1100), at('climb4', .40 + .22 * n), .14)
    m.fx(m.knock(100), at('climb5', .1), .6)
    boom('climb5', 0, .6, 46, .62)
    boom('climb5', 0, .6, 42, .80)
    boom('climb6', 0, .8, 34, .66)
    m.fx(m.heart(), at('climb7', .6), .9)
    m.fx(m.heart(), at('climb7', 2.2), .9)
    m.fx(m.whoosh(1.4, 200, 5200), at('climb7', 0, .86), .45)
    m.fx(m.rush(at('climb9') - at('climb8') + .2, 500, 6000), at('climb8') - .1, .42)
    m.fx(m.boom(2.6, 34), at('climb9', -.05), .8)
    m.fx(m.whoosh(.9, 1200, 200, False), at('climb9', -.05), .7)
    ping('climb9', 0, 82, .4, .5)
    m.fx(whistle(2.8), at('climb10', 0, .55), 1.0)
    m.fx(whistle(1.8), at('climb11', .1), .35)
    for n in range(8):
        m.fx(m.knock(110), at('climb12', .1 + n * .36), .35)
    for n in range(10):
        m.fx(m.knock(240), at('climb12', 1.95 + n * .17), .35, .4)
    for n in range(3):
        m.fx(m.knock(130), at('climb13', -.3 + n * .2), .9)
    m.fx(m.groan(.9, 190, 150), at('climb13', .25), .4)
    ping('climb14', 0, 70, .25, .3)
    for n in range(6):
        m.fx(m.explosion(2.4), at('climb15', .1 + n * .78), .34, .7 * (-1) ** n)
    # the hut
    m.fx(m.flames(at('wait4') - at('wait2')), at('wait2'), .35)
    boom('wait2', 0, .6, 42, .62)
    m.fx(m.heart(), at('wait3', .6), .8)
    for n in range(12):
        m.fx(m.tick(1500 if n % 2 else 1200), at('wait4', .2 + n * .5), .26)
    for n, share in enumerate((.42, .72, .92)):
        boom('wait5', 0, .8, 44 - 4 * n, share)
    m.fx(m.horn(2.4, 92), at('wait6', .3), .5)
    for n in range(7):
        m.fx(m.knock(66), at('wait6', .2 + n * .5), .35)
    boom('wait7', 0, .9, 40, .45)
    m.fx(m.horn(2.6, 92), at('wait8', .4, .6), .7)
    m.fx(m.crowd(1.6), at('wait9', .2), .2)
    m.fx(m.crowd(at('wait11') - at('wait10') + .6), at('wait10', .1), .9)
    ping('wait10', 0, 79, .4, .3)
    for n in range(22):
        m.fx(m.ping(62 + [0, 4, 7, 12][n % 4] + n // 8 * 2, .5), at('wait11', .045 * n, .45), .13, n / 11 - 1)
    # the quiet part, and the wreck
    m.fx(m.whoosh(1.1, 900, 4600), at('truth1', 0, .45), .35)
    for n in range(6):
        m.fx(m.ping(60 + 2 * n, .7), at('truth2', .2 * n, .42), .16)
    boom('truth3', 0, .7, 36, .62)
    for n in range(3):
        m.fx(m.bell(3., 392), at('truth4', .1 + .8 * n), .35, .4 * (n - 1))
    m.fx(m.bell(3.4, 330), at('found2', .3), .35)
    m.fx(m.rush(1.2, 300, 2600), at('found3', .7), .5)
    for n in range(4):
        m.fx(m.ping(88, 1.4), at('found3', 1.2 + n * .8), .26)
    m.fx(m.boom(2.6, 34), at('found4', 0, .5), .9)
    for n in range(9):
        m.fx(m.ping(64 + [0, 2, 4, 7, 9, 12, 14, 16, 19][n], 1.0), at('found5', .3 + n * .2), .20, n / 4.5 - 1)
    ping('found6', .2, 86, .25)
    boom('found6', 0, .6, 44, .28)
    m.fx(m.knock(90), at('found7', .1), .8)
    m.fx(m.knock(80), at('found7', 0, .5), 1.)
    boom('found7', 0, .9, 38, .6)
    boom('found8', .1, 1., 34)
    boom('end1', 0, .7, 40, .3)
    m.fx(m.rush(2.0, 200, 2000), at('end2', 0, .3), .5)
    boom('end2', 0, .7, 36, .3)
    m.fx(m.whoosh(.6), at('end3', 0), .3)
    m.fx(m.clank(900), at('end3', 0, .40), .3)
    for n, note in enumerate(TUNE[:5]):
        m.fx(pluck(note), at('end3', .12 * n, .70), .8)
    for n in range(3):
        m.fx(m.knock(90), at('end4', 0, .50 + .10 * n), .6)
    ping('end4', 0, 82, .45, .80)
    m.fx(m.whoosh(2.4, 160, 4200), at('end5', 0, .34), .5)
    boom('end5', 0, 1.1, 32, .80)
    for n, note in enumerate((62, 67, 71, 74, 79)):
        m.fx(pluck(note, 1.6), m.q[N('end5')][1] + .15 + .17 * n, .8)
