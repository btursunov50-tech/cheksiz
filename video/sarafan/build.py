#!/usr/bin/env python3
"""«Sarafan radio» — to'liq video: kliplar ovozga moslanadi (ovoz 1.1x), 7-sahna doska kodda (chalk.py), oyat kartalari,
«3 javobdan 1» belgisi, 3 savol, bot kartasi, avatar, yakuniy karta, subtitr, musiqa ostida.
LANG_V=uz|ru|en python3 video/sarafan/build.py <work> → <work>/sarafan_<lang>.mp4 (+ .srt)"""
import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); W0 = sys.argv[1]; os.makedirs(W0, exist_ok=True)
sys.path.insert(0, D); from chalk import chalk
def run(c): subprocess.run(c, check=True)
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
SP = 1.1; GAP = 0.35; LANG = os.environ.get("LANG_V", "uz")
LY = {
 "uz": ["To'xtang! Bu xabarni ulashishdan oldin shuni ko'ring.",
        "Bir kuni mahallada gap tarqaldi: «Karim akaning do'konidagi go'sht buzuq ekan».",
        "Bir odam aytdi. Ikkinchisi ishondi. Uchinchisi boshqasiga yetkazdi. Kechqurun gap butun mahallaga yoyildi.",
        "Hech kim go'shtni ko'rmagan edi. Lekin hamma «hamma gapiryapti-ku» dedi.",
        "Qur'oni Karimda aytiladi: «Ba'zi gumonlar gunohdir. Bir-biringizning aybingizni qidirmang va g'iybat qilmang».",
        "Nega odamlar ko'rmagan narsasiga ishonadi? 1951 yilda psixolog Solomon Ash buni tekshirgan.",
        "U odamlarga uchta chiziqni ko'rsatib, qaysi biri namunaga teng ekanini so'radi. Javob juda oson edi.",
        "Lekin xonadagi boshqalar ataylab noto'g'ri javob aytdi. Va har uch javobdan biri ko'pchilik ortidan ketdi. O'z ko'zi bilan ko'rib turgan bo'lsa ham.",
        "Karim akaning mahallasida ham xuddi shunday bo'ldi: ko'pchilikning ovozi dalilning o'rnini egalladi.",
        "Bir hafta o'tib ma'lum bo'ldi: gapni raqib do'kon tarqatgan ekan. Go'sht toza edi. Lekin mijozlar qaytmadi.",
        "Alloh taolo ogohlantiradi: «Agar sizga bir xabar kelsa, uni aniqlab ko'ring. Toki bilmasdan biror qavmga ziyon yetkazib, pushaymon bo'lib qolmang».",
        "«Bilmagan narsangga ergashma», deyilgan. Shuning uchun gapni ulashishdan oldin uch savol bering: kim aytdi? O'zi ko'rganmi? Dalil qayerda?",
        "Gapni tarqatish oson. Haqiqatni tekshirish esa mas'uliyat.",
        "Shubhali xabar keldimi? Uni @sahiychishopbot ga yuboring: qanday tekshirishni bosqichma-bosqich o'rgatadi.",
        "Siz-chi? Oxirgi marta qaysi gapga ishonib, keyin yolg'on chiqdi? Izohga yozing!"],
 "ru": ["Стоп! Прежде чем переслать это сообщение, посмотрите вот это.",
        "Однажды по махалле пошёл слух: «В лавке Карим-аки мясо испорченное».",
        "Один сказал. Второй поверил. Третий передал дальше. К вечеру слух облетел всю махаллу.",
        "Никто этого мяса не видел. Но все говорили: «Так ведь все говорят».",
        "В Священном Коране сказано: «Некоторые подозрения — грех. Не выискивайте недостатки друг друга и не злословьте».",
        "Почему люди верят тому, чего не видели? В 1951 году психолог Соломон Аш проверил это.",
        "Он показывал людям три линии и спрашивал, какая из них равна образцу. Ответ был очень простым.",
        "Но остальные в комнате нарочно отвечали неправильно. И каждый третий ответ следовал за большинством. Даже когда человек видел правду своими глазами.",
        "В махалле Карим-аки случилось то же самое: голос большинства занял место доказательства.",
        "Через неделю выяснилось: слух распустила лавка-конкурент. Мясо было чистым. Но покупатели не вернулись.",
        "Всевышний Аллах предупреждает: «Если к вам придёт весть, проверьте её, чтобы по неведению не причинить вреда людям и потом не раскаиваться».",
        "Сказано: «Не следуй тому, чего не знаешь». Поэтому прежде чем передать слух, задайте три вопроса: кто сказал? Видел ли он сам? Где доказательство?",
        "Распустить слух легко. А проверить правду — ответственность.",
        "Пришло подозрительное сообщение? Отправьте его @sahiychishopbot: бот пошагово научит, как его проверить.",
        "А вы? Когда вы в последний раз поверили слуху, а он оказался ложью? Напишите в комментариях!"],
 "en": ["Stop. Before you forward that message, watch this.",
        "One day a rumour spread through the neighbourhood: \"The meat at Karim's shop is spoiled.\"",
        "One person said it. A second believed it. A third passed it on. By evening the whole neighbourhood knew.",
        "Nobody had seen the meat. But everyone said: \"Well, everyone's talking about it.\"",
        "The Holy Quran says: \"Some suspicion is a sin. Do not look for each other's faults, and do not backbite.\"",
        "Why do people believe what they have never seen? In 1951, psychologist Solomon Asch tested it.",
        "He showed people three lines and asked which one matched the sample. The answer was very easy.",
        "But the others in the room gave the wrong answer on purpose. And one in three answers followed the majority. Even when people saw the truth with their own eyes.",
        "The same thing happened in Karim's neighbourhood: the voice of the many took the place of proof.",
        "A week later the truth came out: a rival shop had started the rumour. The meat was clean. But the customers never came back.",
        "Allah warns: \"If news comes to you, verify it, so that you do not harm people out of ignorance and then regret it.\"",
        "It is said: \"Do not follow what you have no knowledge of.\" So before you pass a rumour on, ask three questions: Who said it? Did they see it themselves? Where is the proof?",
        "Spreading a rumour is easy. Checking the truth is a responsibility.",
        "Got a suspicious message? Send it to @sahiychishopbot: it teaches you step by step how to check it.",
        "And you? When did you last believe a rumour that turned out to be false? Tell us in the comments!"]}[LANG]
