---
name: promptlar
description: Video loyihasi uchun rasm (ChatGPT) va video (Veo/Kling) promptlarini egasining barcha qoidalari bilan yozadi va bitta Artifact sahifaga (rasm, nima bo'ladi, kamera, prompt, «Nusxa olish») chiqaradi. Egasi rasm/video prompt so'raganda, rasmlar tasdiqlanib video bosqichiga o'tilganda yoki prompt tuzatilganda ishlating.
---

# Promptlar

Namuna loyiha: `video/qora/` (`rasm_promptlar.py`, `video_promptlar.py`). Sahifa quruvchi: `.claude/skills/promptlar/sahifa.py` (`page()`, `VEO_NEG`, `neon()`).

## Har bir promptdagi majburiy qoidalar (CLAUDE.md)
1. **Format** sarlavhada va ichida: «**4-sahna — 9:16 (tik), 8 s**» va `Vertical 9:16 image/video`.
2. **To'liq blok**: umumiy uslub matni har promptning ichida takrorlanadi; «buni boshiga qo'shing» demang.
3. **Ranglar**: kadrda 2–3 asosiy rang, nomlari bilan (Kalamushqirdan faqat ranglar).
4. **Qahramon**: to'liq tavsif (yosh, yuz shakli, soch, kiyim); Diyor bo'lsa neon chiziq batafsil (`neon()`); «Keep the character exactly as in the reference image»; qo'llar soni.
5. **Namuna**: «Attach the reference image…» deyilsa, o'sha rasm sahifada prompt yonida turadi va chatda ham yuboriladi (qaysi promptga ekani yozilib). Yuz o'zgarsa — eng yaxshi tasdiqlangan sahna rasmini ham biriktiring.
6. **Plan**: hissiy joyda close-up / push-in va yuz ifodasi batafsil (ko'z, qosh, og'iz); kuchli ifodada «not an adult, round young face», kamera ko'z darajasida.
7. **Matn yo'q**: «No text, no letters, no numbers, no logos, no watermark». Kerakli yozuv (narx, BANK) — rasmda bo'sh joy, keyin kodda yoziladi; qisqa so'z bo'lsa harfma-harf (B-A-N-K).
8. **Veo qo'shimcha**: kamera harakati bilan boshlanadi (qo'shni sahnalarda takrorlanmaydi; statik = nol harakat); rasmdagi harakatni davom ettiradi (yo'nalish qaytmaydi); qahramonlar aniq harakat qiladi; gapiruvchi personaj `X says in Uzbek: "..."` (so'zsiz rolikda: «silent film, does not speak»); muhim tushishda sekinlashuv (speed ramp); joy nomlari (bazaar, bank vault) yozuv chaqirishi mumkin — kerak bo'lmasa sirtlarni tasvirlang; alohida oxirgi qator `VEO_NEG`.
9. **Boshlang'ich kadr** (egasi, 2026-11-08, «Qora kvadrat» 8): rasm — harakatning BOSHI (devor oldida turibdi), hech qachon o'rtasi yoki oxiri emas (yarmi devorga kirib bo'lgan). Video promptda yo'nalish aniq va teskarisi taqiqlangan («kiradi va yo'qoladi, hech qachon qaytib chiqmaydi»). Ssenariy qatori → rasm prompti → video prompt bitta zanjir: bir xil harakat, yo'nalish, buyumlar; qo'shni sahnalar ulanadi.
10. **Mantiq**: sahna haqiqatga mos (muzlatkichdan issiq somsa chiqmaydi, varaq g'oyib bo'lmaydi, og'izdan tutun yo'q).

## Ish tartibi
0. **AVVAL VEO PROMPTI, KEYIN RASM PROMPTI** (egasi, 2026-12-02, «har bir video va rasm uchun saqla»): rasm promptini yozishdan oldin shu sahnaning Veo promptini to'liq yozing (`video_promptlar.py`), keyin rasmni aynan o'sha harakat BOSHLANADIGAN payt qilib yozing (barmoq ekranga ketyapti, ayollar do'konga yaqinlashyapti — o'tib ketgan emas; qog'oz uzatilyapti — olingan emas; zanjirda faqat birinchi juft shivirlaydi). Rasm sahifasida har kartada «→ VIDEODA: …» (Veo promptidagi harakat) ko'rsatilsin (`rasm_promptlar.py` `video_promptlar.py` dagi `S` ni o'qiydi, «Sarafan radio» namunasi). Yo'nalish, rekvizit holati va keyingi sahnaga ulanish shu bosqichda tekshiriladi.
1. Loyihada `rasm_promptlar.py` / `video_promptlar.py` yozing (ro'yxat `S`, `prompt()` funksiyasi) — `sahifa.page()` bilan HTML, `.txt` bilan matn.
2. Sahifani bitta Artifact sifatida chop eting (birinchi marta `Artifact quickstart` → publish, `files` bilan `web/*.webp`); keyin har o'zgarishda **o'sha fayl yo'li** bilan qayta publish (URL o'zgarmaydi). Rasmlar tasdiqlangach sahifa video bosqichiga o'tadi: faqat tasdiqlangan rasm, nima bo'ladi, kamera, Veo prompt.
3. Chatda: image promptlar — har biri alohida kod blokida (to'liq); Veo promptlar — faqat sahifada (chatda havola va qaysi sahnalar qo'shilgani), lekin tuzatilgan bitta prompt chatda ham berilishi mumkin.
4. Commit, PR, squash-merge.


## Faqat qolganlar (egasi, 2026-12-08)
Sahifada FAQAT hali qilinmagan sahnalar turadi. Rasm yoki klip tasdiqlanishi bilan sahnani `DONE` ga qo'shing, sahifani qayta chiqaring va qolganlarini ayting. So'ramasa ham, har safar.
