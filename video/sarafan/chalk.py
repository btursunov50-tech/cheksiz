#!/usr/bin/env python3
"""«Sarafan radio» 7-sahna kodda: doskada namuna chiziq va A/B/C, bo'r bilan chiziladi.
chalk(out, dur, mode): mode="draw" — chiziqlar birin-ketin chiziladi, oxirida B yashil doira;
mode="final" — hammasi chizilgan, A qizil doira (ko'pchilik), B yashil doira (to'g'ri)."""
import os, subprocess, random, math
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def board():
    rng = np.random.default_rng(7)
    base = np.array([34, 58, 40], np.float32)
    low = np.asarray(Image.fromarray((rng.random((60, 34)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255 - .5
    fine = np.asarray(Image.fromarray((rng.random((H, W)) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1))).astype(np.float32) / 255 - .5
    smear = np.asarray(Image.fromarray((rng.random((H // 8, W // 2)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))).astype(np.float32) / 255 - .5
    yy, xx = np.mgrid[0:H, 0:W]; vig = 1 - 0.35 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    img = base[None, None, :] * (1 + 0.25 * low[..., None] + 0.18 * smear[..., None]) * vig[..., None] + 14 * fine[..., None] + np.array([6, 6, 4]) * (smear[..., None] > .2)
    b = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    k = Image.open(f"{D}/img/k7.png").convert("RGB")
    wood = k.crop((300, 20, 900, 95)).resize((W, 110))
    b.paste(wood, (0, 0)); b.paste(wood.transpose(Image.FLIP_TOP_BOTTOM), (0, H - 110))
    return b

def chalk_mask(size, draw_fn, seed):
    m = Image.new("L", size, 0); draw_fn(ImageDraw.Draw(m))
    rng = np.random.default_rng(seed)
    n = (rng.random((size[1], size[0])) * 255).astype(np.uint8)
    a = np.asarray(m).astype(np.float32) / 255 * (0.55 + 0.45 * (n / 255.0))
    a[n < 40] *= 0.3                                         # bo'r g'ovakligi
    return Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))

# geometriya (1080x1920): namuna chap, A/B/C o'ngda; B namunaga teng
BASE = 1180
LINES = {"N": (190, 560), "A": (480, 300), "B": (700, 560), "C": (920, 820)}  # x, balandlik
ORDER = [("N", 0.15, 0.95), ("A", 1.2, 1.75), ("B", 1.75, 2.35), ("C", 2.35, 2.95)]

def frame(bg, t, mode, dur):
    im = bg.copy()
    full = mode == "final"
    layer = Image.new("L", (W, H), 0)
    for i, (k, t0, t1) in enumerate(ORDER):
        x, h = LINES[k]
        p = 1.0 if full else max(0.0, min(1.0, (t - t0) / (t1 - t0)))
        if p <= 0: continue
        top = BASE - h; yb = top + h * p
        m = chalk_mask((W, H), lambda d: d.rounded_rectangle([x - 13, top, x + 13, yb], 8, fill=255), 10 + i)
        layer = ImageChops.lighter(layer, m)
        if p >= 1:                                           # harf
            lab = {"N": "", "A": "A", "B": "B", "C": "C"}[k]
            if lab:
                from PIL import ImageFont
                f = ImageFont.truetype(FB, 110)
                m2 = chalk_mask((W, H), lambda d: d.text((x - d.textlength(lab, font=f) / 2, BASE + 60), lab, font=f, fill=255), 30 + i)
                layer = ImageChops.lighter(layer, m2)
    white = Image.new("RGB", (W, H), (242, 240, 228))
    im = Image.composite(white, im, layer)
    # yashil doira B atrofida, qizil doira A atrofida
    def ring(cx, cy, r, col, p, seed):
        if p <= 0: return im
        m = chalk_mask((W, H), lambda d: d.arc([cx - r[0], cy - r[1], cx + r[0], cy + r[1]], -90, -90 + 360 * p, fill=255, width=16), seed)
        return Image.composite(Image.new("RGB", (W, H), col), im, m)
    gx, gh = LINES["B"]
    if full or t > 4.3:
        pg = 1.0 if full else min(1.0, (t - 4.3) / 0.8)
        im = ring(gx, BASE - gh / 2, (85, 330), (120, 230, 120), pg, 77)
        # namuna tepasidan B tepasigacha punktir — teng ekanini ko'rsatadi
        if full or t > 5.0:
            m = chalk_mask((W, H), lambda d: [d.line([(xx, BASE - 560), (xx + 26, BASE - 560)], fill=255, width=6) for xx in range(230, 660, 46)], 88)
            im = Image.composite(Image.new("RGB", (W, H), (120, 230, 120)), im, m)
    if full:
        ax, ah = LINES["A"]
        pr = min(1.0, t / 0.9)
        im = ring(ax, BASE - ah / 2, (75, 200), (240, 90, 80), pr, 99)
    # sekin push-in va engil titrash yo'q — faqat 1.00→1.04
    z = 1.0 + 0.04 * (t / dur)
    cw, ch = int(W / z), int(H / z)
    im = im.crop(((W - cw) // 2, (H - ch) // 2, (W - cw) // 2 + cw, (H - ch) // 2 + ch)).resize((W, H), Image.LANCZOS)
    return im

def chalk(out, dur, mode="draw"):
    bg = board(); n = int(round(dur * FPS))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    rnd = random.Random(1); dust = []
    for i in range(n):
        t = i / FPS
        im = frame(bg, t, mode, dur)
        # bo'r changi: chizilayotgan chiziq uchidan mayda zarrachalar
        d = ImageDraw.Draw(im)
        for k, t0, t1 in ORDER:
            if mode == "draw" and t0 <= t <= t1:
                x, h = LINES[k]; y = BASE - h + h * (t - t0) / (t1 - t0)
                for _ in range(3): dust.append([x + rnd.uniform(-15, 15), y, rnd.uniform(-1, 1), rnd.uniform(1, 3), 1.0])
        for q in dust:
            q[0] += q[2]; q[1] += q[3]; q[4] -= 0.03
            if q[4] > 0: d.ellipse([q[0] - 2, q[1] - 2, q[0] + 2, q[1] + 2], fill=(235, 235, 225))
        dust = [q for q in dust if q[4] > 0]
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()

if __name__ == "__main__":
    import sys
    chalk(sys.argv[1], float(sys.argv[2]), sys.argv[3] if len(sys.argv) > 3 else "draw")
