"""Uzbek, Russian and English copy for the Gulzoda atelier."""

LANGUAGE_NAMES = {"uz": "🇺🇿 O'zbekcha", "ru": "🇷🇺 Русский", "en": "🇬🇧 English"}

# Published explicitly with scripts/customize_bot.py; restarts preserve BotFather edits.
BOT_PROFILE = {
    "uz": {
        "description": "Gulzoda — milliy kashtaning nafis olami ✨\n\nKiyimlar, so‘zanalar, yostiqlar, sumkalar va aksessuarlar.\n\nBu yerda:\n• Katalogni ko‘rasiz\n• Maxsus kashta uchun so‘rov qoldirasiz\n• Savolingizni yuborasiz\n\nBoshlash uchun /start bosing.\nO‘zbekcha · Русский · English",
        "short_description": "Gulzoda | Kashtachilik atelyesi\nKatalog • Maxsus kashta • Maslahat\nUZ · RU · EN",
        "commands": {"start": "Asosiy menyu", "shop": "Katalogni ochish", "custom": "Maxsus kashta", "help": "Botdan foydalanish", "lang": "Tilni almashtirish", "cancel": "Murojaatni bekor qilish"},
        "help": "🪡 Gulzoda yordamchisi\n\n/shop — katalog\n/custom — maxsus kashta\n/start — menyu va murojaat qoldirish\n/lang — til\n/cancel — joriy murojaatni bekor qilish\n\nKatalog va buyurtma shakli saytimizda ochiladi. Savolingizni botda ham qoldirishingiz mumkin.",
    },
    "ru": {
        "description": "Gulzoda — мир изящной национальной вышивки ✨\n\nОдежда, сюзане, подушки, сумки и аксессуары.\n\nЗдесь вы можете:\n• Посмотреть каталог\n• Оставить запрос на вышивку\n• Задать вопрос\n\nНажмите /start, чтобы начать.\nO‘zbekcha · Русский · English",
        "short_description": "Gulzoda | Ателье вышивки\nКаталог • Вышивка на заказ • Консультация\nUZ · RU · EN",
        "commands": {"start": "Главное меню", "shop": "Открыть каталог", "custom": "Вышивка на заказ", "help": "Как пользоваться ботом", "lang": "Выбрать язык", "cancel": "Отменить обращение"},
        "help": "🪡 Помощник Gulzoda\n\n/shop — каталог\n/custom — вышивка на заказ\n/start — меню и обращение\n/lang — язык\n/cancel — отменить текущее обращение\n\nКаталог и формы заказов открываются на сайте. Вопрос можно оставить и в боте.",
    },
    "en": {
        "description": "Gulzoda — the art of traditional embroidery ✨\n\nClothing, suzani textiles, cushions, bags and accessories.\n\nHere you can:\n• Explore the catalogue\n• Request custom embroidery\n• Leave us a question\n\nTap /start to begin.\nO‘zbekcha · Русский · English",
        "short_description": "Gulzoda | Embroidery atelier\nCatalogue • Custom embroidery • Advice\nUZ · RU · EN",
        "commands": {"start": "Main menu", "shop": "Browse catalogue", "custom": "Custom embroidery", "help": "How to use this bot", "lang": "Choose language", "cancel": "Cancel inquiry"},
        "help": "🪡 Gulzoda assistant\n\n/shop — catalogue\n/custom — custom embroidery\n/start — menu and inquiries\n/lang — language\n/cancel — cancel your current inquiry\n\nThe catalogue and order forms open on our website. You can also leave a question in this bot.",
    },
}

