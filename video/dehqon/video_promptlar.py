# «Ikki dehqon» — Veo promptlari (rasm → video), 9:16, 8 s → sahnalar.html
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, "..", "..", ".claude", "skills", "promptlar")); from sahifa import page, VEO_NEG
STYLE = ("Keep exactly the same warm hand-painted storybook look as the attached image for the whole clip (soft painterly 3D, warm yellow, sky blue and brick red); "
         "it never turns into a photo or a different style and never cuts to another scene.")
KEEP = ("Keep every person exactly as in the image for the whole clip: Shodmon has a round face, a thick black mustache and NO beard, a faded sky-blue shirt, a red sash and a dark navy doppi; "
        "Sobir has a long face, a short black beard, a white shirt, a brick-red quilted vest, a blue sash and a black-and-white Chust doppi; faces never change into other people. Shodmon's face always stays a natural painted face exactly like in the image, never a cartoon or caricature: his mustache keeps the same size, his nose and eyes never grow.")
NEON = lambda obj: (f"NEON LINE: the {obj} is outlined by a thin bright electric-blue neon line that follows its exact outer edges, with a soft blue glow and a few tiny blue sparkles around it, "
                    f"exactly as in the image; the line stays glued to the {obj}, moves with it in every frame and never fades, breaks or disappears. Nothing else in the frame has a neon outline.")
