#!/usr/bin/env python3
"""Check a built site: python3 tests/check_site.py <built-site-dir> [music-notes-dir]

Build it first with: hugo --minify -d <built-site-dir>
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

BASE = "https://audiolibrelab.github.io"
SPONSORS = "https://github.com/sponsors/AudioLibreLab"


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.links, self.loads, self.ids = [], [], set()
        self.meta, self.rel, self.no_alt = {}, {}, []
        self.h1 = 0
        self.text = ""
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "h1":
            self.h1 += 1
        if tag == "meta" and "property" in a:
            self.meta[a["property"]] = a.get("content", "")
        if tag == "a" and "href" in a:
            self.links.append(a["href"])
            if a.get("rel") in ("prev", "next"):
                self.rel[a["rel"]] = a["href"]
        if tag == "link" and a.get("rel") in ("stylesheet", "icon"):
            self.loads.append(a["href"])
        if "src" in a:
            self.loads.append(a["src"])
        if tag == "img" and not a.get("alt"):
            self.no_alt.append(a.get("src"))

    def handle_data(self, data):
        self.text += data


def target(root, page_url, href):
    """Return (file, fragment) for an internal link, None for an external one."""
    u = urlsplit(href)
    if u.scheme or u.netloc:
        if not href.startswith(BASE):
            return None
    path = unquote(u.path) or page_url
    if not path.startswith("/"):
        path = page_url + path
    f = root / path.lstrip("/")
    return (f / "index.html" if path.endswith("/") or f.is_dir() else f), unquote(u.fragment)


def notes_order(readme):
    """Published notes, in README order, each once."""
    urls = re.findall(r"\]\(([^)#]+)\.md\)", readme.read_text())
    return list(dict.fromkeys(f"/notes/{u}/" for u in urls if not u.startswith("tools/")))


def check(root, notes):
    errors = []
    pages = {}
    for f in root.rglob("*.html"):
        # Unlisted standalone pages (noindex) are not part of the site.
        if f.name == "index.html" and 'content="noindex' not in f.read_text()[:2000]:
            rel = f.parent.relative_to(root).as_posix()
            pages[f] = ("/" if rel == "." else f"/{rel}/", Page(f.read_text()))
    for url, p in pages.values():
        def err(msg):
            errors.append(f"{url}: {msg}")

        if p.h1 != 1:
            err(f"{p.h1} h1 headings")
        for key in ("og:title", "og:description", "og:image"):
            if not p.meta.get(key):
                err(f"no {key}")
        if "#main" not in p.links or "main" not in p.ids:
            err("no skip link")
        for src in p.no_alt:
            err(f"image without alt: {src}")
        for src in p.loads:
            if target(root, url, src) is None:
                err(f"third-party load: {src}")
        for href in p.links + p.loads + [p.meta.get("og:image") or "/"]:
            t = target(root, url, href)
            if t is None:
                continue
            f, frag = t
            if not f.is_file():
                err(f"broken link: {href}")
            elif frag and f in pages and frag not in pages[f][1].ids:
                err(f"broken anchor: {href}")
    by_url = dict(pages.values())
    home = by_url["/"]
    for text in ("Play. Record. Practise.", "On Linux.", "Try JamCapture", "Browse the notes"):
        if text not in home.text:
            errors.append(f"/: missing text: {text}")
    if SPONSORS not in home.links:
        errors.append("/: no Sponsors link")
    order = notes_order(notes / "README.md")
    for i, url in enumerate(order):
        want = {}
        if i:
            want["prev"] = order[i - 1]
        if i + 1 < len(order):
            want["next"] = order[i + 1]
        got = by_url[url].rel if url in by_url else "page missing"
        if got != want:
            errors.append(f"{url}: previous/next is {got}, expected {want}")
    index = (root / "notes/index.html").read_text()
    if index.count('class="art"') + index.count("class=art") != 4:
        errors.append("/notes/: expected 4 section drawings")
    grooves = (root / "notes/rhythm/groove-scribe-grooves/index.html").read_text()
    links = sum("/groove/?" in h for h in by_url["/notes/rhythm/groove-scribe-grooves/"].links)
    if not links or grooves.count("art groove") != links:
        errors.append(f"grooves: {grooves.count('art groove')} drawings for {links} grooves")
    guide = sorted(u for u in by_url if re.fullmatch(r"/guide/.+/", u))
    seen, url = [], next((u for u in guide if "prev" not in by_url[u].rel), None)
    while url and url not in seen:
        seen.append(url)
        url = by_url[url].rel.get("next")
    if not guide or sorted(seen) != guide:
        errors.append(f"/guide/: next goes through {seen}, the pages are {guide}")
    for url in guide:
        if url not in by_url["/guide/"].links:
            errors.append(f"/guide/: no link to {url}")
    search = root / "index.json"
    found = {e["url"]: e for e in json.loads(search.read_text())} if search.is_file() else {}
    for url in sorted(set(by_url) - {"/", "/projects/", "/notes/", "/guide/"} ^ set(found)):
        errors.append(f"{url}: search index and pages differ")
    for url, e in found.items():
        if not e["title"] or not e["text"] or "Cymbal Snare Feet" in e["text"]:
            errors.append(f"{url}: bad search entry")
    return len(pages), errors


if __name__ == "__main__":
    here = Path(__file__).resolve().parents[1]
    notes_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else here.parent / "music-notes"
    count, problems = check(Path(sys.argv[1]).resolve(), notes_dir)
    print("\n".join(problems))
    print(f"{count} pages, {len(problems)} problems")
    sys.exit(bool(problems) or not count)
