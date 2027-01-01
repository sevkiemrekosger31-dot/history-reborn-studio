"""The cutaway kit. An episode is a Python file that draws one true story in world units (feet, usually).

A frame is built in this order: background, bitmap art, vector drawing in world units, bloom, labels, captions.
Everything is timed from the recorded narration, never from fixed seconds.
"""
from contextlib import contextmanager
import functools
import importlib.util
import json
import math
from pathlib import Path

import cv2
import numpy as np

from .draw import C, GOLD, GREEN, H, RED, SKY, W, WHITE, Canvas, cl, eo, logmix, mix, sg, ss

ROOT = Path(__file__).resolve().parents[1]
WIDE = W > H
MID = 560 if WIDE else 930                                # screen height of the camera's centre
CAPTION_Y = 985 if WIDE else 1418
ORANGE, STEEL, INK = (1, .55, .18), (.62, .66, .74), (.03, .04, .08)


def col(c, a=1.):
    if isinstance(c, str):
        c = '#' + ''.join(k * 2 for k in c[1:]) if len(c) == 4 else c
        c = tuple(int(c[k:k + 2], 16) / 255 for k in (1, 3, 5))
    return (*c[:3], a if len(c) < 4 else c[3] * a)


def tint(c, k):
    """Lighter (k > 1) or darker (k < 1)."""
    r, g, b, _ = col(c)
    return tuple(cl(v * k) for v in (r, g, b))


# --- bitmap art ---------------------------------------------------------------
class Pen:
    """Cairo in world units with y up. Used for prepared art and for live drawing."""

    def __init__(self, c, unit=1.):
        self.c, self.unit = c, unit

    def _fill(self, colour, a, edge, ew):
        c = self.c
        if colour is not None:
            c.set_source(colour) if isinstance(colour, C.Pattern) else c.set_source_rgba(*col(colour, a))
            c.fill_preserve() if edge is not None else c.fill()
        if edge is not None:
            c.set_source_rgba(*col(edge, a))
            c.set_line_width(ew)
            c.stroke()

    def path(self, pts, close=True):
        self.c.new_path()
        for p in pts:
            self.c.line_to(*p)
        if close:
            self.c.close_path()

    def poly(self, pts, colour, a=1., edge=None, ew=.3):
        self.path(pts)
        self._fill(colour, a, edge, ew)

    def box(self, x0, y0, x1, y1, colour, a=1., edge=None, ew=.3, r=0):
        c = self.c
        c.new_path()
        if r:
            r = min(r, abs(x1 - x0) / 2, abs(y1 - y0) / 2)
            for x, y, q in ((x1 - r, y0 + r, -.5), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, .5), (x0 + r, y0 + r, 1)):
                c.arc(x, y, r, q * math.pi, (q + .5) * math.pi)
            c.close_path()
        else:
            c.rectangle(x0, y0, x1 - x0, y1 - y0)
        self._fill(colour, a, edge, ew)

    def line(self, pts, colour, w=.5, a=1., round_=True, dash=None):
        c = self.c
        self.path(pts, False)
        c.set_line_cap(C.LINE_CAP_ROUND if round_ else C.LINE_CAP_BUTT)
        c.set_line_join(C.LINE_JOIN_ROUND)
        c.set_dash(dash or [])
        c.set_source_rgba(*col(colour, a))
        c.set_line_width(w)
        c.stroke()
        c.set_dash([])

    def disc(self, x, y, r, colour, a=1., edge=None, ew=.3, squash=1.):
        c = self.c
        c.save()
        c.translate(x, y)
        c.scale(1, squash)
        c.new_path()
        c.arc(0, 0, r, 0, 2 * math.pi)
        c.restore()
        self._fill(colour, a, edge, ew)

    def lamp(self, x, y, r, colour=(1, .82, .48), a=.5):
        g = C.RadialGradient(x, y, 0, x, y, r)
        g.add_color_stop_rgba(0, *col(colour, a))
        g.add_color_stop_rgba(1, *col(colour, 0))
        self.disc(x, y, r, g)

    def shade(self, x0, y0, x1, y1, stops):
        """Linear gradient between two points: stops are (position, colour[, alpha])."""
        g = C.LinearGradient(x0, y0, x1, y1)
        for s in stops:
            g.add_color_stop_rgba(s[0], *col(s[1], s[2] if len(s) > 2 else 1.))
        return g

    @contextmanager
    def at(self, x, y, turn=0., scale=1., sx=None):
        self.c.save()
        self.c.translate(x, y)
        self.c.rotate(math.radians(turn))
        self.c.scale(scale if sx is None else sx, scale)
        yield self
        self.c.restore()

    @contextmanager
    def clip(self, pts):
        self.c.save()
        self.path(pts)
        self.c.clip()
        yield self
        self.c.restore()

    def person(self, x, y, h=5.7, colour=(.10, .09, .12), step=0., arms=0., lean=0., face=1, helmet=None):
        """A plain figure for scale. step swings the legs, arms: 0 down, 1 raised, .5 forward."""
        if h <= 0:
            return
        with self.at(x, y, lean, h, sx=h * face):
            w = .105
            for s_ in (-1, 1):
                k = s_ * (.03 + .16 * step)
                self.line([(0, .47), (k * .55, .24), (k, .02)], colour, .10)
            self.line([(0, .47), (0, .76)], colour, .21)
            for s_ in (-1, 1):
                a = -1.35 + 2.6 * arms + s_ * .18 * (1 + abs(step) * 2.2)
                self.line([(0, .77), (.17 * math.cos(a), .77 + .17 * math.sin(a)), (.33 * math.cos(a + .25 * arms), .77 + .33 * math.sin(a + .12))], colour, .072)
            self.disc(0, .925, .078, colour)
            if helmet:
                self.poly([(-.09, .93), (.09, .93), (.07, 1.01), (-.07, 1.01)], helmet)


