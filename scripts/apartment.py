"""Build the optional compact project gallery beside an existing profile."""

from pathlib import Path
import random
import sys
import re
from PIL import Image, ImageDraw
import render as r
from render import (
    box,
    line,
    poly,
    disk,
    frame,
    label,
    star,
    B,
    W,
    SKY,
    BLUE,
    INDIGO,
    HAZE,
)

root = Path(__file__).resolve().parents[1]
out = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "preview"
out.mkdir(parents=True, exist_ok=True)
colors = {**r.COLORS, 9: (242, 242, 239), 10: (198, 198, 194), 11: (95, 95, 99)}
palette = [v for i in range(256) for v in colors.get(i, (i, i, i))]


def unit(x, y, w, h, c=W):
    box(x, y, x + w - 1, y + h - 1, c)
    frame(x, y, x + w - 1, y + h - 1)


def plant(x, y):
    for a, b in [(-8, -5), (-6, -13), (1, -16), (9, -10), (7, -4)]:
        poly([(x, y), (x + a, y + b), (x + a // 2 + 2, y + b // 2)], B)
    unit(x - 5, y, 11, 8)
    box(x - 6, y, x + 6, y + 1, B)
    box(x - 4, y + 2, x - 2, y + 6, 10)


def monitor(x, y, w, h):
    unit(x, y, w, h)
    box(x + 2, y + 2, x + w - 3, y + h - 4, B)
    box(x + w // 2 - 2, y + h, x + w // 2 + 1, y + h + 2, B)
    box(x + w // 2 - 6, y + h + 3, x + w // 2 + 5, y + h + 3, B)


def window(x, y):
    unit(x, y, 34, 31, HAZE)
    for a, h in [(2, 9), (8, 14), (15, 8), (20, 17), (26, 11)]:
        unit(x + a, y + 28 - h, 6, h, W)
        for j in range(4, h, 4):
            box(x + a + 2, y + 28 - j, x + a + 3, y + 28 - j, B)
    box(x + 16, y + 1, x + 17, y + 29, B)
    box(x, y + 8, x + 33, y + 9, B)
    box(x - 2, y + 29, x + 35, y + 31, B)


def visitor(x, y, t):
    # Small, bobbing studio resident with sneakers and over-ear headphones.
    for a in (-5, 4):
        line([(x + a, y - 11), (x + a, y - 3), (x + a + 3, y - 2)], B, 3)
        box(x + a - 1, y - 1, x + a + 5, y, B)
    y -= int(t % 6 in (2, 3, 4))
    unit(x - 7, y - 17, 15, 12, SKY)
    box(x - 7, y - 9, x + 7, y - 6, B)
    line([(x + 6, y - 15), (x + 11, y - 11), (x + 15, y - 15)], B, 2)
    disk(x + 15, y - 15, 2, B)
    disk(x + 15, y - 15, 1, GOLD)
    for size, c in [(13, B), (11, W)]:
        disk(x, y - 26, size, c)
    for dx in (4, 9):
        box(x + dx, y - 27, x + dx + 1, y - 27 + (t % 9 != 6) * 2, B)
    line([(x + 3, y - 20), (x + 8, y - 20)], B)
    line([(x - 10, y - 29), (x - 8, y - 37), (x - 5, y - 39), (x - 2, y - 39)], B, 3)
    line([(x - 9, y - 28), (x - 6, y - 37), (x - 4, y - 38)], BLUE, 2)
    disk(x - 9, y - 25, 6, B)
    disk(x - 9, y - 25, 5, BLUE)
    line([(x - 12, y - 27), (x - 10, y - 29), (x - 8, y - 29)], W)
    disk(x - 6, y - 10, 2, B)


GOLD = r.GOLD


def room(i, t, active):
    im = r.page(114, 9, 160)
    # Flat roof with a narrow service deck and a shared concrete slab.
    box(0, 0, 159, 17, W)
    if i in (0, 3):
        for a in range(2):
            x = 14 + a * 23
            unit(x, 6, 22, 12)
            disk(x + 6, 11, 4, B)
            line([(x + 4, 11), (x + 8, 11)], W)
            for y in (9, 11, 13):
                box(x + 13, y, x + 18, y, B)
    if i in (1, 4):
        line([(104, 17), (104, 1), (109, 1)], B, 2)
        for j in (4, 8, 12):
            line([(97, j), (111, j)], B)
        unit(125, 10, 17, 8)
        box(123, 8, 143, 10, B)
    if i == 2:
        for a in range(3):
            plant(28 + a * 16, 12 + a % 2)
    box(0, 17, 159, 20, B)
    box(0, 21, 159, 23, 10)
    box(0, 21, 2, 109, B)
    box(158, 21, 159, 109, B)
    box(0, 100, 159, 113, W)
    box(0, 99, 159, 100, B)
    for x in range(6, 160, 20):
        line([(x, 101), (x - 5, 110)], 10)
    box(0, 110, 159, 113, B)
    # Hanging lamp and pool of light
    line([(61, 20), (61, 30)], B)
    if active:
        poly([(56, 34), (66, 34), (90, 98), (33, 98)], HAZE)
    poly([(52, 35), (57, 29), (65, 29), (70, 35)], B)
    box(58, 36, 64, 37, SKY if active else 10)
    unit(10, 29, 21, 12, B)
    label(15, 31, "0" + str(i + 1), SKY if active else W)
    if i not in (2, 5):
        unit(82, 79, 69, 5, W)
        for x in (85, 145):
            box(x, 84, x + 2, 99, B)
        unit(122, 84, 22, 16, 10)
        for y in (87, 94):
            box(130, y, 135, y, B)
    if i == 0:
        window(106, 29)
        unit(11, 54, 25, 45)
        for y in (68, 83):
            box(12, y, 34, y + 1, B)
            for x in range(14, 33, 5):
                unit(x, y - 10 + x % 3, 4, 10 - x % 3, SKY if x == 24 else 10)
        plant(36, 46)
        # Robot on the workbench
        unit(98, 58, 25, 15)
        box(100, 60, 120, 69, B)
        for x in (104, 114):
            box(x, 64, x + 2, 64 + (t % 12 != 4) * 2, SKY)
        line([(110, 58), (110, 54)], B)
        disk(110, 53, 2, BLUE)
        for x in (96, 123):
            box(x, 62, x + 1, 68, B)
        unit(103, 72, 15, 7, 10)
        for x in (131, 135, 139):
            line([(x, 76), (x + 2, 67)], B)
        unit(130, 72, 12, 7)
    elif i == 1:
        window(12, 48)
        plant(25, 91)
        monitor(88, 44, 49, 31)
        # Floating Ethereum crystal
        y = 57 + (t // 3) % 2
        poly([(112, y - 9), (105, y + 1), (112, y + 4), (119, y + 1)], W)
        poly([(112, y - 9), (112, y + 4), (119, y + 1)], SKY)
        poly([(105, y + 3), (112, y + 10), (119, y + 3), (112, y + 6)], W)
        box(93, 76, 104, 78, B)
        unit(139, 70, 8, 9, SKY)
    elif i == 2:
        for x in (11, 88, 120):
            unit(x, 31, 29, 69, 10)
            for j in range(7):
                y = 34 + 9 * j
                unit(x + 2, y, 25, 8, B)
                for a in range(5):
                    box(x + 5 + a * 2, y + 2, x + 5 + a * 2, y + 5, 11)
                box(x + 19, y + 3, x + 21, y + 4, SKY if (j + t + x) % 7 == 0 else W)
        line([(25, 31), (25, 26), (135, 26), (135, 31)], B, 2)
        line([(102, 98), (102, 105), (132, 105), (132, 99)], B)
    elif i == 3:
        for x in (12, 24, 36, 101, 113, 125, 137):
            unit(x, 44, 9, 23, B)
            line([(x + 2, 46), (x + 2, 63)], 11)
        unit(13, 68, 28, 32)
        for y, z in [(75, 5), (89, 9)]:
            disk(26, y, z, B)
            disk(26, y, z // 2, 10)
            disk(26, y, 2, B)
        monitor(106, 52, 36, 23)
        for j in range(9):
            h = 1 + (t + j * 3) % 7
            box(111 + 3 * j, 62 - h, 112 + 3 * j, 62 + h, SKY)
        line([(88, 78), (97, 63), (87, 54)], B, 2)
        unit(84, 52, 6, 11, B)
        box(85, 54, 88, 55, W)
    elif i == 4:
        window(12, 49)
        unit(15, 85, 25, 15, 10)
        for x in (19, 24, 29, 34):
            box(x, 89, x + 1, 96, B)
        monitor(86, 45, 58, 30)
        for y in range(51, 70, 5):
            line([(90, y), (139, y)], 11)
        line(
            [(90, 61), (99, 61), (105, 55), (111, 67), (117, 50), (124, 61), (139, 61)],
            SKY,
            2,
        )
        box(108, 77, 128, 78, B)
        plant(148, 71)
    else:
        window(111, 34)
        unit(10, 48, 35, 51)
        for y in (63, 79, 95):
            for a in range(14, 42, 5):
                h = 7 + (a + y) % 7
                unit(a, y - h, 4, h, SKY if (a + y) % 3 == 0 else 10)
            box(11, y, 43, y + 1, B)
        unit(90, 69, 45, 24, HAZE)
        unit(85, 79, 55, 17, SKY)
        unit(90, 80, 45, 9, W)
        box(90, 96, 93, 99, B)
        box(131, 96, 134, 99, B)
        plant(149, 91)
        box(10, 29, 42, 40, B)
        label(15, 31, "BLOG", W)
    if active:
        visitor(61, 104, t)
    return im


names = ["hermes-agent", "go-ethereum", "erigon", "echomeet", "agent-trace", "blog"]
tags = ["AI", "GO", "ETHEREUM", "MACOS", "LLM"]


def tile(i, t, active):
    im = room(i, t, active)
    if i >= 3:
        im = im.crop((0, 20, 160, 114))
    im.putpalette(palette)
    return im.resize((320, im.height * 2), Image.Resampling.NEAREST)


def apartment(t, occupant):
    im = Image.new("P", (960, 416))
    im.putpalette(palette)
    for i in range(6):
        im.paste(tile(i, t, i == occupant), (320 * (i % 3), 228 * (i // 3)))
    return im


def entry(i, active, tick=0):
    im = r.page(40, HAZE if active else W, 320)
    label(8, 17, "0" + str(i + 1), B)
    r.badge(281, 13, tags[i])
    r.arrow(296, 14, B)
    for x in range(8, 309, 4):
        r.d.point((x, 39), 10)
    im.putpalette(palette)
    im = im.convert("RGB").resize((960, 120), Image.Resampling.NEAREST)
    icon = r.page(42, W, 48)
    r.icon([2, 3, 4, 5, 1][i], tick)
    icon.putpalette(palette)
    icon = (
        icon.convert("RGB")
        .crop((8, 3, 44, 38))
        .resize((108, 105), Image.Resampling.NEAREST)
    )
    if active:
        icon.paste(
            colors[HAZE],
            (0, 0, 108, 105),
            icon.convert("L").point(lambda v: 255 if v == 255 else 0),
        )
    im.paste(icon, (87, 8))
    r.typeset(im, 76, 15, names[i].upper(), 11, (0, 0, 0), True)
    return im


def gif(path, frames):
    frames[0].save(
        path, save_all=True, append_images=frames[1:], duration=280, loop=0, disposal=1
    )


def build():
    rng = random.Random(816)
    frames = []
    for i in [0, 3, 1, 4, 2, 4, 0, 2, 1, 3]:
        for _ in range(rng.randint(8, 13)):
            frames.append(apartment(len(frames), i))
    gif(out / "house.gif", frames)
    import shutil

    assets = root / "assets"
    shutil.copyfile(out / "house.gif", assets / "house.gif")
    for i, name in enumerate(names[:5]):
        rows = [entry(i, False, t) for t in range(24)]
        rows[0].save(
            assets / (name + "-row.gif"),
            save_all=True,
            append_images=rows[1:],
            duration=140,
            loop=0,
            disposal=1,
        )
    source = (root / "README.md").read_text()
    body = (
        "\n".join(source.splitlines()[:3]).replace(
            "./assets/", (root / "assets").as_uri() + "/"
        )
        + "</p>"
    )
    listing = ""
    rooms = ""
    for i, name in enumerate(names):
        url = re.search('href="([^"]+/' + name + ')"', source)[1]
        if i < 5:
            for a in (0, 1):
                entry(i, a).save(out / f"item-{i}-{a}.png")
            listing += f'<a data-i="{i}" href="{url}"><img src="item-{i}-0.png" alt="{name}"></a>'
        for a in range(1 if i == 5 else 2):
            gif(out / f"{i}-{a}.gif", [tile(i, t, a) for t in range(12)])
        rooms += f'<a data-i="{i}" title="{name}" href="{url}"><img src="{i}-0.gif" alt="{name}"></a>'
    html = (
        """<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Ray · Project House</title>
    <style>body{margin:24px auto;max-width:848px;padding:20px;border:1px solid #ddd;border-radius:6px}
    p{margin:0;line-height:0}img{vertical-align:top}main{display:grid;grid-template-columns:40fr 60fr;gap:12px;align-items:center;margin-top:10px}
    section{display:grid;grid-template-columns:repeat(3,1fr)}
    main img{width:100%;display:block}a:focus-visible{outline:2px solid #2418e5;z-index:1}
    @media(max-width:640px){body{margin:0;padding:8px}main{grid-template-columns:1fr;gap:4px}}
    </style>"""
        + body
        + "<main><nav>"
        + listing
        + "</nav><section>"
        + rooms
        + """</section></main><script>
    const rooms=[...document.querySelectorAll('section img')],rows=[...document.querySelectorAll('nav img')];
    let current=-1,timer;
    function show(i){
      if(current===i)return;
      if(current>=0){rooms[current].src=current+'-0.gif';rows[current].src='item-'+current+'-0.png'}
      current=i;rooms[i].src=i+'-1.gif';rows[i].src='item-'+i+'-1.png';
    }
    function resume(){clearTimeout(timer);timer=setTimeout(()=>{show((current+1+Math.floor(Math.random()*4))%5);resume()},2400+Math.random()*1800)}
    for(const a of document.querySelectorAll("main a")){
      const i=Number(a.dataset.i);if(i===5)continue;
      const pin=()=>{clearTimeout(timer);show(i)};
      a.onmouseenter=a.onfocus=pin;a.onmouseleave=a.onblur=resume;
    }
    show(0);resume();
    </script>"""
    )
    (out / "index.html").write_text(html)
    preview = Image.new("RGB", (812, 410), "white")
    for name, x, y, w, h in [
        ("profile.gif", 0, 0, 812, 168),
        ("blog.png", 0, 168, 406, 26),
        ("repos.png", 406, 168, 406, 26),
    ]:
        preview.paste(
            Image.open(root / "assets" / name).convert("RGB").resize((w, h), 0), (x, y)
        )
    for i in range(5):
        preview.paste(
            entry(i, i == 0).resize((320, 40), Image.Resampling.LANCZOS),
            (0, 206 + i * 40),
        )
    preview.paste(frames[0].convert("RGB").resize((480, 208), 0), (332, 202))
    preview.save(out / "preview.png")


if __name__ == "__main__":
    build()
