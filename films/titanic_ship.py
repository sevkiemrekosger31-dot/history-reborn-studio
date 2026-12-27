"""The Titanic, drawn from the starboard side with the bow on the right. Units are feet above the keel, and from the stern.

Bulkhead positions and heights follow the US Senate report (number 1 reaches C deck, 2 and 10 to 15 reach D, 3 to 9 only E).
Room sizes are simplified.
"""
import functools
import math

import cairocffi as C
import cv2
import numpy as np

from studio.cut import Art, W as SW, H as SH, cl, mix, ss

P = 10
L, TOP, LOW, PAD = 882.75, 226, -14, 20
WATER = 34                                                     # draught: the sea reaches 34 feet above the keel
W,H=int((L+2*PAD)*P),int((TOP-LOW)*P)
X=lambda s:(s+PAD)*P
Y=lambda y:(TOP-y)*P
# distance of the 15 bulkheads from the bow, and the deck each one reaches (US Senate report: 1 to C, 2 and 10-15 to D, 3-9 to E)
BULK=[46,94,144,194,246,302,359,416,473,520,592,650,712,766,815]
REACH=[64]+[55]+[46]*7+[55]*6
FUN=[625,530,410,312]
BREAK=352
def new():
    a=np.zeros((H,W,4),np.uint8); s=C.ImageSurface.create_for_data(a,C.FORMAT_ARGB32,W,H,W*4); return a,s,C.Context(s)
def path(c,pts,close=True):
    c.new_path()
    for i,p in enumerate(pts): (c.line_to if i else c.move_to)(X(p[0]),Y(p[1]))
    if close: c.close_path()
def box(c,s0,y0,s1,y1,col,a=1):
    c.set_source_rgba(*col,a); c.rectangle(X(s0),Y(y1),(s1-s0)*P,(y1-y0)*P); c.fill()
def line(c,pts,w,col,a=1):
    path(c,pts,False); c.set_line_width(w*P); c.set_source_rgba(*col,a); c.stroke()
def curve(a,b,n,f): return [(a+(b-a)*i/n,f(i/n)) for i in range(n+1)]
sheer=lambda s: 6.5*max(0,(s-520)/362)**2+4.5*max(0,(300-s)/300)**2
def hull():
    """Outline of the black hull up to the weather deck."""
    pts=[(0,76+sheer(0)),(3,68),(12,56),(26,46),(44,39),(56,36),(58,4),(62,0)]
    pts+=[(820,0)]
    pts+=[(845,2),(862,8),(872,18),(876,30),(880,56),(L,79+sheer(L))]
    pts+=[(760,79+sheer(760)-1),(760,64+sheer(760)),(706,64+sheer(706)),(706,74),(150,74),(150,64+sheer(150)),(104,64+sheer(104)),(104,75+sheer(104))]
    return pts
def house():
    """White upper works."""
    return [(150,74),(706,74),(706,83),(700,83),(700,92),(692,92),(692,101),(560,101),(560,99),(180,99),(180,92),(162,92),(162,83),(150,83)]
def funnels(c,cut=False):
    for i,s in enumerate(FUN):
        rk=lambda y:(100-y)*.105
        q=[(s-12.3,96),(s+12.3,96),(s+12.3+rk(171),171),(s-12.3+rk(171),171)]
        path(c,q); g=C.LinearGradient(X(s-13),0,X(s+13),0)
        for t,v in ((0,.42),(.28,1.),(.6,.92),(1,.34)): g.add_color_stop_rgb(t,.60*v,.41*v,.20*v)
        c.set_source(g); c.fill()
        q=[(s-12.4+rk(155),155),(s+12.4+rk(155),155),(s+12.5+rk(172),172),(s-12.5+rk(172),172)]
        path(c,q); g=C.LinearGradient(X(s-13),0,X(s+13),0)
        for t,v in ((0,.05),(.3,.20),(.6,.14),(1,.03)): g.add_color_stop_rgb(t,v,v,v*1.1)
        c.set_source(g); c.fill()
        for y in (112,126,140): line(c,[(s-12.3+rk(y),y),(s+12.3+rk(y),y)],.25,(.35,.22,.10),.6)
        for d in (-34,34): line(c,[(s+rk(150),150),(s+d,99)],.18,(.75,.75,.8),.35)
