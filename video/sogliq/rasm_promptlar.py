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
SARDOR = ("SARDOR, an Uzbek guy about 20 years old (the same age as Jasur) who must look like a clearly DIFFERENT person from Jasur (the attached image of Jasur is only to show "
          "who he must NOT look like): a longer narrow face with a strong square jaw and high cheekbones, darker sun-tanned olive skin, narrower calm almond-shaped eyes, "
          "straight thin eyebrows, a slightly longer straight nose, very short neat buzz-cut black hair with a clean fade on the sides, fit athletic build with broader shoulders; "
          "a calm, polite closed-mouth smile; a zipped emerald-green track jacket, dark green track trousers and grey running shoes; "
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

HR = "the second health card (exactly as in the second card reference: emerald green, thick deep dark-red border, a heart made of concentric red, gold and green heart rings, a small gold chip)"
# --- Sahna rasmlari (har biri Veo harakatining BOSHI; video_promptlar.py dan «→ VIDEODA») ---
from video_promptlar import VID
TAPCHAN = ("a mahalla courtyard: a wide wooden tapchan (so'ri) covered with a red-patterned carpet and cushions, under a grapevine trellis, a low table with a teapot and white tea bowls, "
           "one warm hanging lamp")
NAMES = {"b": "Bobo", "j": "Jasur", "s": "Sardor", "k": "the health card", "h": "the second health card (concentric heart rings)"}
def att(r):
    if not r: return "Attach the approved scene 6a image: draw the same jar, desk, lamp and window in the same style, but WITHOUT the person; there are no people in this image. "
    who = ", ".join(NAMES[x] for x in r)
    return (f"Attach the reference image(s) of {who}. Keep every character exactly as in the reference images: the same face, age, hair, clothes and colours. " +
            ("Jasur and Sardor are two clearly different men with different faces. " if "j" in r and "s" in r else ""))
def scene(r, cols, body):
    return (f"Vertical 9:16 image. {att(r)}{body} {HANDS} Style: exactly the same warm hand-painted semi-realistic cartoon illustration style as the attached reference images "
            f"(painterly, visible soft brush texture), expressive faces. Colour rule: only 3 main colours in the whole frame: {cols}; everything else is soft neutral shadow. {NOTXT}")
SC = [  # (raqam, qator, namunalar, nima (uz), prompt matni)
 ("1", "1", "bj", "Kechasi so'rida Jasur energetikni og'ziga olib boryapti, telefon yuzini yoritadi; Bobo o'ng chetda piyola bilan.",
  scene("bj", "deep night navy, bright red and warm lamp gold", f"Medium shot at night, {TAPCHAN}. Jasur sits cross-legged on the tapchan in the centre-left, lifting the plain energy-drink can to his lips, "
        "his phone glowing in his other hand and lighting his face from below; a cocky relaxed look. Bobo sits at the right edge of the frame, partly visible, holding a white tea bowl, looking at Jasur.")),
 ("2", "2", "b", "Bobo piyolani labiga olib kelgan, ko'zi qiya Jasurga qarab hazil bilan kulimsiraydi.",
  scene("b", "deep night navy, royal blue and warm lamp gold", f"Medium close-up of Bobo at night on the tapchan ({TAPCHAN}, softly blurred behind). He raises the white tea bowl to his lips, "
        "his eyes glancing sideways to the left toward Jasur (off frame) with a playful twinkle, one corner of the mouth already smiling under the white moustache.")),
 ("3a", "3", "bj", "Old planda Jasurning qo'lidagi energetik (aniq), orqada Bobo barmog'ini bankaga cho'zyapti.",
  scene("bj", "deep night navy, bright red and warm lamp gold", "Over-the-shoulder close shot at night on the tapchan: in the sharp foreground Jasur's hand in a red hoodie sleeve holds the plain unlabelled "
        "energy-drink can; behind it, slightly out of focus, Bobo leans forward and reaches one finger toward the can, looking at it with a knowing half-smile.")),
 ("3b", "3", "j", "Jasurning yuzi yaqin planda, hali kulib turibdi (keyin hayron bo'ladi).",
  scene("j", "deep night navy, bright red and warm lamp gold", "Close-up of Jasur's face at night, lit by the warm lamp from the side; he still wears a cocky grin, eyes half-lidded and tired, "
        "the tapchan and grapevine softly blurred behind. Eye-level camera.")),
 ("4", "4", "k", "Karta yuqorida, ikki yosh kaftning ustida turibdi, endi tushadi. Yurak ichi bo'sh («الله» montajda).",
  scene("k", "emerald green, deep dark red and warm gold light", "In soft golden light against a dark background, the health card (exactly as in the reference: emerald green, thick deep dark-red border, "
        "large light-red heart in the centre, a small gold chip) hovers in the air, facing the camera, a little above two open young palms cupped together at the bottom of the frame "
        "(red hoodie cuffs at the wrists). The inside of the heart is completely empty and smooth, nothing drawn on it.")),
 ("5", "5", "jh", "Kechki kioskda Jasur kartani terminalga yaqinlashtiryapti, peshtaxtada burger va 2 ta energetik.",
  scene("jh", "deep night navy, bright red and warm lamp gold", "Medium shot at night at a small street kiosk counter lit by warm lamps (no signs). Jasur, yawning with tired eyes, holds "
        f"{HR} just above a plain grey payment terminal; on the counter a wrapped burger and two plain unlabelled energy-drink cans; his phone glows in his other hand.")),
 ("5b", "5", "j", "Kechasi karavotda Jasur yonboshlab telefonga tikilgan, yonida energetik, soat 3 ni ko'rsatadi.",
  scene("j", "deep night navy, bright red and cold phone white-blue", "Medium shot at night in a dark small bedroom, lit only by the cold white-blue glow of a phone. Jasur (20, the same face as the reference, "
        "messy black hair, no glasses) lies on his side on a bed under a dark blanket, wearing his bright red hoodie; he is 20 years old with the round boyish young face of the reference, smooth cheeks, no stubble, no beard; holding the phone in front of his face with one hand, his thumb on the screen, "
        "eyes red and heavy with dark circles, mouth still closed, just about to yawn. His other arm rests on the blanket. On the nightstand beside the bed, within his reach, stands one plain dark energy-drink can with no label. "
        "On the wall above the nightstand a plain round clock with tick marks and no numbers, its hands pointing to three o'clock. The phone screen shows only a soft glow, nothing readable. Side view, camera at bed height.")),
 ("6a", "6", "s", "Sardorning xonasi, kecha: tangani ko'za ustida ushlab turibdi, stol chirog'i yoniq.",
  scene("s", "night blue, emerald green and warm gold", "Medium close shot at night in Sardor's tidy small room: on the windowsill a clear glass jar with only a few gold coins at the bottom; "
        "Sardor holds one plain gold coin (no symbols) between two fingers just above the jar's opening, calm smile; a small desk lamp beside him is on.")),
 ("6b", "6", "s", "Tong, mahalla ko'chasi: Sardor kadrning chap qismida o'ngga yugurmoqda, qo'lida suv.",
  scene("s", "soft sunrise pink, emerald green and warm gold", "Side view, early morning in a quiet mahalla street with low houses, wooden gates and a few trees, soft pink sunrise. "
        "Sardor jogs in the left third of the frame heading to the right, mid-stride, the plain water bottle in one hand; the street ahead on the right is empty.")),
 ("7", "7", "bj", "So'rida Jasur kulib orqaga suyanmoqda, energetik bilan ko'chaning narigi tomonidagi yoniq derazaga ishora qila boshlaydi.",
  scene("bj", "deep night navy, bright red and warm lamp gold", f"Medium shot at night, {TAPCHAN}. Jasur leans back laughing and starts to point with the energy-drink can toward a house across "
        "the street in the background where one small window is still lit warm yellow. Bobo sits beside him with his tea bowl, calm, a small smile.")),
 ("8", "8", "", "Deraza tokchasida ko'za, chorak qismi tangaga to'lgan, kunduz.",
  scene("", "daylight sky blue, emerald green and warm gold", "Static close shot of the same clear glass jar as in the attached scene image, standing on Sardor's wooden desk by the window "
        "next to the brass desk lamp (switched off) and a green book; the jar is about a quarter full of plain gold coins (no symbols); soft daylight outside the window. No people.")),
 ("9a", "9", "h", "Halqali karta (Alloh yozuvisiz) qora yog'och stolda, halqalar hali yorqin.",
  scene("h", "dark wood brown, emerald green and bright red", f"Close shot of {HR} lying flat on a dark wooden table, seen from slightly above, "
        "the heart rings still bright and glowing, soft dim light.")),
 ("9b", "9", "js", "Zinapoyada 35 yoshli Jasur belini ushlab chiqyapti; pastda 35 yoshli Sardor endi yugurib chiqa boshlaydi.",
  scene("js", "dim stairwell grey-blue, faded red and emerald green", "Static shot from the bottom of a flight of stairs in an apartment stairwell. Jasur at 35 years old (the same round face, "
        "now heavier, stubble, a faded red hoodie) climbs slowly in the middle of the flight, one hand on the rail, the other pressed to his lower back, panting. Sardor at 35 (still fit, the same "
        "face, emerald-green track jacket) is at the bottom step, just starting to jog up.")),
 ("10", "10", "j", "35 yoshli Jasur fitnes-klub eshigi oldida uzun chek ushlab turibdi, chek endi yoyilyapti.",
  scene("j", "cool glass blue, faded red and white paper", "Medium shot: Jasur at 35 (the same round face, heavier, stubble, faded red hoodie) stands at the glass door of a fitness club "
        "(dumbbell racks visible inside, no signs) holding a paper receipt that is starting to unroll downward; he looks down at it, worried. The receipt shows only faint grey lines, no readable text.")),
 ("11", "11", "bjs", "Kunduz, mahalla hovlisi: Bobo to'pni oyog'ida olib boryapti, 2 nevara va Sardor atrofida; Jasur chetdan yugura boshlaydi.",
  scene("bjs", "sunny sky blue, royal blue and emerald green", "Wide shot, daytime in a sunny mahalla yard with a grapevine and a low wall. Bobo in his blue chapan and do'ppi dribbles a plain white football "
        "with quick light steps, grinning; around him two small laughing grandchildren (a boy about 7 and a girl about 5 in a simple atlas-pattern dress) and Sardor in his green track jacket ready to receive the ball; "
        "Jasur (20, red hoodie, exactly the face from the Jasur reference: messy black hair, NO glasses, nothing on his face) at the left edge just starting to run after them, smiling. Nobody in the picture wears glasses.")),
 ("12", "12", "bj", "Kechqurun so'rida Bobo qo'lini Jasurning yelkasiga qo'ymoqchi, Jasur qo'lida energetik.",
  scene("bj", "warm evening amber, bright red and royal blue", f"Close two-shot in the warm evening light, {TAPCHAN}. Bobo turns toward Jasur and raises his hand toward Jasur's shoulder, "
        "his face warm and serious; Jasur sits beside him holding the energy-drink can on his knee, quiet, listening.")),
]
if __name__ == "__main__":
    DONE = {"1", "2", "3a", "3b", "4", "5", "6a", "6b", "7", "8", "9a", "9b", "10", "11", "12", "5b"}  # tasdiqlangan sahna rasmlari (img/sNN.png); namunalar N1–N4 ham tasdiqlangan
    RF = {"b": "ref_bobo", "j": "ref_jasur", "s": "ref_sardor", "k": "ref_karta", "h": "ref_karta_halqa"}
    def refs(n, r):
        out = [(f"web/{RF[x]}.webp", f"{RF[x]}.png") for x in r]
        if n == "8": out = [("web/s06a.webp", "s06a.png (o'sha ko'za va stol)")]
        return out
    cards = [dict(num=n, title=f"{n}-sahna — rasm, 9:16 (tik)", shot=None, refs=refs(n, r), whatlbl=f"{q}-qator", what=w + "  →  VIDEODA: " + VID[n],
                  cam="ChatGPT'da o'lchamni 9:16 (tik) tanlang va chapdagi namunalarni biriktiring.", prompt=p) for n, q, r, w, p in SC if n not in DONE]
    page("Sog'liq kartasi rasmlari", "«Sog'liq kartasi» — <em>qolgan rasmlar</em>",
         f"Namunalar va {len(DONE)} ta sahna tasdiqlandi ({', '.join(sorted(DONE))}). Qoldi: {len(cards)} ta sahna rasmi. Har biriga chapdagi namunalarni biriktiring, o'lcham 9:16.",
         cards, os.path.join(D, "rasmlar.html"))
    open(os.path.join(D, "rasm_promptlar.txt"), "w").write("\n\n".join(f"## {n}-sahna — 9:16\n{p}" for n, q, r, w, p in SC if n not in DONE))
