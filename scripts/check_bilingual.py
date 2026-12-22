#!/usr/bin/env python3
"""Validate paired Bangla/English editions of changed editorial HTML files."""
import os
import json
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path.cwd()
SCOPES = sys.argv[1].split(",")
BASE, HEAD = sys.argv[2:4]

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.lang = ""
        self.canonical = ""
        self.alternate = {}
        self.links = []
        self.article = False
        self.visual = False
        self.visual_css = False
        self.feed(path.read_text(encoding="utf-8"))
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang", "")
        elif tag == "article":
            self.article = True
        elif tag == "main" and (set(a.get("class", "").split()) & {"article-body", "article-page", "reading"}):
            self.article = True
        elif tag == "figure" and "editorial-visual" in a.get("class", "").split() and a.get("data-editorial-visual"):
            self.visual = True
        elif tag == "a":
            self.links.append(a.get("href", ""))
        elif tag == "link":
            rel = a.get("rel", "").split()
            if "stylesheet" in rel and a.get("href", "").split("?")[0].endswith("/editorial-visuals.css"):
                self.visual_css = True
            if "canonical" in rel:
                self.canonical = a.get("href", "")
            if "alternate" in rel and a.get("hreflang"):
                self.alternate[a["hreflang"]] = a.get("href", "")

def scoped(p):
    # Frozen archival copies retain their original canonical URLs and language editions.
    # They are not new editorial publications. Original article checks remain unchanged.
    return not p.startswith(("docs/", "assets/", "scripts/", ".github/", "east-bengal-renaissance/archive/")) and any(s == "." or p.startswith(s.rstrip("/") + "/") for s in SCOPES)

def points_to(href, page, target):
    if not href:
        return False
    u = urlsplit(href)
    if not u.path:
        return False
    path = unquote(u.path)
    if u.netloc:
        return path.rstrip("/") == "/" + target.as_posix()
    candidate = Path(path.lstrip("/")) if path.startswith("/") else page.parent / path
    return Path(os.path.normpath(candidate)) == target

if not BASE or set(BASE) == {"0"}:
    # Initial push: inspect the files in the tip commit rather than the legacy archive.
    changed = subprocess.check_output(["git","diff-tree","--root","--no-commit-id","--name-only","-r",HEAD], text=True).splitlines()
else:
    changed = subprocess.check_output(["git","diff","--name-only","--diff-filter=AMR",BASE,HEAD], text=True).splitlines()

pairs = set()
for filename in changed:
    p = Path(filename)
    if not scoped(filename) or p.suffix != ".html" or p.name in {"index.html","404.html"} or not p.is_file():
        continue
    if not Page(p).article:
        continue
    stem = p.stem.removesuffix("-en")
    pairs.add(p.parent / stem)

def existed(path):
    if not BASE or set(BASE) == {"0"}:
        return False
    return subprocess.run(["git","cat-file","-e",f"{BASE}:{path.as_posix()}"], capture_output=True).returncode == 0

def base_lang(path):
    html = subprocess.run(["git","show",f"{BASE}:{path.as_posix()}"], capture_output=True, text=True).stdout
    m = re.search(r'<html\b[^>]*\blang=["\']([^"\']+)', html, re.I)
    return m.group(1) if m else ""

def legacy_single(missing, present):
    # An archive page that existed with one edition before this change may be edited
    # (for example to correct or remove a graphic) without fabricating a translation.
    return existed(present) and not existed(missing)

errors = []
for stem in sorted(pairs):
    bn = stem.with_name(stem.name + ".html")
    en = stem.with_name(stem.name + "-en.html")
    optional_ebr = stem.parent == Path("east-bengal-renaissance") and bn.is_file() and not en.is_file()
    single = optional_ebr or (not bn.is_file() and legacy_single(bn, en)) or (not en.is_file() and legacy_single(en, bn))
    for path, lang, other in [(bn,"bn",en),(en,"en",bn)]:
        if not path.is_file():
            if optional_ebr and lang == "en":
                print(f"Note: optional English edition not supplied: {path}")
            elif legacy_single(path, other):
                print(f"Note: legacy single-edition page, {lang} edition not required: {path}")
            else:
                errors.append(f"Missing {lang} edition: {path}")
            continue
        page = Page(path)
        if page.visual != Page(other).visual if other.is_file() else False:
            errors.append(f"{path}: editions differ on whether they carry an editorial visual")
        if page.visual and not page.visual_css:
            errors.append(f"{path}: missing editorial visual stylesheet")
        if page.lang != lang and not (existed(path) and base_lang(path) == page.lang):
            # A legacy page whose language already differed from its file name before this
            # change (for example a design-only edit) is not a new error; renaming it would break its URL.
            errors.append(f"{path}: expected html lang={lang}")
        if not points_to(page.canonical, path, path):
            errors.append(f"{path}: missing or incorrect self canonical")
        if single:
            continue
        for code, target in [("bn",bn),("en",en)]:
            if not points_to(page.alternate.get(code,""), path, target):
                errors.append(f"{path}: missing or incorrect hreflang={code}")
        if not any(points_to(href,path,other) for href in page.links):
            errors.append(f"{path}: missing reciprocal edition link to {other}")
# Verify every consolidated archive entry resolves to an existing preserved file.
manifest = ROOT / "east-bengal-renaissance" / "archive" / "manifest.json"
if manifest.exists():
    seen = set()
    for row in json.loads(manifest.read_text(encoding="utf-8")):
        u = urlsplit(row["url"])
        rel = unquote(u.path).lstrip("/")
        if u.netloc != "hkikramul.github.io" or not rel.startswith("east-bengal-renaissance/archive/") or ".." in Path(rel).parts or not (ROOT / rel).is_file():
            errors.append(f"Invalid archived article destination: {row['url']}")
        if row["url"] in seen or not row.get("original_url") or not row.get("title"):
            errors.append(f"Incomplete or duplicate archive record: {row['url']}")
        seen.add(row["url"])
    print(f"Archive integrity: checked {len(seen)} preserved entries (no new translation implied).")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"Bilingual structure verified for {len(pairs)} changed article pair(s). Visual accuracy, translation quality and index links still require editorial review.")
