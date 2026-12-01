#!/usr/bin/env python3
"""«Ikki dehqon» — ko'rib chiqish versiyasi (1–8-qatorlar): kliplar ovozga moslanadi, ovoz 1.1x, musiqa ostida, o'zbekcha subtitr, hook yozuvi.
python3 video/dehqon/preview.py <work> → <work>/dehqon_preview.mp4"""
import os, sys, subprocess
D = os.path.dirname(os.path.abspath(__file__)); W0 = sys.argv[1]; os.makedirs(W0, exist_ok=True)
def run(c): subprocess.run(c, check=True)
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
SP = 1.1; GAP = 0.35
LY = {1: "Diqqat, diqqat! Ikki dehqon bir xil tovuq bilan boshladi. O'n yildan keyin biri ferma egasi, biri esa hamon o'sha-o'sha.",
      2: "Ikkalasining imkoniyati bir xil edi. Shodmon ham, Sobir ham tuxumni bozorda sotardi.",
      3: "Shodmon tushgan pulni o'sha kuniyoq sarflardi: ovqatga, kundalik xarajatga, «oyiga atigi» nasiyaga. Ertasi kuni yana shu ish. Yillar o'tdi, hayoti o'zgarmadi.",
      4: "Sobir ham sotardi, lekin har gal bir qismini ajratib qo'yardi. O'sha tuxumlardan jo'ja ochirdi. Jo'jalar tovuq bo'ldi, tovuqlar ko'paydi.",
      5: "Yillar o'tib, u katta parranda fermasi qurdi, ishchilar yolladi va daromadining bir qismini yana ishga tikdi.",
      6: "Qishloq shivirlay boshladi: «U boyib ketdi. Bu adolatsizlik!»",
      7: "Shodmon fermaga borib so'radi: «Biz bir xil boshlagan edik. Boylikning siri nimada?»",
      8: "Sobir jilmaydi: «Sen tuxumni faqat pulga aylantirding. Men esa uni yangi imkoniyatga aylantirdim. Pul topishning o'zi kam, uni qanday ishlatishni ham bilish kerak.»",
      9: "Kambag'allikning sababi har doim ham mehnat qilmaslik emas. Ba'zan inson bor imkoniyatini faqat bugun uchun sarflaydi. Boylik ko'p pul topishda emas, topganingdan ertangi kun uchun ham foydalanishda.",
      10: "O'sha kechasi Shodmon birinchi marta bitta tuxumni ertaga uchun ajratib qo'ydi.",
      11: "Unutmang: pul siz uchun ishlasin, siz faqat pul uchun yashamang!",
      12: "Maoshingizni yeb qo'yadigan nasiya taklifi keldimi? Uni @sahiychishopbot ga yuboring: aslida qancha to'lashingizni hisoblab beradi.",
      13: "Siz-chi? Daromadingizning qancha qismini ertangi kun uchun ajratasiz? Izohga yozing!"}
