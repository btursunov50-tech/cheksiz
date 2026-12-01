"""Kuzgi obida rasmini qishga aylantiradi (kodda): sariq-to'q sariq barglar → qor/qirov, umumiy sovuq rang, ufqda iliq tong nuri qoladi.
python3 qishla.py kuz/registon.jpg qish/registon.jpg"""
import sys
import numpy as np
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB"); a = np.asarray(im, np.float32) / 255
hsv = np.asarray(im.convert("HSV"), np.float32) / 255; h, s, v = hsv[..., 0] * 360, hsv[..., 1], hsv[..., 2]
H, W = v.shape; yy = np.linspace(0, 1, H)[:, None] * np.ones((1, W))
# barg niqobi: to'q sariq-sariq, to'yingan (osmon va quyosh atrofi emas: osmon och va kam to'yingan)
leaf = np.clip((s - .5) / .2, 0, 1) * np.clip(1 - np.abs(h - 28) / 30, 0, 1) * np.clip((v - .25) / .2, 0, 1)
leaf = np.asarray(Image.fromarray((leaf * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)), np.float32) / 255
ground = np.clip((yy - .71) / .05, 0, 1)  # yo'lak/maydon: qor qoplami
leaf = np.maximum(leaf, ground * .82)
lum = .3 * a[..., 0] + .59 * a[..., 1] + .11 * a[..., 2]
# qor: oq-ko'kish, barg teksturasi yorug'ligi saqlanadi
snow = np.stack([.86 + .14 * lum, .9 + .1 * lum, .97 + .03 * lum], -1) * (0.78 + 0.3 * lum[..., None])
snow = np.clip(snow, 0, 1)
b = a * (1 - leaf[..., None]) + snow * leaf[..., None]
# qolgan qism: sovuqroq, kam to'yingan
gray = (.3 * b[..., 0] + .59 * b[..., 1] + .11 * b[..., 2])[..., None]
b = gray + (b - gray) * .72
cool = np.array([.93, .98, 1.07]); b = b * cool
# osmon: tepada ko'kish, ufqda iliq tong nuri
sky = np.clip(1 - yy / .55, 0, 1)[..., None] * (1 - leaf[..., None]) * np.clip((lum[..., None] - .55) / .3, 0, 1)
b = b * (1 - .25 * sky) + np.array([.72, .82, .95]) * .25 * sky
# yengil tuman va qirov porlashi
b = np.clip(b * .97 + .04, 0, 1)
glow = np.asarray(Image.fromarray((np.clip(leaf * lum, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6)), np.float32)[..., None] / 255
b = 1 - (1 - b) * (1 - glow * np.array([.12, .14, .18]))
Image.fromarray((np.clip(b, 0, 1) * 255).astype(np.uint8)).save(out, quality=94)
