#!/usr/bin/env python3
"""«Sog'liq kartasi» yig'ish.
python3 video/sogliq/build.py <work> [N] [--music fayl.mp3:boshlanish_s]
N = nechta ovoz qatori (ko'rib chiqish uchun, masalan 5 ≈ 44 s). Kesimlar SSENARIY.md dagi rejaga mos."""
import os, sys, re, subprocess, json
import numpy as np
from scipy import ndimage
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(D))
W0 = os.path.abspath(sys.argv[1]); os.makedirs(W0, exist_ok=True)
N = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 14
MUSIC = sys.argv[sys.argv.index("--music") + 1] if "--music" in sys.argv else None
MV = 0.32  # egasi (2026-12-10) A variantni tanladi: Dutar's Whisper 3:17 dan (video/robot/music/dutars_whisper.mp3:197)
def run(c): subprocess.run(c, check=True)
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
GAP = 0.3
LY = [("J", "Bobo, bir marta yashaymiz-ku! Yigirma yoshda soat o'nda uxlaymanmi?"),
      ("B", "Hamma kechasi uchda uxlasa, sen ham uchda uxlaysanmi? Hamma quduqqa sakrasa-chi?"),
      ("B", "Bolam, ichib turgan energetiging haqida keyinroq aytib beraman. Sen hozir qarz olyapsan. Juda qimmat foizga. Shuni bilasanmi?"),
      ("B", "O'n sakkiz yoshda hammaga jimgina bitta karta beriladi: sog'liq kartasi. Limiti katta, foizi yo'qdek."),
      ("B", "Uyqusiz kechalar, shirin ichimlik, kechki fast-fud: hammasi shu kartadan. Tana hozircha kechiradi."),
      ("B", "Boshqalar esa «xasis»: har kuni bir tanga tashlaydi. Yetti-sakkiz soat uyqu, bir litr suv, ertalabki yugurish."),
      ("J", "Ular rosa zerikarli-ku!"),
      ("B", "Tomchi-tomchi ko'l bo'lur, bolam."),
      ("B", "O'ttiz beshda imtiyozli davr tugaydi. Kollektorlar keladi: bel og'rig'i, uchinchi qavatda hansirash, nonushta o'rniga dori."),
      ("B", "Keyin zal, parhez sotib oladi. Lekin kech: faqat foizini to'laydi."),
      ("B", "«Zerikarli»lar esa keshbekini sarflaydi. Mana men, yetmishda ham nevaralarim bilan to'p tepaman!"),
      ("B", "Sog'lik — tuman boylik. Hayot va sog'likni senga Yaratguvchi va ota-onang omonat qilib bergan."),
      ("B", "Kun tartibini tuzolmayapsizmi? @sahiychishopbot ga yozing: uyqu, suv va harakat uchun oddiy reja tuzib beradi."),
      ("B", "Siz-chi? Kechasi soat nechada uxlaysiz? Izohga yozing!")]
HOOK = "Bir marta yashaymiz-ku!"
LANG = os.environ.get("SOG_LANG", "uz")
BOT = ["Kun tartibi kerakmi?", "Botga yozing, reja tuzib beradi:", ["Uyqu: qachon yotish", "Suv: kuniga qancha", "Harakat: oddiy reja"], "Bepul, o'zbekcha"]
AVQ = "Siz-chi?|Kechasi soat nechada uxlaysiz?|Izohga yozing!"
if LANG != "uz":
    sys.path.insert(0, D); from tarjima import T
    LY = [(w, x) for (w, _), x in zip(LY, T[LANG]["LY"])]; HOOK = T[LANG]["hook"]; BOT = T[LANG]["bot"]; AVQ = T[LANG]["avq"]
