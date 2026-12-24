"""Check that scripts/check_site.py reports what the strict build misses."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from check_site import Reference, broken_references  # noqa: E402


class CheckSiteTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.site = Path(tmp.name)
        self.publish("index.html", '<link rel="canonical" href="https://docs.example/">')
        self.publish("style.css", "")

    def publish(self, path, text):
        (self.site / path).parent.mkdir(parents=True, exist_ok=True)
        (self.site / path).write_text(text, encoding="utf-8")

    def broken(self, html):
        self.publish("a/b/index.html", html)
        return [reference.target for reference in broken_references(self.site)]

    def test_resolvable_references_pass(self):
        self.assertEqual([], self.broken(
            '<h2 id="оплата"></h2><a href="#оплата"></a><a href="#%D0%BE%D0%BF%D0%BB%D0%B0%D1%82%D0%B0"></a>'
            '<a href="../../"></a><a href="/a/b/#оплата"></a><a href="https://docs.example/a/b/"></a>'
            '<link href="../../style.css"><img src="/style.css#only-light">'
            '<a href="https://other.example/gone/"></a><a href="mailto:a@b.example"></a>'
        ))

    def test_missing_page_asset_and_anchor_fail(self):
        targets = ["/en/a/b/", "../../gone.css", "#gone", "../../#gone", "https://docs.example/gone/"]
        html = "".join(f'<a href="{target}"></a>' for target in targets)
        self.assertEqual(targets, self.broken(html))

    def test_missing_script_image_and_card_fail(self):
        html = '<script src="/a.js"></script><img src="b.png"><meta property="og:image" content="https://docs.example/c.png">'
        self.assertEqual(["/a.js", "b.png", "https://docs.example/c.png"], self.broken(html))

    def test_report_names_the_page(self):
        self.publish("en/index.html", '<a href="gone/"></a>')
        self.assertEqual([Reference("en/index.html", "gone/")], broken_references(self.site))


if __name__ == "__main__":
    unittest.main()
