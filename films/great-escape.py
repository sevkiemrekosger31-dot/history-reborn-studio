"""The Great Escape. A long film: a camp with four traps against tunnels, and how each one was beaten. Units are feet, y = 0 is the ground."""
import functools
import math

import cv2
import numpy as np

from films import escape_camp as E
from studio.cut import GOLD, GREEN, H, MID, RED, SKY, W, WHITE, Art, Script, cl, eo, mix, shot_of, ss, tint

ID = 'great-escape'
TOPIC = 'The Great Escape'
TITLE = 'The Great Escape: How 76 Men Dug Out of a Tunnel-Proof Camp'
ABOUT = ('In March 1944, seventy-six Allied airmen crawled out of a German prison camp that was designed to make tunnels impossible: huts on stilts, sand that gave you away, microphones in the ground. '
         'This film cuts the camp open and follows the tunnel called Harry: the hidden door, the railroad, the air pump, a hundred tons of sand, and the mistake of about thirty feet. '
         'Distances inside the camp are simplified. Sources differ on how far short of the trees the tunnel was.')
TAGS = ['The Great Escape', 'Stalag Luft III', 'World War II', 'Tunnel Harry', 'How It Happened', 'Cutaway', 'Prison Escape', '1944', 'Documentary']
SOURCES = [
    ('Trapdoor closed in 20 seconds, 30-foot shaft, change stations, wire tapped into the camp power, tower 45 ft from the exit, 30 ft short of the trees, the cooler', 'https://www.pbs.org/wgbh/nova/greatescape/harr-nf.html'),
    ('Bed boards set the size of the tunnel, drain entrance, hockey sticks and ping-pong bats, 38 men out by 2 a.m., rope signals, photographs of Tom, milk cans still in place', 'https://dipsy.pbs.org/wgbh/nova/transcripts/3117_greatesc.html'),
    ('Microphones nine feet down, about 100 miles from Berlin, stove always lit, over 300 feet to the forest, digging in long johns, guard nearly fell in, 73 caught within two weeks', 'https://history.com/articles/great-escape-wwii-nazi-stalag-luft-iii'),
    ('Huts raised 24 inches, yellow sand, 98th tunnel, 200 men and 25,000 trips, frozen trapdoor, ten men an hour, roof fall around 1 a.m., 4:55 a.m., coldest March in thirty years, station entrance', 'https://en.wikipedia.org/wiki/Stalag_Luft_III'),
    ('Concrete under stoves and washrooms, Tom 260 ft long, trouser bags with a string, guards logged in and out, 87 men, reports of "shot while escaping"', 'https://warfarehistorynetwork.com/article/the-real-great-escape/'),
    ('Washroom drain under several feet of water, brick and concrete plinths, seat 13 with a hinge', 'https://www.b24.net/powGreatescape.htm'),
    ('Two 10-foot fences, warning wire 25 ft inside, 40-foot towers, theater built by the prisoners', 'https://www.b24.net/powStalag3.htm'),
    ('Archaeology: soil colors, sound test at 28 to 29 feet, Dick never found by the Germans, boot-heel stamp', 'https://www.researchgate.net/publication/318570767_%27For_You_the_War_is_Over%27_The_Archaeological_Record_of_Stalag_Luft_III_Escape_Attempts'),
    ('About a ton of sand for every meter of tunnel', 'https://www.cam.ac.uk/research/news/recreating-the-great-escape'),
    ('Three rooms at the foot of the shaft; the fourth tunnel, George, under the theater', 'https://www.thehistoryblog.com/?p=12724'),
    ('Bed boards still in place when Harry was dug up in 2011', 'https://iol.co.za/news/2011-11-22-great-escape-tunnel-unearthed/'),
    ('Dick excavated in 2003', 'https://archive.archaeology.org/1105/features/world_war_II_great_escape.html'),
    ('German officers in the front rows, camera film for the theater used for passports', 'https://www.historynet.com/?p=3034281'),
    ('A former gold-mine worker designed the tunnels; stopped about 10 meters short of the woods', 'https://blogs.icrc.org/cross-files/?p=19483'),
    ('Date-stamped papers, coldest winter in 30 years, American lookouts moved away, no motorcycle', 'https://www.history.co.uk/article/the-true-story-of-the-great-escape'),
    ('No Americans took part in the escape itself, many helped to plan and dig', 'https://www.army.mil/article/291351'),
    ('The motorcycle escape was made up for the film', 'https://slashfilm.com/stories/the-true-story-behind-the-great-escape'),
    ('The Statue of Liberty is 305 feet tall from the ground to the torch', 'https://home.nps.gov/stli/learn/historyculture/statue-statistics.htm'),
    ('Up to eight feet a day', 'https://www.worldhistory.org/article/3044/the-great-escape-from-stalag-luft-iii/'),
    ('Tens of thousands of soldiers and police searched', 'https://www.gov.uk/government/news/raf-officers-make-a-great-escape'),
    ('How the three got away: a Swedish ship, trains, a bicycle, the Pyrenees', 'https://www.pbs.org/wgbh/nova/greatescape/three.html'),
    ('Fifty murdered in small groups, memorial built by the prisoners', 'https://admin.cwgc.org:443/our-work/blog/legacy-of-liberation-the-true-story-of-the-great-escape/'),
    ('The original memorial still stands', 'https://www.atlasobscura.com/places/great-escape-prisoner-camp-museum-stalag-luft-3'),
]
N = Script([
    ('open1', 'Thirty feet below this guard,|a man is riding a *secret railroad.*', None, .30),
    ('open2', 'It has tracks. It has electric light.|It even has its own *air.*', None, .30),
    ('open3', 'And it leads out of a prison camp|that was built to make tunnels *impossible.*', None, .30),
    ('open4', 'Floors you can see under. Sand that *gives you away.*|Microphones in the ground.', None, .35),
    ('open5', 'So how did *seventy-six men*|dig their way out?', None, .60),

    ('camp1', '*Spring, 1943.* A prison camp,|about a hundred miles from Berlin.', 'Spring, nineteen forty-three. A prison camp, about a hundred miles from Berlin.', .30),
    ('camp2', 'It holds captured *airmen.*|Many have broken out of other camps before.', None, .30),
    ('camp3', 'So the Germans set four *traps*|for anyone who digs.', None, .35),
    ('camp4', 'Trap one: every hut stands on *stilts.*|A guard can look right under the floor.', None, .35),
    ('camp5', 'Trap two: the *sand.*|Gray on top. Bright *yellow* underneath.', None, .30),
    ('camp6', 'Drop one handful in the yard,|and everybody can *see* it.', None, .35),
    ('camp7', 'Trap three: *microphones.*|Nine feet down, all along the fence.', None, .35),
    ('camp8', 'And trap four: *distance.*|The trees are more than three hundred feet away.', None, .40),
    ('camp9', 'It looks perfect.|But the builders made *one mistake.*', None, .60),

    ('door1', 'Every hut has *stoves.*|And a stove is heavy.', None, .30),
    ('door2', 'So under the stoves, and under the washrooms,|there is solid *concrete.*', None, .30),
    ('door3', "It's the one place|where a guard *can't* look under the floor.", None, .40),
    ('door4', 'The man in charge of escapes|is a pilot named *Roger Bushell.*', None, .30),
    ('door5', "He doesn't want one tunnel.|He wants *three,* at the same time.", None, .30),
    ('door6', '*Tom. Dick.* And *Harry.*', None, .40),
    ('door7', 'Tom starts in a dark corner,|through the floor *by a chimney.*', None, .30),
    ('door8', 'Dick starts in a washroom *drain,*|under several feet of dirty water.', None, .30),
    ('door9', 'And Harry starts under a stove|that is *always hot.*', None, .30),
    ('door10', 'Lift it off, open the lid, climb in.|They can close it again in *twenty seconds.*', None, .60),

    ('down1', 'Then they go straight *down.*|Past the microphones.', None, .30),
    ('down2', '*Thirty feet.* So deep|that nobody up there can hear a thing.', None, .35),
    ('down3', 'At the bottom, three small rooms.|A store. A workshop. And an *air pump.*', None, .30),
    ('down4', 'The tunnel boss knows what he is doing.|Before the war, he worked in a *gold mine.*', None, .30),
    ('down5', 'The tunnel is *two feet* wide,|and two feet high.', None, .30),
    ('down5b', 'They dig in long underwear.|Yellow stains on a uniform would give them *away.*', None, .30),
    ('down6', 'Why two feet?|Because that is the size of a *bed board.*', None, .30),
    ('down7', 'The sand is so loose, it just falls *in.*|So every foot needs a wooden frame.', None, .30),
    ('down8', 'Every bed starts with about twenty boards.|By the end, it has *eight.*', None, .35),
    ('down9', 'The air comes through a pipe|made of old *milk cans.*', None, .30),
    ('down10', 'The pump? Canvas bags, *hockey sticks,*|and ping-pong paddles.', None, .30),
    ('down11', 'At first, their light is a wick|burning in *mutton fat.*', None, .30),
    ('down12', "Then they steal some wire,|and plug into the *camp's own power.*", None, .30),
    ('down13', 'And the railroad? Wooden rails,|and a cart pulled on a *rope.*', None, .30),
    ('down13b', 'It even has stations. Two of them,|named after squares in *London.*', None, .30),
    ('down13c', 'On a good day,|they gain *eight feet.*', None, .30),
    ('down14', 'Everything works.|Except for one thing: *all that sand.*', None, .60),

    ('sand1', 'Every three feet of tunnel|makes about one more *ton.*', None, .30),
    ('sand2', "In the end, it's more than a *hundred tons.*|Where do you hide that?", None, .35),
    ('sand3', 'They sew long, thin bags,|and wear them inside their *pants.*', None, .30),
    ('sand4', "Pull a string, and the sand runs out.|Shuffle your feet, and it's *gone.*", None, .30),
    ('sand5', 'A man with full bags *waddles.*|So they call them *penguins.*', None, .30),
    ('sand6', 'Two hundred penguins.|About *twenty-five thousand* trips.', None, .30),
    ('sand7', 'What do the guards see?|Men going for a *walk.*', None, .35),
    ('sand8', 'And the prisoners watch *them.* Every guard|who comes in is written down.', None, .60),

    ('tom1', 'By the end of summer, Tom is *260 feet* long.|Almost at the trees.', 'By the end of summer, Tom is two hundred sixty feet long. Almost at the trees.', .35),
    ('tom2', 'Then the guards *find* it.', None, .45),
    ('tom3', "It's the *ninety-eighth* tunnel|they have found in this camp.", None, .30),
    ('tom4', 'They take pictures. They celebrate.|They blow it *up.*', None, .60),
    ('tom5', 'They have no idea|there are *two more.*', None, .35),
    ('tom6', 'But Dick is in trouble, too.|The Germans are building right where it should *come out.*', None, .30),
    ('tom7', 'So Dick becomes a closet.|Now everything depends on *Harry.*', None, .40),
    ('tom8', 'And here is what the movie *changed.*', None, .30),
    ('tom9', 'Americans helped with all of this.|But that fall, they were *moved* to another compound.', None, .30),
    ('tom10', 'On the night of the real escape,|there is not one U.S. airman in the *tunnel.*', 'On the night of the real escape, there is not one American airman in the tunnel.', .35),
    ('tom11', 'And the motorcycle jump?|Made up. For *Hollywood.*', None, .60),

    ('win1', '*January, 1944.* They open Harry again.|But now there is *snow.*', 'January, nineteen forty-four. They open Harry again. But now there is snow.', .30),
    ('win2', "You can't hide yellow sand|on *white.*", None, .35),
    ('win3', 'So they look at the camp *theater.*|The prisoners built it themselves.', None, .30),
    ('win4', 'German officers love the shows.|They get the *front rows.*', None, .30),
    ('win5', 'In the back, *seat thirteen*|has a secret hinge.', None, .35),
    ('win6', 'And under the whole audience:|*tons* of yellow sand.', None, .40),
    ('win7', 'They even ask the Germans for *camera film,*|to take pictures of the plays.', None, .30),
    ('win8', 'The Germans say yes.|Most of it goes into fake *passports.*', None, .40),
    ('win8b', 'Others draw maps,|and make about *five hundred* compasses.', None, .35),
    ('win9', 'Meanwhile, Harry creeps forward.|Under the *fence.*', None, .30),
    ('win10', 'Under the *jail,* where they lock up|the men who try to escape.', None, .35),
    ('win11', 'By March, it is longer|than the *Statue of Liberty* is tall.', None, .35),
    ('win12', 'Stilts. Sand. Microphones. Distance.|All four traps: *beaten.*', None, .40),
    ('win13', 'Or so they *think.*', None, .70),

    ('night1', '*March 24, 1944.*|No moon, deep snow, freezing cold.', 'March twenty-fourth, nineteen forty-four. No moon, deep snow, freezing cold.', .30),
    ('night2', 'Two hundred men squeeze|into *one hut.*', None, .30),
    ('night2b', 'Some were picked for their skills.|The rest won a *lottery.*', None, .30),
    ('night3', "They can't wait for a warmer night.|Their fake papers are stamped with a *date.*", None, .35),
    ('night4', 'The plan: one man out,|every *minute.*', None, .35),
    ('night5', "The first man climbs up to the last lid,|and pushes. It *won't move.*", None, .35),
    ('night6', 'Frozen *solid.*|It takes an hour and a half to open.', None, .40),
    ('night7', 'At half past ten, he finally looks out.|And there are *no trees* around him.', None, .45),
    ('night8', 'The tunnel is *too short.*', None, .55),
    ('night9', 'About *thirty feet* too short.|And a watchtower is only forty-five feet away.', None, .35),
    ('night10', 'So they lay a *rope* to the trees.|Two tugs means: go.', None, .35),
    ('night10b', 'One by one, they ride out on the cart.|The trip takes about *three minutes.*', None, .30),
    ('night11', 'Not one man a minute now.|More like *ten an hour.*', None, .40),
    ('night12', 'Then, around midnight,|every light goes *out.*', None, .55),
    ('night13', 'Bombers are heading for *Berlin,*|so the camp shuts off the power.', None, .30),
    ('night14', 'And the tunnel|was running on *their* power.', None, .40),
    ('night15', 'Back to burning fat.|For almost an hour, *nobody* gets out.', None, .35),
    ('night16', 'Around one, part of the roof *falls in.*|They dig it clear.', None, .35),
    ('night17', 'By two, only *thirty-eight* men are out.', None, .40),
    ('night18', 'Then, just before *five,*|a guard comes walking through the snow.', None, .45),
    ('night19', 'He almost steps into the *hole.*', None, .60),
    ('night20', 'One *shot.*|And it is over.', None, .60),
    ('night21', 'But *seventy-six* men|are already gone.', None, .70),

    ('run1', 'Germany sends out tens of thousands|of *soldiers and police.*', None, .30),
    ('run2', "Many of the men miss their trains.|In the dark, they can't find the *station door.*", None, .30),
    ('run3', 'Within two weeks,|*seventy-three* are caught.', None, .35),
    ('run4', 'Two Norwegians hide on a ship,|and reach *Sweden.*', None, .30),
    ('run5', 'A Dutchman takes trains, a bicycle,|and a path over the mountains to *Spain.*', None, .30),
    ('run6', "That's all.|*Three* men get away.", None, .45),
    ('run7', 'Then comes an order from *Hitler.*', None, .45),
    ('run7b', 'He wants *all* of them dead.|His generals talk him down to a number.', None, .45),
    ('run8', '*Fifty* of the captured men are shot.|In secret, a few at a time.', None, .45),
    ('run9', 'Roger Bushell is one of them.', None, .45),
    ('run10', 'The reports say: "shot while escaping."|It was *murder.*', 'The reports say: shot while escaping. It was murder.', .80),

    ('after1', 'Back in the camp, the other prisoners|build a *memorial.*', None, .35),
    ('after2', "It's *still* there.", None, .50),
    ('after3', 'And then they go back|to *seat thirteen.*', None, .35),
    ('after4', 'This time, they dig right under the theater.|The fourth tunnel is called *George.*', None, .45),
    ('after5', 'In *2003,* archaeologists came looking for Dick.|The tunnel under the drain.', 'In two thousand three, archaeologists came looking for Dick. The tunnel under the drain.', .30),
    ('after6', 'In the whole war,|the Germans *never found it.*', None, .35),
    ('after7', 'The milk cans were still there,|lined up in the *sand.*', None, .30),
    ('after8', 'And a rubber *boot heel,*|carved into a German stamp.', None, .60),

    ('end1', 'So what beat a tunnel-proof camp?', None, .35),
    ('end2', 'Bed boards. Milk cans.|And two hundred men *going for a walk.*', None, .40),
    ('end3', 'And what beat *them?*|About thirty feet.', None, .60),
    ('end4', 'In *2011,* people dug down|to Harry again.', 'In twenty eleven, people dug down to Harry again.', .35),
    ('end5', 'And thirty feet below the ground,|many of the bed boards were *still holding.*', None, .90),
])
LINES = N.lines
CHAPTERS = {N('open1'): 'Thirty feet below the guards', N('camp1'): 'Four traps', N('door1'): 'The one mistake', N('down1'): 'A railroad made of beds', N('sand1'): 'Hiding a hundred tons',
            N('tom1'): 'Tunnel number ninety-eight', N('win1'): 'Seat thirteen', N('night1'): 'The night of March 24', N('run1'): 'Seventy-six on the run', N('after1'): 'What the Germans never found', N('end1'): 'Thirty feet'}
