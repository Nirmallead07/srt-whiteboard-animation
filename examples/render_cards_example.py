from common import *


def bench(t0):
    # side view bench press, lifter lying, head at left
    out = [SH([rrect(220, 1050, 760, 1090, 12), [(300, 1090), (300, 1200)], [(680, 1090), (680, 1200)]], t0, 0.6, fill=BROWN),
           SH([circ(260, 1010, 38)], t0 + 0.6, pop=True, fill=SKIN),
           SH([[(300, 1030), (560, 1040)], [(560, 1040), (650, 980), (720, 1040)], [(720, 1040), (760, 1040)]], t0 + 0.7, 0.4, color=CARD1, w=14),
           SH([[(360, 1030), (380, 860)], [(440, 1032), (420, 860)]], t0 + 1.0, 0.3, w=8)]
    return out


def barbell(t0, y=850, pop=True):
    return [SH([[(220, y), (580, y)]], t0, pop=pop, w=10),
            SH([rect(230, y - 70, 260, y + 70), rect(540, y - 70, 570, y + 70)], t0, pop=True, fill=GREY, w=6)]


def drops(cx, cy, t0):
    return [SH([bez((cx + i * 40, cy), (cx + i * 40 - 12, cy + 25), (cx + i * 40 - 8, cy + 40), (cx + i * 40, cy + 40)) + bez((cx + i * 40, cy + 40), (cx + i * 40 + 8, cy + 40), (cx + i * 40 + 12, cy + 25), (cx + i * 40, cy))], t0 + i * 0.15, pop=True, fill=CARD1, w=4) for i in range(3)]


def battery(cx, cy, level, t0, fill):
    return [SH([rrect(cx - 60, cy - 110, cx + 60, cy + 110, 14), rect(cx - 25, cy - 130, cx + 25, cy - 110)], t0, pop=True, fill=CREAM),
            SH([rect(cx - 45, cy + 95 - 190 * level, cx + 45, cy + 95)], t0 + 0.3, pop=True, fill=fill, w=4)]


def brain(cx, cy):
    return [bez((cx - 100, cy + 20), (cx - 160, cy - 40), (cx - 110, cy - 120), (cx - 40, cy - 100)) + bez((cx - 40, cy - 100), (cx - 10, cy - 150), (cx + 80, cy - 140), (cx + 100, cy - 90)) +
            bez((cx + 100, cy - 90), (cx + 180, cy - 90), (cx + 180, cy + 10), (cx + 120, cy + 40)) + bez((cx + 120, cy + 40), (cx + 100, cy + 100), (cx - 20, cy + 110), (cx - 60, cy + 70)) +
            bez((cx - 60, cy + 70), (cx - 100, cy + 80), (cx - 120, cy + 40), (cx - 100, cy + 20))]


def shield(cx, cy, t0):
    return SH([[(cx, cy - 70), (cx + 60, cy - 45), (cx + 55, cy + 20), (cx, cy + 70), (cx - 55, cy + 20), (cx - 60, cy - 45), (cx, cy - 70)]], t0, pop=True, fill=TEAL)


def hill(x0, x1, base, top, t0, fill=GREEN):
    return SH([[(x0, base), ((x0 + x1) / 2, top), (x1, base), (x0, base)]], t0, 0.5, fill=fill, color=GREENT)


# 1 Title (0 - 3.8) drip
scn(0, 3.8, [
    T_("The coach who lifted", 760, 1.2, 0.8, 72),
    T_("*nothing*", 900, 2.0, 0.6, 120, accent=PLUM),
    SH([[(370, 950), (710, 950)]], 2.7, 0.4, color=PLUM, w=8),
], "c_drip.jpg")

# 2 Gym (3.8 - 15.5) lace: y300-1570
scn(3.8, 15.5, [
    T_("At the *gym...*", 400, 4.05, 0.6, 62, accent=DEEP),
] + bench(4.7) + barbell(5.9) + [
    T_("my last few reps", 520, 5.4, 1.2, 44, color=GREY),
    T_("8... 9...", 640, 6.8, 1.0, 50, cx=720, color=DEEP),
    T_("10?", 740, 8.0, 0.3, 60, cx=820, color=RED),
] + drops(190, 900, 9.0) + [
    T_("one more push felt *impossible*", 1330, 9.0, 1.4, 48, accent=RED),
] + fig(130, 860, 11.0, r=36, shirt=ORANGE) + [
    T_("my coach", 830, 11.2, 0.5, 34, cx=150, color=ORANGE),
    SH([[(185, 975), (250, 880)], [(195, 990), (290, 885)]], 12.8, 0.4, color=ORANGE, w=7),
    SH(arrow((660, 900), (660, 760), 26), 14.5, 0.3, color=GREENT, w=9),
    T_("and I *lifted it!*", 1440, 14.5, 0.6, 56, accent=GREENT),
], "c_lace.jpg")

