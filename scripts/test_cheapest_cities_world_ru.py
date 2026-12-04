from contextlib import closing
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import sqlite3
import tempfile
import unittest

import app as site
from scripts.publish_cheapest_cities_world_ru import load_article, publish


ROOT = Path(__file__).resolve().parents[1]
NATURAL_COVERAGE = (
    "самые дешёвые города для жизни",
    "рейтинги самых дешёвых городов мира",
    "самым дешёвым городом в этом сравнении оказалась пуна",
    "для выбора города для проживания",
)


class VisibleText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)

    def handle_data(self, data):
        self.parts.append(data)


class CheapestCitiesWorldRuTests(unittest.TestCase):
    def test_translation_contract_and_cluster(self):
        item = load_article()
        parsed = VisibleText()
        parsed.feed(item["content"])
        text = " ".join(part.strip() for part in parsed.parts if part.strip()).casefold()
        self.assertEqual(item["lang"], "ru")
        self.assertNotIn("2026", item["slug"])
        self.assertNotIn("h1", parsed.tags)
        self.assertNotIn("script", parsed.tags)
        self.assertNotIn("style", parsed.tags)
        self.assertGreater(len(text.split()), 1500)
        for phrase in NATURAL_COVERAGE:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_city_names_remain_capitalized_in_rendered_headings(self):
        content = site.sentence_case_ru_headings(load_article()["content"])
        self.assertIn(
            "<h2>Альтернативы в Юго-Восточной Азии: Бандунг, Кота-Кинабалу и Джохор-Бару</h2>",
            content,
        )

    def test_publish_is_idempotent_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as temporary:
            database = Path(temporary) / "content.db"
            with closing(sqlite3.connect(database)) as connection, connection:
                connection.execute(
                    "CREATE TABLE posts (id INTEGER PRIMARY KEY, slug TEXT, title TEXT, content TEXT, "
                    "excerpt TEXT, date TEXT, lang TEXT, link TEXT, seo_title TEXT, meta_description TEXT)"
                )
            self.assertTrue(publish(database))
            self.assertFalse(publish(database))
            with closing(sqlite3.connect(database)) as connection, connection:
                connection.execute(
                    "UPDATE posts SET title='User edit' WHERE slug='samye-deshevye-goroda-dlya-zhizni-v-mire'"
                )
            with self.assertRaises(RuntimeError):
                publish(database)

    def test_metadata_lengths(self):
        item = json.loads((ROOT / "content" / "drafts" / "samye-deshevye-goroda-dlya-zhizni-v-mire-ru.json").read_text(encoding="utf-8"))
        self.assertLessEqual(len(item["seo_title"]), 65)
        self.assertGreaterEqual(len(item["meta_description"]), 120)
        self.assertLessEqual(len(item["meta_description"]), 165)

    def test_published_page_hreflang_and_sitemap(self):
        ru_path = "/ru/blog/samye-deshevye-goroda-dlya-zhizni-v-mire/"
        en_path = "/blog/cheapest-cities-to-live-in-the-world/"
        client = site.app.test_client()
        response = client.get(ru_path)
        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        self.assertEqual(len(re.findall(r"<h1(?:\s|>)", body, flags=re.I)), 1)
        self.assertIn("<title>Самые дешёвые города мира: 10 вариантов для жизни</title>", body)
        self.assertIn(f'<link rel="canonical" href="{site.SITE_URL}{ru_path}">', body)
        self.assertIn(f'hreflang="en" href="{site.SITE_URL}{en_path}"', body)
        self.assertIn(f'hreflang="ru" href="{site.SITE_URL}{ru_path}"', body)
        sitemap = client.get("/sitemap.xml").get_data(as_text=True)
        self.assertIn(f"<loc>{site.SITE_URL}{ru_path}</loc>", sitemap)

    def test_source_panel_contains_only_government_portals(self):
        row = site.one(
            "SELECT * FROM posts WHERE slug = ? AND lang = 'ru'",
            ("samye-deshevye-goroda-dlya-zhizni-v-mire",),
        )
        panel = site.article_source_panel_for_post(row, lang="ru")
        urls = {item["url"] for item in panel["sources"]}
        self.assertEqual(
            urls,
            {
                "https://indianvisaonline.gov.in/evisa/",
                "https://evisa.imigrasi.go.id/",
                "https://evisa.gov.vn/",
            },
        )


if __name__ == "__main__":
    unittest.main()
