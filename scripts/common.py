import cairo
import math
from helpers import *
from engine import head as _head, arrow, sun, burst, sparkle, wave

DEEP = (0.16, 0.30, 0.62)
PLUM = (0.58, 0.12, 0.36)
ORANGE = (0.98, 0.62, 0.30)
TEAL = (0.45, 0.80, 0.78)


def playicon(cx, cy):
    return [[(cx - 20, cy - 25), (cx + 25, cy), (cx - 20, cy + 25), (cx - 20, cy - 25)]]


def btn(cx, cy, t0, label, icon, fill, pulse=0.0, w=210, h=140, size=38):
    return [SH([rrect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 28)], t0, pop=True, fill=fill, w=6, pulse=pulse, center=(cx, cy)),
            SH(icon, t0, pop=True, w=6, pulse=pulse, center=(cx, cy)), TX(label, cy + h / 2 + 48, t0 + 0.1, 0.4, size, cx=cx)]


def like_icon(cx, cy):
    return [heart(cx, cy + 8, 1.8)]


def sub_icon(cx, cy):
    return [rrect(cx - 45, cy - 30, cx + 45, cy + 30, 14)] + playicon(cx, cy)


def share_icon(cx, cy):
    return [[(cx - 40, cy + 30), (cx - 40, cy - 5), (cx + 30, cy - 5)], [(cx + 10, cy - 28), (cx + 35, cy - 5), (cx + 10, cy + 18)]]


def comment_icon(cx, cy):
    return [rrect(cx - 45, cy - 35, cx + 45, cy + 25, 14), [(cx - 25, cy + 25), (cx - 35, cy + 50), (cx, cy + 25)]]


def thumbs(cx, cy, s=1.0):
    return [rrect(cx - 40 * s, cy - 10 * s, cx + 40 * s, cy + 60 * s, 14 * s),
            [(cx - 30 * s, cy - 10 * s), (cx - 20 * s, cy - 70 * s), (cx + 2 * s, cy - 72 * s), (cx + 5 * s, cy - 10 * s)],
            rect(cx - 70 * s, cy - 5 * s, cx - 45 * s, cy + 60 * s)]


def endcard_drip(t0, a, b, c):
    return [TX("*Listen.*", 1000, a, 0.45, 110, accent=DEEP),
            TX("*Reflect.*", 1150, b, 0.5, 110, accent=PLUM),
            TX("Grow.", 1300, c, 0.45, 110),
            SH([[(420 + i * 8, 1335 + 6 * math.sin(i * 0.5)) for i in range(31)]], c + 0.45, 0.35, color=PLUM, w=11),
            SH(ear(540, 470), c + 0.85, 0.8),
            TX("I Listen", 760, c + 1.75, 0.9, 126),
            TX("Follow for more reflections", 1560, c + 2.75, 1.0, 46)]


def scn(t0, t1, items, bg, cx=540, cy=960):
    scene(t0, t1, items, zoom=(1.0, 1.02, cx, cy), fade=False, bg=bg)


def T_(s, y, t0, dur, size=60, cx=540, maxw=820, **k):
    return TX(s, y, t0, dur, size, cx=cx, maxw=maxw, **k)


def plantb_s(cx, base, t0):
    return [SH([[(cx - 50, base - 70), (cx + 50, base - 70), (cx + 38, base), (cx - 38, base), (cx - 50, base - 70)]], t0, pop=True, fill=BROWN),
            SH([[(cx, base - 70), (cx, base - 150)]], t0 + 0.2, 0.3, color=GREENT),
            SH([bez((cx, base - 120), (cx - 30, base - 165), (cx - 80, base - 160), (cx - 85, base - 145)) + bez((cx - 85, base - 145), (cx - 60, base - 120), (cx - 30, base - 112), (cx, base - 120))], t0 + 0.5, pop=True, fill=GREEN, color=GREENT),
            SH([bez((cx, base - 140), (cx + 30, base - 185), (cx + 80, base - 180), (cx + 85, base - 165)) + bez((cx + 85, base - 165), (cx + 60, base - 140), (cx + 30, base - 132), (cx, base - 140))], t0 + 0.7, pop=True, fill=GREEN, color=GREENT)]