def rigging(c):
    for s,b in ((745,62),(125,62)):
        line(c,[(s,b),(s-8,214)],1.6,(.62,.44,.24)); line(c,[(s-8,214),(s-9,222)],.7,(.62,.44,.24))
    line(c,[(737,214),(117,214)],.22,(.8,.8,.85),.55); line(c,[(737,212),(117,212)],.22,(.8,.8,.85),.4)
    for a,b in (((737,205),(878,86)),((737,205),(690,101)),((117,205),(4,82)),((117,205),(170,99))): line(c,[a,b],.2,(.7,.7,.75),.45)
    box(c,736.5,150,743.5,157,(.62,.62,.66))             # crow's nest
def boats(c):
    for s in [676,650,646-24+4,598]+[262,236,210,186]:
        path(c,[(s-14,104),(s+14,104),(s+11,99.6),(s-11,99.6)]); c.set_source_rgb(.58,.60,.64); c.fill()
        line(c,[(s-14,104),(s+14,104)],.6,(.45,.30,.16))
        for d in (-11,11): line(c,[(s+d,99),(s+d,107),(s+d*.8,108.5)],.5,(.85,.85,.85))
def screw(c):
    box(c,40,6,54,34,(.16,.13,.12)); 
    path(c,[(28,4),(44,4),(44,44),(33,50)]); c.set_source_rgb(.20,.10,.09); c.fill()
    for s,y in ((66,11),(52,12)):
        for k in range(3):
            c.save(); c.translate(X(s),Y(y)); c.scale(.42,1); c.rotate(k*2*math.pi/3+.4); c.set_source_rgb(.80,.56,.24)
            c.new_path(); c.arc(0,-5.6*P,3.6*P,0,7); c.fill(); c.restore()
        c.set_source_rgb(.62,.42,.18); c.new_path(); c.arc(X(s),Y(y),1.6*P,0,7); c.fill()
def skin(lights=True):
    a,s,c=new(); rng=np.random.default_rng(4)
    screw(c); rigging(c); funnels(c); boats(c)
    path(c,house()); g=C.LinearGradient(0,Y(101),0,Y(74)); g.add_color_stop_rgb(0,.42,.45,.54); g.add_color_stop_rgb(1,.30,.33,.42); c.set_source(g); c.fill()
    for y in (74,83,92): box(c,150,y-.5,706,y+.5,(.45,.46,.52))
    path(c,hull()); c.save(); c.clip()
    g=C.LinearGradient(0,Y(82),0,Y(0))
    for t,k in ((0,(.115,.12,.145)),(.52,(.055,.058,.075)),(.585,(.05,.05,.065)),(.59,(.36,.10,.07)),(1,(.19,.05,.04))): g.add_color_stop_rgb(t,*k)
    c.set_source(g); c.paint()
    for y in np.arange(4,80,6.):                         # plating
        line(c,[(s_,y+.35*sheer(s_)) for s_ in range(0,884,20)],.12,(1,1,1),.055)
    for y in np.arange(4,80,6.):
        for k in np.arange(rng.random()*28,L,28): line(c,[(k,y),(k,y+6)],.12,(1,1,1),.05)
    line(c,[(s_,70.5+sheer(s_)) for s_ in range(0,884,10)],.7,(.86,.66,.28))
    glow=(1,.80,.44)
    def port(s_,y,r=.62):
        on=rng.random()<.86
        c.set_source_rgb(*((glow) if on and lights else (.16,.16,.20))); c.new_path(); c.arc(X(s_),Y(y),r*P,0,7); c.fill()
    for y,a0,b0,step in ((67.5,24,862,6.6),(58.8,30,860,6.0),(50,40,858,7.2),(41.6,60,852,8.6)):
        for s_ in np.arange(a0,b0,step):
            if rng.random()<.93: port(s_+rng.random()*.6,y+sheer(s_))
    c.restore()
    for y,a0,b0,step in ((78.6,156,702,5.2),(87.4,168,696,6.2),(95.6,190,688,8.4)):
        for s_ in np.arange(a0,b0,step):
            if rng.random()<.93: box(c,s_,y-1.9,s_+2.5,y+1.9,glow if rng.random()<.88 and lights else (.22,.23,.28))
    box(c,690,93,694,101,(.80,.62,.36))
    s.flush(); return a