SIL = "Only natural sounds, no music. Nobody speaks unless written below; everyone else keeps the mouth closed."
S = [
 ("1a", "k1a", "1-qator boshi: «Diqqat, diqqat!…»", "Sekin crane down (kamera ustundan pastga tushadi)",
  "Slow crane down: the camera starts on the old loudspeaker horn on the wooden pole and slowly moves down past the pole until the flat clay rooftops of the village fill the bottom of the frame; the horn vibrates slightly as if announcing; a few leaves of the tree move in the breeze; two sparrows fly off the roof. NO people appear anywhere in this clip: no men, no figures on the roofs, only the pole, the horn, the roofs, the tree and the birds.", ""),
 ("1b", "k1b", "«…biri ferma egasi, biri esa hamon o'sha-o'sha.»", "Statik tepa plan, so'ng juda sekin push-in o'ng hovliga",
  "Static high wide shot, then a very slow push-in toward the right yard. Both men keep throwing grain and the hens peck. Then, step by step, the RIGHT yard grows: more hens appear, a long white barn with a red roof rises behind Sobir, then a second barn; Sobir's yard becomes a farm. The LEFT yard with Shodmon stays exactly the same small yard with four hens the whole time.", ""),
 ("2", "k2", "«Shodmon ham, Sobir ham tuxumni bozorda sotardi.»", "Sekin truck chapdan o'ngga (kamera yonlama siljiydi)",
  "Slow truck from left to right along the roadside. The woman takes the money and gives it to Shodmon, who smiles and puts it in his shirt pocket; Sobir hands three eggs to another buyer passing by; both men nod and smile. ", NEON("two egg baskets on the ground (each basket has its own outline)")),
 ("3a", "k3a", "«Shodmon tushgan pulni o'sha kuniyoq sarflardi…»", "Yengil handheld, so'ng push-in Shodmonning yuziga",
  "Light handheld, then a slow push-in toward Shodmon's happy face: he gives the money to the old shopkeeper, the shopkeeper takes it with a smile, Shodmon pats the TV box with both hands, laughing, his eyebrows raised and cheeks round with joy, then he starts to lift the box. ", NEON("cardboard TV box on the counter")),
 ("3b", "k3b", "«Ertasi kuni yana shu ish. Yillar o'tdi, hayoti o'zgarmadi.»", "Sekin pull-back (kamera orqaga chiqadi)",
  "Slow pull-back. Shodmon eats from the bowl and laughs at the TV. Through the window the light outside changes from summer green to autumn yellow to winter grey and back to spring, showing the years passing, while inside the room nothing changes: the same mattress, the same TV, the same paper on the wall. The paper on the wall shows the red word NASIYA; the word stays exactly the same, the letters never change or move. ",
  NEON("paper on the wall")),
 ("4a", "k4a", "«Sobir ham sotardi, lekin har gal bir qismini ajratib qo'yardi.»", "Sekin orbit o'ngdan (kamera qutini aylanadi)",
  "Slow orbit from the right around the box. Sobir places the egg from his hand gently onto the straw next to the other eggs, then takes one more egg from his basket and places it too, with a calm satisfied smile; the brown hen steps closer, climbs into the box and settles down on the eggs. ", NEON("wooden box with straw")),
 ("4b", "k4b", "«O'sha tuxumlardan jo'ja ochirdi. Jo'jalar tovuq bo'ldi…»", "Makro push-in yoriqli tuxumga",
  "Macro push-in toward the cracked egg. The crack grows, the shell breaks and a small fluffy yellow chick pushes out, then a second egg cracks and another chick comes out; the hen lifts her wing and the chicks hop out onto the straw. ", NEON("wooden box")),
 ("5", "k5", "«Yillar o'tib, u katta parranda fermasi qurdi…»", "Sekin crane up (kamera yuqoriga ko'tariladi)",
  "Slow crane up from Sobir to a high view of the whole farm. Sobir keeps pointing and gives directions; the workers walk and load the egg trays into the white truck; the truck door closes and the truck starts to drive away along the road; the hens behind the wire move.", ""),
 ("6", "k6b", "«Qishloq shivirlay boshladi: «U boyib ketdi. Bu adolatsizlik!»»", "Sekin push-in chollarga",
  "Slow push-in toward the three old men on the tapchan. The old man on the left whispers into his neighbour's ear behind his hand; the man in the middle nods slowly with raised eyebrows; the old man on the right points with his free hand toward the farm off the right edge of the frame and says in Uzbek: \"U boyib ketdi. Bu adolatsizlik!\" (his lips move, the others listen). Steam rises softly from the tea bowls only. Only these three old men are in the frame; nobody else appears.", ""),
 ("7", "k7", "«Shodmon fermaga borib so'radi: «Biz bir xil boshlagan edik. Boylikning siri nimada?»»", "Orqadan kuzatuvchi kamera (tracking), Shodmon ketidan",
  "Tracking shot from behind: Shodmon keeps walking forward to the open gate and stops in front of Sobir (he never turns back). Sobir welcomes him with an open hand. Shodmon says in Uzbek: \"Biz bir xil boshlagan edik. Boylikning siri nimada?\" (we see his head and shoulders move as he talks); Sobir listens with a calm smile, mouth closed.", ""),
 ("8a", "k8a", "«Sobir jilmaydi: «Sen tuxumni faqat pulga aylantirding. Men esa uni yangi imkoniyatga aylantirdim…»»", "Juda sekin push-in Sobirning yuziga (close-up)",
  "Very slow push-in to a close-up of Sobir's face. Sobir smiles warmly, his eyes kind and calm, his eyebrows slightly raised, and says in Uzbek: \"Sen tuxumni faqat pulga aylantirding. Men esa uni yangi imkoniyatga aylantirdim.\" His lips and jaw move naturally with the words; he lifts the egg a little higher as he speaks. Shodmon's shoulder in the foreground stays still.", ""),
 ("8b", "k8b", "«Pul topishning o'zi kam, uni qanday ishlatishni ham bilish kerak.»", "Statik ikki kishilik plan, so'ng sekin push-in tuxumga",
  "Static two-shot, then a slow push-in toward the egg. Sobir says in Uzbek: \"Pul topishning o'zi kam, uni qanday ishlatishni ham bilish kerak.\" (his lips move) and gently places the egg into Shodmon's palm; Shodmon closes his fingers around it carefully and keeps looking DOWN at the egg in his hand for the whole clip, his head stays tilted down in the same side view as in the image (he never turns his face toward the camera and never looks up).", ""),
 ("9a", "k9a", "«Kambag'allikning sababi har doim ham mehnat qilmaslik emas…»", "Sekin dolly back (kamera Shodmon oldidan orqaga yuradi)",
  "Slow dolly back in front of Shodmon as he keeps walking forward along the road toward his house at dusk, looking down at the egg in his palm the whole time; he turns it slowly with his fingers; his face keeps exactly the same calm, slightly smiling expression as in the image (no new expression, no big smile, his head stays tilted down). The sunset colours deepen; a light comes on in the window of the house.", ""),
 ("9b", "k9b", "«Boylik ko'p pul topishda emas, topganingdan ertangi kun uchun ham foydalanishda.»", "Sekin push-in, Shodmonning yuzidan bo'sh qutiga tilt down",
  "Slow push-in on Shodmon's thoughtful face, then a slow tilt down to the empty box. Shodmon keeps his head tilted down and only his eyes move: from the egg in his palm to the basket beside him, then down to the empty box (his face keeps the same calm expression as in the image, his head never turns to the camera) with straw at his feet; the hen walks toward the box and looks into it. ", NEON("empty wooden box with straw on the ground")),
 ("10", "k10", "«O'sha kechasi Shodmon birinchi marta bitta tuxumni ertaga uchun ajratib qo'ydi.»", "Juda sekin push-in qo'llarga (makro)",
  "Very slow push-in on the hands. Shodmon's hands slowly lower the egg DOWN onto the straw in the box and gently let go; the egg rests in the straw; the hands stay a moment, then slowly withdraw upward and out of the frame; the egg stays in the box. The lantern flame flickers softly. The egg only moves down, it is never lifted out again. ",
  NEON("wooden box with straw")),
 ("11", "k11", "«Unutmang: pul siz uchun ishlasin, siz faqat pul uchun yashamang!»", "Sekin crane up hovlidan tong osmoniga",
  "Slow crane up from the yard to the morning sky. Shodmon stands still in his doorway with his hands on his hips, his face keeps exactly the same soft smile as in the image and stays small in the frame as the camera rises away from him; the hen ruffles her feathers and settles; the sun rises higher over the farm on the right and golden light spreads over both yards. ", NEON("wooden box with straw under the hen")),
]
def prompt(p, neon, k=""):
    neg = VEO_NEG.replace("no text, no letters", "no other text, no other letters") if "NASIYA" in p else VEO_NEG
    return f"Vertical 9:16 video, 8 seconds, from the attached image (this image is the first frame). {p} {neon} {STYLE} {"" if k in ("k1a", "k4b") else KEEP} {SIL}\n{neg}".replace("  ", " ")
DONE = {"1a", "1b", "2", "3a", "3b", "4a", "4b", "5", "6", "7", "8a", "8b", "9a", "9b", "10"}  # klip tayyor
cards = [dict(num=n, title=f"{n}-sahna — video, 9:16 (tik), 8 s", shot=f"web/{k}.webp", shotcap=f"img/{k}.png — Veo'ga shuni yuklang (chatda)",
              whatlbl="Ovoz", what=v, cam=c, prompt=prompt(p, ne, k)) for n, k, v, c, p, ne in S if n not in DONE]
page("Ikki dehqon sahnalari", "«Ikki dehqon» — <em>Veo promptlari</em>",
     "Faqat qolgan sahnalar (tayyor kliplar olib tashlandi), har biri 9:16, 8 s. Chapdagi kadrni Veo'ga (yoki Google Vids'ga) yuklang — ko'k neon chizilgan kadrlarni chatdan oling. Ko'k neon chiziq promptda batafsil yozilgan; Veo baribir yo'qotsa, uni videoda kodda qayta chizaman.",
     cards, os.path.join(D, "sahnalar.html"))
print(len(cards))