from PIL import Image, ImageDraw, ImageFilter
FB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FR = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
def bot_png(path):
    F = lambda f, s: __import__("PIL.ImageFont", fromlist=["x"]).truetype(f, s)
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def ct(y, t, f, col): d.text(((1080 - d.textlength(t, font=f)) / 2, y), t, font=f, fill=col, stroke_width=3, stroke_fill=(0, 0, 0))
    ct(250, "Nasiya taklifi keldimi?", F(FB, 74), (255, 215, 0))
    d.rounded_rectangle([170, 420, 910, 1060], 48, fill=(16, 20, 32, 235), outline=(60, 170, 255), width=5)
    d.text((220, 465), "Misol hisob", font=F(FR, 40), fill=(150, 200, 255))
    rows = [("Oyiga", "450 000 so'm"), ("Muddat", "× 12 oy"), ("Jami", "5 400 000 so'm"), ("Naqd narxi", "4 000 000 so'm")]
    y = 545
    for a, b in rows:
        d.text((220, y), a, font=F(FR, 46), fill=(230, 230, 230)); d.text((860 - d.textlength(b, font=F(FB, 46)), y), b, font=F(FB, 46), fill="white"); y += 88
    d.line([(220, y + 5), (860, y + 5)], fill=(90, 100, 130), width=3)
    d.text((220, y + 30), "Ortiqcha", font=F(FB, 46), fill=(255, 90, 90)); t = "+1 400 000 so'm"; d.text((860 - d.textlength(t, font=F(FB, 46)), y + 30), t, font=F(FB, 46), fill=(255, 90, 90))
    ct(1160, "Yuboring:", F(FR, 56), "white")
    # neon @sahiychishopbot
    m = Image.new("L", (1080, 1920), 0); dm = ImageDraw.Draw(m); f = F(FB, 92); t = "@sahiychishopbot"
    dm.text(((1080 - dm.textlength(t, font=f)) / 2, 1250), t, font=f, fill=255)
    glow = m.filter(ImageFilter.GaussianBlur(14)); blue = Image.new("RGBA", (1080, 1920), (40, 140, 255, 0)); blue.putalpha(glow)
    im = Image.alpha_composite(im, blue); im = Image.alpha_composite(im, blue)
    core = Image.new("RGBA", (1080, 1920), (225, 245, 255, 0)); core.putalpha(m); im = Image.alpha_composite(im, core)
    im.save(path)
# har qatorga: [(klip, boshi, oxiri, ulush)]
CL = {1: [("s1a", 0, 7.93, .68), ("s1b", 0, 3.4, .32)], 2: [("s2", 0, 7.93, 1)], 3: [("s3a", 0, 6.4, .45), ("s3b", 0, 7.93, .55)],
      4: [("s4a", 0, 7.93, .5), ("s4b", 0, 7.93, .5)], 5: [("s5", 0, 7.93, 1)], 6: [("s6", 0, 7.93, 1)], 7: [("s7", 0, 3.1, 1)], 8: [("s8a", 0, 7.93, .55), ("s8b", 0, 7.93, .45)], 9: [("s9a", 0, 7.93, .5), ("s9b", 0, 7.93, .5)], 10: [("s10", 0, 7.93, 1)], 11: [("s11_v2", 0, 7.93, 1)], 12: [("BOT", 0, 0, 1)]}
segs, voice, t, subs = [], [], 0.0, []
for ln in range(1, 13):
    vf = f"{W0}/v{ln}.wav"; run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/voice/{ln:02}_usta.wav", "-af", f"atempo={SP}", "-ar", "48000", vf])
    L = dur(vf) + GAP; voice.append((vf, t)); subs.append((t, t + L - GAP, LY[ln]))
    for k, (c, a, b, sh) in enumerate(CL[ln]):
        d = round(L * sh, 3); o = f"{W0}/seg{ln}_{k}.mp4"
        if c == "BOT":
            bot_png(f"{W0}/bot.png")
            run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/clips/s3b.mp4", "-loop", "1", "-i", f"{W0}/bot.png", "-filter_complex",
                 f"[0:v]setpts={d / 7.93:.4f}*PTS,fps=30,scale=1080:1920,setsar=1,boxblur=18:2,eq=brightness=-0.32[bg];[bg][1:v]overlay=0:0:shortest=1,fade=t=in:d=0.3,trim=0:{d},setpts=PTS-STARTPTS,format=yuv420p[v]",
                 "-map", "[v]", "-t", str(d), "-r", "30", "-c:v", "libx264", "-crf", "18", "-preset", "fast", o])
            segs.append(o); continue
        f = d / (b - a)
        flt = (f"trim={a}:{b},setpts={f:.4f}*(PTS-STARTPTS)," + ("minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir," if f > 1.04 else "fps=30,") +
               f"tpad=stop_mode=clone:stop_duration=0.5,trim=0:{d},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p")
        if not os.environ.get("CACHE") or not os.path.exists(o): run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/clips/{c}.mp4", "-vf", flt, "-an", "-r", "30", "-c:v", "libx264", "-crf", "18", "-preset", "fast", o])
        segs.append(o); print(ln, c, f"{f:.2f}x", flush=True)
    t += L
