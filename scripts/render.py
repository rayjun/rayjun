"""Regenerate the profile artwork with Python 3 and Pillow."""

from pathlib import Path

from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parents[1] / "assets"
OUT.mkdir(exist_ok=True)
B, W = 0, 255
alphabet = {
    "A": "0e11111f111111",
    "B": "1e11111e11111e",
    "C": "0f10101010100f",
    "D": "1e11111111111e",
    "E": "1f10101e10101f",
    "F": "1f10101e101010",
    "G": "0f10101311110f",
    "H": "1111111f111111",
    "I": "0e04040404040e",
    "J": "0702020212120c",
    "K": "11121418141211",
    "L": "1010101010101f",
    "M": "111b1515111111",
    "N": "11191515131111",
    "O": "0e11111111110e",
    "P": "1e11111e101010",
    "Q": "0e11111115120d",
    "R": "1e11111e141211",
    "S": "0f10100e01011e",
    "T": "1f040404040404",
    "U": "1111111111110e",
    "V": "11111111110a04",
    "W": "1111111515150a",
    "X": "11110a040a1111",
    "Y": "11110a04040404",
    "Z": "1f01020408101f",
    "'": "04040800000000",
    ",": "00000000000408",
    "+": "0004041f040400",
    "/": "01010204081010",
    ">": "00100804081000",
    "!": "04040404040004",
    ".": "00000000000004",
    "-": "0000001f000000",
    " ": "00000000000000",
}


def label(x, y, s, c, k=1, bold=0):
    for ch in s:
        for j, row in enumerate(bytes.fromhex(alphabet[ch])):
            for i in range(5):
                if row & (16 >> i):
                    box(
                        x + i * k,
                        y + j * k,
                        x + i * k + k - 1 + bold,
                        y + j * k + k - 1,
                        c,
                    )
        x += 6 * k + bold


def box(x, y, r, b, c):
    d.rectangle((x, y, r, b), fill=c)


def line(points, c, w=1):
    d.line(points, fill=c, width=w, joint="curve")


def poly(points, c):
    d.polygon(points, fill=c)


def disk(x, y, r, c):
    d.ellipse((x - r, y - r, x + r, y + r), fill=c)


def star(x, y, n, c):
    line([(x - n, y), (x + n, y)], c)
    line([(x, y - n), (x, y + n)], c)
    if n > 2:
        box(x - 1, y - 1, x + 1, y + 1, c)


alphabet.update(
    dict(
        zip(
            "0123456789:",
            "0e11131519110e 040c040404040e 0e11010204081f 1e01010e01011e 02060a121f0202 1f10101e01011e 0e10101e11110e 1f010204080808 0e11110e11110e 0e11110f01010e 00040000000400".split(),
        )
    )
)


def page(h, bg=W, w=480):
    global d
    im = Image.new("L", (w, h), bg)
    d = ImageDraw.Draw(im)
    return im


def dots(x, y, r, b, step=2):
    for j in range(y, b + 1):
        for i in range(x, r + 1):
            if (i + j) % step == 0:
                d.point((i, j), B)


def arrow(x, y, c):
    line([(x, y + 10), (x + 10, y)], c, 2)
    box(x + 2, y, x + 11, y + 1, c)
    box(x + 10, y, x + 11, y + 9, c)


# Indexed colors sampled from the GitHub avatar.
SKY, BLUE, INDIGO, LIGHT, GOLD, CLEAR, HAZE, EDGE = range(1, 9)
COLORS = {
    B: (0, 0, 0),
    W: (255, 255, 255),
    SKY: (255, 227, 117),
    BLUE: (36, 24, 229),
    INDIGO: (56, 47, 206),
    LIGHT: (60, 50, 254),
    GOLD: (255, 219, 42),
    HAZE: (255, 240, 179),
    EDGE: (166, 137, 62),
}


