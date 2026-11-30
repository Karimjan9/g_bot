# Gulzoda Telegram bot

`../gulzoda_shop` uchun, `suzani_bot` oqimlari asosida moslangan bot.
Gulzoda atelyesining kiyimlar, suzanalar, yostiqlar, sumkalar va aksessuarlar kolleksiyasiga yo'naltiradi.

- O'zbek, rus va ingliz tillari; tanlangan til MySQL'da saqlanadi.
- Meros uslubidagi kreativ banner bilan kutib olish; birinchi `/start`da rasm va til tugmalari birga chiqadi.
- Saytdagi katalog (`/#katalog`) va maxsus kashta (`/#maxsus-kashta`).
- Atelye haqida, FAQ, manzil, sozlanadigan Telegram va Instagram.
- Ism, o'z telefon raqami va savol bilan murojaat; bazaga saqlash va admin xabarnomasi.
- `/stats` faqat `ADMIN_CHAT_ID` egasining shaxsiy chatida.
- `/start`, `/lang`, `/shop`, `/custom`, `/help`, `/cancel`; bot shaxsiy chatlarda ishlaydi.

Sayt buyurtmalari sayt bazasida, bot murojaatlari alohida `gulzoda_bot` bazasida qoladi.
Bot saytdagi savat yoki buyurtmalarni takroran yaratmaydi. Sayt tili saytdagi til tanlovi orqali boshqariladi.
Botdagi so'rov buyurtma, narx, mavjudlik yoki yetkazishning yakuniy tasdig'i emas.

Ishlayotgan bot: [@gulzoda_shop_bot](https://t.me/gulzoda_shop_bot). Sayt: [new.art-mokhitobon.uz](https://new.art-mokhitobon.uz).
Serverdagi xizmat `gulzoda-bot`, katalog `/opt/gulzoda_bot`; avtomatik ishga tushish yoqilgan. Admin keyin tayinlanadi, ungacha murojaatlar bazada qoladi.

## Lokal tayyorlash

Python **3.11+** va MySQL/MariaDB kerak. PowerShell:

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
if (!(Test-Path .env)) { Copy-Item .env.example .env }
```

`.env` ichida Gulzoda uchun **alohida** `BOT_TOKEN` ni kiriting. Shaxsiy `ADMIN_CHAT_ID` keyin berilishi mumkin: shu vaqtgacha murojaatlar faqat bazada saqlanadi.
Namuna sayt manzili lokal `http://127.0.0.1:8016`; u boshqa qurilmadagi Telegram foydalanuvchisiga ochilmaydi.
`.env.example`dagi real aloqa va ish jadvali maydonlari hozircha bo'sh: ular taxminiy kontakt sifatida chiqarilmaydi.
Bot manzilni e'lon qilinishi kutilayotgan ma'lumot sifatida ko'rsatadi; haqiqiy URL kiritilganda ijtimoiy tugmalar chiqadi.
Lokal `.env` ham shu namuna asosida tayyorlangan; oldingi Suzani tokeni yangi botga qo'llanilmaydi.

MySQL'da alohida baza yarating; boshqa loyihaning bazasini bermang:

```sql
CREATE DATABASE gulzoda_bot CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

`DB_*` qiymatlarini moslang. Bot bazani o'zi yaratmaydi; birinchi ishga tushishda faqat shu bazaning uchta jadvalini yaratadi.
`DB_NAME` sifatida `gulzoda_bot` yoki `gulzoda_bot_<suffix>` qabul qilinadi.

```powershell
.venv/Scripts/python.exe preflight.py --database
.venv/Scripts/python.exe bot.py
```

`preflight.py` polling boshlamaydi va Telegramga ulanmaydi. `--database` faqat o'qish tekshiruvini bajaradi.
To'ldirilmagan sozlamalar uchun xato kodi 1 qaytaradi; token va parollarni chiqarmaydi.
Operatsion tizimdagi env qiymatlari `.env`dan ustun turadi. Botni boshqa katalogdan ham mutlaq yo'l bilan ishga tushirish mumkin.

## Deployga tayyorlash

```powershell
.venv/Scripts/python.exe -m unittest discover -s tests -v
.venv/Scripts/python.exe scripts/package_release.py
```

Paket: `dist/gulzoda-bot.tar.gz` va yonida SHA256 fayli. Paket faqat aniq ruxsat etilgan dastur, logo va yo'riqnoma fayllaridan tuziladi.
`.env`, `.codex/`, `.git/`, virtual muhit, test ma'lumotlari va eski Suzani bannerlari kirmaydi.

Server qadamlari: [DEPLOY.md](DEPLOY.md). Systemd namuna: [deploy/gulzoda-bot.service.example](deploy/gulzoda-bot.service.example).
Bot katalog va maxsus kashta sahifalarini oddiy HTTPS havolalar bilan ochadi. Shop buyurtmalari va bot murojaatlari alohida bazalarda saqlanadi.

Profil va UZ/RU/EN matnlari `content.py`da. Telegram profilini aniq yangilash: `python scripts/customize_bot.py` (polling boshlamaydi). Logo/banner, havolalar, manzil va jadval `.env` orqali moslanadi; batafsil tartib [DEPLOY.md](DEPLOY.md#botni-moslashtirish)da.

Murojaatlar bazada saqlanadi; tugallanmagan forma xotirada turadi va bot qayta ishga tushsa qayta boshlanadi.
Admin Telegram xabari yetib bormasa ham saqlangan murojaat bazada qoladi; `/stats` uning sonini ko'rsatadi.
Bir token bilan faqat bitta polling jarayoni ishlasin.