# qator -> bo'laklar (klip, boshi, oxiri, nisbiy sekinlik). Butun qator ovoz uzunligiga bitta koeffitsiyent bilan moslanadi.
# «fit»: True bo'lsa klip sekinlashtirilmaydi, ovozga kerakli joyida qirqiladi.
PL = {1: ([("s01", 0, 7.9, 1)], True), 2: ([("s02", 0, 7.9, 1)], True),
      3: ([("s03a", 0, 7.63, 1), ("s03b", 6.0, 7.9, 1.8)], False),
      4: ([("s04_allah", 0, 7.5, 1)], False),
      5: ([("s05b_fix", 1.75, 7.0, 1), ("s05", 0, 5.0, 1)], False),
      6: ([("s06a", 0, 1.2, 1), ("s06c", 0, 1.05, 1.8), ("s06a", 6.0, 7.2, 1), ("s06b", 0, 6.6, 1)], True),
      7: ([("s07", 0, 3.0, 1)], False), 8: ([("s08", 0, 6.5, 1)], False),
      9: ([("s09a", 2.6, 7.4, 1), ("s09b", 0, 5.5, 1)], False),
      10: ([("s10", 0, 3.9, 1), ("s10b", 3.5, 6.8, 1)], False),
      11: ([("s11", 0, 3.1, 1), ("s11", 4.9, 7.9, 1)], False),
      12: ([("s12b_fix", 0, 7.9, 1)], False)}
CLINK = {6: 1}  # 6-qator: 2-bo'lakda (6c) tanga 1.0 s da tushadi

# --- tuzatilgan kliplar ---
def allah_clip(src, out):
    """4-sahna: neon ko'k «الله» yurak ichida, yurak bilan birga harakatlanadi (qizil rang bo'yicha kuzatiladi)."""
    if os.path.exists(out): return
    W, H = 720, 1280
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    fr = np.frombuffer(p, np.uint8).reshape(-1, H, W, 3)
    box = []
    for f in fr:
        r, g, b = f[..., 0].astype(int), f[..., 1].astype(int), f[..., 2].astype(int)
        m = ndimage.binary_opening((r > 200) & (g < 110) & (b < 100) & (r - g > 130), iterations=2)
        lab, n = ndimage.label(m); sz = ndimage.sum(m, lab, range(1, n + 1))
        ys, xs = np.nonzero(lab == np.argmax(sz) + 1)  # yurak = eng katta qizil dog'
        box.append((xs.min(), xs.max(), ys.min(), ys.max()))
    box = np.array(box, float); k = 2
    sm = np.array([box[max(0, i - k):i + k + 1].mean(0) for i in range(len(box))])
    font = ImageFont.truetype(os.path.join(D, "font", "amiri-arabic-700-normal.woff"), 200, layout_engine=ImageFont.Layout.RAQM)
    t0 = Image.new("L", (520, 420), 0); ImageDraw.Draw(t0).text((60, -40), "الله", font=font, fill=255, direction="rtl")
    t0 = t0.crop(t0.getbbox())
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-",
                            "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i, f in enumerate(fr):
        x0, x1, y0, y1 = sm[i]; hw = x1 - x0; t = i / 24
        a = min(1.0, max(0.0, (t - 1.0) / 0.6))
        im = Image.fromarray(f).convert("RGBA")
        if a > 0:
            tw = int(hw * 0.40); th = int(t0.height * tw / t0.width)
            m = t0.resize((tw, th), Image.LANCZOS)
            cx, cy = (x0 + x1) / 2, y0 + (y1 - y0) * 0.45
            L = Image.new("L", (W, H), 0); L.paste(m, (int(cx - tw / 2), int(cy - th / 2)))
            glow = L.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(min(255, v * 1.6 * a)))
            gl = Image.new("RGBA", (W, H), (30, 140, 255, 0)); gl.putalpha(glow); im = Image.alpha_composite(im, gl)
            core = Image.new("RGBA", (W, H), (205, 240, 255, 0)); core.putalpha(L.point(lambda v: int(v * a))); im = Image.alpha_composite(im, core)
        enc.stdin.write(np.asarray(im.convert("RGB")).tobytes())
    enc.stdin.close(); enc.wait()

def fixes():
    C = f"{D}/clips"
    allah_clip(f"{C}/s04.mp4", f"{W0}/s04_allah.mp4")
    if not os.path.exists(f"{W0}/s05b_fix.mp4"):  # Veo aylantirgan soat millarini 0-kadrdagi 3:00 holatida qotirish
        run(["ffmpeg", "-v", "error", "-y", "-i", f"{C}/s05b.mp4", "-frames:v", "1", f"{W0}/s05b_0.png"])
        run(["ffmpeg", "-v", "error", "-y", "-i", f"{C}/s05b.mp4", "-loop", "1", "-i", f"{W0}/s05b_0.png", "-filter_complex",
             "[1]crop=250:290:20:15[c];[0][c]overlay=20:15:shortest=1", "-an", "-c:v", "libx264", "-crf", "16", f"{W0}/s05b_fix.mp4"])
    if not os.path.exists(f"{W0}/s12b_fix.mp4"):  # bankadagi harfsiz naqshni xiralashtirish (2.0 s dan)
        run(["ffmpeg", "-v", "error", "-y", "-i", f"{C}/s12b.mp4", "-filter_complex",
             "[0]split[a][b];[b]crop=50:165:452:880,gblur=sigma=6[c];[a][c]overlay=452:880:enable='gte(t,2.0)'", "-an", "-c:v", "libx264", "-crf", "16", f"{W0}/s12b_fix.mp4"])