MENU_TEXTS = {
    "uz": {
        "about": "🪡 Gulzoda haqida", "catalog": "🛍 Katalog", "custom_order": "🧵 Maxsus kashta",
        "faq": "❓ Savollar", "telegram": "💬 Telegram orqali bog'lanish",
        "instagram": "📸 Instagram", "address": "📍 Manzil", "website": "🌐 Gulzoda sayti",
        "lead": "✍️ Savol / Kontakt", "ask_question": "✍️ Savol yuborish",
        "leave_contact": "📞 Kontakt qoldirish", "back": "↩️ Orqaga", "main_menu": "🏠 Asosiy menyu",
        "open_telegram": "🔗 Telegramni ochish", "prices": "💰 Narxlar", "delivery": "🚚 Yetkazib berish",
        "payment": "💳 To'lov", "timeline": "⏳ Tayyorlash muddati", "custom": "🧵 Maxsus buyurtma",
        "share_phone": "📲 Telefonni ulashish", "cancel": "❌ Bekor qilish",
    },
    "ru": {
        "about": "🪡 Об ателье Gulzoda", "catalog": "🛍 Каталог", "custom_order": "🧵 Вышивка на заказ",
        "faq": "❓ Вопросы", "telegram": "💬 Связаться в Telegram", "instagram": "📸 Instagram",
        "address": "📍 Адрес", "website": "🌐 Сайт Gulzoda", "lead": "✍️ Вопрос / Контакт",
        "ask_question": "✍️ Задать вопрос", "leave_contact": "📞 Оставить контакт", "back": "↩️ Назад",
        "main_menu": "🏠 Главное меню", "open_telegram": "🔗 Открыть Telegram", "prices": "💰 Цены",
        "delivery": "🚚 Доставка", "payment": "💳 Оплата", "timeline": "⏳ Срок изготовления",
        "custom": "🧵 Индивидуальный заказ", "share_phone": "📲 Отправить телефон", "cancel": "❌ Отмена",
    },
    "en": {
        "about": "🪡 About Gulzoda", "catalog": "🛍 Catalogue", "custom_order": "🧵 Custom embroidery",
        "faq": "❓ Questions", "telegram": "💬 Contact on Telegram", "instagram": "📸 Instagram",
        "address": "📍 Address", "website": "🌐 Gulzoda website", "lead": "✍️ Question / Contact",
        "ask_question": "✍️ Send a question", "leave_contact": "📞 Leave contact", "back": "↩️ Back",
        "main_menu": "🏠 Main menu", "open_telegram": "🔗 Open Telegram", "prices": "💰 Prices",
        "delivery": "🚚 Delivery", "payment": "💳 Payment", "timeline": "⏳ Production time",
        "custom": "🧵 Custom order", "share_phone": "📲 Share phone number", "cancel": "❌ Cancel",
    },
}

