# «Qo'lingizni yuving» — boshlang'ich kadrlar (ChatGPT/Gemini), 9:16 → rasm_sahifa.html. Har rasm = video_promptlar.py dagi harakatning BOSHI.
import os, sys, importlib.util
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, "..", "..", ".claude", "skills", "promptlar")); from sahifa import page
OLD = ("Style: warm hand-painted storybook illustration with a soft painterly 3D look, exactly the same drawing style as the attached reference images; 1840s Central Europe. "
       "Only 2–3 main colours in the frame: warm candle amber, deep teal-green and off-white. "
       "No text, no letters, no numbers, no signs, no logos, no watermark, no ring or circle of light above or behind any head.")
NEW = ("Style: warm hand-painted storybook illustration with a soft painterly 3D look, exactly the same drawing style as the attached reference images. "
       "Only 2–3 main colours in the frame: warm gold, turquoise-blue and white. "
       "No text, no letters, no numbers, no signs, no logos, no watermark, no ring or circle of light above or behind any head.")
SEM = ("the young doctor (from the attached doctor reference: a slim man of about 29, ALWAYS seen from behind or from the side with his face turned away so the face is never visible, "
       "light-brown slightly wavy hair, short light side-whiskers, a dark bottle-green 1840s frock coat, dark trousers, a white shirt collar)")
ONA = ("the young pregnant woman (from the attached mother reference: about 22, a round soft face, dark eyes, dark hair in a braid under a white linen headscarf, "
       "a long plain grey hospital gown)")
DOYA = ("the midwife (from the attached midwife reference: a kind woman of about 45, a rosy round face, grey hair in a bun under a small white cap, "
        "a long dark-blue dress with a clean white apron)")