class Art:
    """A drawing prepared once at `ppf` pixels per unit, then moved, turned and scaled every frame."""

    def __init__(self, x0, y0, x1, y1, ppf, paint, grain=0, seed=1):
        self.box, self.ppf = (x0, y0, x1, y1), ppf
        w, h = int((x1 - x0) * ppf), int((y1 - y0) * ppf)
        a = np.zeros((h, w, 4), np.uint8)
        s = C.ImageSurface.create_for_data(memoryview(a.reshape(-1)), C.FORMAT_ARGB32, w, h, w * 4)
        c = C.Context(s)
        c.scale(ppf, -ppf)
        c.translate(-x0, -y1)
        paint(Pen(c))
        s.flush()
        if grain:
            r = np.random.default_rng(seed)
            n = sum(cv2.resize(r.normal(size=(max(2, h // k), max(2, w // k))).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) * g
                    for k, g in ((2, .5), (9, .8), (60, 1.)))
            a[:, :, :3] = np.clip(a[:, :, :3] * (1 + grain * n[..., None] * .5), 0, a[:, :, 3:]).astype(np.uint8)
        self.levels = self._pyramid(a)

    @staticmethod
    def _pyramid(a):
        out = [a]
        while min(out[-1].shape[:2]) > 260:
            out.append(cv2.resize(out[-1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
        return out

    def split(self, edge):
        """Two pieces along a jagged line of world points, for things that break."""
        a, h = self.levels[0], self.levels[0].shape[0]
        x0, _, _, y1 = self.box
        ys = [(y1 - p[1]) * self.ppf for p in sorted(edge, key=lambda p: -p[1])]
        xs = [(p[0] - x0) * self.ppf for p in sorted(edge, key=lambda p: -p[1])]
        cut = np.interp(np.arange(h), ys, xs)
        mask = (np.arange(a.shape[1])[None] < cut[:, None])[..., None].astype(np.uint8)
        pair = []
        for m in (mask, 1 - mask):
            twin = object.__new__(Art)
            twin.box, twin.ppf, twin.levels = self.box, self.ppf, self._pyramid(a * m)
            pair.append(twin)
        return pair


def over(base, layer, a=1.):
    if a < 1:
        layer = cv2.convertScaleAbs(layer, alpha=max(0., a))
    keep = cv2.merge([255 - layer[:, :, 3]] * 3)
    return cv2.add(cv2.multiply(base, keep, scale=1 / 255), layer[:, :, :3])


@functools.lru_cache(4)
def star_plate(seed=12, n=430):
    r, a = np.random.default_rng(seed), np.zeros((H, W, 3), np.uint8)
    for x, y, v in zip(r.uniform(0, W, n), r.uniform(0, H, n), r.random(n) ** 3):
        cv2.circle(a, (int(x), int(y)), 1 if v < .7 else 2, (int(255 * (.35 + .65 * v)),) * 3, -1, cv2.LINE_AA)
    return a


@functools.lru_cache(8)
def cloud_plate(seed=3, size=5):
    """Soft noise, 0..1, for smoke, dust and stone."""
    r, out = np.random.default_rng(seed), np.zeros((H, W), np.float32)
    for k in range(6):
        n = size * 2 ** k
        out += cv2.resize(r.random((max(2, n * H // W), n)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) / 2 ** k
    out -= out.min()
    return out / out.max()


@functools.lru_cache(256)
def _soft(d, e):
    y, x = np.mgrid[-1:1:e * 1j, -1:1:d * 1j]
    return (np.clip(1 - np.hypot(x, y), 0, 1) ** 1.5).astype(np.float32)


# --- one frame ----------------------------------------------------------------
class Frame:
    def __init__(self, scene, t, fps):
        self.scene, self.t, self.q, self.total = scene, t, scene.q, scene.total
        self.i = max([k for k, (a, _) in enumerate(self.q) if t >= a - .04] or [0])
        self.x, self.img, self.clean = None, np.zeros((H, W, 3), np.uint8), False
        self.late, self.corner = [], False
        self.view(0, 0, 1)

    # time
    def k(self, i, delay=0., span=.4):
        """0 to 1, eased, starting `delay` seconds after line i begins."""
        return ss((self.t - self.q[i][0] - delay) / span)

    def since(self, i, delay=0.):
        return self.t - self.q[i][0] - delay

    def during(self, i, j=None, lead=.12):
        """True from line i until line j+1 begins."""
        j = i if j is None else j
        end = self.q[j + 1][0] - lead if j + 1 < len(self.q) else self.total + 1
        return self.q[i][0] - lead <= self.t < end

    def track(self, keys, move=1.1):
        """Camera or any numbers: keys are (line or (line, delay), values). Glides `move` seconds to each."""
        now = None
        for when, values in keys:
            i, delay = when if isinstance(when, tuple) else (when, 0.)
            start = self.q[i][0] + delay - (.15 if i else 0)
            if now is None:
                now = list(values)
                continue
            u = ss((self.t - start) / move)
            if u <= 0:
                break
            now = [logmix(a, b, u) if n == 2 and a > 0 and b > 0 else mix(a, b, u) for n, (a, b) in enumerate(zip(now, values))]
        return now

    # camera
    def view(self, cx, cy, z, mid=MID, turn=0.):
        self.cx, self.cy, self.z, self.mid = cx, cy, z, mid

    def shake(self, k):
        self.cx += k * math.sin(self.t * 71) / self.z
        self.cy += k * .8 * math.sin(self.t * 59) / self.z

    def px(self, wx, wy):
        return W / 2 + (wx - self.cx) * self.z, self.mid - (wy - self.cy) * self.z

    # background
    def sky(self, stops, stars=0.):
        """Vertical gradient by world height: stops are (height, colour), lowest first."""
        wy = self.cy - (np.arange(H) - self.mid) / self.z
        hs = [s[0] for s in stops]
        cs = [col(s[1]) for s in stops]
        rows = np.stack([np.interp(wy, hs, [c[k] * 255 for c in cs]) for k in (2, 1, 0)], 1)
        self.img = np.repeat(np.clip(rows, 0, 255).astype(np.uint8)[:, None], W, 1)
        if stars > 0:
            n = int(np.clip(self.px(0, 0)[1], 0, H))
            if n:
                self.img[:n] = cv2.add(self.img[:n], cv2.convertScaleAbs(star_plate()[:n], alpha=stars))

    def art(self, art, x=0., y=0., turn=0., scale=1., a=1., pivot=(0, 0), flash=0., keep=None, rough=0., tone=None):
        """Place prepared art: its own point `pivot` lands on (x, y), turned counter-clockwise.

        keep=(lo, hi) shows only that stretch of the art's own x axis (either may be None), with an edge `rough` units ragged:
        that is how a skin peels away to show the inside, or how a fire eats along a hull. tone=(r, g, b) tints it for dusk or firelight.
        """
        if a <= 0:
            return
        level = 0
        while level < len(art.levels) - 1 and self.z * scale <= art.ppf / 2 ** (level + 1):
            level += 1
        src, p = art.levels[level], art.ppf / 2 ** level
        r = math.radians(turn)
        x0, _, _, y1 = art.box

        def go(u, v):
            wx, wy = (x0 + u / p - pivot[0]) * scale, (y1 - v / p - pivot[1]) * scale
            return self.px(x + wx * math.cos(r) - wy * math.sin(r), y + wx * math.sin(r) + wy * math.cos(r))
        a3 = np.float32([[0, 0], [1000, 0], [0, 1000]])
        m = cv2.getAffineTransform(a3, np.float32([go(*q) for q in a3]))
        layer = cv2.warpAffine(src, m, (W, H), flags=cv2.INTER_LINEAR)
        if flash:
            layer[:, :, :3] = np.minimum(cv2.convertScaleAbs(layer[:, :, :3], alpha=1 + flash), layer[:, :, 3:])
        if tone:
            layer = cv2.multiply(layer, (tone[2], tone[1], tone[0], 1.))
        if keep:
            back = cv2.invertAffineTransform(m)
            sy, sx = np.mgrid[0:H:4, 0:W:4].astype(np.float32)
            ax = x0 + (back[0, 0] * sx + back[0, 1] * sy + back[0, 2]) / p
            if rough:
                ax = ax + (cloud_plate(5, 9)[::4, ::4] - .5) * 2 * rough
            soft, k = max(rough * .25, 4 / (self.z * scale)), np.ones_like(ax)
            if keep[0] is not None:
                k = np.clip((ax - keep[0]) / soft, 0, 1)
            if keep[1] is not None:
                k = np.minimum(k, np.clip((keep[1] - ax) / soft, 0, 1))
            k = cv2.resize((k * 255).astype(np.uint8), (W, H))
            layer = cv2.multiply(layer, cv2.merge([k] * 4), scale=1 / 255)
        self._bake()
        self.img = over(self.img, layer, a)

    # vector drawing
    def _open(self):
        if self.x is None:
            self.x = Canvas(np.ascontiguousarray(np.dstack([self.img, np.full((H, W), 255, np.uint8)])))
        return self.x

    def _bake(self):
        if self.x is not None:
            self.x.s.flush()
            self.img = self.x.b[:, :, :3].copy()
            self.x = None

    @contextmanager
    def world(self):
        """with f.world() as p: p.box(...), everything in world units, y up."""
        c = self._open().c
        c.save()
        c.translate(W / 2, self.mid)
        c.scale(self.z, -self.z)
        c.translate(-self.cx, -self.cy)
        yield Pen(c, 1 / self.z)
        c.restore()

    @property
    def s(self):
        """The screen canvas: text(), pill(), dot(), glow() in pixels."""
        return self._open()

    def bloom(self, k=.8, floor=150):
        """Bright things glow. Call after the drawing and before the labels."""
        self._bake()
        small = cv2.resize(self.img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        hot = cv2.subtract(small, np.full_like(small, floor))
        g = cv2.addWeighted(cv2.GaussianBlur(hot, (0, 0), 4), .9 * k, cv2.GaussianBlur(hot, (0, 0), 17), 1.1 * k, 0)
        self.img = cv2.add(self.img, cv2.resize(g, (W, H)))

    def veil(self, colour, a):
        """Tint the whole picture: dust, darkness, a flash."""
        if a > 0:
            c = self._open().c
            c.set_source_rgba(*col(colour, cl(a)))
            c.paint()

    def _blob(self, layer, sx, sy, q, colour, k, tall=1.):
        """Add a soft premultiplied disc to a quarter-size layer."""
        q, sx, sy = max(1., q / 4), sx / 4, sy / 4
        d = max(3, int(2 * q) | 1)
        e = max(3, int(d * tall) | 1)
        x0, y0 = int(round(sx - d / 2)), int(round(sy - e / 2))
        u0, v0, u1, v1 = max(0, -x0), max(0, -y0), min(d, layer.shape[1] - x0), min(e, layer.shape[0] - y0)
        if u1 > u0 and v1 > v0:
            soft = _soft(d, e)[v0:v1, u0:u1, None] * k
            part = layer[y0 + v0:y0 + v1, x0 + u0:x0 + u1]
            if layer.shape[2] == 4:                      # over
                part *= 1 - soft
                part += soft * np.float32([colour[2], colour[1], colour[0], 1])
            else:                                        # add
                part += soft * np.float32([colour[2], colour[1], colour[0]])

    # particles, all deterministic in t
    def puffs(self, x, y, n, rise, spread, size, colour, a=.3, rate=.3, drift=0., seed=1, grow=2.2, t=None):
        """Smoke or dust that keeps rising from a point."""
        r, t, layer = np.random.default_rng(seed), self.t if t is None else t, np.zeros((H // 4, W // 4, 4), np.float32)
        for b, d, e, g in r.random((n, 4)):
            u = (b + t * rate * (.7 + .6 * d)) % 1
            sx, sy = self.px(x + (e - .5) * spread * (1 + u) + drift * u, y + rise * u)
            q = size * (.6 + .8 * g) * (1 + (grow - 1) * u) * self.z
            if -q < sx < W + q and -q < sy < H + q and q > .5:
                self._blob(layer, sx, sy, q, col(colour), a * (1 - u) * min(1, u * 8))
        self._bake()
        self.img = over(self.img, cv2.resize((layer * 255).clip(0, 255).astype(np.uint8), (W, H)))

    def fire(self, x, y, n, rise, spread, size, a=1., seed=1, rate=1.1):
        """Flames: white-yellow at the root, red at the tip, added to the light already there."""
        r, layer = np.random.default_rng(seed), np.zeros((H // 4, W // 4, 3), np.float32)
        n = int(n * 1.7)
        for b, d, e, g in r.random((n, 4)):
            u = (b + self.t * rate * (.7 + .6 * d)) % 1
            sx, sy = self.px(x + (e - .5) * spread * (1 - .45 * u) + spread * .07 * math.sin(self.t * 9 + b * 40 + u * 5), y + rise * u * (.55 + .65 * g))
            q = max(.6, size * (.34 + .55 * g) * (1 - .72 * u) * self.z)
            if -q < sx < W + q and -3 * q < sy < H + 3 * q:
                self._blob(layer, sx, sy, q, (1, mix(.60, .10, u ** .7), mix(.13, .0, u ** .5)), .46 * a * (1 - u) ** .6 * min(1, u * 9), 1.9)
        self._bake()
        layer = 1 - np.exp(-1.25 * layer)                    # bright, but never a flat white patch
        self.img = cv2.add(self.img, cv2.resize((layer * 255).clip(0, 255).astype(np.uint8), (W, H)))

    def cloud(self, balls, light, dark, a=1.):
        """Boiling, solid-looking clouds: balls are (x, y, r) in world units, drawn in the order given, lit from the upper left."""
        c, light, dark = self._open().c, col(light)[:3], col(dark)[:3]
        for x, y, r in balls:
            sx, sy = self.px(x, y)
            q = r * self.z
            if q < 1 or not (-q < sx < W + q and -q < sy < H + q):
                continue
            g = C.RadialGradient(sx - q * .38, sy - q * .42, q * .05, sx, sy, q)
            g.add_color_stop_rgba(0, *light, a)
            g.add_color_stop_rgba(.42, *[mix(u, v, .45) for u, v in zip(light, dark)], a)
            g.add_color_stop_rgba(.72, *[mix(u, v, .85) for u, v in zip(light, dark)], a * .9)
            g.add_color_stop_rgba(1, *dark, 0)
            c.set_source(g)
            c.new_path()
            c.arc(sx, sy, q, 0, 7)
            c.fill()

    def rain(self, n, speed, size, colour, top, bottom, x0, x1, a=.9, seed=1, slant=0.):
        """Falling stones, ash, snow or rain between two heights."""
        r, x_, span = np.random.default_rng(seed), self._open(), top - bottom
        for b, d, e in r.random((n, 3)):
            u = (b + self.t * speed * (.7 + .6 * e) / span) % 1
            sx, sy = self.px(x0 + (x1 - x0) * d + slant * u * span, top - span * u)
            if -9 < sx < W + 9 and -9 < sy < H + 9:
                x_.dot(sx, sy, max(1.1, size * (.4 + .9 * e) * self.z), col(colour)[:3], a)

    def burst(self, x, y, t0, n, speed, colour, size=.5, life=1.2, seed=1, gravity=32., up=True):
        """Debris thrown out at time t0."""
        u = self.t - t0
        if not 0 < u < life:
            return
        r, x_ = np.random.default_rng(seed), self._open()
        for b, d, e in r.random((n, 3)):
            a = math.pi * b if up else 2 * math.pi * b
            v = speed * (.25 + .75 * d)
            sx, sy = self.px(x + math.cos(a) * v * u, y + math.sin(a) * v * u - gravity * u * u / 2)
            x_.dot(sx, sy, max(1.2, size * (.4 + e) * self.z), col(colour)[:3], 1 - u / life)

    # words on the picture
    def label(self, text, wx, wy, size=50, colour=WHITE, a=1., align='c', dy=0., dx=0., fit=None, sub=None):
        """A label that stays with a world point."""
        if self.clean or a <= 0:
            return
        sx, sy = self.px(wx, wy)
        self.s.text(text, sx + dx, sy + dy, size, col(colour)[:3], a, align=align, fit=fit)
        if sub:
            self.s.text(sub, sx + dx, sy + dy + size * .74, size * .62, (.88, .92, 1), a, align=align, family='Fira Sans SemiBold', outline=.16, shadow=False)

    def arrow(self, a, b, colour=GOLD, w=10, k=1.):
        """Screen-size arrow between two world points."""
        if self.clean or k <= 0:
            return
        (x0, y0), (x1, y1), c = self.px(*a), self.px(*b), self.s.c
        x1, y1 = mix(x0, x1, eo(k)), mix(y0, y1, eo(k))
        an = math.atan2(y1 - y0, x1 - x0)
        for extra, tone in ((8, (0, 0, 0)), (0, col(colour)[:3])):
            c.set_line_cap(C.LINE_CAP_ROUND)
            c.set_source_rgba(*tone, k)
            c.set_line_width(w + extra)
            c.move_to(x0, y0)
            c.line_to(x1 - math.cos(an) * w * 2, y1 - math.sin(an) * w * 2)
            c.stroke()
            q = w * 3.2 + extra
            c.new_path()
            c.line_to(x1 + math.cos(an) * extra * .6, y1 + math.sin(an) * extra * .6)
            for s_ in (-.5, .5):
                c.line_to(x1 - math.cos(an + s_) * q, y1 - math.sin(an + s_) * q)
            c.close_path()
            c.fill()

    def big(self, i, text, y=None, size=150, colour=GOLD, sub=None, delay=.1, until=None, back=False):
        """A headline for one line of narration."""
        if self.clean:
            return
        t0 = self.q[i][0] + delay
        j = i if until is None else until
        t1 = self.q[j + 1][0] - .05 if j + 1 < len(self.q) else self.total
        a = sg(self.t, t0, .13) * (1 - ss((self.t - t1 + .15) / .15))
        if a <= 0:
            return
        y = y or (210 if WIDE else 560)
        self.late.append((text, y, size * (1 + .22 * (1 - eo((self.t - t0) / .22))), size, col(colour)[:3], sub, back, a))

    def _headlines(self):
        """Drawn last: in a wide film they move left when the corner counter is on."""
        mid, room = (690, 1240) if WIDE and self.corner else (W / 2, 1500 if WIDE else 980)
        for text, y, now, size, tone, sub, back, a in self.late:
            if back:
                self.s.pill(mid - room / 2, y - size * .95, room, size * (1.75 if sub else 1.25), (.01, .01, .04), .55 * a, 34)
            self.s.text(text, mid, y, now, tone, a, outline=.08, fit=room)
            if sub:
                self.s.text(sub, mid, y + size * .44, size * .36, WHITE, a, fit=room - 40)
        self.late = []

    def hud(self, pill, text, unit='', colour=GOLD, a=1., live=False):
        """Counter or clock at the top."""
        if self.clean or a <= 0:
            return
        x, m, self.corner = self.s, W / 2 if not WIDE else 1640, True
        x.pill(m - 270, 150 if not WIDE else 60, 540, 214 + (34 if unit else 0), (.01, .01, .04), .55 * a, 40)
        top = 170 if not WIDE else 80
        w = x.width(pill, 36) + (92 if live else 60)
        x.pill(m - w / 2, top, w, 58, (.66, .11, .09), .96 * a)
        if live:
            x.dot(m - w / 2 + 34, top + 29, 9, WHITE, a * (.35 + .65 * (self.t % 1 < .5)))
        x.text(pill, m + (16 if live else 0), top + 42, 36, WHITE, a, outline=0, shadow=False)
        x.digits(text, m, top + 164, min(104, 104 * 480 / max(1, x.width(text, 104))), col(colour)[:3], a)
        if unit:
            x.text(unit, m, top + 212, 36, (.88, .92, 1), a, family='Fira Sans SemiBold', outline=.14, shadow=False, fit=500)

    def tag(self, text, wx, wy, colour=WHITE, k=1., size=46, align='l'):
        """A label on a dark plate, for busy pictures."""
        if self.clean or k <= 0:
            return
        sx, sy = self.px(wx, wy)
        w = self.s.width(text, size) + 36
        x0 = sx if align == 'l' else sx - w if align == 'r' else sx - w / 2
        self.s.pill(x0, sy - size * .72, w, size * 1.36, (.01, .02, .05), .82 * k, 12)
        self.s.text(text, x0 + w / 2, sy + size * .32, size, col(colour)[:3], k, outline=0, shadow=False)

    def done(self):
        if self.late:
            self._headlines()
        self._bake()
        return self.img


# --- timing -------------------------------------------------------------------
class Scene:
    """Narration lines with their measured lengths, and the function that draws them."""

    def __init__(self, name, lines, draw, lengths, lead=.12, tail=.32, title=None):
        self.name, self.lines, self.draw, self.title, self.q, t = name, lines, draw, title, [], lead
        for (_, _, gap), n in zip(lines, lengths):
            self.q.append((t, t + n))
            t += n + gap
        self.total = math.ceil((self.q[-1][1] + tail) * 60) / 60
        self.caps = []
        for (caption, _, _), (a, b) in zip(lines, self.q):
            if not caption:                              # a cut line: ('', None, 0) keeps the numbers of the others
                continue
            parts = caption.split('|')
            weights = [len(p.replace('*', '')) + 3 for p in parts]
            at = a
            for n, (part, w) in enumerate(zip(parts, weights)):
                end = at + (b - a) * w / sum(weights)
                self.caps.append((at - .04, end + .16 if n == len(parts) - 1 else end - .02, part.strip()))
                at = end


def plain(text):
    return ' '.join(text.replace('*', '').replace('|', ' ').split())


def guess(lines):
    """Lengths from the text, good enough to draw before the narration exists."""
    return [max(.6, len(plain(s or c)) / 18.5) if c else 0. for c, s, _ in lines]


def load(path):
    path = Path(path)
    spec = importlib.util.spec_from_file_location('episode_' + path.parent.name.replace('-', '_'), path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def lengths_of(folder):
    file = Path(folder) / 'voice.json'
    return json.loads(file.read_text())['lines'] if file.exists() else None


class Script:
    """Lines with names, so that a long film can be edited without renumbering: rows are (key, caption, spoken or None, pause)."""

    def __init__(self, rows):
        self.lines = [tuple(r[1:]) for r in rows]
        self.at = {r[0]: i for i, r in enumerate(rows)}
        if len(self.at) != len(rows):
            raise ValueError('Two lines share a key')

    def __call__(self, key):
        return self.at[key]


def shot_of(script, shots, i):
    """shots are (first line key, function) in order; returns the function that draws line i and its first line."""
    return [(fn, script(key)) for key, fn in shots if script(key) <= i][-1]
