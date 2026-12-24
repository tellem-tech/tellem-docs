"""Check Russian/English page pairs, navigation, media references and media budgets."""

import re
import tempfile
import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
DOCS_EN = ROOT / "docs-en"
CONFIGS = {DOCS: "mkdocs.yml", DOCS_EN: "mkdocs.en.yml"}
GIF_BUDGET = 2.5 * 1024 * 1024
PNG_BUDGET = 300 * 1024

# The one anchor pattern: `{#id}` and `{ #id }` both count. test_pinned_urls imports it.
ANCHOR = re.compile(r"\{\s*#([\w-]+)\s*\}")
PLANS = "superpowers"
HEADING = re.compile(r"^#{1,6}\s", re.MULTILINE)
IMAGE = re.compile(r"!\[[^\]]*\]\(")
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)")
ADMONITION = re.compile(r"^\s*(?:!!!|\?\?\?\+?)\s", re.MULTILINE)
TEXT_SUFFIXES = {".md", ".css", ".js", ".html", ".yml"}


def doc_files(base, pattern):
    """Files under `base` matching `pattern`, without the ignored local plans in `<base>/superpowers/`."""
    return sorted(p for p in base.rglob(pattern) if PLANS not in p.relative_to(base).parts[:1])


def pages(docs):
    return doc_files(docs, "*.md")


def page_pairs(docs=DOCS, docs_en=DOCS_EN):
    return [(ru, docs_en / ru.relative_to(docs)) for ru in pages(docs)]


def anchor_mismatches(docs=DOCS, docs_en=DOCS_EN):
    mismatched = []
    for ru, en in page_pairs(docs, docs_en):
        ids = set(ANCHOR.findall(ru.read_text(encoding="utf-8")))
        en_ids = set(ANCHOR.findall(en.read_text(encoding="utf-8")))
        if ids != en_ids:
            mismatched.append(f"{ru.relative_to(docs)}: {sorted(ids ^ en_ids)}")
    return mismatched


def without_fences(text):
    return re.sub(r"^```.*?^```", "", text, flags=re.MULTILINE | re.DOTALL)


def internal_links(text):
    targets = LINK.findall(without_fences(text))
    return [t for t in targets if not re.match(r"[a-z][a-z0-9+.-]*:|#", t)]


def structure(page):
    text = page.read_text(encoding="utf-8")
    body = without_fences(text)
    return {
        "headings": len(HEADING.findall(body)),
        "images": len(IMAGE.findall(body)),
        "internal links": len(internal_links(text)),
        "admonitions": len(ADMONITION.findall(body)),
    }


def nav_shape(node):
    """The nav without its labels: nested lists of page paths."""
    if isinstance(node, list):
        return [nav_shape(item) for item in node]
    return nav_shape(next(iter(node.values()))) if isinstance(node, dict) else node


def nav_paths(shape):
    return [path for item in shape for path in nav_paths(item)] if isinstance(shape, list) else [shape]


def mkdocs_config(name="mkdocs.yml"):
    # mkdocs.yml uses !!python/name tags in extensions; load only what the tests read.
    class Loader(yaml.SafeLoader):
        pass

    loader = Loader
    loader.add_multi_constructor("tag:yaml.org,2002:python/", lambda *_: None)
    loader.add_multi_constructor("!", lambda *_: None)
    return yaml.load((ROOT / name).read_text(encoding="utf-8"), Loader=loader)


class PagePairTest(unittest.TestCase):
    def test_every_page_has_its_pair(self):
        russian, english = ({p.relative_to(docs).as_posix() for p in pages(docs)} for docs in (DOCS, DOCS_EN))
        self.assertEqual([], sorted(russian - english), "Pages without an English translation")
        self.assertEqual([], sorted(english - russian), "Pages without a Russian original")

    def test_pairs_share_anchor_ids(self):
        self.assertEqual([], anchor_mismatches())

    def test_pairs_share_structure(self):
        mismatched = []
        for ru, en in page_pairs():
            ru_s, en_s = structure(ru), structure(en)
            diff = {k: (ru_s[k], en_s[k]) for k in ru_s if ru_s[k] != en_s[k]}
            if diff:
                mismatched.append(f"{ru.relative_to(ROOT)}: {diff}")
        self.assertEqual([], mismatched)


class AnchorProbeTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.docs, self.docs_en = Path(tmp.name) / "docs", Path(tmp.name) / "docs-en"
        self.docs.mkdir()
        self.docs_en.mkdir()

    def test_spaced_anchor_on_one_side_fails(self):
        (self.docs / "a.md").write_text("## Title { #x }\n", encoding="utf-8")
        (self.docs_en / "a.md").write_text("## Title\n", encoding="utf-8")
        self.assertEqual(["a.md: ['x']"], anchor_mismatches(self.docs, self.docs_en))
        (self.docs_en / "a.md").write_text("## Title {#x}\n", encoding="utf-8")
        self.assertEqual([], anchor_mismatches(self.docs, self.docs_en))

    def test_plans_are_not_scanned(self):
        (self.docs / PLANS).mkdir()
        (self.docs / PLANS / "plan.md").write_text("no pair\n", encoding="utf-8")
        self.assertEqual([], pages(self.docs))


class NavTest(unittest.TestCase):
    """The strict build accepts a nav entry without a page and a page without a nav entry."""

    def test_languages_share_one_nav_structure(self):
        russian, english = (nav_shape(mkdocs_config(name)["nav"]) for name in CONFIGS.values())
        self.assertEqual(russian, english)

    def test_english_config_is_translated(self):
        untranslated = re.findall(r".*[А-Яа-яЁё].*", (ROOT / CONFIGS[DOCS_EN]).read_text(encoding="utf-8"))
        self.assertEqual([], untranslated, "Lines without a translation")

    def test_nav_lists_every_page_once(self):
        for docs, config in CONFIGS.items():
            with self.subTest(config=config):
                on_disk = [p.relative_to(docs).as_posix() for p in pages(docs)]
                self.assertEqual(sorted(on_disk), sorted(nav_paths(nav_shape(mkdocs_config(config)["nav"]))))


class MediaTest(unittest.TestCase):
    @staticmethod
    def media_files(docs):
        files = sorted(p for p in (docs / "media").rglob("*") if p.is_file())
        assert files, f"No media under {docs}"
        return files

    def test_media_is_referenced(self):
        shared = {p.resolve() for p in self.media_files(DOCS_EN) if p.is_symlink()}
        for docs, bases in {DOCS: (DOCS, ROOT / "overrides"), DOCS_EN: (DOCS_EN,)}.items():
            sources = [ROOT / CONFIGS[docs]] + [
                p for base in bases for p in doc_files(base, "*") if p.is_file() and p.suffix in TEXT_SUFFIXES
            ]
            corpus = "\n".join(p.read_text(encoding="utf-8") for p in sources)
            orphans = [
                str(f.relative_to(ROOT)) for f in self.media_files(docs)
                if f.relative_to(docs).as_posix() not in corpus and f not in shared
            ]
            with self.subTest(docs=docs.name):
                self.assertEqual([], orphans, "Media files that nothing references")

    def test_media_within_budget(self):
        budgets = {".gif": GIF_BUDGET, ".png": PNG_BUDGET}
        over = [
            f"{f.relative_to(ROOT)}: {f.stat().st_size} bytes"
            for docs in CONFIGS for f in self.media_files(docs)
            if f.suffix in budgets and f.stat().st_size > budgets[f.suffix]
        ]
        self.assertEqual([], over, "Media files over budget")

    def test_shared_media_is_linked_not_copied(self):
        """English pages show a Russian screenshot through a symlink to the original."""
        copies = [
            str(f.relative_to(ROOT)) for f in self.media_files(DOCS_EN)
            if not f.is_symlink() and (original := DOCS / f.relative_to(DOCS_EN)).is_file()
            and original.read_bytes() == f.read_bytes()
        ]
        self.assertEqual([], copies, "Copies of Russian media: replace each with a symlink")


if __name__ == "__main__":
    unittest.main()