def src(c): return f"{W0}/{c}.mp4" if os.path.exists(f"{W0}/{c}.mp4") else f"{D}/clips/{c}.mp4"

# --- bot kartasi (13-qator) ---
FB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FR = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; GOLD = (255, 214, 120)
def ctext(d, y, t_, f, col, sw=3): d.text(((1080 - d.textlength(t_, font=f)) / 2, y), t_, font=f, fill=col, stroke_width=sw, stroke_fill=(0, 0, 0))
def bot_png(path):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ctext(d, 250, BOT[0], ImageFont.truetype(FB, 76), GOLD)
    d.rounded_rectangle([130, 400, 950, 980], 44, fill=(16, 20, 32, 230), outline=(60, 170, 255), width=5)
    d.text((200, 450), BOT[1], font=ImageFont.truetype(FR, 36), fill=(150, 200, 255))
    for k, q in enumerate(BOT[2]):
        y = 555 + k * 125; d.ellipse([200, y + 4, 256, y + 60], fill=(60, 200, 120))
        d.text((211, y + 4), "✓", font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 46), fill="white")
        d.text((280, y), q, font=ImageFont.truetype(FB, 50), fill="white", stroke_width=2, stroke_fill=(0, 0, 0))
    ctext(d, 1060, BOT[3], ImageFont.truetype(FR, 56), "white")
    m = Image.new("L", (1080, 1920), 0); dm = ImageDraw.Draw(m); f = ImageFont.truetype(FB, 80); t_ = "@sahiychishopbot"
    dm.text(((1080 - dm.textlength(t_, font=f)) / 2, 1140), t_, font=f, fill=255)
    glow = m.filter(ImageFilter.GaussianBlur(14)); blue = Image.new("RGBA", (1080, 1920), (40, 140, 255, 0)); blue.putalpha(glow)
    im = Image.alpha_composite(im, blue); im = Image.alpha_composite(im, blue)
    core = Image.new("RGBA", (1080, 1920), (225, 245, 255, 0)); core.putalpha(m); im = Image.alpha_composite(im, core); im.save(path)

