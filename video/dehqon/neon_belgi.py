"""Boshlang'ich kadrlarga ko'k neon chiziq (savat, quti, qog'oz) va qog'ozga qizil «NASIYA» chizadi (egasi, 2026-12-01)."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
def neon(im, shapes, closed=True, w=5):
    W, H = im.size; m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    for pts in shapes: d.line(pts + ([pts[0]] if closed else []), fill=255, width=w, joint="curve")
    a = np.asarray(m, np.float32) / 255
    g1 = np.asarray(m.filter(ImageFilter.GaussianBlur(14)), np.float32) / 255; g2 = np.asarray(m.filter(ImageFilter.GaussianBlur(4)), np.float32) / 255
    blue = np.array([0.0, .45, 1.0]); fr = np.asarray(im.convert("RGB"), np.float32) / 255
    lay = np.clip(g1[..., None] * blue * 2.2 + g2[..., None] * blue * 1.3 + a[..., None] * np.array([.35, .85, 1.0]), 0, 1)
    return Image.fromarray((np.clip(1 - (1 - fr) * (1 - lay), 0, 1) * 255).astype(np.uint8))
def text_on(im, txt, box_center, ang, size, col=(185, 20, 30)):
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
    t = Image.new("RGBA", (size * len(txt), size * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    tw = d.textlength(txt, font=f); d.text(((t.width - tw) / 2, size * .4), txt, font=f, fill=col + (235,))
    t = t.rotate(ang, resample=Image.BICUBIC, expand=True); im = im.convert("RGBA")
    im.alpha_composite(t, (int(box_center[0] - t.width / 2), int(box_center[1] - t.height / 2))); return im.convert("RGB")
src, out, kind = sys.argv[1], sys.argv[2], sys.argv[3]
im = Image.open(src).convert("RGB")
if kind == "k2":
    L = [(150,1265),(175,1235),(260,1220),(400,1220),(480,1238),(497,1270),(468,1395),(432,1466),(320,1480),(212,1466),(180,1392)]
    R = [(640,1262),(668,1224),(780,1208),(900,1216),(938,1240),(938,1400),(892,1446),(760,1452),(690,1432),(662,1340)]
    im = neon(im, [L, R])
elif kind == "k3b":
    im = text_on(im, "NASIYA", (184, 245), 3, 29)
    im = neon(im, [[(103,128),(252,138),(268,372),(103,368)]])
elif kind == "k4a":
    im = neon(im, [[(175,1225),(570,1095),(780,1165),(855,1240),(860,1380),(610,1570),(555,1575),(175,1495)]])
elif kind == "k4b":
    im = neon(im, [[(0,1115),(745,1400),(941,1232)], [(745,1400),(722,1672)]], closed=False, w=6)
im.save(out)
