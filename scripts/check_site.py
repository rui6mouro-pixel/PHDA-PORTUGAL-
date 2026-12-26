#!/usr/bin/env python3
"""Check static HTML structure, navigation and catalogue safety (stdlib only)."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGES = [ROOT / "index.html", *sorted((ROOT / "ancora").glob("*.html"))]


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = ""
        self.ids = set()
        self.duplicate_ids = set()
        self.links = []
        self.h1_count = 0
        self.title = False
        self.description = False
        self.viewport = False
        self.main_count = 0
        self.forbidden = set()
        self.current_count = 0
        self.skip = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang", "")
        if tag == "h1":
            self.h1_count += 1
        if tag == "title":
            self.title = True
        if tag == "main":
            self.main_count += 1
        if tag == "meta":
            self.description |= a.get("name") == "description" and bool(a.get("content"))
            self.viewport |= a.get("name") == "viewport"
        if tag in {"form", "script", "iframe", "input"}:
            self.forbidden.add(tag)
        if a.get("id"):
            ident = a["id"]
            if ident in self.ids:
                self.duplicate_ids.add(ident)
            self.ids.add(ident)
        if a.get("aria-current") == "page":
            self.current_count += 1
        if tag == "a" and a.get("href") == "#conteudo":
            self.skip = True
        for key in ("href", "src"):
            if key in a:
                self.links.append(a[key])


def run():
    errors = []
    parsed = {}
    if len(PAGES) != 8:
        errors.append(f"Expected 8 HTML pages, got {len(PAGES)}")
    for path in PAGES:
        parser = Page()
        parser.feed(path.read_text(encoding="utf-8"))
        parsed[path.resolve()] = parser
        checks = {
            "language": parser.lang == "pt-PT",
            "one h1": parser.h1_count == 1,
            "one main": parser.main_count == 1,
            "skip link": parser.skip and "conteudo" in parser.ids,
            "title": parser.title,
            "description and viewport": parser.description and parser.viewport,
            "unique ids": not parser.duplicate_ids,
            "current navigation item": path.parent == ROOT or parser.current_count == 1,
        }
        if path.parent == ROOT:
            checks["catalogue has no forms, inputs, scripts or embedded frames"] = not parser.forbidden
        for label, valid in checks.items():
            if not valid:
                errors.append(f"{path.relative_to(ROOT)}: {label}")
    for path, parser in parsed.items():
        for href in parser.links:
            url = urlsplit(href)
            if url.scheme or url.netloc:
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if target.is_dir():
                target = target / "index.html"
            if not target.is_file() or ROOT not in target.parents:
                errors.append(f"{path.relative_to(ROOT)}: invalid local link {href}")
            elif url.fragment and target in parsed and unquote(url.fragment) not in parsed[target].ids:
                errors.append(f"{path.relative_to(ROOT)}: missing anchor {href}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"PASS: {len(parsed)} pages, structure, internal links and catalogue safety")


if __name__ == "__main__":
    run()
