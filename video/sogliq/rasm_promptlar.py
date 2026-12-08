# «Sog'liq kartasi» — qahramon namunalari (ChatGPT rasm promptlari, 9:16) → rasmlar.html (Artifact, nusxa tugmasi).
# Ranglar: har qahramonning o'z rangi (Nevara qizil, Sardor yashil, Bobo ko'k) + iliq oltin kechki nur; kadrda 2–3 asosiy rang.
# Ishlatish: python3 video/sogliq/rasm_promptlar.py
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(D, "..", "..", ".claude", "skills", "promptlar"))
from sahifa import page

BOBO = ("BOBO, an Uzbek grandfather about 70 years old: lean and energetic, straight back, a kind sun-tanned oval face with deep smile wrinkles around the eyes, "
        "bright lively brown eyes with a playful spark, bushy white eyebrows, a short neat white beard and white moustache; on his head a traditional black Uzbek "
        "four-cornered skullcap (do'ppi) with white pepper-pod patterns; a long dark royal-blue quilted robe (chapan) with thin vertical stripes, open over a white shirt, "
        "tied with a plain dark sash at the waist, dark trousers and simple dark sneakers")
JASUR = ("JASUR, an Uzbek guy about 20 years old: a round boyish young face, black messy straight hair, dark brown eyes with slightly tired eyelids and faint shadows "
         "under the eyes, a careless cheeky half-smile; a bright red hoodie, grey jogger trousers and white sneakers; he holds a plain dark metal energy-drink can "
         "with no label, no logo and no print")
SARDOR = ("SARDOR, an Uzbek guy about 20 years old (the same age as Jasur): fit and slim, an oval young face with clear fresh skin, short neat black hair, "
          "calm bright eyes and a friendly confident smile; a zipped emerald-green track jacket, dark green track trousers and grey running shoes; "
          "he holds a clear plastic bottle of plain water with no label")
HANDS = "Every person has exactly two arms and two hands with five fingers on each hand."
NOTXT = "No text, no letters, no numbers, no logos, no brand names, no watermark, no subtitles. No ring above any head, no circle of light behind any head."
def sty(cols):
    return ("Style: warm hand-painted semi-realistic cartoon illustration (painterly, visible soft brush texture), expressive faces, clear readable shapes, "
            f"soft warm evening light. Colour rule: only 3 main colours in the whole image: {cols}; everything else is soft neutral beige or shadow. Vertical 9:16 image.")
def sheet(who, cols, pose):
    return (f"Vertical 9:16 image. A character reference sheet for an animated short about an Uzbek neighbourhood (mahalla). The character: {who}. "
            f"Show the SAME character twice on one image: on the left a full-body view from the front, standing, {pose}; on the right a large head-and-shoulders portrait "
            "of the same face, looking at the camera. Plain soft warm beige background, nothing else in the frame. "
            f"{HANDS} {sty(cols)} {NOTXT}")
CARD = ("Vertical 9:16 image. A close-up of one single plastic bank-style card floating at a slight three-quarter angle in front of a soft dark background with gentle warm bokeh lights. "
        "The card: the whole card face is a rich emerald green, with a thick deep dark-red border along all four edges and rounded corners; in the exact centre a large smooth "
        "light-red (soft coral-red) heart shape; the inside of the heart is completely EMPTY and smooth, a clean plain light-red surface with nothing drawn on it; "
        "a small gold chip on the left side. Soft studio light with a gentle glossy reflection on the card. "
        "Style: warm hand-painted semi-realistic cartoon illustration (painterly, soft brush texture). "
        "Colour rule: only 3 main colours: emerald green, deep dark red and light coral red, plus the small gold chip. " + NOTXT +
        " No symbols, no numbers, no card brand marks, nothing inside the heart.")
S = [
 ("1", "Bobo — namuna", "Tetik, hazilkash bobo: do'ppi, ko'k chopon, oq soqol. Ko'k rang uniki.",
  sheet(BOBO, "royal blue, white and warm gold", "one hand on his sash, the other holding a small white tea bowl (piyola), a playful smile with one eyebrow raised")),
 ("2", "Jasur (nevara) — namuna", "Bobosining nevarasi, 20 yosh: qizil xudi, qo'lida yorliqsiz energetik banka, ko'zlari charchagan. Qizil rang uniki.",
  sheet(JASUR, "bright red, grey and warm gold", "relaxed slouching pose, the energy-drink can in one hand, a phone in the other hand")),
 ("3", "Sardor (qo'shni yigit) — namuna", "Jasurning tengdoshi, «zerikarli» tejamkor: yashil sport kostyum, qo'lida suv. Yashil rang uniki.",
  sheet(SARDOR, "emerald green, grey and warm gold", "standing straight and relaxed, the water bottle in one hand")),
 ("4", "Sog'liq kartasi — namuna", "Yashil karta, chetlari to'q qizil, o'rtada och qizil yurak. Yurak ichi BO'SH: «الله» so'zini 4-qatorda montajda qo'yaman (AI arabcha harfni buzadi).",
  CARD),
]
if __name__ == "__main__":
    cards = [dict(num=n, title=f"{t} — rasm, 9:16 (tik)", shot=None, refs=[], what=w, cam="ChatGPT'da 9:16 tanlang. Namuna rasm kerak emas (bu birinchi rasmlar).", prompt=p)
             for n, t, w, p in S]
    page("Sog'liq kartasi namunalari", "«Sog'liq kartasi» <em>namunalari</em>",
         "Avval 4 ta namuna: Bobo, Jasur, Sardor va karta. Har birini ChatGPT'da 9:16 formatda chizdiring va menga yuboring: tekshiraman, keyin sahna rasmlari shu namunalar bilan chiziladi.",
         cards, os.path.join(D, "rasmlar.html"))
    open(os.path.join(D, "rasm_promptlar.txt"), "w").write("\n\n".join(f"## {n}. {t} — 9:16\n{p}" for n, t, w, p in S))
