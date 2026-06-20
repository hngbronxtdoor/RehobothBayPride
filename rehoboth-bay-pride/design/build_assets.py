#!/usr/bin/env python3
"""
Build Rehoboth Bay Pride marketing assets (poster, OG image, social graphic, merch)
from the AI-illustrated source scenes in ./scenes, compositing pixel-accurate text.

All event copy lives in CONFIG below -- change it in one place and re-run:

    cd rehoboth-bay-pride/design && python3 build_assets.py

Outputs are written into ../images/ (the files the website + social posts use).
"""

import os
import qrcode
from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------------------
# CONFIG -- edit here, then re-run. (anniversary number, year, date, etc.)
# ---------------------------------------------------------------------------
CONFIG = {
    "annual": "9th",
    "name_line1": "REHOBOTH BAY",
    "name_line2": "PRIDE",
    "subtitle": "& RAINBOW RAFT UP",
    "tagline": "ROUND UP YOUR FRIENDS WITH BOATS!",
    "date_big": "SUNDAY  •  AUGUST 30, 2026",
    "time_loc": "11 AM – 4 PM  •  Sandbar off Massey's Landing  •  Rehoboth Beach, DE",
    "contests": "Best Boat Decorations  •  Most Creative Flotation Device",
    "fine1": "Prizes @ 3 PM  •  Limited pontoon rentals from Rehoboth Bay Marina",
    "fine2": "Rain date & updates on Facebook",
    "url": "rehobothbaypride.com",
    "url_full": "https://rehobothbaypride.com",
}

HERE = os.path.dirname(os.path.abspath(__file__))
SCENES = os.path.join(HERE, "scenes")
OUT = os.path.join(HERE, "..", "images")
FONTS = os.path.join(HERE, "fonts")

# Palette
SKY_TOP = (40, 188, 232)
SKY_BOT = (20, 120, 180)
YELLOW = (247, 200, 0)
INK = (24, 22, 28)
CREAM = (252, 246, 230)
RAINBOW = [(228, 3, 3), (255, 140, 0), (255, 237, 0),
           (0, 128, 38), (36, 64, 142), (115, 41, 130)]

