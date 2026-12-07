import math, random, re
import cairo

W, H = 1080, 1920
BG = (252 / 255, 251 / 255, 248 / 255)
INK = (0.13, 0.13, 0.16)
BLUE = (0.14, 0.43, 0.86)
RED = (0.84, 0.19, 0.19)
YEL = (0.95, 0.72, 0.08)
FONT = "Comic Relief"


# ---------------- geometry ----------------
def dens(pts, step=5):
    out = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        n = max(1, int(L / step))
        for i in range(1, n + 1):
            out.append((a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n))
    return out


def seg(p, q):
    return [p, q]


def poly(pts, closed=False):
    pts = list(pts)
    return pts + [pts[0]] if closed else pts


def rect(x0, y0, x1, y1):
    return poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], True)


def arc(cx, cy, rx, ry, a0, a1, n=48):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def circ(cx, cy, r, start=-90):
    return arc(cx, cy, r, r, start, start + 360, 60)


def bez(p0, p1, p2, p3, n=40):
    out = []
    for i in range(n + 1):
        t = i / n
        a, b, c, d = (1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def rrect(x0, y0, x1, y1, r):
    pts = []
    for cx, cy, a in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        pts += arc(cx, cy, r, r, a, a + 90, 10)
    return pts + [pts[0]]


def heart(cx, cy, s):
    pts = []
    for i in range(61):
        t = 2 * math.pi * i / 60 + math.pi
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((cx + x * s, cy - y * s))
    return pts


def arrow(p, q, h=34):
    a = math.atan2(q[1] - p[1], q[0] - p[0])
    l = (q[0] - h * math.cos(a - 0.5), q[1] - h * math.sin(a - 0.5))
    r = (q[0] - h * math.cos(a + 0.5), q[1] - h * math.sin(a + 0.5))
    return [[p, q], [l, q, r]]


def head(cx, cy, r, mood="calm", look=0):
    P = [circ(cx, cy, r)]
    ex, ey = 0.36 * r, -0.12 * r
    if mood == "calm":
        for s in (-1, 1):
            P.append(arc(cx + s * ex + look, cy + ey, 0.16 * r, 0.1 * r, 20, 160, 10))
        P.append(arc(cx + look, cy + 0.28 * r, 0.28 * r, 0.14 * r, 25, 155, 16))
    else:
        for s in (-1, 1):
            P.append(circ(cx + s * ex + look, cy + ey, 0.06 * r))
        if mood == "smile":
            P.append(arc(cx + look, cy + 0.22 * r, 0.36 * r, 0.24 * r, 15, 165, 16))
        elif mood == "angry":
            for s in (-1, 1):
                P.append([(cx + s * (ex + 0.2 * r) + look, cy - 0.38 * r), (cx + s * 0.1 * r + look, cy - 0.24 * r)])
            P.append(arc(cx + look, cy + 0.48 * r, 0.3 * r, 0.17 * r, 200, 340, 16))
        elif mood == "shock":
            P.append(circ(cx + look, cy + 0.38 * r, 0.12 * r))
        elif mood == "sad":
            P.append(arc(cx + look, cy + 0.5 * r, 0.28 * r, 0.14 * r, 200, 340, 16))
    return P


def standing(cx, top, r=46, mood="calm", look=0, arms=None):
    y0 = top + 2 * r
    y1 = y0 + 215
    P = head(cx, top + r, r, mood, look)
    P.append([(cx, y0), (cx, y1)])
    if arms is None:
        arms = [[(cx, y0 + 40), (cx - 72, y0 + 165)], [(cx, y0 + 40), (cx + 72, y0 + 165)]]
    P += arms
    P += [[(cx, y1), (cx - 55, y1 + 190)], [(cx, y1), (cx + 55, y1 + 190)]]
    return P


def sitting(cx, top, r=58):
    y0 = top + 2 * r
    y1 = y0 + 190
    P = head(cx, top + r, r, "calm")
    P.append([(cx, y0), (cx, y1)])
    P.append(bez((cx, y0 + 45), (cx - 70, y0 + 110), (cx - 110, y1 - 10), (cx - 135, y1 + 22)))
    P.append(bez((cx, y0 + 45), (cx + 70, y0 + 110), (cx + 110, y1 - 10), (cx + 135, y1 + 22)))
    P.append(bez((cx, y1), (cx - 120, y1 - 10), (cx - 200, y1 + 40), (cx - 150, y1 + 70)))
    P.append(bez((cx - 150, y1 + 70), (cx - 60, y1 + 95), (cx + 80, y1 + 80), (cx + 150, y1 + 60)))
    P.append(bez((cx, y1), (cx + 120, y1 - 10), (cx + 200, y1 + 40), (cx + 150, y1 + 70)))
    return P


def cloud(cx, cy, w):
    h = w * 0.42
    x0, x1, yb = cx - w / 2, cx + w / 2, cy + h / 2
    bumps = [(x0 + w * 0.17, yb - h * 0.25, w * 0.17), (x0 + w * 0.42, yb - h * 0.55, w * 0.23),
             (x0 + w * 0.7, yb - h * 0.45, w * 0.2), (x0 + w * 0.88, yb - h * 0.2, w * 0.12)]
    pts = [(x0 + w * 0.05, yb)]
    pts += arc(bumps[0][0], bumps[0][1], bumps[0][2], bumps[0][2], 135, 290, 14)
    pts += arc(bumps[1][0], bumps[1][1], bumps[1][2], bumps[1][2], 205, 330, 14)
    pts += arc(bumps[2][0], bumps[2][1], bumps[2][2], bumps[2][2], 220, 340, 14)
    pts += arc(bumps[3][0], bumps[3][1], bumps[3][2], bumps[3][2], 240, 420, 14)
    pts.append((x0 + w * 0.05, yb))
    return [pts]


def sun(cx, cy, r):
    P = [circ(cx, cy, r)]
    for k in range(8):
        a = math.radians(k * 45)
        P.append([(cx + (r + 18) * math.cos(a), cy + (r + 18) * math.sin(a)), (cx + (r + 52) * math.cos(a), cy + (r + 52) * math.sin(a))])
    return P


def bolt(x, y, s=1):
    return [[(x, y), (x - 30 * s, y + 70 * s), (x + 5 * s, y + 70 * s), (x - 25 * s, y + 150 * s), (x + 45 * s, y + 55 * s), (x + 8 * s, y + 55 * s), (x + 30 * s, y)]]


def house(cx, base, s=1):
    w, h = 190 * s, 150 * s
    return [rect(cx - w / 2, base - h, cx + w / 2, base), [(cx - w / 2 - 25 * s, base - h + 5), (cx, base - h - 115 * s), (cx + w / 2 + 25 * s, base - h + 5)],
            rect(cx - 25 * s, base - 85 * s, cx + 25 * s, base), rect(cx + 40 * s, base - 120 * s, cx + 80 * s, base - 85 * s)]


def car(cx, base, s=1):
    P = [[(cx - 150 * s, base - 30 * s), (cx - 150 * s, base - 85 * s), (cx - 95 * s, base - 95 * s), (cx - 60 * s, base - 150 * s),
          (cx + 55 * s, base - 150 * s), (cx + 95 * s, base - 95 * s), (cx + 150 * s, base - 85 * s), (cx + 150 * s, base - 30 * s), (cx - 150 * s, base - 30 * s)],
         [(cx - 45 * s, base - 140 * s), (cx - 70 * s, base - 98 * s), (cx + 75 * s, base - 98 * s), (cx + 48 * s, base - 140 * s), (cx - 45 * s, base - 140 * s)],
         circ(cx - 85 * s, base - 25 * s, 30 * s), circ(cx + 85 * s, base - 25 * s, 30 * s)]
    return P


def laptop(cx, base, s=1):
    return [rect(cx - 115 * s, base - 170 * s, cx + 115 * s, base - 25 * s), rect(cx - 95 * s, base - 152 * s, cx + 95 * s, base - 43 * s),
            [(cx - 115 * s, base - 25 * s), (cx - 150 * s, base), (cx + 150 * s, base), (cx + 115 * s, base - 25 * s)]]


def spiral(cx, cy, r, turns=2.5):
    n = int(80 * turns)
    return [[(cx + r * i / n * math.cos(2 * math.pi * turns * i / n), cy + r * i / n * math.sin(2 * math.pi * turns * i / n)) for i in range(n + 1)]]


def zigzag(x0, y0, x1, y1, n=6, amp=26):
    a = math.atan2(y1 - y0, x1 - x0)
    nx, ny = -math.sin(a), math.cos(a)
    pts = []
    for i in range(n + 1):
        t = i / n
        o = 0 if i in (0, n) else (amp if i % 2 else -amp)
        pts.append((x0 + (x1 - x0) * t + nx * o, y0 + (y1 - y0) * t + ny * o))
    return pts


def burst(cx, cy, r, n=9):
    pts = []
    for i in range(2 * n + 1):
        a = math.pi * i / n
        rr = r if i % 2 == 0 else r * 0.55
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return [pts]


def wave(x0, x1, y, amp, cycles):
    n = 120
    return [[(x0 + (x1 - x0) * i / n, y + amp * math.sin(2 * math.pi * cycles * i / n)) for i in range(n + 1)]]


def sparkle(cx, cy, r):
    return [[(cx - r, cy), (cx + r, cy)], [(cx, cy - r), (cx, cy + r)]]


def xmark(cx, cy, r):
    return [[(cx - r, cy - r), (cx + r, cy + r)], [(cx + r, cy - r), (cx - r, cy + r)]]


# ---------------- items ----------------
def ease(p):
    p = min(1, max(0, p))
    return p * p * (3 - 2 * p) * 0.35 + p * 0.65


class Strokes:
    def __init__(self, paths, t0, dur, color=INK, width=8, jitter=1.6):
        self.t0, self.dur, self.color, self.width = t0, dur, color, width
        rnd = random.Random(int(t0 * 1000) + len(paths))
        self.paths = []
        for p in paths:
            d = dens(p, 5)
            ph1, ph2, f = rnd.uniform(0, 6), rnd.uniform(0, 6), rnd.uniform(0.012, 0.025)
            j = []
            s = 0
            for i, (x, y) in enumerate(d):
                if i:
                    s += math.hypot(x - d[i - 1][0], y - d[i - 1][1])
                j.append((x + jitter * math.sin(s * f + ph1), y + jitter * math.sin(s * f * 1.3 + ph2)))
            self.paths.append(j)
        self.lens = []
        for p in self.paths:
            c = [0]
            for a, b in zip(p, p[1:]):
                c.append(c[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
            self.lens.append(c)
        self.total = sum(c[-1] for c in self.lens) or 1
        self.start = self.paths[0][0]
        self.end = self.paths[-1][-1]

    def draw(self, ctx, p):
        ctx.set_source_rgb(*self.color)
        ctx.set_line_width(self.width)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        target = self.total * p
        pen = self.start
        for path, c in zip(self.paths, self.lens):
            if target <= 0:
                break
            ctx.move_to(*path[0])
            pen = path[0]
            for i in range(1, len(path)):
                if c[i] <= target:
                    ctx.line_to(*path[i]); pen = path[i]
                else:
                    seglen = c[i] - c[i - 1]
                    f = (target - c[i - 1]) / seglen if seglen else 0
                    pen = (path[i - 1][0] + (path[i][0] - path[i - 1][0]) * f, path[i - 1][1] + (path[i][1] - path[i - 1][1]) * f)
                    ctx.line_to(*pen)
                    break
            if len(path) == 1 or c[-1] == 0:
                ctx.line_to(path[0][0] + 0.1, path[0][1])
            ctx.stroke()
            target -= c[-1]
        return pen


class Text:
    def __init__(self, s, y, t0, dur, size=64, color=INK, accent=BLUE, cx=540, maxw=960, lh=1.18):
        self.t0, self.dur = t0, dur
        tmp = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4))
        tmp.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        tmp.set_font_size(size)
        words = []
        for part in re.split(r"(\*[^*]+\*)", s):
            if not part:
                continue
            acc = part.startswith("*")
            for w in part.strip("*").split(" "):
                if w:
                    words.append((w, accent if acc else color))
        space = tmp.text_extents(" ").x_advance
        lines, cur, curw = [], [], 0
        for w, col in words:
            ww = tmp.text_extents(w).x_advance
            if cur and curw + space + ww > maxw:
                lines.append((cur, curw)); cur, curw = [], 0
            cur.append((w, col, ww)); curw += (space if len(cur) > 1 else 0) + ww
        if cur:
            lines.append((cur, curw))
        self.lines = []
        asc = size * 0.78
        for i, (ws, lw) in enumerate(lines):
            x0 = cx - lw / 2
            base = y + i * size * lh
            self.lines.append((x0, base, lw, ws, space))
        self.size, self.asc = size, asc
        self.start = (self.lines[0][0], self.lines[0][1] - size * 0.3)
        l = self.lines[-1]
        self.end = (l[0] + l[2], l[1] - size * 0.3)
        self.total = sum(l[2] for l in self.lines)

    def _paint(self, ctx):
        ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(self.size)
        for x0, base, lw, ws, space in self.lines:
            x = x0
            for w, col, ww in ws:
                ctx.set_source_rgb(*col)
                ctx.move_to(x, base)
                ctx.show_text(w)
                x += ww + space

    def draw(self, ctx, p):
        target = self.total * p
        pen = self.start
        ctx.save()
        for x0, base, lw, ws, space in self.lines:
            r = min(lw, max(0, target))
            if r > 0:
                ctx.rectangle(x0 - 10, base - self.size * 1.1, r + 10 if r < lw else lw + 40, self.size * 1.5)
                pen = (x0 + r, base - self.size * 0.3 + 10 * math.sin(r * 0.09))
            target -= lw
        ctx.clip()
        self._paint(ctx)
        ctx.restore()
        return pen
