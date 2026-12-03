"""Publish the reviewed cheapest-cities article into the local content database."""
from contextlib import closing
from datetime import datetime
import json
from pathlib import Path
import shutil
import sqlite3


ROOT = Path(__file__).resolve().parents[1]
META = ROOT / "content" / "drafts" / "cheapest-cities-to-live-in-the-world-en.json"
DATABASE = ROOT / "content.db"
COLUMNS = (
    "slug", "title", "content", "excerpt", "date", "lang", "link",
    "seo_title", "meta_description",
)


def load_article() -> dict[str, str]:
    item = json.loads(META.read_text(encoding="utf-8"))
    content = (META.parent / item["content_file"]).read_text(encoding="utf-8").strip()
    if any(marker in content.lower() for marker in ("<h1", "<script", "<style")):
        raise ValueError("Article body contains forbidden markup")
    item["content"] = content
    item["link"] = f"/blog/{item['slug']}/"
    return item


def publish(database: Path = DATABASE) -> bool:
    item = load_article()
    values = tuple(item[column] for column in COLUMNS)
    with closing(sqlite3.connect(database)) as connection, connection:
        available = {row[1] for row in connection.execute("PRAGMA table_info(posts)")}
        missing = set(COLUMNS) - available
        if missing:
            raise RuntimeError(f"posts table is missing columns: {sorted(missing)}")
        existing = connection.execute(
            f"SELECT {','.join(COLUMNS)} FROM posts WHERE slug=? AND lang=?",
            (item["slug"], item["lang"]),
        ).fetchone()
        if existing:
            if tuple(existing) != values:
                raise RuntimeError("Existing post differs; refusing to overwrite it")
            return False
        connection.execute(
            f"INSERT INTO posts ({','.join(COLUMNS)}) VALUES ({','.join('?' for _ in COLUMNS)})",
            values,
        )
    return True


def main() -> None:
    backups = ROOT / ".backups"
    backups.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    backup = backups / f"before-cheapest-cities-world-{stamp}.db"
    shutil.copy2(DATABASE, backup)
    inserted = publish()
    print(f"Backup: {backup.name}")
    print("Inserted" if inserted else "Already current")


if __name__ == "__main__":
    main()