WALL=[(.80,.68,.48),(.60,.30,.22),(.36,.46,.40),(.74,.58,.36),(.52,.40,.30),(.42,.42,.55),(.70,.62,.52)]
def person(c,s_,y,h=5.6,col=(.12,.10,.12)):
    c.set_source_rgb(*col); c.new_path(); c.arc(X(s_),Y(y+h*.88),h*.10*P,0,7); c.fill()
    box(c,s_-h*.12,y+h*.36,s_+h*.12,y+h*.78,col); box(c,s_-h*.10,y,s_-h*.02,y+h*.4,col); box(c,s_+h*.02,y,s_+h*.10,y+h*.4,col)
def lamp(c,s_,y,r=7,k=.5):
    g=C.RadialGradient(X(s_),Y(y),0,X(s_),Y(y),r*P); g.add_color_stop_rgba(0,1,.86,.52,k); g.add_color_stop_rgba(1,1,.7,.3,0); c.set_source(g); c.new_path(); c.arc(X(s_),Y(y),r*P,0,7); c.fill()
def inside():
    a,s,c=new(); rng=np.random.default_rng(7)
    screw(c); rigging(c); funnels(c); boats(c)
    out=hull()
    path(c,house()); c.set_source_rgb(.16,.12,.10); c.fill()
    path(c,out); c.save(); c.clip(); c.set_source_rgb(.13,.10,.09); c.paint()
    c.restore()
    def clipall():
        c.new_path()
        for pts in (out,house()):
            for i,p in enumerate(pts): (c.line_to if i else c.move_to)(X(p[0]),Y(p[1]))
            c.close_path()
        c.clip()
    c.save(); clipall()
    # passenger decks: rows of lit cabins
    D=[('F',37.5,46),('E',46,55),('D',55,64),('C',64,73.5),('B',73.5,82.5),('A',82.5,92),('boat',92,101)]
    for name,y0,y1 in D:
        s_=0.
        while s_<L:
            w=rng.choice([10,12,14,18,24]) if name not in('A','B') else rng.choice([16,22,30])
            col=np.array(WALL[rng.integers(len(WALL))])*(.78+.25*rng.random()); dark=rng.random()<.12
            k=.32 if dark else 1.
            box(c,s_+.25,y0+.5,s_+w-.25,y1-.35,tuple(col*k*.80))
            box(c,s_+.25,y0+.5,s_+w-.25,y0+2.6,tuple(col*k*.52))
            if not dark: lamp(c,s_+w/2,y1-1.4,min(w*.62,9),.62); box(c,s_+w/2-.5,y1-1.8,s_+w/2+.5,y1-.9,(1,.93,.72))
            t=rng.random()
            if t<.42: box(c,s_+1,y0+.5,s_+7,y0+1.8,(.36,.22,.14)); box(c,s_+1,y0+1.8,s_+7,y0+2.8,(.86,.84,.78)); box(c,s_+1,y0+2.4,s_+2.4,y0+3.6,(.96,.94,.90))
            elif t<.7: box(c,s_+w*.35,y0+2.6,s_+w*.35+4.5,y0+3.1,(.42,.26,.15)); box(c,s_+w*.35+.4,y0+.5,s_+w*.35+.9,y0+2.8,(.42,.26,.15)); box(c,s_+w*.35+3.6,y0+.5,s_+w*.35+4.1,y0+2.8,(.42,.26,.15))
            if rng.random()<.34 and not dark: person(c,s_+w*.72,y0+.5)
            s_+=w
        box(c,0,y0-.35,L,y0+.45,(.50,.42,.36))
    # holds, boilers, engines
    from_bow=lambda f:L-f
    for f0,f1 in ((0,194),(712,882)):
        box(c,from_bow(f1),6,from_bow(f0),37.5,(.17,.13,.11))
        for y in (20,29): box(c,from_bow(f1),y-.3,from_bow(f0),y+.4,(.40,.33,.28))
        for y in (6,20.4,29.4):
            s_=from_bow(f1)+2
            while s_<from_bow(f0)-10:
                w,h=rng.uniform(4,9),rng.uniform(3,6.6)
                if rng.random()<.82:
                    col=np.array([(.55,.38,.20),(.44,.30,.17),(.62,.48,.30),(.34,.36,.40)][rng.integers(4)])
                    box(c,s_,y,s_+w,y+h,tuple(col)); line(c,[(s_,y),(s_+w,y+h)],.22,tuple(col*.6)); box(c,s_,y+h-.5,s_+w,y+h,tuple(col*.7))
                s_+=w+rng.uniform(.4,3)
    car=from_bow(120)                                    # the Renault listed in the cargo
    box(c,car,8,car+13,11.4,(.55,.08,.07)); box(c,car+1,11.4,car+7,14.6,(.42,.06,.06)); 
    for d in (2.6,10.6): c.set_source_rgb(.06,.06,.06); c.new_path(); c.arc(X(car+d),Y(7.8),1.7*P,0,7); c.fill()
    rooms=[(194,246),(246,302),(302,359),(359,416),(416,473),(473,520)]
    for f0,f1 in rooms:
        s0,s1=from_bow(f1),from_bow(f0); box(c,s0,6,s1,37.5,(.20,.10,.07))
        n=2; w=20.5; gap=(s1-s0-n*w)/(n+1)
        for i in range(n):
            b0=s0+gap*(i+1)+w*i; yb,h=9.5,16.2
            g=C.LinearGradient(0,Y(yb+h),0,Y(yb)); 
            for t,v in ((0,.30),(.25,.62),(.6,.36),(1,.14)): g.add_color_stop_rgb(t,v*.95,v*.86,v*.80)
            c.set_source(g); c.rectangle(X(b0),Y(yb+h),w*P,h*P); c.fill()
            for q in np.linspace(b0,b0+w,6): line(c,[(q,yb),(q,yb+h)],.35,(.10,.08,.08))
            for side in (b0-1.1,b0+w-1.4):
                for yy in (12,16): box(c,side,yy,side+2.5,yy+2.4,(1,.55,.12)); lamp(c,side+1.2,yy+1.2,9,.55)
            box(c,b0+w*.35,yb+h,b0+w*.65,37.5,(.30,.24,.22))
        person(c,s0+gap*1.55+w,6,5.6,(.05,.04,.04)); box(c,s0,6,s1,8,(.12,.09,.08))
    for k,(f,t) in enumerate(((258,4),(350,4),(472,4))):  # uptakes to the working funnels
        s_=FUN[k]; path(c,[(s_-26,37),(s_+26,37),(s_+11,64),(s_+10.5,101),(s_-10.5,101),(s_-11,64)]); c.set_source_rgb(.23,.17,.15); c.fill()
        path(c,[(s_-23,37),(s_+23,37),(s_+9,64),(s_+8.5,101),(s_-8.5,101),(s_-9,64)]); c.set_source_rgb(.10,.07,.07); c.fill(); lamp(c,s_,40,26,.30)
    s0,s1=from_bow(592),from_bow(520); box(c,s0,6,s1,55,(.21,.16,.13))   # reciprocating engines
    for i in range(4):
        b0=s0+5+i*16.4; w=[11,13,14.5,14.5][i]; path(c,[(b0,7),(b0+2,7),(b0+w*.42,30),(b0+w*.30,30)]); c.set_source_rgb(.48,.46,.45); c.fill(); path(c,[(b0+w,7),(b0+w-2,7),(b0+w*.58,30),(b0+w*.70,30)]); c.fill()
        g=C.LinearGradient(X(b0),0,X(b0+w),0)
        for t,v in ((0,.30),(.35,.80),(.7,.55),(1,.24)): g.add_color_stop_rgb(t,v,v*.90,v*.76)
        c.set_source(g); c.rectangle(X(b0),Y(46),w*P,16*P); c.fill(); box(c,b0-.6,45.6,b0+w+.6,47.4,(.72,.60,.36)); line(c,[(b0+w/2,30),(b0+w/2+(-1)**i*2.4,14)],1.2,(.82,.80,.78))
        c.set_source_rgb(.62,.60,.58); c.new_path(); c.arc(X(b0+w/2+(-1)**i*2.4),Y(12.5),2.4*P,0,7); c.fill()
    lamp(c,(s0+s1)/2,50,34,.42); person(c,s0+3,6.5)
    s0,s1=from_bow(650),from_bow(592); box(c,s0,6,s1,46,(.19,.15,.14)); g=C.LinearGradient(0,Y(34),0,Y(9))
    for t,v in ((0,.36),(.3,.74),(1,.24)): g.add_color_stop_rgb(t,v*.80,v*.86,v*.92)
    path(c,[(s0+8,14),(s0+16,10),(s1-14,10),(s1-6,16),(s1-6,28),(s1-14,34),(s0+16,34),(s0+8,29)]); c.set_source(g); c.fill(); lamp(c,(s0+s1)/2,40,26,.4)
    s0,s1=from_bow(712),from_bow(650); box(c,s0,6,s1,37.5,(.16,.15,.16))
    for i in range(3): box(c,s0+6+i*18,9,s0+18+i*18,20,(.40,.44,.50)); c.set_source_rgb(.75,.55,.25); c.new_path(); c.arc(X(s0+12+i*18),Y(14.5),3.4*P,0,7); c.fill()
    lamp(c,(s0+s1)/2,30,24,.35)
    box(c,66,10.4,from_bow(592),12,(.66,.62,.58))         # shaft
    # public rooms
    def hall(s0,s1,y0,y1,col): box(c,s0,y0+.45,s1,y1-.35,col)
    hall(560,596,55,101,(.46,.28,.15))                    # grand staircase
    for i,(y0,y1) in enumerate(((55,64),(64,73.5),(73.5,82.5),(82.5,92))):
        d=(-1)**i; q=[(578-d*14,y0+.4),(578+d*14,y1),(578+d*14,y1-1.6),(578-d*14+d*3,y0+.4)]; path(c,q); c.set_source_rgb(.80,.60,.34); c.fill()
        for k in range(9): u=k/8; line(c,[(578-d*14+d*28*u,y0+.4+(y1-y0)*u),(578-d*14+d*28*u,y0+3.2+(y1-y0)*u)],.28,(.92,.78,.50))
    lamp(c,578,88,26,.8); path(c,[(566,101),(590,101),(585,105.5),(571,105.5)]); c.set_source_rgb(1,.93,.74); c.fill()
    hall(436,520,55,64,(.78,.66,.46))                     # dining saloon
    for k in np.arange(440,518,9.4): box(c,k,55.4,k+.9,63.6,(.94,.88,.74)); box(c,k+2.6,57.6,k+7.4,58.1,(.96,.95,.92)); box(c,k+4.6,55.4,k+5.4,57.8,(.40,.25,.15)); lamp(c,k+5,62.4,6.5,.7); person(c,k+3.1,55.4,4.4)
    hall(440,500,82.5,92,(.30,.42,.34)); [lamp(c,k,90,9,.65) for k in (450,470,490)]
    hall(250,296,82.5,92,(.44,.16,.12)); [lamp(c,k,90,9,.65) for k in (262,284)]
    box(c,636,38,668,44.5,(.70,.80,.82)); box(c,638,38,666,42.6,(.16,.62,.72)); lamp(c,652,44,14,.5)   # swimming bath
    # hull bottom, bulkheads
    box(c,0,0,L,6,(.24,.10,.08)); 
    for k in np.arange(4,L,8): line(c,[(k,0),(k,6)],.3,(.42,.20,.15))
    for f,t in zip(BULK,REACH): box(c,from_bow(f)-.55,0,from_bow(f)+.55,t+.4,(.80,.80,.84))
    c.restore()
    path(c,out); c.set_line_width(1.5*P); c.set_source_rgb(.09,.09,.12); c.stroke_preserve(); c.set_line_width(.4*P); c.set_source_rgb(.62,.62,.68); c.stroke()
    path(c,house(),False); c.set_line_width(.8*P); c.set_source_rgb(.84,.85,.88); c.stroke()
    s.flush(); return a