sys.path.insert(0, os.path.join(D, "..", "..", ".claude", "skills", "video-yig")); from yig import avq_plate
v13 = f"{W0}/v13.wav"; run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/voice/13_usta.wav", "-af", f"atempo={SP}", "-ar", "48000", v13])
AV = max(3.0, dur(v13) + 0.6); voice.append((v13, t + 0.3))
avq_plate("Siz-chi?|Daromadingizning qancha qismini ertangi kun uchun ajratasiz?|Izohga yozing!", f"{W0}/avq.png")
run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/../avatar.mp4", "-i", f"{W0}/avq.png", "-filter_complex",
     f"[0:v]split[p][q];[q]reverse[r];[p][r]concat=n=2:v=1,trim=0:{AV},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30,setsar=1[a];[a][1:v]overlay=0:1200:enable='gte(t,0.3)',format=yuv420p[v]",
     "-map", "[v]", "-c:v", "libx264", "-crf", "18", "-r", "30", f"{W0}/av.mp4"])
run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/../end/end_uz.mp4", "-vf", "fps=30,scale=1080:1920,setsar=1,format=yuv420p", "-an", "-c:v", "libx264", "-crf", "18", f"{W0}/end.mp4"])
segs += [f"{W0}/av.mp4", f"{W0}/end.mp4"]; STORY = t; t += AV + dur(f"{W0}/end.mp4")
T = t
open(f"{W0}/list.txt", "w").write("".join(f"file '{s}'\n" for s in segs))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W0}/list.txt", "-c", "copy", f"{W0}/v.mp4"])
def a_(x): return f"0:{int(x // 60):02}:{x % 60:05.2f}"
ass = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Inter,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,4,1,2,70,70,330,1
Style: H,Inter,96,&H0000D7FF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,6,2,8,60,60,170,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ass += f"Dialogue: 1,{a_(0.2)},{a_(3.0)},H,,0,0,0,,{{\\fad(150,300)}}DIQQAT, DIQQAT!\n"
for a, b, txt in subs[:-1]:  # uzun qatorni 2 bo'lakka
    w = txt.split(); parts = [" ".join(w[:len(w) // 2]), " ".join(w[len(w) // 2:])] if len(w) > 14 else [txt]
    step = (b - a) / len(parts)
    for i, p in enumerate(parts): ass += f"Dialogue: 0,{a_(a + i * step)},{a_(a + (i + 1) * step - .05)},S,,0,0,0,,{p}\n"
open(f"{W0}/sub.ass", "w").write(ass)
MUS = os.environ.get("MUS", f"{D}/music/4-freemusicforvideo-ethnic-tribal-jungle-music-495619.mp3"); MSS = os.environ.get("MSS", "0")
ins = ["-i", f"{W0}/v.mp4"]; fc = []
for i, (vf, st) in enumerate(voice): ins += ["-i", vf]; fc.append(f"[{i + 1}:a]adelay={int(st * 1000)}|{int(st * 1000)}[a{i}]")
n = len(voice); ins += ["-ss", MSS, "-i", MUS]
fc.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0,aresample=48000,asplit=2[vo][sc]")
fc.append(f"[{n + 1}:a]atrim=0:{T},volume=0.30,afade=t=in:d=1.5,afade=t=out:st={T - 2}:d=2[mu]")
fc.append("[mu][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md]")
fc.append("[vo][md]amix=inputs=2:normalize=0,loudnorm=I=-14.5:TP=-1.2[au]")
fc.append(f"[0:v]subtitles={W0}/sub.ass[v]")
run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[au]", "-t", f"{T:.2f}",
     "-c:v", "libx264", "-crf", "21", "-preset", "medium", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", f"{W0}/dehqon_full.mp4"])
print("ok", round(T, 1))
