import sys
sys.path.insert(0, "/home/user/cheksiz/.claude/skills/promptlar")
from sahifa import page, VEO_NEG

CHARS = ("Keep every character and object exactly as in the start image for the whole clip: same faces, beards, clothes, colours and number of fingers. "
         "Qorbobo is an old man with a long white beard in a deep-blue velvet coat with white fur and golden embroidery (not a red Santa); "
         "the robot is a small silver-white robot with a black visor face, glowing blue dot eyes and a fluffy white beard, wearing a small copy of Qorbobo's blue coat and hat; "
         "Madina is a 7-year-old girl with two black braids, white bows, a small blue doppi cap and a mustard-yellow sweater; "
         "Buvi is a grandmother in a white headscarf, a deep-blue velvet vest and a blue, white and gold ikat dress. ")
TAIL = ("No one speaks and there is no lip-sync: mouths only smile, laugh or open in surprise; the narration is added later. No subtitles. "
        "Warm 3D animated family-film look, soft cinematic light. Main colours: deep blue, snow white and warm golden yellow.")
NEG_DIGITS = VEO_NEG.replace("no numbers, ", "no other numbers or digits besides the golden digits already in the image, ")

# (num, image, seconds, voice line, camera (uz), action, negative)
V = [
 ("1a", "s01a", 8, "1: To'xtang! Bu yil Qorboboning o'rniga robot keldi.",
  "Sekin yaqinlashish (push-in) Qorboboning yuziga",
  "Camera: slow push-in toward Qorbobo's shocked face in the left foreground, ending in a close-up of his eyes and open mouth. "
  "Continue exactly from the start image: Qorbobo stays frozen in the doorway, one hand still holding the edge of the door; his eyes widen even more, his bushy eyebrows rise higher, he blinks twice and leans back slightly in disbelief. "
  "Behind him, on the right, the robot sits in Qorbobo's carved armchair and waves one hand at him cheerfully, its blue eyes curved in a happy smile. The envelopes on the desk stay still.", VEO_NEG),
 ("1b", "s01b", 8, "2: Qarorgohga yaltiroq temir Qorbobo o'rnatildi. Chol esa qutisini olib, tog'dagi uyiga jo'nadi.",
  "Statik kamera, ko'z darajasida (harakatsiz)",
  "Camera: static, eye level, zero camera movement. "
  "Continue exactly from the start image: Qorbobo keeps walking slowly to the LEFT through the open front door on the left edge of the frame, holding the cardboard box with both hands; the tea bowl and the round glasses stay inside the box. "
  "His face is sad: eyebrows drawn together, eyes lowered. He steps over the snowy threshold and leaves the frame on the left; he never comes back. "
  "On the right, the robot in the carved armchair keeps waving, then turns back to the envelopes on the desk.", VEO_NEG),
 ("2", "s02", 8, "3: Robot tog'-tog' xatni bir soniyada o'qidi. Birorta sovg'a kechikmadi.",
  "Sekin uzoqlashish (pull-back), robot kameraga qaragan holda (aylanmaydi)",
  "Camera: slow pull-back straight from the front, revealing more of the window behind the robot; the camera never moves to the side and never circles. "
  "Continue exactly from the start image: the robot stays seated facing the camera the whole clip and never turns its head to the side; its hands move super fast, almost a blur, opening the blank envelopes one after another and sorting them into neat stacks; its blue dot eyes blink happily. "
  "The robot's hat stays exactly as in the image for the whole clip: a round blue velvet cap with a thick white fur band and golden embroidery, no pompom, no floppy pointed tip. Its round gold ear discs stay gold, they are not eyes. "
  "Behind it the window panes swing open by themselves, and the wrapped gift boxes with golden ribbons float up one by one and fly out through the open window into the dusk sky over the snowy mountains. The envelopes stay blank.", VEO_NEG),
 ("3", "s03", 8, "4: Lekin Yangi yil kechasi Madina sovg'asini ochib, negadir xafa bo'ldi.",
  "Sekin yaqinlashish Madinaning yuziga, ko'z darajasida",
  "Camera: slow push-in toward Madina's face at child eye level, ending in a medium close-up. "
  "Continue exactly from the start image: Madina lifts the lid fully off the glowing box, puts it aside and takes out a small doll in a yellow dress and a blue skirt; she smiles for a moment, "
  "then turns her head and looks up over her shoulder at the framed photo of her grandmother on the wall behind her. Her smile slowly fades, her eyebrows draw together, her lips press tight; "
  "she hugs the doll to her chest and lowers her head sadly. The glow from the box fades. Snow keeps falling outside the window.", VEO_NEG),
 ("4a", "s04a", 8, "5: Robot uning xatini qayta o'qidi: «Qo'g'irchoq.» Pastida esa kichkina qilib: «Buvijonim qishloqda yolg'iz. U ham biz bilan bo'lsin.»",
  "Fokus ko'chishi (rack focus): robot ko'zidan xatdagi rasmga",
  "Camera: static frame with a slow rack focus from the robot's sad eyes to the child's drawing, ending with the drawing sharp. "
  "Continue exactly from the start image: the robot holds the drawing still; the finger of its lower hand, already at the bottom of the page, gently taps the drawing of the grandmother twice and rests there; "
  "its sad blue eyes blink slowly and stay on the drawing. The drawing stays exactly the same: a doll at the top, wavy lines, a grandmother and a snowy house at the bottom; no writing appears. "
  "Snow falls outside the window; the lamp glows warmly.", VEO_NEG),
 ("4b", "s04b", 6, "6: Robotning javobi qisqa bo'ldi: «Buvi — mahsulot emas. Topilmadi.»",
  "Statik yaqin plan (hazil joyi), tepasi bo'sh",
  "Camera: static close-up, zero camera movement; the dark empty space at the top of the frame stays empty. "
  "Continue exactly from the start image: each blue eye on the robot's black visor turns into two small red crossed lines for two seconds, then back to puzzled blue eyes; "
  "the robot tilts its head to one side and shrugs both shoulders, still holding the letter low in its hands. Nothing else appears on the visor.", VEO_NEG),
 ("5", "s05", 8, "7: O'sha kecha robot tog'dagi kichkina uyning eshigini qoqdi. Birinchi marta yordam so'radi.",
  "Sekin uzoqlashish (pull-back), keng plan",
  "Camera: slow pull-back to a wider view of the small stone house at night. "
  "Continue exactly from the start image: the robot's happy eyes change to worried, drooping eyes; it knocks twice on the carved wooden door on the right with its raised hand. "
  "The door slowly swings open inward and warm golden light spills out onto the snow; the robot lowers its head shyly and holds the folded letter out toward the doorway with both hands. "
  "Nobody steps out of the door. Smoke rises from the chimney, stars shine, snow falls.", VEO_NEG),
 ("6", "s06", 8, "8: Qorbobo sandalda xatni o'qib, jilmaydi. Robot faqat yozilganini o'qiydi. Qorbobo esa satr orasini o'qiydi.",
  "Sekin yaqinlashish Qorboboning yuziga",
  "Camera: slow push-in toward Qorbobo's face, ending in a close-up. "
  "Continue exactly from the start image: Qorbobo looks at the child's drawing, his eyes glisten, his warm smile slowly grows and the corners of his eyes crinkle; "
  "he lowers the drawing, turns his head to the robot on the right and nods slowly. The robot's eyes brighten into happy curves and it straightens up, hands still on its knees. "
  "The tea bowl stays on the quilt; the drawing stays the same.", VEO_NEG),
 ("7", "s07", 8, "9: Robot chanani haydadi. Qorbobo esa uzoq qishloqqa borib, buvining qo'lidan tutdi.",
  "Kran pastga (crane down), chana bilan birga",
  "Camera: slow crane down following the sleigh to eye level. "
  "Continue exactly from the start image: the flying sleigh with the robot glides down from the upper left and lands softly on the snow behind Qorbobo on the left side of the frame; it stays on the ground. "
  "Buvi holds the round bread in one arm and places her free hand in Qorbobo's open palm; both smile warmly; Qorbobo keeps his other hand on his chest in respect. "
  "Then the two of them turn and take a few slow steps to the left toward the landed sleigh. The bread stays in Buvi's arm.", VEO_NEG),
 ("7b", "s07b", 6, "— (2–3 s musiqa, ovozsiz)",
  "Yonma-yon kuzatish (tracking) chana bilan o'ngga",
  "Camera: side tracking shot moving to the right at the same speed as the sleigh. "
  "Continue exactly from the start image: the sleigh flies from left to right over the snowy village roofs, leaving a trail of golden sparkles; Buvi laughs with wonder, hugging the bread; "
  "Qorbobo points ahead and laughs; the robot steers with the golden bar. The sleigh keeps flying to the right and never turns back. The city glow on the right horizon comes closer.", VEO_NEG),
 ("8", "s08", 8, "10: Buvi o'zi yopgan tandir noni bilan kirib keldi. Madina yugurib borib, uni quchoqladi.",
  "Qo'lda olingandek yengil kamera (handheld), bola balandligida",
  "Camera: gentle handheld at child height, following Madina. "
  "Continue exactly from the start image: Madina jumps up from the floor and runs to the right toward the open door at the back, throwing her arms around Buvi's waist; "
  "Buvi moves the bread to one arm and hugs Madina with the other, laughing with tears of joy. Snow falls behind them in the doorway; the tea bowls and the dried fruits on the dasturxon stay still.", VEO_NEG),
 ("9", "s09", 8, "11: Bobolarimiz bejiz aytmagan: qarisi bor uyning parisi bor.",
  "Sekin uzoqlashish, keng plan",
  "Camera: slow pull-back to the whole warm room. "
  "Continue exactly from the start image: the family laughs together; Buvi puts her arm around Madina and kisses the top of her head; the mother hugs Buvi's shoulder; the father laughs. "
  "Outside the frosty window Qorbobo and the robot keep waving, then step back from the glass and disappear into the falling snow. The food on the dasturxon stays still.", VEO_NEG),
 ("10a", "s10a", 8, "12 (boshi): Yarim tunda chanadan eski 2026 tushib, qorda erib ketdi... (tepada «XAYR, 2026!» — kodda)",
  "Kamera pastga egiladi (tilt down), tushayotgan 2026 ortidan",
  "Camera: tilt down following the falling golden number to the snowy ground. "
  "Continue exactly from the start image: the sleigh keeps flying to the right and leaves the frame; Qorbobo looks back with a gentle smile. "
  "The cracked golden number 2026 falls in slow motion (speed ramp: slow during the fall), turning slowly, down to the wide snowy ground among the lit trees; "
  "it hits the snow at normal speed with a heavy thud and a puff of snow, then melts like warm gold into a shining golden puddle that sinks into the snow. "
  "The digits keep exactly their shape 2, 0, 2, 6 until they melt; no other digits appear.", NEG_DIGITS),
 ("10b", "s10b27", 6, "12 (oxiri): ...O'rniga yangi, porloq 2027 keldi! (tepada «SALOM, 2027!» — kodda)",
  "Pastdan sekin yaqinlashish (low-angle push-in)",
  "Camera: low-angle slow push-in toward the golden number; the dark sky at the top stays empty. "
  "Continue exactly from the start image: the new golden number 2027 begins to glow brighter and brighter from inside; the snow on its tops slides off; golden sparkles fly up around it; "
  "behind it golden and white fireworks burst in the night sky over the trees and the distant tower. The small golden puddle beside it shines. "
  "The digits keep exactly their shape 2, 0, 2, 7 for the whole clip; they never change, morph or add other characters. Nobody in the frame.", NEG_DIGITS),
 ("10c", "s10b", 8, "13: AI ishni tez qiladi. Mehrni esa odam beradi. Ikkalasi birga — zo'r jamoa.",
  "Orqadan kuzatib oldinga uchish (follow), sekin",
  "Camera: aerial follow shot from behind, slowly moving forward. "
  "Continue exactly from the start image: the sleigh flies forward away from the camera over the glowing snowy city toward the lit tower, getting smaller, leaving a golden sparkle trail; Qorbobo keeps waving; the robot steers. "
  "City lights twinkle, small golden and white fireworks burst softly far ahead near the tower, stars shine, snow falls. No signs or writing appear on any building.", VEO_NEG),
]

DONE = {"1a", "1b", "2", "3", "4a", "4b", "5", "6", "7", "7b", "8", "9", "10a", "10b"}
cards = []
for num, img, sec, voice, cam, act, neg in V:
    if num in DONE: continue
    p = f"Veo Lite. Vertical 9:16 video, {sec} seconds. " + act + " " + CHARS + TAIL + "\n" + neg
    cards.append(dict(num=num, title=f"{num}-sahna — Veo Lite, 9:16 (tik), {sec} s", shot=f"web/{img}.webp", shotcap="Veo Lite'da qiling — shu rasmni yuklang",
                      whatlbl=f"Ovoz {voice}", what="", cam=cam, prompt=p))
page("Qorbobo va Robot", "«Qorbobo va <em>Robot</em>» — video",
     "Hamma kliplarni <b>Veo Lite</b>da qiling. Tayyor: 14 ta. Qolgan 1 ta klip: 10c. Har sahnada: tasdiqlangan rasm (Veo'ga shuni yuklang), ovoz qatori, kamera harakati va prompt. Format 9:16. Tayyor kliplarni yuboring, tekshiraman.",
     cards, "/tmp/claude-0/s/636680723691/scratchpad/qorbobo/sahnalar.html")
print(len(cards))