TITAN = os.path.join(FONTS, "TitanOne-Regular.ttf")
ANTON = os.path.join(FONTS, "Anton-Regular.ttf")
BALOO = os.path.join(FONTS, "Baloo2.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_font(path, text, max_w, start, min_size=12, stroke=0):
    """Largest font size (<= start) whose text width fits max_w."""
    size = start
    while size > min_size:
        f = font(path, size)
        tmp = ImageDraw.Draw(Image.new("RGB", (8, 8)))
        w = tmp.textbbox((0, 0), text, font=f, stroke_width=stroke)[2]
        if w <= max_w:
            return f
        size -= 2
    return font(path, min_size)


def vgradient(w, h, top, bot):
    base = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / max(1, h - 1)
        base.putpixel((0, y), tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    return base.resize((w, h))


def rainbow_text(text, f, stroke=10, stroke_fill=INK):
    """RGBA image of `text` filled with a horizontal rainbow + thick outline."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    bb = tmp.textbbox((0, 0), text, font=f, stroke_width=stroke)
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    pad = stroke + 6
    W, H = w + pad * 2, h + pad * 2
    ox, oy = pad - bb[0], pad - bb[1]

    # horizontal rainbow gradient
    line = Image.new("RGBA", (W, 1))
    segs = len(RAINBOW) - 1
    for x in range(W):
        t = x / max(1, W - 1) * segs
        i = min(int(t), segs - 1)
        fr = t - i
        c0, c1 = RAINBOW[i], RAINBOW[i + 1]
        line.putpixel((x, 0), tuple(int(c0[k] + (c1[k] - c0[k]) * fr) for k in range(3)) + (255,))
    grad = line.resize((W, H))

    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(out)
    d.text((ox, oy), text, font=f, fill=INK + (255,), stroke_width=stroke, stroke_fill=stroke_fill + (255,))
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).text((ox, oy), text, font=f, fill=255)
    out.paste(grad, (0, 0), mask)
    return out


def text_center(draw, cx, y, text, f, fill, stroke=0, stroke_fill=INK):
    bb = draw.textbbox((0, 0), text, font=f, stroke_width=stroke)
    draw.text((cx - (bb[2] - bb[0]) / 2 - bb[0], y), text, font=f, fill=fill,
              stroke_width=stroke, stroke_fill=stroke_fill)
    return bb[3] - bb[1]


def pill(draw, cx, y, text, f, pad=(34, 14), bg=YELLOW, fg=INK):
    bb = draw.textbbox((0, 0), text, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    w, h = tw + pad[0] * 2, th + pad[1] * 2
    x0 = cx - w / 2
    draw.rounded_rectangle([x0, y, x0 + w, y + h], radius=h / 2, fill=bg)
    draw.text((cx - tw / 2 - bb[0], y + pad[1] - bb[1]), text, font=f, fill=fg)
    return h


def ribbon(draw, cx, y, w, h, text, f, bg=YELLOW, fg=INK, stroke=0):
    x0 = cx - w / 2
    draw.rounded_rectangle([x0, y, x0 + w, y + h], radius=20, fill=bg)
    bb = draw.textbbox((0, 0), text, font=f, stroke_width=stroke)
    draw.text((cx - (bb[2] - bb[0]) / 2 - bb[0], y + h / 2 - (bb[3] - bb[1]) / 2 - bb[1]),
              text, font=f, fill=fg, stroke_width=stroke, stroke_fill=(255, 255, 255))
    return h


def sunrays(size, cx, cy, n=24, color=(255, 240, 170), alpha=70, length=2200):
    import math
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for k in range(n):
        a0 = (360 / n) * k
        a1 = a0 + (360 / n) / 2
        p = [(cx, cy)]
        for a in (a0, a1):
            r = math.radians(a)
            p.append((cx + length * math.cos(r), cy + length * math.sin(r)))
        d.polygon(p, fill=color + (alpha,))
    return layer


def frame_scene(scene, box_w, radius=28, border=10):
    """White rounded frame around a scene image scaled to box_w."""
    h = int(scene.height * box_w / scene.width)
    img = scene.resize((box_w, h)).convert("RGBA")
    W, H = box_w + border * 2, h + border * 2
    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(card).rounded_rectangle([0, 0, W, H], radius=radius + border, fill=(255, 255, 255, 255))
    mask = Image.new("L", (box_w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, box_w, h], radius=radius, fill=255)
    card.paste(img, (border, border), mask)
    ImageDraw.Draw(card).rounded_rectangle([border, border, border + box_w, border + h],
                                           radius=radius, outline=INK, width=5)
    return card


def make_qr(data, box):
    q = qrcode.QRCode(border=2, box_size=10)
    q.add_data(data)
    q.make()
    return q.make_image(fill_color=(24, 22, 28), back_color=(252, 246, 230)).convert("RGB").resize((box, box))


def rainbow_bar(w, h):
    bar = Image.new("RGB", (w, h))
    n = len(RAINBOW)
    seg = w / n
    d = ImageDraw.Draw(bar)
    for i, c in enumerate(RAINBOW):
        d.rectangle([int(i * seg), 0, int((i + 1) * seg), h], fill=c)
    return bar


# ---------------------------------------------------------------------------
def build_poster():
    W, H = 1600, 2400
    canvas = Image.new("RGB", (W, H))
    canvas.paste(vgradient(W, H, SKY_TOP, SKY_BOT), (0, 0))
    canvas.paste(sunrays((W, H), W / 2, 360), (0, 0), sunrays((W, H), W / 2, 360))
    d = ImageDraw.Draw(canvas)

    # top & bottom rainbow edges
    canvas.paste(rainbow_bar(W, 22), (0, 0))
    canvas.paste(rainbow_bar(W, 22), (0, H - 22))

    # --- Title block ---
    pill(d, W / 2, 70, f"{CONFIG['annual'].upper()} ANNUAL  •  RAINBOW RAFT UP",
         font(ANTON, 46), pad=(40, 16))

    t1 = rainbow_text(CONFIG["name_line1"], fit_font(TITAN, CONFIG["name_line1"], W - 200, 200, stroke=12), stroke=12)
    canvas.paste(t1, (int(W / 2 - t1.width / 2), 175), t1)
    t2 = rainbow_text(CONFIG["name_line2"], fit_font(TITAN, CONFIG["name_line2"], W - 360, 250, stroke=14), stroke=14)
    canvas.paste(t2, (int(W / 2 - t2.width / 2), 175 + t1.height - 24), t2)

    sub_y = 175 + t1.height - 24 + t2.height + 6
    sf = fit_font(TITAN, CONFIG["subtitle"], W - 360, 70)
    bb = d.textbbox((0, 0), CONFIG["subtitle"], font=sf)
    ribbon(d, W / 2, sub_y, bb[2] - bb[0] + 90, 86, CONFIG["subtitle"], sf, bg=INK, fg=(255, 255, 255))

    # --- Scene ---
    scene = Image.open(os.path.join(SCENES, "poster-scene.png")).convert("RGB")
    scene = scene.crop((0, 242, scene.width, 815))  # drop empty top/bottom banners, keep trident
    card = frame_scene(scene, W - 150)
    scene_y = sub_y + 150
    canvas.paste(card, (int(W / 2 - card.width / 2), scene_y), card)

    # --- Tagline ribbon ---
    tag_y = scene_y + card.height + 34
    tf = fit_font(ANTON, CONFIG["tagline"], W - 260, 78)
    ribbon(d, W / 2, tag_y, W - 150, 104, CONFIG["tagline"], tf, bg=YELLOW, fg=INK)

    # --- Details panel ---
    panel_y = tag_y + 104 + 34
    panel = [80, panel_y, W - 80, H - 70]
    d.rounded_rectangle(panel, radius=34, fill=CREAM, outline=INK, width=6)
    cx = (panel[0] + panel[2]) / 2
    y = panel_y + 46
    y += text_center(d, cx, y, CONFIG["date_big"],
                     fit_font(ANTON, CONFIG["date_big"], W - 320, 96), INK) + 34
    for line, fp, sz in [
        (CONFIG["time_loc"], BALOO, 44),
        (CONFIG["contests"], BALOO, 44),
        (CONFIG["fine1"], BALOO, 36),
        (CONFIG["fine2"], BALOO, 36),
    ]:
        ff = fit_font(fp, line, W - 360, sz)
        y += text_center(d, cx, y, line, ff, (70, 60, 70)) + 26

    qr = make_qr(CONFIG["url_full"], 200)
    qx, qy = panel[2] - 230, panel[3] - 230
    canvas.paste(qr, (qx, qy))
    d.rounded_rectangle([qx - 6, qy - 6, qx + 206, qy + 206], radius=10, outline=INK, width=4)
    uf = font(ANTON, 40)
    d.text((panel[0] + 60, panel[3] - 80), CONFIG["url"], font=uf, fill=INK)

    out = os.path.join(OUT, "event-poster.jpg")
    canvas.convert("RGB").save(out, quality=90)
    print("wrote", out, canvas.size)


def build_og():
    """1200x630 social/Open Graph card from the cover scene."""
    W, H = 1200, 630
    scene = Image.open(os.path.join(SCENES, "cover-scene.png")).convert("RGB")
    # crop to 1200x630 aspect, biased to drop the empty top banner
    target = W / H
    sw, sh = scene.size
    if sw / sh > target:
        nw = int(sh * target)
        scene = scene.crop(((sw - nw) // 2, 0, (sw - nw) // 2 + nw, sh))
    else:
        nh = int(sw / target)
        top = min(110, sh - nh)  # skip empty top yellow banner
        scene = scene.crop((0, top, sw, top + nh))
    img = scene.resize((W, H)).convert("RGBA")

    # legibility gradients top & bottom
    top = Image.new("RGBA", (W, 200))
    for yy in range(200):
        ImageDraw.Draw(top).line([(0, yy), (W, yy)], fill=(10, 20, 40, int(180 * (1 - yy / 200))))
    img.alpha_composite(top, (0, 0))
    bot = Image.new("RGBA", (W, 230))
    for yy in range(230):
        ImageDraw.Draw(bot).line([(0, yy), (W, yy)], fill=(10, 20, 40, int(200 * (yy / 230))))
    img.alpha_composite(bot, (0, H - 230))

    d = ImageDraw.Draw(img)
    text_center(d, W / 2, 24, f"{CONFIG['annual'].upper()} ANNUAL", font(ANTON, 44), YELLOW, stroke=3)
    t = rainbow_text("REHOBOTH BAY PRIDE", fit_font(TITAN, "REHOBOTH BAY PRIDE", W - 80, 96, stroke=8), stroke=8)
    img.paste(t, (int(W / 2 - t.width / 2), 74), t)
    text_center(d, W / 2, H - 196, CONFIG["subtitle"], font(TITAN, 40), (255, 255, 255), stroke=4, stroke_fill=INK)
    text_center(d, W / 2, H - 132, CONFIG["date_big"], font(ANTON, 50), (255, 255, 255), stroke=2)
    text_center(d, W / 2, H - 70, "11 AM – 4 PM  •  Rehoboth Beach, DE  •  " + CONFIG["url"],
                font(BALOO, 30), (240, 240, 245))
    img.paste(rainbow_bar(W, 12), (0, 0))
    img.paste(rainbow_bar(W, 12), (0, H - 12))
    out = os.path.join(OUT, "og-image.jpg")
    img.convert("RGB").save(out, quality=90)
    print("wrote", out, img.size)


def build_social():
    """1080x1080 square announcement graphic for Instagram/Facebook."""
    W = H = 1080
    canvas = Image.new("RGB", (W, H))
    canvas.paste(vgradient(W, H, SKY_TOP, SKY_BOT), (0, 0))
    canvas.paste(sunrays((W, H), W / 2, 300), (0, 0), sunrays((W, H), W / 2, 300))
    d = ImageDraw.Draw(canvas)
    canvas.paste(rainbow_bar(W, 16), (0, 0))
    canvas.paste(rainbow_bar(W, 16), (0, H - 16))

    pill(d, W / 2, 44, f"{CONFIG['annual'].upper()} ANNUAL", font(ANTON, 44), pad=(40, 14))
    t = rainbow_text("REHOBOTH BAY PRIDE", fit_font(TITAN, "REHOBOTH BAY PRIDE", W - 120, 92, stroke=9), stroke=9)
    canvas.paste(t, (int(W / 2 - t.width / 2), 120), t)
    text_center(d, W / 2, 215, CONFIG["subtitle"], font(TITAN, 40), (255, 255, 255), stroke=4, stroke_fill=INK)

    scene = Image.open(os.path.join(SCENES, "cover-scene.png")).convert("RGB")
    scene = scene.crop((150, 228, scene.width - 150, 808))  # drop empty banners, keep trident
    scene_y = 286
    card = frame_scene(scene, W - 170)
    canvas.paste(card, (int(W / 2 - card.width / 2), scene_y), card)

    by = scene_y + card.height + 22
    tf = fit_font(ANTON, CONFIG["date_big"], W - 150, 64)
    ribbon(d, W / 2, by, W - 120, 84, CONFIG["date_big"], tf, bg=YELLOW, fg=INK)
    loc = "11 AM – 4 PM  •  Massey's Landing  •  Rehoboth Beach, DE"
    text_center(d, W / 2, by + 98, loc, fit_font(BALOO, loc, W - 120, 32), (255, 255, 255), stroke=2)
    text_center(d, W / 2, by + 142, CONFIG["tagline"],
                fit_font(BALOO, CONFIG["tagline"], W - 150, 32), (255, 240, 170), stroke=2)
    out = os.path.join(OUT, "social-announcement.jpg")
    canvas.convert("RGB").save(out, quality=90)
    print("wrote", out, canvas.size)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    build_poster()
    build_og()
    build_social()