fixes()
segs, voice, subs, cuts, extra_cuts, clinks, t = [], [], [], [], [], [], 0.0
for ln in range(1, min(N, 13) + 1):
    vf = f"{D}/audio/q{ln:02}.wav"; vd = dur(vf); L = round(vd + GAP, 3)
    voice.append((vf, t)); subs.append((t, t + vd, *LY[ln - 1])); cuts.append(t); o = f"{W0}/seg{ln:02}" + (f"_{LANG}" if ln == 13 else "") + ".mp4"
    if ln == 13:
        bot_png(f"{W0}/bot_{LANG}.png")
        run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/clips/s08.mp4", "-loop", "1", "-i", f"{W0}/bot_{LANG}.png", "-filter_complex",
             f"[0:v]fps=30,scale=1080:1920,setsar=1,boxblur=18:2,eq=brightness=-0.30,tpad=stop_mode=clone:stop_duration=2,trim=0:{L},setpts=PTS-STARTPTS[bg];"
             f"[bg][1:v]overlay=0:0:shortest=1,fade=t=in:d=0.3,format=yuv420p[v]", "-map", "[v]", "-t", str(L), "-r", "30", "-c:v", "libx264", "-crf", "18", "-preset", "fast", o])
        segs.append(o); t += L; continue
    pieces, fit = PL[ln]
    nat = sum((b - a) * k for _, a, b, k in pieces)
    if fit and nat > L:  # oxirgi bo'lakni qirqamiz
        c, a, b, k = pieces[-1]; over = nat - L; pieces = pieces[:-1] + [(c, a, b - over / k, k)]; nat = L
    f = L / nat; parts = []; tt = 0.0
    for j, (c, a, b, k) in enumerate(pieces):
        s = k * f; pd = (b - a) * s; po = f"{W0}/seg{ln:02}_{j}.mp4"
        if j: extra_cuts.append(t + tt)
        if ln in CLINK and j == CLINK[ln]: clinks.append(t + tt + 1.0 * s)
        flt = (f"trim={a}:{b},setpts={s:.4f}*(PTS-STARTPTS)," + ("minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1," if s > 1.04 else "fps=30,") +
               f"tpad=stop_mode=clone:stop_duration=0.3,trim=0:{pd:.3f},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p")
        if not (os.path.exists(po) and abs(dur(po) - pd) < 0.1):  # tayyor bo'lak qayta ishlanmaydi
            run(["ffmpeg", "-v", "error", "-y", "-i", src(c), "-vf", flt, "-an", "-r", "30", "-c:v", "libx264", "-crf", "17", "-preset", "fast", po])
        parts.append(po); tt += pd
        print(ln, c, f"{a}-{b}", f"{s:.2f}x", round(pd, 2), flush=True)
    open(f"{W0}/l{ln}.txt", "w").write("".join(f"file '{x}'\n" for x in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W0}/l{ln}.txt", "-c", "copy", o])
    segs.append(o); t += L
STORY = t; FULL = N >= 14; TAIL = 0.0 if FULL else 1.0
open(f"{W0}/list.txt", "w").write("".join(f"file '{s}'\n" for s in segs))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W0}/list.txt", "-vf", f"tpad=stop_mode=clone:stop_duration={TAIL}", "-c:v", "libx264", "-crf", "17", "-preset", "fast", f"{W0}/v.mp4"])
if FULL:  # avatar (14-qator savoli, Bobo ovozi) + yakuniy karta
    sys.path.insert(0, os.path.join(ROOT, ".claude", "skills", "video-yig")); from yig import avq_plate
    q14 = f"{D}/audio/q14.wav"; AV = max(3.0, dur(q14) + 0.6); voice.append((q14, STORY + 0.3))
    avq_plate(AVQ, f"{W0}/avq.png")
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{ROOT}/video/avatar.mp4", "-i", f"{W0}/avq.png", "-filter_complex",
         f"[0:v]split[p][q];[q]reverse[r];[p][r]concat=n=2:v=1,trim=0:{AV},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30,setsar=1[a];[a][1:v]overlay=0:1200:enable='gte(t,0.3)',format=yuv420p[v]",
         "-map", "[v]", "-c:v", "libx264", "-crf", "18", "-r", "30", f"{W0}/av.mp4"])
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{ROOT}/video/end/end_{LANG}.mp4", "-vf", "fps=30,scale=1080:1920,setsar=1,format=yuv420p", "-an", "-c:v", "libx264", "-crf", "18", f"{W0}/end.mp4"])
    TT = STORY + AV + dur(f"{W0}/end.mp4")
else:
    TT = STORY + TAIL
allc = sorted(cuts[1:] + extra_cuts)
run(["bash", f"{ROOT}/video/cine.sh", f"{W0}/v.mp4", f"{W0}/cine.mp4", " ".join(f"{x:.2f}" for x in allc)])

# ovoz: qatorlar + whoosh (kesimlarda) + tanga «chink»
ins, fc = [], []
for i, (vf, st) in enumerate(voice): ins += ["-i", vf]; fc.append(f"[{i}:a]aresample=48000,volume=0.89,adelay={int(st*1000)}|{int(st*1000)}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(voice))) + f"amix=inputs={len(voice)}:normalize=0,apad=whole_dur={TT:.2f}[v]")
run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", ";".join(fc), "-map", "[v]", "-ar", "48000", "-ac", "2", f"{W0}/voice0.wav"])
run(["bash", f"{ROOT}/video/sfx.sh", f"{W0}/voice0.wav", f"{W0}/voice1.wav", " ".join(f"{x:.2f}" for x in cuts[1:] + ([STORY] if FULL else []))])
if clinks:
    c0 = clinks[0]
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{W0}/voice1.wav", "-f", "lavfi", "-i", "sine=f=3100:d=0.5", "-f", "lavfi", "-i", "sine=f=4650:d=0.5", "-filter_complex",
         f"[1][2]amix=inputs=2,afade=t=out:st=0:d=0.45,volume=0.35,aresample=48000,adelay={int(c0*1000)}|{int(c0*1000)}[c];[0][c]amix=inputs=2:normalize=0:duration=first[o]",
         "-map", "[o]", f"{W0}/voice.wav"])
