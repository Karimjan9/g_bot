"""Explicitly publish Gulzoda's localized Telegram profile. Never starts polling."""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from aiogram import Bot
from aiogram.exceptions import TelegramAPIError
from aiogram.types import BotCommand, MenuButtonCommands

from config import BOT_TOKEN, configuration_errors
from content import BOT_PROFILE


async def main() -> None:
    errors = configuration_errors()
    if errors:
        raise RuntimeError("\n".join(errors))
    async with Bot(BOT_TOKEN) as bot:
        for language in ("", "uz", "ru", "en"):
            profile = BOT_PROFILE[language or "uz"]
            await bot.set_my_description(description=profile["description"], language_code=language)
            await bot.set_my_short_description(short_description=profile["short_description"], language_code=language)
            await bot.set_my_commands([
                BotCommand(command=command, description=description)
                for command, description in profile["commands"].items()
            ], language_code=language)
        await bot.set_chat_menu_button(menu_button=MenuButtonCommands())
        print("OK: Gulzoda profili, tavsifi va UZ/RU/EN menyusi yangilandi.")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (RuntimeError, TelegramAPIError) as error:
        # Telegram errors can contain request details; never print credentials.
        print(f"FAIL: Profilni yangilab bo'lmadi ({type(error).__name__}).", file=sys.stderr)
        raise SystemExit(1) from None
