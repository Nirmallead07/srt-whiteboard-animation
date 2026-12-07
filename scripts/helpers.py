import math
from doodle import *
from engine import head as _head, arrow, cloud

S = []


def scene(t0, t1, items, zoom=(1.0, 1.04, 540, 960), fade=True, bg=None):
    flat = []
    for it in items:
        flat += it if isinstance(it, list) else [it]
    for it in flat:
        it.t0 -= t0
    S.append(dict(t0=t0, t1=t1, items=flat, zoom=zoom, fade=fade, bg=bg))


def ell(cx, cy, rx, ry):
    return arc(cx, cy, rx, ry, 0, 360, 40)


def popify(items, t0):
    for it in items:
        it.t0 = t0
        if isinstance(it, SH):
            it.pop = True; it.nohand = True; it.dur = 0.01
    return items


def fig(cx, top, t0, r=50, mood="smile", look=0, shirt=None, skin=None, ink=None, popped=True, dur=1.0):
    hy = top + r; y0 = top + 2 * r + 8; y1 = y0 + 210
    kw = {} if ink is None else {"color": ink}
    items = [SH([circ(cx, hy, r)], t0, dur * 0.3, fill=skin or SKIN, **kw),
             SH(_head(cx, hy, r, mood, look)[1:], t0 + dur * 0.3, dur * 0.15, w=6, **kw),
             SH([rrect(cx - 0.95 * r, y0, cx + 0.95 * r, y1, 0.6 * r)], t0 + dur * 0.45, dur * 0.25, fill=shirt, **kw),
             SH([[(cx - 0.9 * r, y0 + 50), (cx - 1.6 * r, y0 + 160)], [(cx + 0.9 * r, y0 + 50), (cx + 1.6 * r, y0 + 160)],
                 [(cx - 0.4 * r, y1), (cx - 0.55 * r, y1 + 170)], [(cx + 0.4 * r, y1), (cx + 0.55 * r, y1 + 170)]], t0 + dur * 0.7, dur * 0.3, **kw)]
    return popify(items, t0) if popped else items


def face(cx, cy, r, mood, t0, fill=None, look=0, ink=None):
    kw = {} if ink is None else {"color": ink}
    return [SH([circ(cx, cy, r)], t0, pop=True, fill=fill or SKIN, w=6, **kw), SH(_head(cx, cy, r, mood, look)[1:], t0, pop=True, w=5, **kw)]


def phone(cx, cy, w, h, t0, dur=0.8, pop=False):
    p = [rrect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 40), [(cx - 30, cy - h / 2 + 28), (cx + 30, cy - h / 2 + 28)], circ(cx, cy + h / 2 - 28, 11)]
    return SH(p, t0, pop=True) if pop else SH(p, t0, dur)


def bub(cx, cy, w, h, t0, fill, tail=-1):
    tx = cx + tail * w / 4
    return SH([rrect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, min(h / 2, 30)), [(tx - 14, cy + h / 2), (tx + tail * 16, cy + h / 2 + 24), (tx + 14, cy + h / 2)]], t0, pop=True, fill=fill, w=6, bob=3)


def heartp(cx, cy, s, t0, fill=None, color=None, pulse=0.08):
    return SH([heart(cx, cy, s)], t0, pop=True, fill=fill or PINK, color=color or RED, pulse=pulse)


def ear(cx, cy):
    return [bez((cx - 40, cy + 70), (cx - 110, cy - 10), (cx - 70, cy - 140), (cx + 10, cy - 135)),
            bez((cx + 10, cy - 135), (cx + 95, cy - 130), (cx + 100, cy - 20), (cx + 40, cy + 30)),
            bez((cx + 40, cy + 30), (cx + 10, cy + 60), (cx + 20, cy + 110), (cx - 20, cy + 125)),
            bez((cx - 15, cy - 60), (cx + 30, cy - 80), (cx + 45, cy - 20), (cx + 5, cy + 10))]


def ear_s(cx, cy, s, t0, color=None):
    pts = [[(cx + (x - cx) * s, cy + (y - cy) * s) for x, y in p] for p in ear(cx, cy)]
    return SH(pts, t0, pop=True, **({} if color is None else {"color": color}))


def laptop(cx, cy, t0, fill):
    return [SH([rrect(cx - 90, cy - 70, cx + 90, cy + 40, 10)], t0, pop=True, fill=fill), SH([[(cx - 115, cy + 62), (cx + 115, cy + 62), (cx + 90, cy + 40), (cx - 90, cy + 40), (cx - 115, cy + 62)]], t0, pop=True)]


def house(cx, cy, t0, wall, roof):
    return [SH([rect(cx - 70, cy - 30, cx + 70, cy + 70)], t0, pop=True, fill=wall), SH([[(cx - 90, cy - 25), (cx, cy - 100), (cx + 90, cy - 25), (cx - 90, cy - 25)]], t0, pop=True, fill=roof),
            SH([rect(cx - 15, cy + 20, cx + 15, cy + 70)], t0, pop=True, w=5)]


def endcard(t0, total, a, b, c, acc1, acc2, line):
    return [TX("*Listen.*", 880, a, 0.45, 110, accent=acc1),
            TX("*Reflect.*", 1030, b, 0.5, 110, accent=acc2),
            TX("Grow.", 1180, c, 0.45, 110),
            SH([[(420 + i * 8, 1215 + 6 * math.sin(i * 0.5)) for i in range(31)]], c + 0.45, 0.35, color=line, w=11),
            SH(ear(540, 420), c + 0.85, 0.8),
            TX("I Listen", 690, c + 1.75, 0.9, 126),
            TX("Follow for more reflections", 1440, c + 2.75, 1.0, 46)]


def finish(total, name):
    import sys
    render(S, total, sys.argv[1] if len(sys.argv) > 1 else name)
    print("done")


def check(cx, cy, t0, s=1.0, color=None):
    return SH([[(cx - 25 * s, cy), (cx - 6 * s, cy + 22 * s), (cx + 30 * s, cy - 26 * s)]], t0, pop=True, color=color or (0.2, 0.6, 0.3), w=9)


def sticky(cx, cy, w, h, t0, fill, ang=0):
    a = math.radians(ang)
    pts = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2), (-w / 2, -h / 2)]
    return SH([[(cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)) for x, y in pts]], t0, pop=True, fill=fill, w=6, bob=3)


def star(cx, cy, r, t0, fill=None, color=None, pulse=0.1):
    pts = [(cx + r * (1 if i % 2 == 0 else 0.45) * math.cos(math.radians(-90 + 36 * i)), cy + r * (1 if i % 2 == 0 else 0.45) * math.sin(math.radians(-90 + 36 * i))) for i in range(11)]
    return SH([pts], t0, pop=True, fill=fill or GOLD, color=color or GOLDT, w=5, pulse=pulse)


def xmk(cx, cy, r, t0, color=None, w=9, dur=0.3):
    return SH([[(cx - r, cy - r), (cx + r, cy + r)], [(cx + r, cy - r), (cx - r, cy + r)]], t0, dur, color=color or RED, w=w)


def arr(p, q, t0, dur=0.4, color=None, w=7, h=24):
    return SH(arrow(p, q, h), t0, dur, w=w, **({} if color is None else {"color": color}))


def finish_all(total):
    finish(total, "video.mp4")
