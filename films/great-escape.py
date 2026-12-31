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
    ('Bed boards set the size of the tunnel, drain entrance, hockey sticks and ping-pong bats, 38 men out by 2 a.m., rope signals, photographs of Tom, generals and the number 50, the memorial, milk cans still in place', 'https://dipsy.pbs.org/wgbh/nova/transcripts/3117_greatesc.html'),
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
    ('Up to eight feet a day; fifty men shot in small groups', 'https://www.worldhistory.org/article/3044/the-great-escape-from-stalag-luft-iii/'),
    ('Tens of thousands of soldiers and police searched', 'https://www.gov.uk/government/news/raf-officers-make-a-great-escape'),
    ('How the three got away: a Swedish ship, trains, a bicycle, the Pyrenees', 'https://www.pbs.org/wgbh/nova/greatescape/three.html'),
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
    ('down13b', 'It even has stations. Two of them,|named after places in *London.*', None, .30),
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
    out = cv2.convertScaleAbs(cv2.resize(E._soil()[300:840, :960], (W, H)), alpha=.42)      # earth, until the picture arrives
    for j in range(1, n):
        out[:, j * (wide + gap) - gap:j * (wide + gap)] = 10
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
        cx, cy, z = f.track([(0, (111, -15.2, 24.2)), ((c('open2'), -.1), (112, -28.9, 78))], 1.2)
        if i == c('open2'):
            cx = mix(cx, x + 1.5, f.k(i, -.1, 1.0))
        f.view(cx, cy, z * (1 + .008 * min(t, 4)))
        outside(f, 'winter', 'night', hut=None)
        E.tunnel(f, -10, 336)
        with f.world() as p:
            E.rider(p, x, t=t)
            if z < 60:
                p.lamp(109 + 1.7 * t, 3.4, 8, (1, .95, .74), .50)
                E.man(p, 109 + 1.7 * t, .8, 6.1, 'guard', rifle=1, **E.walk(t, .8, 4.2))
        E.light(f, 98, 26, 110.5 + 1.7 * t, 0, half=.15, a=.34)
        f.bloom(.55, 175)
        snowing(f)
        if i == 0:
            k = 1 - f.k(1, -.2, .2)
            span(f, (81, -1.4), (81, -27.4), '', WHITE, k, w=8)
            f.tag('30 FEET', 81, -8.6, WHITE, k, 70, 'c')
            f.big(0, 'SECRET RAILROAD', 560, 150, GOLD, 'UNDER A PRISON CAMP', -.3)
        else:
            a, b, e = part(f, i, .24), part(f, i, .44), part(f, i, .76)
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
            f.view(170, 2, mix(4.75, 5.05, cl(f.since(i) / 5)), 540)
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
        f.view(0, 0, 1 + .016 * f.since(i))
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
        k = part(f, i, .42) * (1 - low)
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
        f.bloom(.45, 200)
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
    f.hud('SHUT IN', f'{int(round(v))} SEC', colour=GREEN if v >= 19.5 else GOLD, a=ss((t - T0[3] + .1) / .2))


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
        f.view(0, 0, 96 + 2.2 * f.since(i), 560)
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
                with p.at(-4.55 + s * .38, -25.55, -18 * s, .62 + .1 * ks[2]):
                    p.box(-.10, -.95, .10, -.3, '#a87a45', ks[2], edge=E.INK, ew=.03)
                    p.disc(0, .15, .52, '#c0392b', ks[2], edge=E.INK, ew=.04, squash=1.1)
        f.label('PING-PONG PADDLES', -3.7, -25.6, 84, GOLD, ks[2], 'l')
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
    p.poly([(-.80, 3.12), (-.05, 2.70), (.05, 2.70), (.80, 3.12), (.80, 3.62), (-.80, 3.62)], '#4b5b78')
    p.line([(0, 2.72), (0, 3.5)], '#3a475f', .03)
    for s in (-1, 1):
        p.line([(s * .82, 3.1), (s * .80, 3.6)], E.INK, .04)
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
                x = -13.2 + n * 5.6 + 1.5 * u - 24 * (1 - eo(k))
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
        f.view(0, 0, 1 + .016 * f.since(i))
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
        f.view(mix(36, 48, cl(u / 1.5)), 2, 11.5, 520)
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
        f.rain(26, 5, .28, '#c98a3c', 40, 0, -10, 80, .9, 4, .4)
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
    f.view(0, 4.6, 73 + 1.4 * f.since(i), 620)                  # and the stunt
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



def theater(f, sand=0., full=True, laugh=0., skip=1, play=True):
    """The theater with its audience and two actors."""
    t = f.t
    f.sky([(0, '#5d7391'), (40, '#3f5474'), (90, '#2a3b58')])
    E.ground(f, .8, dark=.8, warm=(.92, .96, 1.1))
    f.art(E.theater())
    E.under_seats(f, sand)
    with f.world() as p:
        for n, (x, y) in enumerate(E.SEATS):
            if abs(f.px(x, 0)[0] - W / 2) > W / 2 + 90:
                continue
            E.chair(p, x, y)
            if full and n >= skip:
                E.sitter(p, x - .1, y + .16, 'officer' if n >= 15 else ('blue', 'knit', 'gray', 'greatcoat')[(n * 3) % 4], t=t + n * .7, laugh=laugh, hair=n % 4, skin=n % 4)
        a = math.sin(t * 2.6)
        if not play:
            return
        E.man(p, 30.5, 4.8, 5.9, 'suit', hat=None, arm=(92 + 24 * a, 20), arm2=(-20, 40), hair=2)
        E.man(p, 36.5, 4.8, 5.8, 'civil', hat=None, face=-1, arm=(60 - 30 * a, 50), arm2=(100 + 20 * a, 20), hair=1, skin=2, nod=6 * a)


def paper(p, x, y, w, h, turn=0., tone='#efe3c4', edge='#8a7448'):
    with p.at(x, y, turn):
        p.box(-w / 2 + 8, -h / 2 - 10, w / 2 + 8, h / 2 - 10, '#000000', .28, r=10)
        p.box(-w / 2, -h / 2, w / 2, h / 2, tone, edge=edge, ew=4, r=10)


def desk(f, seed=0):
    f.view(0, 0, 1)
    f.sky([(-600, '#22160d'), (600, '#4a3018')])
    with f.world() as p:
        for n in range(9):
            p.line([(-960, -520 + 128 * n + 6 * math.sin(n + seed)), (960, -512 + 128 * n)], '#1a110a', 5, .8)
        p.lamp(-200 + 70 * math.sin(f.t * .9), 300, 1100, (1, .80, .46), .24 + .03 * math.sin(f.t * 1.7))


def head(p, x, y, s, n, tone='#667c9e'):
    """A passport photo without a face."""
    p.box(x - s, y - s * 1.25, x + s, y + s * 1.25, '#b9b4a6', edge='#5a4f3c', ew=s * .04)
    with p.clip([(x - s, y - s * 1.25), (x + s, y - s * 1.25), (x + s, y + s * 1.25), (x - s, y + s * 1.25)]):
        p.disc(x, y - s * 1.35, s * .92, tone, edge=E.INK, ew=s * .05, squash=.95)
        p.poly([(x - s * .18, y - s * .55), (x, y - s * 1.0), (x + s * .18, y - s * .55)], '#efe9da')
        p.disc(x, y + s * .12, s * .50, E.SKIN[n % 4], edge=E.INK, ew=s * .05, squash=1.18)
        p.poly([(x - s * .54, y + s * .10), (x - s * .50, y + s * .66), (x, y + s * .84), (x + s * .50, y + s * .66), (x + s * .54, y + s * .10), (x + s * .36, y + s * .42), (x, y + s * .50), (x - s * .36, y + s * .42)], E.HAIR[n % 4])


def compass(p, x, y, r, turn):
    p.disc(x + r * .06, y - r * .10, r * 1.02, '#000000', .3)
    p.disc(x, y, r, '#2a2420', edge=E.INK, ew=r * .06)
    p.disc(x, y, r * .82, '#efe6cf')
    for k in range(4):
        a = k * math.pi / 2
        p.line([(x + r * .62 * math.cos(a), y + r * .62 * math.sin(a)), (x + r * .76 * math.cos(a), y + r * .76 * math.sin(a))], '#3a2f24', r * .05)
    a = math.radians(turn)
    c, s = math.cos(a), math.sin(a)
    p.poly([(x + r * .62 * c, y + r * .62 * s), (x - r * .12 * s, y + r * .12 * c), (x + r * .12 * s, y - r * .12 * c)], '#c0392b')
    p.poly([(x - r * .62 * c, y - r * .62 * s), (x - r * .12 * s, y + r * .12 * c), (x + r * .12 * s, y - r * .12 * c)], '#3a4458')
    p.disc(x, y, r * .08, '#d9b45a')


