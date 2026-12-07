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
