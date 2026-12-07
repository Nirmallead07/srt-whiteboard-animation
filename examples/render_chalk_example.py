from helpers import *
from engine import head as _head

SK = (0.98, 0.86, 0.75)


def clock(cx, cy, r, t0, fill, hands=((0, -0.6), (0.35, -0.5))):
    return [SH([circ(cx, cy, r)], t0, pop=True, fill=fill), SH([[(cx, cy), (cx + hx * r, cy + hy * r)] for hx, hy in hands], t0, pop=True, w=6)]


def btn(cx, cy, t0, label, icon, fill, pulse=0.0, w=230, h=150):
    return [SH([rrect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 30)], t0, pop=True, fill=fill, w=6, pulse=pulse, center=(cx, cy)),
            SH(icon, t0, pop=True, w=6, pulse=pulse, center=(cx, cy)), TX(label, cy + h / 2 + 50, t0 + 0.1, 0.4, 40, cx=cx)]


def playicon(cx, cy):
    return [[(cx - 20, cy - 25), (cx + 25, cy), (cx - 20, cy + 25), (cx - 20, cy - 25)]]


def feedrow(y, t0, kind):
    x0, x1 = 380, 700
    out = [SH([rrect(x0, y - 38, x1, y + 38, 10)], t0, pop=True, fill=CGREY, color=CGREY, w=4)]
    if kind == "reel":
        out.append(SH(playicon(540, y), t0, pop=True, fill=CPINK, color=CPINK, w=4))
    elif kind == "funny":
        out += face(540, y, 30, "smile", t0, fill=CYEL)
    elif kind == "wedding":
        out.append(SH([circ(520, y, 22), circ(555, y, 22)], t0, pop=True, color=CYEL, w=5))
    elif kind == "ad":
        out.append(TX("AD", y + 15, t0, 0.15, 44, color=CORANGE))
    return out


# 1 Title (0 - 5.0)
scene(0, 5.0, [
    TX("Why you can't stop *scrolling*", 760, 1.1, 1.4, 70, accent=CYEL, maxw=1040),
    TX("the slot machine in your pocket", 880, 3.0, 1.4, 48, color=CGREY),
], zoom=(1.0, 1.03, 540, 900))

# 2 Ten p.m. (5.0 - 23.1)
rows = [("reel", 10.65), ("reel", 11.65), ("funny", 12.7), ("wedding", 14.0), ("ad", 15.55), ("reel", 16.65)]
scene(5.0, 23.1, [
] + clock(200, 430, 70, 5.6, CBLUE) + [
    TX("10:00 PM", 570, 5.8, 0.6, 44, cx=200, color=CYEL),
    TX("\"just for a minute...\"", 700, 7.6, 1.6, 42, color=CGREY),
    phone(540, 1090, 380, 660, 6.9, 0.7),
] + sum([feedrow(810 + i * 95, t, k) for i, (k, t) in enumerate(rows)], []) + [
    SH(arrow((780, 1300), (780, 900), 24), 17.3, 0.4, color=CYEL, w=7),
] + clock(880, 430, 70, 19.3, CPINK, hands=((0, -0.6), (-0.3, -0.5))) + [
    TX("10:58 PM", 570, 19.5, 0.6, 44, cx=880, color=CPINK),
    TX("Where did the *hour* go?", 1580, 21.55, 0.95, 62, accent=CPINK),
], zoom=(1.0, 1.04, 540, 1000))

# 3 Skinner (23.1 - 45.95)
scene(23.1, 45.95, [
    TX("B. F. *Skinner,* 1950s", 330, 23.75, 2.4, 66, accent=CYEL),
    SH([rect(380, 560, 700, 860), [(700, 640), (760, 610)], circ(765, 607, 12), rect(480, 800, 600, 860)], 28.9, pop=True, fill=CBLUE),
    TX("?", 780, 29.3, 0.2, 90, cx=540, color=CYEL),
    tag(270, 960, "after 1 try", 30.6, color=CYEL, size=40), tag(800, 960, "after 20 tries", 32.3, color=CORANGE, size=40),
    SH([arc(540, 1060, 80, 40, 200, 520, 30), [(620, 1060), (640, 1035)], [(620, 1060), (600, 1040)]], 34.1, 1.0, color=CGREY, w=6),
    TX("hard to *stop*", 1140, 35.6, 1.0, 46, accent=CPINK),
    TX("*Variable-Ratio Reinforcement*", 1230, 38.75, 2.4, 56, accent=CYEL, maxw=1040),
    SH([rrect(400, 1300, 680, 1520, 24), rect(430, 1340, 650, 1420), [(680, 1380), (740, 1330)], circ(745, 1322, 14)], 42.0, pop=True, fill=CPINK, color=CPINK),
    TX("7  7  7", 1400, 42.2, 0.4, 60, cx=540, color=CYEL),
], zoom=(1.0, 1.04, 540, 1000))

# 4 Your phone is the same (45.95 - 60.5)
scene(45.95, 60.5, [
    phone(330, 1000, 320, 560, 46.4, pop=True),
    SH([arc(330, 820, 40, 40, 30, 330, 20), [(365, 800), (372, 770)], [(365, 800), (340, 790)]], 46.6, 0.6, color=CYEL, w=6),
    TX("?", 1060, 48.0, 0.3, 120, cx=330, color=CYEL),
    SH([rrect(640, 620, 960, 690, 10), rrect(640, 720, 960, 790, 10)], 50.5, pop=True, fill=CGREY, color=CGREY, w=4),
    TX("ordinary", 860, 50.8, 0.5, 40, cx=800, color=CGREY),
    bub(800, 970, 220, 80, 52.2, CBLUE),
    heartp(930, 1080, 1.8, 53.3, fill=CPINK, color=CPINK),
] + face(780, 1190, 55, "smile", 54.8, fill=CYEL) + [
    SH(arrow((540, 1150), (540, 950), 24), 57.6, 0.35, color=CYEL, w=8),
    TX("that *maybe* keeps your thumb moving", 1560, 58.0, 1.8, 54, accent=CYEL),
], zoom=(1.0, 1.04, 540, 1000))

