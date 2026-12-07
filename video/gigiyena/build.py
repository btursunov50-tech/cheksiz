#!/usr/bin/env python3
"""«Qo'lingizni yuving» — kliplar ovozga moslanadi (ovoz 1.1x), soft cine, hook yozuvi, o'zbekcha subtitr.
1-bosqich: python3 video/gigiyena/build.py <work> [N]   → <work>/base.mp4 (ovozsiz, subtitrli) + <work>/voice.wav
2-bosqich: python3 video/gigiyena/build.py <work> mix <musiqa.mp3> <boshlanish_s> <chiqish.mp4>
N = nechta ovoz qatori (hozircha 13: 11a, 11b, 12 kliplari hali yo'q)."""
import os, sys, subprocess, re
D = os.path.dirname(os.path.abspath(__file__)); W0 = sys.argv[1]; os.makedirs(W0, exist_ok=True)
def run(c): subprocess.run(c, check=True)
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
SP = 1.1; GAP = 0.35
LY = ["To'xtang. Bir shifokor «qo'lingizni yuving» dedi. Uni jinnixonaga qamashdi.",
      "1847 yil. Bir kasalxonada yonma-yon ikki tug'ruq bo'limi bor edi.",
      "Birinchisida onalar bir necha baravar ko'p o'lardi. Ayollar u yerga tushmaslik uchun yolvorardi.",
      "Yosh shifokor Ignaz Semmelvays tushunolmadi: xona ham bir xil, dori ham bir xil. Unda nega?",
      "Javobni do'stining o'limi ko'rsatdi.",
      "Do'sti jasadni yorayotganda qo'lini kesib oldi va o'sha onalar o'lgan kasallikdan vafot etdi.",
      "Birinchi bo'limda shifokorlar ishlardi. Ular murdaxonadan chiqib, qo'lini yuvmasdan to'g'ri tug'ruqqa kirardi.",
      "Ikkinchisida doyalar ishlardi, ular murdaxonaga kirmasdi.",
      "Semmelvays bitta qoida qo'ydi: kirishdan oldin xlorli suvda qo'l yuvish. O'lim keskin kamaydi.",
      "Lekin hamkasblari kulishdi: «Janoblarning qo'li iflos bo'lmaydi!»",
      "Uni ishdan quvishdi. 1865 yilda aldov bilan jinnixonaga olib borishdi.",
      "Ikki haftadan keyin qo'lidagi yaradan qoni zaharlanib vafot etdi. Onalarni o'ldirgan o'sha kasallikdan.",
      "Yigirma yildan keyin olimlar mikroblarni isbotladi. Bugun dunyo uni haq deb tan oladi.",
      "Bizning bobolarimiz esa buni asrlar oldin bilgan: «Poklik imonning yarmidir».",
      "Ibn Sino hammomni sog'liqning bir qismi deb yozgan. Hammomlarimiz asrlar davomida ishlagan.",
      "Qoida oddiy: ovqatdan oldin, ko'chadan va hojatxonadan keyin sovun bilan yigirma soniya yuving. Barmoq orasi va tirnoq ostini unutmang.",
      "Qo'lni to'g'ri yuvish, uyni tozalash yoki qachon shifokorga borishni bilmoqchimisiz? @sahiychishopbot ga yozing, bosqichma-bosqich tushuntiradi.",
      "Siz-chi? Uyga kirib birinchi nima qilasiz? Izohga yozing!"]
sys.path.insert(0, D); from tarjima import T
LANG = os.environ.get("GIG_LANG", "uz"); TX = T[LANG]
if LANG != "uz": LY = TX["LY"]
# qator → (klip, boshi, oxiri, FIT: True = sekinlashtirmay qirqish)
CL = {1: ("s1", 0, 7.9, True), 2: ("s2", 0, 7.9, True), 3: ("s3", 0, 7.9, True), 4: ("s4", 0, 7.9, False),
      5: ("s5a", 0, 3.53, False), 6: ("s5b", 0, 7.9, False), 7: ("s6a", 0, 8.2, False), 8: ("s6b", 1.2, 7.9, True),
      9: ("s7", 0, 7.9, True), 10: ("s8", 0, 7.9, True), 11: ("s9a", 0, 7.9, False), 12: ("s9b", 0, 7.9, False),
      13: ("s10", 1.5, 7.9, True), 14: ("s11a", 0, 7.9, False), 15: ("s11b", 0, 7.9, True), 16: ("s12", 0, 7.9, False)}