T = {"uz": dict(hook="TO'XTANG!", q="Qur'oni Karimdan",
                v5=("Ba'zi gumonlar gunohdir. Bir-biringizning aybingizni qidirmang va g'iybat qilmang.", "Hujurot surasi, 12-oyat (ma'nosi)"),
                v11=("Agar sizga bir xabar kelsa, uni aniqlab ko'ring. Toki bilmasdan biror qavmga ziyon yetkazib, pushaymon bo'lib qolmang.", "Hujurot surasi, 6-oyat (ma'nosi)"),
                v12=("Bilmagan narsangga ergashma.", "Isro surasi, 36-oyat (ma'nosi)"),
                ash=("Har 3 javobdan 1 tasi", "ko'pchilik ortidan ketdi", "Solomon Ash, 1951"),
                qh="Ulashishdan oldin:", qs=["Kim aytdi?", "O'zi ko'rganmi?", "Dalil qayerda?"],
                bot=("Shubhali xabar keldimi?", "«Karim akaning go'shti buzuq ekan! Hammaga tarqating!!!»", "TEKSHIRILMAGAN", "Bot tekshirishni o'rgatadi:", "Yuboring:"),
                avq="Siz-chi?|Oxirgi marta qaysi gapga ishonib, keyin yolg'on chiqdi?|Izohga yozing!"),
     "ru": dict(hook="СТОП!", q="Из Священного Корана",
                v5=("Некоторые подозрения — грех. Не выискивайте недостатки друг друга и не злословьте.", "Сура «аль-Худжурат», аят 12 (смысл)"),
                v11=("Если к вам придёт весть, проверьте её, чтобы по неведению не причинить вреда людям и потом не раскаиваться.", "Сура «аль-Худжурат», аят 6 (смысл)"),
                v12=("Не следуй тому, чего не знаешь.", "Сура «аль-Исра», аят 36 (смысл)"),
                ash=("Каждый 3-й ответ", "следовал за большинством", "Соломон Аш, 1951"),
                qh="Прежде чем переслать:", qs=["Кто сказал?", "Видел ли он сам?", "Где доказательство?"],
                bot=("Пришло подозрительное сообщение?", "«У Карим-аки мясо испорченное! Перешлите всем!!!»", "НЕ ПРОВЕРЕНО", "Бот научит проверять:", "Отправьте:"),
                avq="А вы?|Когда вы в последний раз поверили слуху, а он оказался ложью?|Напишите в комментариях!"),
     "en": dict(hook="STOP!", q="From the Holy Quran",
                v5=("Some suspicion is a sin. Do not look for each other's faults, and do not backbite.", "Al-Hujurat 49:12 (meaning)"),
                v11=("If news comes to you, verify it, so that you do not harm people out of ignorance and then regret it.", "Al-Hujurat 49:6 (meaning)"),
                v12=("Do not follow what you have no knowledge of.", "Al-Isra 17:36 (meaning)"),
                ash=("1 in 3 answers", "followed the majority", "Solomon Asch, 1951"),
                qh="Before you share:", qs=["Who said it?", "Did they see it?", "Where is the proof?"],
                bot=("Got a suspicious message?", "\"Karim's meat is spoiled! Send this to everyone!!!\"", "UNVERIFIED", "The bot teaches you to check:", "Send it to:"),
                avq="And you?|When did you last believe a rumour that turned out to be false?|Tell us in the comments!")}[LANG]
