// Daily "Xayrli tong" post for the Telegram channel (sent by api/tong.js at 05:00 Tashkent).
// Videos live in infinite/media/tong/: one per weekday (motto at the bottom) plus
// optional dated specials (YYYY-MM-DD.mp4) listed in SPECIAL. Edit tips and wishes here.

const MEDIA_URL = "https://cheksiz-one.vercel.app/infinite/media/tong/";
const CHANNEL = "@infinite_ai_and_me";
// Bump when the videos change: Telegram caches a file by its URL, so a new query string makes it fetch the new video.
const MEDIA_VER = "qish2026c";

// Winter (owner, 2026-12-02): Dec 1 – Feb 28/29. Friday is always Shahrisabz (juma.mp4); the other 6 days rotate through
// 12 videos (city, mountain, city, ...), so the whole set repeats every 2 weeks. Videos carry no weekday text.
const QISH = Array.from({ length: 12 }, (_, i) => `qish${String(i + 1).padStart(2, "0")}`);
const QISH_START = "2026-12-01";
function winterFile(t) {
  if (!(t.month === 11 || t.month <= 1)) return null; // dekabr, yanvar, fevral
  if (t.weekday === 5) return "juma";
  // count non-Friday days since the start, so the 12 videos go in order without gaps
  const days = Math.round((Date.parse(t.iso) - Date.parse(QISH_START)) / 86400000);
  const weeks = Math.floor(days / 7), rest = days % 7;
  const startDow = new Date(QISH_START + "T00:00:00Z").getUTCDay();
  let extra = 0;
  for (let k = 0; k < rest; k++) if ((startDow + k) % 7 !== 5) extra++;
  const idx = weeks * 6 + extra;
  return QISH[((idx % QISH.length) + QISH.length) % QISH.length];
}

// Index = JS getUTCDay() of the Tashkent date (0 = Sunday).
const DAYS = [
  { file: "yakshanba", name: "yakshanba", wish: "Oilangiz bilan xayrli dam oling!" },
  { file: "dushanba", name: "dushanba", wish: "Yangi hafta muborak!" },
  { file: "seshanba", name: "seshanba", wish: "Kuningiz barakali o'tsin!" },
  { file: "chorshanba", name: "chorshanba", wish: "Ishlaringizga omad!" },
  { file: "payshanba", name: "payshanba", wish: "Niyatlaringiz ijobat bo'lsin!" },
  { file: "juma", name: "juma", wish: "Ayyomingiz muborak bo'lsin!" },
  { file: "shanba", name: "shanba", wish: "Kuningiz hamisha Alloh panohida o'tsin!" },
];

const MONTHS = ["yanvar", "fevral", "mart", "aprel", "may", "iyun", "iyul", "avgust", "sentyabr", "oktyabr", "noyabr", "dekabr"];

// Dated videos that replace the weekday one (first post: motto in the center).
const SPECIAL = ["2026-10-10"];

const TIPS = [
  "ChatGPT yoki Claude'dan biror narsa so'raganda \"menga 5 yoshli bolaga tushuntirgandek tushuntir\" deb yozing. Eng qiyin mavzu ham oson bo'ladi.",
  "AI'ga savol berishdan oldin o'zingiz kim ekaningizni yozing: \"Men Toshkentda kafe egasiman...\". Javob sizga moslashadi.",
  "AI javobi yoqmasa, yangidan boshlamang: \"qisqaroq qil\", \"oddiyroq yoz\" yoki \"3 ta variant ber\" deb davom ettiring.",
  "Mijozga xabar yozishdan oldin AI'dan \"shu matnni xushmuomala va qisqa qilib ber\" deb so'rang.",
  "Telefoningizdagi rasmni AI'ga yuborib \"bu yerda nima yozilgan?\" deb so'rang. Hujjat, chek va menyularni o'qiydi.",
  "AI xato qilishi mumkin. Raqamlar, narxlar va sanalarni har doim o'zingiz tekshiring.",
  "Ijtimoiy tarmoq uchun post kerakmi? AI'ga mahsulotingizni tasvirlab \"Instagram uchun 3 xil matn yoz\" deng.",
  "Shaxsiy ma'lumotlar (parol, karta raqami, pasport) ni hech qachon AI chatga yozmang.",
  "Ovozli xabar bilan ham AI'ga savol berish mumkin. Yozishga vaqt bo'lmasa, gapiring.",
  "Biznesingiz Google Xaritada bormi? Mijozlarning ko'pchiligi joyni avval xaritadan qidiradi.",
  "AI'dan reja so'rang: \"Bu hafta do'konimga ko'proq mijoz jalb qilish uchun 5 ta oddiy qadam ber\".",
  "Chet tilida xat kerakmi? O'zbekcha yozing va AI'dan \"ruschaga/inglizchaga tarjima qil, rasmiy uslubda\" deb so'rang.",
  "QR katalog mijozga mahsulotlaringizni telefonida darhol ko'rsatadi: menyu, narx, rasm, hammasi bir joyda.",
  "AI'ga misol bering: \"mana shu postdek uslubda yangisini yoz\". Misol bilan natija ancha yaxshi chiqadi.",
  "Uzun matnni AI'ga tashlab \"eng muhim 3 ta fikrni ayt\" deng. Vaqtingiz tejaladi.",
  "Telegram bot mijozlarga kechasi ham javob beradi. Siz uxlasangiz ham savollar javobsiz qolmaydi.",
  "Yangi g'oya kerakmi? AI'dan \"10 ta g'oya ber, eng g'alatisini ham qo'sh\" deb so'rang.",
  "AI bilan ishlashda aniq bo'ling: \"yaxshi matn\" emas, \"50 so'zli, quvnoq, yoshlar uchun matn\" deng.",
  "Mahsulot rasmini yorug' joyda, oddiy fonda oling. AI fonni keyin chiroyli qilib beradi.",
  "Mijoz shikoyat qildimi? AI'dan \"xotirjam va hurmat bilan javob yoz\" deb yordam so'rang.",
  "Har kuni 10 daqiqa AI bilan biror yangi narsa sinab ko'ring. Bir oyda katta farqni sezasiz.",
  "AI'dan jadval so'rash mumkin: \"haftalik xarajatlarimni jadval qilib ber\" deng va raqamlarni yozing.",
  "Video reklama uchun avval qisqa ssenariy yozing: muammo, yechim, chaqiriq. AI bunga yordam beradi.",
  "Logotip oddiy bo'lsa yaxshi esda qoladi: 1–2 rang, bitta belgi, aniq nom.",
  "AI'dan o'zingizni tekshirtiring: \"shu matnda xato bormi? imlosini to'g'irla\".",
  "Bir xil savolni har kuni bermang: yaxshi chiqqan so'rovingizni saqlab qo'ying va qayta ishlating.",
  "Mijozlar ko'p so'raydigan 10 ta savolni yozib chiqing. Bot va sayt uchun eng kerakli ma'lumot shu.",
  "AI'ga rol bering: \"Sen tajribali sotuvchisan, mana mahsulotim, qanday sotay?\"",
  "Farzandlaringizga ham AI'dan to'g'ri foydalanishni o'rgating: savol berish, javobni tekshirish.",
  "Eng yaxshi AI ham sizning tajribangiz o'rnini bosmaydi. U yordamchi, qaror esa sizda.",
];

