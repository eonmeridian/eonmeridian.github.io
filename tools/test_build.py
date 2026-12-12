"""Subpages (works/<slug>/<name>.md) and the classes page. Run: python3 tools/test_build.py"""
import pathlib
import re
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import build

ROOT = build.ROOT


def local_links(page):
    """Every relative href/src on a built page, resolved against the page's folder."""
    text = page.read_text()
    out = []
    for ref in re.findall(r'(?:href|src)="([^"#?]+)', text):
        if ref.startswith(("http", "mailto:")):
            continue
        out.append((ref, (page.parent / ref).resolve()))
    return out


class Subpages(unittest.TestCase):
    def test_foundation_sits_under_its_class(self):
        sp = next(s for s in build.SUBPAGES if s["parent"] == "human-design")
        self.assertEqual(sp["dir"], "classes/human-design/foundation")
        self.assertEqual(sp["num"], build.BY_SLUG["human-design"]["num"])

    def test_subpages_stay_off_the_wheel(self):
        self.assertNotIn("human-design-foundation", build.BY_SLUG)
        self.assertNotIn("foundation/", (ROOT / "index.html").read_text().split('id="about"')[0]
                         .split("Rave New Year")[0])

    def test_every_local_link_resolves(self):
        for rel in ("classes/index.html", "classes/human-design/index.html",
                    "classes/human-design/foundation/index.html"):
            for ref, target in local_links(ROOT / rel):
                ok = target.exists() or (target / "index.html").exists()
                self.assertTrue(ok, f"{rel}: {ref} -> {target}")

    def test_classes_page_lists_every_class(self):
        text = (ROOT / "classes" / "index.html").read_text()
        for slug in build.CLASSES:
            self.assertIn(f'href="../{build.BY_SLUG[slug]["dir"]}/"', text)
        self.assertIn('href="../classes/human-design/foundation/"', text)


    def test_moved_pages_forward(self):
        for old, new in build.MOVED.items():
            text = (ROOT / old / "index.html").read_text()
            self.assertIn(f'url=../../{new}/', text)
            self.assertTrue((ROOT / new / "index.html").exists(), new)


class HumanDesignPlates(unittest.TestCase):
    def test_wheel_holds_each_gate_once(self):
        import hdplates
        self.assertEqual(sorted(hdplates.WHEEL), list(range(1, 65)))
        self.assertEqual(len(hdplates.CHANNELS), 36)

    def test_defined_channels_exist(self):
        import hdplates
        pairs = {(a, b) for a, b, _, _ in hdplates.CHANNELS}
        self.assertTrue(hdplates.DEFINED <= pairs)

    def test_committed_plates_match_the_generator(self):
        import hdplates
        for name, text in hdplates.plates().items():
            self.assertEqual((ROOT / "assets/img" / name).read_text(), text, name)


if __name__ == "__main__":
    unittest.main()
