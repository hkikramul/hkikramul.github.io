#!/usr/bin/env python3
"""Inventory editorial pages and migration gaps without modifying the archive."""
import sys, csv
from pathlib import Path
from html.parser import HTMLParser

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.lang = ""
        self.article = False
        self.visual = False
        self.alternate = set()
        self.links = []
        self.existing_graphics = 0
        self.feed(path.read_text(encoding="utf-8", errors="replace"))
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html": self.lang = a.get("lang", "")
        if tag == "article" or (tag == "main" and set(a.get("class","").split()) & {"article-body","article-page","reading"}): self.article = True
        if tag == "figure" and a.get("data-editorial-visual") and "editorial-visual" in a.get("class","").split(): self.visual = True
        if tag in {"svg","img","figure"}: self.existing_graphics += 1
        if tag == "link" and "alternate" in a.get("rel","").split(): self.alternate.add(a.get("hreflang",""))
        if tag == "a": self.links.append(a.get("href",""))

scopes = sys.argv[1].split(",")
writer = csv.writer(sys.stdout)
writer.writerow(["path","language","paired_file_exists","marked_visual","other_graphics_count","both_hreflang_present","classification"])
for scope in scopes:
    for p in sorted(Path(scope).rglob("*.html")):
        if p.parts[0] in {"docs","assets","scripts",".github"} or p.name in {"index.html","404.html"}: continue
        page = Page(p)
        if page.lang == "en":
            target = p.with_name(p.stem.removesuffix("-en") + ".html")
            pair = p.stem.endswith("-en") and target.is_file()
        elif page.lang == "bn":
            target = p.with_name(p.stem + "-en.html")
            pair = target.is_file()
        else: pair = False
        writer.writerow([p.as_posix(),page.lang,pair,page.visual,page.existing_graphics,{"bn","en"} <= page.alternate,"article candidate" if page.article else "manual classification required"])