// Tashkent is UTC+5 all year.
function tashkentDate(now = new Date()) {
  const d = new Date(now.getTime() + 5 * 3600 * 1000);
  const iso = d.toISOString().slice(0, 10);
  return { iso, weekday: d.getUTCDay(), day: d.getUTCDate(), month: d.getUTCMonth() };
}

const BIRTHDAYS = require("./birthdays");
const CAPTION_LIMIT = 1024; // Telegram media caption limit

function buildPost(now = new Date()) {
  const t = tashkentDate(now);
  const day = DAYS[t.weekday];
  // Tip 1 on the first post day (2026-10-10), then one new tip per day in order.
  const n = Math.round((Date.parse(t.iso) - Date.parse("2026-10-10")) / 86400000);
  const tip = TIPS[((n % TIPS.length) + TIPS.length) % TIPS.length];
  const file = SPECIAL.includes(t.iso) ? t.iso : winterFile(t) || day.file;
  const born = BIRTHDAYS[t.iso.slice(5)] || [];
  // HTML caption (parse_mode HTML): escape every text, then bold the greeting and the date (owner, 2026-11-06).
  const esc = (x) => String(x).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  const make = (people) =>
    [
      "🌸 <b>Assalomu alaykum, Alloh suygan bandalar!</b>",
      "",
      "🤲 Hasbunallohu va ni'mal vakil",
      "Bizga Allohning O'zi yetarlidir...",
      "",
      "☀️ Xayrli tong, aziz obunachilar!",
      `📅 Bugun <b>${day.name}, ${t.day}-${MONTHS[t.month]}</b>. ${esc(day.wish)}`,
      "",
      ...(people.length
        ? ["🎂 Bugun tug'ilgan mashhurlar:", ...people.map((p) => `• ${p.flag} ${esc(p.name)} (${esc(p.years)}) — ${esc(p.who)}`), ""]
        : []),
      `💡 Kun maslahati: ${esc(tip)}`,
      "",
      "📤 Do'stlaringizga ulashing: t.me/infinite_ai_and_me",
      "🤖 Bot: @sahiychishopbot",
      "♾️ Infinite AI & Me",
    ].join("\n");
  // Drop names from the end until the caption fits.
  let people = born;
  let caption = make(people);
  // Telegram counts the limit without the HTML tags.
  const len = (c) => c.replace(/<\/?b>/g, "").replace(/&(amp|lt|gt);/g, "x").length;
  while (len(caption) > CAPTION_LIMIT && people.length) caption = make((people = people.slice(0, -1)));
  return { date: t.iso, video: `${MEDIA_URL}${file}.mp4?v=${MEDIA_VER}`, caption, html: true };
}

// Redis set of private chats that get the post too (joined with /start, left with /tong_off).
const SUBS_KEY = "iam:tong:subs";

// One-time clip post (owner opens /api/tong?key=<WEBHOOK_SECRET>&clip=1). Suno free plan: credit, no monetization.
// The clip lives on YouTube (not in the site, to keep Vercel deployments small), so this goes out as a text post with the link.
const CLIP = {
  id: "yuragingni-qaytib-bermayman",
  caption: [
    "🎵 «Yuragingni qaytib bermayman»",
    "▶️ To'liq klip: https://youtu.be/LWfzpe7FNrc",
    "",
    "Infinite AI & Me'dan sizga sovg'a: sun'iy intellekt yordamida yaratilgan qo'shiq va klip. Yoqsa, do'stlaringizga ulashing! ❤️",
    "",
    "🎧 Music: made with Suno",
    "🤖 Bot: @sahiychishopbot",
    "♾️ Infinite AI & Me",
  ].join("\n"),
};

module.exports = { winterFile, buildPost, CHANNEL, SUBS_KEY, CLIP, TIPS, DAYS };
