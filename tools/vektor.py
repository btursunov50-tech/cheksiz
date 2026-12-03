"""Rasm → SVG vektor (bepul vtracer, MIT). Logo xizmati uchun: mijozning xira/kichik logotipini tiniq vektorga aylantiradi.
O'rnatish: pip install vtracer   (egasi ruxsat berdi, 2026-12-03)
Ishlatish:
  python3 tools/vektor.py logo.png logo.svg            # rangli (kam rang, toza)
  python3 tools/vektor.py logo.png logo.svg --bir      # bitta rang (shakl), uchqun/shovqin tozalanadi
"""
import sys, vtracer
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
if "--bir" in sys.argv:
    im = Image.open(src).convert("L"); s = max(1, 1800 // max(im.size))
    im = im.resize((im.width * s, im.height * s), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2))
    thr = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--chegara=")), 110))
    g = im.point(lambda v: 255 if v > thr else 0).filter(ImageFilter.MinFilter(15)).filter(ImageFilter.MaxFilter(15)).point(lambda v: 0 if v > 128 else 255)
    tmp = out + ".tmp.png"; g.save(tmp)
    vtracer.convert_file(tmp, out, vtracer.Config(clustering="binary", filter_speckle=300, mode="spline", corner_threshold=120, length_threshold=10, splice_threshold=60))
    import os; os.remove(tmp)
else:
    vtracer.convert_file(src, out, vtracer.Config(filter_speckle=12, color_precision=4, layer_difference=32, mode="spline", corner_threshold=90, length_threshold=6))
print("ok", out)
