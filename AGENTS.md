# Loyiha konteksti

- Telegram bot: `gulzoda_bot`; web loyiha yonidagi `../gulzoda_shop` katalogida.
- Foydalanuvchi ikkala loyihani keyinchalik `Crm_document` ishlayotgan serverga joylashtirishni rejalashtirgan.

## Server ulanish ma'lumotlari

- Ulanish ma'lumotlari `.codex/server.local.json` faylida saqlangan; `/.codex/` Git tomonidan e'tiborga olinmaydi.
- Fayl 2026-11-27 kuni `../Crm_document/.codex/server.local.json` dan o'zgartirmasdan nusxalangan. Asl manba yangilansa, lokal nusxalarni ham yangilash kerak.
- Parollar Windows DPAPI bilan shifrlangan va shu kompyuterdagi joriy Windows foydalanuvchisiga bog'langan. PowerShell `ConvertTo-SecureString` va kerak bo'lsa `System.Net.NetworkCredential` orqali xotirada foydalaniladi.
- Parollarni terminalga, javobga yoki Git kuzatadigan fayllarga chiqarmang; `.codex/` katalogini serverga yoki ommaviy arxivga qo'shmang.
- Nusxadagi `database`, `application_database`, `remote_projects` va `demo_accounts` hozirgi CRM tizimiga tegishli. Gulzoda uchun alohida baza, foydalanuvchi va server kataloglari keyingi deploy vaqtida belgilanadi; mavjud CRM sozlamalarini almashtirmang.
- Birinchi muvaffaqiyatli deploy 2026-11-30 kuni bajarildi; quyidagi amaldagi deploy bo'limiga qarang.

## Gulzoda bot moslashuvi (2026-11-30)

- `suzani_bot` oqimlari Gulzoda uchun moslangan. Bot `../gulzoda_shop` dagi `/#katalog` va `/#maxsus-kashta` bo'limlariga yo'naltiradi; sayt bilan xususiy API yoki buyurtma sinxronlash yo'q.
- Tasdiqlangan Meros logosi `images/gulzoda/gulzoda-logo.png` da, shopdagi originalning o'zgartirilmagan nusxasi. Eski Suzani bannerlari faqat e'tiborga olinmaydigan `.codex/suzani-reference-images/` ichida saqlangan.
- Lokal `.env`da foydalanuvchi bergan Gulzoda tokeni `BOT_TOKEN`ga moslandi (`bot_key` eski nomi olib tashlandi). Sayt `https://new.art-mokhitobon.uz`, lokal baza `gulzoda_bot`; admin ID va tasdiqlanmagan kontaktlar bo'sh. Suzani tokenini Gulzoda uchun ishlatmang. Oldingi `.env` nusxasi faqat e'tiborga olinmaydigan `.codex/` ichida.
- Lokal `gulzoda_bot` bazasi va `user_preferences`, `events`, `leads` jadvallari tayyorlangan. Bot mavjud alohida bazada jadvallarni yaratadi; bazaning o'zini yoki global hisoblarni avtomatik yaratmaydi. CRM/shop bazasini ishlatmang.
- `.venv` ichida `requirements.txt` versiyalari o'rnatilgan. Python 3.11+ kerak. `python preflight.py --production --database` tokenlarni chiqarmasdan deploy sozlamalarini tekshiradi; polling boshlamaydi.
- `python scripts/package_release.py` faqat aniq fayllardan `dist/gulzoda-bot.tar.gz` yaratadi; `.env`, `.codex/`, `.venv` va ma'lumotlar paketga kirmaydi. Deploy yo'riqnomasi `DEPLOY.md`, xizmat namunasi `deploy/gulzoda-bot.service.example`.
- MySQL integratsiya testi faqat `GULZODA_TEST_MYSQL=1` bilan ishlaydi; noyob `gulzoda_bot_test_<uuid>` bazasini yaratib, oxirida faqat shu test bazasini o'chiradi.
- Serverga deploy va haqiqiy Telegram polling ulanishi bajarildi; admin ID keyin kiritiladi.

## Amaldagi deploy (2026-11-30)