DAY = [(0, '#bccfc8'), (40, '#9dc2cf'), (130, '#5f97ba'), (300, '#437ba3')]
DUSK = [(0, '#c08a62'), (30, '#97665e'), (90, '#544a70'), (200, '#282c50')]
NIGHT = [(0, '#22355a'), (40, '#152241'), (130, '#0a1228'), (300, '#060a18')]
DAWN = [(0, '#8f8fae'), (30, '#566089'), (110, '#222c50'), (260, '#0e1530')]
DARK, COLD = (.42, .50, .76), dict(dark=.48, warm=(.82, .92, 1.18))
R = np.random.default_rng(44).random((400, 4))


# --- tools --------------------------------------------------------------------------
def big(f, key, text, colour=GOLD, size=150, sub=None, delay=.1, y=215, until=None, back=False):
    f.big(N(key), text, y, size, colour, sub, delay, None if until is None else N(until), back)


def title(f, i, text, sub='', x=110, y=215, size=180, colour=GOLD, delay=.1, sub_colour=WHITE):
    """A headline in the upper left corner, when the middle of the picture is taken."""
    k = ss(f.since(i, delay) / .14)
    if k <= 0 or f.clean or f.i != i:
        return
    f.s.text(text, x, y, size * (1 + .16 * (1 - eo(f.since(i, delay) / .22))), colour, k, align='l', outline=.08)
    if sub:
        f.s.text(sub, x + 4, y + size * .46, size * .40, sub_colour, k, align='l')


def part(f, i, share, span=.16):
    """0 to 1 at a share of line i's own length, so pictures stay with the words at any reading speed."""
    a, b = f.q[i]
    return ss((f.t - a - share * (b - a)) / span)


def when(f, i, share):
    a, b = f.q[i]
    return a + share * (b - a)


def outside(f, season='summer', time='day', way='harry', hut='skin', trees=True, gray=1.4):
    """Sky, camp and ground in one go."""
    night = time in ('night', 'dawn')
    f.sky(dict(day=DAY, dusk=DUSK, night=NIGHT, dawn=DAWN)[time], 1. if time == 'night' else .35 if time == 'dawn' else 0)
    tone = dict(day=None, dusk=(.92, .72, .66), night=DARK, dawn=(.56, .60, .84))[time]
    if trees:
        f.art(E.camp(season, way), tone=tone)
    if hut:
        f.art(E.barrack(hut == 'cut', season == 'winter'), tone=tone if hut == 'skin' else (.80, .78, .86) if night else None)
    if season == 'winter':
        E.ground(f, .8, **(COLD if time == 'night' else dict(dark=.62, warm=(.92, .96, 1.12)) if time == 'dawn' else dict(dark=.92)), gray=gray)
    else:
        E.ground(f, 0, **(COLD if night else dict(dark=.86, warm=(1.05, .92, .84)) if time == 'dusk' else {}), gray=gray)


def deep(f, dark=.55, snow=0.):
    """Only earth: for pictures down in the tunnel."""
    f.sky([(0, '#0a0a10'), (10, '#0a0a10')])
    E.ground(f, snow, dark=dark)


def snowing(f, n=150, a=.8, wind=6., top=None):
    """Snowflakes in screen space."""
    end = top or f.px(0, 0)[1]
    for u, v, s, q in R[:n]:
        y = (v + f.t * (.05 + .07 * s)) % 1 * (end + 20) - 10
        x = (u * W + f.t * wind * 9 * (.4 + s) + 26 * math.sin(f.t * 1.1 + q * 9)) % W
        f.s.dot(x, y, 1.6 + 3.2 * s * q, (.93, .96, 1), a * (.4 + .6 * q))


def badge(f, n, x, y, k=1., ok=0., r=46):
    """One of the four traps: a red number, or a green check when it is beaten. Pixels."""
    if k <= 0 or f.clean:
        return
    s = f.s
    q = r * (.6 + .4 * eo(k))
    s.dot(x, y, q + 7, (.02, .02, .04), .9 * k)
    s.dot(x, y, q, (.20, .66, .34) if ok > .5 else (.80, .13, .10), k)
    s.ring(x, y, q, WHITE, k, 5)
    if ok > .5:
        c = s.c
        c.set_source_rgba(1, 1, 1, k)
        c.set_line_width(11 * q / 46)
        c.move_to(x - .42 * q, y + .02 * q)
        c.line_to(x - .10 * q, y + .36 * q)
        c.line_to(x + .46 * q, y - .32 * q)
        c.stroke()
    else:
        s.text(str(n), x, y + q * .42, q * 1.2, WHITE, k, outline=0, shadow=False)


def ring(f, x, y, rx, ry, colour=RED, k=1., w=9):
    """A hand-drawn looking ring that closes around a world point."""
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


def span(f, a, b, text, colour=GOLD, k=1., size=64, w=9, dy=-24):
    """A measuring arrow with two heads between two world points."""
    if k <= 0:
        return
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    f.arrow(m, a, colour, w, k)
    f.arrow(m, b, colour, w, k)
    f.label(text, *m, size, colour, k, dy=dy)


def panels(f, painters, ks, gap=16, top=0, bottom=H):
    """Several pictures side by side, each with its own camera. painters draw on a fresh frame; ks slide them in."""
    f._bake()
    n = len(painters)
    wide = (W - gap * (n - 1)) // n
    out = np.full((H, W, 3), 12, np.uint8)
    for j, (paint, k) in enumerate(zip(painters, ks)):
        if k <= 0:
            continue
        g = type(f)(f.scene, f.t, 30)
        g.clean = f.clean
        paint(g)
        g._bake()
        x = j * (wide + gap)
        shift = int((1 - eo(k)) * H * (-1 if j % 2 else 1))
        y0, y1 = max(top, shift), min(bottom, H + shift)
        if y1 > y0:
            m = (W - wide) // 2
            out[y0:y1, x:x + wide] = g.img[y0 - shift:y1 - shift, m:m + wide]
    f.img = out


def crouch(f, x, y=0., torch=None, wear='guard', face=-1):
    """A guard on one knee, looking under a floor."""
    with f.world() as p:
        E.man(p, x, y, 5.8, wear, face=face, leg=(88, -86), leg2=(14, -104), arm=(66, 8), arm2=(26, 40), lean=26, nod=4)
        if torch:
            q = (x + face * 3.0, y + 2.1)
            p.box(q[0] - .5, q[1] - .16, q[0] + .5, q[1] + .16, '#2a2d34', edge=E.INK, ew=.05)
    if torch:
        E.light(f, x + face * 3.5, y + 2.1, *torch, half=.17, a=.42)


# --- shots --------------------------------------------------------------------------
def s_open(f, i0):
    c, i, t = N, f.i, f.t
    if i in (c('open1'), c('open2')):
        x = 106 + 4.6 * t                                       # the man on the cart
        cx, cy, z = f.track([(0, (112, -15.9, 22.5)), ((c('open2'), -.1), (112, -28.9, 78))], 1.2)
        if i == c('open2'):
            cx = mix(cx, x + 1.5, f.k(i, -.1, 1.0))
        f.view(cx, cy, z * (1 + .008 * min(t, 4)))
        outside(f, 'winter', 'night', hut=None)
        E.tunnel(f, -10, 336)
        with f.world() as p:
            E.rider(p, x, t=t)
            if z < 60:
                E.man(p, 109 + 1.7 * t, .8, 6.1, 'guard', rifle=1, **E.walk(t, .8, 4.2))
        E.light(f, 96, 37, 113 + 1.7 * t, 0, half=.16, a=.20)
        f.bloom(.55, 165)
        snowing(f)
        if i == 0:
            k = 1 - f.k(1, -.2, .2)
            span(f, (80, -1.4), (80, -27.4), '', WHITE, k, w=8)
            f.label('30 FEET', 78.4, -9, 74, WHITE, k)
            f.big(0, 'SECRET RAILROAD', 560, 150, GOLD, 'UNDER A PRISON CAMP', -.3)
        else:
            a, b, e = part(f, i, .05), part(f, i, .35), part(f, i, .72)
            f.arrow((cx - 7.6, -31.9), (cx - 6.8, -30.05), WHITE, 9, a)
            f.label('TRACKS', cx - 7.6, -32.75, 72, WHITE, a, dy=20)
            lx = round((cx + 4 - 5) / 10) * 10 + 5
            f.arrow((cx + 1, -25.2), (lx - .5, -28.1), GOLD, 9, b)
            f.label('ELECTRIC LIGHT', cx + 1, -24.7, 72, GOLD, b)
            f.arrow((cx + 8, -31.9), (cx + 7.2, -30.7), SKY, 9, e)
            f.label('AIR', cx + 8, -32.75, 72, SKY, e, dy=20)
            with f.world() as p:
                for n in range(16):
                    u = (R[n][0] + t * .5) % 1
                    p.disc(cx - 11 + 22 * u, -30.36 + .10 * math.sin(n + t * 5), .055, '#bfefff', e)
        return
    if i == c('open3'):
        f.view(*f.track([(c('open2'), (120, -20, 22)), (c('open3'), (165, 6, 4.75))], 1.6), 500)
        outside(f, 'winter', 'night', hut='cut')
        E.shaft(f)
        E.tunnel(f, 1, 336)
        E.light(f, 291, 35, 330 + 26 * math.sin(t * .7), 0, half=.09, a=.24)
        E.light(f, 108, 24, 70 + 20 * math.sin(t * .6 + 1), 0, half=.09, a=.2)
        f.bloom(.6, 160)
        snowing(f, 90)
        big(f, 'open3', 'TUNNEL-PROOF?', WHITE, 160, delay=1.0)
        return
    if i == c('open4'):
        def under(g):
            g.view(14.5, 3.2, 36, 560)
            g.sky(DAY)
            E.ground(g)
            g.art(E.door('plain'))
            crouch(g, 19.5, torch=(-6, 1.0))

        def spill(g):
            g.view(0, 2.2, 62, 640)
            g.sky(DAY)
            E.ground(g)
            u = g.since(i, 1.2)
            with g.world() as p:
                E.man(p, -2.6, 0, 6, 'blue', arm=(74, 6), arm2=(-8, 10))
                E.heap(p, 1.2, 0, 3.2 * ss(u / 1.6), .55 * ss(u / 1.6))
                for a, b, e, h in R[:40]:
                    v = (a + g.t * 1.3) % 1
                    p.disc(.6 + .9 * b, 3.9 - 3.7 * v * v, .05 + .05 * e, '#f7cf5c')

        def ears(g):
            g.view(0, -4, 50, 560)
            g.sky(NIGHT, 1)
            E.ground(g, **COLD)
            with g.world() as p:
                E.fence(p, -3, back=3)
                E.mike(p, 0, -9, g.t, 1.4, reach=6)
        ks = part(f, i, -.02, .3), part(f, i, .36, .3), part(f, i, .74, .3)
        panels(f, (under, spill, ears), ks)
        for n, (word, k) in enumerate(zip(('STILTS', 'YELLOW SAND', 'MICROPHONES'), ks)):
            f.s.text(word, 315 + 645 * n, 150, 92, (GOLD, GOLD, RED)[n], k, fit=560)
        return
    # men come out of the ground, one after another
    u = f.since(i)
    f.view(mix(338, 344, f.k(i, 0, 3)), 2, 15, 640)
    outside(f, 'winter', 'night', hut=None)
    E.tunnel(f, 200, 335)
    E.shaft(f, 336, E.FLOOR, .8)
    with f.world() as p:
        p.lamp(336, 1.5, 9, (1, .8, .45), .7)
        for n in range(12):
            v = u * 1.5 - n * .42
            if v > 0:
                x = 336 + 1 + 9 * v
                E.man(p, x, .8, 5.9, ('civil', 'suit', 'greatcoat')[n % 3], hair=n % 4, skin=n % 4, lean=14, **E.walk(f.t, 1.15, 9, n))
            E.rider(p, 334 - 8 * ((n * .9 - u * 1.4) % 11), t=f.t, wear=('civil', 'suit')[n % 2])
    f.bloom(.55, 160)
    snowing(f, 110)
    f.hud('GOT OUT', str(int(min(76, 76 * eo(u / 1.7)))), 'MEN')
    big(f, 'open5', 'HOW?', GOLD, 190, delay=1.4)


