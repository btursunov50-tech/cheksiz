# «Ikki dehqon» — 16 ta boshlang'ich kadr (ChatGPT), 9:16 → rasm_sahifa.html
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, "..", "..", ".claude", "skills", "promptlar")); from sahifa import page
STYLE = ("Style: warm hand-painted storybook illustration with a soft painterly 3D look, exactly the same drawing style, faces and clothes as the attached reference images, "
         "gentle warm light, an Uzbek countryside setting. Only 2–3 main colours in the frame: warm yellow, sky blue and brick red. "
         "No text, no letters, no numbers, no logos, no watermark, no ring or circle of light above or behind any head.")
SH = ("Shodmon (from the attached Shodmon reference: round face, thick black mustache, NO beard, faded sky-blue shirt with rolled sleeves, red cloth sash, dark grey loose trousers, "
      "worn brown shoes, dark navy doppi skullcap)")
SB = ("Sobir (from the attached Sobir reference: long oval face, short neat black beard, white shirt, brick-red quilted vest, blue cloth sash, brown loose trousers, black boots, "
      "black-and-white Chust doppi skullcap)")
RS, RB = ("web/ref_shodmon.webp", "ref_shodmon.png — Shodmon"), ("web/ref_sobir.webp", "ref_sobir.png — Sobir")
S = [
 ("1a", "1", "Diqqat, diqqat!…", [], "Kadr boshi: ustundagi eski karnay, ko'k osmon. Videoda kamera pastga tushib hovlilarni ko'rsatadi.",
  "Low-angle close-up of an old grey metal village loudspeaker horn mounted on a tall wooden pole, against a clear sky-blue morning sky; at the very bottom edge the flat clay rooftops and a tree top are just visible. No people."),
 ("1b", "1", "…biri ferma egasi, biri esa hamon o'sha-o'sha.", [RS, RB], "Ikki bir xil kichik hovli yonma-yon. Videoda o'ng hovli fermaga aylanadi.",
  f"High wide shot from above of two small neighbouring farm yards of the same size, side by side, separated by a low clay wall. In the left yard {SH} throws grain to four hens; in the right yard {SB} throws grain to four hens. Both yards look the same: a small clay house, a wooden door, a tree."),
 ("2", "2", "Shodmon ham, Sobir ham tuxumni bozorda sotardi.", [RS, RB], "Ikkalasi yo'l bo'yida, savatlarida tuxum.",
  f"Medium shot: {SH} and {SB} sit side by side on low wooden stools at a dusty roadside under a big tree, each with a woven basket full of white eggs on the ground in front of him. A woman buyer in a headscarf, seen from behind, holds out paper money toward Shodmon. Both men smile."),
 ("3a", "3", "Shodmon tushgan pulni o'sha kuniyoq sarflardi…", [RS], "Shodmon kichik do'kon peshtaxtasida pulni uzatyapti, yonida yangi televizor qutisi.",
  f"Medium shot inside a small village shop: {SH} stands at a wooden counter and holds out paper money to an older shopkeeper behind the counter: a grey-bearded man in a plain grey-green cotton robe and a plain white skullcap (no red vest, no black-and-white doppi, so he never looks like Sobir). On the counter stands a plain brown cardboard box with a new TV, with no print on it. Shelves with jars behind. Shodmon looks happy and excited."),
 ("3b", "3", "Ertasi kuni yana shu ish. Yillar o'tdi, hayoti o'zgarmadi.", [RS], "Uyida televizor oldida o'tiribdi, devorda nasiya qog'ozi, derazada hovli.",
  f"Medium-wide shot inside a simple clay house: {SH} sits on a floor mattress (kurpacha) in front of a new TV on a low table, holding a bowl of food. On the wall above hangs one pinned sheet of paper with only a few faint grey lines, no readable writing. A window on the right shows his small yard with four hens in summer light."),
 ("4a", "4", "Sobir ham sotardi, lekin har gal bir qismini ajratib qo'yardi.", [RB], "Sobir tuxumlarni somonli qutiga olyapti, yonida tovuq.",
  f"Medium shot in a yard: {SB} kneels next to a wooden box filled with straw and is placing white eggs from his basket into the box one by one; a brown hen stands right beside the box looking at the eggs. Warm morning light."),
 ("4b", "4", "O'sha tuxumlardan jo'ja ochirdi. Jo'jalar tovuq bo'ldi…", [], "Somonli qutida tovuq tuxum ustida, bitta tuxumda yoriq.",
  "Close-up of a wooden box filled with straw: a brown hen sits on a nest of white eggs, and one egg at the front has a small fresh crack in its shell. Soft warm light. No people."),
 ("5", "5", "Yillar o'tib, u katta parranda fermasi qurdi…", [RB], "Katta ferma, ishchilar tuxum qutilarini mashinaga ortyapti, Sobir boshqaryapti.",
  f"Wide shot of a large clean poultry farm in the countryside: long white barns with red roofs, workers in sky-blue overalls carrying stacks of egg trays toward a small plain white truck with no writing on it. {SB} stands in the center, a few grey hairs in his beard, pointing and giving directions. Bright sunny day."),
 ("6", "6", "Qishloq shivirlay boshladi: «Bu adolatsizlik!»", [RS], "Choyxona so'risi, erkaklar pichirlashadi, Shodmon chetda tinglaydi.",
  f"Medium shot of a wooden tapchan (raised outdoor platform) under a big tree: three old grey-bearded village men in plain grey and dark-green robes (chapan) and plain white skullcaps sit with a teapot and full tea bowls (none of them wears a red vest or a black-and-white doppi, none has a short black beard, so nobody looks like Sobir); two of them lean together and whisper, one points toward the farm barns far in the background. {SH} sits at the edge of the tapchan, listening and looking toward the farm."),
 ("7", "7", "Shodmon fermaga borib so'radi…", [RS, RB], "Shodmon ferma darvozasiga kelyapti, darvozada Sobir turibdi.",
  f"Medium-wide shot from behind {SH}, who walks along a dirt road toward the open wooden gate of the poultry farm, a few steps away from it. {SB} stands in the gateway facing him with a calm smile. White barns behind Sobir."),
 ("8a", "8", "Sobir jilmaydi: «Sen tuxumni faqat pulga aylantirding…»", [RS, RB], "Darvozada Sobirning yuzi yaqin planda, qo'lida bitta tuxum.",
  f"Over-the-shoulder close-up at the farm gate: {SB} faces the camera with a warm wise smile, holding one white egg at chest height; the blurred shoulder and navy doppi of {SH} in the foreground on the left."),
 ("8b", "8", "«Pul topishning o'zi kam…»", [RS, RB], "Sobir tuxumni Shodmonga uzatyapti, Shodmonning qo'li endi cho'ziladi.",
  f"Medium two-shot at the farm gate, side view: {SB} holds out one white egg on his open palm toward {SH}; Shodmon's hand is just starting to reach toward it, his face thoughtful."),
 ("9a", "9", "Kambag'allikning sababi har doim ham mehnat qilmaslik emas…", [RS], "Shom: Shodmon tuxumni kaftida ko'tarib uyiga ketyapti.",
  f"Wide shot at dusk: {SH} walks slowly along an empty country road toward his small clay house, holding one white egg carefully in his open palm and looking at it. Warm orange-and-blue evening sky, long shadows."),
 ("9b", "9", "Boylik ko'p pul topishda emas…", [RS], "Hovlida tapchan chetida o'tiribdi, qo'lida tuxum, yonida savat va bo'sh quti.",
  f"Medium shot in a small yard at dusk: {SH} sits on the edge of a wooden tapchan, the single white egg in his palm, a woven basket of eggs beside him; on the ground near his feet stands an empty wooden box with straw, and a brown hen walks nearby. He looks thoughtful."),
 ("10", "10", "O'sha kechasi Shodmon birinchi marta bitta tuxumni ertaga uchun ajratib qo'ydi.", [RS], "Yaqin plan: qo'llari tuxumni bo'sh somonli quti ustida ushlab turibdi.",
  f"Close-up of the hands of {SH} (sky-blue rolled sleeves) holding one white egg just above an empty wooden box filled with straw, in warm lamp light at night; the egg has not yet touched the straw."),
 ("11", "11", "Unutmang: pul siz uchun ishlasin…", [RS], "Tong: Shodmonning hovlisida tovuq qutida o'tiribdi, u eshik oldida jilmayadi.",
  f"Wide shot at sunrise: in the small left yard a brown hen sits on the straw box; {SH} stands in his doorway smiling at it; beyond the low clay wall on the right the large poultry farm with white barns glows in the first sunlight. Golden sky."),
]
DONE = {"1a", "1b", "2", "3b", "4a", "4b", "5", "7", "8a", "9a", "6", "8b"}  # tasdiqlangan (6, 8b — 9:16 ga kengaytiriladi, pastda)
EXT = ("Extend this exact image to a tall vertical 9:16 format. Keep everything that is already in the picture exactly the same: the same people, faces, clothes, poses, "
       "colours and drawing style, nothing moved or redrawn. Only add more of the same scene: more sky and tree leaves at the top and more ground at the bottom, so the image becomes tall. "
       "No text, no letters, no logos, no watermark, no new people, no ring or circle of light above or behind any head.")