FB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FR = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F = lambda f, s: ImageFont.truetype(f, s)
GOLD = (255, 214, 120)
def wrap(d, txt, f, maxw):
    out, cur = [], ""
    for w in txt.split():
        s = (cur + " " + w).strip()
        if d.textlength(s, font=f) <= maxw: cur = s
        else: out.append(cur); cur = w
    return out + [cur]
def ctext(d, y, t, f, col, sw=3):
    d.text(((1080 - d.textlength(t, font=f)) / 2, y), t, font=f, fill=col, stroke_width=sw, stroke_fill=(0, 0, 0))

def verse_png(path, quote, ref, label=None, y0=430):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fq = F(FS, 60); lines = wrap(d, "«" + quote.strip("«»\"") + "»", fq, 880)
    h = (110 if label else 40) + len(lines) * 84 + 110
    d.rounded_rectangle([60, y0, 1020, y0 + h], 40, fill=(10, 12, 20, 200), outline=(200, 160, 80, 230), width=3)
    y = y0 + 40
    if label: ctext(d, y, label, F(FR, 42), (230, 230, 230), 0); y += 70
    for l in lines: ctext(d, y, l, fq, GOLD, 2); y += 84
    ctext(d, y + 25, ref, F(FR, 40), (215, 200, 170), 0)
    im.save(path)

def ash_png(path):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([140, 150, 940, 640], 40, fill=(10, 12, 20, 215), outline=(200, 160, 80, 230), width=3)
    for i, cx in enumerate((350, 540, 730)):
        col = (240, 80, 70) if i == 2 else (235, 235, 235)
        d.ellipse([cx - 45, 200, cx + 45, 290], fill=col); d.rounded_rectangle([cx - 75, 300, cx + 75, 430], 50, fill=col)
    a, b, c = T["ash"]
    ctext(d, 460, a, F(FB, 60), GOLD, 2); ctext(d, 530, b, F(FR, 46), "white", 2); ctext(d, 590, c, F(FR, 30), (190, 190, 190), 0)
    im.save(path)

def q_png(path, n):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y0 = 1180; d.rounded_rectangle([110, y0, 970, y0 + 420], 36, fill=(10, 12, 20, 215), outline=(200, 160, 80, 230), width=3)
    ctext(d, y0 + 28, T["qh"], F(FR, 44), (230, 230, 230), 0)
    for i in range(n):
        y = y0 + 110 + i * 98; f = F(FB, 62)
        d.ellipse([170, y + 2, 240, y + 72], fill=GOLD); n_ = str(i + 1)
        d.text((205 - d.textlength(n_, font=F(FB, 48)) / 2, y + 8), n_, font=F(FB, 48), fill=(20, 20, 20))
        d.text((270, y), T["qs"][i], font=f, fill="white", stroke_width=2, stroke_fill=(0, 0, 0))
    im.save(path)

