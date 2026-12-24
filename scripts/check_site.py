"""Check a built site: every local link, asset and anchor in its HTML must resolve.

The strict build does not notice a missing stylesheet, an unpublished asset or a missing English site.
Usage: python scripts/check_site.py [site folder]
"""

import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import NamedTuple
from urllib.parse import unquote, urljoin, urlsplit


class Reference(NamedTuple):
    page: str
    target: str


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.ids = set()
        self.links = []
        self.assets = []
        self.canonical = None
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        self.ids.update(attributes[name] for name in ("id", "name") if attributes.get(name))
        if attributes.get("rel") == "canonical":
            self.canonical = attributes["href"]
        if tag == "meta" and attributes.get("property") == "og:image":
            self.assets.append(attributes["content"])
        for name in ("href", "src"):
            if attributes.get(name):
                (self.links if tag == "a" else self.assets).append(attributes[name])


def page_url(site_url, file):
    return urljoin(site_url, file.as_posix().removesuffix("index.html"))


def broken_references(site):
    """References to this site that lead to no file or no anchor."""
    pages = {f.relative_to(site): Page(f.read_text(encoding="utf-8")) for f in sorted(site.rglob("*.html"))}
    site_url = pages[Path("index.html")].canonical
    host = urlsplit(site_url).netloc
    broken = []
    for file, page in pages.items():
        references = [(target, True) for target in page.links] + [(target, False) for target in page.assets]
        for target, is_link in references:
            url = urlsplit(urljoin(page_url(site_url, file), target))
            if url.netloc != host:
                continue
            path = Path(unquote(url.path).lstrip("/"))
            published = path / "index.html" if url.path.endswith("/") else path
            anchor = unquote(url.fragment) if is_link and published in pages else ""
            if not (site / published).is_file() or (anchor and anchor not in pages[published].ids):
                broken.append(Reference(file.as_posix(), target))
    return broken


def main():
    site = Path(sys.argv[1] if len(sys.argv) > 1 else "site")
    broken = broken_references(site)
    for reference in broken:
        print(f"{reference.page}: {reference.target}")
    print(f"{len(broken)} broken references in {site}")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