TEXTS = {
    "uz": {
        "language_prompt": "🌐 Til / Язык / Language\n\nO'zingizga qulay tilni tanlang.",
        "language_saved": "✅ Til saqlandi: O'zbekcha.",
        "welcome": (
            "{store_name} atelyesiga xush kelibsiz! 🌸\n\n"
            "Milliy naqshlar, nafis kashtalar va sizning didingizga mos buyumlar.\n\n"
            "🛍 Katalog — kiyimlar, so‘zanalar, yostiqlar, sumkalar va aksessuarlar.\n"
            "🧵 Maxsus kashta — o‘z g‘oyangiz uchun so‘rov qoldiring.\n"
            "💬 Savolingiz bormi? Bizga yozing.\n\n"
            "Quyidagi menyudan boshlang. Tilni almashtirish: /lang"
        ),
        "about": (
            "🪡 {store_name} — kashtachilik atelyesi\n\n"
            "Milliy naqshlar va zamonaviy did: kiyimlar, suzanalar, yostiqlar, sumkalar va aksessuarlar.\n\n"
            "Kolleksiya va buyurtma shakllari saytimizda. Maxsus kashtaning rangi, matosi, o'lchami, "
            "narxi va tayyorlash muddati alohida kelishiladi.\n\n"
            "Manzil: {address}\nIsh vaqti: {work_time}\n{status_line}"
        ),
        "address": "📍 Manzil\n\n{address}\nIsh vaqti: {work_time}\n{status_line}\n\n{map_url}",
        "not_configured": "Ma'lumot keyinroq e'lon qilinadi",
        "contact_unavailable": "Aloqa ma'lumoti hali berilmagan. Savolingizni bot orqali qoldirishingiz mumkin.",
        "telegram_prompt": "💬 Telegram orqali bog'laning yoki savolingizni shu botda qoldiring.",
        "faq_intro": "❓ Savollar\n\nKerakli mavzuni tanlang.",
        "faq_prices": "💰 Narx buyum, mato, o'lcham va kashta murakkabligiga bog'liq. Saytdagi namunaviy narx yakuniy taklif emas. Aniq narx buyurtma tafsilotlari kelishilgach tasdiqlanadi.",
        "faq_delivery": "🚚 Yetkazib berish manzili, usuli, narxi va muddati buyurtma vaqtida alohida kelishiladi.",
        "faq_payment": "💳 To'lov usuli va shartlari buyurtma tasdiqlanganda kelishiladi. Bot orqali to'lov qabul qilinmaydi.",
        "faq_timeline": "⏳ Tayyorlash muddati buyum, naqsh va ish hajmiga bog'liq. Mavjudlik va muddat so'rov ko'rib chiqilgach tasdiqlanadi.",
        "faq_custom": "🧵 Maxsus kashta uchun buyum turi, mato, rang, o'lcham va namunangizni saytdagi shaklda ko'rsatishingiz mumkin. So'rov qoldirish hali buyurtma tasdiqlanganini anglatmaydi.",
        "lead_intro": "✍️ Savol yuboring yoki bog'lanish uchun kontaktingizni qoldiring.",
        "lead_name_prompt": "👤 Ismingizni yozing (2–100 belgi).",
        "lead_name_invalid": "Iltimos, ismni 2–100 belgili matn bilan yozing.",
        "lead_phone_prompt": "📞 Telefon raqamingizni +998... ko'rinishida yozing yoki tugma orqali o'z kontaktingizni ulashing.",
        "lead_phone_invalid": "O'z telefon raqamingizni +998... ko'rinishida yozing yoki pastdagi tugmadan foydalaning.",
        "lead_interest_prompt": "📝 Qaysi buyum yoki savol sizni qiziqtiradi? Qisqacha yozing (2000 belgigacha).",
        "lead_interest_invalid": "Iltimos, savolingizni 1–2000 belgili matn bilan yuboring.",
        "lead_saved": "✅ Murojaatingiz saqlandi.\n\nTuri: {lead_type}\nBu buyurtmaning yakuniy tasdig'i emas.",
        "lead_save_failed": "Murojaatni saqlab bo'lmadi. Ma'lumotingiz saqlanib turibdi; shu xabarni yana yuboring yoki /cancel bosing.",
        "lead_cancelled": "❌ Joriy murojaat bekor qilindi.",
        "fallback": "{store_name} menyusidan bo'lim tanlang. Til: /lang · Bekor qilish: /cancel",
        "location_sent": "📍 Lokatsiya yuborildi.", "status_open": "Hozir qabul vaqti: ochiq",
        "status_closed": "Hozir qabul vaqti: yopiq", "status_unknown": "Ish jadvali kelishilmoqda",
        "stats_denied": "Statistika faqat admin uchun ochiq.", "stats_title": "Gulzoda bot statistikasi",
        "stats_users": "Foydalanuvchilar: {count}", "stats_leads": "Murojaatlar: {count}",
        "stats_languages": "Tanlangan tillar", "stats_events": "Harakatlar", "stats_empty": "Hali statistika yo'q.",
    },
    "ru": {
        "language_prompt": "🌐 Выберите язык / Til / Language",
        "language_saved": "✅ Язык сохранён: Русский.",
        "welcome": "Добро пожаловать в ателье {store_name}! 🌸\n\nНациональные узоры, изящная вышивка и изделия на ваш вкус.\n\n🛍 Каталог — одежда, сюзане, подушки, сумки и аксессуары.\n🧵 Вышивка на заказ — оставьте запрос со своей идеей.\n💬 Есть вопрос? Напишите нам.\n\nВыберите раздел в меню ниже. Сменить язык: /lang",
        "about": "🪡 {store_name} — ателье вышивки\n\nНациональные узоры и современный стиль: одежда, сюзане, подушки, сумки и аксессуары.\n\nКоллекция и формы заказов доступны на сайте. Цвет, ткань, размер, цена и срок индивидуальной вышивки согласуются отдельно.\n\nАдрес: {address}\nЧасы работы: {work_time}\n{status_line}",
        "address": "📍 Адрес\n\n{address}\nЧасы работы: {work_time}\n{status_line}\n\n{map_url}",
        "not_configured": "Информация будет опубликована позже",
        "contact_unavailable": "Контакт ещё не указан. Вы можете оставить вопрос в боте.",
        "telegram_prompt": "💬 Свяжитесь с нами в Telegram или оставьте вопрос в боте.",
        "faq_intro": "❓ Вопросы\n\nВыберите тему.",
        "faq_prices": "💰 Цена зависит от изделия, ткани, размера и сложности вышивки. Примерные цены на сайте не являются окончательным предложением. Итоговая цена подтверждается после согласования деталей.",
        "faq_delivery": "🚚 Адрес, способ, стоимость и сроки доставки согласуются при оформлении заказа.",
        "faq_payment": "💳 Способ и условия оплаты согласуются при подтверждении заказа. Бот не принимает платежи.",
        "faq_timeline": "⏳ Срок зависит от изделия, узора и объёма работы. Наличие и срок подтверждаются после рассмотрения запроса.",
        "faq_custom": "🧵 В форме на сайте укажите изделие, ткань, цвет, размер и образец вышивки. Отправка запроса ещё не означает подтверждение заказа.",
        "lead_intro": "✍️ Задайте вопрос или оставьте контакт для связи.",
        "lead_name_prompt": "👤 Напишите ваше имя (2–100 символов).",
        "lead_name_invalid": "Напишите имя текстом: от 2 до 100 символов.",
        "lead_phone_prompt": "📞 Напишите номер в формате +998... или отправьте свой контакт кнопкой ниже.",
        "lead_phone_invalid": "Напишите свой номер в формате +998... или используйте кнопку ниже.",
        "lead_interest_prompt": "📝 Какое изделие или вопрос вас интересует? До 2000 символов.",
        "lead_interest_invalid": "Отправьте вопрос текстом: от 1 до 2000 символов.",
        "lead_saved": "✅ Обращение сохранено.\n\nТип: {lead_type}\nЭто ещё не окончательное подтверждение заказа.",
        "lead_save_failed": "Не удалось сохранить обращение. Данные формы сохранены; отправьте сообщение ещё раз или нажмите /cancel.",
        "lead_cancelled": "❌ Текущее обращение отменено.",
        "fallback": "Выберите раздел в меню {store_name}. Язык: /lang · Отмена: /cancel",
        "location_sent": "📍 Локация отправлена.", "status_open": "Сейчас открыто",
        "status_closed": "Сейчас закрыто", "status_unknown": "Часы работы уточняются",
        "stats_denied": "Статистика доступна только администратору.", "stats_title": "Статистика бота Gulzoda",
        "stats_users": "Пользователи: {count}", "stats_leads": "Обращения: {count}",
        "stats_languages": "Выбранные языки", "stats_events": "Действия", "stats_empty": "Статистики пока нет.",
    },
    "en": {
        "language_prompt": "🌐 Choose your language / Til / Язык",
        "language_saved": "✅ Language saved: English.",
        "welcome": "Welcome to {store_name} atelier! 🌸\n\nTraditional patterns, delicate embroidery and pieces to suit your taste.\n\n🛍 Catalogue — clothing, suzani textiles, cushions, bags and accessories.\n🧵 Custom embroidery — send an inquiry with your idea.\n💬 Have a question? Write to us.\n\nChoose a section below. Change language: /lang",
        "about": "🪡 {store_name} — embroidery atelier\n\nTraditional patterns and contemporary style: clothing, suzani, cushions, bags and accessories.\n\nOur collection and order forms are on the website. Colour, fabric, size, price and timing of custom embroidery are agreed individually.\n\nAddress: {address}\nHours: {work_time}\n{status_line}",
        "address": "📍 Address\n\n{address}\nHours: {work_time}\n{status_line}\n\n{map_url}",
        "not_configured": "Details will be published later",
        "contact_unavailable": "Contact details are not available yet. You can leave a question in this bot.",
        "telegram_prompt": "💬 Contact us on Telegram or leave your question in this bot.",
        "faq_intro": "❓ Questions\n\nChoose a topic.",
        "faq_prices": "💰 Price depends on the item, fabric, size and embroidery detail. Sample prices on the website are not a final offer. The final price is confirmed after agreeing the details.",
        "faq_delivery": "🚚 Delivery address, method, cost and timing are agreed when arranging your order.",
        "faq_payment": "💳 Payment method and terms are agreed when confirming your order. This bot does not accept payments.",
        "faq_timeline": "⏳ Production time depends on the item, pattern and work involved. Availability and timing are confirmed after reviewing your inquiry.",
        "faq_custom": "🧵 Use the website form to describe your item, fabric, colour, size and embroidery reference. Sending an inquiry does not confirm an order.",
        "lead_intro": "✍️ Send a question or leave your contact details.",
        "lead_name_prompt": "👤 Send your name (2–100 characters).",
        "lead_name_invalid": "Please send your name as text, 2–100 characters.",
        "lead_phone_prompt": "📞 Send your number in +998... format or share your own contact using the button below.",
        "lead_phone_invalid": "Please send your own number in +998... format or use the button below.",
        "lead_interest_prompt": "📝 Which item or question interests you? Up to 2000 characters.",
        "lead_interest_invalid": "Please send your question as text, 1–2000 characters.",
        "lead_saved": "✅ Your inquiry has been saved.\n\nType: {lead_type}\nThis is not a final order confirmation.",
        "lead_save_failed": "Your inquiry could not be saved. Your form is still open; send this message again or use /cancel.",
        "lead_cancelled": "❌ The current inquiry was cancelled.",
        "fallback": "Choose a section in the {store_name} menu. Language: /lang · Cancel: /cancel",
        "location_sent": "📍 Location sent.", "status_open": "Currently open",
        "status_closed": "Currently closed", "status_unknown": "Working hours to be confirmed",
        "stats_denied": "Statistics are available only to the administrator.", "stats_title": "Gulzoda bot statistics",
        "stats_users": "Users: {count}", "stats_leads": "Inquiries: {count}",
        "stats_languages": "Selected languages", "stats_events": "Actions", "stats_empty": "No statistics yet.",
    },
}