def rooms_map():
    """Which of the 16 compartments does a point belong to? 0 = outside the ship."""
    a,s,c=new(); 
    for pts in (hull(),house()): path(c,pts); c.set_source_rgb(1,1,1); c.fill()
    s.flush(); m=np.zeros((H,W),np.uint8); edges=[0]+BULK+[L]
    for i in range(16):
        x0,x1=int(X(L-edges[i+1])),int(X(L-edges[i])); m[:,max(0,x0):x1+1]=i+1
    m[a[:,:,3]<128]=0; return m


def _art(a):
    """Wrap a prepared picture so that Frame.art can place it. Its own coordinates are feet from the stern and above the keel."""
    x = object.__new__(Art)
    x.box, x.ppf = (-PAD, LOW, L + PAD, TOP), P
    x.levels = Art._pyramid(np.ascontiguousarray(a))
    return x


def _bright(a, k):
    rgb = cv2.min(cv2.convertScaleAbs(a[:, :, :3], alpha=k), cv2.merge([a[:, :, 3]] * 3))
    return np.dstack([rgb, a[:, :, 3]])


@functools.lru_cache(None)
def ship(kind):
    """'skin' with lights, 'dark' without, 'inside' cut open."""
    return _art(_bright(skin(kind == 'skin'), 1.25) if kind != 'inside' else _bright(inside(), 1.18))