def bot_png(path):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    title, msg, stamp, teach, send = T["bot"]
    for i, l in enumerate(wrap(d, title, F(FB, 70), 980)): ctext(d, 230 + i * 86, l, F(FB, 70), GOLD)
    d.rounded_rectangle([140, 430, 940, 1090], 44, fill=(16, 20, 32, 235), outline=(60, 170, 255), width=5)
    d.rounded_rectangle([190, 480, 890, 700], 30, fill=(38, 46, 66))
    y = 505
    for l in wrap(d, msg, F(FR, 44), 640): d.text((220, y), l, font=F(FR, 44), fill="white"); y += 58
    st = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); ds = ImageDraw.Draw(st); fs = F(FB, 50)
    w = ds.textlength(stamp, font=fs); ds.rounded_rectangle([540 - w / 2 - 30, 715, 540 + w / 2 + 30, 795], 14, outline=(255, 80, 70), width=6)
    ds.text((540 - w / 2, 726), stamp, font=fs, fill=(255, 80, 70)); im = Image.alpha_composite(im, st.rotate(-4, center=(540, 755))); d = ImageDraw.Draw(im)
    d.text((200, 830), teach, font=F(FR, 40), fill=(150, 200, 255))
    for i, q in enumerate(T["qs"]): d.text((220, 890 + i * 62), "✓  " + q, font=F(FB, 46), fill="white")
    ctext(d, 1170, send, F(FR, 56), "white")
    m = Image.new("L", (1080, 1920), 0); dm = ImageDraw.Draw(m); f = F(FB, 92); t = "@sahiychishopbot"
    dm.text(((1080 - dm.textlength(t, font=f)) / 2, 1250), t, font=f, fill=255)
    glow = m.filter(ImageFilter.GaussianBlur(14)); blue = Image.new("RGBA", (1080, 1920), (40, 140, 255, 0)); blue.putalpha(glow)
    im = Image.alpha_composite(im, blue); im = Image.alpha_composite(im, blue)
    core = Image.new("RGBA", (1080, 1920), (225, 245, 255, 0)); core.putalpha(m); im = Image.alpha_composite(im, core)
    im.save(path)

# har qator: [(manba, boshi, oxiri, davomiylik yoki None = qolgani)]; manba: klip | "BLUR:klip" | "CHALK:draw|final" | "BOT"
CL = {1: [("s1", 0, 3.0, None)], 2: [("s2_v3", 0, 7.9, None)], 3: [("s3", 0, 3.7, 3.7), ("s3b_v2", 2.0, 5.7, None)],
      4: [("s4", 0, 7.9, None)], 5: [("BLUR:s4", 0, 7.9, None)], 6: [("s6", 0, 5.5, None)], 7: [("CHALK:draw", 0, 0, None)],
      8: [("s8", 0, 7.9, 10.1), ("CHALK:final", 0, 0, None)], 9: [("s9_v2", 0, 5.4, None)], 10: [("s10_v2", 0, 7.9, None)],
      11: [("s11", 0, 7.9, 7.9), ("BLUR:s3b_v2", 0, 4.4, None)], 12: [("BLUR:s3b_v2", 4.4, 7.9, 3.6), ("s12", 0, 7.9, None)],
      13: [("s13", 0, 6.8, None)], 14: [("BOT", 0, 0, None)]}
