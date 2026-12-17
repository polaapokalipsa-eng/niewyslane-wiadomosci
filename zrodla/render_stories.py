# -*- coding: utf-8 -*-
import os, re, random, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
from content import DAYS

OUT = sys.argv[1]
W, H = 1080, 1920
FP = "/System/Library/Fonts/Supplemental/Didot.ttc"
REG, ITA = 0, 1
CREAM = (238, 229, 213)
GOLD = (222, 196, 150)
DIM = (120, 114, 104)

def font(idx, size):
    return ImageFont.truetype(FP, size, index=idx)

def bg():
    random.seed(7)
    img = Image.new("RGB", (W, H), (14, 14, 16))
    # vignette
    v = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(v)
    d.ellipse((-300, 100, W + 300, H - 100), fill=255)
    v = v.filter(ImageFilter.GaussianBlur(220))
    light = Image.new("RGB", (W, H), (30, 29, 32))
    img = Image.composite(light, img, v)
    # grain
    px = img.load()
    for _ in range(60000):
        x, y = random.randrange(W), random.randrange(H)
        r, g, b = px[x, y]
        n = random.randint(-6, 6)
        px[x, y] = (max(0, r + n), max(0, g + n), max(0, b + n))
    return img

def runs(line):
    parts = re.split(r"(\*[^*]+\*)", line)
    out = []
    for p in parts:
        if not p:
            continue
        if p.startswith("*") and p.endswith("*"):
            out.append((p[1:-1], True))
        else:
            out.append((p, False))
    return out

def width(rs, size):
    fr, fi = font(REG, size), font(ITA, size)
    return sum((fi if it else fr).getlength(t) for t, it in rs)

def draw_text(img, text, size_max=76, box_w=900, top=150, bottom=H - 170):
    d = ImageDraw.Draw(img)
    lines = text.split("\n")
    size = size_max
    while size > 34:
        lh = int(size * 1.32)
        total = sum(lh if l.strip() else int(lh * 0.55) for l in lines)
        wmax = max((width(runs(l), size) for l in lines if l.strip()), default=0)
        if wmax <= box_w and total <= (bottom - top):
            break
        size -= 2
    fr, fi = font(REG, size), font(ITA, size)
    lh = int(size * 1.32)
    total = sum(lh if l.strip() else int(lh * 0.55) for l in lines)
    y = top + ((bottom - top) - total) // 2
    for l in lines:
        if not l.strip():
            y += int(lh * 0.55)
            continue
        rs = runs(l)
        x = (W - width(rs, size)) / 2
        for t, it in rs:
            f = fi if it else fr
            d.text((x, y), t, font=f, fill=GOLD if it else CREAM)
            x += f.getlength(t)
        y += lh

def header(img, idx=None, total=None, label=None):
    d = ImageDraw.Draw(img)
    f = font(REG, 22)
    t = "N I E W Y S Ł A N E   W I A D O M O Ś C I"
    d.text(((W - f.getlength(t)) / 2, 70), t, font=f, fill=DIM)
    d.line(((W - 60) / 2, 112, (W + 60) / 2, 112), fill=(70, 66, 60), width=1)
    if idx:
        s = f"{idx:02d}"
        d.text(((W - f.getlength(s)) / 2, H - 100), s, font=f, fill=DIM)
    if label:
        d.text(((W - f.getlength(label)) / 2, H - 140), label, font=f, fill=DIM)

os.makedirs(OUT, exist_ok=True)
for day in DAYS:
    slides = day["slides"]
    text = slides[1] if (day["kind"] == "carousel" and len(slides) > 1) else slides[0]
    text = text.replace(" ✉️", "").replace("✉️", "").strip()
    img = bg()
    header(img, idx=None, total=None, label=None)
    draw_text(img, text, size_max=96, top=250, bottom=H - 330)
    d = ImageDraw.Draw(img)
    f = font(ITA, 34)
    t = "napisz do mnie w wiadomości"
    d.text(((W - f.getlength(t)) / 2, H - 260), t, font=f, fill=DIM)
    img.save(os.path.join(OUT, f"story-dzien-{day['day']:02d}.png"), optimize=True)
    print(day["day"])
