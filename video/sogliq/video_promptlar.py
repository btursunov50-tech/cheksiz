# «Sog'liq kartasi» — Veo promptlari (rasm → video), 9:16, 8 s. AVVAL shu yoziladi; rasm_promptlar.py shu harakatning BOSHINI chizadi.
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, "..", "..", ".claude", "skills", "promptlar")); from sahifa import page, VEO_NEG
STYLE = ("Keep exactly the same warm hand-painted semi-realistic cartoon look as the attached image for the whole clip; it never turns into a photo or a different style and never cuts to another scene. "
         "Keep every character exactly as in the image for the whole clip: the same face, age, hair, clothes and colours (Bobo: black do'ppi, royal-blue striped chapan, white beard; "
         "Jasur: bright red hoodie; Sardor: emerald-green track jacket). Every person has exactly two hands with five fingers.")
QUIET = "Only quiet natural sounds, no music."
S = [  # (raqam, ovoz qatori, kamera (uz), Veo harakati)
 ("1", "1", "Sekin push-in Jasurga",
  "Slow push-in toward Jasur. Night, the wooden tapchan (so'ri) under the grapevine. Jasur, sitting cross-legged, takes a quick sip from the plain energy-drink can, lowers it, "
  "then spreads both arms wide with a cocky grin and says in Uzbek: \"Bobo, bir marta yashaymiz-ku! Yigirma yoshda soat o'nda uxlaymanmi?\" His lips and jaw move naturally for the whole line. "
  "Bobo at the right edge of the frame only listens, holding his tea bowl, mouth closed."),
 ("2", "2", "Statik o'rta yaqin plan, Bobo",
  "Static medium close-up on Bobo, the camera does not move. Bobo slowly sips tea from the white piyola, lowers it, raises one bushy white eyebrow, wags one finger gently and says in Uzbek "
  "with a sly smile: \"Hamma kechasi uchda uxlasa, sen ham uchda uxlaysanmi? Hamma quduqqa sakrasa-chi?\" His lips, beard and jaw move naturally for the whole line; his eyes twinkle with humour."),
 ("3a", "3", "Rack focus: bankadan Boboning yuziga",
  "Rack focus: the shot starts sharp on the plain energy-drink can in Jasur's hand in the foreground, then the focus slowly moves to Bobo's face behind it. Bobo looks at the can, lightly taps it once "
  "with one finger and says in Uzbek: \"Bolam, ichib turgan energetiging haqida keyinroq aytib beraman.\" His lips move naturally. Jasur's hand keeps holding the can still; the can stays closed in his hand."),
 ("3b", "3", "Push-in Jasurning yuziga (close-up)",
  "Slow push-in to a close-up of Jasur's face, lit by the warm lamp. Jasur is SILENT for the whole clip: his lips stay pressed together and never open, his jaw does not move, he does not talk, laugh or whisper; he only listens to Bobo (off screen). His cocky closed-mouth smile slowly fades: "
  "his eyebrows draw together, he blinks twice, tilts his head slightly and looks puzzled, as if hearing something new for the first time. Only his eyes, eyebrows and head move; the mouth stays closed until the last frame."),
 ("4", "4", "Sekin push-in kartaga",
  "Slow push-in. In soft golden light against a dark background, the single green card with the dark-red border and the large light-red heart slowly floats straight down and lands gently flat in the "
  "two open young palms below; the card always faces the camera, front side up, the heart fully visible and steady in the centre of the frame; it never turns, never flips and never leaves the palms. "
  "The heart keeps exactly the same bright saturated red colour as in the image for the whole clip, it never turns pale, pink, peach or white; only a soft golden glow shines AROUND the card. The small gold chip stays a small rectangular chip, never round. The card keeps its thin flat shape and sharp red border. The inside of the heart stays plain and empty."),
 ("5", "5", "Handheld, kiosk oldida",
  "Slightly handheld camera at a small night street kiosk lit by warm lamps. Jasur, yawning, taps the green card with the concentric red-gold-green heart rings on the plain grey payment terminal, the terminal "
  "light blinks green, then he slips the card into his hoodie pocket, picks up the wrapped burger with that same hand and walks away to the left out of the frame, still yawning, his phone glowing in his other hand; the two cans stay on the counter. "
  "He does not speak. The terminal screen shows only a plain green light, no digits."),
 ("5b", "5", "Sekin truck o'ngga, karavot bo'ylab",
  "Slow truck to the right along the bed, the camera moves sideways and stops at Jasur's face. Night, a dark small bedroom lit only by the cold white-blue light of the phone. "
  "Jasur lies on his side on the bed under a dark blanket, in his bright red hoodie, holding the phone in front of his face with one hand and scrolling with his thumb. "
  "His eyes are red and heavy, with dark circles; he yawns widely once (if he is already yawning, he finishes that yawn and closes his mouth), blinks slowly, then without looking reaches with his free hand to the plain dark energy-drink can on the nightstand, "
  "takes one sip, puts the can back on the nightstand and keeps scrolling. On the wall above the nightstand a plain round clock with tick marks and no numbers; its hands stay at three o'clock and do not move. "
  "He does not speak; his mouth opens only for the yawn and the sip. The phone screen shows only a soft glow, nothing readable."),
 ("6a", "6", "Sekin push-in ko'zaga; tanga tushishi sekin",
  "Slow push-in toward the glass jar on the wooden desk in Sardor's room at night. Sardor holds exactly ONE gold coin between two fingers above the jar opening. He lets go once: that one coin falls in slow motion and lands on the few coins at the bottom "
  "with a soft clink, then normal speed; after that his fingers are empty and no other coin ever appears in his hand. He does not raise his hand or show the coin to the camera. Sardor smiles calmly, then reaches to the desk lamp and switches it off; the room turns soft night blue. He does not speak."),
 ("6b", "6", "Tracking yon tomondan",
  "Side tracking shot moving right with Sardor. Early morning in the quiet mahalla street, soft pink sunrise. Sardor jogs steadily to the right, drinks from the plain water bottle while running, "
  "and keeps running right until he leaves the frame on the right; he never turns back. He does not speak."),
 ("7", "7", "Statik o'rta plan",
  "Static medium shot at night on the tapchan. Jasur, holding the energy-drink can in his right hand, laughs and points with his free left hand across the street toward the houses on the left, where one lit window goes dark, and says in Uzbek: "
  "\"Ular rosa zerikarli-ku!\" His lips move naturally; he leans back laughing. Bobo beside him only shakes his head with a calm smile, mouth closed."),
 ("8", "8", "Statik, time-lapse",
  "Static camera, time-lapse. The same glass jar on Sardor's wooden desk by the window, next to the brass desk lamp: daylight and night quickly change outside the window again and again, and each time one more gold coin drops into the jar; "
  "the jar slowly fills up with gold coins to the top. Only the light outside changes and the coins rise; nothing else moves."),
 ("9a", "9", "Juda sekin push-in kartaga",
  "Very slow push-in. The green card with the concentric red-gold-green heart rings lies flat on a dark wooden table. The heart rings slowly lose their colour one by one from the outside in and turn dull grey, "
  "and a thin crack runs across the heart from top to bottom. The card itself never moves; only the heart fades and cracks."),
 ("9b", "9", "Statik, zinapoya (kamera tepada)",
  "Static camera at the top of the stairs looking down. In an apartment stairwell, Jasur at 35 (the same face, stubble, sweaty, red hoodie) climbs toward the camera very slowly, one hand on the rail "
  "and the other pressed to his lower back, panting with his mouth open and wincing. Sardor at 35 (still fit, the same face, emerald-green track jacket) jogs up lightly behind him, passes him on the "
  "left side with a friendly nod and keeps running up past the camera, leaving the frame at the left edge; he never comes back. Jasur keeps climbing slowly. Nobody speaks."),
 ("10", "10", "Pull-back (orqaga)",
  "Slow pull-back. Jasur at 35 stands at the glass door of a fitness club (dumbbell racks visible inside, no signs) holding a long paper receipt; the receipt keeps unrolling down to the floor "
  "and he stares at it in shock: eyes wide, eyebrows high, mouth open, then he slaps his forehead. The receipt shows only faint grey lines, no readable text. He does not speak."),
 ("11", "11", "Keng plan, sekin truck o'ngga (to'p ortidan)",
  "Wide shot, slow truck to the right following the ball, daytime in the mahalla yard. Bobo dribbles the football a few quick light steps to the right, the two laughing grandchildren running beside him, and passes the ball with his right foot to Sardor on the right, who stops it; "
  "and says in Uzbek with a big grin: \"«Zerikarli»lar esa keshbekini sarflaydi. Mana men, yetmishda ham nevaralarim bilan to'p tepaman!\" His lips move naturally. Jasur (20, red hoodie, no glasses) at the left keeps running after them, then stops after a few steps, "
  "bends over with his hands on his knees, panting. The ball moves only by kicks, never by itself."),
 ("12", "12", "Sekin push-in, yaqin plan",
  "Slow push-in to a close two-shot on the tapchan in the warm evening light. Bobo keeps his left hand resting gently on Jasur's shoulder, gestures softly with his open right hand and says softly in Uzbek: \"Sog'lik — tuman boylik. Hayot va sog'likni "
  "senga Yaratguvchi va ota-onang omonat qilib bergan.\" His lips move naturally, his face warm and serious. Jasur, mouth closed, first looks at Bobo, then slowly looks down at the energy-drink can in his hands, "
  "puts it down on the carpet beside him and looks back up at Bobo, thoughtful; the can stays down and he never picks it up again. The two tea bowls on the table stay where they are."),
 ("6c", "6", "Statik makro, yaqin plan; tanga tushishi sekin (speed ramp)",
  "Static macro close-up, the camera does not move. Sardor's fingers hold exactly ONE gold coin above the open glass jar. The fingers open once: that single coin falls straight down in slow motion, turning slightly, and lands on the few coins at the bottom of the jar with a soft clink and a tiny bounce, then normal speed. "
  "Right after letting go, his hand moves up and out of the top of the frame and never comes back. No other coin appears anywhere: one coin falls, one coin lands, the coins at the bottom stay the same few plus this one. His other hand rests still on the desk. He does not speak."),
 ("10b", "10", "Sekin push-in yuzga (hayrat)",
  "Slow push-in toward Jasur's face. Jasur keeps holding the top of the long paper receipt in one hand; the receipt keeps hanging straight down to the floor and never falls, he never drops it. "
  "His shock grows: eyes wide, eyebrows high, mouth open; then he slowly raises his free hand and slaps his own forehead, closes his eyes for a moment, cheeks tight, and shakes his head slightly while the hand stays on his forehead. "
  "Nothing new appears in front of him: no table, no counter, no other objects. The receipt shows only faint grey lines, no readable text or numbers. He does not speak."),
 ("11b", "11", "Sekin truck o'ngga (to'p ortidan), keyin to'xtaydi",
  "Slow truck to the right following the ball, then the camera stops. Bobo, still moving to the right, kicks the football once with his right foot to the right; the ball rolls along the ground to Sardor (emerald-green track jacket) who comes in from the right edge and stops it under his sole; the ball stays still under his foot. "
  "Bobo stops, turns his face toward the camera with a big proud grin, eyes crinkled, and says in Uzbek: \"Mana men, yetmishda ham nevaralarim bilan to'p tepaman!\" His lips and jaw move naturally with the words and his hand gestures toward the children. "
  "The little girl in the blue dress keeps laughing and stops next to him. Jasur (20, red hoodie, no glasses) at the left slows down, stops and bends over with his hands on his knees, panting, mouth closed. "
  "Every person keeps their own face and clothes; no person merges with another, no new people appear, there is only one ball and it moves only when kicked."),
 ("12b", "12", "Sekin push-in, yaqin ikki kishi",
  "Slow push-in to a closer two-shot. Bobo keeps his left hand resting gently on Jasur's shoulder for the whole clip, gestures softly with his open right hand and says softly in Uzbek: \"Hayot va sog'likni senga Yaratguvchi va ota-onang omonat qilib bergan.\" His lips move naturally, his face warm and serious. "
  "Jasur, mouth closed, looks down at the can in his hands, then leans forward and puts it down on the table next to the tea bowls, lets go, and slowly looks up at Bobo, thoughtful; he never picks the can up again. "
  "The can stays exactly as in the image: a plain matte dark-blue can with nothing printed on it, no letters, no logo, no label, on every side. The teapot and tea bowls stay where they are."),
]
DONE = {"1", "2", "3a", "3b", "4", "5", "6a", "6b", "7", "8", "9a", "5b", "9b", "10", "11", "12", "6c", "10b", "11b", "12b"}  # tayyor kliplar (clips/sNN.mp4)
def prompt(p): return f"Make this video with Veo Lite. Vertical 9:16 video, 8 seconds, from the attached image (this image is the first frame). {p} {STYLE} {QUIET} No subtitles.\n{VEO_NEG}"
VID = {n: p for n, ln, c, p in S}
if __name__ == "__main__":
    cards = [dict(num=n, title=f"{n}-sahna — video, 9:16 (tik), 8 s", shot=(lambda w: w if os.path.exists(os.path.join(D, w)) else None)(f"web/s{n.zfill(2) if n.isdigit() else n.zfill(3)}.webp"),
                  whatlbl="Videoda", what=p, cam=c, prompt=prompt(p)) for n, ln, c, p in S if n not in DONE]
    page("Sog'liq kartasi sahnalari", "«Sog'liq kartasi» — <em>Veo promptlari</em>", ("Har prompt «Make this video with Veo Lite» bilan boshlanadi." if cards else "✅ Hamma kliplar tayyor (16 ta). Endi video yig'iladi."), cards, os.path.join(D, "sahnalar.html"))
