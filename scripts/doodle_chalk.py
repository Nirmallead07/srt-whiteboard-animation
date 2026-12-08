import math, random, re, subprocess
import numpy as np
import cairo
from engine import dens, arc, circ, bez, rrect, heart, cloud, zigzag, xmark, rect, head as _head

W, H, FPS = 1080, 1920, 30
FONT = "Comic Relief"
PAPER = (0.988, 0.976, 0.94)
INK = (0.15, 0.15, 0.18)
RED = (0.86, 0.33, 0.33)
BLUE = (0.25, 0.5, 0.85)
GOLD = (0.99, 0.78, 0.25)
GOLDT = (0.80, 0.55, 0.05)
GREEN = (0.45, 0.72, 0.42)
GREENT = (0.25, 0.55, 0.25)
GREY = (0.55, 0.55, 0.6)
SKIN = (0.98, 0.84, 0.70)
HAIR = (0.90, 0.90, 0.92)
PINK = (0.97, 0.62, 0.66)
CARD1 = (0.55, 0.78, 0.95)
CARD2 = (0.98, 0.72, 0.55)
BROWN = (0.76, 0.56, 0.38)
LAV = (0.78, 0.70, 0.95)
CREAM = (0.99, 0.96, 0.88)
AMP = 1.3
OFFSET = 0
CHALK = True
BOARD = (0.16, 0.23, 0.20)
WHITE = (0.95, 0.95, 0.92)
CYEL = (0.99, 0.90, 0.50)
CPINK = (0.98, 0.62, 0.64)
CBLUE = (0.60, 0.80, 0.98)
CGREEN = (0.66, 0.90, 0.66)
CORANGE = (0.99, 0.76, 0.52)
CGREY = (0.70, 0.72, 0.72)
INK = WHITE
BLUE = CBLUE


def ease(p):
    p = min(1, max(0, p)); return p * p * (3 - 2 * p)


def back(p):
    p = min(1, max(0, p)); c = 1.9
    return 1 + (c + 1) * (p - 1) ** 3 + c * (p - 1) ** 2


class SH:
    uid = 0

    def __init__(self, paths, t0, dur=0.5, color=INK, w=8, fill=None, pop=False, pulse=0, bob=0, center=None, alpha=1.0):
        SH.uid += 1
        self.id = SH.uid
        self.paths = [dens(p, 5) for p in paths]
        self.t0, self.dur, self.color, self.w, self.fill = t0, (0.01 if pop else dur), color, w, fill
        self.pop, self.pulse, self.bob, self.alpha = pop, pulse, bob, alpha
        xs = [x for p in self.paths for x, y in p]; ys = [y for p in self.paths for x, y in p]
        self.center = center or ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)
        rnd = random.Random(self.id * 7)
        self.phase = [(rnd.uniform(0, 6), rnd.uniform(0, 6), rnd.uniform(.015, .03)) for _ in self.paths]
        self.start = self.paths[0][0]; self.end = self.paths[-1][-1]
        self.nohand = pop

    def jit(self, frame):
        rnd = random.Random(self.id * 1000 + frame // 4)
        out = []
        for p, (a, b, f) in zip(self.paths, self.phase):
            a2, b2 = a + rnd.uniform(-2, 2), b + rnd.uniform(-2, 2)
            out.append([(x + AMP * math.sin(i * 5 * f + a2), y + AMP * math.sin(i * 5 * f * 1.3 + b2)) for i, (x, y) in enumerate(p)])
        return out

    def draw(self, ctx, t, frame):
        if t < self.t0:
            return None
        prog = 1.0 if self.pop else ease((t - self.t0) / self.dur)
        paths = self.jit(frame)
        ctx.save()
        cx, cy = self.center
        s = 1.0
        if self.pop: s *= back((t - self.t0) / 0.4)
        if self.pulse and t > self.t0 + 0.4: s *= 1 + self.pulse * math.sin((t - self.t0 - 0.4) * 2 * math.pi * 1.0)
        dy = self.bob * math.sin(t * 2.2 + self.id) if self.bob else 0
        ctx.translate(cx, cy + dy); ctx.scale(max(s, 0.01), max(s, 0.01)); ctx.translate(-cx, -cy)
        if self.fill:
            fa = 1.0 if self.pop else ease((t - self.t0 - self.dur * 0.85) / 0.35)
            if fa > 0:
                for p in paths:
                    ctx.save(); ctx.new_path(); ctx.move_to(*p[0])
                    for q in p[1:]: ctx.line_to(*q)
                    ctx.close_path()
                    ctx.set_source_rgba(*self.fill, 0.18 * fa * self.alpha); ctx.fill_preserve(); ctx.clip()
                    xs = [x for x, y in p]; ys = [y for x, y in p]
                    ctx.set_source_rgba(*self.fill, 0.6 * fa * self.alpha); ctx.set_line_width(4); ctx.set_dash([11, 4])
                    span = max(xs) - min(xs); y = min(ys) - span
                    while y < max(ys):
                        ctx.move_to(min(xs), y); ctx.line_to(max(xs), y + span); y += 12
                    ctx.stroke(); ctx.set_dash([]); ctx.restore()
        pen = None
        if self.color is not None:
            total = sum(sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(p, p[1:])) for p in paths) or 1
            tg = total * prog
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            for pw, pa, dash in ((self.w, 0.92, [16, 3]), (self.w * 0.55, 0.55, [7, 4])):
              ctx.set_source_rgba(*self.color, self.alpha * pa); ctx.set_line_width(pw); ctx.set_dash(dash)
              tg = total * prog
              for p in paths:
                  if tg <= 0: break
                  ctx.move_to(*p[0]); pen = p[0]; L = 0
                  for a, b in zip(p, p[1:]):
                      d = math.hypot(b[0] - a[0], b[1] - a[1])
                      if L + d <= tg:
                          ctx.line_to(*b); L += d; pen = b
                      else:
                          f = (tg - L) / d if d else 0
                          pen = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); ctx.line_to(*pen); L = tg; break
                  ctx.stroke(); tg -= L
            ctx.set_dash([])
        ctx.restore()
        if self.pop or prog >= 1:
            return None
        return pen


