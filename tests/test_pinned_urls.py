"""Check that every URL pinned in tests/pinned-urls.txt still resolves to a page, an anchor or a redirect."""

import re
import tempfile
import unittest
from pathlib import Path

from test_pages import ANCHOR, DOCS, DOCS_EN, ROOT, mkdocs_config

# Same rules as the consumer-link scanner: these characters end a URL capture, and `%` marks a template.
UNPINNABLE = re.compile(r"[»;|%]")
MANIFEST = ROOT / "tests" / "pinned-urls.txt"


def manifest_entries(path):
    lines = (line.strip() for line in path.read_text(encoding="utf-8").splitlines())
    return [line for line in lines if line and not line.startswith("#")]


def language_path(site_path):
    """The docs folder that publishes a site path, and the path inside it: `/en/` comes from docs-en."""
    english = site_path.startswith("/en/")
    return (DOCS_EN if english else DOCS).name, site_path.removeprefix("/en" if english else "").strip("/")


def page_candidates(site_path):
    """Source files, relative to the repository, that publish a site path."""
    folder, rel = language_path(site_path)
    return [Path(folder, rel, "index.md")] + ([Path(folder, f"{rel}.md")] if rel else [])


def redirect_keys(site_path):
    # The English site inherits the redirects, relative to /en/.
    _, rel = language_path(site_path)
    return {f"{rel}.md", f"{rel}/index.md"} if rel else set()


def problem(entry, root, redirects):
    """Why a manifest line no longer resolves, or None when it does."""
    site_path, _, anchor = entry.partition("#")
    if UNPINNABLE.search(entry):
        return "contains a character that ends a URL capture or marks a template"
    if "." in site_path.rsplit("/", 1)[-1]:
        return "file links are not pinned: pin the page that links to the file"
    if not site_path.startswith("/") or not site_path.endswith("/"):
        return "not normalized: expected /<path>/ with an optional #anchor"
    # An anchor is pinned on both language versions of a Russian page.
    sites = [site_path, "/en" + site_path] if anchor and not site_path.startswith("/en/") else [site_path]
    for site in sites:
        found = [c for c in page_candidates(site) if (root / c).is_file()]
        if not found and site == site_path:
            break
        if not found:
            return f"no English page for {site_path}"
        if anchor and anchor not in ANCHOR.findall((root / found[0]).read_text(encoding="utf-8")):
            return f"no explicit {{#{anchor}}} on {found[0].as_posix()}"
    else:
        return None
    if redirect_keys(site_path) & set(redirects):
        return "anchor on a redirected path" if anchor else None
    return "no page and no redirect"


class PinnedUrlsTest(unittest.TestCase):
    def test_every_pinned_url_resolves(self):
        redirect_maps = mkdocs_config()["plugins"]["redirects"]["redirect_maps"]
        entries = manifest_entries(MANIFEST)
        self.assertEqual(len(entries), len(set(entries)), "duplicate manifest lines")
        failures = [f"{e}: {why}" for e in entries if (why := problem(e, ROOT, redirect_maps))]
        self.assertEqual([], failures)


class ProblemProbeTest(unittest.TestCase):
    """The check fails when a pinned page, anchor or redirect is gone."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for path, text in {
            "docs/a/b.md": "## Title { #part }\n",
            "docs-en/a/b.md": "## Title {#part}\n## Two {#two}\n",
            "docs/a/c.md": "## Title {#part}\n",
            "docs-en/a/c.md": "## Title\n",
            "docs-en/legal/doc/index.md": "text\n",
        }.items():
            (self.root / path).parent.mkdir(parents=True, exist_ok=True)
            (self.root / path).write_text(text, encoding="utf-8")

    def test_existing_pages_and_anchors_pass(self):
        for entry in ("/a/b/", "/a/b/#part", "/en/a/b/", "/en/a/b/#part", "/en/legal/doc/"):
            self.assertIsNone(problem(entry, self.root, {}), entry)

    def test_removed_page_fails(self):
        self.assertIsNotNone(problem("/a/gone/", self.root, {}))
        self.assertIsNotNone(problem("/legal/doc/", self.root, {}))

    def test_anchor_missing_from_the_english_page_fails(self):
        self.assertIsNotNone(problem("/a/c/#part", self.root, {}))

    def test_removed_anchor_fails(self):
        self.assertIsNotNone(problem("/a/b/#gone", self.root, {}))

    def test_redirect_resolves_until_it_is_removed(self):
        redirects = {"legal/en/doc/index.md": "x", "old.md": "y"}
        self.assertIsNone(problem("/legal/en/doc/", self.root, redirects))
        self.assertIsNone(problem("/old/", self.root, redirects))
        self.assertIsNone(problem("/en/old/", self.root, redirects))
        self.assertIsNotNone(problem("/legal/en/doc/", self.root, {}))

    def test_anchor_on_a_redirected_path_fails(self):
        self.assertEqual("anchor on a redirected path", problem("/old/#x", self.root, {"old.md": "y"}))
        self.assertEqual("no page and no redirect", problem("/old/#x", self.root, {}))

    def test_capture_enders_and_templates_fail(self):
        for entry in ("/a/b/»", "/a/b/;", "/a/b/|x/", "/a/%s/"):
            self.assertIn("capture", problem(entry, self.root, {}), entry)

    def test_file_link_gets_a_clear_message(self):
        self.assertIn("file links are not pinned", problem("/a/file.pdf", self.root, {}))

    def test_unnormalized_line_fails(self):
        self.assertIsNotNone(problem("a/b/", self.root, {}))
        self.assertIsNotNone(problem("/a/b", self.root, {}))
        self.assertIsNotNone(problem("/a/b#part", self.root, {}))


if __name__ == "__main__":
    unittest.main()
