# «Sarafan radio» — boshlang'ich kadrlar (ChatGPT), 9:16 → rasm_sahifa.html
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, "..", "..", ".claude", "skills", "promptlar")); from sahifa import page
STYLE = ("Style: warm hand-painted storybook illustration with a soft painterly 3D look, exactly the same drawing style as the attached reference images, gentle warm light, "
         "an Uzbek mahalla (neighbourhood) setting. Only 2–3 main colours in the frame: warm yellow, dark green and brick red. "
         "No text, no letters, no numbers, no logos, no watermark, no ring or circle of light above or behind any head.")
KA = "Karim aka (from the attached Karim reference: broad face, short grey-black beard, white doppi, dark green shirt with rolled sleeves, white apron with thin red stripes)"
JA = "Usta (from the attached Usta reference: a man of about 40 with a short dark beard and mustache, a black-and-white Chust doppi, a long dark chapan robe with a gold ornamental border over a light shirt, a brick-red sash; no lantern in this scene)"
G1 = "Gossip man: a thin middle-aged man with a black mustache, a grey jacket and a brown doppi"
G2 = "his friend: a plump older man with a white beard in a dark blue chapan robe and a black-and-white doppi"
OLD = ("1951 style: a plain classroom with a dark green chalkboard; the people wear 1950s suits and ties; muted warm colours. "
       "Nobody in the frame is a real or famous person; the researcher is only seen from behind")
RK, RJ = ("web/ref_karim.webp", "ref_karim.png — Karim aka"), ("web/ref_usta.webp", "ref_usta.png — Usta")
S = [
 ("1", "1", "To'xtang! Bu xabarni ulashishdan oldin shuni ko'ring.", [RJ], "Usta yaqin planda, telefonga qarab to'xtagan.",
  f"Close-up of {JA} sitting on a bench in a mahalla street in the evening, looking down at his smartphone, about to share a message: his thumb is moving down toward the screen, his face still relaxed. The screen faces him and glows softly; we do not see the screen."),
 ("2", "2", "Bir kuni mahallada gap tarqaldi: «Karim akaning do'konidagi go'sht buzuq ekan».", [], "Mahalla ko'chasi: juft-juft odamlar bir-biriga shivirlaydi (zanjir).",
  "Wide shot of a sunny mahalla street with clay walls and wooden gates: along the street stand three separate pairs of people: in the nearest pair on the left, a woman in a headscarf whispers into the ear of another woman at a gate behind her hand; further right, two old men sit on a bench and two young men stand by a bicycle, still just talking normally. Long warm shadows."),
 ("3", "3", "Bir odam aytdi. Ikkinchisi ishondi. Uchinchisi boshqasiga yetkazdi…", [], "Choyxona so'risi: bir kishi ikkinchisining qulog'iga shivirlaydi; uzoqda Karim akaning do'koni.",
  f"Medium shot of a wooden tapchan at a mahalla teahouse under a big tree. {G1} has just leaned toward {G2} and starts whispering into his ear behind his hand; the friend still holds his tea bowl and listens with a calm face. A teapot and two full tea bowls on the tapchan. Far in the background across the street: a small butcher shop with a green awning and an open door, no signs."),
 ("3b", "3", "…Kechqurun gap butun mahallaga yoyildi.", [], "Kechqurun: derazalarda telefon chiroqlari, gap uydan uyga.",
  "Wide shot of the same mahalla at dusk from a low rooftop: only two or three windows are lit, with a person holding a glowing phone inside; most windows are still dark. Deep blue sky, warm window light."),
 ("4", "4", "Hech kim go'shtni ko'rmagan edi. Lekin hamma «hamma gapiryapti-ku» dedi.", [RK], "Odamlar do'kon yonidan o'tib, boshqa tomonga burilib ketadi; Karim aka peshtaxtada hayron.",
  f"Medium-wide shot of a small clean butcher shop with a green awning, seen from the street: {KA} stands behind his counter with fresh red meat, looking surprised and a little hurt. On the left edge of the frame two women with empty shopping bags are walking toward the shop, still a few steps away, looking at it. No signs, no price tags."),
 ("6", "6", "Nega odamlar ko'rmagan narsasiga ishonadi? 1951 yilda psixolog Solomon Ash buni tekshirgan.", [], "1951: tajriba xonasi, olim orqasi bilan doska oldida.",
  f"{OLD}. Medium-wide shot: a researcher in a grey 1950s suit stands with his back to the camera at the chalkboard, holding a piece of chalk; seven young men in suits sit in a row at a long wooden table facing the board. The chalkboard is still empty."),
 ("7", "7", "U odamlarga uchta chiziqni ko'rsatib… Javob juda oson edi.", [], "Doska yaqin planda: chapda bitta chiziq, o'ngda uchta chiziq (harflarni kodda qo'shaman).",
  f"{OLD}. Close-up of the dark green chalkboard: on the left one single white vertical chalk line; on the right three white vertical chalk lines of clearly different heights, the middle one exactly as tall as the left line, the other two clearly shorter and longer. Nothing else written on the board, no letters, no numbers."),
 ("8", "8", "Lekin xonadagi boshqalar ataylab noto'g'ri javob aytdi… O'z ko'zi bilan ko'rib turgan bo'lsa ham.", [], "Stol: 6 kishi bir tomonga qaraydi, chetdagi yigit ikkilanib, qo'shnilariga qaraydi.",
  f"{OLD}. Medium shot along the table: six young men in suits sit in a row, and EVERY man has a clearly different face and look: one is blond with a thin face, one is plump with short black hair, one has red hair and freckles, one is bald-headed with a small mustache, one has wavy brown hair and a long nose — no two faces are alike; on the left side of the board there is one white chalk line and on the right three lines of different heights; the five men on the left look confidently at the board with their mouths open as if answering together; the last young man on the right, with round glasses and neat brown hair, looks at the board, then sideways at the others, his eyebrows drawn together in doubt, biting his lip."),
 ("9", "9", "Karim akaning mahallasida ham xuddi shunday bo'ldi: ko'pchilikning ovozi dalilning o'rnini egalladi.", [RK], "Do'kon bo'm-bo'sh, Karim aka yolg'iz peshtaxtada.",
  f"Medium shot inside the small butcher shop: {KA} stands alone behind his counter with fresh meat, his hands resting on the counter, looking at the empty street through the open door with a sad tired face. The shop is clean and bright but empty; a fly-free glass case. No signs, no price tags."),
 ("10", "10", "Bir hafta o'tib ma'lum bo'ldi: gapni raqib do'kon tarqatgan ekan. Go'sht toza edi. Lekin mijozlar qaytmadi.", [RK], "Sanitar shifokor oq xalatda qog'oz beradi (faqat yashil «✓» muhr), Karim aka uni oladi; do'kon baribir bo'sh.",
  f"Medium shot in the butcher shop: a woman sanitary inspector in a white coat and a white cap holds out a sheet of paper toward {KA} with only a big green check-mark stamp on it and a few faint grey lines (no readable text); Karim aka's hands are just reaching for it. Through the door the street is still empty."),
 ("11", "11", "Alloh taolo ogohlantiradi: «Agar sizga bir xabar kelsa, uni aniqlab ko'ring…»", [], "Gap tarqatgan ikki kishi ko'chaning narigi tomonida, bo'sh do'konga uyalib qarab turibdi.",
  f"Medium-wide shot from across the street: {G1} and {G2} stand side by side on the pavement, looking at the small empty butcher shop with the green awning; they have just stopped and look at the shop, their faces turning serious. Evening light, long shadows."),
 ("12", "12", "«Bilmagan narsangga ergashma»… uch savol bering: kim aytdi? O'zi ko'rganmi? Dalil qayerda?", [RJ], "Usta skameykada telefonga qarab o'ylanadi (1-kadr davomi).",
  f"Medium shot of {JA} on the same mahalla bench in the evening, holding his phone, has just lifted his eyes from the phone and looks ahead, thinking, his free hand resting on his knee. Warm street lamp light."),
 ("13", "13", "Gapni tarqatish oson. Haqiqatni tekshirish esa mas'uliyat.", [RJ], "Qo'llar va telefon yaqin planda: ekranda ikki oddiy tugma (yashil strelka, qizil ✕), barmoq qizilga yaqinlashyapti.",
  f"Close-up over the shoulder of {JA}: his hands hold the phone; the screen shows only two big plain round buttons, a green arrow button and a red cross button, nothing else on the screen; his thumb hovers between the two buttons, not touching either yet. Warm evening light."),
]
import importlib.util
_sp = importlib.util.spec_from_file_location("vp", os.path.join(D, "video_promptlar.py")); _v = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_v)
VID = {n: p for n, c, p in _v.S}
DONE = {"1", "2", "3", "3b", "4", "6", "7", "9", "10", "11", "12", "13", "8"}  # tasdiqlangan, faqat 9:16 ga kengaytiriladi
EXT = ("Extend this exact image to a tall vertical 9:16 format. Keep everything that is already in the picture exactly the same: the same people, faces, clothes, poses, "
       "colours and painting style, nothing moved or redrawn. Only add more of the same scene: more sky and tree leaves at the top and more ground at the bottom, so the image becomes tall. "
       "No text, no letters, no logos, no watermark, no new people, no ring or circle of light above or behind any head.")