def s_win(f, i0):
    c, i, t = N, f.i, f.t
    if i == c('win1'):
        f.view(mix(72, 92, f.k(i, 0, 5)), 2, 7.2, 520)
        outside(f, 'winter', 'day', hut='cut')
        E.ground(f, .8, dark=.72)
        f.art(E.barrack(True, True))
        E.shaft(f)
        E.tunnel(f, 1, 46)
        with f.world() as p:
            for n, x in enumerate((26, 40, 52, 118, 140)):
                E.man(p, x + 5 * math.sin(t * .3 + n), .7, 6, 'greatcoat' if n < 3 else 'guard', **E.walk(t, .6, 4, n))
            p.lamp(46, -29, 9, (1, .85, .5), .8)
        f.bloom(.45, 200)
        snowing(f, 200)
        big(f, 'win1', 'JANUARY 1944', WHITE, 150)
        f.label('HARRY', 23, -46, 110, GOLD, f.k(i, .8, .3))
        return
    if i == c('win2'):
        f.view(mix(26, 30, f.k(i, 0, 3)), 3.4, 38, 620)
        outside(f, 'winter', 'day')
        u = f.since(i)
        with f.world() as p:
            for n in range(3):
                x = 14 + n * 9.5 + 2.2 * u
                for m in range(26):
                    a, b, e, h = R[m + 30 * n]
                    q = x - .5 - m * .42
                    p.disc(q, .80 + .10 * b, .34 + .22 * e, '#f0b41e', max(0, 1 - m / 30), squash=.5)
                E.man(p, x, .75, 6, ('greatcoat', 'blue', 'greatcoat')[n], hair=n, scarf='#8a2f22', **E.walk(t, .8, 5.4, n))
            E.man(p, 48, .75, 6.2, 'guard', face=-1, rifle=1, arm=(78 * f.k(i, .9, .25), 4), lean=6)
        snowing(f, 130)
        big(f, 'win2', 'IMPOSSIBLE', RED, 150, delay=when(f, i, .5) - f.q[i][0], y=195)
        return
    if i == c('win3'):
        f.view(mix(0, 3, f.k(i, 0, 5)), 9.6, 20.5, 520)
        theater(f, 0.)
        f.bloom(.45, 185)
        snowing(f, 60, .6)
        big(f, 'win3', 'THE THEATER', WHITE, 130, y=150)
        return
    if i == c('win4'):
        f.view(mix(17, 19, f.k(i, 0, 3)), 7.6, 58, 560)
        theater(f, 0., laugh=1.)
        f.bloom(.45, 185)
        k = part(f, i, .62, .3)
        f.arrow((13.6, 13.6), (13.6, 9.6), GOLD, 13, k)
        f.label('GERMAN OFFICERS', 13.8, 14.1, 88, GOLD, k)
        return
    if i == c('win5'):
        x0, y0 = E.SEATS[0]
        d = when(f, i, .58)
        k = ss((t - d) / .5)
        f.view(x0 + 2.4, 8.6, mix(68, 78, f.k(i, 0, 3)), 560)
        theater(f, .32, skip=2)
        with f.world() as p:
            p.box(x0 - 1.1, y0 - .5, x0 + 1.0, y0 + .1, '#120c08')
            with p.at(x0 + .9, y0 - .02, -76 * k):             # the seat and a piece of floor fold up together
                p.box(-2.0, -.12, 0, .12, '#c79a62', edge=E.INK, ew=.05)
                with p.at(-.9, .1):
                    E.chair(p, 0, 0, tone='#e0a92c')
            E.man(p, x0 - 2.8, y0 + .4, 5.9, 'knit', arm=(60, 10), arm2=(48, 20), lean=16, nod=14, hair=1)
            if k > .6:
                for a, b, e, h in R[:60]:
                    v = (a + t * 1.4) % 1
                    p.disc(x0 - .4 + .5 * (b - .5), y0 + 2.4 - 7.4 * v * v, .05 + .06 * h, '#ffd75e')
                p.poly([(x0 - 1.1, y0 + 3.0), (x0 - .2, y0 + 2.9), (x0 - .3, y0 + 2.2), (x0 - .9, y0 + 2.3)], '#e9e0c8', edge=E.INK, ew=.05)
        f.bloom(.4, 190)
        f.tag('13', x0 + 1.9, y0 + 4.2, GOLD, f.k(i, .35, .2) * (1 - f.k(i, d - f.q[i][0], .2)), 110, 'c')
        big(f, 'win5', 'SEAT 13', GOLD, 150, y=180)
        return
    if i == c('win6'):
        f.view(mix(-8, -6, f.k(i, 0, 3)), 7.4, mix(22, 24, f.k(i, 0, 4)), 520)
        theater(f, .30 + .66 * ss((t - when(f, i, .30)) / 1.8), laugh=1.)
        f.bloom(.4, 190)
        big(f, 'win6', 'TONS OF SAND', GOLD, 150, delay=when(f, i, .55) - f.q[i][0], y=165)
        return
    if i == c('win7'):
        f.view(mix(15.4, 16.2, f.k(i, 0, 4)), 7.2, 62, 580)
        theater(f, 0., full=False)
        k = part(f, i, .34, .5)
        fl = max(0, 1 - abs(t - when(f, i, .80)) * 4)
        with f.world() as p:
            p.box(4, 2.6, 18.4, 3.2, '#a5784a', edge=E.INK, ew=.06)
            E.camera(p, 17.0, 3.2, .95, 1, fl)
            E.man(p, 14.0, 3.2, 5.9, 'blue', face=-1 if k < .95 else 1, arm=(64, 10), arm2=(20, 40))
            E.man(p, 7.6, 3.2, 6, 'officer', arm=(70 * k, 8), arm2=(-10, 20), skin=1)
            x = mix(9.7, 11.6, k)
            p.box(x - .34, 5.9, x + .34, 6.55, '#e0a92c', edge=E.INK, ew=.05)
            p.box(x - .42, 6.5, x + .42, 6.62, '#22242c')
            p.box(x - .42, 5.82, x + .42, 5.94, '#22242c')
        f.bloom(.4, 185)
        f.veil('#ffffff', .4 * fl)
        f.arrow((10.8, 9.8), (mix(9.7, 11.6, k), 6.9), GOLD, 12, k)
        f.label('CAMERA FILM', 10.8, 10.2, 96, GOLD, k)
        return
    if i == c('win8'):
        desk(f)
        d = [when(f, i, u) for u in (.30, .50, .70)]
        with f.world() as p:
            for n, x in enumerate((-560, 0, 560)):
                k = eo(f.since(i, .1 + .15 * n) / .4)
                y = mix(-900, -20, k)
                turn = (-5, 2, 6)[n]
                with p.at(x, y, turn):
                    p.box(-232, -300, 248, 300, '#000000', .3, r=16)
                    p.box(-240, -290, 240, 310, '#7f8f7a', edge=E.INK, ew=6, r=16)
                    p.box(-215, -268, 215, 288, '#efe7d0', r=8)
                    head(p, -98, 128, 92, n + 1, ('#6b5140', '#454a5c', '#5d6a55')[n])
                    for m in range(4):
                        p.line([(20, 210 - 46 * m), (190 - 30 * (m % 2), 210 - 46 * m)], '#6d6452', 7)
                    for m in range(5):
                        p.line([(-190, -44 - 42 * m), (190 - 60 * (m % 3), -44 - 42 * m)], '#8d836c', 5)
                    q = ss((t - d[n]) / .12)
                    if q > 0:                                   # the stamp comes down
                        p.disc(110, -150, 86, None, .9 * q, edge='#7a2f86', ew=9)
                        p.disc(110, -150, 62, None, .9 * q, edge='#7a2f86', ew=4)
                        p.line([(52, -176), (168, -124)], '#7a2f86', 12, .9 * q)
                v = t - d[n]
                if -.35 < v < .35:
                    h = 260 * abs(v) / .35
                    p.box(x + 60, y - 110 + h, x + 175, y - 60 + h, '#3a2618', edge=E.INK, ew=5)
                    p.disc(x + 118, y + 20 + h, 44, '#8a5a30', edge=E.INK, ew=5)
                    p.box(x + 98, y - 62 + h, x + 138, y + h, '#8a5a30')
        big(f, 'win8', 'FAKE PASSPORTS', GOLD, 130, delay=when(f, i, .60) - f.q[i][0], y=150)
        return
    if i == c('win8b'):
        desk(f, 3)
        k = f.k(i, 0, .5)
        n = int(500 * eo((t - when(f, i, .42)) / 1.3))
        with f.world() as p:
            paper(p, -470, -10, 780, 700, -4 + 4 * (1 - k))
            with p.at(-470, -10, -4):                           # a hand-drawn map
                r = [(-340 + 40 * m, 110 + 60 * math.sin(m * .7) + 24 * math.sin(m * 1.9)) for m in range(18)]
                p.line(r, '#5f8fb0', 16)
                for q in range(5):
                    p.line([(-330 + 66 * m, -240 + 110 * q + 36 * math.sin(m * .8 + q * 2)) for m in range(11)], ('#a5713f', '#6d6452')[q % 2], 5, .9, dash=None if q % 2 else [22, 14])
                g = cl(f.since(i, .2) / 1.5)
                p.line([(-300 + 580 * g * m / 12, -180 + 420 * g * m / 12 + 40 * math.sin(m * 1.1)) for m in range(13)], (.80, .13, .10), 11, 1, dash=[24, 18])
                for m, (x, y) in enumerate(((-300, -180), (-90, -40), (110, 40), (280, 250))):
                    p.disc(x, y, 17, '#efe3c4', edge='#3a2f24', ew=6)
                for a, b, e, h in R[:22]:
                    x, y = -330 + 660 * a, -300 + 600 * b
                    p.poly([(x - 16, y - 12), (x + 16, y - 12), (x, y + 24)], '#7f9468', .8, edge='#3a2f24', ew=2)
            for m in range(20):
                q = ss((t - when(f, i, .42) - .05 * m) / .2)
                if q > 0:
                    x, y = 200 + (m % 5) * 160, 250 - (m // 5) * 165
                    compass(p, x, y, 68 * q, 90 + 26 * math.sin(t * 2.2 + m * 1.3) * math.exp(-.2 * f.since(i)) + 8 * m)
        big(f, 'win8b', f'{n} COMPASSES' if n < 500 else 'ABOUT 500 COMPASSES', GOLD, 120, delay=when(f, i, .42) - f.q[i][0], y=150) if n else None
        return
    if i in (c('win9'), c('win10')):
        jail = i == c('win10')
        u = f.since(i)
        x = (177 if jail else 92) + 1.0 * u
        f.view(mix(176, 182, f.k(i, 0, 4)) if jail else mix(86, 90, f.k(i, 0, 4)), -13.3, 19.5, 560)
        outside(f, 'winter', 'day', hut=None)
        E.ground(f, .8, dark=.62)
        E.tunnel(f, -10, x, 1., head=False)
        s = math.sin(t * 7)
        with f.world() as p:
            E.prone(p, x - 6.8, -29.25, 5.7, 'johns', arm=(166 + 10 * s, 6), arm2=(172 - 8 * s, 6))
            E.rider(p, x - 17, t=t, wear='johns', bag=False)
            if jail:
                for n in range(6):                              # men in the cells
                    q = 151 + n * 10.33
                    if n % 2 == 0:
                        E.man(p, q + 3.4, 1.0, 5.7, ('blue', 'knit', 'gray')[n // 2], leg=(82, -80), leg2=(78, -76), arm=(30, 50), nod=18, hair=n % 4)
                    else:
                        E.man(p, q + 5 + 1.4 * math.sin(t + n), 1.0, 5.8, ('blue', 'gray', 'knit')[n // 2], face=1 if math.cos(t + n) > 0 else -1, hair=n % 4, **E.walk(t, .5, 4, n))
                for n in range(5):
                    q = 160.3 + n * 10.33
                    p.box(q - .2, 1, q + .2, 10.4, '#6b4438', edge=E.INK, ew=.08)
            else:
                E.man(p, 104 - 1.6 * u, .75, 6.2, 'guard', rifle=1, face=-1, **E.walk(t, .8, 4.6))
                E.mike(p, 80, -9, t, 1.5, .8, 6)
        f.bloom(.4, 200)
        snowing(f, 70, .7)
        if jail:
            big(f, 'win10', 'UNDER THE JAIL', RED, 150, delay=.2, y=620)
        else:
            big(f, 'win9', 'UNDER THE FENCE', GOLD, 140, delay=.9, y=640)
        return
    if i in (c('win11'), c('win12')):
        f.view(166, 2, mix(4.75, 4.95, f.k(c('win11'), 0, 5)), 430)
        outside(f, 'winter', 'day', hut='cut')
        E.ground(f, .8, dark=.72)
        E.shaft(f)
        E.tunnel(f, 1, 336)
        f.bloom(.4, 205)
        if i == c('win11'):
            k = part(f, i, .40, .5)
            with f.world() as p:
                with p.at(mix(40, 0, eo(k)), -60, -90, .999):
                    E.liberty(p, a=k)
            span(f, (0, -20), (336, -20), '', GOLD, f.k(i, .1, .5), w=10)
            f.label('MORE THAN 330 FEET', 168, -15.5, 90, GOLD, f.k(i, .1, .5))
            f.label('305 FEET', 322, -84, 84, WHITE, part(f, i, .72))
            return
        for n, (x, y) in enumerate(((-18, -8), (36, -8), (87, -14), (228, 26))):
            badge(f, n + 1, *f.px(x, y), 1, ok=ss((t - when(f, i, .02 + .15 * n)) / .1), r=54)
        big(f, 'win12', 'ALL FOUR BEATEN', GREEN, 140, delay=when(f, i, .70) - f.q[i][0], y=165)
        return
    f.view(mix(334, 342, f.k(i, 0, 2.5)), -13.3, 19, 560)          # the end of the tunnel, and where the trees really are
    outside(f, 'winter', 'dusk', hut=None)
    E.ground(f, .8, dark=.55, warm=(.96, .92, 1.0))
    E.tunnel(f, 200, 335)
    E.shaft(f, 336, E.FLOOR, -8)
    with f.world() as p:
        E.man(p, 335.9, -20 + 3 * f.k(i, 0, 2), 5.4, 'johns', arm=(150, 14), arm2=(146, 20), leg=(30, -50), leg2=(8, -40))
        for k in range(6):
            p.disc(336 + .7 * math.sin(k * 5), -8 + .3 * k, .5, '#e6b846')
    f.bloom(.4, 190)
    f.arrow((336, 8.4), (336, 2.0), GOLD, 14, 1)
    f.label('?', 336, 9.2, 160, GOLD, .75 + .25 * math.sin(t * 6))


def blueprint(f):
    f.view(0, 0, 1)
    f.sky([(-600, '#123a63'), (600, '#1b4f80')])
    with f.world() as p:
        for x in range(-960, 961, 60):
            p.line([(x, -540), (x, 540)], '#3a74a8', 1.4, .45)
        for y in range(-540, 541, 60):
            p.line([(-960, y), (960, y)], '#3a74a8', 1.4, .45)


def stick(p, x, y, h, tone='#eaf4ff', step=0., w=.10):
    """A drawn man for plans and counts."""
    with p.at(x, y, 0, h):
        for s in (-1, 1):
            p.line([(0, .46), (s * (.07 + .13 * abs(step)), .02)], tone, w)
            p.line([(0, .74), (s * .15, .50)], tone, w * .8)
        p.line([(0, .46), (0, .76)], tone, w * 1.7)
        p.disc(0, .92, .10, tone)


def edge_of_woods(f, time='night', dark=1.):
    outside(f, 'winter', time, hut=None)
    E.tunnel(f, 150, 335, .9 * dark)
    E.shaft(f, 336, E.FLOOR, .8, .9 * dark)
    with f.world() as p:                                        # sand at the rim of the hole
        for a, b, e, h in R[:14]:
            p.disc(336 + (1.2 + 1.1 * b) * (1 if a > .5 else -1), .80 + .06 * e, .16 + .2 * h, '#c9983a', squash=.5)


def s_night(f, i0):
    c, i, t = N, f.i, f.t
    if i == c('night1'):
        f.view(mix(150, 172, f.k(i, 0, 6)), 6, mix(5.6, 5.0, f.k(i, 0, 6)), 540)
        outside(f, 'winter', 'night')
        E.light(f, 291, 35, 330 + 30 * math.sin(t * .7), 0, half=.09, a=.26)
        E.light(f, 108, 24, 60 + 24 * math.sin(t * .6 + 1), 0, half=.09, a=.22)
        f.bloom(.6, 160)
        snowing(f, 240, .9, 14)
        f.hud('THE NIGHT', 'MARCH 24', '1944')
        big(f, 'night1', 'NO MOON', WHITE, 160, delay=when(f, i, .48) - f.q[i][0])
        return
    if i == c('night2'):
        f.view(mix(-44, -36, f.k(i, 0, 3)), 5.4, 25, 560)
        outside(f, 'winter', 'night', hut='cut')
        with f.world() as p:
            for n in range(84):
                a, b, e, h = R[n]
                x = -90 + 96.5 * (n + a * .8) / 84
                if abs(x + 56) > 7.2 or n % 2:
                    E.man(p, x, 2.3, 5.4 + .7 * b, ('civil', 'suit', 'greatcoat', 'civil', 'suit')[n % 5], face=1 if e > .5 else -1, arm=(16 + 40 * (h > .7), 24), arm2=(-8, 20), hair=n % 4, skin=n % 4, nod=5 * math.sin(t * 1.4 + n))
        f.bloom(.4, 185)
        snowing(f, 90)
        f.hud('HUT 104', '200 MEN')
        return
    if i == c('night2b'):
        desk(f, 5)
        with f.world() as p:
            for m in range(13):                                 # the slips
                a, b, e, h = R[m]
                u = cl(f.since(i, .12 * m) / .5)
                q = ss((t - when(f, i, .60)) / .5) if m == 12 else 0
                x, y = -330 + 660 * a, mix(-170 + 130 * b, 190, q)
                x = mix(x, 0, q)
                with p.at(x, mix(-600, y, eo(u)), (e - .5) * 70 * (1 - q), 1 + 1.3 * q):
                    p.box(-62, -34, 62, 34, '#f6efdc' if m < 12 else '#ffe9a8', edge=E.INK, ew=4)
                    p.line([(-40, 0), (40, 0)], '#8d836c', 6) if m < 12 else p.line([(-26, -2), (-6, -18), (30, 20)], '#2f9a4c', 10)
            p.poly([(-470, -60), (470, -60), (390, -330), (-390, -330)], '#5a6d8c', edge=E.INK, ew=8)     # an air force cap, upside down
            p.poly([(-480, -40), (480, -40), (470, -110), (-470, -110)], '#3f4e66', edge=E.INK, ew=7)
            p.poly([(-150, -330), (150, -330), (110, -372), (-110, -372)], '#16181d', edge=E.INK, ew=6)
            p.disc(0, -210, 40, '#d9b45a', edge=E.INK, ew=6)
        big(f, 'night2b', 'A LOTTERY', GOLD, 150, delay=when(f, i, .60) - f.q[i][0], y=170)
        return
    if i == c('night3'):
        desk(f, 1)
        d = when(f, i, .66)
        v = t - d
        f.shake(7 * max(0, 1 - v / .25) if v > 0 else 0)
        with f.world() as p:
            paper(p, 0, -30, 1080, 660, -2)
            with p.at(0, -30, -2):
                head(p, -390, 130, 100, 2, '#6b5140')
                p.box(-520, 262, 520, 312, '#6d6452', .25)
                for m in range(4):
                    p.line([(-230, 210 - 56 * m), (460 - 90 * (m % 2), 210 - 56 * m)], '#6d6452', 9)
                for m in range(4):
                    p.line([(-490, -70 - 60 * m), (-40 - 60 * (m % 3), -70 - 60 * m)], '#8d836c', 7)
            h = 640 * cl(-v / .22) if v < 0 else 900 * ss((v - .16) / .5)
            if h < 880:
                p.box(-60, -210 + h, 520, -120 + h, '#3a2618', edge=E.INK, ew=6)
                p.box(170, -120 + h, 290, 10 + h, '#8a5a30', edge=E.INK, ew=6)
                p.disc(230, 60 + h, 90, '#8a5a30', edge=E.INK, ew=6)
        if v > .1:
            x = f.s
            x.c.save()
            x.c.translate(W / 2 + 235, 712)
            x.c.rotate(-.07)
            x.c.set_source_rgba(.68, .12, .10, .95)
            x.c.set_line_width(10)
            x.c.rectangle(-285, -88, 570, 146)
            x.c.stroke()
            x.text('24 MAR 1944', 0, 26, 112, (.68, .12, .10), 1, outline=0, shadow=False)
            x.c.restore()
        big(f, 'night3', 'TONIGHT OR NEVER', RED, 130, delay=d - f.q[i][0] + .25, y=140)
        return
    if i == c('night4'):
        blueprint(f)
        u = f.since(i)
        with f.world() as p:
            line = '#eaf4ff'
            p.line([(-960, 40), (960, 40)], line, 5)
            p.line([(-960, -300), (250, -300), (250, 40)], line, 5)
            p.line([(-960, -250), (200, -250), (200, 40)], line, 5)
            for n in range(12):                                 # the trees, as they imagine them
                x = 40 + n * 86 + 20 * (n % 2)
                p.line([(x, 40), (x, 130)], line, 5)
                p.poly([(x - 48, 130), (x + 48, 130), (x, 340)], None, edge=line, ew=5)
            p.line([(-520, 40), (-520, 190)], line, 6)
            p.line([(-480, 40), (-480, 190)], line, 6)
            for n in range(9):
                v = u * 1.5 - n * .55
                if v > 0:
                    x = 225 + 210 * v
                    stick(p, x, 40, 130, GOLD if n % 3 == 0 else '#ffffff', math.sin(t * 9 + n))
                x = -900 + (n * 150 + u * 330) % 1100
                p.poly([(x - 40, -285), (x + 50, -285), (x + 50, -268), (x - 40, -262)], line)
        f.s.text('THE FENCE', 460, 340, 52, WHITE, 1, outline=.08)
        f.hud('THE PLAN', '1 MAN', 'EVERY MINUTE', GREEN)
        return
    if i == c('night5'):
        d = when(f, i, .60)
        push = max(0, math.sin((t - d) * 11)) * (t > d)
        f.view(337.5, mix(-3.6, -2.8, f.k(i, 0, 3)), 74, 540)
        outside(f, 'winter', 'night', hut=None)
        E.shaft(f, 336, E.FLOOR, -.4, .9)
        with f.world() as p:
            p.box(334.7, -.75, 337.3, -.05, '#8a5f36', edge=E.INK, ew=.06)
            for n in range(5):
                p.line([(334.7 + n * .55, -.75), (334.7 + n * .55, -.05)], '#5a3c20', .05)
            y = mix(-10.5, -7.15, ss(f.since(i) / 1.4)) + .10 * push
            E.man(p, 335.95, y, 5.6, 'suit', arm=(164, 6 - 8 * push), arm2=(158, 14 - 8 * push), leg=(36, -58), leg2=(14, -40), hair=2)
            E.fatlamp(p, 335.4, -11.9, .5, 1, t)
            for a, b, e, h in R[:26]:
                v = (t - d - .4 * a) % .6
                if t > d:
                    p.disc(335 + 2 * b, -.8 - 5 * v * v * 3, .03 + .05 * h, '#cfe0f2', 1 - v)
        f.bloom(.45, 180)
        snowing(f, 60)
        big(f, 'night5', "WON'T MOVE", RED, 170, delay=d - f.q[i][0] + .1)
        return
    if i == c('night6'):
        f.view(336, -.5, mix(190, 200, f.k(i, 0, 3)), 600)
        f.sky(NIGHT, 1)
        E.ground(f, .9, **COLD)
        u = cl((t - when(f, i, .32)) / (f.q[i][1] - when(f, i, .32)))
        hit = max(0, math.sin(t * 9))
        with f.world() as p:
            p.box(334.6, -3.4, 337.4, -.10, '#24160c')
            for n in range(6):
                p.box(334.7 + n * .45, -.80, 334.7 + n * .45 + .42, -.12, E.WOOD[n % 4], edge=E.INK, ew=.03)
            r = np.random.default_rng(6)                        # ice between the boards
            for a, b, e, h in r.random((60, 4)):
                x, y = 334.6 + 2.8 * a, -.84 + .8 * b
                if a < .92 - .75 * u or b > .7 - .5 * u:
                    p.poly([(x - .10, y), (x, y + .16 + .1 * e), (x + .12, y + .04), (x + .02, y - .12)], '#dff0ff', .55 + .3 * h, edge='#8fb8dc', ew=.012)
            for n in range(9):
                x = 334.75 + n * .31
                p.poly([(x - .07, -.82), (x + .07, -.82), (x, -.82 - (.35 + .3 * ((n * 7) % 5) / 5) * (1 - .7 * u))], '#cfe6fb', .9, edge='#8fb8dc', ew=.012)
            with p.at(336.3 + .4 * math.sin(t * 1.3), -1.95 + .55 * hit, 10):  # a fist around an old kitchen knife
                p.poly([(-.34, -.95), (.34, -.95), (.52, -2.6), (-.52, -2.6)], '#454a5c', edge=E.INK, ew=.03)
                p.poly([(-.13, .10), (.13, .10), (.13, .70), (-.02, 1.02), (-.13, .84)], '#c9d0da', edge=E.INK, ew=.022)
                p.line([(.07, .14), (.07, .68)], '#8d97a3', .03)
                p.box(-.17, -.30, .17, .12, '#6d4524', edge=E.INK, ew=.022)
                for q in range(4):                              # four fingers, one above the other
                    p.box(-.36, -.92 + .17 * q, .33, -.76 + .17 * q, E.SKIN[0], edge=E.INK, ew=.022, r=.07)
                p.box(-.40, -.84, -.24, -.30, E.SKIN[0], edge=E.INK, ew=.022, r=.07)
            for a, b, e, h in R[:40]:
                v = (a + t * 1.3) % 1
                p.disc(336.2 + 1.6 * (b - .5), -.9 - 2.4 * v * v, .02 + .035 * h, '#e8f5ff', .9 * (1 - v))
            p.lamp(336, -2.4, 2.4, (1, .74, .36), .45)
        f.bloom(.35, 200)
        m = int(90 * u)
        f.hud('LOST', f'{m // 60} H {m % 60:02d} MIN', colour=RED)
        big(f, 'night6', 'FROZEN SOLID', SKY, 140, delay=.05)
        return
    if i == c('night7'):
        f.view(mix(343, 341, f.k(i, 0, 4)), 4.2, mix(40, 44, f.k(i, 0, 4)), 640)
        edge_of_woods(f)
        up = ss(f.since(i, .5) / .9)
        with f.world() as p:
            E.man(p, 336, mix(-6.4, -3.2, up), 5.9, 'suit', face=1 if math.sin(t * 1.7) > -.2 else -1, arm=(100, 40) if up > .8 else (150, 10), arm2=(104, 36), hair=2, nod=-4)
            p.lamp(336, .8, 4.5, (1, .8, .46), .35)
            for n in range(3):                                  # breath
                u = (t * .5 + n / 3) % 1
                p.disc(337.2 + 1.8 * u, 3.0 + .7 * u, .2 + .5 * u, '#dfe8f5', .22 * (1 - u) * up)
        f.bloom(.45, 180)
        snowing(f, 160)
        f.hud('MARCH 24', '10:30 PM')
        big(f, 'night7', 'NO TREES', RED, 160, delay=when(f, i, .60) - f.q[i][0], y=230)
        return
    if i == c('night8'):
        f.view(mix(338, 334, f.k(i, 0, 1.4)), mix(5, 6, f.k(i, 0, 1.2)), mix(30, 11.6, f.k(i, 0, 1.0)), 640)
        edge_of_woods(f)
        with f.world() as p:
            E.man(p, 336, -3.2, 5.9, 'suit', arm=(100, 40), arm2=(104, 36), hair=2)
            p.lamp(336, .8, 9, (1, .8, .46), .5)
        E.light(f, 298, 33, 318 + 6 * math.sin(t), 0, half=.12, a=.26)
        f.bloom(.5, 170)
        snowing(f, 120)
        big(f, 'night8', 'TOO SHORT', RED, 220, delay=.45, y=290)
        return
    if i == c('night9'):
        f.view(332, 11, mix(16.4, 17.2, f.k(i, 0, 5)), 640)
        edge_of_woods(f)
        with f.world() as p:
            E.man(p, 336, -3.6, 5.9, 'suit', arm=(100, 40), arm2=(104, 36), hair=2, face=-1)
            E.man(p, 292, 29.0, 5.6, 'shadeguard', hat='cap', face=1)
        E.light(f, 298, 33.4, 322 + 7 * math.sin(t * .9), 0, half=.12, a=.30)
        f.bloom(.5, 170)
        snowing(f, 120)
        k, m = part(f, i, .05, .3), part(f, i, .52, .3)
        span(f, (338, 9), (364.5, 9), '', RED, k, w=12)
        f.label('ABOUT 30 FEET', 351, 10.8, 84, RED, k)
        span(f, (297.5, 3.6), (334.4, 3.6), '', GOLD, m, w=12)
        f.label('45 FEET', 315, 5.2, 84, GOLD, m)
        return
    if i == c('night10'):
        f.view(351, 4.6, mix(30, 32, f.k(i, 0, 4)), 640)
        edge_of_woods(f)
        k = f.k(i, .15, .9)
        d = [when(f, i, .60), when(f, i, .60) + .38]
        tug = sum(max(0, 1 - abs(t - q - .12) * 6) for q in d)
        with f.world() as p:
            p.box(367.4, .6, 369.0, 26, '#4a3a30', edge=E.INK, ew=.12)
            E.man(p, 370.6, .8, 6, 'civil', face=-1, arm=(70, 10 + 30 * tug), arm2=(60, 20 + 30 * tug), lean=-8 * tug, hair=1)
            pts = [(mix(336.6, 368.4, u * k), .95 + (.22 * math.sin(u * 17 + t * 2) * (1 - tug) + .5 * u * u)) for u in np.linspace(0, 1, 50)]
            p.line(pts, E.INK, .30)
            p.line(pts, GOLD if tug > .2 else '#f0dfb0', .20)
            E.man(p, 335.9, -3.6, 5.9, 'suit', arm=(96, 30), arm2=(100, 34), hair=2)
            for n in range(2):
                if t > d[1] + .3 + .5 * n:
                    v = t - d[1] - .3 - .5 * n
                    E.man(p, 338 + 11 * v, .8, 5.9, ('suit', 'greatcoat')[n], lean=22, **E.walk(t, 1.1, 10, n))
            p.lamp(336, .8, 5, (1, .8, .46), .4)
        f.bloom(.45, 180)
        snowing(f, 130)
        for n in range(2):
            f.label('TUG', 361 + 4 * n, 6.4 + 1.5 * n, 100, GOLD, ss((t - d[n]) / .1) * (1 - ss((t - d[n] - .9) / .3)))
        big(f, 'night10', '2 TUGS = GO', GOLD, 150, delay=d[1] + .1 - f.q[i][0], y=210)
        return
    if i == c('night10b'):
        u = f.since(i)
        x = 206 + 9 * u
        f.view(x + 1, -28.3, 64, 520)
        deep(f, .5)
        E.tunnel(f, 0, 336, 1.)
        with f.world() as p:
            E.room(p, 220.6, 227.4, -30, -26.2, 5, 1.)
            p.line([(220.6, -29.9), (227.4, -29.9)], '#7a4e28', .10)
            E.man(p, 225.9, -30, 5.0, 'suit', face=-1, leg=(84, -76), leg2=(70, -96), arm=(66 + 16 * math.sin(t * 5), 10), arm2=(60 - 16 * math.sin(t * 5), 14), lean=10)
            E.rider(p, x, t=t, wear='greatcoat', hair=1)
            p.line([(x + 1.8, -29.56), (min(x + 30, 224.6), -28.4)], '#f0dfb0', .09)
        f.bloom(.5, 170)
        f.hud('THE RIDE', '3 MIN', 'UNDER THE FENCE')
        return
    if i == c('night11'):
        f.view(0, 0, 1)
        f.sky([(-600, '#070c18'), (600, '#16243f')], .5)
        a, b = part(f, i, .06, .3), part(f, i, .60, .3)
        with f.world() as p:
            for n in range(60):
                r, q = divmod(n, 20)
                k = ss((f.since(i) - .1 - .008 * n) / .2)
                stick(p, -640 + q * 78, 250 - r * 118, 104, tuple(mix(u, v, b) for u, v in zip((.92, .95, 1), (.30, .34, .42))), w=.11) if k > .5 else None
            for n in range(10):
                if t > when(f, i, .58) + .07 * n:
                    stick(p, -610 + n * 136, -345, 210, GOLD, w=.11)
        f.s.text('THE PLAN: 60 AN HOUR', 130, 130, 76, WHITE, a, align='l')
        f.s.text('THE NIGHT: 10', 130, 650, 96, GOLD, b, align='l')
        return
    if i in (c('night12'), c('night13')):
        d = when(f, c('night12'), .74)
        off = ss((t - d) / .10)
        if i == c('night13'):
            f.view(170, mix(46, 52, f.k(i, 0, 4)), 4.4, 620)
        else:
            f.view(166, 4, 4.9, 540)
        live = 1 - off * (1 if t > d + .16 or int((t - d) * 22) % 2 else .3)
        outside(f, 'winter', 'night', hut='cut' if live > .5 else 'skin')
        E.shaft(f, lit=.2 + .7 * live)
        E.tunnel(f, 1, 336, live)
        E.shaft(f, 336, E.FLOOR, .8, .2 + .7 * live)
        if live > .05:
            E.light(f, 291, 35, 322 + 10 * math.sin(t * .7), 0, half=.09, a=.26 * live)
            E.light(f, 108, 24, 70 + 20 * math.sin(t * .6 + 1), 0, half=.09, a=.22 * live)
        f.veil('#02040a', .26 * (1 - live))
        if i == c('night13'):
            u = f.since(i)
            with f.world() as p:
                for n in range(3):                              # far away, over Berlin
                    k = .35 + .65 * max(0, math.sin(t * 2.3 + n * 2.1)) ** 6
                    p.lamp(300 + 44 * n, 34, 84, (1, .58, .28), .42 * k)
                for n in range(8):                              # bombers, high up
                    x, y = -10 + 24 * u + n * 38 - 18 * (n % 3), 92 + 21 * (n % 3) + 5 * math.sin(n * 3)
                    with p.at(x, y, 2, 1.75):
                        p.poly([(-1.6, .4), (3.4, .4), (.4, 8.4), (-1.4, 8.4)], '#1d2a48', edge='#0a1020', ew=.2)
                        p.poly([(-9, -.2), (-7, 1.3), (8, 1.0), (9.8, .1), (8, -.9), (-6, -.8)], '#2a3a60', edge='#0a1020', ew=.25)
                        p.poly([(-9.2, .4), (-7, .8), (-9.0, 4.2), (-10.4, 4.2)], '#2a3a60', edge='#0a1020', ew=.2)
                        p.poly([(-1.6, 0), (3.6, 0), (-.8, -7.6), (-2.8, -7.6)], '#34466f', edge='#0a1020', ew=.2)
                        for q in (-2.6, -5.0):
                            p.box(-.8 + q * .1, q - .5, 2.8 + q * .3, q + .4, '#1a2440')
        f.bloom(.55, 165)
        snowing(f, 120, .5)
        if i == c('night12'):
            f.hud('MARCH 24', 'MIDNIGHT', colour=GOLD if live > .5 else RED)
            big(f, 'night12', 'LIGHTS OUT', RED, 170, delay=d - f.q[i][0] + .12)
        else:
            big(f, 'night13', 'AIR RAID', RED, 180, y=200)
        return
    if i == c('night14'):
        f.view(mix(14, 20, f.k(i, 0, 3)), -13.3, 19.5, 560)
        outside(f, 'winter', 'night', hut='skin')
        E.shaft(f, 0, -30, 2, .22)
        E.tunnel(f, 1, 150, .06)
        with f.world() as p:
            pts = [(-30, 13), (-3.2, 12.6), (-3.0, 2.2), (-1.7, -2), (-1.6, -27.6), (0, -28.2), (150, -28.2)]
            E.prone(p, 20, -29.25, 5.7, 'civil', arm=(150, 20), nod=-60, hat=None)
        f.veil('#02040a', .22)
        with f.world() as p:
            p.line(pts, '#14110f', .95)
            p.line(pts, RED, .55, .72 + .28 * math.sin(t * 9))
        f.bloom(.6, 150)
        snowing(f, 60, .5)
        big(f, 'night14', 'THEIR POWER', RED, 180, delay=when(f, i, .45) - f.q[i][0], y=620)
        return
    if i == c('night15'):
        f.view(mix(276, 280, f.k(i, 0, 4)), -28.6, 74, 520)
        deep(f, .26)
        k = f.k(i, .5, .6)
        E.tunnel(f, 0, 336, .10 + .16 * k, lamp='none')
        with f.world() as p:
            for n in range(4):
                E.rider(p, 262 + n * 9.3, t=0, wear=('suit', 'greatcoat', 'civil', 'suit')[n], hair=n, skin=n)
            for n in range(4):
                E.fatlamp(p, 257.4 + n * 9.3, -30, .55, k, t + n)
        f.bloom(.7, 150)
        f.hud('MIDNIGHT TO 1', '0 OUT', colour=RED)
        return
    if i == c('night16'):
        d = when(f, i, .44)
        fall, clear = cl((t - d) / .5), ss((t - when(f, i, .74)) / .9)
        f.view(300, -28.5, 88, 520)
        f.shake(6 * max(0, 1 - (t - d) / .7) if t > d else 0)
        deep(f, .34)
        E.tunnel(f, 0, 336, .42)
        with f.world() as p:
            if fall > 0:
                p.poly([(297.4, -28.0), (298.4, -26.4), (300.2, -25.6), (302, -26.5), (303, -28.0)], '#1c1008', edge='#5f3d16', ew=.1)
                E.heap(p, 300.2, -30, 7.4 * (.4 + .6 * fall), 2.3 * fall * (1 - .72 * clear), tone='#d9a53a', seed=6)
                for n in range(4):
                    a, b, e, h = R[n]
                    E.board(p, 298.6 + n * 1.1, -28.3 - 1.0 * fall + .3 * e, 1.6, .22, 70 * (a - .5), E.WOOD[n])
            for a, b, e, h in R[:90]:
                v = (t - d) * 1.6 - .9 * a
                if 0 < v < 1:
                    p.disc(298 + 4.4 * b, -26.8 - 3.0 * v * v, .05 + .13 * h, '#f0c450')
            s = math.sin(t * 8) * (clear > 0)
            E.prone(p, 289.6, -29.25, 5.7, 'suit', arm=(164 + 12 * s, 8), arm2=(172 - 10 * s, 6), hat=None, hair=2)
            E.fatlamp(p, 294.0, -30, .5, 1., t)
            E.fatlamp(p, 306.0, -30, .5, 1. - .7 * cl(fall * 2 - clear * 2), t + 2)
        f.bloom(.6, 160)
        f.hud('MARCH 25', '1:00 AM', colour=RED)
        big(f, 'night16', 'CAVE-IN', RED, 180, delay=d - f.q[i][0], y=230)
        return
    if i == c('night17'):
        f.view(0, 0, 1)
        f.sky([(-600, '#070c18'), (600, '#16243f')], .5)
        u = f.since(i, .1)
        with f.world() as p:
            for n in range(200):
                r, q = divmod(n, 40)
                on = n < 38 * eo(u / 1.2)
                stick(p, -860 + q * 44, 130 - r * 122, 104, GOLD if on else '#3f4a60', w=.115)
        f.hud('MARCH 25', '2:00 AM')
        big(f, 'night17', '38 OF 200', GOLD, 170, delay=.3, y=230)
        return
    if i == c('night18'):
        u = f.since(i)
        f.view(mix(346, 342, f.k(i, 0, 4)), 6.4, 27, 640)
        edge_of_woods(f, 'dawn', .5)
        with f.world() as p:
            x = 366 - 3.6 * u
            E.man(p, x, .8, 6.3, 'guard', rifle=1, face=-1, **E.walk(t, .85, 4.8))
            for n in range(4):
                v = (t * .5 + n / 4) % 1
                p.disc(x - 1.0 - 1.6 * v, 6.5 + .8 * v, .15 + .5 * v, '#e8eef8', .25 * (1 - v))
            E.man(p, 336, -4.6, 5.9, 'suit', arm=(120, 40), arm2=(120, 36), hair=1)
        f.puffs(336, 1.2, 12, 7, 1.6, 1.2, '#e8eef8', .30, .25, seed=3)
        f.bloom(.4, 190)
        snowing(f, 70, .6)
        f.hud('MARCH 25', '4:55 AM', colour=RED)
        f.arrow((336, 10.5), (336, 4.2), RED, 13, part(f, i, .60))
        f.label('HOLE', 336, 11.2, 86, RED, part(f, i, .60))
        return
    if i == c('night19'):
        f.view(mix(337.4, 336.8, f.k(i, 0, 2)), -.6, mix(100, 112, f.k(i, 0, 2.4)), 520)
        edge_of_woods(f, 'dawn', .55)
        step = ss(f.since(i, .35) / .7)
        with f.world() as p:
            E.man(p, 335.75, -6.75, 5.9, 'suit', arm=(24, 60), arm2=(-10, 40), hair=1, nod=-30)
            for x, lift in ((mix(341.4, 337.9, step), .7 * math.sin(math.pi * step)), (341.8, 0)):      # boots, coat and nothing else
                y = .78 + lift
                p.poly([(x - .62, y), (x + .45, y), (x + .45, y + .30), (x + .32, y + .52), (x + .36, y + 2.4), (x - .22, y + 2.4), (x - .24, y + .55), (x - .60, y + .36)], '#17140f', edge=E.INK, ew=.05)
                p.line([(x - .60, y + .07), (x + .44, y + .07)], '#3a2f24', .09)
                p.poly([(x - .30, y + 2.2), (x + .42, y + 2.2), (x + .60, y + 6), (x - .40, y + 6)], '#5c6758', edge=E.INK, ew=.05)
            q = mix(341.6, 340.4, step)
            p.poly([(q - 1.5, 3.7), (q + 1.6, 3.7), (q + 1.3, 9), (q - 1.1, 9)], '#73806c', edge=E.INK, ew=.06)
        f.bloom(.35, 195)
        snowing(f, 70, .7)
        title(f, i, 'ONE', '', 150, 640, 170, RED, .7)
        title(f, i, 'STEP', '', 150, 810, 170, RED, .7)
        return
    if i == c('night20'):
        d = when(f, i, .22)
        v = t - d
        f.view(343, 7.4, mix(23, 21, f.k(i, 0, 2)), 640)
        f.shake(8 * max(0, 1 - v / .4) if v > 0 else 0)
        edge_of_woods(f, 'dawn', .5)
        with f.world() as p:
            up = ss((v + .25) / .2)
            E.man(p, 343.6, .8, 6.3, 'guard', face=-1, arm=(20 + 130 * up, 0), arm2=(10 + 130 * up, 10), lean=-6 * up)
            with p.at(342.1, 5.6 + 1.6 * up, 40 + 28 * up):
                p.line([(-1.6, 0), (2.2, 0)], '#1a1512', .20)
                p.line([(-1.8, 0), (.2, 0)], '#5a3a22', .30)
            E.man(p, 336, -3.4, 5.9, 'suit', arm=(168, 6), arm2=(-168, -6), hair=1)
            if 0 < v < .35:
                p.lamp(341.4, 10.8, 13, (1, .92, .6), 1 - v / .35)
            for n in range(16):                                 # crows leave the trees
                a, b, e, h = R[n]
                if v > 0:
                    x, y = 360 - 34 * v * (.5 + a) + 14 * b, 27 + 12 * e + 9 * v * (.4 + h)
                    w = .9 * math.sin(t * 16 + n)
                    p.line([(x - 1.3, y + w), (x, y), (x + 1.3, y + w)], '#0c0e14', .26)
        f.bloom(.5, 175)
        snowing(f, 60, .6)
        f.veil('#fff4d8', .85 * max(0, 1 - v * 6) if v > 0 else 0)
        big(f, 'night20', "IT'S OVER", RED, 190, delay=when(f, i, .60) - f.q[i][0], y=230)
        return
    f.view(0, 0, 1)                                             # from above: tracks in the snow
    f.sky([(-600, '#8fa2c4'), (600, '#b9c7de')])
    f.img = cv2.multiply(f.img, cv2.resize(E._soil('fine'), (W, H)), scale=1 / 128)
    g = eo(f.since(i, .1) / 1.8)
    with f.world() as p:
        for n in range(19):
            a, b, e, h = R[n]
            an = math.radians(-46 + 92 * n / 18)
            for m in range(int(46 * g)):
                d = 60 + m * 30
                x, y = -640 + d * math.cos(an + .10 * math.sin(m * .25 + n)), -20 + d * math.sin(an + .10 * math.sin(m * .25 + n)) * .9
                p.disc(x, y + (7 if m % 2 else -7), 6.5, '#5d7196', .85, squash=.62)
        p.disc(-640, -20, 74, '#cdb27a')
        p.disc(-640, -20, 56, '#1c130c', edge='#6d5a34', ew=8)
        p.lamp(-640, -20, 120, (1, .8, .46), .35)
        for n in range(44):                                     # tree tops
            a, b, e, h = R[100 + n]
            x, y = 330 + 660 * a, -520 + 1080 * (n + b) / 44
            s = 62 + 46 * e
            p.disc(x + 16, y - 18, s, '#3c4d6d', .45)
            for q, tone, z in ((1., '#1f3a29', .80), (.80, '#2f573a', .82), (.58, '#477a4e', .84), (.40, '#dfe8f4', .80)):
                p.poly([(x + s * q * (1 if m % 2 else z) * math.cos(m * .2244 + n + q), y + s * q * (1 if m % 2 else z) * math.sin(m * .2244 + n + q)) for m in range(28)], tone)
    f.hud('GONE', '76 MEN', colour=GREEN)



def atlas(f, x, y, z):
    """The map of the escape."""
    f.view(x, y, z)
    f.sky([(-900, '#26405c'), (900, '#26405c')])
    f.art(E.europe())


CAMP = E.spot(15.32, 51.62)


def pin(p, x, y, s=1., tone=RED):
    p.poly([(x, y), (x - 13 * s, y + 26 * s), (x + 13 * s, y + 26 * s)], tone, edge=E.INK, ew=3 * s)
    p.disc(x, y + 34 * s, 17 * s, tone, edge=E.INK, ew=3 * s)
    p.disc(x, y + 34 * s, 7 * s, '#ffffff')


def route(p, places, k, colour=GOLD, w=9):
    """A dashed way through places on the map; returns where its head is."""
    pts = [E.spot(*q) for q in places]
    d = np.concatenate([[0], np.cumsum([math.dist(a, b) for a, b in zip(pts, pts[1:])])])
    now = d[-1] * cl(k)
    line = [q for q, v in zip(pts, d) if v <= now]
    at = (float(np.interp(now, d, [q[0] for q in pts])), float(np.interp(now, d, [q[1] for q in pts])))
    line.append(at)
    p.line(line, E.INK, w + 7, .8)
    p.line(line, colour, w, 1, dash=[24, 17])
    return at


def lantern(p, x, y, s, k):
    """A small light standing in the snow. k is how much of it still burns."""
    p.box(x - .42 * s, y, x + .42 * s, y + 1.25 * s, '#20222a', edge=E.INK, ew=.06 * s)
    p.box(x - .30 * s, y + .14 * s, x + .30 * s, y + 1.08 * s, tuple(mix(a, b, k) for a, b in zip((.12, .13, .17), (1, .82, .42))))
    p.poly([(x - .50 * s, y + 1.25 * s), (x + .50 * s, y + 1.25 * s), (x, y + 1.72 * s)], '#20222a', edge=E.INK, ew=.05 * s)
    if k > .02:
        p.lamp(x, y + .6 * s, 3.4 * s, (1, .72, .34), .62 * k)


@functools.lru_cache(None)
def _searched(n):
    """Searchers stand on land, and not in England."""
    a, b, e, h = R[n]
    d = 30 + 470 * b ** .6
    x, y = CAMP[0] + d * math.cos(a * 6.283) * 1.1 - 60, CAMP[1] + d * math.sin(a * 6.283) * .62 - 20
    return E.dry(x, y) and E.dry(x, y + 18) and not (x < E.spot(2.2, 0)[0] and y > E.spot(0, 49.9)[1])


def s_run(f, i0):
    c, i, t = N, f.i, f.t
    u = f.since(i)
    if i == c('run1'):
        atlas(f, mix(120, 60, f.k(i, 0, 4)), mix(140, 110, f.k(i, 0, 4)), mix(1.9, 1.5, f.k(i, 0, 4)))
        with f.world() as p:
            for n in range(4):
                v = (u * .34 + n / 4) % 1
                p.disc(*CAMP, 560 * v, None, .9 * (1 - v), edge=RED, ew=7)
            for n in range(330):                                # searchers everywhere
                a, b, e, h = R[n]
                d = 30 + 470 * b ** .6
                x, y = CAMP[0] + d * math.cos(a * 6.283) * 1.1 - 60, CAMP[1] + d * math.sin(a * 6.283) * .62 - 20
                k = ss((u - .15 - d / 420) / .25)
                if k > 0 and _searched(n):
                    q = 3 * math.sin(t * 3 + n)
                    stick(p, x + q, y, 21, '#2f3a2c', .8 * math.sin(t * 7 + n), .16)
            pin(p, *CAMP, 1.1)
        f.label('CAMP', CAMP[0], CAMP[1] + 74, 58, WHITE)
        big(f, 'run1', 'TENS OF THOUSANDS', RED, 130, delay=when(f, i, .42) - f.q[i][0], y=170, back=True)
        return
    if i == c('run2'):                                          # the pedestrian tunnel under the station
        f.view(mix(-3, 2, f.k(i, 0, 5)), 3.6, 39, 600)
        f.sky([(8, '#0c1220'), (20, '#1c2a4a')], .6)
        with f.world() as p:
            p.box(-30, -14, 30, 11.6, '#1d1a1b')
            p.box(-30, 0, 30, 9.4, '#3c3a42')
            for a in range(17):
                for b in range(10):
                    p.box(-29 + a * 3.5 + (1.75 if b % 2 else 0) + .05, .1 + b * .94, -29 + a * 3.5 + (1.75 if b % 2 else 0) + 3.42, .1 + b * .94 + .84, tint('#4b4852', .8 + .3 * R[(a * 10 + b) % 400][0]))
            p.box(-30, -.9, 30, 0, '#55525c', edge=E.INK, ew=.08)
            p.box(-30, 9.4, 30, 10.4, '#2a282d', edge=E.INK, ew=.08)
            p.box(12.0, 0, 17.4, 8.6, '#0d0c10', edge=E.INK, ew=.10)       # a dark recess with the door
            p.box(13.0, 0, 16.4, 7.6, '#4a3a2c', part(f, i, .62, .6) * .9 + .1, edge=E.INK, ew=.08)
            p.disc(15.8, 3.6, .22, '#d9b45a', part(f, i, .62, .6))
            p.line([(-30, 11.9), (30, 11.9)], '#7d8590', .24)
            x = -46 + 26 * max(0, u - .2)                       # their train leaves above them
            for n in range(4):
                p.box(x + n * 15.4, 12.7, x + n * 15.4 + 14.6, 19.0, '#3f2a26', edge=E.INK, ew=.14)
                for m in range(5):
                    p.box(x + n * 15.4 + 1.0 + m * 2.7, 15.0, x + n * 15.4 + 3.0 + m * 2.7, 17.4, '#ffd98a')
                for m in (2.2, 12.2):
                    p.disc(x + n * 15.4 + m, 12.6, .8, '#17181c', edge=E.INK, ew=.1)
            for n, q in enumerate((-9.5, -4.4, 1.2, 6.0)):
                s = math.sin(t * 2.6 + n * 2)
                E.man(p, q + .7 * s, 0, 5.9, ('civil', 'suit', 'greatcoat', 'civil')[n], face=1 if n % 2 else -1, arm=(92 + 16 * s, 6), arm2=(104 - 14 * s, 4), leg=(10, -4), leg2=(-12, -4), hair=n, skin=n, lean=5)
        f.veil('#05070f', .22)
        f.bloom(.6, 160)
        k = part(f, i, .64, .3)
        f.arrow((21.0, 9.0), (17.0, 6.0), GOLD, 13, k)
        f.label('THE DOOR', 20.6, 9.5, 84, GOLD, k)
        big(f, 'run2', 'TOO DARK', WHITE, 130, delay=.6, y=150) if k <= 0 else None
        return
    if i == c('run3'):
        f.view(0, 0, 1)
        f.sky([(-600, '#160a0a'), (600, '#2c1414')])
        m = int(73 * cl((t - when(f, i, .30)) / 1.1))
        with f.world() as p:
            for n in range(76):
                r, q = divmod(n, 19)
                x, y = -828 + q * 92, 140 - r * 160
                got = (n * 31) % 76 < m
                stick(p, x, y, 140, '#ff5c47' if got else GOLD, w=.115)
        f.hud('CAUGHT', f'{m}', 'OF 76', RED)
        big(f, 'run3', 'TWO WEEKS', WHITE, 150, y=190)
        return
    if i == c('run4'):
        f.view(mix(12, 19, f.k(i, 0, 4)), 11, 14.6, 560)
        f.sky([(-60, '#10273c'), (0, '#1c4562'), (.01, '#8a93a8'), (40, '#5d6d90'), (110, '#2f3c60')])
        with f.world() as p:
            p.poly([(-120, 0), (-60, 9), (-10, 3), (40, 11), (90, 4), (130, 8), (130, 0)], '#4a5a78')
            xs = np.linspace(-120, 140, 90)
            sea = lambda lo, k: [(x, lo + 1.2 * math.sin(x * .16 + t * 1.6 + lo) + .7 * math.sin(x * .33 - t * 2 * k)) for x in xs]
            p.poly(sea(1, 1) + [(140, -60), (-120, -60)], '#215573')
            E.freighter(p, 6, 2, 1., t)
            p.lamp(28.5, 5, 15, (1, .78, .42), .62)
            for n, x in enumerate((26.0, 31.0)):
                E.man(p, x, -3.4, 10.5, ('civil', 'suit')[n], leg=(84, -84), leg2=(76, -80), arm=(40, 60), arm2=(30, 60), hair=n + 1, face=1 if n else -1, nod=10)
            for lo, tone, a in ((-7.5, '#1c4a66', .85), (-13, '#143a52', .9)):
                p.poly(sea(lo, -1) + [(140, -60), (-120, -60)], tone, a)
                p.line(sea(lo, -1), '#8fc0d8', .5, .7)
        f.puffs(-55, 66, 14, 34, 7, 8, '#3a3a44', .4, .2, drift=-60, seed=4)
        f.bloom(.4, 185)
        k = part(f, i, .20, .3)
        f.arrow((22, 32), (29, 9.5), GOLD, 13, k)
        f.label('2 NORWEGIANS', 18, 33.6, 100, GOLD, k)
        f.hud('1 AND 2', 'SWEDEN', 'FREE', GREEN, a=part(f, i, .62))
        return
    if i == c('run5'):
        atlas(f, *f.track([(i, (150, 150, 1.45)), ((i, 1.0), (-60, 0, 1.12))], 2.6))
        way = [(15.32, 51.62), (17.03, 51.1), (13.74, 51.05), (7.16, 52.3), (5.12, 52.09), (4.35, 50.85), (2.35, 48.86), (1.44, 43.6), (.63, 41.62)]
        k = cl((u - .3) / (.80 * (f.q[i][1] - f.q[i][0])))
        with f.world() as p:
            x, y = route(p, way, k)
            pin(p, *CAMP, 1.)
            a, b = E.spot(-1.6, 43.1), E.spot(3.0, 42.4)         # the mountains
            for n in range(7):
                q = mix(a[0], b[0], n / 6), mix(a[1], b[1], n / 6)
                p.poly([(q[0] - 26, q[1] - 12), (q[0], q[1] + 32 + 8 * (n % 2)), (q[0] + 26, q[1] - 12)], '#6d6a72', edge=E.INK, ew=3)
                p.poly([(q[0] - 9, q[1] + 16 + 8 * (n % 2)), (q[0], q[1] + 32 + 8 * (n % 2)), (q[0] + 9, q[1] + 16 + 8 * (n % 2))], '#f4f8fc')
            p.disc(x, y, 21, GOLD, edge=E.INK, ew=5)
            p.lamp(x, y, 80, (1, .8, .4), .5)
        for (lon, lat, word, al), q in zip(((11.0, 53.6, 'TRAINS', 'c'), (1.9, 50.55, 'BICYCLE', 'r'), (-3.4, 43.6, 'MOUNTAINS', 'r')), (.18, .60, .86)):
            f.tag(word, *E.spot(lon, lat), WHITE, ss((k - q) / .06), 60, al)
        f.label('SPAIN', *E.spot(-3.6, 39.6), 110, WHITE, ss((k - .92) / .08))
        f.hud('NUMBER 3', '3 1/2', 'MONTHS TO FREEDOM', GREEN, a=part(f, i, .30))
        return
    if i == c('run6'):
        f.view(0, 4.4, mix(64, 70, f.k(i, 0, 3)), 600)
        f.sky([(0, '#f0b070'), (4, '#d98a62'), (9, '#8a6a8a'), (16, '#3f4a78')])
        with f.world() as p:
            p.lamp(0, 1.4, 12, (1, .86, .5), .8)
            p.disc(0, .9, 1.7, '#ffe9b0')
            p.poly([(-16, .7), (-9, 1.5), (-3, .8), (4, 1.4), (10, .7), (16, 1.2), (16, -8), (-16, -8)], '#2c2a40')
            p.poly([(-16, 0), (16, 0), (16, -8), (-16, -8)], '#1c1a28')
            for n, (x, wear) in enumerate(((-4.6, 'civil'), (0, 'suit'), (4.6, 'greatcoat'))):
                q = ss((u - .15 - .22 * n) / .3)
                E.man(p, x, -5.4 * (1 - q), 6, wear, hair=n + 1, skin=n, arm=(150, 10) if n == 1 else (24, 20), arm2=(-20, 14)) if q > 0 else None
        f.bloom(.4, 195)
        big(f, 'run6', '3 OF 76', GREEN, 200, delay=when(f, i, .30) - f.q[i][0], y=230)
        return
    if i in (c('run7'), c('run7b')):                            # an order comes out of a typewriter
        f.view(0, 0, mix(1.0, 1.10, f.k(c('run7'), 0, 6)))
        f.sky([(-600, '#070506'), (600, '#191113')])
        with f.world() as p:
            p.lamp(-60, 210, 900, (1, .74, .42), .42)
            p.box(-960, -600, 960, -330, '#2a1a10', edge='#120a06', ew=6)
            up = 60 * f.k(c('run7b'), 0, .5)
            p.box(-330, -40, 330, 330 + up, '#ece2c8', edge='#6d6048', ew=4)
            k = cl(u / 1.7) if i == c('run7') else 1.
            for n in range(3 if i == c('run7') else 2):
                q = cl(k * 3 - n)
                p.line([(-270, 262 + up - 56 * n), (-270 + 530 * q * (1 if n < 2 else .6), 262 + up - 56 * n)], '#2a2622', 15, 1, False, dash=[30, 9, 52, 12, 18, 9]) if q > 0 else None
            for s in (-1, 1):
                p.disc(s * 420, -30, 44, '#17181c', edge='#5a5f6a', ew=5)
            p.box(-420, -62, 420, 6, '#22242a', edge='#5a5f6a', ew=5, r=20)
            p.poly([(-440, -60), (440, -60), (500, -340), (-500, -340)], '#2a2d34', edge=E.INK, ew=7)
            for r in range(3):
                for q in range(10):
                    x, y = -330 + q * 73 + 14 * r, -150 - r * 62
                    d = 9 * max(0, math.sin(t * 31 + q * 7 + r * 3)) ** 8 * (k < 1)
                    p.disc(x, y - 6, 25, '#0e0f12')
                    p.disc(x, y - d, 24, '#e9e2d2', edge='#0e0f12', ew=5)
        f.bloom(.3, 200)
        if i == c('run7'):
            big(f, 'run7', 'AN ORDER', RED, 170, delay=when(f, i, .35) - f.q[i][0], y=170)
        else:
            d, d2 = when(f, i, .06), when(f, i, .62)
            x = f.s
            a, b = ss((t - d) / .15), ss((t - d2) / .15)
            x.text('73', 830, 478, 170, (.16, .14, .12), a, outline=0, shadow=False)
            if b > 0:
                x.c.set_source_rgba(.78, .10, .08, 1)
                x.c.set_line_width(18)
                x.c.move_to(730, 453)
                x.c.line_to(730 + 205 * b, 388)
                x.c.stroke()
                x.text('50', 1090, 478, 170, (.78, .10, .08), b, outline=0, shadow=False)
        return
    if i == c('run8'):
        f.view(0, 4.2, 34 + .5 * u, 560)
        f.sky(NIGHT, 1.)
        f.art(E.fronttrees(True), -31, 1.4, tone=(.30, .36, .56), scale=.6)
        f.art(E.fronttrees(True), 4, 1.4, tone=(.30, .36, .56), scale=.6)
        with f.world() as p:
            p.poly([(-40, 1.8), (-10, 2.4), (15, 1.7), (40, 2.2), (40, -14), (-40, -14)], p.shade(0, 2, 0, -8, [(0, '#3f5078'), (1, '#1c2744')]))
            left = 0
            for n in range(50):
                r, q = divmod(n, 10)
                g = (n * 17) % 50 // 4                          # small groups go dark together
                k = 1 - ss((t - when(f, i, .24) - g * .20) / .35)
                left += k > .5
                x = -21.5 + q * 4.7 + (1.6 if r % 2 else 0)
                lantern(p, x, 1.0 - r * 2.05, .74 + .13 * r, k)
        f.bloom(.6, 150)
        snowing(f, 70, .5, 2, H)
        big(f, 'run8', '50 MEN', WHITE, 170, y=200)
        return
    if i == c('run9'):
        f.view(0, 6.4, mix(76, 82, f.k(i, 0, 3)), 590)
        room(f, 'plain', 'night')
        k = ss((u - .35) / 1.0)
        with f.world() as p:
            p.box(-14, 2.3, 14, 10.4, '#05040a', .40)
            p.lamp(0, 8.4, 8.5, (1, .82, .46), .62 * (1 - .55 * k))
            for x, wear, face, sk in ((-4.3, 'knit', 1, 1), (4.4, 'gray', -1, 0)):
                E.man(p, x, 2.3, 5.9, wear, face=face, arm=(14, 20), arm2=(-6, 20), nod=26 * k, skin=sk, hair=sk + 1)
            if k < 1:
                E.man(p, -.6, 2.3, 6.3, 'blue', arm=(52, 34), arm2=(-44, -20), hair=0, nod=8)
        if k > 0:                                               # he fades: the empty room comes over him
            ghost = type(f)(f.scene, f.t, 30)
            ghost.clean = f.clean
            ghost.view(f.cx, f.cy, f.z, f.mid)
            room(ghost, 'plain', 'night')
            with ghost.world() as p:
                p.box(-14, 2.3, 14, 10.4, '#05040a', .40)
                p.lamp(0, 8.4, 8.5, (1, .82, .46), .62 * (1 - .55 * k))
                for x, wear, face, sk in ((-4.3, 'knit', 1, 1), (4.4, 'gray', -1, 0)):
                    E.man(p, x, 2.3, 5.9, wear, face=face, arm=(14, 20), arm2=(-6, 20), nod=26 * k, skin=sk, hair=sk + 1)
            ghost._bake()
            f._bake()
            f.img = cv2.addWeighted(f.img, 1 - k, ghost.img, k, 0)
        with f.world() as p:
            table(p, 0, 2.3)
            p.line([(0, 10.4), (0, 9.3)], '#17130f', .05)
            p.poly([(-.7, 9.0), (.7, 9.0), (.25, 9.4), (-.25, 9.4)], '#3b4a3f', edge=E.INK, ew=.05)
            p.disc(0, 8.95, .2, '#fff4cf')
            p.lamp(0, 8.8, 2.4, (1, .82, .46), .7 * (1 - .5 * k))
        f.bloom(.5, 175)
        big(f, 'run9', 'ROGER BUSHELL', WHITE, 130, delay=.2, y=165)
        return
    desk(f, 2)                                                  # the reports
    with f.world() as p:
        for n in range(6):
            k = eo((u - .10 * n) / .35)
            paper(p, -30 + 26 * n, mix(900, 10 - 8 * n, k), 1060, 610, -7 + 2.6 * n)
        with p.at(100, mix(900, -30, eo((u - .50) / .35)), 6):  # the lines lie on the last sheet
            for m in range(4):
                p.line([(-450, 210 - 54 * m), (420 - 110 * (m % 3), 210 - 54 * m)], '#8d836c', 9)
            for m in range(2):
                p.line([(-450, -190 - 54 * m), (260 - 110 * m, -190 - 54 * m)], '#8d836c', 9)
    x = f.s
    x.c.save()
    x.c.translate(W / 2 + 100, 610)
    x.c.rotate(-.105)
    x.text('SHOT WHILE ESCAPING', 0, 20, 92, (.18, .15, .13), part(f, i, .24), outline=0, shadow=False)
    x.c.restore()
    k = part(f, i, .76, .14)
    if k > 0:
        q = 1 + .6 * (1 - k)
        x.c.save()
        x.c.translate(W / 2, 560)
        x.c.rotate(-.20)
        x.c.scale(q, q)
        w = x.width('MURDER', 330) + 90
        x.c.set_source_rgba(.80, .08, .06, .95 * k)
        x.c.set_line_width(20)
        x.c.rectangle(-w / 2, -210, w, 380)
        x.c.stroke()
        x.text('MURDER', 0, 118, 330, (.86, .10, .08), k, outline=.04)
        x.c.restore()


def monument(p, k=1.):
    """Three upright stones on a stepped base, simplified. k builds it up."""
    for n, (w, h) in enumerate(((9.5, 1.1), (8.0, 1.0), (6.6, .9))):
        q = ss(k * 3 - n * .5)
        y = (0, 1.1, 2.1)[n]
        if q > 0:
            p.box(-w, y, w, y + h * q, p.shade(-w, 0, w, 0, [(0, '#b9b3a4'), (1, '#8d887b')]), edge=E.INK, ew=.08)
            for m in range(int(w * 2 / 2.2)):
                x = -w + (m + .5) * 2.2 + (.9 if n % 2 else 0)
                p.line([(x, y), (x, y + h * q)], '#6d685c', .05)
    for x, w, h, lag in ((0, 1.9, 7.6, 1.6), (-4.0, 1.5, 5.6, 1.9), (4.0, 1.5, 5.6, 2.1)):
        q = ss((k * 3 - lag) / .9)
        if q > 0:
            p.poly([(x - w, 3.0), (x + w, 3.0), (x + w * .92, 3.0 + h * q), (x - w * .92, 3.0 + h * q)], p.shade(x - w, 0, x + w, 0, [(0, '#cfc9ba'), (1, '#9a9486')]), edge=E.INK, ew=.09)
            for m in range(int(h * q / .62) - 1):               # rows of names, too small to read
                p.line([(x - w * .66, 3.0 + h * q - .75 - m * .62), (x + w * .66 - .3 * (m % 3), 3.0 + h * q - .75 - m * .62)], '#5a564c', .14, .7)


def rust(p, x, y, s=1.):
    """A milk can after sixty years in the sand, lying on its side."""
    with p.at(x, y, -90, s):
        p.box(-.34, 0, .34, 1, p.shade(-.34, 0, .34, 0, [(0, '#4a2c1c'), (.35, '#b0683a'), (1, '#3a2216')]), edge=E.INK, ew=.03)
        for q in (.08, .14, .86, .92):
            p.line([(-.34, q), (.34, q)], '#3a2216', .022)
        for a, b, e, h in R[20:44]:
            p.disc(-.30 + .6 * a, .06 + .88 * b, .02 + .05 * e, ('#d98f55', '#5a321e')[int(h * 2)], .8)


def digger(p, x, y, n=0, **k):
    E.man(p, x, y, 5.9, ('dig', 'dig2')[n % 2], hair=n % 4, skin=n % 4, **k)


def s_after(f, i0):
    c, i, t = N, f.i, f.t
    u = f.since(i)
    if i in (c('after1'), c('after2')):
        new = ss((t - f.q[c('after2')][0] + .1) / .9)
        f.view(0, 6.0, mix(46, 50, f.k(i0, 0, 6)), 640)
        f.sky([(0, tuple(mix(a, b, new) for a, b in zip((.62, .62, .66), (.80, .90, .92)))), (20, tuple(mix(a, b, new) for a, b in zip((.36, .40, .50), (.40, .66, .82))))])
        f.art(E.camp('summer', 'wild'), -180, 0, tone=tuple(mix(a, b, new) for a, b in zip((.55, .58, .66), (1., 1.04, .96))))
        E.ground(f, dark=mix(.66, 1, new))
        with f.world() as p:
            if new > 0:
                p.poly([(-24, .9), (24, .9), (24, -.5), (-24, -.5)], '#6d8f4a', new)
                for n in range(120):
                    a, b, e, h = R[n]
                    q = -23 + 46 * a
                    p.line([(q, .5), (q + .3 * math.sin(t + n), 1.1 + .6 * b)], ('#7fa35a', '#5d7f3e')[n % 2], .08, new)
            k = cl((t - f.q[c('after1')][0] - .1) / (f.q[c('after1')][1] - f.q[c('after1')][0]))
            monument(p, k)
            if new < .5:
                for n, x in enumerate((-15.5, -12.0, 12.4, 16.0)):
                    s = math.sin(t * 4 + n)
                    face = 1 if x < 0 else -1
                    E.man(p, x + face * 1.2 * abs(math.sin(t * .8 + n)), 0, 6, ('blue', 'knit', 'gray', 'greatcoat')[n], face=face, arm=(70 + 8 * s, 10), arm2=(60, 20), lean=6, hair=n, skin=n)
                    if n % 2 == 0:
                        q = x + face * (1.2 * abs(math.sin(t * .8 + n)) + 2.4)
                        p.box(q - .9, 3.2, q + .9, 4.4, '#b9b3a4', edge=E.INK, ew=.07)
            else:
                for n in range(9):                              # flowers
                    a, b, e, h = R[60 + n]
                    q = -6.2 + n * 1.5
                    p.line([(q, .9), (q, 1.9)], '#4d7a3a', .10)
                    p.disc(q, 2.0, .34, ('#d9414a', '#f4f1e8', '#e9b93a')[n % 3], edge=E.INK, ew=.04)
                for n, (x, wear) in enumerate(((-13.6, 'civil'), (-11.0, 'knit'), (13.4, 'gray'))):
                    E.man(p, x, .5, (5.9, 5.4, 6)[n], wear, hat=None, face=1 if x < 0 else -1, arm=(24, 30), arm2=(10, 30), nod=16, hair=n + 1, skin=n)
        f.bloom(.25, 215)
        big(f, 'after1', 'FOR THE FIFTY', WHITE, 140, delay=when(f, i, .55) - f.q[i][0] if i == c('after1') else 0, y=165)
        big(f, 'after2', 'STILL THERE', GOLD, 150, delay=.35, y=165)
        return
    if i == c('after3'):
        x0, y0 = E.SEATS[0]
        f.view(x0 + 3.4, 8.2, mix(62, 70, f.k(i, 0, 3)), 560)
        theater(f, .0, full=False, play=False)
        f.veil('#04050c', .55)
        k = ss((t - when(f, i, .45)) / .5)
        with f.world() as p:
            p.box(x0 - 1.1, y0 - .5, x0 + 1.0, y0 + .1, '#120c08')
            with p.at(x0 + .9, y0 - .02, -62 * k):
                p.box(-2.0, -.12, 0, .12, '#c79a62', edge=E.INK, ew=.05)
                with p.at(-.9, .1):
                    E.chair(p, 0, 0, tone='#e0a92c')
            q = ss((t - when(f, i, .70)) / .8)
            with p.clip([(x0 - 6, y0 + .1), (x0 + 6, y0 - .3), (x0 + 6, 30), (x0 - 6, 30)]):
                E.man(p, x0 - 2.4 + 2.3 * q, y0 + .3 - 2.6 * q, 5.9, 'knit', arm=(50, 30), arm2=(30, 40), lean=12, nod=14, hair=1)
            E.fatlamp(p, x0 - 4.2, y0 + .6, .8, 1., t)
            p.lamp(x0 - 1.5, y0 + 2.6, 6, (1, .74, .36), .5)
        f.bloom(.5, 165)
        big(f, 'after3', 'SEAT 13', GOLD, 160, delay=.4, y=190)
        return
    if i == c('after4'):
        f.view(mix(-6, 8, f.k(i, 0, 5)), -1.6, 16.4, 560)
        theater(f, .55, full=False, play=False)
        f.veil('#04050c', .42)
        g = ss((t - when(f, i, .20)) / 2.4)
        with f.world() as p:
            p.box(-37.4, -20, -35.0, 5, '#24160c')
            for n in range(48):
                p.box(-37.2, -20 + n * .5, -35.2, -19.55 + n * .5, tint(E.WOOD[n % 4], .8))
        E.tunnel(f, -35.0, mix(-34, 44, g), .85, y=10)
        with f.world() as p:
            E.prone(p, mix(-34, 44, g) - 6.9, -19.25, 5.7, 'johns', arm=(166 + 10 * math.sin(t * 7), 6), arm2=(172, 6))
            for q in np.arange(-32, mix(-34, 44, g), 9):
                p.lamp(q, -19, 6, (1, .8, .44), .5)
        f.bloom(.5, 165)
        f.label('GEORGE', 12, -13.4, 190, GOLD, part(f, i, .74))
        return
    if i == c('after5'):
        f.view(mix(-2, 2, f.k(i, 0, 5)), 4.2, 40, 640)
        f.sky(DAY)
        f.art(E.camp('summer', 'wild'), -60, 0)
        E.ground(f)
        with f.world() as p:
            for n in range(5):                                  # what is left of the hut: its piers
                p.box(-19 + n * 8.4, -.6, -17.4 + n * 8.4, .9 + .5 * (n % 2), '#a8a49a', edge=E.INK, ew=.08)
            for n in range(140):
                a, b, e, h = R[n]
                q = -25 + 50 * a
                p.line([(q, 0), (q + .3 * math.sin(t + n), .5 + .7 * b)], ('#7fa35a', '#5d7f3e', '#a3a05a')[n % 3], .08)
            x = -9 + 2.3 * u                                    # the radar cart looks into the ground
            for s in (-.7, .7):
                p.disc(x + s, .55, .5, '#1c1e24', edge=E.INK, ew=.07)
            p.box(x - 1.2, .8, x + 1.2, 1.7, '#e0a92c', edge=E.INK, ew=.07, r=.2)
            p.line([(x - 1.1, 1.6), (x - 2.6, 3.8)], '#3b3f48', .16)
            p.box(x - 2.5, 3.6, x - 1.5, 4.5, '#22242c', edge=E.INK, ew=.06)
            p.box(x - 2.4, 3.7, x - 1.6, 4.4, '#7fe0a0')
            digger(p, x - 4.2, 0, 0, **{**E.walk(t, .7, 4.6), 'arm': (62, 10), 'arm2': (56, 14)})
            digger(p, 13.6, 0, 1, face=-1, arm=(30, 60), arm2=(50, 40), nod=12)
            digger(p, 17.4, 0, 2, face=-1, arm=(16, 20))
            for n in range(5):
                v = (t * .7 + n / 5) % 1
                p.line([(x + 5.5 * v * math.sin(q), .4 - 6.5 * v * math.cos(q)) for q in np.linspace(-.7, .7, 12)], SKY, .10, .8 * (1 - v))
        f.bloom(.25, 215)
        f.hud('ARCHAEOLOGISTS', '2003', 'LOOKING FOR DICK')
        return
    if i == c('after6'):
        f.view(0, mix(-4.6, -5.6, f.k(i, 0, 3)), mix(30, 26.5, f.k(i, 0, 3)), 520)
        room(f, 'drain')
        E.ground(f, dark=.7)
        f.art(E.door('drain'))
        E.shaft(f, 2.2, -30, -1.2, .55 + .15 * math.sin(t * 3))
        with f.world() as p:
            sump(p, 1., 0., t)
            for n, x in enumerate((-4.6, 1.2, 6.2)):
                E.man(p, x, 2.4, 6.1, ('guard', 'officer', 'guard')[n], face=(1, -1, -1)[n], rifle=1 if n != 1 else None, arm=(30 + 10 * math.sin(t * 2 + n), 40), arm2=(-10, 20), skin=n)
            for n in range(4):
                p.lamp(2.2, -5 - 7 * n, 4.6, (1, .8, .44), .4)
            p.box(1.0, -2.7, 3.4, -1.0, '#77746c')
        f.bloom(.4, 185)
        k = part(f, i, .30, .3)
        f.arrow((9.5, -10.5), (3.6, -7.6), GOLD, 14, k)
        f.label('DICK', 11.8, -12.2, 150, GOLD, k)
        title(f, i, 'NEVER', '', 150, 670, 190, GREEN, when(f, i, .60) - f.q[i][0])
        title(f, i, 'FOUND', '', 150, 860, 190, GREEN, when(f, i, .66) - f.q[i][0])
        return
    if i == c('after7'):
        f.view(mix(-.5, .5, f.k(i, 0, 3)), .1, 140, 560)
        f.sky([(-5, '#a8761f'), (5, '#d9a53a')])
        f.img = cv2.multiply(f.img, cv2.resize(E._soil('fine'), (W, H)), scale=1 / 128)
        with f.world() as p:
            p.poly([(-8, 1.05), (-4, 1.25), (0, 1.0), (4, 1.3), (8, 1.05), (8, -1.1), (4, -1.3), (0, -1.05), (-4, -1.25), (-8, -1.1)], '#8a5a1c')
            clean = -6 + 12.5 * cl((u - .2) / 2.4)
            for n in range(8):
                x = -7.2 + n * 1.86
                rust(p, x, .05 * math.sin(n * 3), 1.84)
                q = cl((x + 1.6 - clean) / 1.2)
                if q > 0:                                       # sand that has not been brushed away yet
                    p.poly([(x - .1, -.72), (x + .3, .42), (x + 1.0, .66), (x + 1.7, .40), (x + 1.95, -.72)], '#d9a53a', q)
            for a, b, e, h in R[:50]:
                v = (a + t * 1.1) % 1
                p.disc(clean + 1.0 * v + .4 * b, .3 + .9 * (e - .4) - .5 * v * v, .02 + .05 * h, '#f7d263', 1 - v)
            with p.at(clean + .1, .9 + .16 * math.sin(t * 13), 24 + 9 * math.sin(t * 13)):              # a brush
                p.poly([(-.42, -.75), (.42, -.75), (.30, 0), (-.30, 0)], '#e9dcb8', edge=E.INK, ew=.04)
                for n in range(6):
                    p.line([(-.34 + n * .136, -.72), (-.24 + n * .1, -.05)], '#b9a878', .02)
                p.box(-.32, 0, .32, .28, '#8d97a3', edge=E.INK, ew=.04)
                p.poly([(-.2, .28), (.2, .28), (.13, 2.6), (-.13, 2.6)], '#c0392b', edge=E.INK, ew=.04)
        big(f, 'after7', 'STILL IN LINE', GOLD, 140, delay=when(f, i, .50) - f.q[i][0], y=190)
        return
    desk(f, 4)                                                  # the heel of a boot becomes a stamp
    d = when(f, i, .58)
    k = ss((t - when(f, i, .22)) / .7)
    with f.world() as p:
        paper(p, 420, -30, 780, 640, 3)

        def eagle(x, y, s, tone, a=1.):
            """A plain bird, wings open."""
            p.poly([(x - .16 * s, y - .30 * s), (x + .16 * s, y - .30 * s), (x + .20 * s, y + .22 * s), (x, y + .36 * s), (x - .20 * s, y + .22 * s)], tone, a)
            p.disc(x, y + .42 * s, .12 * s, tone, a)
            p.poly([(x + .06 * s, y + .48 * s), (x + .26 * s, y + .42 * s), (x + .06 * s, y + .38 * s)], tone, a)
            for q in (-1, 1):
                for m in range(4):
                    p.poly([(x + q * .14 * s, y + (.26 - .11 * m) * s), (x + q * (1.0 - .13 * m) * s, y + (.40 - .20 * m) * s), (x + q * (.92 - .13 * m) * s, y + (.26 - .20 * m) * s), (x + q * .14 * s, y + (.16 - .11 * m) * s)], tone, a)
        with p.at(420, -30, 3):
            for m in range(3):
                p.line([(-320, 240 - 60 * m), (300 - 80 * m, 240 - 60 * m)], '#8d836c', 9)
            q = ss((t - d) / .08)
            if q > 0:
                p.disc(0, -90, 170, None, q, edge='#7a2f86', ew=11)
                p.disc(0, -90, 146, None, q, edge='#7a2f86', ew=4)
                eagle(0, -100, 118, '#7a2f86', q)
        v = t - d
        lift = 0 if v < 0 else ss((v - .12) / .5)
        near = ss((v + .45) / .4)
        x, y = mix(mix(-470, 420, near), -470, lift), mix(mix(10, -110, near), 10, lift)
        flip = 1 - 2 * k if v < 0 else -1
        s = 210
        heel = [(-.78, .62), (.78, .62), (.80, -.10), (.62, -.62), (.0, -.86), (-.62, -.62), (-.80, -.10)]
        p.poly([(x + a * s + 14, y + b * s - 22) for a, b in heel], '#000000', .35)
        p.poly([(x + a * s, y + b * s - 16) for a, b in heel], '#17140f')
        p.poly([(x + a * s, y + b * s) for a, b in heel], '#4a423a', edge=E.INK, ew=7)
        if k < .5:
            for a in range(5):                                  # the outside: treads and nails
                p.line([(x - .6 * s, y + (.42 - .24 * a) * s), (x + .6 * s, y + (.42 - .24 * a) * s)], '#2a241e', 13)
            for a in range(8):
                p.disc(x + .62 * s * math.cos(a * .785), y - .04 * s + .56 * s * math.sin(a * .785), 9, '#aab4c0', edge=E.INK, ew=3)
        else:
            p.disc(x, y - .06 * s, .60 * s, '#332c25', edge='#6d6256', ew=6)
            eagle(x, y - .10 * s, .50 * s, '#a89a86')
    big(f, 'after8', 'A BOOT HEEL', GOLD, 140, y=160)


def s_end(f, i0):
    c, i, t = N, f.i, f.t
    u = f.since(i)
    if i == c('end1'):
        f.view(mix(172, 160, f.k(i, 0, 3)), 2, mix(4.75, 5.0, f.k(i, 0, 3)), 520)
        outside(f, 'winter', 'dusk', hut='cut')
        E.shaft(f)
        E.tunnel(f, 1, 336)
        E.shaft(f, 336, E.FLOOR, .8)
        with f.world() as p:
            v = 336 * cl((u - .3) / 1.7)
            p.lamp(v, -29, 13, (1, .95, .7), .95)
        f.bloom(.5, 175)
        f.s.text('TUNNEL-PROOF', W / 2, 215, 170, WHITE, f.k(i, .02, .15), outline=.08)
        k = eo((t - when(f, i, .45)) / .35)
        if k > 0:
            x = f.s.c
            for w, tone in ((30, (0, 0, 0)), (20, RED)):
                x.set_source_rgb(*tone)
                x.set_line_width(w)
                x.set_line_cap(1)
                x.move_to(520, 190)
                x.line_to(520 + 880 * k, 190 - 60 * k)
                x.stroke()
        return
    if i == c('end2'):
        ks = part(f, i, -.02, .25), part(f, i, .24, .25), part(f, i, .52, .25)

        def one(g):
            g.view(0, 0, 210, 560)
            g.sky([(-3, '#5d4522'), (3, '#8a6a34')])
            with g.world() as p:
                for n in range(3):
                    E.board(p, .08 * math.sin(t + n), 1.0 - 1.0 * n, 2.3, .62, 9 * math.sin(n * 2 + .6 * math.sin(t)), E.WOOD[n])

        def two(g):
            g.view(0, .42, 205, 560)
            g.sky([(-3, '#22344a'), (3, '#3f5a78')])
            with g.world() as p:
                for n in range(3):
                    E.can(p, -.95 + .95 * n, -1.4, 1.25)
                for n in range(2):
                    E.can(p, -.48 + .95 * n, -.12, 1.25)
                E.can(p, 0, 1.16, 1.25)

        def three(g):
            g.view(0, 3.0, 78, 600)
            g.sky(DAY)
            g.art(E.camp('summer'), -30, 0)
            E.ground(g)
            with g.world() as p:
                for n in range(6):
                    E.man(p, -8 + (n * 3.1 + 1.9 * t) % 17, 0, 6, ('blue', 'knit', 'gray')[n % 3], hair=n % 4, skin=n % 4, **E.walk(t, .8, 5.2, n))
        panels(f, (one, two, three), ks)
        for n, (word, k) in enumerate(zip(('BOARDS', 'CANS', 'A WALK'), ks)):
            f.s.text(word, 315 + 645 * n, 180, 130, (WHITE, WHITE, GOLD)[n], k, fit=560)
        return
    if i == c('end3'):
        f.view(mix(346, 350, f.k(i, 0, 3)), 6.4, mix(27, 29, f.k(i, 0, 4)), 640)
        edge_of_woods(f, 'dawn', .6)
        k = part(f, i, .50, .3)
        with f.world() as p:
            p.lamp(336, .8, 6, (1, .8, .46), .4)
            for n in range(16):
                p.disc(339 + n * 1.7, .84, .28, '#5d7196', .9, squash=.4)
        f.bloom(.4, 190)
        snowing(f, 120)
        span(f, (337.4, 4.6), (365.4, 4.6), '', RED, k, w=14)
        f.label('30 FEET', 351.4, 6.6, 190, RED, k)
        return
    if i == c('end4'):
        f.view(mix(6, 2, f.k(i, 0, 3)), -13.2, mix(18.6, 19.4, f.k(i, 0, 4)), 540)
        f.sky(DAY)
        f.art(E.camp('summer', 'wild'), -120, 0)
        E.ground(f, dark=.86)
        with f.world() as p:
            pit = [(-26, .1), (-21, -7), (-17.5, -7), (-14.5, -15), (-11, -15), (-8.6, -23), (-6, -23), (-5, -31), (7, -31), (8, -23), (10.6, -23), (13, -15), (16.5, -15), (19.5, -7), (23, -7), (28, .1)]
            p.poly(pit, p.shade(0, 0, 0, -31, [(0, '#9dc2cf'), (.12, '#e2bb62'), (.5, '#c08f3c'), (1, '#6d4a1c')]), edge='#5a3c18', ew=.22)
            for a, b, e, h in R[:70]:
                x, y = -22 + 46 * a, -30 * b
                w = 23 - .62 * abs(y)
                if abs(x - 1) < w:
                    p.disc(x, y, .10 + .22 * h, '#7a5220', .5, squash=.6)
            for x0, y0, y1 in ((-19.6, -7, .6), (15.0, -15, -6), (-7.6, -31, -22)):                     # ladders
                for s in (0, 1.3):
                    p.line([(x0 + s, y0), (x0 + s + .8, y1)], '#c9d0da', .22)
                for q in np.arange(y0 + .8, y1, 1.1):
                    p.line([(x0 + .8 * (q - y0) / (y1 - y0), q), (x0 + 1.3 + .8 * (q - y0) / (y1 - y0), q)], '#c9d0da', .18)
            digger(p, -20.4, -7, 0, arm=(40, 30))
            digger(p, 14.6, -15, 1, face=-1, arm=(56 + 14 * math.sin(t * 5), 10), lean=14)
            digger(p, -3.0, -31, 2, arm=(60 + 14 * math.sin(t * 6), 10), lean=22, nod=12)
            digger(p, 5.2, -31, 3, face=-1, arm=(50, 30), lean=16, nod=12)
            for x in (-30, 32, 35.4):
                digger(p, x, 0, int(x), face=1 if x < 0 else -1, arm=(30, 40), nod=14)
            p.box(-1.0, -31, 3.2, -28.8, '#6d4a24', edge=E.INK, ew=.12)
            for n in range(8):
                p.box(-1.0 + n * .52, -30.9, -.55 + n * .52, -28.9, tint(E.WOOD[n % 4], .72))
            p.lamp(1, -29.6, 5, (1, .86, .5), .6)
        f.bloom(.25, 215)
        f.hud('THE DIG', '2011')
        k = part(f, i, .60, .3)
        f.arrow((15, -26.5), (4.2, -29.4), GOLD, 14, k)
        f.label('HARRY', 18.4, -26.6, 110, GOLD, k, 'c')
        return
    k = ss(u / (f.scene.total - f.q[i][0]))                     # the last look
    f.view(mix(50, 52.6, k), -29.0, mix(82, 128, k), 520)
    deep(f, .62)
    E.tunnel(f, 0, 120, lambda x: .34 + .62 * math.exp(-((x - 51.5) / 4.6) ** 2), wire=False, rope=False, rails=False, lamp='none', pipe=True)
    with f.world() as p:
        for n in range(10):                                     # sixty-seven years of sand
            a, b, e, h = R[n]
            x = 38 + 26 * (n + a) / 10
            E.heap(p, x, -30, 1.6 + 1.6 * b, .12 + .22 * e, tone='#c9983a', seed=n)
        for a, b, e, h in R[:40]:
            v = (a + t * .22) % 1
            p.disc(42 + 19 * b, -28.05 - 1.85 * v, .012 + .02 * h, '#ffe9b0', .7 * (1 - v))
        p.box(55.1, -30, 55.7, -29.55, '#e0a92c', edge=E.INK, ew=.04)       # a small work lamp
        p.disc(55.4, -29.42, .16, '#ffffff', edge=E.INK, ew=.03)
        p.lamp(55.4, -29.4, 6.5, (1, .88, .58), .5)
        p.lamp(55.4, -29.4, 1.0, (1, 1, .9), .8)
    f.bloom(.5, 165)


SHOTS = [('open1', s_open), ('camp1', s_camp), ('door1', s_door), ('down1', s_down), ('sand1', s_sand), ('tom1', s_tom), ('win1', s_win), ('night1', s_night), ('run1', s_run), ('after1', s_after), ('end1', s_end)]


def draw(f):
    shot, first = shot_of(N, SHOTS, f.i)
    shot(f, first)
    u = f.since(first, -.04)
    if first and u < .3:                                        # a short breath between shots
        f.veil('#0b0703', 1 - u / .3)


def cover(f):
    f.view(0, 0, 58, 428)                                       # the guard and the night above
    f.sky([(0, '#2f4a7c'), (4, '#1b2f5a'), (9, '#0c1734')], 1)
    f.art(E.camp('winter', 'wild'), -60, 0, tone=(.42, .50, .78))
    E.ground(f, .5, dark=.50, warm=(1.0, .92, .92), gray=.9)
    with f.world() as p:
        E.tower(p, -9.5, .3, .92, 1)
        E.fence(p, 7.6, 1, 3)
    E.light(f, -4.5, 8.2, 3.4, .5, half=.16, a=.50)
    with f.world() as p:
        E.man(p, 3.4, .45, 6.4, 'guard', rifle=1, face=-1, leg=(26, -6), leg2=(-24, -22), arm=(-16, 20), arm2=(18, 20), line=.034)
    f.view(2.0, -29.0, 96, 868)                                 # the tunnel below, larger
    E.tunnel(f, -30, 60, .92, rope=True)
    with f.world() as p:
        E.rider(p, 1.0, t=.4, wear='blue', line=.036, face=1)
    f.bloom(.45, 200)
    f.s.text('TUNNEL-PROOF?', W / 2, 704, 262, GOLD, outline=.08, fit=1800)


def sound(m):
    at = lambda key, d=0.: m.at(N(key), d)
    share = lambda key, u: m.q[N(key)][0] + u * (m.q[N(key)][1] - m.q[N(key)][0])
    parts = [('open1', 'machine', 1.), ('camp1', 'time', .6), ('camp9', 'machine', .5), ('door4', 'machine', .8), ('down1', 'night', .5), ('down5', 'earth', .6), ('down12', 'machine', .8), ('sand1', 'earth', .75), ('tom1', 'time', .7), ('tom2', 'fire', .8),
             ('tom5', 'night', .4), ('tom8', 'desert', .5), ('win1', 'time', .5), ('win3', 'earth', .7), ('win9', 'machine', .8), ('win13', 'night', 0.), ('night1', 'night', .5), ('night5', 'fire', .6), ('night8', 'machine', .7), ('night12', 'night', 0.),
             ('night15', 'fire', .5), ('night18', 'night', .25), ('run1', 'machine', .9), ('run4', 'earth', .5), ('run7', 'night', 0.), ('after1', 'space', 0.), ('after3', 'time', .5), ('after5', 'earth', .5), ('end1', 'machine', .7), ('end4', 'space', .2)]
    for (key, mood, energy), nxt in zip(parts, parts[1:] + [None]):
        a, b = max(0, at(key) - .2), at(nxt[0]) - .2 if nxt else m.seconds
        hush = [(at('night19') - .2, at('night21'))] if key == 'night18' else []
        m.score(mood, a, b, energy, hush)
    for key, _ in SHOTS[1:]:
        m.fx(m.whoosh(.9, 250, 4200), max(0, at(key) - .45), .30)

    def steps(a, b, gap=.52, gain=.22, f=150):
        for n in range(max(0, int((b - a) / gap))):
            m.fx(m.knock(f + 14 * (n % 2)), a + n * gap, gain, .25 * (-1) ** n)

    def rails(a, b, gain=.30):
        """Little wooden wheels on wooden rails."""
        m.fx(m.rumble(b - a, 160), a, gain)
        for n in range(max(0, int((b - a) / .23))):
            m.fx(m.tick(620 + 90 * (n % 3)), a + n * .23, gain * .5, .3 * (-1) ** n)

    def digs(a, b, gap=.46, gain=.30):
        for n in range(max(0, int((b - a) / gap))):
            m.fx(m.whoosh(.24, 700, 3600, n % 2 == 0), a + n * gap, gain, .2 * (-1) ** n)

    wind = lambda a, b, gain=.10: m.fx(m.rush(b - a, 180, 900), a, gain)
    hit = lambda t, gain=.9, f=40: m.fx(m.boom(2., f), t, gain)
    ping = lambda t, note=76, gain=.28: m.fx(m.ping(note, 1.1), t, gain)
    # the opening
    hit(0, .9, 46)
    rails(0, at('open3'), .42)
    steps(.1, at('open2') - .2, .74, .34, 120)
    for n, u in enumerate((.05, .35, .72)):
        ping(share('open2', u), 72 + 4 * n)
    m.fx(m.whoosh(1.4, 220, 5200), at('open3') - .3, .5)
    hit(at('open3', 1.0), .8)
    for n, u in enumerate((-.02, .36, .74)):
        m.fx(m.whoosh(.5, 400, 5200), max(0, share('open4', u) - .12), .42)
        hit(share('open4', u) + .2, .55, 52)
    steps(at('open5'), at('camp1') - .5, .19, .30, 170)
    for n in range(18):
        m.fx(m.tick(1200 + 40 * n), at('open5') + .1 + n * .08, .24)
    hit(at('open5', 1.4), .9)
    # four traps
    wind(at('camp1'), at('camp4'), .12)
    m.fx(m.bell(2.2, 523), at('camp1', .3), .4)
    for n in range(4):
        m.fx(m.knock(130), at('camp3', .35 + .32 * n), .75)
        ping(at('camp3', .37 + .32 * n), 67 + 2 * n, .22)
    for key in ('camp4', 'camp5', 'camp7', 'camp8'):
        hit(at(key), .55, 50)
    digs(at('camp5', .2), at('camp6') - .2, .9, .45)
    m.fx(m.rush(1.1, 1800, 7000), at('camp6', .2), .26)
    m.fx(m.alarm(.5, 392), at('camp6', 1.35), .8)
    for n in range(6):
        m.fx(m.ping(88, .8), at('camp7', .5 + .55 * n), .20)
    m.fx(m.whoosh(1.2, 250, 3200), share('camp8', .30), .4)
    m.fx(m.whoosh(1.5, 250, 5200), at('camp9'), .45)
    hit(share('camp9', .62), 1.0, 38)
    # the doors
    m.fx(m.flames(at('door2') - at('door1')), at('door1'), .30)
    m.fx(m.clank(150), share('door1', .55), .55)
    for u in (.10, .38, .72):
        m.fx(m.knock(90), share('door2', u), .8)
    m.fx(m.whoosh(.8, 500, 3200), at('door3', .2), .3)
    m.fx(m.knock(110), at('door3', .9), .7)
    for n in range(3):
        m.fx(m.whoosh(.5, 900, 4800), share('door5', .52 + .13 * n), .35)
        hit(share('door6', (-.02, .26, .58)[n]) + .05, .7, 50 - 4 * n)
    m.fx(m.groan(1.2, 90, 120), at('door7', 1.4), .7)
    m.fx(m.clank(210), at('door7', 2.1), .35)
    m.fx(m.rush(2.6, 500, 2600), at('door8', .3), .32)
    m.fx(m.groan(.9, 70, 95), share('door8', .62) + .7, .8)
    m.fx(m.flames(at('door10') - at('door9')), at('door9'), .50)
    m.fx(m.clank(150), share('door10', .06), .6)
    m.fx(m.knock(170), share('door10', .24), .7)
    steps(share('door10', .32), share('door10', .5), .16, .4, 190)
    m.fx(m.knock(120), share('door10', .64), .9)
    m.fx(m.clank(140), share('door10', .82), .8)
    for n in range(8):
        m.fx(m.tick(1500), share('door10', .5) + n * .22, .26)
    # down there
    steps(at('down1'), at('down2') + .5, .28, .36, 200)
    for n in range(4):
        m.fx(m.ping(88, .8), at('down1', 1.0 + .6 * n), .22)
    hit(at('down2', .3), .9, 34)
    for n, u in enumerate((.30, .48, .74)):
        m.fx(m.knock(150 + 30 * n), share('down3', u), .6)
    m.fx(m.rush(1.5, 300, 1500), share('down3', .74), .25)
    for n in range(5):
        m.fx(m.clank(520), at('down4', .35 + n * .75), .42, .3)
    ping(at('down5', .5), 72)
    ping(share('down5', .66), 79)
    digs(at('down5b'), at('down6') - .2)
    m.fx(m.whoosh(.9, 400, 4200), at('down6', .5), .45)
    m.fx(m.knock(210), at('down6', 1.35), .8)
    m.fx(m.rush(1.3, 160, 2200), share('down7', .22), .75)
    m.fx(m.rumble(1.4, 90), share('down7', .22), .9)
    for n in range(5):
        m.fx(m.knock(230 + 10 * n), share('down7', .62) + .22 * n, .55)
    for n in range(12):
        m.fx(m.knock(260 - 6 * n), share('down8', .55) + .1 * n, .34)
    m.fx(m.groan(1.2, 110, 80), share('down8', .75), .6)
    for n in range(7):
        m.fx(m.clank(620 + 20 * n), at('down9', .12 + .1 * n), .20)
    m.fx(m.rush(2.0, 500, 3000), share('down9', .46), .22)
    for n in range(4):
        m.fx(m.rush(.75, 260, 1400), at('down10', .1 + 1.1 * n), .42)
    m.fx(m.flames(at('down12') - at('down11')), at('down11'), .35)
    m.fx(m.knock(320), share('down12', .47), .6)
    for n in range(12):
        m.fx(m.tick(1300 + 60 * n), share('down12', .48) + n * .12, .34, n / 6 - 1)
    m.fx(m.rumble(1.8, 110), share('down12', .48), .5)
    rails(at('down13'), at('down13c') - .2, .46)
    m.fx(m.bell(1.2, 880), at('down13b', .1), .4)
    m.fx(m.bell(1.2, 988), share('down13b', .62), .4)
    digs(at('down13c'), at('down14') - .2, .34)
    m.fx(m.rush(2.4, 700, 4200), share('down14', .45), .35)
    hit(share('down14', .62), .9)
    # sand
    m.fx(m.rush(.9, 700, 4200), share('sand1', .5), .5)
    hit(share('sand1', .72), .7)
    m.fx(m.rush(1.9, 500, 4200), at('sand2', .1), .55)
    hit(at('sand2', 1.6), 1.0, 36)
    m.fx(m.whoosh(.6, 700, 4200), share('sand3', .45), .35)
    m.fx(m.rush(1.2, 1500, 7000), share('sand3', .55), .25)
    ping(share('sand3', .75), 79)
    m.fx(m.rush(1.6, 1800, 8000), share('sand4', .25), .30)
    for n in range(5):
        m.fx(m.whoosh(.22, 500, 2600, n % 2 == 0), share('sand4', .62) + n * .17, .5)
    steps(at('sand5'), at('sand6') - .3, .52, .42, 130)
    for n in range(4):
        m.fx(m.ping(64 + (n % 2) * 3, .3), share('sand5', .56) + n * .26, .32)
    for n in range(20):
        m.fx(m.tick(900 + 45 * n), share('sand6', .30) + n * .075, .26, n / 10 - 1)
    steps(at('sand7'), at('sand8') - .3, .30, .26, 140)
    for n in range(12):
        m.fx(m.whoosh(.12, 2500, 7000), share('sand8', .45) + n * .115, .30)
    # Tom
    digs(at('tom1'), at('tom1', 2.2), .4, .26)
    ping(share('tom1', .72), 81)
    m.fx(m.groan(.7, 90, 130), at('tom2', .4), .8)
    hit(at('tom2', .55), 1.3, 34)
    m.fx(m.alarm(.6), at('tom2', .7), .8)
    for n in range(22):
        m.fx(m.whoosh(.09, 2200, 7000), at('tom3', .05 + n * .06), .24)
    hit(at('tom3', 1.4), .9)
    for u in (.55, 1.35, 2.1):
        m.fx(m.crack(), at('tom4', u), .22)
        m.fx(m.ping(93, .6), at('tom4', u + .03), .3)
    m.fx(m.crowd(share('tom4', .74) - at('tom4') - .2), at('tom4', .2), .5)
    m.fx(m.explosion(3.6), share('tom4', .74), 1.15)
    m.fx(m.crack(), share('tom4', .74), 1.0)
    m.fx(m.crowd(at('tom6') - at('tom5')), at('tom5'), .55)
    m.fx(m.whoosh(.8, 200, 2600), share('tom5', .45), .5)
    for n in range(8):
        m.fx(m.knock(210 + 20 * (n % 3)), at('tom6', .2 + n * .42), .42, .4 * (-1) ** n)
    hit(share('tom6', .74), .8)
    for n in range(4):
        m.fx(m.knock(140 + 15 * n), at('tom7', .1 + n * .35), .4)
    hit(share('tom7', .52), .7)
    for n in range(26):
        m.fx(m.tick(2300), at('tom8') + n * .075, .16)
    steps(share('tom9', .42), at('tom10') - .3, .30, .34, 130)
    rails(at('tom10'), at('tom11') - .3, .40)
    m.fx(m.knock(260), at('tom11', .3), 1.0)
    for n in range(24):
        m.fx(m.tick(210), at('tom11', .5) + n * .062, .34)
    hit(share('tom11', .52), 1.3, 40)
    # winter
    wind(at('win1'), at('win3'), .20)
    digs(at('win1', .3), at('win2') - .3, .5, .26)
    steps(at('win2'), at('win3') - .3, .52, .3, 110)
    hit(share('win2', .5), .8)
    m.fx(m.crowd(at('win7') - at('win3')), at('win3'), .42)
    m.fx(m.crowd(1.8), at('win4', .1), .8)
    m.fx(m.groan(.6, 120, 160), share('win5', .56), .7)
    m.fx(m.rush(1.2, 1500, 7000), share('win5', .7), .4)
    m.fx(m.rush(2.0, 600, 4200), share('win6', .30), .55)
    hit(share('win6', .55), .9)
    ping(share('win7', .34), 76)
    m.fx(m.crack(), share('win7', .80), .25)
    m.fx(m.ping(93, .6), share('win7', .80), .3)
    for u in (.30, .50, .70):
        m.fx(m.knock(120), share('win8', u), 1.1)
    for n in range(14):
        m.fx(m.clank(900 + 30 * n), share('win8b', .42) + n * .07, .14, n / 7 - 1)
    digs(at('win9'), at('win11') - .3, .4, .34)
    for n in range(3):
        m.fx(m.ping(88, .8), at('win9', .3 + .7 * n), .20)
    m.fx(m.clank(170), at('win10', .2), .6)
    m.fx(m.whoosh(1.4, 200, 3200), share('win11', .36), .5)
    hit(share('win11', .60), .7)
    for n in range(4):
        ping(share('win12', .02 + .15 * n), 72 + (0, 4, 7, 12)[n], .4)
    m.fx(m.boom(3.2, 32), at('win13', .2), 1.1)
    # the night
    wind(at('night1'), at('night9'), .24)
    m.fx(m.bell(2.6, 392), at('night1', .2), .5)
    m.fx(m.crowd(at('night2b') - at('night2')), at('night2'), .35)
    for n in range(9):
        m.fx(m.whoosh(.16, 1800, 6000), at('night2b', .12 * n), .22)
    ping(share('night2b', .62), 81, .4)
    m.fx(m.knock(80), share('night3', .66), 1.6)
    hit(share('night3', .66), .9)
    for n in range(8):
        m.fx(m.tick(1700), at('night4', .1 + n * .26), .4)
    steps(at('night5'), at('night5', 1.4), .2, .4, 200)
    for n in range(5):
        m.fx(m.knock(85), share('night5', .60) + .12 + n * .55, 1.0)
        m.fx(m.groan(.4, 80, 70), share('night5', .60) + .1 + n * .55, .5)
    for n in range(7):
        m.fx(m.clank(1100), at('night6', .2 + n * .69), .34)
        m.fx(m.crack(), at('night6', .2 + n * .69), .10)
    m.fx(m.whoosh(1.2, 300, 2400), at('night7', .4), .4)
    hit(share('night7', .60), .9, 34)
    hit(at('night8', .45), 1.5, 30)
    m.fx(m.groan(2.6, 60, 44), at('night8', .45), .9)
    ping(share('night9', .05), 74)
    ping(share('night9', .52), 69)
    for d in (0, .38):
        m.fx(m.whoosh(.3, 500, 3600), share('night10', .60) + d, .7)
        m.fx(m.knock(240), share('night10', .60) + d + .08, .9)
    rails(at('night10b'), at('night11') - .3, .46)
    for n in range(10):
        m.fx(m.tick(1000), share('night11', .58) + .07 * n, .34)
    m.fx(m.boom(2.6, 30), share('night12', .74), 1.3)
    m.fx(m.clank(120), share('night12', .74), .8)
    m.fx(m.whoosh(1.4, 100, 1400, False), share('night12', .74), .6)
    m.fx(m.rumble(at('night14') - at('night13') + .4, 110), at('night13'), .55)
    m.fx(m.horn(2.6, 330), at('night13', .2), .22)
    for n in range(4):
        m.fx(m.boom(1.6, 32), at('night13', .8 + .7 * n), .45)
    hit(share('night14', .45), .9)
    m.fx(m.flames(at('night17') - at('night15')), at('night15'), .30)
    m.fx(m.heart(), at('night15', .6), .6)
    m.fx(m.heart(), at('night15', 2.2), .6)
    m.fx(m.rush(1.6, 260, 2400), share('night16', .44), .55)
    m.fx(m.rumble(1.8, 80), share('night16', .44), .5)
    m.fx(m.crack(), share('night16', .44), .5)
    digs(share('night16', .74), at('night17') - .2, .3, .4)
    for n in range(12):
        m.fx(m.tick(900 + 40 * n), at('night17', .15 + n * .09), .30)
    wind(at('night18'), at('run1'), .26)
    steps(at('night18', .1), at('night19', .3), .66, .75, 90)
    m.fx(m.heart(), at('night18', 2.0), .7)
    m.fx(m.knock(70), at('night19', 1.05), 1.5)
    m.fx(m.heart(), at('night19', 1.2), .8)
    m.fx(m.crack(), share('night20', .22), 1.5)
    m.fx(m.boom(3., 36), share('night20', .22), 1.4)
    for n in range(10):
        m.fx(m.whoosh(.16, 900, 3200), share('night20', .22) + .3 + n * .13, .26, n / 5 - 1)
    steps(at('night21'), at('run1') - .5, .17, .24, 120)
    # the hunt
    m.fx(m.horn(2.4, 220), at('run1', .2), .4)
    steps(at('run1', .2), at('run2') - .2, .25, .34, 100)
    hit(share('run1', .42), .9)
    m.fx(m.rumble(2.6, 120), at('run2'), .5)
    for n in range(8):
        m.fx(m.knock(100), at('run2', .1 + n * .31), .4)
    ping(share('run2', .64), 81)
    for n in range(14):
        m.fx(m.clank(260), share('run3', .30) + n * .08, .22, n / 7 - 1)
    m.fx(m.horn(2.6, 92), at('run4', .1), .6)
    m.fx(m.rush(at('run5') - at('run4'), 160, 1100), at('run4'), .26)
    ping(share('run4', .62), 79, .4)
    for n, u in enumerate((.18, .55, .78)):
        ping(share('run5', u), 72 + 3 * n, .3)
    rails(at('run5'), share('run5', .45), .3)
    ping(share('run6', .30), 84, .4)
    for n in range(26):
        m.fx(m.tick(1900 + 100 * (n % 3)), at('run7', .05 + n * .07), .34, .2 * (-1) ** n)
    hit(share('run7', .35), .9, 32)
    for d in (.06, .62):
        m.fx(m.knock(130), share('run7b', d), 1.0)
    for g in range(13):
        m.fx(m.ping(60 - g // 3, 1.2), share('run8', .24) + g * .20, .20, .5 * (-1) ** g)
    wind(at('run8'), at('run10'), .22)
    m.fx(m.boom(3., 30), at('run9', .5), .8)
    for n in range(5):
        m.fx(m.whoosh(.2, 1200, 5000), at('run10', .1 * n), .26)
    m.fx(m.boom(3.2, 32), share('run10', .76), 1.6)
    # what is left
    for n in range(5):
        m.fx(m.clank(300 + 30 * n), at('after1', .4 + n * .45), .22)
    m.fx(m.bell(3., 392), at('after2', .1), .55)
    m.fx(m.groan(.7, 110, 150), share('after3', .44), .7)
    digs(share('after4', .2), at('after5') - .3, .42, .32)
    hit(share('after4', .74), .8)
    for n in range(5):
        m.fx(m.ping(88, .9), at('after5', .4 + .8 * n), .24)
    steps(at('after6'), at('after7') - .3, .5, .3, 140)
    ping(share('after6', .60), 79, .4)
    for n in range(12):
        m.fx(m.whoosh(.16, 2200, 7500, n % 2 == 0), at('after7', .1 + n * .2), .26)
    m.fx(m.knock(100), share('after8', .58), 1.4)
    m.fx(m.whoosh(1.5, 300, 4200), at('end1', .2), .4)
    hit(share('end1', .45) + .2, 1.0)
    for u in (-.02, .24, .52):
        m.fx(m.whoosh(.5, 400, 5200), share('end2', u), .36)
    steps(share('end2', .55), at('end3') - .3, .28, .3, 130)
    hit(share('end3', .50), 1.3, 32)
    digs(at('end4', .2), at('end5') - .2, .55, .30)
    m.fx(m.boom(4., 30), at('end5', .2), .9)
    m.fx(m.groan(3.4, 62, 54), share('end5', .55), .5)