if len(sys.argv) > 2 and sys.argv[2] == "mix":
    # mix <work> mix mus1 start1 out [mus2 start2 qator]  — mus2 shu qatordan boshlanadi (2 s o'tish)
    import json
    mus, ms, out = sys.argv[3], float(sys.argv[4]), sys.argv[5]; TT = dur(f"{W0}/base.mp4")
    ins = ["-i", f"{W0}/base.mp4", "-i", f"{W0}/voice.wav", "-ss", str(ms), "-stream_loop", "1", "-i", mus]
    if len(sys.argv) > 6:
        mus2, ms2, ln2 = sys.argv[6], float(sys.argv[7]), int(sys.argv[8]); T2 = json.load(open(f"{W0}/starts.json"))[str(ln2)]
        ins += ["-ss", str(ms2), "-stream_loop", "1", "-i", mus2]
        m1 = f"[2:a]atrim=0:{T2+1:.2f},asetpts=PTS-STARTPTS,volume=0.32,afade=t=in:d=1.5,afade=t=out:st={T2-1:.2f}:d=2[m1];"
        m2 = (f"[3:a]atrim=0:{TT-T2+1:.2f},asetpts=PTS-STARTPTS,volume=0.32,afade=t=in:d=2,afade=t=out:st={TT-T2-1.5:.2f}:d=2.5,"
              f"adelay={int((T2-1)*1000)}:all=1[m2];[m1][m2]amix=inputs=2:duration=longest:normalize=0,apad=whole_dur={TT:.2f}[mu];")
        mfc = m1 + m2
    else:
        mfc = f"[2:a]atrim=0:{TT},asetpts=PTS-STARTPTS,volume=0.32,afade=t=in:d=1.5,afade=t=out:st={TT-2.5:.2f}:d=2.5[mu];"
    fc = (f"[1:a]aresample=48000,asplit=2[vo][sc];" + mfc +
          f"[mu][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];[vo][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14.5:TP=-1.2[au]")
    run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc, "-map", "0:v", "-map", "[au]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", f"{TT:.2f}", "-movflags", "+faststart", out])
    sys.exit()

