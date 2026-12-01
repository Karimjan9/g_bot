import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from aiogram.exceptions import TelegramBadRequest, TelegramForbiddenError
from aiogram.methods import SendMessage, SendPhoto
from aiogram.types import Contact, User
from mysql.connector import Error as DatabaseError

import bot
from content import BOT_PROFILE, LANGUAGE_NAMES, MENU_TEXTS, TEXTS, get_text


def message(text="", contact=None):
    return SimpleNamespace(
        text=text, contact=contact,
        from_user=User(id=12345, is_bot=False, first_name="Ali", username="ali"),
        answer=AsyncMock(), answer_photo=AsyncMock(), bot=SimpleNamespace(send_message=AsyncMock()),
    )


def state():
    return SimpleNamespace(
        get_state=AsyncMock(return_value=bot.LeadForm.waiting_interest.state),
        get_data=AsyncMock(return_value={"lead_type": "question", "full_name": "Ali", "phone": "+998901112233"}),
        clear=AsyncMock(), update_data=AsyncMock(), set_state=AsyncMock(),
    )


class MenusTest(unittest.TestCase):
    def test_localized_profiles_fit_telegram_limits(self):
        for language in LANGUAGE_NAMES:
            profile = BOT_PROFILE[language]
            self.assertLessEqual(len(profile["description"]), 512)
            self.assertLessEqual(len(profile["short_description"]), 120)
            self.assertNotIn("🪡", profile["short_description"] + profile["description"])
            self.assertEqual(set(profile["commands"]), {"start", "shop", "custom", "help", "lang", "cancel"})
            self.assertTrue(all(1 <= len(text) <= 256 for text in profile["commands"].values()))

    def test_all_languages_and_placeholders_are_complete(self):
        for language in LANGUAGE_NAMES:
            self.assertEqual(set(TEXTS[language]), set(TEXTS["uz"]))
            self.assertEqual(set(MENU_TEXTS[language]), set(MENU_TEXTS["uz"]))
            for key in TEXTS[language]:
                text = get_text(language, key, store_name="Gulzoda", address="pending", work_time="pending", status_line="pending", map_url="", lead_type="Question", count="1")
                self.assertNotIn("Suzani Shop", text)
                self.assertNotIn("\ufffd", text)
            self.assertLess(len(bot.get_welcome_text(language, 0)), 1024)

    def test_menu_uses_actual_shop_anchors_and_no_unconfirmed_socials(self):
        with patch.multiple(bot, WEBSITE_URL="https://shop.example", TELEGRAM_URL="", INSTAGRAM_URL=""), patch("config.WEBSITE_URL", "https://shop.example"):
            for language in LANGUAGE_NAMES:
                buttons = [button for row in bot.build_main_menu(language).inline_keyboard for button in row]
                self.assertIn("https://shop.example/#katalog", [b.url for b in buttons])
                self.assertIn("https://shop.example/#maxsus-kashta", [b.url for b in buttons])
                self.assertNotIn("telegram", [b.callback_data for b in buttons])

    def test_missing_site_has_no_broken_links(self):
        with patch.multiple(bot, WEBSITE_URL="", TELEGRAM_URL="", INSTAGRAM_URL=""):
            buttons = [b for row in bot.build_main_menu("uz").inline_keyboard for b in row]
            self.assertFalse(any(b.url for b in buttons))
            self.assertIn("lead", [b.callback_data for b in buttons])

    def test_unconfirmed_schedule_never_claims_open(self):
        with patch.multiple(bot, WORK_DAYS="", WORK_OPEN_HOUR=None, WORK_CLOSE_HOUR=None):
            self.assertEqual(bot.get_store_status("uz"), get_text("uz", "status_unknown"))

    def test_empty_business_phone_has_no_placeholder_or_extra_lines(self):
        with patch.object(bot, 'PHONE_NUMBER', ''):
            self.assertEqual(bot.business_phone_line('uz'), '')