LOGO_BLUE = (0.10, 0.25, 0.62)
LOGO_INK = (0.08, 0.08, 0.10)  # the logo always sits on the white end card, in every style
LOGO_TEAL = (0.20, 0.62, 0.70)
EAR_BLUE = (0.40, 0.62, 0.90)


def _tw(text, font, size, bold=False):
    c = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4))
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); return c.text_extents(text).x_advance


def logo_eye(cx, cy, t0, s=0.85):
    P = lambda pts: [(cx + (x - cx) * s, cy + (y - cy) * s) for x, y in pts]
    top = bez((cx - 100, cy + 5), (cx - 45, cy - 70), (cx + 50, cy - 70), (cx + 102, cy + 5))
    bot = bez((cx + 102, cy + 5), (cx + 50, cy + 62), (cx - 45, cy + 62), (cx - 100, cy + 5))
    lid = bez((cx - 108, cy - 2), (cx - 45, cy - 80), (cx + 55, cy - 80), (cx + 110, cy - 4))
    shadow = bez((cx - 80, cy - 52), (cx - 20, cy - 98), (cx + 60, cy - 95), (cx + 115, cy - 40))
    lashes = [bez((cx - 92 + k * 20, cy - 32 - k * 9), (cx - 102 + k * 19, cy - 52 - k * 9), (cx - 112 + k * 18, cy - 58 - k * 8), (cx - 120 + k * 17, cy - 55 - k * 7)) for k in range(6)]
    hrt = [(x * 0.35 + cx * 0.65, y * 0.35 + (cy + 4) * 0.65) for x, y in heart(cx, cy + 4, 1.0)]
    return [SH([P(shadow)], t0, 0.4, color=LOGO_TEAL, w=9),
            SH([P(top + bot[1:])], t0 + 0.3, 0.6, fill=(1, 1, 1), color=LOGO_INK, w=5),
            SH([P(lid)], t0 + 0.8, 0.4, color=LOGO_INK, w=11),
            SH([P(l) for l in lashes], t0 + 1.1, 0.5, color=LOGO_INK, w=5),
            SH([P(circ(cx, cy + 2, 44))], t0 + 1.4, pop=True, fill=LOGO_TEAL, color=(0.1, 0.35, 0.45), w=5),
            SH([P(circ(cx, cy + 2, 19))], t0 + 1.6, pop=True, fill=LOGO_INK, color=LOGO_INK, w=3),
            SH([P(hrt)], t0 + 1.8, pop=True, fill=RED, color=RED, w=2),
            SH([P(circ(cx + 16, cy - 14, 7))], t0 + 1.9, pop=True, fill=(1, 1, 1), color=(1, 1, 1), w=2)]


def logo_ear(cx, cy, t0, s=0.7):
    P = lambda pts: [(cx + (x - cx) * s, cy + (y - cy) * s) for x, y in pts]
    b1 = bez((cx - 40, cy + 70), (cx - 110, cy - 10), (cx - 70, cy - 140), (cx + 10, cy - 135))
    b2 = bez((cx + 10, cy - 135), (cx + 95, cy - 130), (cx + 100, cy - 20), (cx + 40, cy + 30))
    b3 = bez((cx + 40, cy + 30), (cx + 10, cy + 60), (cx + 20, cy + 110), (cx - 20, cy + 125))
    b4 = bez((cx - 20, cy + 125), (cx - 45, cy + 130), (cx - 50, cy + 95), (cx - 40, cy + 70))
    inner = bez((cx - 15, cy - 60), (cx + 30, cy - 80), (cx + 45, cy - 20), (cx + 5, cy + 10))
    waves = [arc(cx + 30, cy - 10, r, r * 1.15, -40, 40, 16) for r in (95, 125, 155)]
    return [SH([P(b1 + b2[1:] + b3[1:] + b4[1:])], t0, 0.7, fill=EAR_BLUE, color=LOGO_BLUE, w=6),
            SH([P(inner)], t0 + 0.7, 0.3, color=LOGO_BLUE, w=6),
            SH([P(w_) for w_ in waves], t0 + 1.0, 0.5, color=LOGO_BLUE, w=6)]