EVENT_NAMES = {
    "uz": ["/start", "Til tanlangan", "Atelye haqida", "Manzil", "FAQ", "Telegram aloqa", "Murojaat boshlangan", "Murojaat saqlangan", "Statistika"],
    "ru": ["/start", "Выбор языка", "Об ателье", "Адрес", "Вопросы", "Telegram", "Начатое обращение", "Сохранённое обращение", "Статистика"],
    "en": ["/start", "Language selected", "About", "Address", "FAQ", "Telegram contact", "Inquiry started", "Inquiry saved", "Statistics"],
}
for language, names in EVENT_NAMES.items():
    for event, label in zip(("start", "language_selected", "about", "address", "faq_opened", "telegram_clicked", "lead_started", "lead_submitted", "stats_viewed"), names, strict=True):
        TEXTS[language][f"event_{event}"] = label



# Confirmed business contact data is separate from a customer's shared contact.
for _language, _phone, _map_note in (
    ("uz", "Telefon", "Xarita manzil hududini qidiradi. Kelishdan oldin aniq nuqtani telefon orqali aniqlashtiring."),
    ("ru", "Телефон", "На карте показан поиск района адреса. Перед приездом уточните точную точку по телефону."),
    ("en", "Phone", "The map searches the address area. Please confirm the exact location by phone before visiting."),
):
    TEXTS[_language].update(phone_label=_phone, map_search_note=_map_note)
    MENU_TEXTS[_language]["open_map"] = "🗺 Google Maps"


def normalize_language(language: str | None) -> str:
    return language if language in TEXTS else "uz"


def get_text(language: str | None, key: str, **kwargs: str) -> str:
    return TEXTS[normalize_language(language)][key].format(**kwargs)


def get_menu_text(language: str | None, key: str) -> str:
    return MENU_TEXTS[normalize_language(language)][key]


def get_welcome_variants(language: str | None, **kwargs: str) -> tuple[str, ...]:
    return (get_text(language, "welcome", **kwargs),)
