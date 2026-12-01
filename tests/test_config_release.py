import tarfile
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import config
from scripts.package_release import FILES, ROOT, build_release


class ConfigurationTest(unittest.TestCase):
    def test_missing_token_is_actionable_without_printing_values(self):
        with patch.object(config, "BOT_TOKEN", ""):
            self.assertTrue(any("BOT_TOKEN" in error for error in config.configuration_errors()))

    def test_production_refuses_local_website_and_root_db(self):
        with patch.multiple(config, WEBSITE_URL="http://127.0.0.1:8016", ADMIN_CHAT_ID=None), patch.dict(config.DB_CONFIG, user="root", password=""):
            errors = "\n".join(config.configuration_errors(production=True))
        for key in ("WEBSITE_URL", "DB_USER"):
            self.assertIn(key, errors)

    def test_production_can_store_inquiries_before_admin_is_assigned(self):
        with patch.multiple(config, BOT_TOKEN="123456:" + "x" * 35, ADMIN_CHAT_ID=None, WEBSITE_URL="https://new.art-mohitobon.uz"), patch.dict(config.DB_CONFIG, database="gulzoda_bot", user="gulzoda_bot", password="fake-test-password"):
            self.assertEqual(config.configuration_errors(production=True), [])

    def test_invalid_admin_is_still_rejected(self):
        with patch.object(config, "ADMIN_CHAT_ID", -100):
            self.assertTrue(any("ADMIN_CHAT_ID" in error for error in config.configuration_errors()))

    def test_business_phone_accepts_a_number_and_rejects_non_phone_content(self):
        for value in ('+998 93 137 38 24', ''):
            with patch.object(config, 'PHONE_NUMBER', value):
                self.assertFalse(any('PHONE_NUMBER' in error for error in config.configuration_errors()))
        for value in ('not a phone', '-------', '+998931373824\nextra'):
            with patch.object(config, 'PHONE_NUMBER', value):
                self.assertTrue(any('PHONE_NUMBER' in error for error in config.configuration_errors()))

    def test_suzani_shop_or_crm_database_cannot_be_used(self):
        for database in ("suzani_bot", "gulzoda_shop", "crm", "unsafe`; DROP DATABASE crm"):
            with patch.dict(config.DB_CONFIG, database=database):
                self.assertTrue(any("DB_NAME" in error for error in config.configuration_errors()))

    def test_valid_production_settings(self):
        with patch.multiple(config, BOT_TOKEN="123456:" + "x" * 35, ADMIN_CHAT_ID=777, WEBSITE_URL="https://gulzoda.uz"), patch.dict(config.DB_CONFIG, database="gulzoda_bot_prod", user="gulzoda_bot", password="fake-test-password"):
            self.assertEqual(config.configuration_errors(production=True), [])

    def test_partial_or_invalid_coordinates_are_rejected(self):
        for longitude in (None, 181.0):
            with patch.multiple(config, LOCATION_LATITUDE=41.3, LOCATION_LONGITUDE=longitude, ADDRESS="Atelye"):
                self.assertTrue(any("LOCATION_" in error for error in config.configuration_errors()))

    def test_social_urls_reject_credentials_scripts_and_wrong_hosts(self):
        for value in ("javascript:alert(1)", "https://other.example/user", "https://secret@t.me/user"):
            with patch.object(config, "TELEGRAM_URL", value):
                self.assertTrue(any("TELEGRAM_URL" in error for error in config.configuration_errors()))

    def test_valueless_dotenv_key_is_safe(self):
        with patch.dict(config.env_values, {"OPTIONAL_TEST": None}):
            self.assertEqual(config.get_optional_str("OPTIONAL_TEST"), "")


class ReleaseTest(unittest.TestCase):
    def test_release_contains_only_reviewed_files_and_no_credentials(self):
        with tempfile.TemporaryDirectory() as directory:
            path = build_release(Path(directory) / "release.tar.gz")
            with tarfile.open(path) as archive:
                names = archive.getnames()
                self.assertEqual(set(names), {f"gulzoda_bot/{name}" for name in FILES})
                for member in archive.getmembers():
                    self.assertTrue(member.isfile())
                    self.assertNotIn(".codex", member.name)
                    self.assertNotIn(".venv", member.name)
                    self.assertNotEqual(Path(member.name).name, ".env")
                    self.assertNotIn("suzani-bot.service", member.name)
                from dotenv import dotenv_values
                from io import StringIO
                sample = archive.extractfile("gulzoda_bot/.env.example").read().decode("utf-8")
                self.assertFalse(dotenv_values(stream=StringIO(sample))["BOT_TOKEN"])

    def test_logo_matches_approved_shop_asset_when_available(self):
        original = ROOT.parent / "gulzoda_shop/public/brand/gulzoda-logo.png"
        if not original.exists():
            self.skipTest("Sibling shop is not part of release")
        self.assertEqual(original.read_bytes(), (ROOT / "images/gulzoda/gulzoda-logo.png").read_bytes())
