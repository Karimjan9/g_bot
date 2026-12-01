"""Gulzoda settings. Process environment overrides the local .env."""

import ipaddress
import os
import re
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from dotenv import dotenv_values

BASE_DIR = Path(__file__).resolve().parent
ENV_PATH = BASE_DIR / ".env"
env_values = {**dotenv_values(ENV_PATH), **os.environ}


def get_optional_str(name: str, default: str = "") -> str:
    value = env_values.get(name)
    return default if value is None else str(value).strip()


def get_optional_int(name: str) -> int | None:
    value = get_optional_str(name)
    if not value:
        return None
    try:
        return int(value)
    except ValueError:
        raise RuntimeError(f"{name} butun son bo'lishi kerak.") from None


def get_optional_float(name: str) -> float | None:
    value = get_optional_str(name)
    if not value:
        return None
    try:
        return float(value)
    except ValueError:
        raise RuntimeError(f"{name} son bo'lishi kerak.") from None


BOT_TOKEN = get_optional_str("BOT_TOKEN")
ADMIN_CHAT_ID = get_optional_int("ADMIN_CHAT_ID")
WELCOME_IMAGE_URL = get_optional_str("WELCOME_IMAGE_URL")
WELCOME_BANNER_MODE = get_optional_str("WELCOME_BANNER_MODE", "sequence").lower()
WELCOME_BANNER_DIR = BASE_DIR / get_optional_str("WELCOME_BANNER_DIR", "images/gulzoda/welcome/telegram")

DB_CONFIG = {
    "host": get_optional_str("DB_HOST", "127.0.0.1"),
    "port": 3306 if get_optional_int("DB_PORT") is None else get_optional_int("DB_PORT"),
    "database": get_optional_str("DB_NAME", "gulzoda_bot"),
    "user": get_optional_str("DB_USER", "root"),
    # Whitespace may be part of a valid password.
    "password": env_values.get("DB_PASSWORD") or "",
    "charset": "utf8mb4",
    "connection_timeout": 5,
    "read_timeout": 10,
    "write_timeout": 10,
}

TIMEZONE = get_optional_str("TIMEZONE", "Asia/Tashkent")
STORE_NAME = "Gulzoda"
PHONE_NUMBER = get_optional_str("PHONE_NUMBER")
TELEGRAM_URL = get_optional_str("TELEGRAM_URL")
INSTAGRAM_URL = get_optional_str("INSTAGRAM_URL")
WEBSITE_URL = get_optional_str("WEBSITE_URL").rstrip("/")
MAP_URL = get_optional_str("MAP_URL")
ADDRESS = get_optional_str("ADDRESS")
WORK_TIME = get_optional_str("WORK_TIME")
# Monday=0, Sunday=6. Leave blank until the atelier confirms its schedule.
WORK_DAYS = get_optional_str("WORK_DAYS")
WORK_OPEN_HOUR = get_optional_int("WORK_OPEN_HOUR")
WORK_CLOSE_HOUR = get_optional_int("WORK_CLOSE_HOUR")
LOCATION_TITLE = STORE_NAME
LOCATION_LATITUDE = get_optional_float("LOCATION_LATITUDE")
LOCATION_LONGITUDE = get_optional_float("LOCATION_LONGITUDE")


def website_link(section: str = "") -> str:
    """Match the anchors in gulzoda_shop/public/storefront/gulzoda.js."""
    if not WEBSITE_URL:
        return ""
    return f"{WEBSITE_URL}/{('#' + section) if section else ''}"


def valid_url(value: str, hosts: set[str] | None = None) -> bool:
    try:
        parts = urlsplit(value)
        return bool(
            parts.scheme in {"http", "https"}
            and parts.hostname
            and not parts.username
            and not parts.password
            and not re.search(r"\s", value)
            and (hosts is None or parts.hostname.lower() in hosts)
            and parts.port != 0
        )
    except ValueError:
        return False


