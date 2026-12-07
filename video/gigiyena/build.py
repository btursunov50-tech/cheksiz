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
# qator → (klip, boshi, oxiri, FIT: True = sekinlashtirmay qirqish)
CL = {1: ("s1", 0, 7.9, True), 2: ("s2", 0, 7.9, True), 3: ("s3", 0, 7.9, True), 4: ("s4", 0, 7.9, False),
      5: ("s5a", 0, 3.53, False), 6: ("s5b", 0, 7.9, False), 7: ("s6a", 0, 8.2, False), 8: ("s6b", 1.2, 7.9, True),
      9: ("s7", 0, 7.9, True), 10: ("s8", 0, 7.9, True), 11: ("s9a", 0, 7.9, False), 12: ("s9b", 0, 7.9, False),
      13: ("s10", 1.5, 7.9, True), 14: ("s11a", 0, 7.9, False), 15: ("s11b", 0, 7.9, False), 16: ("s12", 0, 7.9, False)}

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
segs, voice, t, subs, cuts = [], [], 0.0, [], []
for ln in range(1, N + 1):
    vf = f"{W0}/v{ln}.wav"; run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/voice/{ln:02}_usta.wav", "-af", f"atempo={SP}", "-ar", "48000", vf])
    vd = dur(vf); L = round(vd + GAP, 3); voice.append((vf, t)); subs.append((t, t + vd, LY[ln - 1])); cuts.append(t)
    c, a, b, fit = CL[ln]; o = f"{W0}/seg{ln}.mp4"
    if fit and b - a > L: b = a + L
    f = L / (b - a)
    flt = (f"trim={a}:{b},setpts={f:.4f}*(PTS-STARTPTS)," + ("minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir," if f > 1.04 else "fps=30,") +
           f"tpad=stop_mode=clone:stop_duration=0.5,trim=0:{L},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p")
    if not (os.path.exists(o) and os.path.getsize(o) > 0 and abs(dur(o) - L) < 0.2): run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/clips/{c}.mp4", "-vf", flt, "-an", "-r", "30", "-c:v", "libx264", "-crf", "18", "-preset", "fast", o])
    print(ln, c, f"{f:.2f}x", round(L, 2), flush=True); segs.append(o); t += L
import json; json.dump({str(i + 1): x for i, x in enumerate(cuts)}, open(f"{W0}/starts.json", "w"))
TT = t + 1.5  # oxirida 1.5 s jim (keyingi qism hali yo'q)
open(f"{W0}/list.txt", "w").write("".join(f"file '{s}'\n" for s in segs))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W0}/list.txt", "-vf", "tpad=stop_mode=clone:stop_duration=1.5", "-c:v", "libx264", "-crf", "17", "-preset", "fast", f"{W0}/v.mp4"])
run(["bash", f"{D}/../cine.sh", f"{W0}/v.mp4", f"{W0}/cine.mp4", " ".join(f"{x:.2f}" for x in cuts[1:])])
# ovoz
ins = []; fc = []
for i, (vf, st) in enumerate(voice): ins += ["-i", vf]; fc.append(f"[{i}:a]adelay={int(st*1000)}|{int(st*1000)}[a{i}]")
fc.append("".join(f"[a{i}]" for i in range(len(voice))) + f"amix=inputs={len(voice)}:normalize=0,apad=whole_dur={TT:.2f}[v]")
run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", ";".join(fc), "-map", "[v]", "-ar", "48000", "-ac", "2", f"{W0}/voice0.wav"])
run(["bash", f"{D}/../sfx.sh", f"{W0}/voice0.wav", f"{W0}/voice.wav", " ".join(f"{x:.2f}" for x in cuts[1:])])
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
ass += f"Dialogue: 1,{a_(0.2)},{a_(3.0)},H,,0,0,0,,{{\\fad(150,300)}}TO'XTANG!\\NQO'LINGIZNI YUVING\n"
allsub = [c for a, b, txt in subs for c in chunks(a, b, txt)]
for x, y, p in allsub: ass += f"Dialogue: 0,{a_(x)},{a_(y - .05)},S,,0,0,0,,{p}\n"
open(f"{W0}/sub.ass", "w").write(ass)
def s_(x): ms = int(round(x * 1000)); return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"
open(f"{W0}/gigiyena-uz.srt", "w").write("".join(f"{i + 1}\n{s_(a)} --> {s_(b)}\n{x}\n\n" for i, (a, b, x) in enumerate(allsub)))
run(["ffmpeg", "-v", "error", "-y", "-i", f"{W0}/cine.mp4", "-vf", f"subtitles={W0}/sub.ass,fade=t=out:st={TT-1.2:.2f}:d=1.2", "-t", f"{TT:.2f}",
     "-c:v", "libx264", "-crf", "21", "-preset", "medium", "-pix_fmt", "yuv420p", f"{W0}/base.mp4"])
print("ok", round(TT, 1))
