# -*- coding: utf-8 -*-
import os, sys, random, subprocess, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
from content import DAYS

FF = "/Users/mindproductions/Documents/INSTAGRAM NIEWYSLANE WIADOMOSCI/narzedzia/ffmpeg"
OUT = "/Users/mindproductions/Documents/INSTAGRAM NIEWYSLANE WIADOMOSCI/reels"
TMP = "/private/tmp/claude-501/s/188986836719/scratchpad/reeltmp"
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
W, H, FPS = 1080, 1920, 24
FP = "/System/Library/Fonts/Supplemental/Didot.ttc"
CREAM = (238, 229, 213); GOLD = (222, 196, 150); DIM = (120, 114, 104)

def font(i, s): return ImageFont.truetype(FP, s, index=i)

def bg():
    random.seed(11)
    img = Image.new("RGB", (W, H), (14, 14, 16))
    v = Image.new("L", (W, H), 0)
    ImageDraw.Draw(v).ellipse((-300, 100, W + 300, H - 100), fill=255)
    v = v.filter(ImageFilter.GaussianBlur(260))
    img = Image.composite(Image.new("RGB", (W, H), (30, 29, 32)), img, v)
    px = img.load()
    for _ in range(110000):
        x, y = random.randrange(W), random.randrange(H)
        r, g, b = px[x, y]; n = random.randint(-6, 6)
        px[x, y] = (max(0, r + n), max(0, g + n), max(0, b + n))
    return img

def clean(t):
    return t.replace("✉️", "").strip()

def parse(onscreen):
    lines, brand = [], None
    pauses = {}
    for x in onscreen:
        x = x.strip()
        if x.startswith("NIEWYSŁANE"):
            brand = "wyślij komuś, kto zrozumie"
        elif x.startswith("("):
            if "pauza" in x:
                pauses[len(lines)] = 1.0
        else:
            lines.append(clean(x))
    return lines, pauses

def fit(text, italic, maxw=900, smax=92):
    s = smax
    while s > 40:
        f = font(1 if italic else 0, s)
        if f.getlength(text) <= maxw: break
        s -= 2
    return font(1 if italic else 0, s), s

def make_reel(day):
    r = day["reel"]
    lines, pauses = parse(r["onscreen"])
    total = float(re.findall(r"\d+", r["length"])[0])
    n = len(lines)
    fonts = []
    for i, t in enumerate(lines):
        f, s = fit(t, i == n - 1)
        fonts.append((f, s))
    gap = 70
    heights = [s for _, s in fonts]
    block = sum(heights) + gap * (n - 1)
    y = (H - block) // 2 - 40
    layers = []
    for i, t in enumerate(lines):
        f, s = fonts[i]
        w = int(f.getlength(t)) + 20
        lay = Image.new("RGBA", (w, int(s * 1.5)), (0, 0, 0, 0))
        ImageDraw.Draw(lay).text((10, 0), t, font=f, fill=(GOLD if i == n - 1 else CREAM) + (255,))
        layers.append((lay, ((W - w) // 2, y)))
        y += s + gap
    # czasy pojawiania
    t0 = 0.4
    avail = total - 2.2 - t0
    step = max(1.2, avail / max(n, 1))
    starts, t = [], t0
    for i in range(n):
        starts.append(t)
        t += step + pauses.get(i + 1, 0)
    # skala czasu tak, by wszystko zmieściło się przed brandingiem
    scale = min(1.0, (total - 2.2 - t0) / max(starts[-1] - t0 + 0.9, 0.1))
    starts = [t0 + (s - t0) * scale for s in starts]
    base = bg().convert("RGBA")
    # nagłówek
    d = ImageDraw.Draw(base)
    hf = font(0, 26)
    head = "N I E W Y S Ł A N E   W I A D O M O Ś C I"
    d.text(((W - hf.getlength(head)) / 2, 120), head, font=hf, fill=DIM + (255,))
    brand_lay = None
    if r:
        bf = font(1, 34)
        bt = "wyślij komuś, kto zrozumie"
        bw = int(bf.getlength(bt)) + 20
        brand_lay = Image.new("RGBA", (bw, 60), (0, 0, 0, 0))
        ImageDraw.Draw(brand_lay).text((10, 0), bt, font=bf, fill=DIM + (255,))
    nframes = int(total * FPS)
    name = f"dzien-{day['day']:02d}-reel"
    audio = os.path.join(TMP, name + ".wav")
    # dźwięk własny (synteza): akord a-moll, wolne tremolo, pogłos
    fo = max(total - 2.5, 0.1)
    subprocess.run([FF, "-y", "-loglevel", "error",
        "-f", "lavfi", "-i", f"sine=f=110:d={total}",
        "-f", "lavfi", "-i", f"sine=f=164.81:d={total}",
        "-f", "lavfi", "-i", f"sine=f=220:d={total}",
        "-f", "lavfi", "-i", f"sine=f=261.63:d={total}",
        "-f", "lavfi", "-i", f"sine=f=329.63:d={total}",
        "-filter_complex",
        f"[0][1][2][3][4]amix=inputs=5:normalize=0,lowpass=f=800,tremolo=f=0.18:d=0.45,"
        f"aecho=0.8:0.7:700|1300:0.3|0.2,volume=0.22,afade=t=in:st=0:d=2.5,afade=t=out:st={fo}:d=2.5",
        "-ar", "44100", audio], check=True)
    outp = os.path.join(OUT, name + ".mp4")
    p = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", audio,
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium",
        "-c:a", "aac", "-b:a", "128k", "-shortest", outp], stdin=subprocess.PIPE)
    fade = 0.9
    for fi in range(nframes):
        tt = fi / FPS
        fr = base.copy()
        for i, (lay, pos) in enumerate(layers):
            a = (tt - starts[i]) / fade
            if a <= 0: continue
            a = min(1.0, a); a = a * a * (3 - 2 * a)
            l = lay.copy()
            l.putalpha(l.getchannel("A").point(lambda v, a=a: int(v * a)))
            fr.alpha_composite(l, pos)
        ba = (tt - (total - 2.0)) / fade
        if brand_lay is not None and ba > 0:
            ba = min(1.0, ba)
            l = brand_lay.copy()
            l.putalpha(l.getchannel("A").point(lambda v, a=ba: int(v * a)))
            fr.alpha_composite(l, ((W - brand_lay.width) // 2, H - 260))
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    print(outp)

if __name__ == "__main__":
    only = set(int(x) for x in sys.argv[1:])
    for d in DAYS:
        if d["kind"] == "reel" and (not only or d["day"] in only):
            make_reel(d)