def configuration_errors(*, production: bool = False) -> list[str]:
    """Return actionable errors without disclosing values or credentials."""
    errors = []
    if not re.fullmatch(r"[0-9]+:[A-Za-z0-9_-]{30,}", BOT_TOKEN):
        errors.append("Gulzoda uchun alohida BOT_TOKEN kiriting.")
    if not re.fullmatch(r"gulzoda_bot(?:_[A-Za-z0-9]+)*", str(DB_CONFIG["database"])):
        errors.append("DB_NAME alohida gulzoda_bot yoki gulzoda_bot_<suffix> bo'lishi kerak.")
    if not DB_CONFIG["host"] or not DB_CONFIG["user"] or not 1 <= DB_CONFIG["port"] <= 65535:
        errors.append("DB_HOST, DB_USER va DB_PORT sozlamalarini tekshiring.")
    if ADMIN_CHAT_ID is not None and ADMIN_CHAT_ID <= 0:
        errors.append("ADMIN_CHAT_ID administratorning musbat shaxsiy Telegram ID raqami bo'lishi kerak.")
    if PHONE_NUMBER and (not re.fullmatch(r"\+?[0-9 ()-]{7,25}", PHONE_NUMBER) or not 7 <= len(re.sub(r"\D", "", PHONE_NUMBER)) <= 15):
        errors.append("PHONE_NUMBER uchun to‘g‘ri telefon raqamini kiriting.")
    if WELCOME_BANNER_MODE not in {"sequence", "random"}:
        errors.append("WELCOME_BANNER_MODE sequence yoki random bo'lishi kerak.")
    for name, value, hosts in (
        ("WEBSITE_URL", WEBSITE_URL, None),
        ("TELEGRAM_URL", TELEGRAM_URL, {"t.me", "telegram.me"}),
        ("INSTAGRAM_URL", INSTAGRAM_URL, {"instagram.com", "www.instagram.com"}),
        ("MAP_URL", MAP_URL, None),
        ("WELCOME_IMAGE_URL", WELCOME_IMAGE_URL, None),
    ):
        if value and not valid_url(value, hosts):
            errors.append(f"{name} uchun to'g'ri http/https havola kiriting.")
    if WEBSITE_URL and valid_url(WEBSITE_URL):
        parts = urlsplit(WEBSITE_URL)
        if parts.query or parts.fragment:
            errors.append("WEBSITE_URL so'rov yoki # belgisiz saytning asosiy manzili bo'lishi kerak.")
    if (LOCATION_LATITUDE is None) != (LOCATION_LONGITUDE is None):
        errors.append("LOCATION_LATITUDE va LOCATION_LONGITUDE birgalikda berilishi kerak.")
    if LOCATION_LATITUDE is not None and not -90 <= LOCATION_LATITUDE <= 90:
        errors.append("LOCATION_LATITUDE -90..90 oralig'ida bo'lishi kerak.")
    if LOCATION_LONGITUDE is not None and not -180 <= LOCATION_LONGITUDE <= 180:
        errors.append("LOCATION_LONGITUDE -180..180 oralig'ida bo'lishi kerak.")
    if LOCATION_LATITUDE is not None and not ADDRESS:
        errors.append("Lokatsiya uchun ADDRESS ham kerak.")
    if any((WORK_DAYS, WORK_OPEN_HOUR is not None, WORK_CLOSE_HOUR is not None)):
        if not (
            re.fullmatch(r"[0-6](?:,[0-6])*", WORK_DAYS)
            and WORK_OPEN_HOUR is not None
            and WORK_CLOSE_HOUR is not None
            and 0 <= WORK_OPEN_HOUR < WORK_CLOSE_HOUR <= 24
        ):
            errors.append("Ish jadvali: WORK_DAYS=0,1,... va 0 <= WORK_OPEN_HOUR < WORK_CLOSE_HOUR <= 24 kiriting.")
    try:
        ZoneInfo(TIMEZONE)
    except (ZoneInfoNotFoundError, ValueError):
        errors.append("TIMEZONE noto'g'ri yoki tzdata o'rnatilmagan.")
    if production:
        if not WEBSITE_URL or not valid_url(WEBSITE_URL):
            errors.append("Deploy uchun Gulzoda saytining HTTPS domenini kiriting.")
        else:
            parts = urlsplit(WEBSITE_URL)
            hostname = (parts.hostname or "").lower()
            reserved = hostname == "localhost" or "." not in hostname or hostname.endswith(
                (".local", ".localhost", ".example", ".test", ".invalid")
            ) or hostname in {"example.com", "example.org", "example.net"}
            try:
                reserved = reserved or not ipaddress.ip_address(hostname).is_global
            except ValueError:
                pass
            if parts.scheme != "https" or reserved:
                errors.append("Deploy uchun WEBSITE_URL ommaviy HTTPS manzil bo'lishi kerak; lokal manzilni almashtiring.")
        if DB_CONFIG["user"].lower() == "root" or not DB_CONFIG["password"]:
            errors.append("Deploy uchun alohida DB_USER va bo'sh bo'lmagan DB_PASSWORD kiriting.")
    return errors
