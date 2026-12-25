"""Draw the entry image: grandpa asleep mid-surprise-party.

Flat vector-style illustration rendered with PIL at 2x, downscaled to
1024x1024 for smooth edges. Output: entry.png beside this file.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor
W = H = 1024
img = Image.new("RGB", (W * S, H * S), "#f7e3c3")
d = ImageDraw.Draw(img, "RGBA")
INK = "#4a2c20"


def X(v):
    return int(round(v * S))


def box(x0, y0, x1, y1):
    return [X(x0), X(y0), X(x1), X(y1)]


def ell(x0, y0, x1, y1, fill, outline=INK, w=4):
    d.ellipse(box(x0, y0, x1, y1), fill=fill, outline=outline, width=X(w) if outline else 1)


def rrect(x0, y0, x1, y1, r, fill, outline=INK, w=4):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=X(r), fill=fill,
                        outline=outline, width=X(w) if outline else 1)


def poly(pts, fill, outline=INK, w=4):
    p = [(X(x), X(y)) for x, y in pts]
    d.polygon(p, fill=fill)
    if outline:
        d.line(p + [p[0]], fill=outline, width=X(w), joint="curve")


def line(pts, fill=INK, w=5):
    d.line([(X(x), X(y)) for x, y in pts], fill=fill, width=X(w), joint="curve")


def circ(cx, cy, r, fill, outline=INK, w=4):
    ell(cx - r, cy - r, cx + r, cy + r, fill, outline, w)


def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/liberation/"):
        p = base + name
        if os.path.exists(p):
            return ImageFont.truetype(p, X(size))
    return ImageFont.load_default()


def text(cx, cy, s, size, fill=INK, bold=True, anchor="mm"):
    d.text((X(cx), X(cy)), s, font=font(size, bold), fill=fill, anchor=anchor)


def party_hat(cx, cy, color, tilt=0, scale=1.0):
    """Cone hat with pompom; cy is the base centre."""
    w, h = 34 * scale, 78 * scale
    dx = tilt * h
    poly([(cx - w, cy), (cx + w, cy), (cx + dx, cy - h)], color)
    # stripes
    for t in (0.35, 0.65):
        y = cy - h * t
        half = w * (1 - t)
        line([(cx + dx * t - half, y), (cx + dx * t + half, y)], "#ffffff", 5 * scale)
    circ(cx + dx, cy - h, 11 * scale, "#ffd166")


def balloon(cx, cy, r, color, string_to=None):
    ell(cx - r * 0.82, cy - r, cx + r * 0.82, cy + r, color)
    ell(cx - r * 0.45, cy - r * 0.72, cx - r * 0.1, cy - r * 0.3, "#ffffffaa", None)
    poly([(cx - 7, cy + r - 2), (cx + 7, cy + r - 2), (cx, cy + r + 12)], color)
    if string_to:
        pts = []
        for i in range(21):
            t = i / 20
            pts.append((cx + (string_to[0] - cx) * t + math.sin(t * 9) * 8 * (1 - t),
                        cy + r + 12 + (string_to[1] - cy - r - 12) * t))
        line(pts, INK, 2.5)


# ---------------------------------------------------------------- room
d.rectangle(box(0, 690, W, H), fill="#c98a5a")
for i in range(6):  # floor boards
    line([(0, 720 + i * 52), (W, 720 + i * 52)], "#b5763f", 3)
ell(190, 760, 834, 985, "#e76f51")          # rug
ell(245, 790, 779, 955, "#f4a261", None)
ell(310, 820, 714, 925, "#e9c46a", None)
circ(512, 262, 30, "#fff3d6")               # wall clock, party o'clock
line([(512, 262), (512, 240)], INK, 5)
line([(512, 262), (528, 270)], INK, 5)

# bunting swags
flag_colors = ["#e63946", "#ffd166", "#2a9d8f", "#4361ee", "#f72585", "#fb8500"]
for (x0, x1, sag) in ((0, 512, 95), (512, 1024, 95)):
    pts = []
    for i in range(41):
        t = i / 40
        pts.append((x0 + (x1 - x0) * t, 18 + sag * 4 * t * (1 - t)))
    line(pts, INK, 3)
    for i in range(9):
        t = (i + 0.5) / 9
        x = x0 + (x1 - x0) * t
        y = 18 + sag * 4 * t * (1 - t)
        poly([(x - 26, y), (x + 26, y), (x, y + 52)], flag_colors[i % 6])

# crooked SURPRISE banner, right corner fallen
poly([(300, 128), (724, 112), (724, 172), (300, 188)], "#4361ee")
poly([(724, 112), (790, 205), (724, 172)], "#4361ee")
text(512, 148, "SURPRISE!", 44, "#ffffff")
circ(312, 140, 6, "#ffd166")
line([(724, 112), (800, 60)], INK, 3)

# balloons
balloon(105, 185, 62, "#e63946", (150, 560))
balloon(185, 130, 52, "#ffd166", (185, 540))
balloon(70, 300, 46, "#2a9d8f", (140, 580))
balloon(920, 175, 62, "#4361ee", (865, 555))
balloon(845, 120, 50, "#f72585", (845, 535))
balloon(960, 295, 44, "#fb8500", (880, 575))

# ---------------------------------------------------------------- family: woman with cake (left)
# legs, tiptoe
line([(215, 640), (200, 770), (185, 800)], "#8d5524", 17)
line([(250, 640), (285, 745), (310, 770)], "#8d5524", 17)
ell(158, 792, 205, 815, "#264653")          # shoes
ell(300, 752, 345, 775, "#264653")
poly([(190, 430), (275, 430), (305, 665), (160, 665)], "#7b2cbf")   # dress
line([(262, 470), (338, 548)], "#f2c29b", 16)                        # arm holding cake
circ(232, 372, 52, "#f2c29b")                                        # head
ell(182, 312, 282, 392, "#3d2314", None)                             # hair cap
circ(232, 305, 24, "#3d2314")                                        # bun
ell(196, 352, 268, 424, "#f2c29b", None)                             # face
party_hat(268, 322, "#ffd166", tilt=0.25, scale=0.85)
circ(214, 378, 5, INK, None)                                         # wide eyes
circ(248, 378, 5, INK, None)
ell(222, 398, 244, 420, "#ffffff")                                   # open mouth, frozen mid-shout
line([(208, 485), (182, 445), (218, 418)], "#f2c29b", 14)            # shushing arm
circ(220, 416, 12, "#f2c29b")
line([(224, 414), (230, 398)], "#f2c29b", 9)                         # finger to lips
# ---------------------------------------------------------------- family: man with popper (right)
line([(790, 640), (775, 775), (760, 805)], "#264653", 20)
line([(830, 640), (870, 740), (900, 758)], "#264653", 20)
ell(732, 798, 782, 820, "#3d2314")
ell(892, 742, 940, 765, "#3d2314")
rrect(752, 428, 868, 655, 34, "#4361ee")                             # shirt
line([(770, 480), (700, 540)], "#c68642", 17)                        # arm with popper
circ(810, 360, 54, "#c68642")                                        # head
ell(758, 300, 862, 368, "#1d1d1d", None)                             # hair
ell(772, 332, 848, 414, "#c68642", None)
ell(778, 382, 842, 432, "#1d1d1d", None)                             # beard
ell(796, 388, 824, 412, "#ffffff")                                   # mouth in beard
circ(792, 362, 5.5, INK, None)
circ(828, 362, 5.5, INK, None)
party_hat(772, 312, "#2a9d8f", tilt=-0.3, scale=0.9)
line([(855, 485), (878, 442), (842, 414)], "#c68642", 14)            # shushing arm
circ(840, 412, 12, "#c68642")
line([(836, 410), (828, 396)], "#c68642", 9)                         # finger to lips
# kids in front
def kid(cx, cy, skin, shirt, hat_color, flip=1):
    line([(cx - 14, cy + 95), (cx - 26 * flip, cy + 165)], skin, 13)
    line([(cx + 16, cy + 95), (cx + 34 * flip, cy + 150)], skin, 13)
    rrect(cx - 42, cy, cx + 42, cy + 105, 22, shirt)
    circ(cx, cy - 38, 40, skin)
    ell(cx - 40, cy - 80, cx + 40, cy - 34, "#3d2314", None)
    ell(cx - 30, cy - 62, cx + 30, cy + 2, skin, None)
    party_hat(cx + 22 * flip, cy - 66, hat_color, tilt=0.35 * flip, scale=0.7)
    circ(cx - 13, cy - 38, 4.5, INK, None)
    circ(cx + 13, cy - 38, 4.5, INK, None)
    ell(cx - 9, cy - 20, cx + 9, cy - 2, "#ffffff")
    line([(cx + 38 * flip, cy + 30), (cx + 14 * flip, cy - 12)], skin, 12)  # shush arm
    line([(cx + 14 * flip, cy - 12), (cx + 10 * flip, cy - 30)], skin, 8)


# ---------------------------------------------------------------- armchair + grandpa (centre)
rrect(352, 318, 672, 745, 70, "#1f7a6d")                             # chair back
rrect(382, 348, 642, 715, 55, "#2a9d8f")
for gx in (440, 512, 584):                                           # tufting buttons
    for gy in (420, 510, 600):
        circ(gx, gy, 7, "#1f7a6d", None)
rrect(322, 540, 420, 745, 42, "#1f7a6d")                             # arms
rrect(604, 540, 702, 745, 42, "#1f7a6d")
rrect(400, 665, 624, 760, 36, "#e9c46a")                             # seat cushion
line([(400, 758), (392, 812)], "#6f4518", 15)                        # chair legs
line([(624, 758), (632, 812)], "#6f4518", 15)

# legs and slippers, stretched out
line([(462, 700), (448, 812)], "#5a4a6a", 34)
line([(562, 700), (580, 812)], "#5a4a6a", 34)
ell(398, 800, 492, 842, "#f4a6c0")                                   # slippers
ell(538, 800, 632, 842, "#f4a6c0")
circ(430, 806, 15, "#ffffff")                                        # pom-poms
circ(600, 806, 15, "#ffffff")

# body: cardigan over a round belly
ell(408, 448, 616, 720, "#9d2c4a")
poly([(472, 452), (552, 452), (512, 590)], "#fff3d6")                # shirt V
for by in (600, 642, 684):
    circ(512, by, 8, "#ffd166")
line([(428, 505), (372, 600)], "#9d2c4a", 36)                        # arms to armrests
line([(596, 505), (652, 600)], "#9d2c4a", 36)
circ(368, 612, 20, "#f2c29b")                                        # hands
circ(656, 612, 20, "#f2c29b")

# cat asleep on the belly, mirroring him
ell(452, 608, 580, 682, "#fb8500")
circ(468, 622, 30, "#fb8500")
poly([(446, 602), (458, 576), (470, 600)], "#fb8500")
poly([(472, 598), (490, 578), (494, 604)], "#fb8500")
d.arc(box(448, 614, 476, 638), 15, 165, fill=INK, width=X(4))        # closed eye
line([(574, 660), (612, 636), (606, 606)], "#fb8500", 13)            # tail curl
for sx in (510, 535, 558):
    line([(sx, 618), (sx - 4, 642)], "#e76f51", 6)                  # stripes
text(540, 592, "z", 30, "#264653")

# head
circ(434, 392, 20, "#f2c29b")                                        # ears
circ(590, 392, 20, "#f2c29b")
circ(512, 384, 82, "#f2c29b")
ell(428, 330, 470, 430, "#f8f9fa", None)                             # side hair puffs
ell(554, 330, 596, 430, "#f8f9fa", None)
ell(478, 318, 548, 352, "#ffd9b8", None)                             # bald shine
party_hat(462, 322, "#e63946", tilt=-0.45, scale=1.0)                # hat slipping sideways
# white eyebrows, closed happy eyes
d.arc(box(452, 372, 496, 404), 180, 340, fill="#f8f9fa", width=X(11))
d.arc(box(528, 372, 572, 404), 200, 360, fill="#f8f9fa", width=X(11))
d.arc(box(456, 386, 492, 414), 15, 165, fill=INK, width=X(5))        # closed eyes
d.arc(box(532, 386, 568, 414), 15, 165, fill=INK, width=X(5))
# glasses askew
d.ellipse(box(450, 378, 498, 422), outline="#264653", width=X(4))
d.ellipse(box(526, 370, 574, 414), outline="#264653", width=X(4))
line([(498, 396), (526, 388)], "#264653", 4)
ell(496, 402, 528, 442, "#e8a87c")                                   # nose
ell(458, 432, 512, 466, "#f8f9fa", None)                             # moustache
ell(512, 432, 566, 466, "#f8f9fa", None)
ell(496, 452, 530, 486, "#7f5539")                                   # open snoring mouth
ell(502, 468, 524, 484, "#e5989b", None)
circ(452, 428, 14, "#f4a6c055", None)                                # rosy cheeks
circ(572, 428, 14, "#f4a6c055", None)

# Zzz drifting up
for (zx, zy, zs) in ((628, 330, 40), (672, 272, 58), (730, 198, 82)):
    text(zx, zy, "Z", zs, "#4361ee")


# ---------------------------------------------------------------- front layer
# cake on tray, held out toward grandpa
ell(318, 548, 478, 572, "#adb5bd")
rrect(338, 500, 458, 552, 10, "#f72585")
rrect(356, 458, 440, 504, 10, "#ffd166")
rrect(372, 422, 424, 462, 9, "#ffffff")
for i, cx in enumerate((384, 398, 412)):
    line([(cx, 422), (cx, 398)], "#4361ee", 6)
    ell(cx - 7, 372, cx + 7, 398, "#ffb703", "#fb8500", 2)
for cx in (355, 380, 405, 430, 448):                                 # icing dots
    circ(cx, 512, 7, "#ffffff", None)

# party popper, streamers frozen mid-burst
poly([(672, 520), (712, 552), (688, 578), (648, 546)], "#e63946")
for ang, col in ((-2.6, "#ffd166"), (-2.2, "#2a9d8f"), (-1.8, "#f72585"), (-3.0, "#4361ee")):
    pts = []
    for i in range(16):
        t = i / 15
        pts.append((672 + math.cos(ang) * 95 * t + math.sin(t * 12) * 9,
                    522 + math.sin(ang) * 95 * t + math.cos(t * 12) * 9))
    line(pts, col, 6)

kid(268, 738, "#8d5524", "#fb8500", "#4361ee", flip=1)
rrect(196, 812, 272, 882, 8, "#2a9d8f")                              # gift box
line([(234, 812), (234, 882)], "#ffd166", 9)
line([(196, 847), (272, 847)], "#ffd166", 9)
kid(758, 738, "#f2c29b", "#e63946", "#ffd166", flip=-1)
line([(748, 730), (706, 738)], "#ffd166", 7)                         # party blower
circ(700, 739, 9, "#f72585")
for (cx, cy, s) in ((150, 268, "shhh…"), (878, 262, "shhh!")):       # whisper bubbles
    ell(cx - 60, cy - 29, cx + 60, cy + 29, "#ffffff")
    text(cx, cy, s, 29, "#264653")

# confetti everywhere, some landed on grandpa
random.seed(80)
for _ in range(130):
    x, y = random.uniform(30, 994), random.uniform(90, 960)
    col = random.choice(flag_colors)
    if random.random() < 0.5:
        circ(x, y, random.uniform(3, 6), col, None)
    else:
        a = random.uniform(0, math.pi)
        line([(x - 8 * math.cos(a), y - 8 * math.sin(a)),
              (x + 8 * math.cos(a), y + 8 * math.sin(a))], col, 5)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.resize((W, H), Image.LANCZOS).save(out, optimize=True)
print(out, os.path.getsize(out))