# 3 Realised (15.5 - 26.0) torn: x130-940 y330-1590
scn(15.5, 26.0, [
    T_("Later I *realised* something", 440, 15.7, 1.1, 54, accent=PLUM),
    SH([[(200, 800), (870, 800)]], 17.4, 0.3, w=12),
    SH([rect(210, 700, 250, 900), rect(820, 700, 860, 900)], 17.5, pop=True, fill=GREY, w=6),
    SH([bez((440, 900), (470, 850), (520, 845), (540, 840)), bez((540, 900), (570, 850), (620, 845), (640, 840))], 17.8, 0.5, color=ORANGE, w=8),
    SH([[(470, 830), (470, 815)], [(610, 830), (610, 815)]], 19.4, pop=True, color=RED, w=4),
    T_("barely *touching*", 990, 19.5, 1.0, 46, accent=RED),
    tag(540, 1100, "0 kg", 20.6, color=GOLD, size=48),
    T_("The strength was *mine*", 1270, 21.95, 1.0, 58, accent=DEEP),
    T_("He gave me the feeling that *someone was there*", 1410, 23.55, 2.1, 46, accent=PLUM, maxw=760),
], "c_torn.jpg", cx=535)

# 4 Governor (26.0 - 43.0) books: free y90-960 + right x600-1020 y960-1700
scn(26.0, 43.0, [
    T_("Why does that *work?*", 190, 26.25, 0.7, 58, accent=PLUM),
    SH(brain(300, 420), 27.6, pop=True, fill=PINK, color=RED),
    tag(300, 600, "central governor", 28.6, color=TEAL, size=38),
] + battery(620, 420, 0.15, 31.7, RED) + [
    T_("feels empty", 600, 32.0, 0.5, 32, cx=620, maxw=200, color=RED),
] + battery(880, 420, 0.65, 33.3, GREEN) + [
    T_("still has more", 600, 33.6, 0.6, 32, cx=880, maxw=200, color=GREENT),
    shield(220, 790, 35.5),
    T_("just to keep us *safe*", 810, 35.5, 1.0, 44, cx=560, maxw=600, accent=DEEP),
    T_("someone is there", 1080, 37.2, 0.8, 40, cx=810, maxw=400),
    SH(arrow((810, 1110), (810, 1180), 18), 38.2, 0.2, w=5),
    T_("danger feels *smaller*", 1240, 38.6, 1.0, 40, cx=810, maxw=400, accent=DEEP),
    SH(arrow((810, 1270), (810, 1340), 18), 40.6, 0.2, w=5),
    T_("we push *further*", 1400, 40.95, 1.0, 44, cx=810, maxw=400, accent=GREENT),
], "c_books.jpg")

# 5 Bandura (43.0 - 54.5) frame: x130-950 y300-1610
scn(43.0, 54.5, [
    tag(540, 420, "Albert Bandura", 43.3, color=GOLD, size=44),
    T_("*Self-efficacy*", 580, 45.2, 1.0, 76, accent=DEEP),
    bub(540, 760, 560, 110, 47.4, CREAM),
    T_("\"I *can* do this\"", 777, 47.5, 0.9, 50, accent=PLUM),
    SH(arrow((540, 840), (540, 920), 22), 49.4, 0.2, w=6),
    T_("we try *harder*", 990, 49.6, 0.8, 50, accent=GREENT),
    T_("and last *longer*", 1080, 50.6, 0.8, 50, accent=GREENT),
    T_("Support even changes what we *see*", 1300, 52.2, 1.9, 48, accent=PLUM, maxw=740),
    SH([arc(540, 1440, 90, 45, 0, 360, 30), circ(540, 1440, 25)], 53.3, pop=True, fill=CARD1),
], "c_frame.jpg")

# 6 Hill study (54.5 - 62.4) friends: free y80-840
scn(54.5, 62.4, [
    tag(540, 160, "Schnall et al., 2008", 54.8, color=TEAL, size=38),
    hill(80, 500, 700, 330, 55.5),
] + face(150, 650, 26, "sad", 56.0) + [
    T_("alone: *steep*", 790, 56.3, 0.6, 42, cx=290, maxw=420, accent=RED),
    hill(560, 1020, 700, 520, 57.8),
] + face(610, 660, 26, "smile", 58.2) + face(670, 660, 26, "smile", 58.4) + [
    T_("with a friend: *less steep*", 790, 58.6, 1.2, 42, cx=790, maxw=440, accent=GREENT),
], "c_friends.jpg")

# 7 Mid CTA (62.4 - 69.6) gift
scn(62.4, 69.6, [
    T_("Want more reflections like this?", 500, 62.8, 1.8, 52, cx=536, maxw=800),
] + btn(300, 820, 64.6, "Like", like_icon(300, 820), PINK) + btn(536, 820, 65.0, "Subscribe", sub_icon(536, 820), ORANGE, pulse=0.06)
  + btn(772, 820, 65.4, "Share", share_icon(772, 820), CARD1) + [
    T_("Share it with someone who has been your *quiet support*", 1130, 66.2, 2.6, 48, cx=536, maxw=780, accent=PLUM),
], "c_gift.jpg", cx=536)