N = int(sys.argv[2]) if len(sys.argv) > 2 else 13
FULL = N >= 18; STORYN = 17 if FULL else N
from PIL import Image, ImageDraw, ImageFilter, ImageFont
FB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FR = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; GOLD = (255, 214, 120)
def ctext(d, y, t_, f, col, sw=3): d.text(((1080 - d.textlength(t_, font=f)) / 2, y), t_, font=f, fill=col, stroke_width=sw, stroke_fill=(0, 0, 0))
def bot_png(path):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ctext(d, 250, TX["bot"][0], ImageFont.truetype(FB, 76), GOLD)
    d.rounded_rectangle([130, 400, 950, 980], 44, fill=(16, 20, 32, 230), outline=(60, 170, 255), width=5)
    d.text((200, 450), TX["bot"][1], font=ImageFont.truetype(FR, 36), fill=(150, 200, 255))
    for k, q in enumerate(TX["bot"][2]):
        y = 555 + k * 125; d.ellipse([200, y + 4, 256, y + 60], fill=(60, 200, 120)); d.text((211, y + 4), "✓", font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 46), fill="white")
        fs = 50
        while d.textlength(q, font=ImageFont.truetype(FB, fs)) > 620: fs -= 2
        d.text((280, y + (50 - fs) // 2), q, font=ImageFont.truetype(FB, fs), fill="white", stroke_width=2, stroke_fill=(0, 0, 0))
    ctext(d, 1060, TX["bot"][3], ImageFont.truetype(FR, 56), "white")
    m = Image.new("L", (1080, 1920), 0); dm = ImageDraw.Draw(m); f = ImageFont.truetype(FB, 80); t_ = "@sahiychishopbot"
    dm.text(((1080 - dm.textlength(t_, font=f)) / 2, 1140), t_, font=f, fill=255)
    glow = m.filter(ImageFilter.GaussianBlur(14)); blue = Image.new("RGBA", (1080, 1920), (40, 140, 255, 0)); blue.putalpha(glow)
    im = Image.alpha_composite(im, blue); im = Image.alpha_composite(im, blue)
    core = Image.new("RGBA", (1080, 1920), (225, 245, 255, 0)); core.putalpha(m); im = Image.alpha_composite(im, core); im.save(path)
segs, voice, t, subs, cuts = [], [], 0.0, [], []
for ln in range(1, STORYN + 1):
    vf = f"{W0}/v{ln}.wav"; run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/voice/{ln:02}_usta.wav", "-af", f"atempo={SP}", "-ar", "48000", vf])
    vd = dur(vf); L = round(vd + GAP, 3); voice.append((vf, t)); subs.append((t, t + vd, LY[ln - 1])); cuts.append(t); o = f"{W0}/seg{ln}.mp4"
    if ln == 17:  # bot kartasi: xira 12-klip ustida
        bot_png(f"{W0}/bot.png"); f = L / 7.9
        run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/clips/s12.mp4", "-loop", "1", "-i", f"{W0}/bot.png", "-filter_complex",
             f"[0:v]setpts={f:.4f}*(PTS-STARTPTS),fps=30,scale=1080:1920,setsar=1,boxblur=18:2,eq=brightness=-0.30,tpad=stop_mode=clone:stop_duration=1,trim=0:{L},setpts=PTS-STARTPTS[bg];"
             f"[bg][1:v]overlay=0:0:shortest=1,fade=t=in:d=0.3,format=yuv420p[v]", "-map", "[v]", "-t", str(L), "-r", "30", "-c:v", "libx264", "-crf", "18", "-preset", "fast", o])
        print(ln, "BOT", round(L, 2), flush=True); segs.append(o); t += L; continue
    c, a, b, fit = CL[ln]
    if fit and b - a > L: b = a + L
    f = L / (b - a)
    flt = (f"trim={a}:{b},setpts={f:.4f}*(PTS-STARTPTS)," + ("minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir," if f > 1.04 else "fps=30,") +
           f"tpad=stop_mode=clone:stop_duration=0.5,trim=0:{L},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p")
    if not (os.path.exists(o) and os.path.getsize(o) > 0 and abs(dur(o) - L) < 0.2): run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/clips/{c}.mp4", "-vf", flt, "-an", "-r", "30", "-c:v", "libx264", "-crf", "18", "-preset", "fast", o])
    print(ln, c, f"{f:.2f}x", round(L, 2), flush=True); segs.append(o); t += L
import json; json.dump({str(i + 1): x for i, x in enumerate(cuts)}, open(f"{W0}/starts.json", "w"))
STORY = t; TAIL = 0.0 if FULL else 1.5
open(f"{W0}/list.txt", "w").write("".join(f"file '{s}'\n" for s in segs))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W0}/list.txt", "-vf", f"tpad=stop_mode=clone:stop_duration={TAIL}", "-c:v", "libx264", "-crf", "17", "-preset", "fast", f"{W0}/v.mp4"])
run(["bash", f"{D}/../cine.sh", f"{W0}/v.mp4", f"{W0}/cine.mp4", " ".join(f"{x:.2f}" for x in cuts[1:])])
if FULL:  # avatar (18-qator savoli) + yakuniy karta
    sys.path.insert(0, os.path.join(D, "..", "..", ".claude", "skills", "video-yig")); from yig import avq_plate
    v18 = f"{W0}/v18.wav"; run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/voice/18_usta.wav", "-af", f"atempo={SP}", "-ar", "48000", v18])
    AV = max(3.0, dur(v18) + 0.6); voice.append((v18, STORY + 0.3)); avq_plate(TX["avq"], f"{W0}/avq.png")
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/../avatar.mp4", "-i", f"{W0}/avq.png", "-filter_complex",
         f"[0:v]split[p][q];[q]reverse[r];[p][r]concat=n=2:v=1,trim=0:{AV},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30,setsar=1[a];[a][1:v]overlay=0:1200:enable='gte(t,0.3)',format=yuv420p[v]",
         "-map", "[v]", "-c:v", "libx264", "-crf", "18", "-r", "30", f"{W0}/av.mp4"])
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/../end/end_{LANG}.mp4", "-vf", "fps=30,scale=1080:1920,setsar=1,format=yuv420p", "-an", "-c:v", "libx264", "-crf", "18", f"{W0}/end.mp4"])
    TT = STORY + AV + dur(f"{W0}/end.mp4")