def s_camp(f, i0):
    c, i, t = N, f.i, f.t
    if i in (c('camp1'), c('camp3'), c('camp8')):
        k = f.k(i0, 0, 4.5)
        if i == c('camp1'):
            f.view(mix(60, 130, k), 8, mix(7.6, 5.4, k), 520)
        elif i == c('camp3'):
            f.view(160, 2, mix(5.2, 4.75, f.k(i, -.2, 1.5)), 480)
        else:
            f.view(170, 2, 4.9, 540)
        outside(f, 'summer', 'day', hut='skin' if i == c('camp1') else 'cut')
        with f.world() as p:
            for n in range(11):
                x = 14 + 4.4 * n + 6 * math.sin(t * .24 + n * 2.1)
                E.man(p, x, 0, 6, ('blue', 'knit', 'gray')[n % 3], hair=n % 4, face=1 if math.cos(t * .24 + n * 2.1) > 0 else -1, **E.walk(t, .7, 4.6, n))
            for x in (118, 262, 306):
                E.man(p, x + 7 * math.sin(t * .3 + x), 0, 6.2, 'guard', rifle=1, face=1 if math.cos(t * .3 + x) > 0 else -1, **E.walk(t, .7, 4.6, x))
        if i == c('camp1'):
            big(f, 'camp1', 'STALAG LUFT III', WHITE, 150, 'SPRING 1943')
        elif i == c('camp3'):
            for n, (x, y) in enumerate(((-24, -8), (36, -8), (87, -14), (228, 26))):
                a = f.k(i, .35 + .32 * n, .25)
                badge(f, n + 1, *f.px(x, y), a, r=50)
            big(f, 'camp3', '4 TRAPS', RED, 170, delay=1.2)
        else:
            k = part(f, i, .32, .7)
            badge(f, 4, 170, 160, 1, r=62)
            span(f, (8, 22), (mix(20, 364, k), 22), '', GOLD, k, w=11)
            f.label('MORE THAN 300 FEET', 186, 28, 110, GOLD, part(f, i, .55))
        return
    if i == c('camp2'):
        f.view(mix(26, 34, f.k(i, 0, 5)), 6.4, 24, 600)
        outside(f, 'summer', 'day')
        with f.world() as p:
            for n, (x, wear, face) in enumerate(((8, 'blue', 1), (13, 'knit', -1), (22, 'gray', 1), (27, 'blue', -1), (31.5, 'greatcoat', -1), (42, 'knit', 1), (47, 'usa', -1), (54, 'blue', 1))):
                a = 6 * math.sin(t * 1.4 + n * 2)
                E.man(p, x, 0, 6, wear, face=face, hair=n % 4, skin=(n * 3) % 4, arm=(30 + a if n % 2 else 12, 60 if n % 3 == 1 else 18), arm2=(-12, 20), nod=a * .4)
        big(f, 'camp2', 'CAPTURED AIRMEN', WHITE, 130, y=190)
        k = part(f, i, .5, .3)
        for x in (13, 27, 42, 54):
            f.arrow((x, 12.4), (x, 7.4), GOLD, 11, k)
        f.tag('ESCAPED BEFORE', 34, 14.2, GOLD, k, 62, 'c')
        return
    if i == c('camp4'):
        f.view(mix(3, 7, f.k(i, 0, 4)), 4.4, 41, 580)
        f.sky(DAY)
        E.ground(f)
        f.art(E.door('plain'))
        with f.world() as p:
            E.man(p, -3.6, 2.3, 5.9, 'blue', arm=(20, 40), face=1)
            E.man(p, 1.4, 2.3, 5.9, 'knit', arm=(40, 60), face=-1, hair=1)
        crouch(f, 20.5, torch=(-13, .9))
        f.bloom(.3, 200)
        badge(f, 1, 170, 150, 1, r=62)
        k = part(f, i, .30)
        f.arrow((-1.6, -2.0), (-6.8, .1), GOLD, 11, k)
        f.arrow((1.6, -2.0), (6.8, .1), GOLD, 11, k)
        f.label('STILTS', 0, -3.4, 92, GOLD, k)
        return
    if i in (c('camp5'), c('camp6')):
        if i == c('camp5'):
            f.view(1.5, -1.6, mix(50, 54, f.k(i, 0, 4)), 520)
            f.sky(DAY)
            f.art(E.camp('summer'), -40, 0)
            E.ground(f)
            u = .5 + .5 * math.sin(t * 2.2)
            with f.world() as p:
                p.poly([(-3.4, .1), (-2.9, -3.6), (.6, -3.9), (1.2, .1)], '#7a4f1a')
                p.poly([(-3.4, .1), (-3.25, -1.4), (1.05, -1.4), (1.2, .1)], '#56503f')
                E.heap(p, 4.4, 0, 5.2, 1.9)
                E.man(p, -5.2, 0, 6, 'blue', arm=(58 + 10 * u, 4), arm2=(34 + 10 * u, 8), lean=14 + 8 * u, face=1)
                with p.at(-1.7, -.2 + 1.2 * u, 28 - 16 * u):
                    p.line([(0, 0), (0, 3.6)], E.INK, .26)
                    p.line([(0, 0), (0, 3.6)], '#a87a45', .17)
                    p.poly([(-.42, .1), (.42, .1), (.36, -1.0), (0, -1.35), (-.36, -1.0)], '#8d97a3', edge=E.INK, ew=.05)
            badge(f, 2, 170, 150, 1, r=62)
            a, b = part(f, i, .42), part(f, i, .70)
            f.label('GRAY', 9.4, -.95, 78, WHITE, a, 'l')
            f.label('YELLOW', 9.4, -4.6, 118, GOLD, b, 'l')
            return
        f.view(mix(1, 2.5, f.k(i, 0, 3)), 2.1, 56, 640)
        f.sky(DAY)
        f.art(E.camp('summer'), -70, 0)
        E.ground(f)
        u = f.since(i, .25)
        with f.world() as p:
            E.heap(p, -1.6, 0, 3.6 * ss(u / 1.0), .62 * ss(u / 1.0))
            for a, b, e, h in R[:46]:
                v = a + u * 1.1
                if v % 1 < .98 and u < 1.6 and v > 0:
                    p.disc(-2.2 + 1.1 * b, 3.8 - 3.6 * (v % 1) ** 2, .05 + .05 * e, '#f7cf5c')
            E.man(p, -5.0, 0, 6, 'knit', arm=(72, 6), arm2=(-8, 10), hair=1)
            E.man(p, 8.6 - .8 * f.k(i, .8, .5), 0, 6.2, 'guard', rifle=1, face=-1, arm=(12 + 62 * f.k(i, 1.0, .25), 4), arm2=(-8, 14), lean=8 * f.k(i, 1.0, .25))
        ring(f, -1.6, .25, 190, 78, RED, f.k(i, 1.1, .4))
        big(f, 'camp6', 'BUSTED', RED, 170, delay=1.35)
        return
    if i == c('camp7'):
        f.view(mix(84, 90, f.k(i, 0, 4)), -4.6, 31, 540)
        f.sky(DAY)
        f.art(E.camp('summer'))
        E.ground(f, dark=.8)
        k = part(f, i, .30, .3)
        with f.world() as p:
            E.man(p, 106 - 1.4 * f.since(i), 0, 6.2, 'guard', rifle=1, face=-1, **E.walk(t, .8, 4.6))
            for n, x in enumerate((70, 87.5, 105)):
                E.mike(p, x, -9, t + n * .4, 1.7, k * (1 if n == 0 else .45), 9 if n == 0 else 5)
            q = 66.4                                            # somebody digs too close to the surface
            p.box(50, -10.4, q, -8.2, '#3a2412')
            E.prone(p, q - 6.0, -9.5, 5.6, 'johns', arm=(166 + 12 * math.sin(t * 7), 6), arm2=(172, 6))
            for a, b, e, h in R[:18]:
                v = (a + t * 1.6) % 1
                p.disc(q - 1.4 * v, -8.8 - 1.2 * b - .4 * v, .10, '#f7cf5c')
        f.bloom(.3, 190)
        badge(f, 3, 170, 150, 1, r=62)
        span(f, (96.4, -.3), (96.4, -8.8), '', GOLD, part(f, i, .45), w=9)
        f.label('9 FEET', 98.0, -5.4, 84, GOLD, part(f, i, .45), 'l')
        big(f, 'camp7', 'MICROPHONES', RED, 130, delay=.7)
        return
    # one mistake: down to the block under the stove
    f.view(*f.track([(i0, (165, 4, 4.75)), (i, (-8, 1.6, 30))], 1.7), 540)
    outside(f, 'summer', 'day', hut='cut')
    k = part(f, i, .62, .3)
    ring(f, 0, -.1, 118, 98, RED, k, 12)
    f.arrow((13, -8.4), (3.9, -1.2), RED, 15, k)
    big(f, 'camp9', 'ONE MISTAKE', RED, 160, delay=(f.q[i][1] - f.q[i][0]) * .62)



def room(f, kind, time='day'):
    """One of the four close rooms, on its ground."""
    f.sky(dict(day=DAY, dusk=DUSK, night=NIGHT)[time], 1. if time == 'night' else 0)
    E.ground(f, 0, **(COLD if time == 'night' else dict(dark=.9)))
    f.art(E.door(kind), tone=(.78, .74, .80) if time == 'night' else None)


def sump(p, water=1., slab=0., t=0.):
    """The drain in the washroom floor, with the secret slab at its side."""
    p.box(-1.35, -1.9, 1.35, 2.3, '#77746c', edge=E.INK, ew=.08)
    p.box(-1.1, -1.65, 1.1, 2.3, '#2b2a28')
    p.box(1.1, -2.8, 3.2, 1.0, '#24160c') if slab > .02 else None
    if slab > .02:
        for n in range(8):
            p.box(1.2, -2.8 + n * .48, 3.1, -2.8 + n * .48 + .44, E.WOOD[n % 4])
    p.box(1.0, -1.5 + 2.6 * slab, 1.34, .9 + 2.6 * slab, '#c9c4b6', edge=E.INK, ew=.06)
    if water > 0:
        y = mix(-1.6, 1.2, water)
        q = [(x, y + .05 * math.sin(x * 5 + t * 3)) for x in np.linspace(-1.1, 1.0 + .1 * (slab > .02), 14)]
        p.poly(q + [(1.0, -1.65), (-1.1, -1.65)], '#6d6a3a', .92)
        p.line(q, '#b9b67a', .08)
    for x in np.arange(-1.0, 1.05, .4):
        if slab <= .02:
            p.line([(x, 2.18), (x, 2.42)], '#3b4046', .13)


def table(p, x, y, w=5.4, h=2.6):
    p.box(x - w / 2, y + h - .22, x + w / 2, y + h, '#a5713f', edge=E.INK, ew=.06)
    for s in (-1, 1):
        p.box(x + s * (w / 2 - .4) - .13, y, x + s * (w / 2 - .4) + .13, y + h - .2, '#7a5230', edge=E.INK, ew=.05)


