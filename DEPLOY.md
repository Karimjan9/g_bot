# Gulzoda botni serverga joylash

Bu hujjat birinchi o'rnatish va keyingi yangilash tartibini tushuntiradi.
Bot aiogram long polling bilan ishlaydi: alohida Nginx sayti yoki kiruvchi webhook porti talab qilinmaydi.
Gulzoda sayti alohida deploy qilinadi; botning `WEBSITE_URL` qiymati uning HTTPS manziliga ulanadi.

Amaldagi deploy (2026-11-30): `@gulzoda_shop_bot`, `/opt/gulzoda_bot`, `gulzoda-bot.service`, alohida `gulzoda_bot` bazasi va hisobi. `WEBSITE_URL=https://new.art-mokhitobon.uz`. Xizmat faol va avtomatik start yoqilgan; admin hali tayinlanmagan.

## 1. Serverni tekshirish

CRM ishlayotgan serverning OS versiyasi, Python va MySQL/MariaDB holatini avval tekshiring.
Python **3.11+** zarur. Quyidagi `/opt/gulzoda_bot`, `gulzoda-bot` service user va `gulzoda_bot` DB nomlari amaldagi deployga mos.
Mavjud o'rnatishda birinchi install buyruqlarini takrorlamang; yangilash tartibidan foydalaning. CRM, Suzani va shop bazalarini yoki servislarini almashtirmang.
`.codex/server.local.json` faqat lokal ulanish ma'lumotlari; uni serverga yubormang.

Ubuntu 24.04 uchun zarur paketlar namunasi:

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip
python3 --version
```

Serverda mos Python bo'lmasa, mos versiya alohida o'rnatiladi; mavjud ilovalarning interpreterini almashtirmang.
Tashqariga Telegram HTTPS (443) va belgilangan MySQL serveriga ulanish kerak.

## 2. Paket va alohida service user

Lokal `python scripts/package_release.py` yaratgan arxiv va SHA256 faylini yuboring.
Arxivga `.env`, `.codex/`, ma'lumotlar bazasi yoki virtual muhit kiritilmaydi.
Serverda, arxiv turgan katalogdan:

```bash
sha256sum -c gulzoda-bot.tar.gz.sha256
sudo useradd --system --user-group --home-dir /opt/gulzoda_bot --shell /usr/sbin/nologin gulzoda-bot
sudo tar -xzf gulzoda-bot.tar.gz -C /opt
sudo chown -R root:gulzoda-bot /opt/gulzoda_bot
sudo chmod 750 /opt/gulzoda_bot
cd /opt/gulzoda_bot
sudo python3 -m venv .venv
sudo .venv/bin/python -m pip install -r requirements.txt
sudo cp .env.example .env
sudo chown root:gulzoda-bot .env
sudo chmod 640 .env
sudoedit .env
```

Yangilashda mavjud `.env` ustiga nusxa yozmang; yangi paket bu faylni o'z ichiga olmaydi.

## 3. Alohida baza va hisob

MySQL administratori orqali faqat yangi bot bazasini tayyorlang. Quyidagilar namuna; parolni almashtiring:

```sql
CREATE DATABASE gulzoda_bot CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'gulzoda_bot'@'127.0.0.1' IDENTIFIED BY 'REPLACE_WITH_UNIQUE_PASSWORD';
GRANT SELECT, INSERT, UPDATE, CREATE, INDEX ON gulzoda_bot.* TO 'gulzoda_bot'@'127.0.0.1';
```

Bot bazani yaratmaydi va global huquq talab qilmaydi. Jadvallar: `user_preferences`, `events`, `leads`.
Ulanish boshqa hostdan bo'lsa, DB hisobining host qoidasi va `DB_HOST` ham shunga mos belgilanadi.
Bot va shop alohida bazalardan foydalanadi.

## 4. `.env` ni ulash

Quyidagi qiymatlarni haqiqiy ma'lumotlar bilan to'ldiring:

- `BOT_TOKEN`: faqat Gulzodaga tegishli bot tokeni.
- `ADMIN_CHAT_ID`: xabarnomalarni oladigan administratorning musbat shaxsiy ID raqami. Administrator oldin botga `/start` yuborsin. Hozircha admin bo'lmasa bo'sh qoldiriladi: murojaatlar bazada saqlanadi, Telegram xabarnomasi va `/stats` vaqtincha ishlamaydi. Preflight bu holatni izoh bilan ko'rsatadi va deployni to'xtatmaydi.
- `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`: faqat yangi bot bazasi; productionda root ishlatilmaydi.
- `WEBSITE_URL`: Gulzoda saytining ommaviy HTTPS manzili, query va `#`siz. Lokal `127.0.0.1:8016` almashtiriladi.
- `PHONE_NUMBER`, `TELEGRAM_URL`, `INSTAGRAM_URL`, `ADDRESS`, `MAP_URL`, `WORK_TIME`: ma'lumotlar tasdiqlanganda. `PHONE_NUMBER` atelyening aloqa raqami; mijoz ulashadigan raqamdan alohida. Bo'sh social maydonlar menyuga kiritilmaydi. Aniq koordinata bo'lmasa `MAP_URL` manzil hududi qidiruvini ochishi mumkin; bunda manzil oynasi aniq nuqtani telefon orqali tekshirishni aytadi.
- `WORK_DAYS`, `WORK_OPEN_HOUR`, `WORK_CLOSE_HOUR`: haqiqiy ochiq/yopiq holat kerak bo'lsa, uchalasini kiriting. Masalan `0,1,2,3,4,5`, `9`, `20`; bu qiymatlar hozirgi tasdiqlangan jadval emas.
- `LOCATION_LATITUDE`, `LOCATION_LONGITUDE`: ikkalasi va `ADDRESS` birga berilsa venue yuboriladi.

