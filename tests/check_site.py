"""Offline checks for local links, assets, catalog data and privacy."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PAGES = {"index.html", "products.html", "gallery.html", "about.html", "contact.html"}
EXPECTED_PRICES = [7899, 1299, 999, 1699, 799, 499, 1499, 599]

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []
        self.ids = set()
        self.current = []
        self.images = 0
        self.prices = []
        self.heading_count = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "h1":
            self.heading_count += 1
        if "id" in a:
            assert a["id"] not in self.ids, a["id"]
            self.ids.add(a["id"])
        if tag == "a" and a.get("aria-current") == "page":
            self.current.append(a["href"])
        for key in ("href", "src"):
            if key in a:
                self.targets.append(a[key])
        if tag == "img":
            self.images += 1
            assert a.get("alt"), a
            assert int(a["width"]) > 0 and int(a["height"]) > 0
        if "data-price" in a:
            self.prices.append(int(a["data-price"]))

for filename in sorted(PAGES):
    raw = (ROOT / filename).read_text()
    page = Page()
    page.feed(raw)
    assert page.current == [filename], (filename, page.current)
    assert page.heading_count == 1, filename
    assert "main-content" in page.ids
    links = set(page.targets)
    assert PAGES.issubset(links), (filename, links)
    for target in page.targets:
        url = urlsplit(target)
        assert not url.scheme and not url.netloc, (filename, target)
        path = ROOT / url.path if url.path else ROOT / filename
        assert path.is_file(), (filename, target)
        if not url.path and url.fragment:
            assert url.fragment in page.ids
    assert not re.search(r"mailto:|[\w.+-]+@[\w.-]+\.[a-z]{2,}|\+92\s*\d|23F[-_0-9]{4,}", raw, re.I)
    if filename == "products.html":
        assert page.images == 8
        assert page.prices == EXPECTED_PRICES
    if filename == "gallery.html":
        assert page.images == 8

images = sorted((ROOT / "assets").glob("*.svg"))
assert len(images) == 8
for file in images:
    xml = ET.parse(file).getroot()
    assert xml.tag.endswith("svg")
    assert xml.find("{http://www.w3.org/2000/svg}title") is not None
    assert not any(a.startswith(("http:", "https:")) for element in xml.iter() for a in element.attrib.values())
print("Static checks passed: five pages, eight SVGs, original prices, local links and contact privacy.")