def portrait(t):
    im = page(150, W, 181)
    # Backrest, neck and outstretched arms
    poly([(28, 100), (40, 96), (66, 149), (50, 149)], B)
    line([(34, 104), (54, 146)], W, 1)
    line([(82, 104), (96, 130), (114, 142), (130, 149)], B, 6)
    line([(98, 131), (122, 117), (180, 111)], B, 6)
    line([(104, 136), (180, 125)], B, 5)

    # Double-ring watch
    box(140, 106, 150, 123, B)
    box(142, 107, 148, 121, GOLD)
    for r, c in [(8, B), (7, GOLD), (5, W), (4, B)]:
        disk(145, 115, r, c)
    line([(145, 112), (145, 115), (148, 116)], W)
    # The asymmetric outline and profile follow the user's avatar.
    contour = [
        (25, 73),
        (25, 51),
        (29, 42),
        (43, 26),
        (56, 19),
        (74, 15),
        (87, 16),
        (101, 20),
        (113, 28),
        (122, 39),
        (127, 56),
        (128, 73),
        (124, 84),
        (114, 96),
        (101, 104),
        (85, 110),
        (69, 109),
        (54, 105),
        (41, 96),
        (32, 86),
        (25, 73),
    ]
    poly(contour, W)
    line(contour, B, 3)
    for x in [104, 115]:
        disk(x, 62, 3, B)
    line([(95, 89), (125, 87), (131, 87), (144, 94), (151, 94)], B, 5)
    poly([(142, 80), (156, 79), (156, 91), (153, 96), (145, 96)], B)
    box(144, 81, 153, 81, W)
    # Headband and ear cushion
    poly([(45, 53), (49, 32), (54, 19), (60, 15), (68, 15), (65, 52)], B)
    poly([(50, 48), (54, 31), (59, 20), (64, 19), (61, 49)], INDIGO)
    line([(53, 42), (56, 30), (60, 21)], LIGHT, 2)
    disk(59, 65, 23, B)
    disk(59, 65, 19, INDIGO)
    disk(61, 67, 16, BLUE)
    line([(43, 62), (46, 55), (53, 50), (60, 49)], LIGHT, 2)
    line([(49, 74), (55, 79), (66, 79), (72, 74)], INDIGO, 2)
    d.arc((47, 53, 71, 77), 130, 290, fill=LIGHT, width=2)
    d.arc((47, 53, 71, 77), 310, 105, fill=INDIGO, width=2)
    for x in (55, 59, 63):
        line([(x, 62), (x, 68)], INDIGO)
    # Pipe smoke
    from math import sin, tau

    pts = [
        (149 + round((2 + i / 11) * sin(i / 4 - t * tau / 24)), 72 - i)
        for i in range(36 + round(3 * sin(t * tau / 24)))
    ]
    line(pts[:25], B, 2)
    line(pts[26:31], B)
    line(pts[33:], B)
    # Headphone hinge, rim screws and cable.
    for x, y in [(43, 52), (76, 54), (45, 79), (73, 79)]:
        disk(x, y, 1, W)
    line([(52, 86), (52, 100), (62, 113), (63, 139), (68, 149)], B)
    for x in range(141, 151, 3):
        box(x, 105, x, 107, B)
    return im


def frame(x, y, r, b, c=B):
    d.rectangle((x, y, r, b), outline=c)


def small(x, y, s, c=B):
    for ch in s:
        for j, row in enumerate(bytes.fromhex(alphabet[ch])):
            for i in range(5):
                if row & (16 >> i):
                    box(
                        x + round(i * 1.4),
                        y + round(j * 10 / 7),
                        x + round((i + 1) * 1.4) - 1,
                        y + round((j + 1) * 10 / 7) - 1,
                        c,
                    )
        x += 9