ext_cards = [dict(num=n, title=f"{n}-kadr — 9:16 ga kengaytirish (ChatGPT)", shot=f"web/k{n}_3x4.webp", shotcap=f"k{n}_3x4.png — shu rasmni ChatGPT'ga yuklang (chatda)",
                  whatlbl="Nima qilinadi", what="Rasm tasdiqlandi, lekin 3:4 chiqqan. Shu rasmni yuklab, tepasi va pastini qo'shib 9:16 qilishni so'rang.", prompt=EXT) for n in ("1", "2", "3", "3b", "4", "10")]
cards = ext_cards + [dict(num=n, title=f"{n}-kadr — rasm (ChatGPT), 9:16 (tik)", refs=r, whatlbl=f"Ovoz ({ln}-qator): {v}", what=w + "  →  VIDEODA: " + VID.get(n, "").split(". ", 1)[-1],
              prompt="Vertical 9:16 image. " + ("Use the attached reference images for the faces and clothes. " if r else "") + f"{p} " + (STYLE if r else STYLE.replace(", exactly the same drawing style as the attached reference images", "")))
         for n, ln, v, r, w, p in S if n not in DONE]
page("Sarafan radio rasmlari", "«Sarafan radio» — <em>boshlang'ich kadrlar</em>",
     "13 ta kadr, har biri sahna BOSHLANADIGAN payt. ChatGPT'da 9:16 ni tanlang, chapdagi namunani (ref_karim.png / ref_usta.png — chatda) biriktiring. 5, 14, 15-qatorlar (oyat, bot, avatar) kodda qilinadi.",
     cards, os.path.join(D, "rasm_sahifa.html"))
print(len(cards))