@functools.lru_cache(None)
def halves(kind='dark'):
    """(stern, bow), torn between the third and fourth funnels."""
    r = np.random.default_rng(12)
    return ship(kind).split([(BREAK + r.uniform(-7, 7), y) for y in np.linspace(LOW, TOP, 26)])


@functools.lru_cache(None)
def _rooms():
    return [rooms_map()[::2 ** k, ::2 ** k] for k in range(5)]


# --- the sinking, in minutes after 11:40 p.m. -------------------------------------
KEY = dict(m=[0, 8, 25, 45, 70, 100, 125, 140, 150, 157], pitch=[0, .7, 2.6, 4.2, 5.3, 7.0, 9.5, 13.5, 18.5, 25], sink=[0, .4, 1.4, 2.4, 4, 6.5, 9.5, 12.5, 15, 17])
FULL = [(0, 30), (1, 32), (1, 34), (2, 36), (2, 44), (58, 88), (74, 106), (92, 122), (108, 134), (120, 142), (130, 150), (138, 154), (144, 157), (150, 160), (155, 165), (158, 170)]


def pose(m):
    """(pitch in degrees, feet settled) at minute m."""
    return float(np.interp(m, KEY['m'], KEY['pitch'])), float(np.interp(m, KEY['m'], KEY['sink']))