_sp = importlib.util.spec_from_file_location("vp", os.path.join(D, "video_promptlar.py")); _v = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_v)
VID = {n: p for n, ln, c, p in _v.S}
R = {"sem": ("web/ref_doktor.webp", "ref_doktor.png — yosh shifokor"), "ona": ("web/ref_ona.webp", "ref_ona.png — ona"), "doya": ("web/ref_doya.webp", "ref_doya.png — doya")}
REFS = [  # namuna varaqlari — avval shular chiziladi
 ("A", "Namuna: yosh shifokor (yuzi ko'rinmaydi)", "Vertical 9:16 image. Character reference sheet on a plain warm light-grey background, full body, two poses side by side: on the left the man seen exactly from behind, on the right the same man from the side with his head turned away from the viewer so his face is NOT visible. "
  "A slim young doctor of about 29 from the 1840s: light-brown slightly wavy hair, short light side-whiskers, a dark bottle-green frock coat to the knees, dark trousers, black shoes, a white shirt collar; two hands, five fingers each. " + OLD),
 ("B", "Namuna: ona", "Vertical 9:16 image. Character reference sheet on a plain warm light-grey background, full body, front view and three-quarter view side by side. "
  "A young pregnant woman of about 22 from the 1840s: a round soft face, dark kind eyes, dark hair in a braid under a white linen headscarf, a long plain grey hospital gown, simple shoes; a calm, slightly worried expression; two hands, five fingers each. " + OLD),
 ("C", "Namuna: doya", "Vertical 9:16 image. Character reference sheet on a plain warm light-grey background, full body, front view and three-quarter view side by side. "
  "A kind midwife of about 45 from the 1840s: a rosy round face, warm smile lines, grey hair in a bun under a small white cap, a long dark-blue dress with a clean white apron, sleeves rolled to the elbows; two hands, five fingers each. " + OLD),
]
S = [  # (raqam, ovoz qatori, namunalar, sahna (uz), rasm prompti — harakat BOSHLANADIGAN lahza), uslub
 ("1", "1", ["sem"], "Yo'lak, temir eshik ochiq, shifokor ostonada", f"Medium-wide shot of a dark stone corridor. {SEM} stands with his back to the camera in front of a heavy open iron door, about to step through it into a dark room; the door is wide open. Cold dim light, one candle on the wall.", OLD),
 ("2", "2", [], "Sham yoritgan yo'lak, chapda va o'ngda yopiq eshik, hamshira chap chetda", "Wide shot looking straight down a long candle-lit hospital corridor from the 1840s with plaster walls and stone arches: one big closed wooden door on the left wall in the foreground and one big closed wooden door on the right wall in the foreground, BOTH doors fully inside the frame, candles in iron holders on the walls. The corridor is empty: no beds, no curtains, no basin, no jug, no furniture. At the left edge of the frame a nurse in a long grey dress with a white apron and a plain white headscarf (not a frilled cap), seen from the side and slightly from behind, has just started walking to the RIGHT across the corridor, her body and face turned to the right, her face not visible.", OLD),
 ("3", "3", ["ona"], "Ona chap eshik oldida qo'rqib turibdi", f"Medium close-up in the same candle-lit corridor: {ONA} stands at the closed wooden door on the left, both hands pressed to her chest, looking frightened at the door, eyebrows raised and drawn together; an old hospital porter in a grey coat, seen from behind, gently holds her elbow. The other door is visible on the right.", OLD),
 ("4", "4", ["sem"], "Kechasi palata, shifokor sham bilan yo'lak boshida", f"Wide shot of a long hospital ward at night: two rows of iron beds with women lying under white blankets, high windows with moonlight. {SEM} stands at the start of the aisle with his back to the camera, holding a candle in one hand, just stepping forward.", OLD),
 ("5a", "5", [], "Makro: qo'l pichoq ushlagan", "Macro close-up on a dark wooden table lit by a candle: a hand in a dark sleeve holds a small old steel scalpel just above a folded white cloth; the blade does not touch the finger yet. Only the hand, the scalpel and the folded cloth are visible; nothing else on the table.", OLD),
 ("5b", "6", [], "Stolda yonib turgan bitta sham", "Close-up of a single tall candle burning brightly in a brass holder on a dark wooden table in a dark room; warm light on the table, darkness around.", OLD),
 ("6a", "7", [], "Shifokor qorong'i xonadan chiqyapti (yelkadan pastga)", "Side view, framed from the shoulders down: a doctor in a black 1840s frock coat steps out of a dark doorway into the candle-lit corridor, his bare hands grey with dirt, just starting to wipe them on his coat; ahead of him in the corridor is the big closed wooden door on the left. His face is outside the frame.", OLD),
 ("6b", "8", ["doya", "ona"], "Yorug' palata: doya tog'ora yonida, ona karavotda", f"Medium shot of a bright, clean hospital room in the morning: {DOYA} stands at a copper basin on a stand, drying her clean hands on a white towel, just turning toward {ONA}, who lies in a bed by the window with a white blanket and looks at her.", OLD),
 ("7", "9", [], "Makro: qo'llar tog'oradagi suvga tegyapti", "Macro close-up of a copper basin with clear water on a wooden stand: two hands in dark bottle-green sleeves with white shirt cuffs are just touching the water surface, about to wash. Soft window light, small ripples.", OLD),
 ("8", "10", [], "Kutubxona: uch professor, o'rtadagisi kula boshlagan", "Medium shot of a dark wood-panelled library with bookshelves: three invented old professors from the 1840s in black frock coats with grey side-whiskers stand together; the one in the middle is just starting to laugh, his mouth slightly open, one hand half raised; the other two smile smugly. Natural painted faces, not real people, not caricatures. The book spines show no letters.", OLD),
 ("9a", "11", ["sem"], "Kechasi arava, temir darvoza, shifokor aravadan tushyapti", f"Wide shot at night: a dark closed carriage stands in front of the tall open iron gate of a grim stone building; {SEM}, seen from behind, is just stepping down from the carriage; two men in long dark coats wait beside the gate. Moonlight, deep teal-green night sky.", OLD),
 ("9b", "12", [], "Panjarali deraza, oy nuri, panjarada qo'l", "Close-up from inside a dark room: a small barred window with moonlight coming through; one hand in a dark bottle-green sleeve holds one of the iron bars near the top.", OLD),
 ("10", "13", [], "Eski mis mikroskop va sham", "Close-up of an old brass microscope on a wooden table beside a burning candle; a soft warm light glows under the microscope lens. A few glass slides lie on the table, without any labels.", OLD),
 ("11a", "14", [], "Makro: obdastadan qo'lga suv quyilyapti", "Macro close-up: a traditional Uzbek copper ewer (obdasta) with engraved floral ornament is held tilted over two cupped hands, and clear water is just starting to pour from its spout; a copper basin below. Only the hands, the ewer and the water are visible.", NEW),
 ("11b", "15", [], "Qadimiy gumbazli hammom ichi, bug', yorug'lik", "Wide shot inside an old Central Asian domed bathhouse: brick and stone walls, a big dome with small round light holes, warm beams of light coming down through light steam onto a stone floor and a small pool. No people.", NEW),
 ("12", "16", [], "Zamonaviy oshxona: bola qo'lini sovunlay boshlagan, onasi yonida", "Medium shot of a modern bright Uzbek family kitchen: a little boy of about 7 stands on a small stool at the sink, water running from the tap, and has just started rubbing soap on his hands; his mother of about 35 in a simple house dress stands beside him, smiling and watching. Two hands with five fingers each.", NEW),
]
DONE = {"1", "2", "3", "4", "5a", "5b", "6a", "6b", "7", "8", "9a"}
def ref_imgs(keys): return [R[k] for k in keys if os.path.exists(os.path.join(D, R[k][0]))]
def body(p, keys, st):
    att = ("Attach the reference image(s) for " + ", ".join({"sem": "the doctor", "ona": "the mother", "doya": "the midwife"}[k] for k in keys) + " and keep the characters exactly as in them. ") if keys else ""
    return "Tall vertical 9:16 image (like a phone screen, 1080×1920), NOT 3:4 and NOT square. " + att + p + " " + (st if keys else st.replace(", exactly the same drawing style as the attached reference images", ""))
if __name__ == "__main__":
    cards = [] if os.path.exists(os.path.join(D, "img", "ref_doya.png")) else [dict(num=n, title=f"{t} — rasm, 9:16 (tik)", whatlbl="Nima chiziladi", what=t, prompt=p.replace(", exactly the same drawing style as the attached reference images", "")) for n, t, p in REFS]
    cards += [dict(num=n, title=f"{n}-sahna — rasm, 9:16 (tik)", refs=ref_imgs(k), whatlbl=f"Ovoz {ln}-qator",
                   what=w + "  →  VIDEODA: " + VID.get(n, ""), prompt=body(p, k, st)) for n, ln, k, w, p, st in S if n not in DONE]
    page("Qo'lingizni yuving rasmlari", "«Qo'lingizni yuving» — <em>rasm promptlari</em>",
         "Avval A, B, C namunalarini chizing va menga yuboring. Keyin har sahnani chizishda namunalarni biriktiring (kartada yozilgan). Har kartada rasmdan keyin videoda nima bo'lishi ham ko'rsatilgan.",
         cards, os.path.join(D, "rasm_sahifa.html"))
    with open(os.path.join(D, "rasm_promptlar.txt"), "w") as f:
        for c in cards: f.write(f"=== {c['title']} ===\n{c['prompt']}\n\n")
    print(len(cards))