def s_door(f, i0):
    c, i, t = N, f.i, f.t
    if i == c('door1'):
        f.view(mix(-.6, 0, f.k(i, 0, 3)), 6.0, mix(66, 70, f.k(i, 0, 3)), 560)
        room(f, 'plain')
        with f.world() as p:
            p.line([(0, 6.4), (0, 17)], '#17181c', .46)
            p.line([(0, 6.4), (0, 17)], '#3b3f48', .36)
            E.stove(p, 0, 2.3, 4.3, .85 + .15 * math.sin(t * 9))
            p.poly([(-.62, 6.62), (.52, 6.62), (.42, 7.35), (-.5, 7.35)], '#8d97a3', edge=E.INK, ew=.05)
            p.line([(-.5, 7.2), (-.05, 7.75), (.4, 7.2)], '#22252b', .08)
            p.line([(.5, 6.9), (.95, 7.25)], '#8d97a3', .14)
            E.man(p, -3.3, 2.3, 5.9, 'blue', arm=(66 + 4 * math.sin(t * 3), 10), arm2=(56, 14))
            E.man(p, 3.4, 2.3, 5.9, 'knit', face=-1, arm=(58, 16), arm2=(66 + 4 * math.sin(t * 2.6), 6), hair=1, skin=1)
        f.puffs(.9, 7.3, 7, 1.8, .3, .32, '#f4f7fa', .4, .5, seed=2)
        f.bloom(.5, 170)
        big(f, 'door1', 'HEAVY', GOLD, 160, delay=(f.q[i][1] - f.q[i][0]) * .55)
        return
    if i == c('door2'):
        f.view(mix(-36, -30, f.k(i, 0, 4)), .8, 24, 520)
        outside(f, 'summer', 'day', hut='cut')
        a, b, e = part(f, i, .10), part(f, i, .38), part(f, i, .72)
        for x, k in ((-70, a), (-42, a), (-28, a), (-14, a), (0, a), (-56, b)):
            w = 5.0 if x == -56 else 2.2
            with f.world() as p:
                p.box(x - w, -2.6, x + w, 2, GOLD, .55 * k, edge=GOLD, ew=.28)
        f.arrow((-28, -8.6), (-28, -3.0), WHITE, 13, a)
        f.label('STOVE', -28, -11.6, 84, WHITE, a)
        f.arrow((-56, -8.6), (-56, -3.0), WHITE, 13, b)
        f.label('WASHROOM', -56, -11.6, 84, WHITE, b)
        big(f, 'door2', 'SOLID CONCRETE', WHITE, 140, delay=(f.q[i][1] - f.q[i][0]) * .72)
        return
    if i == c('door3'):
        f.view(mix(7, 5, f.k(i, 0, 3.4)), 3.0, 44, 540)
        room(f, 'stove')
        with f.world() as p:
            E.stove(p, 0, 2.3, 4.3, .9)
            k = f.k(i, .3, .4)
            p.box(-2.4, -2.6, 2.4, 2., GOLD, .22 * k, edge=GOLD, ew=.12 * k + .01)
        crouch(f, 19.2, torch=(2.7, .9))
        f.bloom(.3, 200)
        big(f, 'door3', 'NOTHING TO SEE', WHITE, 130, delay=.9, y=200)
        return
    if i == c('door4'):
        f.view(mix(.8, 0, f.k(i, 0, 4)), 6.4, mix(74, 78, f.k(i, 0, 4)), 590)
        room(f, 'plain', 'night')
        with f.world() as p:
            p.box(-14, 2.3, 14, 10.4, '#05040a', .40)
            p.lamp(0, 8.4, 8.5, (1, .82, .46), .62)
            for x, wear, face, sk in ((-4.3, 'knit', 1, 1), (4.4, 'gray', -1, 0)):
                E.man(p, x, 2.3, 5.9, wear, face=face, arm=(48, 26), arm2=(20, 30), lean=12, nod=10, skin=sk, hair=sk + 1)
            table(p, 0, 2.3)
            E.man(p, -.6, 2.3, 6.3, 'blue', arm=(52 + 5 * math.sin(t * 2.2), 34), arm2=(-44, -20), hair=0, nod=8)
            table(p, 0, 2.3)
            p.poly([(-2.1, 4.92), (2.0, 4.92), (2.3, 5.02), (-1.8, 5.02)], '#f4ecd6', edge=E.INK, ew=.04)
            p.line([(0, 10.4), (0, 9.3)], '#17130f', .05)
            p.poly([(-.7, 9.0), (.7, 9.0), (.25, 9.4), (-.25, 9.4)], '#3b4a3f', edge=E.INK, ew=.05)
            p.disc(0, 8.95, .2, '#fff4cf')
            p.lamp(0, 8.8, 2.4, (1, .82, .46), .8)
        f.bloom(.5, 175)
        big(f, 'door4', 'ROGER BUSHELL', WHITE, 130, 'HIS CODE NAME: BIG X', delay=.7, y=165)
        return
    if i == c('door5'):                                        # the plan on his table
        f.view(0, 0, 1)
        f.sky([(-600, '#2a1c10'), (600, '#4a3018')])
        with f.world() as p:
            for n in range(9):
                p.line([(-960, -480 + 122 * n), (960, -470 + 122 * n)], '#22150b', 5, .7)
            with p.at(0, -52, -1.4, .92):
                p.poly([(-690, -395), (700, -400), (690, 385), (-700, 395)], '#efe3c4', edge='#8a7448', ew=4)
                for a, b, e, h in R[:60]:
                    p.disc(-680 + 1360 * a, -390 + 770 * b, 3 + 16 * e, '#d8c69a', .25)
                ink = '#3a2f24'
                for x in range(-600, 640, 66):                  # trees around the camp
                    for y in (330, -345):
                        p.poly([(x - 20, y - 18), (x + 20, y - 18), (x, y + 26)], '#7f9468', .75, edge=ink, ew=2)
                for y in range(-280, 300, 66):
                    for x in (-630, -575):
                        p.poly([(x - 20, y - 18), (x + 20, y - 18), (x, y + 26)], '#7f9468', .75, edge=ink, ew=2)
                p.box(-480, -290, 560, 270, None, edge=ink, ew=5)
                p.box(-462, -272, 542, 252, None, edge=ink, ew=2)
                for a in range(4):
                    for b in range(3):
                        p.box(-400 + a * 190, -190 + b * 130, -270 + a * 190, -140 + b * 130, '#c9ad78', edge=ink, ew=3)
                p.box(300, 200, 420, 240, '#b98a6a', edge=ink, ew=3)
                k = [part(f, i, .52 + .13 * n, .5) for n in range(3)]
                for n, (a, b) in enumerate((((-400, -165), (-590, -165)), ((-400, -35), (-590, -35)), ((-15, 120), (-15, 345)))):
                    if k[n] > 0:
                        e = (mix(a[0], b[0], k[n]), mix(a[1], b[1], k[n]))
                        p.line([a, e], (.80, .13, .10), 13, dash=[26, 20])
                        p.disc(*a, 17, (.80, .13, .10))
                        p.disc(*e, 11, (.80, .13, .10))
                with p.at(mix(700, 420, f.k(i, 0, .6)), mix(-560, -330, f.k(i, 0, .6)), 34):   # his pencil
                    p.box(-15, 0, 15, 420, '#e0a92c', edge=E.INK, ew=4)
                    p.poly([(-15, 420), (15, 420), (0, 470)], '#f0d8a8', edge=E.INK, ew=4)
        f.veil('#1a0f06', .12)
        big(f, 'door5', '3 TUNNELS', RED, 160, delay=(f.q[i][1] - f.q[i][0]) * .50, y=170)
        return
    if i == c('door6'):
        ks = [part(f, i, s, .25) for s in (-.05, .26, .58)]

        def one(kind, y):
            def paint(g):
                g.view(0, 3.0, 46, 560)
                room(g, kind)
                with g.world() as p:
                    if kind == 'stove':
                        E.stove(p, 0, 2.3, 4.3, .9)
                    elif kind == 'drain':
                        sump(p, 1., 0., t)
                    p.box(-1.2, -30, 1.2, -2.6 if kind != 'drain' else -2.7, '#24160c', .9)
                    p.line([(-1.2, -2.7), (-1.2, -30)], GOLD, .12)
                    p.line([(1.2, -2.7), (1.2, -30)], GOLD, .12)
            return paint
        panels(f, [one('corner', 0), one('drain', 0), one('stove', 0)], ks)
        for n, (word, k) in enumerate(zip(('TOM', 'DICK', 'HARRY'), ks)):
            f.s.text(word, 315 + 645 * n, 240, 170, GOLD, k, fit=560)
        return
    if i == c('door7'):
        f.view(*f.track([(i, (0, 4.4, 44)), ((i, .9), (.6, 3.0, 60))], 1.4), 540)
        room(f, 'corner', 'night')
        k = f.k(i, 1.5, .7)
        with f.world() as p:
            p.box(-2.3, 2.02, .3, 2.34, '#c9c4b6') if k <= 0 else None
            p.box(-2.0, -2.6, 0, 2.3, '#24160c', k)
            for n in range(9):
                p.box(-1.9, -2.55 + n * .53, -.1, -2.55 + n * .53 + .49, E.WOOD[n % 4], k)
            with p.at(-2.2, 2.32, 78 * k):
                p.box(0, -.28, 2.3, 0, '#b5b1a4', edge=E.INK, ew=.06)
            E.man(p, -4.6, 2.3, 5.9, 'knit', arm=(40 + 20 * k, 20), arm2=(30, 20), lean=18, nod=14, hair=1)
            q = f.k(i, 2.0, .9)
            if q > 0:
                with p.clip([(-2, -3), (0, -3), (0, 9), (-2, 9)]):
                    E.man(p, -1, mix(-3.2, -3.2, q), 5.4, 'blue', arm=(150, 10), arm2=(140, 20))
            p.lamp(-4.0, 6.0, 5, (1, .8, .46), .35)
        f.bloom(.4, 180)
        ring(f, -1, 2.2, 150, 80, GOLD, f.k(i, .5, .4) * (1 - f.k(i, 1.4, .3)))
        title(f, i, 'TOM', 'BY A CHIMNEY', delay=.0)
        return
    if i == c('door8'):
        f.view(0, 1.9, mix(56, 66, f.k(i, 0, 4)), 540)
        room(f, 'drain')
        d = when(f, i, .62)
        low = ss((t - d) / 1.0)
        with f.world() as p:
            sump(p, mix(1., .12, low), ss((t - d - .8) / .6), t)
            E.man(p, -3.6, 2.3, 5.9, 'blue', arm=(44 + 20 * abs(math.sin(t * 2.4)), 14), arm2=(36, 20), lean=26, nod=16, leg=(20, -40), leg2=(-8, -36))
            with p.at(-1.9 + .3 * math.sin(t * 2.4), 3.0 + .5 * abs(math.sin(t * 2.4)), -20):
                p.poly([(-.35, 0), (.35, 0), (.45, .75), (-.45, .75)], '#8d97a3', edge=E.INK, ew=.05)
        k = part(f, i, .42)
        f.arrow((5.4, -.6), (1.5, -.3), SKY, 12, k)
        f.label('DIRTY WATER', 5.7, -.9, 74, SKY, k, 'l')
        title(f, i, 'DICK', 'UNDER A DRAIN', delay=.0)
        return
    if i == c('door9'):
        f.view(0, 2.2, mix(50, 60, f.k(i, 0, 3)), 560)
        room(f, 'stove')
        with f.world() as p:
            p.box(-1.2, -2.6, 1.2, 2.3, '#24160c', .55)
            for s in (-1.2, 1.2):
                p.line([(s, 2.2), (s, -14)], GOLD, .10, 1, dash=[.5, .35])
            p.line([(0, 6.6), (0, 17)], '#17181c', .46)
            p.line([(0, 6.6), (0, 17)], '#3b3f48', .36)
            E.stove(p, 0, 2.3, 4.3, .9 + .1 * math.sin(t * 11))
            p.lamp(0, 4, 5.5, (1, .45, .1), .35 + .06 * math.sin(t * 13))
            E.man(p, 5.4 + .9 * f.k(i, 1.0, .4), 2.3, 6, 'guard', face=-1, arm=(60 - 70 * f.k(i, 1.0, .3), 20), arm2=(-20, 30), lean=6 - 16 * f.k(i, 1.0, .3))
        f.fire(0, 6.7, 10, .8, .7, .22, .6)
        f.bloom(.6, 160)
        title(f, i, 'HARRY', 'UNDER A HOT STOVE', delay=.0)
        if f.since(i) > 1.0:
            f.label('HOT!', 7.4, 9.0, 80, RED, f.k(i, 1.05, .2), 'l')
        return
    # lift, open, climb in, and shut it again
    T0 = [when(f, i, u) for u in (.02, .16, .30, .52, .72, .84)]
    up, lid, gone = ss((t - T0[0]) / .5) - ss((t - T0[4]) / .5), ss((t - T0[1]) / .5) - ss((t - T0[3]) / .5), ss((t - T0[2]) / 1.0)
    f.view(0, 1.6, 52, 540)
    room(f, 'stove')
    with f.world() as p:
        p.box(-1.3, -2.6, 1.3, 2.3, '#24160c')
        for n in range(9):
            p.box(-1.1, -2.55 + n * .54, 1.1, -2.55 + n * .54 + .5, E.WOOD[n % 4])
        for n in range(5):
            p.line([(.3, -2.2 + n), (1.0, -2.2 + n)], '#e2bb82', .12)
        if gone < 1 and lid > .3:
            with p.clip([(-1.3, -2.6), (1.3, -2.6), (1.3, 12), (-1.3, 12)]):
                E.man(p, 0, mix(2.3, -5.6, gone), 5.6, 'johns', arm=(140, 14), arm2=(120, 30), leg=(24 * math.sin(t * 8), -20), leg2=(-24 * math.sin(t * 8), -20))
        with p.at(1.35, 2.3, -84 * lid):
            p.box(-2.7, -.26, 0, 0, '#d9d4c6', edge=E.INK, ew=.06)
        x = -4.4 * up
        with p.at(0, 0):
            E.stove(p, x, 2.3 + .55 * math.sin(math.pi * cl(abs(up))) * (0 < up < 1), 4.3, .9)
        E.man(p, x - 2.4, 2.3, 5.9, 'blue', arm=(62, 10), arm2=(56, 16), lean=6)
        E.man(p, 5.0, 2.3, 5.9, 'knit', face=-1, arm=(30 + 40 * lid, 10), arm2=(20, 20), lean=10 * lid, hair=1)
    f.bloom(.4, 175)
    v = 20 * ss((t - T0[3]) / (f.q[i][1] - T0[3] - .1))
    f.hud('SHUT IN', f'{int(round(v))} SEC', colour=GREEN if v >= 19.5 else GOLD)


