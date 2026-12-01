# «Ikki dehqon» — ssenariy, ovoz, rasm promptlari (2026-12-01)

Asos: `ideas/uch-tovuq.md`. Hikoyachi: Usta ovozi (Manus, 1 WAV, 1000 Hz BIP). 9:16, ~1:50, 13 ta Veo klip.
Qahramonlar: **Shodmon** (pulni bugunoq sarflaydi; dumaloq yuz, mo'ylov, soqolsiz, xira ko'k ko'ylak, to'q ko'k do'ppi) va **Sobir** («sabr»dan; cho'zinchoq yuz, kalta qora soqol, oq ko'ylak ustidan g'isht-qizil nimcha, oq-qora chust do'ppi).
Uslub: iliq qo'lda chizilgan ertak kitobi, yumshoq 3D-rasm ko'rinishi; har kadrda 2–3 asosiy rang: iliq sariq, osmon ko'k, g'isht qizil.
Bot: nasiya jami narxi (`bot/knowledge.js`).

Sahnalar zanjiri va ovoz bloki: chatdagi 2026-12-01 xabarida (13 qator). Navbat: 1) ref_shodmon, ref_sobir → tasdiq; 2) 13 sahna boshlang'ich kadrlari (Artifact sahifa, refs bilan); 3) Veo promptlari.

## Kliplar tekshiruvi (2026-12-01)
| Klip | Ishlatiladigan qism | Izoh |
|---|---|---|
| s1a | 0–7.9 s | odam yo'q, karnay → tomlar ✅ (s1a_v1 eski: tomda 3D odamlar, faqat 0–1.2 s) |
| s1b | 0–3.4 s | o'ng hovli fermaga aylanadi ✅; 3.5 s dan Shodmon va chap hovli yo'qoladi ❌ |
| s2 | 0–7.9 s | neon savatlar saqlangan ✅; 6 s dan kulrang ro'molli o'tkinchi ayol (mayli) |
| s3a | 0–6.4 s | neon quti saqlangan ✅; 6.5 s dan sotuvchi kiyimi o'zgaradi, quti ikkilanadi ❌ |
| s3b | 0–7.9 s | fasllar almashadi (yoz → kuz → qish → bahor), «NASIYA» va neon oxirigacha saqlangan ✅ |
| s4a | 0–7.9 s | Sobir tuxum qo'yadi, tovuq qutiga chiqadi, neon saqlangan ✅ |
| s4b | 0–7.9 s | tuxumlar yoriladi, 2 ta jo'ja chiqadi, neon saqlangan ✅ |
| s5 | 0–7.9 s | ishchilar tuxum ortadi, mashina ketadi, kamera yuqoriga ✅ |
| s6 | 0–1.9 s | 2 s dan Shodmonning yuzi multfilmga aylanadi (katta mo'ylov, boshqa yuz) ❌ — qayta (profilda qoladi) |
| s6 (v2) | 0–2.0 s | yana Shodmonning yuzi multfilmga aylanadi ❌ → yangi boshlang'ich kadr k6b (faqat 3 chol, Shodmonsiz, k6 dan kesilgan) |
| s7 | 0–3.0 s | orqadan yuradi ✅; 3 s dan o'girilganda yuzi multfilmga aylanadi ❌ — 0–3 s sekinlashtiriladi (1.8x) |

Saboq: Veo Shodmon kameraga o'girilganda yuzini karikaturaga aylantiryapti (mo'ylov kattalashadi). Promptlarga «face never a cartoon, mustache keeps the same size» qo'shildi; iloji bo'lsa yuzi burilmaydigan harakat.
| s6 (v3) | — | egasi eski k6 kadridan qildi (Shodmon bor) → yuz yana buzildi; k6b (Shodmonsiz) bilan qilinadi |
| s8a | 0–7.9 s | Sobir yaqin planda, tuxum bilan gapiradi, yuzi o'zgarmaydi ✅ |

Saboq 2 (2026-12-01): Veo Shodmonning yuzini u kameraga o'girilganda yoki ifoda o'zgarganda karikaturaga aylantiradi; promptdagi «never a cartoon» yetmaydi. Yechim: Shodmon boshini pastga egib yoki profilda turadi, ifodasi o'zgarmaydi, yuzi kichik; kerak bo'lmasa uni kadrdan chiqarish (k6b).
| s6 (v4, k6b) | 0–7.9 s | 3 chol shivirlashadi, Shodmon yo'q, yuzlar barqaror ✅ |

Musiqa (egasi, 2026-12-01): 4 — «Ethnic Tribal Jungle Music» (freemusicforvideo, Pixabay, 2:00), `music/4-…495619.mp3`.
| s8b | 0–7.9 s | Sobir tuxumni beradi, Shodmon boshi egilgan, yuz barqaror ✅ |
| s9a | 0–7.9 s | shomda tuxum bilan yuradi ✅ |
| s9b | 0–7.9 s | hovlida o'ylanadi, quti neon saqlangan ✅ |
| s10 | 0–7.9 s | tuxum qutiga qo'yiladi, qo'llar chiqib ketadi, neon saqlangan ✅ |
| s11_v2 | 0–7.9 s | Shodmon uyga kiradi, kamera osmonga, ikkinchi odam yo'q, neon saqlangan ✅ (s11 v1: 5 s dan ikkinchi Shodmon) |
