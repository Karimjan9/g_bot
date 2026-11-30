"""Check configuration without starting polling or contacting Telegram."""

import argparse
import sys
from importlib.metadata import PackageNotFoundError, version


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--production", action="store_true", help="Require public HTTPS and dedicated DB user")
    parser.add_argument("--database", action="store_true", help="Read-only MySQL connectivity and schema check")
    args = parser.parse_args()
    errors = []
    if sys.version_info < (3, 11):
        errors.append("Python 3.11+ kerak.")
    try:
        import config
        errors.extend(config.configuration_errors(production=args.production))
    except (ImportError, RuntimeError) as error:
        detail = str(error) if isinstance(error, RuntimeError) else "requirements.txt ni o'rnating."
        print(f"FAIL: Sozlamalarni yuklab bo'lmadi ({type(error).__name__}). {detail}")
        return 1

    for line in (config.BASE_DIR / "requirements.txt").read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        package, _, expected = line.partition("==")
        try:
            installed = version(package)
        except PackageNotFoundError:
            errors.append(f"{package} o'rnatilmagan; pip install -r requirements.txt bajaring.")
            continue
        if installed != expected:
            errors.append(f"{package} versiyasi mos emas; requirements.txt ni qayta o'rnating.")

    images = [p for p in config.WELCOME_BANNER_DIR.glob("*") if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}]
    if not images and not config.WELCOME_IMAGE_URL:
        print("NOTE: Welcome surati yo'q; bot matn bilan ishlaydi.")
    else:
        print("OK: Welcome surati sozlangan.")
    if config.ADMIN_CHAT_ID is None:
        print("NOTE: ADMIN_CHAT_ID bo'sh. Murojaatlar bazada saqlanadi; admin xabarnomalari hozircha o'chirilgan.")
    for name in ("TELEGRAM_URL", "INSTAGRAM_URL", "ADDRESS", "WORK_TIME"):
        if not getattr(config, name):
            print(f"NOTE: {name} hozircha bo'sh; tasdiqlanmagan aloqa ko'rsatilmaydi.")
    if not args.production:
        print("NOTE: Lokal rejim. Deploydan oldin --production bilan tekshiring.")
    if args.database:
        try:
            import mysql.connector
            from storage import _validate_database_name
            _validate_database_name(str(config.DB_CONFIG["database"]))
            connection = mysql.connector.connect(**config.DB_CONFIG)
            try:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT 1")
                    cursor.fetchone()
                    cursor.execute("SHOW TABLES")
                    tables = {row[0] for row in cursor.fetchall()}
                missing = {"user_preferences", "events", "leads"} - tables
                if missing:
                    print("NOTE: Bot jadvallari hali to'liq yaratilmagan; birinchi ishga tushishda yaratiladi.")
                print("OK: MySQL ulanishi va SELECT tekshiruvi o'tdi; ma'lumot o'zgartirilmadi.")
            finally:
                connection.close()
        except Exception as error:
            # MySQL exception text can contain usernames/hostnames. Print only its code.
            code = getattr(error, "errno", None)
            errors.append(f"MySQL tekshiruvi o'tmadi ({type(error).__name__}, code={code}). Baza va foydalanuvchini tekshiring.")
    for error in errors:
        print(f"FAIL: {error}")
    if errors:
        print(f"Tayyor emas: {len(errors)} ta sozlama/tekshiruv qolgan.")
        return 1
    print("OK: Tekshiruvlar o'tdi. Telegramga ulanish va haqiqiy xabar yuborish bajarilmadi.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