# what is down there
def s_down(f, i0):
    c, i, t = N, f.i, f.t
    j = i - i0
    if i in (c('down1'), c('down2')):
        u = f.since(c('down1'))
        end = f.q[c('down2')][0]
        y = mix(1.5, -29.9, cl((t - f.q[c('down1')][0]) / (end + .4 - f.q[c('down1')][0])))
        if i == c('down1'):
            f.view(3.4, y + 1.2, 44, 520)
        else:
            f.view(*f.track([(c('down1'), (3.4, -28.6, 44)), (i, (9, -13.6, 21.5))], 1.3), 520)
        f.sky(DAY)
        f.art(E.camp('summer')) if i == c('down2') else None
        E.ground(f, dark=.62)
        f.art(E.door('stove'))
        E.shaft(f, 0, -30, -2.6, .85)
        with f.world() as p:
            E.stove(p, 0, 2.3, 4.3, .9)
            p.box(-1.2, -2.7, 1.2, 1.7, '#24160c')
            s = math.sin(t * 7)
            E.man(p, -.05, y, 5.6, 'johns', arm=(150 + 14 * s, 14), arm2=(150 - 14 * s, 14), leg=(22 + 16 * s, -44), leg2=(22 - 16 * s, -44), face=1)
            for k in range(3):
                p.lamp(0, -5 - 11 * k, 5, (1, .8, .44), .5)
            E.mike(p, 13, -9, t, 1.5, 1., 8)
            if i == c('down2'):
                E.mike(p, 30, -9, t + .5, 1.5, 1., 8)
                E.man(p, 24 + 1.6 * math.sin(t), 0, 6, 'guard', rifle=1, face=1 if math.cos(t) > 0 else -1, **E.walk(t, .6, 4))
        f.bloom(.45, 175)
        if i == c('down1'):
            f.arrow((8.2, -9), (11.6, -9), RED, 12, ss((-4 - y) / 3))
            f.label('MICROPHONE', 7.7, -9.35, 74, RED, ss((-4 - y) / 3), 'r')
        else:
            k = f.k(i, .1, .5)
            span(f, (-6.5, -.2), (-6.5, -29.8), '', GOLD, k, w=12)
            f.label('30 FEET', -8.0, -15.5, 130, GOLD, k, 'r')
            f.label('CAN HEAR THIS FAR', 21.5, -19.6, 60, RED, part(f, i, .45))
        return
    if i == c('down3'):
        f.view(mix(-3.0, -2.2, f.k(i, 0, 4)), -27.0, 70, 510)
        deep(f, .62)
        E.shaft(f, 0, -30, 3, .8)
        E.tunnel(f, 9.2, 200, .9)
        ks = part(f, i, .30, .3), part(f, i, .48, .3), part(f, i, .74, .3)
        with f.world() as p:
            for (x0, x1), k, sd in zip(((-13.4, -7.6), (-7.0, -1.4), (1.4, 9.0)), ks, (1, 2, 3)):
                E.room(p, x0, x1, -30, -24.4, sd, .34 + .66 * k)
            for n in range(9):                                  # the store: boards and cans
                E.board(p, -11.9, -29.7 + n * .5, 2.0, .42, 2 * math.sin(n * 5), E.WOOD[n % 4])
            for n in range(8):
                E.can(p, -10.3 + (n % 4) * .72, -30 + 1.0 * (n // 4), .98, name=True)
            table(p, -4.2, -30, 4.2, 2.3)                       # the workshop
            p.box(-5.6, -27.7, -4.2, -27.45, '#c79a62', edge=E.INK, ew=.04)
            with p.at(-3.6 + .3 * math.sin(t * 6), -27.5, 8):
                p.poly([(0, 0), (1.5, .1), (1.5, .4), (0, .5)], '#c9d0da', edge=E.INK, ew=.04)
            E.man(p, -2.2, -30, 5.2, 'johns', face=-1, arm=(58 + 9 * math.sin(t * 6), 24), arm2=(40, 40), lean=8, nod=10, hair=1)
            E.pump(p, 3.9, -30, t, s=.86)
        f.bloom(.4, 180)
        for (x, word), k in zip(((-10.5, 'STORE'), (-4.2, 'WORKSHOP'), (5.2, 'AIR PUMP')), ks):
            f.label(word, x, -23.3, 78, GOLD, k)
        return
    if i == c('down4'):                                        # a gold mine, years earlier
        f.view(mix(-1, 1, f.k(i, 0, 4)), 4.2, 82, 600)
        f.sky([(-8, '#0c0e14'), (12, '#1a1d28')])
        with f.world() as p:
            for a, b, e, h in R[:130]:
                x, y = -13 + 26 * a, -4 + 16 * b
                s = .7 + 1.6 * e
                p.poly([(x - s, y), (x - .2 * s, y + .8 * s), (x + s, y + .3 * s), (x + .5 * s, y - .7 * s)], tint('#3f4454', .6 + .7 * h), edge='#14161e', ew=.05)
            p.poly([(-13, .4), (13, .4), (13, -6), (-13, -6)], '#22242e')
            p.poly([(-13, .4), (-5, .7), (3, .4), (8, .8), (13, .5), (13, 0), (-13, 0)], '#3a3d4a')
            for x in (-6.4, 7.6):                               # timber props
                p.box(x - .4, 0, x + .4, 9.6, '#7a5230', edge=E.INK, ew=.08)
            p.box(-7.6, 9.2, 8.8, 10.1, '#8a6038', edge=E.INK, ew=.08)
            pts = [(2.4 + .5 * n + .35 * math.sin(n * 2.4), 1.0 + .95 * n) for n in range(9)]
            p.line(pts, '#8a6a1c', .62)
            p.line(pts, '#ffcf3a', .36)
            for n, (x, y) in enumerate(pts):
                p.lamp(x, y, 1.0, (1, .84, .3), .4 + .4 * math.sin(t * 3 + n * 2))
            s = math.sin(t * 4.2)
            E.man(p, -1.4, .5, 6.1, 'miner', arm=(96 + 34 * s, 10), arm2=(84 + 34 * s, 16), lean=8 + 8 * s, leg=(20, -10), leg2=(-20, -4))
            a = math.radians(96 + 34 * s - 90)
            hx, hy = -1.1 + 1.9 * math.cos(a), 4.6 + 1.9 * math.sin(a)
            with p.at(hx, hy, 40 + 40 * s):
                p.line([(-1.6, 0), (1.4, 0)], E.INK, .26)
                p.line([(-1.6, 0), (1.4, 0)], '#a87a45', .18)
                p.poly([(1.25, -1.3), (1.65, -.3), (1.7, .3), (1.25, 1.3), (1.35, .2), (1.35, -.2)], '#aab4c0', edge=E.INK, ew=.05)
            p.lamp(-.8, 6.2, 8.5, (1, .86, .55), .5)
        f.bloom(.6, 160)
        big(f, 'down4', 'WALLY FLOODY', WHITE, 130, 'A CANADIAN GOLD MINER', delay=.3, y=180)
        return
    if i == c('down5'):                                        # the tunnel head-on
        f.view(0, 0, mix(228, 242, f.k(i, 0, 3)), 535)
        f.sky([(-3, '#7a5220'), (3, '#9c6c28')])
        f.img = cv2.multiply(f.img, cv2.resize(np.repeat(E._soil('fine'), 1, 0), (W, H)), scale=1 / 128)
        with f.world() as p:
            for n in range(7, 0, -1):                           # frames that get smaller into the dark
                s = .34 + .66 * (n / 7) ** 1.7
                v = .22 + .78 * (n / 7) ** 1.3
                y = .12 * (1 - s)
                p.box(-1.14 * s, -1.14 * s + y, 1.14 * s, 1.14 * s + y, tint('#dcb27a', v), edge='#1c1008', ew=.03)
                p.box(-1.0 * s, -1.0 * s + y, 1.0 * s, 1.0 * s + y, tint('#6d4c28', v * .8), edge='#1c1008', ew=.02)
            p.lamp(0, .55, 1.3, (1, .8, .44), .55)
            for s in (-1, 1):
                p.poly([(s * .40, -.98), (s * .52, -.98), (s * .20, -.24), (s * .15, -.24)], '#8a5a30', edge=E.INK, ew=.015)
            y = .03 * math.sin(t * 3)                           # a man on his elbows, seen from the front
            p.poly([(-.92, -.95), (-.86, -.30 + y), (-.45, .06 + y), (.45, .06 + y), (.86, -.30 + y), (.92, -.95), (.55, -.95), (.42, -.45), (-.42, -.45), (-.55, -.95)], '#f2e9d6', edge=E.INK, ew=.035)
            p.poly([(-.42, -.45), (.42, -.45), (.45, .04 + y), (-.45, .04 + y)], '#d9cdb4')
            for s in (-1, 1):
                p.disc(s * .74, -.86, .17, E.SKIN[0], edge=E.INK, ew=.03)
            p.disc(0, .18 + y, .33, E.SKIN[0], edge=E.INK, ew=.035, squash=1.12)
            p.poly([(-.34, .22 + y), (-.31, .46 + y), (-.12, .60 + y), (.14, .60 + y), (.32, .45 + y), (.34, .22 + y), (.24, .36 + y), (0, .41 + y), (-.24, .36 + y)], E.HAIR[0])
        k, m = part(f, i, .28), part(f, i, .66)
        span(f, (-1.0, 1.52), (1.0, 1.52), '', GOLD, k, w=11)
        f.label('2 FEET', 0, 1.72, 110, GOLD, k)
        span(f, (1.5, -1.0), (1.5, 1.0), '', GOLD, m, w=11)
        f.label('2 FEET', 1.68, -.05, 110, GOLD, m, 'l', dy=36)
        f.bloom(.3, 190)
        return
    if i == c('down5b'):
        x = 30.5 + .25 * f.since(i)
        f.view(x - 4.2, -28.7, 118, 520)
        deep(f, .62)
        E.tunnel(f, -20, x, .95, head=False)
        s = math.sin(t * 6)
        with f.world() as p:
            E.prone(p, x - 7.0, -29.25, 5.7, 'johns', arm=(166 + 10 * s, 6), arm2=(172 - 8 * s, 6), leg=(6, -16 + 6 * s), hair=1)
            with p.at(x - .55 + .3 * s, -28.95 + .18 * s, -80):
                E.can(p, 0, 0, .62, open_=True)
            for a, b, e, h in R[:44]:
                v = (a + t * 1.2) % 1
                p.disc(x - .1 - 1.3 * v * b, -28.2 - .6 * e - 1.1 * v * v, .03 + .05 * h, '#ffd75e')
            E.heap(p, x - 1.0, -30, 1.9, .30, seed=5)
        f.bloom(.45, 175)
        big(f, 'down5b', 'IN THEIR UNDERWEAR', WHITE, 120, delay=.4, y=190)
        return
    if i == c('down6'):
        f.view(0, .1, 108, 560)
        f.sky([(-6, '#3a2a1a'), (6, '#6b4f30')])
        k = eo(f.since(i, .55) / .8)
        with f.world() as p:
            E.planks(p, -10, -6, 10, 6, '#6b4c2e', .9, 4)
            p.box(-10, -6, 10, -2.6, '#4a3420')
            p.box(-9.2, -2.9, 9.2, -2.6, '#7a5a38')
            for s in (0, 6.2):                                  # the bed, with one board missing
                p.box(-8.6 + s, -2.6, -8.25 + s, 1.6, '#8a5f36', edge=E.INK, ew=.05)
            p.box(-8.6, -.72, -2.05, -.42, '#9a6a3c', edge=E.INK, ew=.05)
            for n in range(11):
                if n != 7:
                    p.box(-8.1 + n * .55, -.42, -7.66 + n * .55, -.26, '#dcb27a', edge=E.INK, ew=.04)
            p.box(-8.2, -.24, -2.4, .34, '#cfc6b0', edge=E.INK, ew=.05, r=.2)
            q = 3.9
            for n, (x, y, turn) in enumerate(((q, 1.12, 0), (q, -1.12, 0), (q - 1.12, 0, 90), (q + 1.12, 0, 90))):
                if n:
                    E.board(p, x, y, 2.0 if turn == 0 else 2.48, .24, turn, E.WOOD[n % 4])
            p.box(q - 1, -1, q + 1, 1, '#1c1008')
            for n in range(5):
                p.disc(q, 0, .9 - .16 * n, tuple(mix(a, b, n / 5) for a, b in zip((.12, .07, .03), (.55, .38, .16))))
            x, y = mix(-4.2, q, k), mix(-.3, 1.12, k) + 1.4 * math.sin(math.pi * k)
            E.board(p, x, y, 2.0 if k > .02 else .45, .24, 360 * k, '#e8c48c')
        span(f, (q - 1.0, 1.72), (q + 1.0, 1.72), '', GOLD, part(f, i, .55), w=10)
        f.label('2 FEET', q, 1.95, 96, GOLD, part(f, i, .55))
        f.label('A BED', -5.3, 1.95, 84, WHITE, f.k(i, .1, .2))
        return
    if i == c('down7'):
        f.view(40, -28.9, 92, 520)
        deep(f, .66)
        d, e2 = when(f, i, .22), when(f, i, .62)
        fall, fix = ss((t - d) / .8), ss((t - e2) / .3)
        E.tunnel(f, 0, 37.0, .95, head=False)
        with f.world() as p:
            p.poly([(37, -30.1), (37, -27.9), (39.5, -27.6 + 1.3 * fall), (42.5, -27.5 + 2.2 * fall), (45.5, -27.8 + 1.2 * fall), (47, -28.6), (47, -30.1)], '#22140a', 1 - fix)
            if fall > 0 and fix < 1:
                E.heap(p, 42, -30.1, 8.4, 2.5 * fall * (1 - fix))
            for a, b, e, h in R[:90]:
                v = (t - d) * 1.7 - .8 * a
                if 0 < v < 1:
                    p.disc(38.4 + 7.4 * b, -26.2 - 3.6 * v * v, .05 + .16 * h, '#f0c450')
        if fix > 0:
            E.tunnel(f, 37.0, 37.0 + 10 * cl((t - e2) / 1.1), .95, head=False, pipe=False, rope=False)
            with f.world() as p:
                for n in range(5):
                    k = f.k(i, e2 - f.q[i][0] + .22 * n, .15)
                    p.box(37.6 + n * 2, -30.2, 38.0 + n * 2, -27.8, GOLD, .30 * k * (1 - f.k(i, e2 - f.q[i][0] + .22 * n + .3, .3)))
        f.shake(3 * (1 - cl((t - d) / .9)) if t > d else 0)
        f.bloom(.4, 180)
        if fix <= 0:
            f.big(i, 'IT CAVES IN', 200, 140, RED, delay=.35)
        else:
            f.big(i, 'A FRAME FOR EVERY FOOT', 200, 120, GOLD, delay=e2 - f.q[i][0])
        return
    if i == c('down8'):
        f.view(0, 0, 98, 560)
        f.sky([(-6, '#241a12'), (6, '#4a3826')])
        d = when(f, i, .55)
        n = int(round(20 - 12 * cl((t - d) / 1.2)))
        with f.world() as p:
            E.planks(p, -10, -2.9, 10, 6, '#5d4530', .9, 7)
            p.box(-10, -6, 10, -2.9, '#33241a')
            for s in (-6.6, 6.6):
                p.box(s - .22, -2.9, s + .22, 2.5, '#8a5f36', edge=E.INK, ew=.06)
            sag = .55 * (20 - n) / 12
            p.box(-6.6, -1.35, 6.6, -1.0, '#9a6a3c', edge=E.INK, ew=.05)
            r = [k for k in range(20) if (k * 7) % 20 < n]
            for k in range(20):
                x = -6.1 + 12.2 * k / 19
                if k in r:
                    p.box(x - .25, -1.0, x + .25, -.78, '#e2bb82', edge=E.INK, ew=.04)
                else:                                           # the board falls out and is carried away
                    u = (t - d) - 1.2 * ((k * 7) % 20 - 8) / 12 * -1 - .1
                    q = cl((t - d - .1 * (19 - (k * 7) % 20)) / .7)
                    p.box(x - .25, -1.0 - 2.4 * q, x + .25, -.78 - 2.4 * q, '#e2bb82', 1 - q, edge=E.INK, ew=.04)
            top = [(x, -.40 - sag * math.sin(math.pi * (x + 6.4) / 12.8) * (.7 + .3 * math.cos(x * 2.1))) for x in np.linspace(-6.4, 6.4, 30)]
            p.poly(top + [(x, y - .38) for x, y in top[::-1]], '#cfc6b0', edge=E.INK, ew=.05)
            with p.at(0, -.18 - sag * .9):                      # somebody tries to sleep
                E.man(p, 4.6, .42, 7.4, 'johns', turn=90, face=1, arm=(10, 14), arm2=(-6, 10), leg=(4 + 5 * sag, -8 * sag), leg2=(-2, -4), nod=8 * sag)
        f.hud('BED BOARDS', str(n), 'PER BED', GOLD if n > 8 else RED)
        return
    if i == c('down9'):
        f.view(mix(-1, 1, f.k(i, 0, 3)), 0, 128, 540)
        f.sky([(-5, '#6b4418'), (5, '#8a5a20')])
        f.img = cv2.multiply(f.img, cv2.resize(E._soil('fine'), (W, H)), scale=1 / 128)
        k = part(f, i, .46, .5)
        with f.world() as p:
            p.box(-10, 1.15, 10, 5, '#5a3c20')
            for n in range(-14, 15):
                p.box(n * .7, 1.0, n * .7 + .66, 1.42, E.WOOD[n % 4], edge='#24160c', ew=.03)
            p.box(-10, -1.0, 10, 1.0, '#3a2510')
            for n in range(8):
                x = -6.9 + n * 2.0
                off = (1 - eo((f.since(i) - .1 * n) / .5)) * 6
                with p.at(x + off, 0, -90):
                    E.can(p, 0, 0, 1.96)
            for a, b, e, h in R[:70]:                           # the air inside
                u = (a + t * .55) % 1
                p.disc(-8 + 16 * u, .42 * (b - .5) * 2, .035 + .05 * e, '#c8f2ff', .85 * k)
        for n in range(3):
            f.arrow((-6 + 4.6 * n, -1.7), (-3.4 + 4.6 * n, -1.7), SKY, 13, k)
        f.label('AIR', 7.3, -1.98, 100, SKY, k)
        big(f, 'down9', 'MILK CANS', WHITE, 150, delay=(f.q[i][1] - f.q[i][0]) * .6)
        return
    if i == c('down10'):
        f.view(.8, -28.35, 150, 560)
        deep(f, .5)
        with f.world() as p:
            E.room(p, -8, 9, -30.6, -23.6, 3, .9)
            E.pump(p, -.9, -30.55, t, s=1.18)
        f.bloom(.35, 185)
        ks = part(f, i, .24), part(f, i, .50), part(f, i, .78)
        f.arrow((-3.6, -27.0), (-3.0, -28.6), GOLD, 11, ks[0])
        f.label('CANVAS BAGS', -3.6, -26.8, 84, GOLD, ks[0])
        f.arrow((.7, -26.8), (1.2, -28.9), GOLD, 11, ks[1])
        f.label('HOCKEY STICKS', .7, -26.6, 84, GOLD, ks[1])
        with f.world() as p:                                    # the paddles are the valves
            for s in (-1, 1):
                with p.at(-4.75 + s * .38, -25.55, -18 * s, .62 + .1 * ks[2]):
                    p.box(-.10, -.95, .10, -.3, '#a87a45', ks[2], edge=E.INK, ew=.03)
                    p.disc(0, .15, .52, '#c0392b', ks[2], edge=E.INK, ew=.04, squash=1.1)
        f.label('PING-PONG PADDLES', -3.9, -25.6, 84, GOLD, ks[2], 'l')
        return
    if i == c('down11'):
        x = 60
        f.view(x, -28.95, mix(150, 165, f.k(i, 0, 3)), 520)
        deep(f, .22)
        E.tunnel(f, 0, 200, .22, wire=False)
        with f.world() as p:
            p.box(x - 1.0, -30, x + 1.1, -29.62, '#8a5f36', edge=E.INK, ew=.03)
            E.fatlamp(p, x, -29.62, .9, 1., t)
            E.prone(p, x - 8.0, -29.25, 5.7, 'johns', arm=(160, 10), arm2=(150, 24), hair=1)
        f.veil('#0a0502', .10)
        f.bloom(.7, 150)
        f.arrow((x + 2.6, -27.2), (x + .5, -29.1), GOLD, 11, part(f, i, .62))
        f.label('MUTTON FAT', x + 2.7, -27.0, 100, GOLD, part(f, i, .62), 'l', fit=760)
        return
    if i == c('down12'):
        d = when(f, i, .48)
        run = cl((t - d) / 1.5)
        f.view(mix(52, 62, f.k(i, 0, 4)), -9, 15, 520)
        f.sky(DUSK)
        f.art(E.camp('summer'), tone=(.80, .64, .66))
        f.art(E.barrack(True))
        E.ground(f, dark=.55)
        E.shaft(f, 0, -30, 2, .35 + .6 * run)
        E.tunnel(f, 1, 130, lambda x: .16 + .84 * ss((run * 130 - x) / 5))
        with f.world() as p:
            pts = [(-24, 10.4), (-3.2, 10.2), (-3.0, 2.2), (-1.7, -2), (-1.6, -27.6), (0, -28.2), (130, -28.2)]
            p.line(pts, '#14110f', .5, f.k(i, .1, .5))
            p.line(pts, GOLD, .26, f.k(i, .1, .5))
            if 0 < run < 1:
                p.lamp(run * 130, -28.6, 7, (1, .95, .7), .9)
        f.bloom(.6, 160)
        big(f, 'down12', "THE CAMP'S OWN POWER", GOLD, 120, delay=d - f.q[i][0], y=165)
        return
    if i == c('down13'):
        x = 70 + 4.2 * f.since(i)
        f.view(x - .6, -28.6, 104, 520)
        deep(f, .58)
        E.tunnel(f, 0, 330, 1.)
        with f.world() as p:
            E.cart(p, x, sand=1., t=t)
            p.line([(x + 1.8, -29.56), (x + 20, -29.62)], E.INK, .13)
            p.line([(x + 1.8, -29.56), (x + 20, -29.62)], '#f0dfb0', .08)
            p.line([(x - 1.8, -29.56), (x - 20, -29.62)], '#f0dfb0', .08)
        f.bloom(.5, 170)
        a, b = part(f, i, .28), part(f, i, .72)
        f.arrow((x - 5.2, -31.2), (x - 4.6, -30.05), WHITE, 11, a)
        f.label('WOODEN RAILS', x - 5.2, -31.85, 78, WHITE, a)
        f.arrow((x + 5.4, -26.6), (x + 4.6, -29.4), GOLD, 11, b)
        f.label('ROPE', x + 5.4, -26.4, 96, GOLD, b)
        return
    if i == c('down13b'):
        u = f.since(i)
        x = f.track([(i, (112,)), ((i, (f.q[i][1] - f.q[i][0]) * .52), (224,))], 1.5)[0]
        f.view(x, -28.0, 78, 520)
        deep(f, .55)
        E.tunnel(f, 0, 330, 1.)
        with f.world() as p:
            for q, name in ((112, 0), (224, 1)):
                if abs(q - x) < 14:
                    E.room(p, q - 3.4, q + 3.4, -30, -26.2, 4 + name, 1.)
                    p.line([(q - 3.4, -29.9), (q + 3.4, -29.9)], '#7a4e28', .10)
                    E.man(p, q - .4, -30, 5.0, 'johns', leg=(84, -76), leg2=(70, -96), arm=(66 + 16 * math.sin(t * 5), 10), arm2=(60 - 16 * math.sin(t * 5), 14), lean=10 - 6 * math.sin(t * 5), hair=1 + name)
                    p.line([(q + 1.4, -28.0), (q + 3.4, -29.5), (q + 20, -29.7)], '#f0dfb0', .09)
        f.bloom(.45, 175)
        for q, name in ((112, 'PICCADILLY CIRCUS'), (224, 'LEICESTER SQUARE')):
            if abs(q - x) < 12:
                f.tag(name, q, -25.0, WHITE, 1, 92, 'c')
        f.big(i, 'STATION 1' if x < 168 else 'STATION 2', 190, 130, GOLD, delay=0)
        return
    if i == c('down13c'):
        g = 8 * ss((t - when(f, i, .12)) / (.66 * (f.q[i][1] - f.q[i][0])))
        f.view(100, -28.3, 98, 540)
        deep(f, .6)
        E.tunnel(f, 0, 96 + g, 1., head=False)
        s = math.sin(t * 9)
        with f.world() as p:
            E.prone(p, 96 + g - 6.8, -29.25, 5.7, 'johns', arm=(166 + 10 * s, 6), arm2=(172 - 8 * s, 6))
            for a, b, e, h in R[:30]:
                v = (a + t * 1.4) % 1
                p.disc(96 + g - .1 - 1.3 * v * b, -28.2 - .6 * e - 1.1 * v * v, .03 + .05 * h, '#ffd75e')
        f.bloom(.4, 180)
        k = f.k(i, .5, .3)
        span(f, (96, -31.2), (max(97.2, 96 + g), -31.2), '', GOLD, k, w=11)
        f.hud('TODAY', f'{int(g + .01)} FT' if g < 7.95 else '8 FT', 'ON A GOOD DAY')
        return
    # all that sand
    f.view(*f.track([(i, (6, -26, 40)), ((i, 1.0), (-3.6, -26.6, 62))], 1.4), 520)
    deep(f, .6)
    E.shaft(f, 0, -30, 3, .8)
    E.tunnel(f, 9.2, 200, .95)
    k = part(f, i, .45, 1.2)
    with f.world() as p:
        E.room(p, -13.4, -1.4, -30, -24.4, 1, .95)
        E.room(p, 1.4, 9.0, -30, -24.4, 3, .95)
        E.pump(p, 3.9, -30, t, s=.86)
        E.heap(p, -7.4, -30, 6 + 5.6 * k, 1.2 + 3.7 * k, seed=7)
        E.man(p, -2.2, -30, 5.2, 'johns', face=-1, arm=(120, -60), arm2=(-10, 20), nod=-8)
        E.man(p, -12.6, -30, 5.2, 'johns', arm=(10, 20), nod=10 * k, hair=1) if k < .6 else None
        for a, b, e, h in R[:50]:
            v = (a + t * .8) % 1
            p.disc(-10.5 + 6 * b, -24.6 - 3.4 * v * v, .05 + .05 * h, '#ffd75e', k)
    f.bloom(.4, 180)
    big(f, 'down14', 'ALL THAT SAND', GOLD, 150, delay=(f.q[i][1] - f.q[i][0]) * .62, y=190)



def legs_front(p, fill=0., glow=0., string=0.):
    """Trousers from the front, big, with the long bags of sand inside. One foot is one unit; the shoes stand on y = 0."""
    for s in (-1, 1):
        p.poly([(s * .10, .10), (s * .66, .10), (s * .60, .42), (s * .16, .42)], '#231c18', edge=E.INK, ew=.03)
        p.poly([(s * .02, 2.75), (s * .82, 3.2), (s * .76, 1.6), (s * .70, .34), (s * .12, .34), (s * .04, 1.6)], '#4b5b78', edge=E.INK, ew=.04)
        if glow > 0:
            p.poly([(s * .16, 2.55), (s * .68, 2.55), (s * .62, .62), (s * .20, .62)], '#1c2230', .75 * glow)
            p.poly([(s * .22, 2.5), (s * .62, 2.5), (s * .60, 1.0), (s * .48, .66), (s * .34, .66), (s * .23, 1.0)], '#e9e0c8', glow, edge=E.INK, ew=.025)
            top = mix(.7, 2.36, fill)
            if fill > .02:
                p.poly([(s * .25, top), (s * .42, top + .06), (s * .59, top), (s * .57, 1.0), (s * .47, .70), (s * .35, .70), (s * .26, 1.0)], '#f0c450', glow)
            p.line([(s * .42, .66), (s * .72, 1.4), (s * .78, 2.9)], '#ff5c47', .035 * glow)
    p.poly([(-.82, 3.15), (.82, 3.15), (.80, 3.62), (-.80, 3.62)], '#4b5b78', edge=E.INK, ew=.04)
    p.box(-.84, 3.55, .84, 3.76, '#2a1d14', edge=E.INK, ew=.03)
    p.box(-.13, 3.52, .13, 3.79, '#d9b45a', edge=E.INK, ew=.02)
    p.poly([(-.82, 3.76), (.82, 3.76), (.98, 5.6), (-.98, 5.6)], '#667c9e', edge=E.INK, ew=.04)
    for s in (-1, 1):
        p.line([(s * 1.05, 5.4), (s * 1.18, 4.2), (s * .88, 3.2)], E.INK, .36)
        p.line([(s * 1.05, 5.4), (s * 1.18, 4.2), (s * .88, 3.2)], '#667c9e', .30)
        p.disc(s * .86, 3.12, .16, E.SKIN[0], edge=E.INK, ew=.03)


def s_sand(f, i0):
    c, i, t = N, f.i, f.t
    if i == c('sand1'):
        k = part(f, i, .52, .3)

        def left(g):
            g.view(41.4, -28.9, 118, 520)
            deep(g, .6)
            E.tunnel(g, 0, 43, 1., head=False)
            with g.world() as p:
                p.box(40, -30.14, 43, -27.86, GOLD, .35 + .2 * math.sin(t * 5), edge=GOLD, ew=.07)
            g.bloom(.4, 180)
            span(g, (40, -31.0), (43, -31.0), '', GOLD, 1, w=11)

        def right(g):
            g.view(.4, 2.5, 92, 600)
            g.sky(DAY)
            g.art(E.camp('summer'), -20, 0)
            E.ground(g)
            u = eo((t - when(f, i, .5)) / .7)
            with g.world() as p:
                E.man(p, -2.9, 0, 6, 'knit', arm=(20, 40), arm2=(-30, 90), hair=1, nod=10)
                E.heap(p, 1.7, 0, 6.6 * u, 3.0 * u)
        panels(f, (left, right), (1, k))
        f.s.text('3 FEET', 480, 230, 150, GOLD, 1, fit=800)
        f.s.text('1 TON', 1440, 230, 150, GOLD, part(f, i, .72), fit=800)
        return
    if i == c('sand2'):
        u = eo(f.since(i, .15) / 1.6)
        f.view(mix(5, 1.5, f.k(i, 0, 4)), 6.6, 42, 600)
        f.sky(DAY)
        f.art(E.camp('summer'), -30, 0)
        E.ground(f)
        with f.world() as p:
            E.heap(p, 3, 0, 29 * (.12 + .88 * u), 9.4 * (.12 + .88 * u), seed=9)
            E.man(p, -15.6, 0, 6, 'blue', arm=(130, -100), arm2=(-20, 60), nod=-12, hair=0)
            E.man(p, 20.4, 0, 6, 'gray', face=-1, arm=(20, 100), arm2=(-20, 40), nod=-8, hair=3)
        f.hud('ALL TOGETHER', f'{int(100 * u)}{"+" if u > .97 else ""} TONS')
        return
    if i == c('sand3'):
        f.view(0, 2.35, mix(178, 190, f.k(i, 0, 3)), 520)
        f.sky(DAY)
        f.art(E.camp('summer'), -34, 0)
        E.ground(f)
        k = part(f, i, .45, .4)
        with f.world() as p:
            legs_front(p, ss((t - when(f, i, .55)) / 1.2), k)
        f.arrow((2.1, 2.0), (.72, 1.6), GOLD, 13, k)
        f.label('BAGS', 2.2, 1.9, 120, GOLD, k, 'l')
        f.arrow((-2.1, 3.0), (-.84, 2.5), RED, 13, part(f, i, .75))
        f.label('STRING', -2.2, 2.95, 110, RED, part(f, i, .75), 'r')
        return
    if i == c('sand4'):
        u = f.since(i)
        f.view(.1, .95, 300, 600)
        f.sky(DAY)
        f.art(E.camp('summer'), -36, 0)
        E.ground(f)
        run, rub = part(f, i, .25), part(f, i, .62, .3)
        slide = .28 * math.sin((t - when(f, i, .62)) * 9) * rub
        with f.world() as p:
            w = 1.5 * ss((t - when(f, i, .25)) / 1.0) * (1 - .92 * ss((t - when(f, i, .68)) / .8))
            if w > .05:
                E.heap(p, .35, -.02, w, .16 * w / 1.5, seed=4)
            for x, dx in ((-.95, 0), (.1, slide)):
                p.poly([(x + dx - .30, .02), (x + dx + .74, .02), (x + dx + .78, .16), (x + dx + .42, .34), (x + dx + .24, .52), (x + dx - .28, .52)], '#2c211a', edge=E.INK, ew=.025)
                p.line([(x + dx - .28, .09), (x + dx + .76, .09)], '#120d0a', .05)
                p.poly([(x + dx * .6 - .42, 3.2), (x + dx * .6 + .46, 3.2), (x + dx + .36, .46), (x + dx - .36, .46)], '#4b5b78', edge=E.INK, ew=.03)
                p.line([(x + dx * .6 + .05, 3.2), (x + dx - .02, .5)], '#3a475f', .03)
            for a, b, e, h in R[:80]:                           # it trickles out of the cuff
                v = (a + t * 1.5) % 1
                p.disc(.30 + slide * .6 + .16 * (b - .5) * (1 + v), .50 - .48 * v * v, .014 + .018 * h, '#ffd75e', run * (1 - f.k(i, (when(f, i, .74) - f.q[i][0]), .3)))
            for a, b, e, h in R[80:120]:                        # and the dust rises
                v = (a + t * .9) % 1
                p.disc(.4 + 1.6 * (b - .5), .06 + .35 * v, .05 + .09 * e, '#a69f92', .5 * rub * (1 - v))
        big(f, 'sand4', 'GONE', GOLD, 170, delay=when(f, i, .80) - f.q[i][0])
        return
    if i == c('sand5'):
        u = f.since(i)
        f.view(0, 2.9, 78, 620)
        f.sky(DAY)
        f.art(E.camp('summer'), -30, 0)
        E.ground(f)
        k = part(f, i, .56, .3)
        with f.world() as p:
            for n in range(4):
                x = -10.5 + n * 5.6 + 1.5 * u
                sw = math.sin(t * 6 + n)
                with p.at(x, 0, 6 * sw):
                    E.man(p, 0, .1 + .12 * abs(sw), 6, ('blue', 'knit', 'gray', 'blue')[n], arm=(20, 14), arm2=(-22, 6), leg=(9 + 12 * sw, 0), leg2=(-9 - 12 * sw, 0), hair=n)
                    for s in (-1, 1):
                        p.disc(s * .36, 1.75, .48, '#4b5b78', edge=E.INK, ew=.05, squash=2.1)
            for n in range(4):
                x = -13.2 + n * 5.6 + 1.5 * u - 9 * (1 - eo(k))
                E.penguin(p, x + 5.6, 0, 3.0, 9 * math.sin(t * 6 + n + 1))
        big(f, 'sand5', 'PENGUINS', GOLD, 170, delay=when(f, i, .56) - f.q[i][0], y=190)
        return
    if i == c('sand6'):                                        # the yard from above
        f.view(0, 0, 1)
        f.sky([(-600, '#7f796d'), (600, '#918b7f')])
        f.img = cv2.multiply(f.img, cv2.resize(E._soil('fine'), (W, H)), scale=1 / 128)
        u = f.since(i)
        with f.world() as p:
            for x in (-760, 640):
                for n in range(2):
                    p.box(x - 60, -330 + n * 420, x + 210, -190 + n * 420, '#4c4a50', edge=E.INK, ew=5)
                    p.line([(x - 60, -260 + n * 420), (x + 210, -260 + n * 420)], '#66636b', 6)
            tones = ('#667c9e', '#a58e63', '#8d9098', '#5a6d8c')
            for n in range(200):
                a, b, e, h = R[n]
                rx, ry = 180 + 330 * b, 90 + 210 * ((b * 7) % 1)
                w = a * 6.283 + (u * (.35 + .3 * e) + 3) * (1 if n % 2 else -1)
                pos = lambda q: (-20 + rx * math.cos(q), 10 + ry * math.sin(q))
                if h > .5:
                    for m in range(7):
                        x, y = pos(w - .05 * m * (1 if n % 2 else -1))
                        p.disc(x, y, 7.5 - .8 * m, '#f0c450', .5 * (1 - m / 7))
                x, y = pos(w)
                p.disc(x + 3, y - 4, 12, '#000000', .3)
                p.disc(x, y, 12, tones[n % 4], edge=E.INK, ew=2, squash=.8)
                p.disc(x, y, 6.5, E.HAIR[n % 4])
        n = int(25000 * eo((t - when(f, i, .30)) / 1.5))
        f.hud('TRIPS', f'{max(0, n):,}', 'ESTIMATED')
        big(f, 'sand6', '200 PENGUINS', GOLD, 130, y=170)
        return
    if i == c('sand7'):
        f.view(mix(30, 34, f.k(i, 0, 4)), 3.8, 27, 640)
        outside(f, 'summer', 'day')
        with f.world() as p:
            for n in range(9):
                x = 6 + (n * 7.3 + t * (1.9 + .2 * (n % 3))) % 62 if n % 2 else 68 - (n * 7.3 + t * 2.1) % 62
                E.man(p, x, 0, 6, ('blue', 'knit', 'gray')[n % 3], face=1 if n % 2 else -1, hair=n % 4, skin=n % 4, **E.walk(t, .75, 5, n))
        with f.world() as p:                                    # the guard in front of us
            E.man(p, 13.2, -34.5, 47, 'shadeguard', arm=(26, 12), arm2=(-16, 12), nod=6 * math.sin(t * .8), hair=0)
        f.veil('#000000', .05)
        big(f, 'sand7', 'JUST A WALK', WHITE, 140, delay=when(f, i, .5) - f.q[i][0], y=190)
        return
    f.view(0, 0, 1)                                             # the lookout and his list
    f.sky([(-600, '#4a3624'), (600, '#6b5034')])
    u = f.since(i)
    with f.world() as p:
        for n in range(12):
            p.line([(-960, -540 + 96 * n), (960, -540 + 96 * n)], '#38281a', 4)
        p.box(-840, -250, -60, 380, '#e9e2d2', edge=E.INK, ew=8)
        p.box(-800, -210, -100, 340, '#9dc2cf')
        with p.clip([(-800, -210), (-100, -210), (-100, 340), (-800, 340)]):
            p.box(-800, -210, -100, -90, '#8d877b')
            for n in range(9):
                p.box(-800 + n * 84, -90, -786 + n * 84, 340, '#6d6356')
            p.box(-800, 200, -100, 340, '#4d6146')
            x = -860 + 170 * u
            E.man(p, x, -150, 330, 'guard', rifle=1, **E.walk(t, .8, 4.6))
        p.box(-462, -210, -438, 340, '#e9e2d2', edge=E.INK, ew=4)
        with p.at(420, -40, -4):                                # the notebook
            p.box(-330, -330, 330, 370, '#7a2f24', edge=E.INK, ew=7, r=16)
            p.box(-300, -310, 310, 350, '#f4ecd6', edge=E.INK, ew=4)
            for n in range(9):
                p.line([(-280, 180 - 58 * n), (290, 180 - 58 * n)], '#a9b8c8', 3)
            p.line([(5, 330), (5, -290)], '#c9665a', 3)
            k = cl((t - when(f, i, .45)) / 1.6)
            for n in range(14):
                q = cl(k * 14 - n)
                if q > 0:
                    x, y = (-200 if n % 2 == 0 else 90), 196 - 58 * (n // 2)
                    p.line([(x, y), (x + 26, y - 16)], '#28344a', 9, q)
                    p.line([(x + 26, y - 16), (x + 26 + 60 * q, y - 16 + 46 * q)], '#28344a', 9, q)
            m = min(13, k * 14)
            with p.at((-140 if int(m) % 2 == 0 else 160), 200 - 58 * (int(m) // 2), -38):
                p.box(-12, 14, 12, 300, '#e0a92c', edge=E.INK, ew=4)
                p.poly([(-12, 14), (12, 14), (0, -14)], '#f0d8a8', edge=E.INK, ew=3)
    f.s.text('GUARD IN', 1235, 330, 58, (.16, .20, .29), 1, outline=0, shadow=False)
    f.s.text('OUT', 1530, 350, 58, (.16, .20, .29), 1, outline=0, shadow=False)


def s_tom(f, i0):
    c, i, t = N, f.i, f.t
    if i == c('tom1'):
        g = 260 * mix(.35, 1, ss(f.since(i, .2) / 2.0))
        f.view(mix(150, 165, f.k(i, 0, 4)), 2, 5.3, 520)
        outside(f, 'summer', 'day', 'tom', 'cut')
        E.shaft(f)
        E.tunnel(f, 1, g)
        f.bloom(.5, 180)
        f.label('TOM', 40, -44, 120, GOLD)
        f.hud('LENGTH', f'{int(round(g))} FT')
        k = part(f, i, .72)
        span(f, (262, -20), (299, -20), '', RED, k, w=10)
        f.label('ALMOST', 281, -14, 70, RED, k)
        return
    if i == c('tom2'):
        f.view(mix(-.4, 0, f.k(i, 0, 2)), 4.0, mix(56, 64, f.k(i, 0, 2)), 560)
        room(f, 'corner', 'night')
        k = ss(f.since(i, .45) / .35)
        with f.world() as p:
            p.box(-2.0, -2.6, 0, 2.3, '#24160c')
            for n in range(9):
                p.box(-1.9, -2.55 + n * .53, -.1, -2.55 + n * .53 + .49, E.WOOD[n % 4])
            with p.at(-2.2, 2.32, 6 + 66 * k):
                p.box(0, -.28, 2.3, 0, '#b5b1a4', edge=E.INK, ew=.06)
            E.man(p, -5.0, 2.3, 6, 'guard', arm=(48, 10), arm2=(30, 10), lean=14, nod=16)
            E.man(p, -9.4, 2.3, 6, 'officer', arm=(16, 40), nod=6, skin=1)
            E.man(p, 6.4, 2.3, 6, 'guard', face=-1, rifle=1, arm=(40, 30), nod=12, skin=2)
            p.box(-3.35, 4.1, -2.75, 4.35, '#2a2d34', edge=E.INK, ew=.05)
        E.light(f, -2.8, 4.2, -.8, -2.2, half=.30, a=.75)
        f.bloom(.4, 180)
        big(f, 'tom2', 'FOUND', RED, 210, delay=.55, y=215)
        return
    if i == c('tom3'):
        f.view(0, 0, 1)
        f.sky([(-600, '#2c231b'), (600, '#40342a')])
        with f.world() as p:
            for n in range(8):
                p.line([(-960, -540 + 150 * n), (960, -540 + 150 * n)], '#1c1510', 6)
            m = int(98 * cl(f.since(i, .05) / 1.3))
            for n in range(m):
                g, q = divmod(n, 5)
                x, y = -800 + (g % 10) * 165, 130 - (g // 10) * 245
                tone, w = ('#e9e4d8', 10) if n < 97 else (RED, 17)
                j = 5 * math.sin(n * 7.7)
                if q < 4:
                    p.line([(x + q * 26, y + 80 + j), (x + q * 26 + j, y - 80)], tone, w, .92)
                else:
                    p.line([(x - 24, y - 62 + j), (x + 102, y + 60)], tone, w, .92)
        f.big(i, f'TUNNEL NUMBER {max(1, m)}', 190, 140, RED if m >= 98 else WHITE, delay=-.1)
        return
    if i == c('tom4'):
        d = when(f, i, .74)
        if t < d:                                               # say cheese
            u = f.since(i)
            f.view(mix(1.5, .5, cl(u / 3)), 3.2, 62, 620)
            f.sky(DAY)
            f.art(E.camp('summer', 'tom'), -20, 0)
            E.ground(f)
            fl = max(max(0, 1 - abs(u - q) * 5) for q in (.55, 1.35, 2.1))
            with f.world() as p:
                p.box(-3.2, -.3, -.6, .1, '#24160c', edge='#dcb27a', ew=.2)
                hop = .25 * abs(math.sin(t * 6)) * (u > 1.3)
                for n, (x, wear) in enumerate(((-7.6, 'guard'), (-5.2, 'officer'), (1.4, 'guard'), (3.8, 'guard'))):
                    up = ss((u - 1.3 - .1 * n) / .3)
                    E.man(p, x, hop * (n % 2 == 0), 6, wear, arm=(24 + 130 * up, 20), arm2=(-14 - 130 * up * (n % 2), 14), face=1 if n < 2 else -1, skin=n % 4)
                E.camera(p, 10.4, 0, .95, -1, fl)
            f.veil('#ffffff', .55 * fl)
            return
        u = t - d
        f.view(mix(70, 90, cl(u / 1.5)), 4, 10, 560)
        outside(f, 'summer', 'day', 'tom', 'cut')
        f.shake(9 * max(0, 1 - u / 1.1))
        E.shaft(f, lit=.3)
        E.tunnel(f, 1, 260, .3, wire=False)
        with f.world() as p:
            for n in range(9):
                p.lamp(8 + n * 17, -29, 20, (1, .62, .2), .9 * max(0, 1 - abs(u - .06 * n) * 1.2))
        f.fire(0, 2, 60, 30 * cl(u * 3), 9, 5, cl(1.6 - u * .7))
        f.puffs(6, 4, 30, 40, 26, 11, '#6d665c', .55 * cl(u * 2), .5, seed=3)
        f.burst(0, 2, d, 130, 90, '#e6b846', 1.1, 2.2, seed=8)
        f.burst(0, 4, d, 40, 70, '#5a4028', 1.8, 2.2, seed=9)
        f.bloom(.6, 170)
        f.veil('#fff2d0', .8 * max(0, 1 - u * 5))
        return
    if i == c('tom5'):
        f.view(mix(28, 34, f.k(i, 0, 3)), -11.5, 23, 540)
        f.sky(DAY)
        f.art(E.camp('summer', 'dick'), -60, 0)
        E.ground(f, dark=.7)
        k = part(f, i, .45, .3)
        E.tunnel(f, -40, 26, lambda x: .25 + .75 * k, y=6)
        E.tunnel(f, 40, 90, lambda x: .25 + .75 * k, y=6)
        with f.world() as p:
            for n in range(9):
                a = abs(math.sin(t * 5 + n * 1.7))
                E.man(p, 12 + n * 5.2, .5 * a, 6, 'guard' if n % 3 else 'officer', arm=(150 + 14 * a, 10), arm2=(-20 - 110 * (n % 2), 10), face=1 if n % 2 else -1, skin=n % 4)
            for x in (18, 68):
                E.prone(p, x, -23.25, 5.7, 'johns', arm=(166, 6), arm2=(172, 6))
        f.bloom(.5, 170)
        f.label('DICK', 14, -18.6, 130, GOLD, k)
        f.label('HARRY', 54, -18.6, 130, GOLD, k)
        return
    if i == c('tom6'):
        f.view(mix(150, 205, f.k(i, .3, 2.4)), 4, mix(6, 8.4, f.k(i, .3, 2.4)), 540)
        outside(f, 'summer', 'day', 'dick', 'cut')
        E.shaft(f)
        E.tunnel(f, 1, 60)
        k = part(f, i, .40, .4)
        with f.world() as p:
            p.line([(60, -29), (mix(60, 262, k), -29)], RED, .9, k, dash=[5, 3.5])
            if k > .99:
                p.line([(262, -29), (262, 0)], RED, .9, 1, dash=[5, 3.5])
            for n in range(26):                                 # stumps where the woods were
                a, b, e, h = R[n]
                x = 168 + 130 * (n + a) / 26
                p.box(x - .8, 0, x + .8, 1.4 + b, '#a3633c', edge=E.INK, ew=.14)
                p.disc(x, 1.4 + b, .8, '#e2bb82', edge=E.INK, ew=.10, squash=.35)
            for x0, done in ((178, 1.), (232, .55)):            # new huts
                for n in range(7):
                    p.line([(x0 + n * 7, 0), (x0 + n * 7, 10)], '#c79a62', .7)
                p.line([(x0, 10), (x0 + 42, 10)], '#c79a62', .8)
                p.line([(x0, 2), (x0 + 42, 2)], '#c79a62', .8)
                if done == 1:
                    E.planks(p, x0, 2, x0 + 42, 10, '#c79a62', 1., 5)
                for n in range(6):
                    p.line([(x0 + n * 7, 10), (x0 + n * 7 + 3.5, 15), (x0 + n * 7 + 7, 10)], '#c79a62', .55)
            for n, x in enumerate((172, 226, 240, 252, 268, 282)):
                s = math.sin(t * 7 + n)
                E.man(p, x, 0, 6, ('civil', 'knit')[n % 2], arm=(100 + 36 * s, 10), arm2=(30, 40), face=1 if n % 2 else -1, lean=6)
        f.bloom(.4, 185)
        f.tag('NEW COMPOUND', 226, 24, WHITE, f.k(i, .9, .3), 70, 'c')
        ring(f, 262, 0, 90, 70, RED, part(f, i, .74, .3), 11)
        return
    if i == c('tom7'):
        f.view(mix(.8, 0, f.k(i, 0, 3)), -26.6, 74, 540)
        deep(f, .6)
        E.shaft(f, 0, -30, 3, .8)
        E.tunnel(f, 7.6, 60, .5)
        with f.world() as p:
            E.room(p, -9.6, -1.4, -30, -24.2, 3, .95)
            E.room(p, 1.4, 7.4, -30, -24.2, 4, .95)
            for n in range(10):
                E.board(p, -8.3, -29.76 + n * .46, 2.0, .40, 2.5 * math.sin(n * 5), E.WOOD[n % 4])
            for n in range(12):
                E.can(p, -6.7 + (n % 4) * .72, -30 + n // 4 * 1.0, .98)
            for n, tone in enumerate(('#6b5140', '#454a5c', '#8f8850', '#5a6d8c')):  # clothes on a line
                q = -6.2 + n * 1.15
                p.poly([(q, -25.0), (q + .85, -25.0), (q + 1.0, -26.7), (q - .15, -26.7)], tone, edge=E.INK, ew=.05)
            p.line([(-6.8, -24.95), (-1.6, -24.95)], '#e8d7a8', .06)
            for n in range(3):                                  # sacks
                p.disc(2.7 + n * 1.5, -29.35, .78, '#a59a6c', edge=E.INK, ew=.05, squash=.86)
            p.disc(3.5, -28.3, .72, '#a59a6c', edge=E.INK, ew=.05, squash=.86)
            p.box(5.2, -28.6, 7.2, -28.4, '#9a6a3c', edge=E.INK, ew=.04)
            for n in range(5):
                p.box(5.3 + n * .36, -28.4, 5.6 + n * .36, -27.6 - .1 * (n % 3), ('#8a2f22', '#2f5a7a', '#7a6a2c')[n % 3], edge=E.INK, ew=.03)
            E.man(p, -.05, mix(-26.4, -24, f.k(i, 0, 2)), 5.4, 'johns', arm=(150, 14), arm2=(140, 20), leg=(30, -50), leg2=(10, -40))
        f.bloom(.4, 180)
        if t < when(f, i, .52):
            big(f, 'tom7', 'DICK = STORAGE', WHITE, 130, y=190)
        else:
            f.big(i, 'ONLY HARRY IS LEFT', 190, 130, GOLD, delay=when(f, i, .52) - f.q[i][0])
        return
    if i == c('tom8'):                                          # a movie theater
        f.view(0, 0, 1)
        f.sky([(-600, '#0a0608'), (600, '#160c10')])
        fl = .94 + .06 * math.sin(t * 31)
        with f.world() as p:
            p.box(-600, -170, 600, 430, '#f3ead2', fl, edge='#2a1c14', ew=14)
            for n in range(40):
                a, b, e, h = R[(n + int(t * 12) * 7) % 400]
                p.disc(-590 + 1180 * a, -160 + 580 * b, 2 + 4 * e, '#8a7a5c', .35)
            for s in (-1, 1):
                for n in range(8):
                    x = s * (640 + 46 * n)
                    p.poly([(x - 27, 560), (x + 27, 560), (x + 27 + 6 * math.sin(n + t), -330), (x - 27 + 6 * math.sin(n + t), -330)], ('#8a1f22', '#6d1519')[n % 2])
            for n in range(9):
                p.poly([(-960 + n * 215, 560), (-745 + n * 215, 560), (-790 + n * 215, 452), (-915 + n * 215, 452)], ('#8a1f22', '#741a1d')[n % 2])
            p.lamp(0, 130, 900, (1, .93, .76), .20 * fl)
            for row, (y, s, n0) in enumerate(((-420, 150, 9), (-560, 200, 7))):
                for n in range(n0):
                    x = (n - (n0 - 1) / 2) * (1920 / n0) + 30 * row
                    p.box(x - s * .46, y - 200, x + s * .46, y + s * .20, '#120a0c', r=30)
                    p.disc(x, y + s * .42, s * .30, '#050305')
                    p.disc(x, y + s * .60, s * .27, '#050305')
        k = f.k(i, .15, .3)
        f.s.text('THE MOVIE', W / 2, 330, 190, (.20, .12, .08), k, outline=0, shadow=False)
        f.s.text('1963', W / 2, 520, 150, (.68, .16, .10), f.k(i, .5, .3), outline=0, shadow=False)
        return
    if i == c('tom9'):
        f.view(mix(24, 34, f.k(i, 0, 5)), 5.4, 32, 640)
        f.sky(DAY)
        f.art(E.camp('summer'), tone=(1.0, .90, .74))
        f.art(E.barrack(False))
        E.ground(f, warm=(1., .94, .84))
        go = ss((t - when(f, i, .42)) / .5)
        with f.world() as p:
            for n in range(9):
                walk = E.walk(t, .85 * go, 5.4, n)
                x = 8 + n * 5.6 + 3.4 * max(0, t - when(f, i, .42))
                p.box(x - 1.5, 1.6, x + .1, 3.0, '#6d4a2c', edge=E.INK, ew=.07, r=.3)
                E.man(p, x, 0, 6, 'usa', hair=n % 4, skin=n % 4, **(walk if go else dict(arm=(18, 30))))
            E.man(p, 5.4 + 3.4 * max(0, t - when(f, i, .42)), 0, 6.2, 'guard', rifle=1, **E.walk(t, .85 * go, 5.4))
        if go <= 0:
            big(f, 'tom9', 'AMERICANS HELPED', WHITE, 130, y=190)
        else:
            f.big(i, 'MOVED AWAY', 190, 150, RED, 'FALL 1943', when(f, i, .45) - f.q[i][0])
        f.rain(26, 5, .5, '#c98a3c', 40, 0, -10, 80, .9, 4, .4)
        return
    if i == c('tom10'):
        x = 200 + 3.2 * f.since(i)
        f.view(x, -28.6, 72, 540)
        deep(f, .5)
        E.tunnel(f, 0, 336, 1.)
        with f.world() as p:
            for n in range(5):
                E.rider(p, x - 17 + n * 8.6, t=t + n, wear=('civil', 'suit', 'greatcoat', 'civil', 'suit')[n], hair=n % 4, skin=n % 4)
        f.bloom(.5, 170)
        f.hud('U.S. AIRMEN', '0', 'IN THE TUNNEL', RED)
        big(f, 'tom10', 'MARCH 1944', WHITE, 130)
        return
    f.view(0, 4.6, 74, 620)                                     # and the stunt
    f.sky([(-3, '#1c1a22'), (14, '#35323f')])
    with f.world() as p:
        p.box(-14, -4, 14, 0, '#4a3a2c')
        for n in range(14):
            p.line([(-14 + n * 2.1, 0), (-15.5 + n * 2.4, -4)], '#362a1f', .07)
        p.box(-9.5, 0, 9.5, 9.4, '#7fb0cc', edge='#8a6a44', ew=.3)          # a painted backdrop
        p.poly([(-9.4, .2), (-9.4, 3.2), (-5, 4.4), (0, 3.0), (4, 4.8), (9.4, 3.4), (9.4, .2)], '#6d9468')
        p.poly([(-9.4, .2), (-9.4, 1.8), (-3, 2.4), (3, 1.7), (9.4, 2.2), (9.4, .2)], '#86a86e')
        for s in (-1, 1):
            p.line([(s * 11.4, 0), (s * 11.0, 8.2)], '#22242c', .22)
            p.poly([(s * 11.6, 8.8), (s * 10.0, 9.2), (s * 9.8, 7.8), (s * 11.4, 7.6)], '#30333d', edge=E.INK, ew=.08)
        p.poly([(-6.4, 0), (1.6, 0), (1.6, 1.7)], '#a87a45', edge=E.INK, ew=.09)
        E.motorcycle(p, -1.6, 1.02, 1.05, 12)
        with p.at(6.6, 1.2, -8, 1.0):                           # the clapper
            p.box(-1.5, -1.0, 1.5, 1.0, '#1d1f26', edge='#e9e4d8', ew=.08)
            a = 24 * max(0, 1 - f.since(i, .25) / .16) if f.since(i) > .25 else 24
            with p.at(-1.5, 1.05, a):
                p.box(0, 0, 3.0, .42, '#e9e4d8', edge=E.INK, ew=.05)
                for n in range(4):
                    p.poly([(.1 + n * .75, 0), (.45 + n * .75, 0), (.65 + n * .75, .42), (.3 + n * .75, .42)], '#1d1f26')
    E.light(f, -10.2, 8.4, -1.5, 1.5, half=.24, a=.30)
    E.light(f, 10.2, 8.4, -1.0, 1.5, half=.24, a=.30)
    f.bloom(.35, 185)
    k = f.k(i, when(f, i, .52) - f.q[i][0], .16)
    if k > 0:
        x = f.s
        x.c.save()
        x.c.translate(W / 2 - 90, 470)
        x.c.rotate(-.16)
        q = 1 + .5 * (1 - k)
        x.c.scale(q, q)
        w = x.width('MADE UP', 230) + 90
        x.c.set_source_rgba(.80, .10, .08, .95 * k)
        x.c.set_line_width(16)
        x.c.rectangle(-w / 2, -205, w, 270)
        x.c.stroke()
        x.text('MADE UP', 0, 20, 230, (.86, .12, .10), k, outline=.05)
        x.c.restore()


SHOTS = [('open1', s_open), ('camp1', s_camp), ('door1', s_door), ('down1', s_down), ('sand1', s_sand), ('tom1', s_tom)]


def draw(f):
    shot, first = shot_of(N, SHOTS, f.i)
    shot(f, first)
    u = f.since(first, -.04)
    if first and u < .3:                                        # a short breath between shots
        f.veil('#0b0703', 1 - u / .3)


def cover(f):
    draw(f)


def sound(m):
    m.fx(m.boom(), 0)
