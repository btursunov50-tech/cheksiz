# Kuzgi ertalabki post: O'zbekiston obidalari (egasi, 2026-11-05)

Egasi: «har kunlik kanalga qo'yiladigan rasmlar kuzga mos, O'zbekistonga moslab: qadimiy inshootlar, binolar, shaharlar, kuz holati bilan».

Ish tartibi:
1. Egasi 7 ta rasmni ChatGPT/Gemini'da yaratadi (promptlar egasiga chatda berildi; joylar quyidagi jadvalda), kvadrat 1:1.
2. Claude har rasmni tekshiradi (obida haqiqiyga o'xshaydimi, soxta yozuv, suv belgisi, yuzlar), `kuz/<nom>.jpg` ga saqlaydi.
3. `bash all_kuz.sh`: rasm sekin yaqinlashadi, zarang barglari tushadi, tepada «XAYRLI TONG», kun, tilak va joy nomi, pastda shior va brend.
4. `out_kuz/*.mp4` → `infinite/media/tong/` (eski gulli videolar git tarixida va `all.sh` bilan qayta chiqadi). Bahorda gullarga qaytamiz.

| Kun | Fayl | Joy |
|---|---|---|
| Dushanba | kuz/registon.jpg | Samarqand, Registon |
| Seshanba | kuz/poikalon.jpg | Buxoro, Poi Kalon (Minorai Kalon) |
| Chorshanba | kuz/xiva.jpg | Xiva, Ichan Qal'a (Kalta Minor) |
| Payshanba | kuz/hazratiimom.jpg | Toshkent, Hazrati Imom |
| Juma | kuz/shahrisabz.jpg | Shahrisabz: Amir Temur haykali va Oqsaroy (egasi tanladi, 2026-11-06) |
| Shanba | kuz/teleminora.jpg | Toshkent teleminorasi va bog' |
| Yakshanba | kuz/qoqon.jpg | Qo'qon, Jome masjidi (2026-11-06: Xudoyorxon o'rdasi o'rniga, xonning nomi zolim sifatida qolgan) |

Kompozitsiya: obida markazda, tepa chorak bo'sh osmon (sarlavha), pastki beshdan bir barg bilan qoplangan yo'lak (shior). Ranglar: oltin-sariq barglar, feruza koshin, och krem osmon.
Egasi yuborgan 3 ta internet rasmi (park, teleminora surati) ishlatilmaydi: muallifi noma'lum.

## Holat (2026-11-06)
- 5 ta rasm keldi (chat orqali 414×414, kattalashtirilgan): registon, poikalon, xiva, hazratiimom, teleminora. Asl fayllar GIF: chat ularni harakatsiz kichik rasmga aylantiradi, shuning uchun asli GitHub orqali `video/tong/kuz/` ga yuklanadi.
- Egasi: tushayotgan barglar orasida jigarrang barglar bo'lsin; 3 tasida yomg'ir (seshanba, payshanba, shanba; `all_kuz.sh` 6-ustun = 1).
- 7 ta rasm hammasi keldi. Qo'qon enli (720×237): o'rtada tiniq, tepasi osmon rangi bilan to'ldirildi; 1:1 qayta yaratilsa almashtiriladi. Videolar `infinite/media/tong/` ga qo'yildi (2026-11-06).

## Ovoz (2026-11-06)
Egasi yuborgan «Tabsirah» nashidi, 1:26.4–1:33.35 (6.95 s), past ovoz (−24 LUFS). Rus subtitri bo'yicha misralar: «Мы несём лучший путь жизни» → «И мы пришли, чтобы осветить каждую тьму» (eng yaxshi hayot yo'lini olib kelamiz / har bir zulmatni yoritish uchun keldik). Azon ishlatilmadi (bomdoddan oldin chalg'itishi mumkin). Ovoz bo'lgani uchun post endi `sendVideo` bilan ketadi (GIF ovozsiz).

## Qish (2026-12-01)
Egasi «Mürren» qishki videosini yubordi (`video/tong/qish/video/murren_manba.mp4`, 4:04, 1280×720; Shveytsariya, egasiga yuborilgan, muallifi boshqa odam — mualliflik huquqi xavfi egasiga aytildi). Undan 7 ta qorli bo'lak (162, 169, 178, 185, 193, 222, 232 s; 1:1 o'rtadan, «MÜRREN» yozuvi kesib tashlangan), ustida qor yog'adi (`snow=1`), yozuvlar shaffof qatlam (`clear=1`, `PNG=1`), shior ortida to'q yo'lak. `bash all_qish.sh`. `MEDIA_VER = "qish2026"`. Bahorda (1-mart) gullarga qaytiladi (`all.sh`).
Kodda qishlatish ham bor: `qishla.py` (kuzgi rasmni qishga; Registon namunasi `qish/registon.jpg`), hozir ishlatilmayapti.
- 2026-12-02: juma = egasining Shahrisabz Oqsaroy surati (`qish/oqsaroy_asl.jpg`), `qishla_yashil.py` bilan qishga aylantirildi (o't va daraxtlar qor, yo'lakda qor), qor yog'adi; shior ortida to'q yo'lak (snow=1). MEDIA_VER = qish2026b.
- 2026-12-02: qish rotatsiyasi (egasi): juma har doim Oqsaroy; qolgan 6 kun 12 ta video navbat bilan (`qish01`…`qish12`: toq raqam — egasining shahar rasmlari: Chorsu, Registon, Xiva Islom Xo'ja, Buxoro Minorai Kalon, Islom sivilizatsiyasi markazi, Yangi O'zbekiston bog'i; juft — Mürren tog'lari), 2 haftada bir aylanadi, 1-dekabr – 28/29-fevral (`bot/tong.js` `winterFile`). Videoda kun nomi yo'q, kun va tilak caption'da. Sivilizatsiya rasmidagi noto'g'ri yozuv («TDTU») kesib tashlandi. 1-martdan `dushanba.mp4`… ga qaytadi — bahor videolarini (`all.sh`) o'sha kungacha qayta chiqarish kerak.