def fill(i, m):
    """How full compartment i (0 is the bow) is at minute m."""
    a, b = FULL[i]
    return cl((m - a) / (b - a)) ** .62


def world(s, y, pitch=0., sink=0., dx=0., dy=0.):
    """A point of the ship in the scene: x = 0 amidships, y = 0 the surface of the sea."""
    r, d = math.radians(pitch), WATER + sink
    return (s - 441) * math.cos(r) + (y - d) * math.sin(r) + dx, -(s - 441) * math.sin(r) + (y - d) * math.cos(r) + dy


def bow_at(f, i):
    """Distance from the stern of the front and the back wall of compartment i."""
    edges = [0] + BULK + [L]
    return L - edges[i], L - edges[i + 1]


def place(f, art, pitch=0., sink=0., dx=0., dy=0., **k):
    f.art(art, dx, dy, -pitch, pivot=(441, WATER + sink), **k)


def flood(f, levels, pitch=0., sink=0., dx=0., dy=0., a=.66):
    """Pour water into the compartments of a ship already drawn with the same pose. levels[i] is 0 (dry) to 1 (up to the sea)."""
    if not any(v > 0 for v in levels):
        return
    f._bake()
    k = 0
    while k < 4 and f.z <= P / 2 ** (k + 1):
        k += 1
    rooms, q = _rooms()[k], P / 2 ** k
    go = lambda u, v: f.px(*world(u / q - PAD, TOP - v / q, pitch, sink, dx, dy))
    src = np.float32([[0, 0], [1000, 0], [0, 1000]])
    lab = cv2.warpAffine(rooms, cv2.getAffineTransform(src, np.float32([go(*p) for p in src])), (SW, SH), flags=cv2.INTER_NEAREST)
    rows = np.full(17, 1e6, np.float32)
    for i, v in enumerate(levels):
        if v > 0:
            s1, s0 = bow_at(f, i)
            low = min(world(s0, 6, pitch, sink, dx, dy)[1], world(s1, 6, pitch, sink, dx, dy)[1])
            rows[i + 1] = f.px(0, mix(low, dy, min(1, v)))[1]
    wave = ((1.6 + f.z * .35) * np.sin(np.arange(SW) * .03 / max(1, f.z * .5) + f.t * 4)).astype(np.float32)[None]
    level = rows[lab] + wave
    yy = np.arange(SH, dtype=np.float32)[:, None]
    wet = (yy > level) & (lab > 0)
    if not wet.any():
        return
    f.img[wet] = (f.img[wet] * (1 - a) + np.float32([150, 104, 16]) * a).astype(np.uint8)
    line = (np.abs(yy - level) < max(1.6, f.z * .42)) & (lab > 0)
    f.img[line] = (255, 236, 170)


