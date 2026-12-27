"""Drawing core: C engine bindings, textures, star field and text."""
import ctypes as ct
import math
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import cairocffi as C
import cv2
import numpy as np

HERE = Path(__file__).parent
W, H = (int(v) for v in os.environ.get('HR_SIZE', '1080x1920').split('x'))   # films set 1920x1080
FPS = 60
GOLD, SKY, RED, WHITE, GREEN = (1, .80, .22), (.45, .86, 1.), (1, .36, .28), (1, 1, 1), (.45, 1, .62)
PALETTE = dict(gold=GOLD, blue=SKY, red=RED, white=WHITE, green=GREEN)
CAPTION_Y = 1418
f = ct.c_float

cl = lambda x, a=0., b=1.: max(a, min(b, x))
ss = lambda x: cl(x) ** 2 * (3 - 2 * cl(x))
mix = lambda a, b, t: a + (b - a) * t
sg = lambda t, a, d=.3: ss((t - a) / d)
win = lambda t, a, b, d=.25: ss((t - a) / d) * (1 - ss((t - b) / d))
eo = lambda x: 1 - (1 - cl(x)) ** 3
logmix = lambda a, b, t: math.exp(mix(math.log(a), math.log(b), t))


def install_fonts():
    """Cairo resolves fonts by family, so register the bundled files once."""
    home = Path(os.environ.get('HOME', '/tmp')) / '.fonts'
    home.mkdir(parents=True, exist_ok=True)
    fresh = False
    for font in (HERE / 'fonts').glob('*.ttf'):
        if not (home / font.name).exists():
            shutil.copyfile(font, home / font.name)
            fresh = True
    if fresh:
        subprocess.run(['fc-cache', '-f', str(home)], check=True)


def _library():
    source = HERE / 'engine.c'
    target = Path(tempfile.gettempdir()) / f'factshock-engine-{os.getuid()}-{int(source.stat().st_mtime)}.so'
    if not target.exists():
        partial = target.with_suffix(f'.{os.getpid()}')
        subprocess.run(['gcc', '-O3', '-march=native', '-ffast-math', '-fopenmp', '-shared', '-fPIC',
                        str(source), '-o', str(partial), '-lm'], check=True)
        os.replace(partial, target)
    return ct.CDLL(str(target))


install_fonts()
G = _library()
ptr = lambda a: a.ctypes.data_as(ct.c_void_p)
floats = lambda v: (f * len(v))(*v)