else:
    os.replace(f"{W0}/voice1.wav", f"{W0}/voice.wav")
if MUSIC:
    mf, ms = MUSIC.rsplit(":", 1)
    fc = (f"[1:a]atrim=0:{TT},asetpts=PTS-STARTPTS,afade=t=in:d=1.5,afade=t=out:st={TT-2.5:.2f}:d=2.5,volume={MV},aresample=48000,aformat=channel_layouts=stereo[mu];"
          f"[0:a]asplit[vo][sc];[mu][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];[vo][md]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14.5:TP=-1.2[au]")
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{W0}/voice.wav", "-ss", ms, "-i", mf, "-filter_complex", fc, "-map", "[au]", "-ar", "48000", f"{W0}/mix.wav"])
else:
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{W0}/voice.wav", "-af", "loudnorm=I=-14.5:TP=-1.2", "-ar", "48000", f"{W0}/mix.wav"])

# subtitr: Bobo oq, Jasur sariq; ilmoq yozuvi tepada
def a_(x): return f"0:{int(x // 60):02}:{x % 60:05.2f}"
def chunks(a, b, txt):
    parts = [p.strip() for p in re.split(r"(?<=[.!?:])\s+(?=[^a-z])", txt) if p.strip()]; out = []
    for p in parts:
        w = p.split(); out += [" ".join(w[:len(w) // 2]), " ".join(w[len(w) // 2:])] if len(w) > 7 else [p]
    tot = sum(len(x) for x in out); res, x = [], a
    for p in out: y = x + (b - a) * len(p) / tot; res.append((x, y, p)); x = y
    return res
ass = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: B,Inter,58,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,4,1,2,70,70,340,1
Style: J,Inter,58,&H0040E6FF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,4,1,2,70,70,340,1
Style: H,Inter,92,&H0000D7FF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,6,2,8,60,60,190,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ass += f"Dialogue: 1,{a_(0.2)},{a_(3.0)},H,,0,0,0,,{{\\fad(150,300)}}{HOOK}\n"
allsub = [(x, y, w, p) for a, b, w, txt in subs for x, y, p in chunks(a, b, txt)]
for x, y, w, p in allsub: ass += f"Dialogue: 0,{a_(x)},{a_(y - .05)},{w},,0,0,0,,{p}\n"
open(f"{W0}/sub.ass", "w").write(ass)
def s_(x): ms = int(round(x * 1000)); return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"
srt = [(x, y, p) for x, y, w, p in allsub] + ([(STORY + 0.3, STORY + AV, LY[13][1])] if FULL else [])
open(f"{W0}/sogliq-{LANG}.srt", "w").write("".join(f"{i + 1}\n{s_(a)} --> {s_(b)}\n{x}\n\n" for i, (a, b, x) in enumerate(srt)))
if FULL:
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{W0}/cine.mp4", "-vf", f"subtitles={W0}/sub.ass,fps=30,format=yuv420p", "-t", f"{STORY:.2f}", "-c:v", "libx264", "-crf", "18", "-preset", "medium", f"{W0}/story.mp4"])
    open(f"{W0}/list2.txt", "w").write("".join(f"file '{W0}/{x}.mp4'\n" for x in ("story", "av", "end")))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W0}/list2.txt", "-i", f"{W0}/mix.wav", "-map", "0:v", "-map", "1:a",
         "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-t", f"{TT:.2f}", "-movflags", "+faststart", f"{W0}/final_{LANG}.mp4"])
else:
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{W0}/cine.mp4", "-i", f"{W0}/mix.wav", "-vf", f"subtitles={W0}/sub.ass,fade=t=out:st={TT-1.0:.2f}:d=1.0",
         "-map", "0:v", "-map", "1:a", "-t", f"{TT:.2f}", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", f"{W0}/preview.mp4"])
json.dump({"cuts": cuts, "extra": extra_cuts, "story": STORY}, open(f"{W0}/times.json", "w"))
print("ok", round(TT, 1))