def levels_at(m):
    return [fill(i, m) for i in range(16)]


def anchored(pitch, ref, at):
    x, y = world(*ref, pitch, 0)
    return pitch, 0, at[0] - x, at[1] - y


def pieces(u):
    """Poses of (stern, bow), u seconds after the hull fails."""
    a, b = world(600, 40, 25, 17), world(230, 40, 25, 17)
    bow = anchored(25 + 14 * ss(u / 2.4) + 18 * ss((u - 1.4) / 3), (600, 40), (a[0] + 70 * ss(u / 4), a[1] - 40 * ss(u / 2) - 430 * cl((u - 1) / 4.4) ** 1.8))
    stern = anchored(25 - 20 * ss(u / 1.2) + 74 * ss((u - 2.6) / 2.6), (230, 40), (b[0] - 26 * ss(u / 3), mix(b[1], 8, ss(u / 1.2)) + 30 * ss((u - 2.7) / 2) - 330 * cl((u - 5.6) / 3.4) ** 1.8))
    return stern, bow


@functools.lru_cache(None)
def berg():
    """Faceted ice. Units are feet, the waterline is y = 0."""
    from scipy.spatial import Delaunay
    r = np.random.default_rng(21)
    top = [(-118, 0), (-102, 26), (-88, 30), (-74, 62), (-56, 70), (-40, 98), (-28, 104), (-12, 82), (-2, 74), (20, 46), (40, 42), (56, 18), (78, 12), (96, 0)]
    low = [(118, -28), (126, -68), (108, -112), (96, -154), (62, -188), (40, -228), (8, -260), (-20, -240), (-46, -200), (-80, -168), (-98, -118), (-122, -80), (-128, -32)]
    ring = np.array(top + low, float)
    flat = (ring * 4).astype(np.float32).reshape(-1, 1, 2)
    inside_ = lambda q: cv2.pointPolygonTest(flat, (float(q[0] * 4), float(q[1] * 4)), True) / 4
    pts = []
    while len(pts) < 330:
        q = (r.uniform(-130, 128), r.uniform(-262, 106))
        if inside_(q) > 4:
            pts.append(q)
    edge = [p + (q - p) * k / 3 + (r.normal(0, 1, 2) if k else 0) for p, q in zip(ring, np.roll(ring, -1, 0)) for k in range(3)]
    v = np.vstack([edge, pts])
    z = np.array([max(0, inside_(q)) for q in v]) ** .75 * 1.6 + r.normal(0, 5.2, len(v))

    def paint(p):
        for t in Delaunay(v).simplices:
            m = v[t].mean(0)
            if inside_(m) < 0:
                continue
            a, b, c = [np.array([*v[i], z[i]]) for i in t]
            n = np.cross(b - a, c - a)
            n = n / (np.linalg.norm(n) + 1e-9)
            n = n * (np.sign(n[2]) or 1)
            light = max(0., float(n @ np.array([.52, .55, .65])))
            base = np.array([.62, .84, .95]) if m[1] > 0 else np.array([.10, .42, .60]) * mix(1., .45, cl(-m[1] / 260))
            tone = np.clip(base * (.28 + .86 * light) + (.22 * light ** 6 if m[1] > 0 else 0), 0, 1)
            p.poly([tuple(v[i]) for i in t], tuple(tone), edge=tuple(tone), ew=.4)
    return Art(-132, -264, 130, 108, 6, paint)