else:
    TT = STORY + TAIL
# ovoz
ins = []; fc = []
for i, (vf, st) in enumerate(voice): ins += ["-i", vf]; fc.append(f"[{i}:a]adelay={int(st*1000)}|{int(st*1000)}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(voice))) + f"amix=inputs={len(voice)}:normalize=0,apad=whole_dur={TT:.2f}[v]")
run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", ";".join(fc), "-map", "[v]", "-ar", "48000", "-ac", "2", f"{W0}/voice0.wav"])
run(["bash", f"{D}/../sfx.sh", f"{W0}/voice0.wav", f"{W0}/voice.wav", " ".join(f"{x:.2f}" for x in cuts[1:] + ([STORY] if FULL else []))])
# subtitr
def a_(x): return f"0:{int(x // 60):02}:{x % 60:05.2f}"
def chunks(a, b, txt):
    parts = [p.strip() for p in re.split(r"(?<=[.!?:])\s+(?=[^a-z])", txt) if p.strip()]; out = []
    for p in parts:
        w = p.split(); out += [" ".join(w[:len(w) // 2]), " ".join(w[len(w) // 2:])] if len(w) > 9 else [p]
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
Style: S,Inter,56,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,4,1,2,70,70,340,1
Style: H,Inter,96,&H0000D7FF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,6,2,8,60,60,190,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ass += f"Dialogue: 1,{a_(0.2)},{a_(3.0)},H,,0,0,0,,{{\\fad(150,300)}}" + TX["hook"] + "\n"
allsub = [c for a, b, txt in subs for c in chunks(a, b, txt)]
for x, y, p in allsub: ass += f"Dialogue: 0,{a_(x)},{a_(y - .05)},S,,0,0,0,,{p}\n"
open(f"{W0}/sub.ass", "w").write(ass)
def s_(x): ms = int(round(x * 1000)); return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"
srt = allsub + ([(STORY + 0.3, STORY + AV, LY[17])] if FULL else [])
open(f"{W0}/gigiyena-{LANG}.srt", "w").write("".join(f"{i + 1}\n{s_(a)} --> {s_(b)}\n{x}\n\n" for i, (a, b, x) in enumerate(srt)))
if FULL:
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{W0}/cine.mp4", "-vf", f"subtitles={W0}/sub.ass,fps=30,format=yuv420p", "-t", f"{STORY:.2f}", "-c:v", "libx264", "-crf", "18", "-preset", "medium", f"{W0}/story.mp4"])
    open(f"{W0}/list2.txt", "w").write("".join(f"file '{W0}/{x}.mp4'\n" for x in ("story", "av", "end")))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W0}/list2.txt", "-c:v", "libx264", "-crf", "21", "-preset", "medium", "-pix_fmt", "yuv420p", f"{W0}/base.mp4"])
else:
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{W0}/cine.mp4", "-vf", f"subtitles={W0}/sub.ass,fade=t=out:st={TT-1.2:.2f}:d=1.2", "-t", f"{TT:.2f}",
         "-c:v", "libx264", "-crf", "21", "-preset", "medium", "-pix_fmt", "yuv420p", f"{W0}/base.mp4"])
print("ok", round(TT, 1), "story", round(STORY, 1))
