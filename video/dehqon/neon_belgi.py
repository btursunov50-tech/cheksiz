"""Boshlang'ich kadrlarga ko'k neon kontur (savat, quti, qog'oz) — Diyor uslubidagi: ingichka oq-ko'k chiziq, yumshoq ko'k nur, uchqunlar; qog'ozga qizil «NASIYA» (egasi, 2026-12-01)."""
import sys, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
def bez(pts, n=24):  # silliq egri: Catmull-Rom
    out = []; P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for t in np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(tuple(.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2 + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3) for k in (0, 1)))
    out.append(pts[-1]); return out
def neon(im, lines, seed=3):
    W, H = im.size; S = 3; m = Image.new("L", (W * S, H * S), 0); d = ImageDraw.Draw(m); sp = Image.new("L", (W, H), 0); ds = ImageDraw.Draw(sp); rnd = random.Random(seed)
    for pts in lines:
        d.line([(x * S, y * S) for x, y in pts], fill=255, width=3 * S, joint="curve")
        for _ in range(max(14, len(pts) // 3)):
            i = rnd.randrange(len(pts) - 1); t = rnd.random(); x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * t; y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * t; x += rnd.gauss(0, 9); y += rnd.gauss(0, 9); r = rnd.choice((1, 1, 1.5, 2)); ds.ellipse([x - r, y - r, x + r, y + r], fill=rnd.randint(150, 255))
    m = m.resize((W, H), Image.LANCZOS)
    A = lambda im_, b: np.asarray(im_.filter(ImageFilter.GaussianBlur(b)) if b else im_, np.float32) / 255
    core, g1, g2, g3, s, s1 = A(m, 0), A(m, 2), A(m, 7), A(m, 20), A(sp, 0), A(sp, 2.5)
    blue, cyan = np.array([.0, .35, 1.0]), np.array([.2, .7, 1.0])
    lay = g3[..., None] * blue * 2.4 + g2[..., None] * blue * 2.2 + g1[..., None] * cyan * 1.4 + core[..., None] * np.array([.45, .85, 1.0]) + s[..., None] * cyan + s1[..., None] * blue * 1.4
    fr = np.asarray(im.convert("RGB"), np.float32) / 255
    fr = fr * (1 - .35 * np.clip(g3 * 2.5, 0, 1)[..., None])  # nur atrofini biroz to'qlash: ko'k yaxshi ko'rinadi
    return Image.fromarray((np.clip(1 - (1 - fr) * (1 - np.clip(lay, 0, 1)), 0, 1) * 255).astype(np.uint8))
def text_on(im, txt, c, ang, size, col=(185, 20, 30)):
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
    t = Image.new("RGBA", (size * len(txt), size * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    tw = d.textlength(txt, font=f); d.text(((t.width - tw) / 2, size * .4), txt, font=f, fill=col + (235,))
    t = t.rotate(ang, resample=Image.BICUBIC, expand=True); im = im.convert("RGBA")
    im.alpha_composite(t, (int(c[0] - t.width / 2), int(c[1] - t.height / 2))); return im.convert("RGB")
src, out, kind = sys.argv[1], sys.argv[2], sys.argv[3]
im = Image.open(src).convert("RGB")
if kind == "k2":  # ikkala savatning tashqi chizig'i
    L = bez([(150, 1292), (175, 1255), (240, 1232), (322, 1226), (410, 1232), (470, 1252), (492, 1290), (478, 1345), (462, 1410), (440, 1460), (390, 1478), (320, 1482), (250, 1478), (200, 1462), (178, 1410), (163, 1345), (150, 1292)])
    R = bez([(941, 1236), (880, 1224), (790, 1218), (705, 1232), (655, 1262), (642, 1300), (660, 1360), (682, 1420), (715, 1452), (790, 1464), (870, 1460), (941, 1446)])
    im = neon(im, [L, R])
elif kind == "k3b":
    im = text_on(im, "NASIYA", (184, 245), 3, 29)
    im = neon(im, [[(104, 130), (252, 139), (268, 372), (103, 368), (104, 130)]])
elif kind == "k4a":  # quti: tashqi chiziq + old qirralar
    O = [(172, 1238), (575, 1093), (872, 1182), (870, 1355), (515, 1592), (172, 1500), (172, 1238)]
    E1 = [(172, 1238), (515, 1300), (872, 1182)]; E2 = [(515, 1300), (515, 1592)]
    im = neon(im, [O, E1, E2])
elif kind == "k4b":
    E1 = [(0, 1118), (700, 1392), (941, 1225)]; E2 = [(700, 1392), (680, 1672)]
    im = neon(im, [E1, E2])
elif kind == "k3a":  # TV qutisi; televizor ramkasidagi mayda yozuvni yashirish
    d = ImageDraw.Draw(im); d.rectangle([612, 828, 648, 837], fill=(28, 26, 28))
    O = [(436, 552), (862, 550), (941, 540)]; B = [(436, 552), (436, 890), (862, 893), (941, 905)]; V = [(862, 550), (862, 893)]
    im = neon(im, [O, B, V])
elif kind == "k9b":
    O = [(405, 1350), (650, 1295), (893, 1350), (890, 1500), (615, 1595), (408, 1520), (405, 1350)]
    E1 = [(405, 1350), (612, 1418), (893, 1350)]; E2 = [(612, 1418), (615, 1595)]
    im = neon(im, [O, E1, E2])
elif kind == "k10":  # quti: orqa qirra tuxum orqasidan o'tmaydi
    lines = [[(0, 1100), (395, 1065)], [(560, 1048), (645, 1035), (941, 1165)], [(0, 1100), (185, 1340), (941, 1205)], [(185, 1340), (195, 1672)], [(195, 1655), (941, 1522)]]
    im = neon(im, lines)
elif kind == "k11":
    im = neon(im, [[(528, 1258), (748, 1287), (880, 1250)], [(528, 1258), (535, 1392), (752, 1430), (880, 1392), (880, 1250)], [(748, 1287), (752, 1430)]])
im.save(out)