def logo_endcard(t0, a, b, c, follow=True):
    """Channel logo: serif I with the eye, 'Listen' with a heart dot, blue ear with
    sound waves, and the script tagline. Tagline words land on the voice cues a, b, c."""
    k = 0.8
    X = lambda x: 540 + (x - 700) * k
    Y = lambda y: 900 + (y - 400) * k
    tf, ts = "Courgette", 57
    w1, w2, w3, sp = _tw("Listen.", tf, ts), _tw("Reflect.", tf, ts), _tw("Grow.", tf, ts), _tw(" ", tf, ts)
    x0 = X(470)
    lf, ls = "DM Serif Display", 173
    lw = _tw("Lısten", lf, ls); lL = _tw("L", lf, ls); li = _tw("ı", lf, ls)
    lx = X(465)
    items = [Glow(X(300), Y(360), 300, a - 0.6, 1.2, color=(0.55, 0.80, 0.90), alpha=0.45),
             Glow(X(1000), Y(300), 260, a - 0.4, 1.2, color=(0.55, 0.80, 0.90), alpha=0.40),
             Glow(X(720), Y(330), 230, a - 0.2, 1.2, color=(0.99, 0.85, 0.45), alpha=0.45),
             TX("Listen.", Y(530), a, 0.45, ts, color=LOGO_BLUE, cx=x0 + w1 / 2, font=tf, bold=False),
             TX("Reflect.", Y(530), b, 0.5, ts, color=LOGO_BLUE, cx=x0 + w1 + sp + w2 / 2, font=tf, bold=False),
             TX("Grow.", Y(530), c, 0.4, ts, color=LOGO_BLUE, cx=x0 + w1 + w2 + 2 * sp + w3 / 2, font=tf, bold=False),
             SH([[(X(470) + i * 13, Y(582) + 3 * math.sin(i * 0.4)) for i in range(15)]], c + 0.4, 0.2, color=GOLD, w=10),
             SH([[(X(470) + 180 + i * 13, Y(582) + 3 * math.sin(i * 0.4)) for i in range(15)]], c + 0.55, 0.2, color=ORANGE, w=9),
             SH([[(X(470) + 360 + i * 12, Y(580) + 2 * math.sin(i * 0.4)) for i in range(15)]], c + 0.7, 0.2, color=RED, w=7),
             # the serif I
             SH([[(X(135), Y(207)), (X(160), Y(200)), (X(430), Y(200)), (X(455), Y(207)), (X(430), Y(215)), (X(160), Y(215)), (X(135), Y(207))]], c + 0.9, 0.3, fill=LOGO_INK, color=LOGO_INK, w=2, pop=True),
             SH([rect(X(205), Y(215), X(250), Y(497))], c + 1.2, 0.3, fill=LOGO_INK, color=LOGO_INK, w=2, pop=True),
             SH([[(X(135), Y(505)), (X(160), Y(497)), (X(430), Y(497)), (X(455), Y(505)), (X(430), Y(512)), (X(160), Y(512)), (X(135), Y(505))]], c + 1.5, 0.3, fill=LOGO_INK, color=LOGO_INK, w=2, pop=True),
             ] + logo_eye(X(300), Y(350), c + 1.8) + [
             TX("Lısten", Y(435), c + 3.7, 1.0, ls, color=LOGO_BLUE, cx=lx + lw / 2, font=lf, bold=False),
             heartp(lx + lL + li / 2, Y(282), 1.3, c + 4.7, fill=RED, color=RED),
             ] + logo_ear(X(1125), Y(352), c + 4.9, s=0.62)
    if follow:
        items.append(TX("Follow for more reflections", 1280, c + 6.2, 1.0, 46, color=LOGO_BLUE, font=tf, bold=False))
    return items



def shift(items, dy, dx=0):
    """Move already-built items (SH/TX, nested lists) by dx, dy."""
    flat = []
    for it in items:
        flat += it if isinstance(it, list) else [it]
    for it in flat:
        if hasattr(it, "paths"):
            it.paths = [[(x + dx, y + dy) for x, y in p] for p in it.paths]
            it.center = (it.center[0] + dx, it.center[1] + dy)
            it.start = (it.start[0] + dx, it.start[1] + dy); it.end = (it.end[0] + dx, it.end[1] + dy)
        elif hasattr(it, "lines"):
            it.lines = [(a + dx, b + dy) + tuple(r) for a, b, *r in it.lines]
            it.y += dy
            it.start = (it.start[0] + dx, it.start[1] + dy); it.end = (it.end[0] + dx, it.end[1] + dy)
        elif hasattr(it, "cy"):
            it.cx += dx; it.cy += dy
    return flat