cards = [dict(num=f"{n}", title=f"{n}-kadr — 9:16 ga kengaytirish (ChatGPT)", shot=f"web/{k}.webp", shotcap=f"{k}.png — shu rasmni ChatGPT'ga yuklang (chatda)",
              whatlbl="Nima qilinadi", what="Rasm yaxshi, lekin 3:4 chiqqan. Shu rasmni yuklab, ChatGPT'dan tepasi va pastini qo'shib 9:16 qilishni so'rang.", prompt=EXT)
         for n, k in (("6", "k6_3x4"), ("8b", "k8b_3x4"))] + [dict(num=n, title=f"{n}-kadr — rasm (ChatGPT), 9:16 (tik)", refs=r, whatlbl=f"Ovoz ({ln}-qator): {v}", what=w,
              prompt=f"Vertical 9:16 image. " + ("Use the attached reference images for the faces and clothes. " if r else "") + f"{p} " + (STYLE if r else STYLE.replace(", exactly the same drawing style, faces and clothes as the attached reference images", ""))) for n, ln, v, r, w, p in S if n not in DONE]
page("Ikki dehqon rasmlari", "«Ikki dehqon» — <em>boshlang'ich kadrlar</em>",
     "Faqat qolgan kadrlar (tayyorlari olib tashlandi). Har biri videoning shu sahnasi BOSHLANADIGAN payti. ChatGPT'da 9:16 ni tanlang, chapdagi namunalarni (ref_shodmon.png, ref_sobir.png — chatda) biriktiring, «Nusxa olish» bilan promptni qo'ying. Rasmlarni menga yuboring — tekshiraman.",
     cards, os.path.join(D, "rasm_sahifa.html"))
print(len(cards))
