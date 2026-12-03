import json
from pathlib import Path
import tempfile
import unittest
import sqlite3
from contextlib import closing
import re
from html.parser import HTMLParser

from scripts.publish_cheapest_cities_world import load_article, publish
import app as site


ROOT = Path(__file__).resolve().parents[1]
KEYWORDS = (
    "cheapest rents in the world",
    "cheapest apartment in the world",
    "cheapest rent in the world",
    "cheapest place to live on earth",
    "cheap overseas living",
    "cheap living overseas",
    "top 10 cheapest cities to live in the world",
    "living cheaply abroad",
    "cheapest place on earth to live",
    "top 10 cheapest places to live in the world",
    "what is the cheapest city in the world",
    "cheapest places to live around the world",
    "cheapest places to live in the world for americans",
    "cheapest places to live internationally",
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


class CheapestCitiesWorldTests(unittest.TestCase):
    def test_draft_contract_and_all_cluster_phrases(self):
        item = load_article()
        parsed = VisibleText()
        parsed.feed(item["content"])
        text = " ".join(part.strip() for part in parsed.parts if part.strip()).casefold()
        self.assertEqual(item["slug"], "cheapest-cities-to-live-in-the-world")
        self.assertNotIn("2026", item["slug"])
        self.assertNotIn("h1", parsed.tags)
        self.assertNotIn("script", parsed.tags)
        self.assertNotIn("style", parsed.tags)
        self.assertGreater(len(text.split()), 1500)
        for phrase in KEYWORDS:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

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
                    "UPDATE posts SET title='User edit' WHERE slug='cheapest-cities-to-live-in-the-world'"
                )
            with self.assertRaises(RuntimeError):
                publish(database)

    def test_metadata_lengths(self):
        item = json.loads((ROOT / "content" / "drafts" / "cheapest-cities-to-live-in-the-world-en.json").read_text(encoding="utf-8"))
        self.assertLessEqual(len(item["seo_title"]), 65)
        self.assertGreaterEqual(len(item["meta_description"]), 130)
        self.assertLessEqual(len(item["meta_description"]), 165)

    def test_published_page_and_sitemap(self):
        path = "/blog/cheapest-cities-to-live-in-the-world/"
        client = site.app.test_client()
        response = client.get(path)
        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        rendered = VisibleText()
        rendered.feed(body)
        text = " ".join(part.strip() for part in rendered.parts if part.strip()).casefold()
        self.assertEqual(len(re.findall(r"<h1(?:\s|>)", body, flags=re.I)), 1)
        self.assertIn("<title>Cheapest Cities to Live in the World: 10 Options</title>", body)
        self.assertIn(f'<link rel="canonical" href="{site.SITE_URL}{path}">', body)
        self.assertNotIn('content="noindex', body)
        for phrase in KEYWORDS:
            with self.subTest(rendered_phrase=phrase):
                self.assertIn(phrase, text)
        sitemap = client.get("/sitemap.xml").get_data(as_text=True)
        self.assertIn(f"<loc>{site.SITE_URL}{path}</loc>", sitemap)

    def test_source_panel_does_not_label_research_sources_official(self):
        row = site.one(
            "SELECT * FROM posts WHERE slug = ? AND lang = 'en'",
            ("cheapest-cities-to-live-in-the-world",),
        )
        panel = site.article_source_panel_for_post(row, lang="en")
        urls = {item["url"] for item in panel["sources"]}
        self.assertEqual(
            urls,
            {
                "https://indianvisaonline.gov.in/evisa/",
                "https://evisa.imigrasi.go.id/",
                "https://evisa.gov.vn/",
            },
        )
        self.assertNotIn("https://affordwhere.com/rankings/cheapest-cities-world", urls)
        self.assertNotIn("https://www.oxfordeconomics.com/resource/the-worlds-best-value-cities/", urls)


if __name__ == "__main__":
    unittest.main()
