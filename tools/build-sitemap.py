#!/usr/bin/env python3
"""Build sitemap.xml and robots.txt for hkikramul.github.io.

Run from the repository root after publishing, moving or retiring pages:
    python3 tools/build-sitemap.py
Leaves out forwarding pages (meta refresh), noindex pages, admin and verification files.
"""
import re
from pathlib import Path
from xml.sax.saxutils import escape
ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://hkikramul.github.io"
SKIP_DIRS = {".git", "admin", "docs", "tools", "scripts", "source", "node_modules", "archive"}
urls = []
for f in sorted(ROOT.rglob("*.html")):
    rel = f.relative_to(ROOT)
    if SKIP_DIRS & set(rel.parts) or rel.name.startswith("google") or rel.name in {"offline.html", "404.html"}:
        continue
    s = f.read_text(encoding="utf-8", errors="ignore")
    if re.search(r'http-equiv="refresh"', s, re.I) or re.search(r'name="robots" content="[^"]*noindex', s):
        continue
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    url = canon.group(1) if canon and canon.group(1).startswith(ORIGIN) else ORIGIN + "/" + rel.as_posix().replace("index.html", "")
    d = re.search(r'<time datetime="(\d{4}-\d{2}-\d{2})', s)
    urls.append((url, d.group(1) if d else ""))
seen = set(); lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u, d in urls:
    if u in seen: continue
    seen.add(u)
    lines.append("  <url><loc>%s</loc>%s</url>" % (escape(u), "<lastmod>%s</lastmod>" % d if d else ""))
lines.append("</urlset>")
(ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")
(ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nDisallow: /admin/\nDisallow: /bijnan-parishad/admin/\n\nSitemap: %s/sitemap.xml\n" % ORIGIN, encoding="utf-8")
print(len(seen), "URLs in sitemap.xml")