# 5 The twist (60.5 - 74.5)
brain = [bez((440, 700), (380, 640), (430, 560), (500, 580)) + bez((500, 580), (530, 530), (620, 540), (640, 590)) + bez((640, 590), (720, 590), (720, 690), (660, 720)) + bez((660, 720), (640, 780), (520, 790), (480, 750)) + bez((480, 750), (440, 760), (420, 720), (440, 700))]
scene(60.5, 74.5, [
    TX("And here's the *twist*", 330, 61.1, 0.8, 70, accent=CPINK),
    SH(brain, 62.8, pop=True, fill=CPINK, color=CPINK),
    SH([[(560, 600), (545, 650), (575, 690), (560, 740)]], 62.8, pop=True, w=5),
    SH([[(240, 1250), (840, 1250)]], 65.0, pop=True, w=5),
    SH([rect(300, 870, 440, 1250)], 66.0, pop=True, fill=CYEL, color=CYEL),
    TX("expecting", 1320, 66.2, 0.6, 42, cx=370, color=CYEL),
    SH([rect(640, 1060, 780, 1250)], 68.1, pop=True, fill=CBLUE, color=CBLUE),
    TX("receiving", 1320, 68.3, 0.6, 42, cx=710, color=CBLUE),
    TX("chasing the *next one...*", 1480, 70.4, 1.4, 58, accent=CYEL),
    TX("even when it's not fun anymore", 1570, 72.15, 1.6, 44, color=CGREY),
], zoom=(1.0, 1.04, 540, 980))

# 6 Take back control (74.5 - 92.7)
scene(74.5, 92.7, [
    TX("Take back *control*", 330, 75.05, 1.6, 76, accent=CYEL),
    SH([bez((130, 600), (130, 520), (210, 520), (210, 600)), [(115, 600), (225, 600)], circ(170, 615, 10)], 77.8, pop=True, fill=CYEL, color=CYEL),
    xmk(170, 570, 55, 78.1, color=CPINK, w=7),
    TX("turn off extra *notifications*", 590, 77.9, 1.6, 46, cx=600, maxw=760, accent=CYEL),
] + clock(170, 760, 55, 80.7, CBLUE) + [
    TX("set fixed times to check", 760, 80.75, 1.8, 46, cx=600, maxw=760),
    TX("not every few minutes", 825, 82.6, 1.2, 36, cx=600, color=CGREY),
    SH([rrect(100, 950, 250, 1010, 12), [(100, 1010), (100, 1040)], [(250, 1010), (250, 1040)], rrect(110, 920, 160, 950, 10)], 85.5, pop=True, fill=CBLUE),
    TX("phone out of the *bedroom*", 1000, 85.55, 1.4, 46, cx=600, maxw=760, accent=CYEL),
    TX("Before you open an app, ask:", 1180, 88.2, 1.8, 50),
    bub(540, 1340, 780, 120, 90.9, CORANGE),
    TX("\"What am I *looking for?\"*", 1355, 91.0, 1.0, 50, accent=CBLUE),
], zoom=(1.0, 1.04, 540, 960))

# 7a Call to action (92.7 - 102.2)
ic_comment = [rrect(140 - 45, 1180 - 40, 140 + 45, 1180 + 20, 14), [(115, 1200), (105, 1225), (140, 1200)]]
scene(92.7, 102.2, [
    TX("Be *honest...*", 330, 93.25, 0.5, 66, accent=CYEL),
    TX("How many minutes did you *scroll today?*", 460, 94.1, 1.3, 54, accent=CYEL, maxw=1000),
] + clock(540, 700, 90, 94.6, CBLUE) + [
    TX("? min", 870, 94.9, 0.4, 56, color=CPINK),
] + btn(540, 1080, 95.8, "Comment", [rrect(495, 1040, 585, 1100, 14), [(515, 1100), (505, 1125), (540, 1100)]], CPINK, pulse=0.07, w=300, h=170) + [
    TX("Tell me in the *comments!*", 1320, 96.0, 0.8, 56, accent=CPINK),
] + btn(330, 1480, 99.2, "Like", [heart(330, 1490, 2.0)], CBLUE) + btn(750, 1480, 100.3, "Subscribe", [rrect(705, 1450, 795, 1510, 14)] + playicon(750, 1480), CORANGE, pulse=0.06),
    zoom=(1.0, 1.03, 540, 1000))

# 7b You decide (102.2 - 107.6)
scene(102.2, 107.6, [
    TX("Your phone is designed to keep you scrolling.", 640, 102.5, 1.8, 46, maxw=1060),
    TX("You can decide *when to stop.*", 780, 104.7, 1.2, 64, accent=CYEL),
    SH([[(540 + 150 * math.cos(math.radians(22.5 + 45 * k)), 1150 + 150 * math.sin(math.radians(22.5 + 45 * k))) for k in range(9)]], 105.0, pop=True, fill=CPINK, color=CPINK),
    TX("STOP", 1180, 105.2, 0.3, 80),
], zoom=(1.0, 1.03, 540, 960))

TOTAL = 116.0
scene(107.6, TOTAL, endcard(107.6, TOTAL, 107.95, 108.95, 110.3, CBLUE, CPINK, CYEL), zoom=(1.0, 1.03, 540, 960), fade=False)
finish(TOTAL, "video.mp4")