# 8 Burdens (69.6 - 80.9) sad: x50-700
scn(69.6, 80.9, [
    T_("Life is like that *bar*", 250, 69.85, 0.9, 56, cx=370, maxw=600, accent=DEEP),
    SH([[(130, 330), (610, 330)], rect(140, 290, 165, 370), rect(575, 290, 600, 370)], 70.4, pop=True, fill=GREY, w=7),
    heartp(150, 480, 1.4, 71.4),
    T_("a sick parent", 495, 71.45, 0.6, 42, cx=400, maxw=460),
    SH([rect(120, 560, 180, 640), [(135, 585), (165, 585)], [(135, 610), (165, 610)]], 72.6, pop=True, fill=CREAM, w=5),
    T_("an exam", 615, 72.6, 0.4, 42, cx=400, maxw=460),
    SH([rrect(110, 690, 190, 750, 8), rect(135, 675, 165, 690)], 73.65, pop=True, fill=BROWN, w=5),
    T_("a lost job", 735, 73.7, 0.5, 42, cx=400, maxw=460),
    SH(cloud(150, 850, 110), 74.8, pop=True, fill=GREY, w=5),
    T_("a heavy heart", 860, 74.8, 0.6, 42, cx=400, maxw=460),
    T_("People don't need us to *carry their burden*", 1080, 76.0, 3.0, 48, cx=370, maxw=600, accent=GREY),
    T_("They need to know", 1300, 79.8, 0.4, 52, cx=370, maxw=600),
    T_("*we're there*", 1400, 80.3, 0.4, 72, cx=370, maxw=600, accent=PLUM),
], "c_sad.jpg", cx=370)

# 9 Showing up (80.9 - 89.6) torn
chairs = [rect(200 + k * 120, 1050, 290 + k * 120, 1110) for k in range(3)] + [[(200 + k * 120, 1110), (200 + k * 120, 1170)] for k in range(3)] + [[(200 + k * 120, 1050), (200 + k * 120, 970)] for k in range(3)]
scn(80.9, 89.6, [
    phone(300, 600, 200, 330, 81.2, pop=True),
    SH([rrect(220, 520, 380, 600, 18)], 81.6, pop=True, fill=CARD1, w=4),
    T_("\"I'm with you\"", 640, 82.7, 0.6, 46, cx=680, maxw=420, color=PLUM),
    SH(chairs, 83.7, 0.5, fill=CARD1),
    T_("the hospital waiting room", 1240, 84.1, 1.5, 42, cx=380, maxw=480, color=GREY),
] + plantb_s(790, 1160, 86.5) + [
    T_("showing up at the *funeral*", 1380, 86.55, 1.2, 46, accent=DEEP),
    T_("even if you say *nothing*", 1480, 88.25, 1.1, 46, accent=PLUM),
], "c_torn.jpg", cx=535)

# 10 Bolger (89.6 - 100.6) petal: card x170-905 y460-1475
scn(89.6, 100.6, [
    tag(538, 560, "Bolger et al., 2000", 89.85, color=TEAL, size=38),
    T_("The best support is often *quiet*", 700, 91.2, 2.4, 50, cx=538, maxw=660, accent=PLUM),
    xmk(270, 900, 26, 95.1, w=7),
    T_("doesn't make them feel *weak*", 915, 95.1, 1.6, 40, cx=570, maxw=560, accent=RED),
    T_("lets them believe the strength is *theirs*", 1080, 97.3, 2.2, 44, cx=538, maxw=640, accent=DEEP),
    T_("And it *is.*", 1280, 100.1, 0.4, 62, cx=538, accent=PLUM),
], "c_petal.jpg", cx=538)

# 11 Spotter (100.6 - 106.9) mirror: free y60-940
scn(100.6, 106.9, [
    T_("So be someone's *spotter*", 260, 101.05, 1.1, 62, accent=PLUM, maxw=900),
    SH([bez((230, 520), (240, 470), (300, 460), (330, 470)), bez((370, 520), (380, 470), (440, 460), (470, 470))], 102.7, 0.4, color=ORANGE, w=8),
    T_("Your hands may hold *nothing*", 420, 102.7, 1.4, 48, cx=640, maxw=560, accent=GREY),
    T_("but your presence can *lift everything*", 640, 104.6, 1.9, 56, accent=DEEP, maxw=900),
    heartp(540, 800, 2.2, 106.2),
], "c_mirror.jpg")

# 12 CTA (106.9 - 115.6) frame
scn(106.9, 115.6, [
    T_("Tell me in the *comments:*", 460, 107.1, 1.1, 56, accent=PLUM),
    T_("Who has been a *quiet support* in your life?", 600, 108.8, 1.9, 52, accent=DEEP, maxw=760),
] + btn(540, 900, 109.4, "Comment", comment_icon(540, 900), PINK, pulse=0.07, w=290, h=160) + [
    T_("If this helped...", 1150, 111.25, 0.6, 46, color=GREY),
] + btn(380, 1310, 112.2, "Like", like_icon(380, 1310), CARD1) + btn(700, 1310, 113.1, "Subscribe", sub_icon(700, 1310), ORANGE, pulse=0.06),
    "c_frame.jpg")

TOTAL = 122.5
scn(115.6, TOTAL, endcard_drip(115.6, 115.85, 116.7, 117.7), "c_drip.jpg")
finish(TOTAL, "video.mp4")
