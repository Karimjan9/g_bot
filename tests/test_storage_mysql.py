"""Opt in with GULZODA_TEST_MYSQL=1. Creates/drops only a unique test database."""

import os
import re
import unittest
from uuid import uuid4

import mysql.connector

import config
import storage


@unittest.skipUnless(os.environ.get("GULZODA_TEST_MYSQL") == "1", "Requires local MySQL opt-in")
class MySQLStorageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.name = "gulzoda_bot_test_" + uuid4().hex
        assert re.fullmatch(r"gulzoda_bot_test_[a-f0-9]{32}", cls.name)
        cls.server = mysql.connector.connect(**storage._base_connection_config(config.DB_CONFIG), autocommit=True)
        with cls.server.cursor() as cursor:
            cursor.execute(f"CREATE DATABASE `{cls.name}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        cls.addClassCleanup(cls.cleanup_database)
        cls.db = {**config.DB_CONFIG, "database": cls.name}

    @classmethod
    def cleanup_database(cls):
        # Never interpolate a user-provided name or drop an application database.
        assert re.fullmatch(r"gulzoda_bot_test_[a-f0-9]{32}", cls.name)
        try:
            with cls.server.cursor() as cursor:
                cursor.execute(f"DROP DATABASE `{cls.name}`")
        finally:
            cls.server.close()

    def test_persistence_statistics_and_idempotent_schema(self):
        storage.init_db(self.db)
        self.assertFalse(storage.has_user_activity(self.db, 12345))
        self.assertIsNone(storage.get_user_language(self.db, 12345))
        storage.save_user_language(self.db, 12345, "uz")
        storage.save_user_language(self.db, 12345, "ru")
        storage.log_event(self.db, 12345, "start", "ru")
        storage.save_lead(self.db, 12345, "question", "Gulzoda 🪡", "+998901112233", "Сумка / kashta 🤍", "test", "ru")
        storage.init_db(self.db)
        self.assertTrue(storage.has_user_activity(self.db, 12345))
        self.assertEqual(storage.get_user_language(self.db, 12345), "ru")
        stats = storage.get_stats(self.db)
        self.assertEqual(stats["users_count"], 1)
        self.assertEqual(stats["leads_count"], 1)
        self.assertEqual(stats["languages"], [("ru", 1)])
        self.assertEqual(stats["events"], [("start", 1)])
        with storage._connect(self.db) as connection, connection.cursor() as cursor:
            cursor.execute("SELECT full_name, interest FROM leads")
            self.assertEqual(cursor.fetchone(), ("Gulzoda 🪡", "Сумка / kashta 🤍"))