- Bot: `@gulzoda_shop_bot` (ID `9114888057`), tasdiqlangan sayt `https://new.art-mokhitobon.uz` (`mokhitobon`da `k` bor).
- Server: `/opt/gulzoda_bot`, systemd `gulzoda-bot.service`, cheklangan OS user/group `gulzoda-bot`. Xizmat `enabled` va `active`; long polling ishlaydi, webhook yo'q. Alohida port/Nginx virtual host kerak emas.
- Alohida server bazasi `gulzoda_bot`, hisob `gulzoda_bot`@`127.0.0.1`; faqat shu bazaga SELECT/INSERT/UPDATE/CREATE/INDEX huquqlari. CRM, Suzani va shop bazalari birlashtirilmagan.
- Server `.env` — `root:gulzoda-bot`, `0640`; ishlab chiqarish paroli serverda yaratilgan va faqat shu himoyalangan faylda. Lokal `.env` lokal MySQL sozlamalarini saqlaydi; server parolini undan qidirmang.
- Admin hali tayinlanmagan. Foydalanuvchi shu holatda deployni davom ettirishni tasdiqladi: murojaatlar saqlanadi, admin Telegram xabarnomasi va `/stats` yopiq. `ADMIN_CHAT_ID` bo'shligi production preflightda xato emas, izoh.
- UZ/RU/EN profil tavsifi va buyruqlar o'rnatilgan. `/shop`, `/custom`, `/help` qo'shildi; faol formadan chiqilganda bu haqida xabar beradi. Profilni aniq yangilash skripti `scripts/customize_bot.py`; oddiy restart tavsifni o'zgartirmaydi.
- Moslashtirish tartibi `DEPLOY.md`da. Tasdiqlanmagan telefon, manzil va ijtimoiy aloqa hanuz e'lon qilinmaydi.
- Server transporti va deploy holati faqat e'tiborga olinmaydigan `.codex/deploy/` ichida; ular release arxiviga kiritilmaydi.

## Welcome va profil matnlari (2026-11-30)

- Foydalanuvchi qisqa profil matni, Telegramdagi “What can this bot do?” tavsifi va rasmli kutib olishni yangilashni so'radi. `BOT_PROFILE`dagi UZ/RU/EN qisqa matnlar uch satrga ajratildi; ko'rinmay qolayotgan `🪡` belgisi shu matnlardan olib tashlandi. Tavsiflar va buyruqlar Telegram API'dan qayta o'qib tekshirildi.
- Yangi kreativ rasm Meros avataridan built-in Imagegen bilan yaratildi. Master: `images/gulzoda/welcome/gulzoda-welcome-v1.png`; bot va Telegram uchun 640×360 nusxa: `images/gulzoda/welcome/telegram/gulzoda-welcome-640x360.png`. Asl tasdiqlangan `gulzoda-logo.png` o'zgarmagan. Prompt/provenance `images/gulzoda/welcome/prompt.txt`da.
- `.env`, namuna va config defaulti `WELCOME_BANNER_DIR=images/gulzoda/welcome/telegram`ga moslandi. Runtime papkada bitta rasm bor; master/oldingi avatar/bannerlar avtomatik aylanmaydi. Release faqat 640×360 nusxa va promptni qo'shadi.
- Birinchi `/start` endi shu rasm, qisqa uch tilli kutib olish va til tugmalarini birga yuboradi. Til tanlangach yangi lokalizatsiyalangan caption va asosiy menyu chiqadi. Rasm yuborilmasa matn va tugmalar ishlashda davom etadi.
- BotFather profilidagi pre-start “Welcome Picture / Edit Description Picture” bundan alohida maydon; u hali avtomatik o'rnatilmagan. Foydalanuvchi shu 640×360 faylni BotFather yoki bot profil editoridan yuklashi kerak. Uni botning `/start` surati bilan bir xil o'rnatilgan deb hisoblamang.
- 34 testdan 33 tasi o'tdi, ixtiyoriy lokal MySQL testi bu o'zgarishda qayta ishlatilmadi. Server preflight va xizmat qayta boshlanishi o'tdi; yangilashdan oldingi paket va `.env` faqat serverdagi yopiq `/root/gulzoda-bot-update-*/previous.tar.gz` ichida zaxiralangan.


## Tasdiqlangan aloqa va Savrak manzili (2026-12-01)