FIX = {13: 6.8}            # 13-qator: tugma bosiladi, ekran bo'shaydi, Usta jilmayadi — ovozdan keyin jim pauza
FIT = {2: 1, 4: 1, 12: 1}          # klipni qator uzunligigacha qirqish (sekinlashtirmasdan)
segs, voice, t, subs, starts = [], [], 0.0, [], {}
for ln in range(1, 15):
    vf = f"{W0}/v{ln}.wav"; run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/voice/{ln:02}_usta.wav", "-af", f"atempo={SP}", "-ar", "48000", vf])
    vd = dur(vf); L = max(vd + GAP, FIX.get(ln, 0)); voice.append((vf, t)); starts[ln] = (t, vd); subs.append((t, t + vd, LY[ln - 1]))
    used = sum(x[3] for x in CL[ln] if x[3])
    for k, (c, a, b, dd) in enumerate(CL[ln]):
        d = round(dd if dd else L - used, 3); o = f"{W0}/seg{ln}_{k}.mp4"
        if ln in FIT: b = min(b, a + d)
        if c.startswith("CHALK"):
            if not (os.environ.get("CACHE") and os.path.exists(o)): chalk(o, d, c.split(":")[1])
        elif c == "BOT" or c.startswith("BLUR"):
            src = "s3b_v2" if c == "BOT" else c.split(":")[1]
            if c == "BOT": a, b = 0, 7.9
            f = d / (b - a); ov = f"{W0}/bot.png" if c == "BOT" else None
            if ov: bot_png(ov)
            flt = f"[0:v]trim={a}:{b},setpts={f:.4f}*(PTS-STARTPTS),fps=30,scale=1080:1920,setsar=1,boxblur=18:2,eq=brightness=-0.30,tpad=stop_mode=clone:stop_duration=1,trim=0:{d},setpts=PTS-STARTPTS"
            if ov: run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/clips/{src}.mp4", "-loop", "1", "-i", ov, "-filter_complex", flt + "[bg];[bg][1:v]overlay=0:0:shortest=1,fade=t=in:d=0.3,format=yuv420p[v]",
                       "-map", "[v]", "-t", str(d), "-r", "30", "-c:v", "libx264", "-crf", "18", "-preset", "fast", o])
            else: run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/clips/{src}.mp4", "-filter_complex", flt + ",format=yuv420p[v]", "-map", "[v]", "-t", str(d), "-r", "30", "-c:v", "libx264", "-crf", "18", "-preset", "fast", o])
        else:
            f = d / (b - a)
            flt = (f"trim={a}:{b},setpts={f:.4f}*(PTS-STARTPTS)," + ("minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir," if f > 1.04 else "fps=30,") +
                   f"tpad=stop_mode=clone:stop_duration=0.5,trim=0:{d},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p")
            if not (os.environ.get("CACHE") and os.path.exists(o)): run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/clips/{c}.mp4", "-vf", flt, "-an", "-r", "30", "-c:v", "libx264", "-crf", "18", "-preset", "fast", o])
            print(ln, c, f"{f:.2f}x", flush=True)
        segs.append(o)
    t += L
sys.path.insert(0, os.path.join(D, "..", "..", ".claude", "skills", "video-yig")); from yig import avq_plate
v15 = f"{W0}/v15.wav"; run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/voice/15_usta.wav", "-af", f"atempo={SP}", "-ar", "48000", v15])
AV = max(3.0, dur(v15) + 0.6); voice.append((v15, t + 0.3)); avq_plate(T["avq"], f"{W0}/avq.png")
run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/../avatar.mp4", "-i", f"{W0}/avq.png", "-filter_complex",
     f"[0:v]split[p][q];[q]reverse[r];[p][r]concat=n=2:v=1,trim=0:{AV},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30,setsar=1[a];[a][1:v]overlay=0:1200:enable='gte(t,0.3)',format=yuv420p[v]",
     "-map", "[v]", "-c:v", "libx264", "-crf", "18", "-r", "30", f"{W0}/av.mp4"])
run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/../end/end_{LANG}.mp4", "-vf", "fps=30,scale=1080:1920,setsar=1,format=yuv420p", "-an", "-c:v", "libx264", "-crf", "18", f"{W0}/end.mp4"])
segs += [f"{W0}/av.mp4", f"{W0}/end.mp4"]; STORY = t; TT = t + AV + dur(f"{W0}/end.mp4")
open(f"{W0}/list.txt", "w").write("".join(f"file '{s}'\n" for s in segs))
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W0}/list.txt", "-c", "copy", f"{W0}/v.mp4"])

# ustki qatlamlar (boshi, oxiri, png)
s5, s8, s11, s12 = starts[5][0], starts[8][0], starts[11][0], starts[12][0]
verse_png(f"{W0}/v5.png", *T["v5"], label=T["q"]); verse_png(f"{W0}/v11.png", *T["v11"], label=T["q"]); verse_png(f"{W0}/v12.png", *T["v12"], label=T["q"], y0=560)
ash_png(f"{W0}/ash.png"); [q_png(f"{W0}/q{n}.png", n) for n in (1, 2, 3)]
q1, q2, q3 = 6.65 / SP, 7.9 / SP, 9.28 / SP      # 12-qatordagi savollar (jimlik bo'yicha topilgan)
OV = [(s5 + 0.2, s5 + starts[5][1] + 0.3, "v5"), (s8 + 5.0, s8 + 10.05, "ash"), (s11 + 3.6, s11 + starts[11][1] + 0.3, "v11"),
      (s12 + 0.05, s12 + 3.5, "v12"), (s12 + q1 - 0.1, s12 + q2 - 0.1, "q1"), (s12 + q2 - 0.1, s12 + q3 - 0.1, "q2"), (s12 + q3 - 0.1, starts[13][0], "q3")]