def hero(t):
    from random import Random

    from math import sin, tau

    phase = tau * t / 48
    rng = Random(18)
    person = portrait(t)
    im = page(166, SKY, 800)
    # Panoramic skyline and a bank of clouds beyond the desk.
    for x, y, w in [
        (12, 42, 68),
        (180, 56, 61),
        (172, 32, 50),
        (288, 49, 60),
        (319, 40, 30),
        (503, 31, 56),
        (671, 40, 90),
        (714, 30, 56),
        (236, 112, 45),
    ]:
        x += round(6 * sin(phase + y))
        for a, b in [(0, 0), (7, -3), (19, -6)]:
            if w > 2 * a:
                line([(x + a, y + b), (x + w - a, y + b)], B)
    disk(608, 34, 20, B)
    disk(608, 34, 19, W)
    for j in range(34, 54, 3):
        k = int((19**2 - (j - 34) ** 2) ** 0.5)
        line([(608 - k, j), (608 + k, j)], B)
    # Distant buildings in the sunlight, behind the inked rooftops.
    far = Random(77)
    for x in range(-10, 800, 19):
        y = far.randrange(62, 95)
        box(x, y, x + 17, 122, HAZE)
        line([(x, y + 40), (x, y), (x + 17, y)], EDGE)
        if x % 3 == 0:
            box(x + 4, y - 4, x + 12, y, HAZE)
            line([(x + 4, y), (x + 4, y - 4), (x + 12, y - 4)], EDGE)
        for j in range(y + 5, 102, 6):
            for a in range(x + 4, x + 16, 5):
                if far.random() < 0.45:
                    box(a, j, a + 1, j + 1, EDGE)
    # A small flock glides above the roofs.
    for i, (x, y) in enumerate([(382, 35), (398, 27), (413, 32), (660, 45), (673, 50)]):
        x += round(11 * sin(phase))
        y += round(3 * sin(phase * 2 + i))
        wing = round(2 * sin(phase * 5 + i))
        line(
            [
                (x - 5, y + wing),
                (x - 2, y - 1),
                (x, y + 1),
                (x + 2, y - 1),
                (x + 5, y + wing),
            ],
            B,
        )
    for i in range(2):
        x = -18 + i * 16
        while x < 800:
            w = rng.randint(11, 28)
            y = rng.randint(78, 115) + i * 26 + max(0, 25 - abs(222 - x) // 3)
            if y < 163:
                box(x, y, x + w, 165, W)
                frame(x, y, x + w, 165)
                if rng.random() < 0.58:
                    frame(x + 3, y - 4, x + w - 4, y)
                    line([(x + 6, y - 4), (x + 6, y - 13)], B)
                if i:
                    dots(x, y, x + 4, 165)
                for a in range(x + 6, x + w - 2, 5):
                    for b in range(y + 4, 160, 6):
                        if rng.random() < 0.48:
                            box(a, b, a + 1, b + 2, B)
            x += w + 2
    # Roof antenna and diagonal stays.
    for x, y in [(478, 38), (720, 48)]:
        line([(x - 7, 114), (x, y), (x + 7, 114)], B)
        for j in range(5):
            k = 2 + j
            line(
                [
                    (x - k, y + 13 + j * 9),
                    (x + k, y + 22 + j * 9),
                    (x - k, y + 22 + j * 9),
                ],
                B,
            )
        line([(x - 6, y + 12), (x + 6, y + 12)], B)
        if t % 24 < 12:
            disk(x, y - 3, 1, B)
    for x, y in [
        (36, 66),
        (151, 22),
        (352, 18),
        (568, 52),
        (653, 20),
        (775, 60),
    ]:
        star(x, y, 2 + (t // 6 + x) % 2, B)
    # Keep a clean contour around the foreground figure.
    from PIL import ImageChops, ImageFilter

    mask = ImageChops.invert(person).filter(ImageFilter.MaxFilter(7))
    ImageDraw.floodfill(mask, (91, 51), 255)
    # Blend the outer silhouette into the sky while preserving the white face.
    exterior = person.copy()
    ImageDraw.floodfill(exterior, (0, 0), SKY)
    sky = im.crop((14, 16, 195, 166)).point(lambda v: 255 if v == SKY else 0)
    person.paste(exterior, (0, 0), sky)
    im.paste(person, (14, 16), mask)
    # Draw the workstation separately to keep it aligned with the hands.
    desk = page(166, CLEAR, 800)
    t %= 24
    # Desk edge, drawers, keyboard, cable.
    box(518, 138, 799, 165, W)
    frame(518, 138, 799, 144)
    dots(519, 141, 798, 143)
    box(528, 145, 534, 165, B)
    frame(704, 145, 783, 165)
    box(732, 150, 753, 152, B)
    line([(553, 137), (558, 132), (611, 132), (615, 137), (553, 137)], B, 2)
    for x in range(560, 610, 5):
        box(x, 130, x + 3, 132, B)
    line([(536, 127), (550, 125), (564, 129)], B, 4)
    line([(536, 141), (555, 137), (570, 135)], B, 3)
    line([(694, 105), (715, 112), (722, 136), (737, 138)], B, 2)
    # Vented CRT with scrolling terminal, drive slots and status LEDs.
    box(585, 60, 701, 119, W)
    frame(585, 60, 701, 119)
    frame(587, 62, 699, 117)
    box(592, 66, 673, 110, B)
    frame(594, 68, 671, 108, W)
    label(599, 73, ">", W)
    if t < 14:
        box(607, 74, 611, 79, W)
    for j in range(5):
        x = 599 + 4 * (j % 2)
        y = 85 + j * 4
        for w in (9, 17, 6, 12):
            if x < 630 or j < 3 or t > j * 3:
                box(x, y, x + w - 1, y, W)
            x += w + 3
    for y in range(67, 96, 3):
        box(679, y, 694, y, B)
    disk(687, 103, 5, B)
    line([(687, 103), (689, 100)], W)
    box(657, 113, 669, 114, B)
    box(614, 120, 672, 123, B)
    box(603, 124, 688, 137, W)
    frame(603, 124, 688, 137)
    box(621, 129, 657, 131, B)
    for x in (666, 670, 674, 678):
        box(x, 129, x + 1, 132, B)
    # Succulent and coffee mug
    for a, b in [(-15, -14), (-8, -24), (2, -29), (14, -21), (17, -12)]:
        poly(
            [(757, 114), (757 + a, 114 + b), (761 + a // 2, 114 + b // 2), (762, 114)],
            B,
        )
    box(746, 113, 772, 117, B)
    box(748, 118, 770, 137, W)
    frame(748, 118, 770, 137)
    dots(749, 119, 755, 136)
    frame(727, 123, 734, 132)
    box(711, 119, 728, 137, W)
    frame(711, 119, 728, 137)
    box(713, 121, 726, 122, B)
    label(717, 126, "+", B)
    frame(518, 138, 799, 165)
    desk = desk.crop((518, 0, 800, 166))
    im.paste(desk, (172, 0), desk.point(lambda v: 0 if v == CLEAR else 255))
    ImageDraw.Draw(im).line((0, 165, 799, 165), fill=B)
    im.putpalette([channel for i in range(256) for channel in COLORS.get(i, (0, 0, 0))])
    return im


def nav(name, caption):
    im = page(32, B, 400)
    if name == "blog":
        frame(22, 9, 32, 22, W)
        for y in (12, 15, 18):
            box(24, y, 30, y, W)
    else:
        line([(21, 21), (21, 10), (27, 10), (29, 12), (36, 12), (36, 21), (21, 21)], W)
    small(50, 11, caption, W)
    arrow(365, 10, W)
    if name == "blog":
        box(399, 9, 399, 22, 150)
    return im


def icon(n, t):
    from math import sin, cos, tau

    phase = t * tau / 24
    if n == 2:
        # A pocket robot with a blinking visor.
        line([(26, 12), (26, 7)], B, 2)
        disk(26, 7, 3, B)
        disk(26, 7, 2, SKY)
        box(11, 18, 40, 25, B)
        box(13, 14, 38, 29, B)
        box(15, 12, 36, 31, B)
        box(15, 15, 36, 28, W)
        box(17, 14, 34, 29, W)
        box(17, 17, 34, 25, B)
        dx = 1 if 11 <= t <= 16 else 0
        for x in (20 + dx, 29 + dx):
            box(x, 21 if t in (5, 6) else 19, x + 2, 22, SKY)
        box(23, 27, 28, 27, BLUE)
        for x in (13, 37):
            box(x, 20, x + 1, 23, BLUE)
    elif n == 3:
        # Project the four equatorial vertices of a rotating crystal.
        pts = [
            (
                round(26 + 10 * cos(phase + i * tau / 4)),
                round(20 + 4 * sin(phase + i * tau / 4)),
            )
            for i in range(4)
        ]
        for i in sorted(range(4), key=lambda j: pts[j][1] + pts[(j + 1) % 4][1]):
            a, b = pts[i], pts[(i + 1) % 4]
            poly([(26, 6), a, b], BLUE if a[0] + b[0] < 52 else B)
            poly(
                [(26, 35), (a[0], a[1] + 3), (b[0], b[1] + 3)],
                INDIGO if a[0] + b[0] > 52 else B,
            )
        front = max(pts, key=lambda p: p[1])
        line([(26, 9), front], W)
        star(39, 11, 1 + int(t % 12 < 4), BLUE)
    elif n == 4:
        # Stacked execution layers, with a moving indicator.
        for i in range(3):
            y = 26 - i * 6 - round(i * (1 - cos(phase)))
            poly(
                [(12, y), (26, y - 7), (40, y), (40, y + 3), (26, y + 10), (12, y + 3)],
                B,
            )
            poly([(14, y), (26, y - 5), (38, y), (26, y + 6)], SKY if i == 2 else W)
            if i == 2:
                poly([(22, y), (26, y - 2), (30, y), (26, y + 2)], B)
            box(32, y + 5, 33, y + 6, BLUE if t // 8 == i else W)
    elif n == 5:
        for i in range(9):
            h = round(
                2 + (11 - abs(4 - i) * 2) * (0.56 + 0.44 * sin(phase * 2 + i * 1.4))
            )
            box(13 + 3 * i, 21 - h, 14 + 3 * i, 21 + h, BLUE if 2 <= i <= 5 else B)
    else:
        frame(11, 10, 40, 31)
        box(12, 11, 39, 13, B)
        box(14, 12, 15, 12, SKY)
        line([(20, 34), (31, 34)], B, 2)
        pts = [(13, 23), (18, 23), (21, 18), (25, 28), (29, 16), (32, 23), (38, 23)]
        line(pts, BLUE, 2)
        x = 13 + t % 24
        for a, b in zip(pts, pts[1:]):
            if a[0] <= x < b[0]:
                y = round(a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]))
                disk(x, y, 2, B)
                disk(x, y, 1, SKY)


def badge(right, top, text):
    x = right - 6 * len(text) - 14
    frame(x + 1, top, right - 1, top + 14, 88)
    frame(x, top + 1, right, top + 13, 88)
    box(x + 1, top + 1, right - 1, top + 13, W)
    label(x + 8, top + 4, text, 40)


def typeset(im, x, y, text, height, ink, bold=False):
    # Set the glyphs directly at export resolution, with uniform stem widths.
    from PIL import ImageFilter

    glyphs = page(9, B, len(text) * 6 + 2)
    label(1, 1, text, W)
    scale = height * 3 / 7
    mask = glyphs.resize(
        (round(glyphs.width * scale), round(9 * scale)), Image.Resampling.NEAREST
    )
    if bold:
        mask = mask.filter(ImageFilter.MaxFilter(3))
    im.paste(ink, (3 * x - round(scale), 3 * y - round(scale)), mask)


def project(icon_id, name, desc, tag, mobile, last, t):
    width, height = (320, 44) if mobile else (800, 42)
    im = page(height, W, width)
    icon(icon_id, t)
    badge(267 if mobile else 732, 6 if mobile else 14, tag)
    arrow(width - 33, 15, B)
    if not last:
        for x in range(16, width - 15, 5):
            d.point((x, height - 1), 175)
    else:
        # Split hairline and a small four-point sparkle.
        mid = width // 2
        line([(16, height - 2), (mid - 10, height - 2)], B)
        line([(mid + 10, height - 2), (width - 17, height - 2)], B)
        im2 = page(height + 7, W, width)
        im2.paste(im)
        star(mid, height - 2, 4, B)
        im = im2
    im = im.resize((im.width * 3, im.height * 3), Image.Resampling.NEAREST)
    if mobile:
        typeset(im, 49, 8, name, 10, B, True)
        typeset(im, 49, 26, desc, 8, 56)
    else:
        typeset(im, 60, 15, name, 12, B, True)
        typeset(im, 259, 16, desc, 10, 64)
    palette = [channel for i in range(256) for channel in COLORS.get(i, (i, i, i))]
    im.putpalette(palette)
    return im


def section():
    im = page(35, W, 800)
    small(19, 16, "PROJECTS")
    line([(116, 20), (780, 20)], 155)
    for x in (113, 780):
        box(x, 19, x + 2, 21, B)
    return im


def save(name, *frames):
    frames = [
        f.resize((f.width * 3, f.height * 3), Image.Resampling.NEAREST) for f in frames
    ]
    if len(frames) == 1:
        frames[0].save(OUT / (name + ".png"))
    else:
        frames[0].save(
            OUT / (name + ".gif"),
            save_all=True,
            append_images=frames[1:],
            duration=120,
            loop=0,
            disposal=1,
        )


if __name__ == "__main__":
    frames = [hero(t) for t in range(48)]
    save("profile", *frames)
    save("profile-small", *[f.crop((0, 0, 530, 166)) for f in frames])
    for name, title in [("blog", "BLOG"), ("repos", "REPOSITORIES")]:
        bar = nav(name, title)
        mobile = page(32, B, 192)
        mobile.paste(bar.crop((10, 0, 178, 32)), (0, 0))
        mobile.paste(bar.crop((360, 0, 384, 32)), (164, 0))
        save(name + "-small", mobile.crop((0, 2, 192, 30)))
        save(name, bar.crop((0, 3, 400, 29)))
    save("projects-small", section().crop((0, 0, 390, 35)))
    save("projects", section())
    projects = [
        (2, "HERMES-AGENT", "SELF-IMPROVING AGENT", "AI"),
        (3, "GO-ETHEREUM", "ETHEREUM EXECUTION CLIENT", "GO"),
        (4, "ERIGON", "EFFICIENT EXECUTION CLIENT", "ETHEREUM"),
        (5, "ECHOMEET", "LIVE CAPTIONS + CHINESE TRANSLATION", "MACOS"),
        (1, "AGENT-TRACE", "LLM TRACES / HERMES, CODEX, PI", "LLM"),
    ]
    for i, (icon_id, name, desc, tag) in enumerate(projects):
        for mobile in (False, True):
            filename = name.lower() + ("-small" if mobile else "") + ".gif"
            frames = [
                project(icon_id, name, desc, tag, mobile, i == len(projects) - 1, t)
                for t in range(24)
            ]
            frames[0].save(
                OUT / filename,
                save_all=True,
                append_images=frames[1:],
                duration=140,
                loop=0,
                disposal=1,
            )