Tasdiqlangan asl logo va Meros uslubidagi yangi welcome banner paket ichida. `WELCOME_BANNER_DIR=images/gulzoda/welcome/telegram` aynan bitta 640×360 rasmni tanlaydi; `WELCOME_IMAGE_URL` berilsa lokal rasmdan ustun turadi.
Env qiymatlarida `#` yoki bo'shliq bo'lsa dotenv qoidasiga ko'ra qo'shtirnoq ishlating.

## 5. Tekshirish va birinchi start

```bash
sudo -u gulzoda-bot .venv/bin/python preflight.py --production --database
sudo -u gulzoda-bot .venv/bin/python bot.py
```

Preflight token formatini va lokal sozlamalarni tekshiradi; Telegram tokenining haqiqiyligi birinchi startda aniqlanadi.
Tekshiruvdan keyin qo'lda boshlangan jarayonni Ctrl+C bilan to'xtating.
Bot mavjud webhook aniqlansa uni avtomatik o'chirmasdan to'xtaydi. Faqat shu yangi bot uchun webhook/polling rejimini kelishib sozlang.
Bir tokenni Suzani botida yoki bir nechta polling jarayonida ishlatmang.

## 6. Systemd xizmati

Service namunasidagi user va yo'llarni yakuniy qiymatlar bilan moslang:

```bash
sudo cp deploy/gulzoda-bot.service.example /etc/systemd/system/gulzoda-bot.service
sudo systemctl daemon-reload
sudo systemctl enable --now gulzoda-bot
sudo systemctl status gulzoda-bot
sudo journalctl -u gulzoda-bot -n 50 --no-pager
```

Xizmat boshlanishidan oldin production preflight va DB ulanishi tekshiriladi.
Jarayon cheklangan user bilan ishlaydi; dastur katalogiga yozish talab qilinmaydi.
SIGTERM pollingni to'xtatadi va HTTP sessiyani yopadi. Lead formasi qayta startda yangidan boshlanadi, saqlangan murojaat va tillar qoladi.

## 7. Qabul tekshiruvi va yangilash

