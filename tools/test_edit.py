"""Tests for the hand-editing path: front-page sections and the sources index.

    python3 tools/test_edit.py
"""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build
import edit


class HomeSections(unittest.TestCase):
    def test_sections_split_and_comments_dropped(self):
        text = "<!-- note -->\n\n## Notice\n\nFirst [x](projects/a/).\n\nSmall print.\n\n## About\n\nI write.\n"
        s = build.home_sections(text)
        self.assertEqual([h for h, _ in s], ["Notice", "About"])
        self.assertIn('<a href="projects/a/">x</a>', s[0][1])
        self.assertEqual(s[0][1].count("<p>"), 2)
        self.assertNotIn("note", s[1][1])

    def test_real_home_has_about(self):
        heads = [h.lower() for h, _ in build.home_sections(build.HOME.read_text())]
        self.assertIn("about", heads)


class Sources(unittest.TestCase):
    def test_every_page_has_a_source_file(self):
        src = {slug: p for slug, _, p in build.sources()}
        self.assertEqual(src["index"], build.HOME)
        for d in build.P:
            self.assertIn(d["slug"], src)
            self.assertTrue(src[d["slug"]].exists(), d["slug"])

    def test_home_is_not_a_work(self):
        self.assertNotIn("_home", {d["slug"] for d in build.P})


class Watch(unittest.TestCase):
    def test_changed_names_the_file(self):
        f = build.HOME
        self.assertEqual(edit.changed({f: 1}, {f: 2}), ["works/_home.md"])
        self.assertEqual(edit.changed({f: 1}, {f: 1}), [])

    def test_watched_covers_sources(self):
        w = edit.watched()
        for _, _, p in build.sources():
            self.assertIn(p, w)


if __name__ == "__main__":
    unittest.main()