class BotFlowTest(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.language_patch = patch.object(bot, "resolve_language", AsyncMock(return_value="uz"))
        self.language_patch.start()
        self.addCleanup(self.language_patch.stop)

    async def test_business_contacts_and_address_search_are_available_in_all_languages(self):
        address = 'Buxoro viloyati, Shofirkon tumani, Savrak MFY, Savrak qishlog‘i, 21-uy'
        map_url = 'https://www.google.com/maps/search/?api=1&query=Savrak%20MFY%2C%20Shofirkon%2C%20Buxoro%2C%20Uzbekistan'
        values = dict(PHONE_NUMBER='+998 93 137 38 24', ADDRESS=address,
                      TELEGRAM_URL='https://t.me/+998931373824',
                      INSTAGRAM_URL='https://www.instagram.com/gulzodahasanva/', MAP_URL=map_url,
                      LOCATION_LATITUDE=None, LOCATION_LONGITUDE=None)
        for language in LANGUAGE_NAMES:
            msg = message()
            msg.answer_venue = AsyncMock()
            callback = SimpleNamespace(from_user=msg.from_user, message=msg, bot=msg.bot, answer=AsyncMock())
            with patch.multiple(bot, **values), patch.object(bot, 'resolve_language', AsyncMock(return_value=language)), patch.object(bot, 'log_event'), patch.object(bot, 'notify_admin_activity', AsyncMock()):
                await bot.about_handler(callback)
                self.assertIn(values['PHONE_NUMBER'], msg.answer.await_args.args[0])
                self.assertIn(address, msg.answer.await_args.args[0])
                await bot.telegram_handler(callback)
                self.assertIn(values['PHONE_NUMBER'], msg.answer.await_args.args[0])
                buttons = [button for row in msg.answer.await_args.kwargs['reply_markup'].inline_keyboard for button in row]
                for url in (values['TELEGRAM_URL'], values['INSTAGRAM_URL'], map_url):
                    self.assertIn(url, [button.url for button in buttons])
                await bot.address_handler(callback)
                self.assertIn(address, msg.answer.await_args.args[0])
                self.assertIn(values['PHONE_NUMBER'], msg.answer.await_args.args[0])
                self.assertIn(get_text(language, 'map_search_note'), msg.answer.await_args.args[0])
                msg.answer_venue.assert_not_awaited()

    async def test_start_new_user_opens_language_selection(self):
        msg, form = message("/start"), state()
        form.get_state.return_value = None
        with patch.object(bot, "has_user_activity", return_value=False), patch.object(bot, "get_user_language", return_value=None), patch.object(bot, "log_event"), patch.object(bot, "notify_admin_activity", AsyncMock()):
            await bot.start_handler(msg, form)
        self.assertEqual(msg.answer_photo.await_args.kwargs["caption"], bot.LANGUAGE_PICKER_TEXT)
        buttons = msg.answer_photo.await_args.kwargs["reply_markup"].inline_keyboard[0]
        self.assertEqual([button.callback_data for button in buttons], ["lang:uz", "lang:ru", "lang:en"])

    async def test_first_welcome_photo_failure_keeps_language_selection_available(self):
        msg = message()
        msg.answer_photo.side_effect = TelegramBadRequest(SendPhoto(chat_id=12345, photo="bad"), "private")
        with patch.object(bot, "get_welcome_photo", return_value="bad"), self.assertLogs(bot.logger, level="WARNING"):
            await bot.send_welcome(msg, "uz", choose_language=True)
        self.assertEqual(msg.answer.await_args.args[0], bot.LANGUAGE_PICKER_TEXT)
        buttons = msg.answer.await_args.kwargs["reply_markup"].inline_keyboard[0]
        self.assertEqual([button.callback_data for button in buttons], ["lang:uz", "lang:ru", "lang:en"])

    async def test_shortcuts_leave_form_and_open_the_right_shop_section(self):
        for command, section in (("/shop", "katalog"), ("/custom", "maxsus-kashta")):
            for language in LANGUAGE_NAMES:
                msg, form = message(command), state()
                with patch.object(bot, "resolve_language", AsyncMock(return_value=language)), patch.object(bot, "WEBSITE_URL", "https://new.art-mohitobon.uz"), patch("config.WEBSITE_URL", "https://new.art-mohitobon.uz"):
                    await bot.shortcut_handler(msg, form)
                form.clear.assert_awaited_once()
                markup = msg.answer.await_args.kwargs["reply_markup"]
                self.assertEqual(markup.inline_keyboard[0][0].url, f"https://new.art-mohitobon.uz/#{section}")

    async def test_help_uses_the_selected_language(self):
        msg, form = message("/help"), state()
        with patch.object(bot, "resolve_language", AsyncMock(return_value="ru")):
            await bot.shortcut_handler(msg, form)
        self.assertEqual(msg.answer.await_args.args[0], BOT_PROFILE["ru"]["help"])

    async def test_missing_admin_skips_delivery_without_error(self):
        msg = message()
        with patch.object(bot, "ADMIN_CHAT_ID", None):
            await bot.notify_admin_lead(msg.bot, msg.from_user, "uz", "question", "Ali", "+998901112233", "Savol")
        msg.bot.send_message.assert_not_awaited()

    async def test_language_change_is_saved_and_form_cancelled(self):
        form = state()
        msg = message()
        callback = SimpleNamespace(from_user=msg.from_user, message=msg, data="lang:ru", answer=AsyncMock())
        with patch.object(bot, "save_user_language") as save, patch.object(bot, "log_event"), patch.object(bot, "send_welcome", AsyncMock()) as welcome:
            await bot.language_callback_handler(callback, form)
        save.assert_called_once_with(bot.DB_CONFIG, 12345, "ru")
        welcome.assert_awaited_once_with(msg, "ru")
        form.clear.assert_awaited_once()

    async def test_overlong_name_stays_in_form(self):
        msg, form = message("x" * 101), state()
        await bot.lead_name_handler(msg, form)
        form.update_data.assert_not_awaited()
        self.assertEqual(msg.answer.await_args.args[0], get_text("uz", "lead_name_invalid"))

    async def test_contact_from_another_person_is_rejected(self):
        msg, form = message(contact=Contact(phone_number="+998901112233", first_name="Other", user_id=999)), state()
        await bot.lead_phone_handler(msg, form)
        form.update_data.assert_not_awaited()

    async def test_own_contact_advances_form(self):
        msg, form = message(contact=Contact(phone_number="+998901112233", first_name="Ali", user_id=12345)), state()
        await bot.lead_phone_handler(msg, form)
        form.update_data.assert_awaited_once_with(phone="+998901112233")
        form.set_state.assert_awaited_once_with(bot.LeadForm.waiting_interest)

    async def test_failed_database_write_keeps_form_and_never_confirms(self):
        msg, form = message("Kashtali sumka kerak"), state()
        with patch.object(bot, "save_lead", side_effect=DatabaseError("private details")), patch.object(bot, "notify_admin_lead", AsyncMock()) as notify:
            with self.assertLogs(bot.logger, level="ERROR") as logs:
                await bot.lead_interest_handler(msg, form)
        self.assertNotIn("private details", "".join(logs.output))
        form.clear.assert_not_awaited()
        notify.assert_not_awaited()
        self.assertEqual(msg.answer.await_args.args[0], get_text("uz", "lead_save_failed"))

    async def test_successful_lead_survives_event_log_failure(self):
        msg, form = message("Kashtali sumka kerak"), state()
        with patch.object(bot, "save_lead") as save, patch.object(bot, "log_event", side_effect=DatabaseError("private")), patch.object(bot, "notify_admin_lead", AsyncMock()) as notify:
            with self.assertLogs(bot.logger, level="WARNING"):
                await bot.lead_interest_handler(msg, form)
        save.assert_called_once()
        form.clear.assert_awaited_once()
        notify.assert_awaited_once()
        self.assertTrue(any("Murojaatingiz saqlandi" in call.args[0] for call in msg.answer.await_args_list))

    async def test_admin_send_failure_does_not_expose_details(self):
        msg = message()
        msg.bot.send_message.side_effect = TelegramForbiddenError(SendMessage(chat_id=777, text="x"), "private details")
        with patch.object(bot, "ADMIN_CHAT_ID", 777), self.assertLogs(bot.logger, level="WARNING") as logs:
            await bot.notify_admin_lead(msg.bot, msg.from_user, "uz", "question", "Ali", "+998901112233", "Savol")
        self.assertNotIn("private details", "".join(logs.output))

    async def test_cancel_clears_form(self):
        msg, form = message("❌ Bekor qilish"), state()
        await bot.lead_name_handler(msg, form)
        form.clear.assert_awaited_once()
        form.update_data.assert_not_awaited()

    async def test_regular_user_cannot_read_stats(self):
        msg = message("/stats")
        with patch.object(bot, "ADMIN_CHAT_ID", 777), patch.object(bot, "get_stats") as stats:
            await bot.stats_handler(msg)
        stats.assert_not_called()
        self.assertEqual(msg.answer.await_args.args[0], get_text("uz", "stats_denied"))

    async def test_bad_welcome_image_falls_back_to_text(self):
        msg = message()
        msg.answer_photo.side_effect = TelegramBadRequest(SendPhoto(chat_id=12345, photo="bad"), "private")
        with patch.object(bot, "get_welcome_photo", return_value="bad"), self.assertLogs(bot.logger, level="WARNING"):
            await bot.send_welcome(msg, "en")
        msg.answer.assert_awaited_once()
        self.assertIn("Gulzoda", msg.answer.await_args.args[0])

    async def test_group_message_does_not_reach_private_handlers(self):
        from aiogram import Bot
        from aiogram.types import Update
        from datetime import datetime, UTC
        from aiogram.dispatcher.event.bases import UNHANDLED
        update = Update.model_validate({"update_id": 1, "message": {
            "message_id": 1, "date": datetime.now(UTC), "chat": {"id": -123, "type": "group", "title": "Group"},
            "from": {"id": 12345, "is_bot": False, "first_name": "Ali"}, "text": "/stats",
        }})
        async with Bot("123456:" + "x" * 35) as telegram_bot:
            with patch.object(bot, "get_stats") as stats:
                result = await bot.dp.feed_update(telegram_bot, update)
        self.assertIs(result, UNHANDLED)
        stats.assert_not_called()

    async def test_private_conversation_through_dispatcher_without_network(self):
        from aiogram import Bot
        from aiogram.methods import AnswerCallbackQuery
        from aiogram.types import Message, Update
        from datetime import datetime, UTC
        selected = {}
        sent = []
        user_id = 56789
        session = AsyncMock()

        async def record_request(telegram_bot, method, **kwargs):
            sent.append(method)
            if isinstance(method, AnswerCallbackQuery):
                return True
            return Message(message_id=len(sent), date=datetime.now(UTC), chat={"id": user_id, "type": "private"})

        session.side_effect = record_request
        async with Bot("123456:" + "x" * 35, session=session) as telegram_bot:
            context = bot.dp.fsm.get_context(bot=telegram_bot, chat_id=user_id, user_id=user_id)
            await context.clear()
            sequence = 0

            async def feed(text=None, callback=None, contact=None):
                nonlocal sequence
                sequence += 1
                payload = {"message_id": sequence, "date": datetime.now(UTC), "chat": {"id": user_id, "type": "private"}, "from": {"id": user_id, "is_bot": False, "first_name": "Ali"}}
                if text is not None:
                    payload["text"] = text
                if contact:
                    payload["contact"] = contact
                update = {"update_id": sequence, "message": payload}
                if callback:
                    update = {"update_id": sequence, "callback_query": {"id": str(sequence), "from": payload["from"], "chat_instance": "offline", "data": callback, "message": payload}}
                await bot.dp.feed_update(telegram_bot, Update.model_validate(update))

            # Use the real language resolver and router; replace only persistence and transport.
            self.language_patch.stop()
            with patch.object(bot, "get_user_language", side_effect=lambda db, uid: selected.get(uid)), patch.object(bot, "save_user_language", side_effect=lambda db, uid, lang: selected.update({uid: lang})), patch.object(bot, "has_user_activity", return_value=False), patch.object(bot, "log_event"), patch.object(bot, "save_lead") as save, patch.object(bot, "ADMIN_CHAT_ID", None):
                await feed(text="/start")
                self.assertIsInstance(sent[-1], SendPhoto)
                self.assertEqual(sent[-1].caption, bot.LANGUAGE_PICKER_TEXT)
                await feed(callback="lang:ru")
                self.assertEqual(selected[user_id], "ru")
                await feed(callback="lead:question")
                self.assertEqual(await context.get_state(), bot.LeadForm.waiting_name.state)
                await feed(text="Ali Valiyev")
                await feed(text="invalid")
                self.assertEqual(await context.get_state(), bot.LeadForm.waiting_phone.state)
                await feed(contact={"user_id": user_id, "phone_number": "+998901112233", "first_name": "Ali"})
                await feed(text="Хочу сумку с вышивкой")
                save.assert_called_once()
                self.assertEqual(save.call_args.args[-1], "ru")
                self.assertIsNone(await context.get_state())
                self.assertTrue(any("Обращение сохранено" in (getattr(method, "text", "") or "") for method in sent))