- Lokal va production `.env`ga atelye telefoni `+998 93 137 38 24`, Telegram `https://t.me/+998931373824`, Instagram `https://www.instagram.com/gulzodahasanva/` kiritildi. Manzil: Buxoro viloyati, Shofirkon tumani, Savrak MFY, Savrak qishlog‘i, 21-uy. Bu foydalanuvchi bergan haqiqiy ma’lumot; ish vaqti hali tasdiqlanmagan.
- Foydalanuvchi aniq lokatsiyasiz manzil qidiruvini tanladi. MAP_URL Savrak MFY, Shofirkon, Buxoro, Uzbekistan bo‘yicha Google Maps qidiruvi. Ikkala LOCATION koordinatasi bo‘sh; Telegram venue yuborilmaydi. Manzil matni kelishdan oldin aniq nuqtani telefon orqali tekshirishni aytadi.
- PHONE_NUMBER ixtiyoriy va validatsiyali. Atelye/manzil/aloqa matnlarida telefon ko‘rinadi; aloqa menyusida Telegram, Instagram va Maps, manzil menyusida Maps tugmasi bor. UZ/RU/EN saqlandi.
- 37 testdan 36 o‘tdi, 1 ixtiyoriy MySQL integratsiya testi skip; lokal va production preflight hamda bazani faqat o‘qish tekshiruvi o‘tdi. Kod/env va baza root-only zaxiralangach `gulzoda-bot.service` qayta boshlandi; faol jarayon katalogi tekshirildi. Token/DB/admin tayinlovi o‘zgarmadi. Haqiqiy Telegram xabari yuborilmadi, lokal polling boshlanmadi. Qo‘shni shopdagi `docs/contacts/address-2026-12-01/bot-deployment.json` xavfsiz dalillarni saqlaydi.

## Yangi domen tayyorlanishi (2026-12-01)

- Yangi asosiy sayt `https://suzani-gulzoda.uz` bo‘ladi. Foydalanuvchi DNSni endi sozladi; tayyorlash vaqtida hali ommaviy DNSda topilmadi. Botning ishlayotgan eski havolasi DNS/TLS tasdiqlanmaguncha saqlanadi.
- Shop serverida `gulzoda-domain-migration.timer` har 2 daqiqada DNSni tekshiradi (72 soatgacha). To‘g‘ri DNS va yangi HTTPS tekshirilgach botning server `.env`idagi WEBSITE_URL avtomatik yangilanadi, kod/env/baza xususiy zaxiralanadi, preflight va UZ/RU/EN havolalar tekshiriladi, yagona bot xizmati qayta boshlanadi. Token, DB, kontaktlar va admin tayinlovi o‘zgarmaydi. Muvaffaqiyatda timer o‘chadi; xatoda avvalgi holatni qaytarish bor.
- Keyingi ish avval serverdagi `/var/lib/gulzoda-domain-migration/state.json`ni tekshirsin: avtomatik o‘tish suhbatdan keyin tugashi mumkin. Qo‘shni shop `.codex/domain-migration/status.py` holatni o‘qiydi va `active` bo‘lsa lokal deploy/bot statusini yangi domenga moslaydi. Dalillar `../gulzoda_shop/docs/deployment/gulzoda-domain-2026-12-01/` da.

## Yangi domen faol (2026-12-01)

- Avtomatik o‘tkazish soat 16:09:30 (Toshkent) da yakunlandi. **Amaldagi WEBSITE_URL — `https://suzani-gulzoda.uz`**, server va lokal `.env` moslandi. Lokal deploy status va README/DEPLOY operatsion havolalari yangilandi. Eski domenlar ham yangi saytga 301 beradi.
- Botning uch tildagi sayt, katalog va maxsus kashta tugmalari yangi URL bilan qayta o‘qib tekshirildi. Telefon/Telegram/Instagram saqlandi; preflight va bazaga faqat o‘qish tekshiruvi o‘tdi, xizmat active. Telegramga haqiqiy xabar yuborilmadi. Shopning DNS kutish timeri muvaffaqiyatdan keyin disabled/inactive; oldingi pending qaydlari tarixiy. Dalillar qo‘shni shop `docs/deployment/gulzoda-domain-2026-12-01/active-runtime-verification.txt` ichida.