Uch tilda `/start`, `/lang`, `/shop`, `/custom`, `/help`, logo, katalog va maxsus kashta havolalari, FAQ, `/cancel`, murojaat saqlanishi va admin berilgan bo'lsa xabarnomasini tekshiring.
Sayt sahifalarining tili saytdagi til tanlovidan boshqariladi.
Oddiy foydalanuvchi `/stats`ni ko'ra olmasin. Kontaktlar bo'sh bo'lsa noto'g'ri manzil yoki social tugma chiqmasin.

Yangilashdan oldin joriy kod, `.env` va bot bazasining yopiq zaxira nusxasini saqlang.
Xizmatni to'xtatib yangi paketni oching, `requirements.txt`ni o'rnating va mavjud `.env`ni saqlang:

```bash
sudo systemctl stop gulzoda-bot
# Yangi paketni ochish va dependency yangilashdan keyin:
sudo -u gulzoda-bot .venv/bin/python preflight.py --production --database
sudo systemctl start gulzoda-bot
sudo systemctl status gulzoda-bot
```

Muammo bo'lsa oldingi kod/dependency versiyasiga qayting; bot bazasini o'chirmang.
Murojaatlar shaxsiy ma'lumot: bazani ommaviy arxiv yoki repositoryga qo'shmang.

## Botni moslashtirish

- Logo yoki banner: `WELCOME_IMAGE_URL` yoki `WELCOME_BANNER_DIR`; bir nechta rasm uchun `WELCOME_BANNER_MODE=sequence`/`random`.
- Amaldagi welcome rasmi: `images/gulzoda/welcome/telegram/gulzoda-welcome-640x360.png`. Birinchi `/start`da rasm bilan til tanlovi, til tanlangach rasm bilan asosiy menyu chiqadi.
- Sayt, ijtimoiy tarmoq, manzil, ish vaqti va lokatsiya: `.env`dagi tegishli maydonlar. Faqat tasdiqlangan qiymatlarni kiriting.
- UZ/RU/EN matnlar, savollar, menyu yozuvlari va profil: `content.py`. Profil tavsifi 512, qisqa tavsifi 120 belgigacha.
- Telegramdagi profil tavsifini aniq yangilash uchun: `sudo -u gulzoda-bot /opt/gulzoda_bot/.venv/bin/python /opt/gulzoda_bot/scripts/customize_bot.py`. Skript polling boshlamaydi va foydalanuvchilarga xabar yubormaydi. Oddiy restart profil tavsifini almashtirmaydi.
- `.env` yoki dastur matni o'zgargach: `sudo systemctl restart gulzoda-bot`; keyin preflight va xizmat holatini tekshiring.

Admin keyin tayinlansa, serverdagi `/opt/gulzoda_bot/.env`ga `ADMIN_CHAT_ID` kiriting va xizmatni qayta boshlang. Oldingi murojaatlar bazada qoladi; ular avtomatik qayta yuborilmaydi.

Bot boshlanmasidan oldingi Telegram profilidagi “Welcome Picture” alohida sozlama. BotFather → bot → Edit Bot → Edit Description Picture yoki bot profilidagi “Set Welcome Picture”ga shu 640×360 faylni yuklang. `scripts/customize_bot.py` qisqa matn va tavsifni yangilaydi; profilning bu rasm maydonini o'rnatmaydi. Telegram yo'riqnomasi: https://core.telegram.org/bots/features#about-text-description-and-profile-media

## Shopdan botga qaytish

Shopning `.env` faylida `GULZODA_BOT_USERNAME=gulzoda_shop_bot` beriladi (token emas). `php artisan config:cache` bilan yangilanadi.
Saytdagi aloqa va footer Telegram tugmalari botga ochiladi. Bu alohida tasdiqlangan havola; telefon/manzil/Instagram namunaviy bo'lsa ularning demo holati saqlanadi. Keyinchalik admin haqiqiy Telegram kontaktini kiritsa, o'sha kontakt ustun turadi.
Sayt va bot o'rtasida token, parol, API yoki buyurtma bazasi ulashilmaydi; Suzani kabi havola orqali o'tish ishlaydi.