# subtitrlar: oyat kartasi va savollar paytida yashiriladi
def a_(x): return f"0:{int(x // 60):02}:{x % 60:05.2f}"
def chunks(a, b, txt):
    import re
    parts = [p.strip() for p in re.split(r"(?<=[.!?:])\s+(?=[^a-z])", txt) if p.strip()]
    out = []
    for p in parts:
        w = p.split()
        out += [" ".join(w[:len(w) // 2]), " ".join(w[len(w) // 2:])] if len(w) > 12 else [p]
    tot = sum(len(x) for x in out); res, x = [], a
    for p in out: y = x + (b - a) * len(p) / tot; res.append((x, y, p)); x = y
    return res
SUBV = []
for i, (a, b, txt) in enumerate(subs):
    ln = i + 1
    for x, y, p in chunks(a, b, txt):
        if ln == 5 and x > a + 1.0: continue
        if ln == 11 and x > a + 3.4: continue
        if ln == 11: y = min(y, a + 3.6)
        if ln == 12 and (x < a + 3.0 or x > a + q1 - 0.3): continue
        SUBV.append((x, y, p))
ass = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Inter,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,4,1,2,70,70,330,1
Style: H,Inter,110,&H0000D7FF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,6,2,8,60,60,170,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ass += f"Dialogue: 1,{a_(0.2)},{a_(2.9)},H,,0,0,0,,{{\\fad(150,300)}}{T['hook']}\n"
for x, y, p in SUBV: ass += f"Dialogue: 0,{a_(x)},{a_(y - .05)},S,,0,0,0,,{p}\n"
open(f"{W0}/sub.ass", "w").write(ass)
def s_(x): ms = int(round(x * 1000)); return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"
allsub = [c for a, b, txt in subs for c in chunks(a, b, txt)] + [(STORY + 0.3, STORY + AV, LY[14])]
open(f"{W0}/sarafan-{LANG}.srt", "w").write("".join(f"{i + 1}\n{s_(a)} --> {s_(b)}\n{txt}\n\n" for i, (a, b, txt) in enumerate(allsub)))

MUS = os.environ.get("MUS", f"{D}/../korish/music/Nocturnal_Tension.mp3")
ins = ["-i", f"{W0}/v.mp4"]; fc = []
for i, (vf, st) in enumerate(voice): ins += ["-i", vf]; fc.append(f"[{i + 1}:a]adelay={int(st * 1000)}|{int(st * 1000)}[a{i}]")
n = len(voice); ins += ["-stream_loop", "1", "-i", MUS]; mi = n + 1
for j, (a, b, p) in enumerate(OV): ins += ["-loop", "1", "-t", f"{TT:.2f}", "-i", f"{W0}/{p}.png"]
fc.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0,aresample=48000,asplit=2[vo][sc]")
fc.append(f"[{mi}:a]atrim=0:{TT},volume=0.32,afade=t=in:d=1.5,afade=t=out:st={TT - 2}:d=2[mu]")
fc.append("[mu][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md]")
fc.append("[vo][md]amix=inputs=2:normalize=0,loudnorm=I=-14.5:TP=-1.2[au]")
prev = "[0:v]"
for j, (a, b, p) in enumerate(OV):
    fc.append(f"[{mi + 1 + j}:v]format=rgba,fade=t=in:st={a:.2f}:d=0.3:alpha=1,fade=t=out:st={b - 0.3:.2f}:d=0.3:alpha=1[o{j}]")
    fc.append(f"{prev}[o{j}]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[w{j}]"); prev = f"[w{j}]"
fc.append(f"{prev}subtitles={W0}/sub.ass[v]")
run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[au]", "-t", f"{TT:.2f}",
     "-c:v", "libx264", "-crf", "21", "-preset", "medium", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", f"{W0}/sarafan_{LANG}.mp4"])
print("ok", round(TT, 1), "story", round(STORY, 1))
