"""Build a whitelist-only release; local credentials and data never enter it."""

import hashlib
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "bot.py", "config.py", "content.py", "storage.py", "preflight.py",
    "requirements.txt", ".env.example", "README.md", "DEPLOY.md", "LICENSE",
    "deploy/gulzoda-bot.service.example", "images/gulzoda/gulzoda-logo.png",
    "images/gulzoda/README.md", "scripts/customize_bot.py",
    "images/gulzoda/welcome/telegram/gulzoda-welcome-640x360.png",
    "images/gulzoda/welcome/prompt.txt",
)


def build_release(output: Path | None = None) -> Path:
    output = output or ROOT / "dist/gulzoda-bot.tar.gz"
    for relative in FILES:
        path = ROOT / relative
        if not path.is_file() or path.resolve() != path.absolute() or not path.resolve().is_relative_to(ROOT):
            raise RuntimeError(f"Missing or unsafe release file: {relative}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tarfile.open(output, "w:gz") as archive:
        for relative in FILES:
            archive.add(ROOT / relative, arcname=f"gulzoda_bot/{relative}", recursive=False)
    return output


if __name__ == "__main__":
    release = build_release()
    digest = hashlib.sha256(release.read_bytes()).hexdigest()
    release.with_suffix(release.suffix + ".sha256").write_text(f"{digest}  {release.name}\n", encoding="ascii")
    print(f"Release: {release.relative_to(ROOT)} ({release.stat().st_size} bytes)")
    print(f"SHA256: {digest}")