class TX:
    nohand = False

    def __init__(self, s, y, t0, dur, size=64, color=INK, accent=BLUE, cx=540, maxw=960, lh=1.18, font=None, bold=True):
        self.font = font or FONT; self.wt = cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL
        self.t0, self.dur, self.size, self.y = t0, dur, size, y
        tmp = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4))
        tmp.select_font_face(self.font, cairo.FONT_SLANT_NORMAL, self.wt); tmp.set_font_size(size)
        words = []
        for part in re.split(r"(\*[^*]+\*)", s):
            if not part: continue
            acc = part.startswith("*")
            for w in part.strip("*").split(" "):
                if w: words.append((w, accent if acc else color))
        sp = tmp.text_extents(" ").x_advance
        lines, cur, cw = [], [], 0
        for w, col in words:
            ww = tmp.text_extents(w).x_advance
            if cur and cw + sp + ww > maxw:
                lines.append((cur, cw)); cur, cw = [], 0
            cur.append((w, col, ww)); cw += (sp if len(cur) > 1 else 0) + ww
        if cur: lines.append((cur, cw))
        self.lines = [(cx - lw / 2, y + i * size * lh, lw, ws, sp) for i, (ws, lw) in enumerate(lines)]
        self.total = sum(l[2] for l in self.lines)
        self.start = (self.lines[0][0], self.lines[0][1] - size * 0.3)
        l = self.lines[-1]; self.end = (l[0] + l[2], l[1] - size * 0.3)

    def draw(self, ctx, t, frame):
        if t < self.t0: return None
        p = ease((t - self.t0) / self.dur)
        tg = self.total * p; pen = None
        ctx.save()
        for x0, base, lw, ws, sp in self.lines:
            r = min(lw, max(0, tg))
            if r > 0:
                ctx.rectangle(x0 - 10, base - self.size * 1.1, r + 10 if r < lw else lw + 40, self.size * 1.5)
                pen = (x0 + r, base - self.size * 0.3 + 8 * math.sin(r * 0.09))
            tg -= lw
        ctx.clip()
        wob = math.sin(frame // 4 * 2.1) * 1.0
        ctx.select_font_face(self.font, cairo.FONT_SLANT_NORMAL, self.wt); ctx.set_font_size(self.size)
        for x0, base, lw, ws, sp in self.lines:
            x = x0
            for w, col, ww in ws:
                ctx.move_to(x + wob, base); ctx.text_path(w); ctx.set_source_rgba(*col, 0.92); ctx.fill_preserve()
                ctx.set_source_rgba(*BOARD, 0.4); ctx.set_line_width(2); ctx.set_dash([3, 5]); ctx.stroke(); ctx.set_dash([]); x += ww + sp
        ctx.restore()
        return pen if p < 1 else None


class Glow:
    nohand = True

    def __init__(self, cx, cy, r, t0, dur=1.2, color=GOLD, alpha=0.45):
        self.cx, self.cy, self.r, self.t0, self.dur, self.color, self.alpha = cx, cy, r, t0, dur, color, alpha
        self.start = self.end = (0, 0)

    def draw(self, ctx, t, frame):
        if t < self.t0: return None
        p = ease((t - self.t0) / self.dur)
        rr = self.r * (0.5 + 0.5 * p) * (1 + 0.03 * math.sin(t * 2))
        g = cairo.RadialGradient(self.cx, self.cy, 0, self.cx, self.cy, rr)
        g.add_color_stop_rgba(0, *self.color, self.alpha * p); g.add_color_stop_rgba(1, *self.color, 0)
        ctx.set_source(g); ctx.arc(self.cx, self.cy, rr, 0, 2 * math.pi); ctx.fill()
        return None


# ---------- figures ----------
def person(cx, top, t0, dur, r=62, mood="smile", look=0, shirt=CARD1, elder=True, arms=None, cane=False):
    hy = top + r
    y0 = top + 2 * r + 8
    y1 = y0 + 250
    face = _head(cx, hy, r, mood, look)[1:]
    if elder:
        face += [circ(cx - 0.36 * r + look, hy - 0.12 * r, 0.2 * r), circ(cx + 0.36 * r + look, hy - 0.12 * r, 0.2 * r),
                 [(cx - 0.16 * r + look, hy - 0.12 * r), (cx + 0.16 * r + look, hy - 0.12 * r)]]
    a = dur
    items = [SH([circ(cx, hy, r)], t0, a * 0.25, fill=SKIN)]
    if elder:
        items.append(SH([circ(cx - 0.8 * r, hy - 0.35 * r, 0.32 * r), circ(cx + 0.8 * r, hy - 0.35 * r, 0.32 * r), circ(cx, hy - 0.92 * r, 0.3 * r)],
                        t0 + a * 0.25, a * 0.15, fill=HAIR))
    items.append(SH(face, t0 + a * 0.4, a * 0.15, w=6))
    items.append(SH([rrect(cx - 0.95 * r, y0, cx + 0.95 * r, y1, 0.6 * r)], t0 + a * 0.55, a * 0.2, fill=shirt))
    if arms is None:
        arms = [[(cx - 0.9 * r, y0 + 50), (cx - 1.6 * r, y0 + 190)], [(cx + 0.9 * r, y0 + 50), (cx + 1.6 * r, y0 + 190)]]
    limbs = arms + [[(cx - 0.4 * r, y1), (cx - 0.55 * r, y1 + 200)], [(cx + 0.4 * r, y1), (cx + 0.55 * r, y1 + 200)]]
    if cane:
        limbs += [[(cx + 1.6 * r, y0 + 190), (cx + 1.7 * r, y1 + 200)], arc(cx + 1.45 * r, y0 + 190, 0.25 * r, 0.25 * r, 180, 360, 10)]
    items.append(SH(limbs, t0 + a * 0.75, a * 0.25))
    return items


def tag(cx, cy, text, t0, color=GOLD, size=46):
    tmp = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4))
    tmp.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); tmp.set_font_size(size)
    w = tmp.text_extents(text).x_advance + 50
    return [SH([rrect(cx - w / 2, cy - size * 0.85, cx + w / 2, cy + size * 0.45, 18)], t0, pop=True, fill=color, w=6, bob=4),
            TX(text, cy + size * 0.05, t0 + 0.15, 0.4, size, cx=cx)]