def _mips(name, channels=3):
    image = cv2.imread(str(HERE / 'tex' / name), 1 if channels == 3 else 0)
    if image is None:
        raise RuntimeError('Missing texture ' + name)
    levels, width = {}, image.shape[1]
    while width >= 64:
        levels[width] = np.ascontiguousarray(cv2.resize(image, (width, width // 2), interpolation=cv2.INTER_AREA))
        width //= 2
    return levels


EARTH, NIGHT, CLOUDS, MOON = _mips('earth.jpg'), _mips('night.jpg'), _mips('clouds.jpg', 1), _mips('moon.jpg')
for _w, _a in list(NIGHT.items()):
    _b = _a.astype(np.float32)
    _l = np.clip((_b[:, :, 2] - .82 * _b[:, :, 0] - 14) * 3.2, 0, 255)
    NIGHT[_w] = np.ascontiguousarray(np.stack([_l * .42, _l * .78, _l], 2).astype(np.uint8))


def _level(levels, radius):
    return next((w for w in sorted(levels) if w >= radius * 4.2), max(levels))


def _star_plate():
    rng = np.random.default_rng(11)
    h, w = 2700, 1900
    big = cv2.resize(rng.random((14, 10)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    mid = cv2.resize(rng.random((34, 24)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    band = np.exp(-((x - w * .5 + (y - h * .5) * .45) / 420) ** 2)
    haze = np.clip(band * (.35 + .9 * big) * (.55 + .7 * mid), 0, 1)
    a = haze[..., None] * np.array([21, 12, 11], np.float32) + np.array([8, 5, 4], np.float32)
    for i in range(5200):
        px, py = rng.random() * w, rng.random() * h
        if i > 3000 and rng.random() > math.exp(-((px - w * .5 + (py - h * .5) * .45) / 420) ** 2):
            continue
        b = min(1, .10 + .9 * rng.random() ** 9)
        colour = np.array([[255, 235, 215], [255, 250, 245], [205, 228, 255]][rng.integers(3)]) * b
        a[int(py), int(px)] += colour * .9
        if b > .35:
            cv2.circle(a, (int(px), int(py)), 1, tuple(float(v) for v in colour * .75), -1, cv2.LINE_AA)
    return cv2.cvtColor(np.clip(a + cv2.GaussianBlur(a, (0, 0), 3) * .5, 0, 255).astype(np.uint8), cv2.COLOR_BGR2BGRA)


STARS = _star_plate()


def sky(zoom=1., dx=0., dy=0., dim=1.):
    zoom = max(zoom, .74)
    m = np.float32([[zoom, 0, W / 2 - 950 * zoom + dx], [0, zoom, H / 2 - 1350 * zoom + dy]])
    a = cv2.warpAffine(STARS, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if dim < 1:
        a = cv2.convertScaleAbs(a, alpha=dim)
    a[:, :, 3] = 255
    return np.ascontiguousarray(a)


# Gas giants and rocky worlds. Three base tones, an accent, and the accent strength.
WORLDS = {
    'mercury': (2, [.30, .28, .27, .52, .49, .46, .74, .71, .67, .8, .8, .8, 0], 3.1),
    'venus': (1, [.72, .52, .28, .90, .74, .46, .98, .90, .70, 1, 1, 1, 0], 5.2),
    'mars': (2, [.36, .16, .09, .72, .36, .20, .90, .62, .42, .95, .96, 1, 1], 7.4),
    'jupiter': (1, [.55, .34, .22, .84, .70, .55, .97, .92, .84, .80, .30, .16, .95], 1.3),
    'saturn': (1, [.70, .56, .36, .90, .79, .56, .98, .92, .76, 1, 1, 1, 0], 2.6),
    'uranus': (1, [.50, .80, .84, .62, .88, .90, .74, .94, .95, 1, 1, 1, 0], 9.),
    'neptune': (1, [.10, .24, .66, .20, .42, .86, .42, .66, .96, .08, .16, .42, .55], 4.4),
    'rock': (2, [.20, .18, .17, .42, .38, .34, .62, .57, .50, 1, 1, 1, 0], 12.),
    'neutron': (2, [.55, .72, .95, .80, .90, 1, 1, 1, 1, 1, 1, 1, 0], 2.),
    'cell': (2, [.62, .10, .12, .86, .20, .20, 1, .46, .42, 1, 1, 1, 0], 21.),
    'virus': (2, [.20, .45, .22, .36, .72, .36, .70, .95, .62, 1, 1, 1, 0], 23.),
    'lava': (2, [.09, .03, .03, .58, .13, .03, 1, .66, .20, 1, 1, 1, 0], 15.),
    'ants': (2, [.20, .06, .04, .46, .14, .08, .80, .34, .20, 1, 1, 1, 0], 27.),
    'water': (2, [.03, .20, .52, .08, .42, .80, .46, .82, .98, 1, 1, 1, 0], 6.),
}
SUNS = {'sun': (1.1, .84, .46), 'red': (1, .50, .30), 'blue': (.72, .86, 1.18), 'orange': (1, .74, .46)}


class Canvas:
    """A BGRA frame that both the C engine and cairo can draw on."""

    def __init__(self, base):
        self.b = base
        self.s = C.ImageSurface.create_for_data(memoryview(base.reshape(-1)), C.FORMAT_ARGB32, W, H, W * 4)
        self.c = C.Context(self.s)

    def engine(self, call):
        self.s.flush()
        call(self.b)
        self.s.mark_dirty()

    # --- bodies -------------------------------------------------------------
    def sun(self, x, y, r, t, bright=1.):
        y0, y1 = int(cl(y - 2.6 * r, 0, H)), int(cl(y + 2.6 * r, 0, H))
        if y1 > y0:
            self.engine(lambda b: G.sun(ptr(b), W, H, f(x), f(y), f(r), f(t), f(bright), y0, y1))

    def star(self, x, y, r, t, kind='sun', bright=1.):
        reach = min(2.6 * r, r + 430)
        y0, y1 = int(cl(y - reach, 0, H)), int(cl(y + reach, 0, H))
        if y1 > y0:
            tint = SUNS[kind]
            self.engine(lambda b: G.star(ptr(b), W, H, f(x), f(y), f(r), f(t), f(bright), *[f(v) for v in tint], y0, y1))

    def world(self, kind, x, y, r, t=0., lon=0., lat=.3, light=(.5, .35, .8), spin=0.):
        n = math.sqrt(sum(v * v for v in light))
        light = [v / n for v in light]
        if x + r * 1.3 < 0 or x - r * 1.3 > W or y + r * 1.3 < 0 or y - r * 1.3 > H:
            return
        if kind == 'sun' and r < 1300:
            return self.sun(x, y, r, t)
        if kind in SUNS:
            return self.star(x, y, r, t, kind)
        if kind == 'hole':
            return self.hole(x, y, r, t)
        if kind == 'dime':
            return self.dime(x, y, r)
        if kind in ('people', 'animals'):
            return self.crowd(x, y, r, t, GOLD if kind == 'people' else GREEN)
        if kind in ('earth', 'moon'):
            levels = EARTH if kind == 'earth' else MOON
            w = _level(levels, r)
            night = NIGHT[min(w, max(NIGHT))] if kind == 'earth' else None
            if night is not None and night.shape[1] != w:
                w = night.shape[1] if r < 520 else w
            day = levels[w]
            if kind == 'earth':
                night = NIGHT.get(w)
                if night is None:
                    night = NIGHT[w] = np.ascontiguousarray(cv2.resize(NIGHT[max(NIGHT)], (w, w // 2)))
                cloud = CLOUDS.get(w)
                if cloud is None:
                    cloud = CLOUDS[w] = np.ascontiguousarray(cv2.resize(CLOUDS[max(CLOUDS)], (w, w // 2)))
                self.engine(lambda b: G.ball(ptr(b), W, H, f(x), f(y), f(r), ptr(day), ptr(night), ptr(cloud), w, w // 2,
                                             f(lon), f(lat), *[f(v) for v in light], f(1.), f(spin)))
            else:
                self.engine(lambda b: G.ball(ptr(b), W, H, f(x), f(y), f(r), ptr(day), None, None, w, w // 2,
                                             f(lon), f(lat), *[f(v) for v in light], f(0.), f(0.)))
            return
        shape, palette, seed = WORLDS[kind.replace('_bare', '')]
        ring = kind == 'saturn' and r > 4
        if ring:
            self._ring(x, y, r, False)
        self.engine(lambda b: G.planet(ptr(b), W, H, f(x), f(y), f(r), shape, floats(palette), f(seed), f(lon * 6.283 + t * .06),
                                       *[f(v) for v in light]))
        if ring:
            self._ring(x, y, r, True)

    def hole(self, x, y, r, t):
        self.glow(x, y, r * 3.4, (1, .55, .18), .95)
        c = self.c
        c.save()
        c.set_operator(C.OPERATOR_ADD)
        for k in range(16):
            c.new_path()
            c.save()
            c.translate(x, y)
            c.rotate(-.30)
            c.scale(1, .24)
            c.arc(0, 0, r * (1.35 + k * .085), t * 2 + k, t * 2 + k + 4.4 + (k % 3) * .5)
            c.restore()
            c.set_source_rgba(1, .62 + .02 * k, .25, .62 * (1 - k / 17))
            c.set_line_width(max(1.5, r * .055))
            c.stroke()
        c.restore()
        self.dot(x, y, r, (0, 0, 0))
        self.ring(x, y, r * 1.03, (1, .90, .66), 1, max(2, r * .045))

    def dime(self, x, y, r):
        for k in range(40):
            shade = .52 + .34 * (1 - k / 40) + .10 * math.sin(k * .5)
            self.dot(x - r * .10 * k / 40, y - r * .12 * k / 40, r * (1 - k * .004), (shade, shade * 1.01, shade * 1.03))
        c = self.c
        for k in range(118):
            a = k / 118 * 2 * math.pi
            c.move_to(x + math.cos(a) * r * .955, y + math.sin(a) * r * .955)
            c.line_to(x + math.cos(a) * r, y + math.sin(a) * r)
        c.set_source_rgba(.25, .26, .30, .75)
        c.set_line_width(max(1, r * .012))
        c.stroke()
        self.ring(x, y, r * .86, (.38, .39, .43), .8, max(1.5, r * .018))
        self.text('10¢', x, y + r * .24, r * .72, (.32, .33, .37), outline=0, shadow=False)

    def crowd(self, x, y, r, t, colour):
        """A smooth sphere speckled with points of light. Never bodies."""
        self.engine(lambda b: G.planet(ptr(b), W, H, f(x), f(y), f(r), 2, floats([v * k for k in (.30, .55, .85) for v in colour] + [1, 1, 1, 0]),
                                       f(31.), f(t * .12), f(-.45), f(.45), f(.77)))
        rng = np.random.default_rng(8)
        for a, b, d in rng.random((int(cl(r * 2.4, 20, 900)), 3)):
            lon, lat = a * 2 * math.pi + t * .12, math.asin(2 * b - 1)
            px, py, pz = math.cos(lat) * math.sin(lon), math.sin(lat), math.cos(lat) * math.cos(lon)
            if pz > .05:
                self.dot(x + px * r, y - py * r, 1.2 + 1.8 * d, (1, 1, .92), (.25 + .7 * d) * pz)

    def _ring(self, x, y, r, front):
        c = self.c
        c.save()
        c.translate(x, y)
        c.rotate(-.22)
        c.scale(1, .30)
        for i in range(26):
            u = i / 25
            if .52 < u < .60:
                continue
            c.new_path()
            c.arc(0, 0, r * mix(1.28, 2.25, u), 0 if front else math.pi, math.pi if front else 2 * math.pi)
            shade = .62 + .34 * abs(math.sin(i * 1.9))
            c.set_source_rgba(.93 * shade, .84 * shade, .66 * shade, .82)
            c.set_line_width(r * .045)
            c.stroke()
        c.restore()

    # --- light --------------------------------------------------------------
    def glow(self, x, y, r, colour, a=1.):
        if a <= .004 or r < .5:
            return
        g = C.RadialGradient(x, y, 0, x, y, r)
        for stop, k in ((0, 1), (.18, .42), (.5, .09), (1, 0)):
            g.add_color_stop_rgba(stop, *colour, a * k)
        c = self.c
        c.save()
        c.set_operator(C.OPERATOR_ADD)
        c.set_source(g)
        c.rectangle(x - r, y - r, 2 * r, 2 * r)
        c.fill()
        c.restore()

    def beam(self, x0, y0, x1, y1, w=9, a=1., tail=900, head=1.):
        c = self.c
        length = math.hypot(x1 - x0, y1 - y0)
        if length > .5 and a > .01:
            ux, uy = (x1 - x0) / length, (y1 - y0) / length
            l = min(length, tail)
            xs, ys = x1 - ux * l, y1 - uy * l
            c.save()
            c.set_operator(C.OPERATOR_ADD)
            c.set_line_cap(C.LINE_CAP_ROUND)
            for k, al, col in ((5.5, .10, (1, .75, .3)), (2.6, .24, (1, .86, .5)), (1, 1, (1, .98, .88))):
                g = C.LinearGradient(xs, ys, x1, y1)
                g.add_color_stop_rgba(0, *col, 0 if length > tail else al * .35 * a)
                g.add_color_stop_rgba(1, *col, al * a)
                c.set_source(g)
                c.set_line_width(w * k)
                c.move_to(xs, ys)
                c.line_to(x1, y1)
                c.stroke()
            c.restore()
        self.glow(x1, y1, w * 15 * head, (1, .86, .5), .85 * a)
        self.glow(x1, y1, w * 4.5 * head, (1, 1, .95), a)

    # --- type ---------------------------------------------------------------
    def font(self, size, family='Anton'):
        self.c.select_font_face(family, C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
        self.c.set_font_size(size)

    def width(self, text, size, family='Anton'):
        self.font(size, family)
        return self.c.text_extents(text)[4]

    def text(self, text, x, y, size, colour=WHITE, a=1., family='Anton', align='c', outline=.12, shadow=True, fit=None):
        if a <= .01 or not text:
            return 0
        c = self.c
        if fit:
            size = min(size, size * fit / max(1, self.width(text, size, family)))
        w = self.width(text, size, family)
        x -= w / 2 if align == 'c' else w if align == 'r' else 0
        if a < .99:
            c.push_group()
        c.set_line_join(C.LINE_JOIN_ROUND)
        if shadow:
            c.move_to(x + size * .03, y + size * .05)
            c.text_path(text)
            c.set_source_rgba(0, 0, 0, .55)
            c.set_line_width(size * outline * 1.7)
            c.stroke()
        c.move_to(x, y)
        c.text_path(text)
        if outline:
            c.set_source_rgba(.02, .02, .05, .95)
            c.set_line_width(size * outline)
            c.stroke_preserve()
        c.set_source_rgb(*colour)
        c.fill()
        if a < .99:
            c.pop_group_to_source()
            c.paint_with_alpha(a)
        return w

    def digits(self, text, x, y, size, colour=WHITE, a=1., align='c'):
        """Fixed-width figures so running counters do not shake."""
        cell = self.width('0', size) * 1.02
        widths = [cell if ch.isdigit() else self.width(ch, size) * 1.15 + (size * .06 if ch == ' ' else 0) for ch in text]
        total = sum(widths)
        if total > 900 and align == 'c':
            return self.digits(text, x, y, size * 900 / total, colour, a)
        left = x - total / 2 if align == 'c' else x - total if align == 'r' else x
        for ch, w in zip(text, widths):
            self.text(ch, left + w / 2, y, size, colour, a, outline=.10, shadow=False)
            left += w

    def pill(self, x, y, w, h, colour=(0, 0, 0), a=.5, r=None):
        c = self.c
        r = min(h / 2, w / 2) if r is None else r
        c.new_path()
        c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
        c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
        c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
        c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
        c.close_path()
        c.set_source_rgba(*colour, a)
        c.fill()

    def ring(self, x, y, r, colour=WHITE, a=1., w=4):
        self.c.new_path()
        self.c.arc(x, y, r, 0, 2 * math.pi)
        self.c.set_source_rgba(*colour, a)
        self.c.set_line_width(w)
        self.c.stroke()

    def dot(self, x, y, r, colour=WHITE, a=1.):
        self.c.new_path()
        self.c.arc(x, y, r, 0, 2 * math.pi)
        self.c.set_source_rgba(*colour, a)
        self.c.fill()

    def dashed(self, x0, y0, x1, y1, a=.25, w=3, dash=(4, 12), colour=WHITE):
        c = self.c
        c.save()
        c.set_source_rgba(*colour, a)
        c.set_line_width(w)
        c.set_dash(list(dash))
        c.move_to(x0, y0)
        c.line_to(x1, y1)
        c.stroke()
        c.restore()

    def poly(self, points, colour, a=1.):
        c = self.c
        c.new_path()
        for p in points:
            c.line_to(*p)
        c.close_path()
        c.set_source_rgba(*colour, a)
        c.fill()
