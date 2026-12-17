# «Qorbobo va Robot»: ovoz voice.wav (base.wav + 50.95 s da 3 s oraliq 7b uchun). Vaqtlar pauzalardan.
SUB = [
 (0.15, 2.6, "S", "{\\bord8\\shad4}To'xtang! Bu yil Qorboboning o'rniga robot keldi."),
 (3.45, 6.3, "S", "{\\bord8\\shad4}Qarorgohga yaltiroq temir Qorbobo o'rnatildi."),
 (6.3, 9.1, "S", "{\\bord8\\shad4}Chol esa qutisini olib, tog'dagi uyiga jo'nadi."),
 (9.82, 11.6, "S", "{\\bord8\\shad4}Robot tog'-tog' xatni bir soniyada o'qidi."),
 (11.6, 13.42, "S", "{\\bord8\\shad4}Birorta sovg'a kechikmadi."),
 (14.1, 18.37, "S", "{\\bord8\\shad4}Lekin Yangi yil kechasi Madina sovg'asini ochib, negadir xafa bo'ldi."),
 (19.06, 21.56, "S", "{\\bord8\\shad4}Robot uning xatini qayta o'qidi: «Qo'g'irchoq.»"),
 (22.08, 23.7, "S", "{\\bord8\\shad4}Pastida esa kichkina qilib:"),
 (23.7, 26.72, "S", "{\\bord8\\shad4}«Buvijonim qishloqda yolg'iz. U ham biz bilan bo'lsin.»"),
 (27.46, 28.85, "S", "{\\bord8\\shad4}Robotning javobi qisqa bo'ldi:"),
 (29.34, 31.39, "R", "{\\bord8\\shad4}«Buvi — mahsulot emas. Topilmadi.»"),
 (32.22, 35.11, "S", "{\\bord8\\shad4}O'sha kecha robot tog'dagi kichkina uyning eshigini qoqdi."),
 (35.52, 37.1, "S", "{\\bord8\\shad4}Birinchi marta yordam so'radi."),
 (37.88, 40.15, "S", "{\\bord8\\shad4}Qorbobo sandalda xatni o'qib, jilmaydi."),
 (40.56, 42.54, "R", "{\\bord8\\shad4}Robot faqat yozilganini o'qiydi."),
 (43.0, 45.15, "S", "{\\bord8\\shad4}Qorbobo esa satr orasini o'qiydi."),
 (46.02, 47.5, "S", "{\\bord8\\shad4}Robot chanani haydadi."),
 (47.5, 50.81, "S", "{\\bord8\\shad4}Qorbobo esa uzoq qishloqqa borib, buvining qo'lidan tutdi."),
 (54.27, 57.32, "S", "{\\bord8\\shad4}Buvi o'zi yopgan tandir noni bilan kirib keldi."),
 (57.79, 59.96, "S", "{\\bord8\\shad4}Madina yugurib borib, uni quchoqladi."),
 (60.56, 62.3, "S", "{\\bord8\\shad4}Bobolarimiz bejiz aytmagan:"),
 (62.3, 65.1, "S", "{\\bord8\\shad4}qarisi bor uyning parisi bor."),
 (65.93, 71.28, "S", "{\\bord8\\shad4}Yarim tunda chanadan eski 2026 tushib, qorda erib ketdi."),
 (71.71, 75.86, "S", "{\\bord8\\shad4}O'rniga yangi, porloq 2027 keldi!"),
 (76.54, 79.77, "S", "{\\bord8\\shad4}AI ishni tez qiladi. Mehrni esa odam beradi."),
 (80.27, 82.61, "S", "{\\bord8\\shad4}Ikkalasi birga — zo'r jamoa."),
 (83.34, 85.93, "S", "{\\bord8\\shad4}Yangi yil tabrigi yoki xarid ro'yxati kerakmi?"),
 (86.31, 89.36, "S", "{\\bord8\\shad4}@sahiychishopbot bir daqiqada tayyorlab beradi."),
]
CUT = [0, 3.0, 9.46, 13.76, 18.7, 27.09, 31.8, 37.5, 45.6, 50.95, 54.1, 60.26, 65.5, 71.5, 76.2, 83.0, 89.9]
CLIP = [f"k{i:02}" for i in range(1, 17)]
START = {}
AV_LINE = (90.11, 94.5)
TEXT = [
 (0.2, 3.0, "QORBOBO O'RNIGA ROBOT", 78, "FFC23A", (540, 250)),
 (29.3, 31.75, "TOPILMADI", 130, "FF3030", (540, 300)),
 (66.0, 71.45, "XAYR, 2026!", 110, "FFC23A", (540, 300)),
 (71.7, 76.15, "SALOM, 2027!", 120, "FFE680", (540, 300)),
 (83.3, 89.9, "Botdan so'rang:", 66, "FFFFFF", (540, 640)),
 (83.3, 89.9, "@sahiychishopbot", 92, "FFC23A", (540, 750)),
 (83.3, 89.9, "Tabrik • Xarid ro'yxati", 56, "FFFFFF", (540, 850)),
]
MUSIC_FADE = 5