# ---------- render ----------
def loadbg(path):
    from PIL import Image
    im = Image.open(path).convert("RGB").resize((W, H), Image.LANCZOS)
    a = np.array(im)
    img = np.zeros((H, W, 4), np.uint8); img[..., 0] = a[..., 2]; img[..., 1] = a[..., 1]; img[..., 2] = a[..., 0]; img[..., 3] = 255
    s = cairo.ImageSurface.create_for_data(memoryview(np.ascontiguousarray(img)), cairo.FORMAT_ARGB32, W, H)
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(out); c.set_source_surface(s); c.paint()
    return out


def paper():
    rng = np.random.default_rng(3)
    n = np.kron(rng.normal(0, 0.012, (H // 4, W // 4)), np.ones((4, 4)))
    img = np.zeros((H, W, 4), np.uint8)
    for c in range(3):
        img[..., 2 - c] = np.clip(BOARD[c] * 255 + n * 255 * 1.4, 0, 255)
    img[..., 3] = 255
    s = cairo.ImageSurface.create_for_data(memoryview(np.ascontiguousarray(img)), cairo.FORMAT_ARGB32, W, H)
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(out); c.set_source_surface(s); c.paint()
    r = random.Random(5)
    for _ in range(16):
        x, y, rr = r.uniform(0, W), r.uniform(0, H), r.uniform(120, 340)
        g = cairo.RadialGradient(x, y, 0, x, y, rr)
        g.add_color_stop_rgba(0, 1, 1, 1, 0.035); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(g); c.arc(x, y, rr, 0, 2 * math.pi); c.fill()
    return out


def render(S, TOTAL, outname, pencil="chalk.png", FADE=0.35):
    base = paper(); bgs = {}
    pen = cairo.ImageSurface.create_from_png(pencil)
    OFF = (1300, 2350)
    frame_s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    fc, oc = cairo.Context(frame_s), cairo.Context(out)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", outname], stdin=subprocess.PIPE)

    def lerp(a, b, f): return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)

    def hand(items, t):
        items = [i for i in items if not getattr(i, "nohand", False)]
        prev = max((i for i in items if i.t0 + i.dur <= t), key=lambda i: i.t0 + i.dur, default=None)
        nxt = min((i for i in items if i.t0 > t), key=lambda i: i.t0, default=None)
        pe, pt = (prev.end, prev.t0 + prev.dur) if prev else (OFF, -9)
        ne, nt = (nxt.start, nxt.t0) if nxt else (OFF, 999)
        g = nt - pt
        if g <= 1.4: return lerp(pe, ne, ease((t - pt) / g))
        if t - pt < 0.5: return lerp(pe, OFF, ease((t - pt) / 0.5))
        if nt - t < 0.5: return lerp(OFF, ne, ease(1 - (nt - t) / 0.5))
        return OFF

    for fi in range(int(TOTAL * FPS)):
        T = fi / FPS
        sc = next(s for s in S if s["t0"] <= T < s["t1"] or s is S[-1])
        t, dur = T - sc["t0"], sc["t1"] - sc["t0"]
        if sc.get("bg"):
            if sc["bg"] not in bgs: bgs[sc["bg"]] = loadbg(sc["bg"])
            bg = bgs[sc["bg"]]
        else:
            bg = base
        fc.set_source_surface(bg); fc.paint()
        apen = None
        for it in sc["items"]:
            r = it.draw(fc, t, fi)
            if r is not None: apen = r
        hp = apen if apen is not None else hand(sc["items"], t)
        if hp != OFF and not (sc["fade"] and t > dur - FADE):
            fc.set_source_surface(pen, hp[0] - 14, hp[1] - 14); fc.paint()
        z0, z1, cx, cy = sc["zoom"]
        z = z0 + (z1 - z0) * ease(t / dur)
        oc.save(); oc.set_source_surface(bg); oc.paint()
        oc.translate(cx, cy); oc.scale(z, z); oc.translate(-cx, -cy)
        oc.set_source_surface(frame_s); oc.get_source().set_filter(cairo.FILTER_GOOD); oc.paint(); oc.restore()
        if sc["fade"] and t > dur - FADE:
            oc.set_source_surface(bg); oc.paint_with_alpha(ease((t - (dur - FADE)) / FADE))
        if T > TOTAL - 1.0:
            oc.set_source_surface(bg); oc.paint_with_alpha(min(1, (T - (TOTAL - 1.0))))
        out.flush()
        ff.stdin.write(bytes(out.get_data()))
    ff.stdin.close(); ff.wait()
