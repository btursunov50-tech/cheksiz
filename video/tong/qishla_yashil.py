"""Yozgi/bahorgi obida suratini qishga aylantiradi: yashil o't va daraxtlar → qor, yerga qor qoplami, sovuq rang, kulrang osmon qoladi.
python3 qishla_yashil.py <kirish.jpg> <chiqish.jpg>"""
import sys
import numpy as np
from PIL import Image, ImageFilter
im = Image.open(sys.argv[1]).convert("RGB"); a = np.asarray(im, np.float32) / 255
hsv = np.asarray(im.convert("HSV"), np.float32) / 255; h, s, v = hsv[..., 0] * 360, hsv[..., 1], hsv[..., 2]
H, W = v.shape; yy = np.linspace(0, 1, H)[:, None] * np.ones((1, W))
lum = .3 * a[..., 0] + .59 * a[..., 1] + .11 * a[..., 2]
green = np.clip((s - .18) / .2, 0, 1) * np.clip(1 - np.abs(h - 95) / 55, 0, 1)            # o't, daraxt
flowers = np.clip((s - .45) / .2, 0, 1) * np.clip(1 - np.abs(h - 45) / 20, 0, 1) * np.clip((yy - .75) / .05, 0, 1)  # sariq gullar
m = np.maximum(green, flowers)
m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
# yo'lak va maydon: yengil qor qatlami (plitka chiziqlari ko'rinib turadi)
pave = np.clip((yy - .80) / .05, 0, 1) * (1 - m) * (.6 + .4 * np.clip((lum - .45) / .3, 0, 1))
snow = np.clip(np.stack([.88 + .12 * lum, .92 + .08 * lum, .98 + .02 * lum], -1) * (.82 + .25 * lum[..., None]), 0, 1)
b = a * (1 - m[..., None]) + snow * m[..., None]
b = b * (1 - .55 * pave[..., None]) + snow * .55 * pave[..., None]
gray = (.3 * b[..., 0] + .59 * b[..., 1] + .11 * b[..., 2])[..., None]
b = gray + (b - gray) * .78
b = np.clip(b * np.array([.95, .99, 1.06]) + .02, 0, 1)
Image.fromarray((b * 255).astype(np.uint8)).save(sys.argv[2], quality=94)
