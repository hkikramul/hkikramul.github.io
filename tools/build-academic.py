#!/usr/bin/env python3
"""Build the academic site (https://hkikramul.github.io/) from Markdown.

    pip install markdown pyyaml
    python3 tools/build-academic.py

Sources (edit these):
    content/academic/<page>.md    index, research, presentations, teaching, statistics
    content/academic/site.json    name, menu, footer, older pages that share the menu

Older pages listed in site.json keep their text; only the header, footer and
page style are replaced. See content/academic/README.md.
"""
import html
import json
import re
import sys
from pathlib import Path

import markdown
import yaml

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "content" / "academic"
SITE = json.loads((SRC / "site.json").read_text(encoding="utf-8"))
ORIGIN = "https://hkikramul.github.io"
VERSION = "20261221"
OUTPUT = {"index": "index.html", "statistics": "statistics/index.html"}  # every other page: <name>.html
STYLE = f'<link rel="stylesheet" href="/academic.css?v={VERSION}">'
# Old links such as /#teaching and links to a folded reading section still open the right place.
OPEN_JS = """<script>(function(){function go(){var id=decodeURIComponent(location.hash.slice(1)),e=id&&document.getElementById(id);
if(!e)return;for(var d=e.closest('details');d;d=d.parentElement&&d.parentElement.closest('details'))d.open=true;e.scrollIntoView()}
addEventListener('hashchange',go);go()})()</script>"""
PERSON = {"@context": "https://schema.org", "@type": "Person", "name": "Md. Ikramul Haq Khan", "honorificSuffix": "GStat",
          "url": ORIGIN + "/", "jobTitle": "Statistician and graduate teaching assistant",
          "affiliation": {"@type": "CollegeOrUniversity", "name": "University of Nevada, Las Vegas"},
          "knowsAbout": ["Statistics", "Biostatistics", "Statistical methodology", "Science communication"],
          "sameAs": ["https://www.linkedin.com/in/md-ikramul-h-khan-ms-gstat-94a182268", "https://github.com/hkikramul"]}
esc = lambda s: html.escape(str(s), quote=True)


def languages(name, page):
    """Link to the other language of an older page, when it has one."""
    twin = name[:-8] + ".html" if name.endswith("-en.html") else name[:-5] + "-en.html"
    here_bn = bool(re.search(r'<html[^>]*lang="bn"', page))
    if (ROOT / twin).is_file():
        return [("বাংলা", "/" + twin, "bn")] if name.endswith("-en.html") else [("English", "/" + twin, "en")]
    if here_bn and "data-translation=" in page:
        return [("English", "?lang=en", "en"), ("বাংলা", "?lang=bn", "bn")]
    return []


def bar(current, other=()):
    links = "".join(f'<a href="{esc(u)}"{" aria-current=page" if u == current else ""}>{esc(n)}</a>' for n, u in SITE["menu"])
    home = " aria-current=page" if current == "/" else ""
    switch = "".join(f'<a href="{esc(u)}" lang="{l}" hreflang="{l}">{n}</a>' for n, u, l in other)
    switch = f'<div class="ac-in ac-lang" data-no-translate>{switch}</div>' if switch else ""
    return (f'<!--ac:bar--><div class="ac-bar" role="banner"><div class="ac-in"><a class="ac-name" href="/"{home}>{esc(SITE["name"])}</a>'
            f'<div class="ac-nav" role="navigation" aria-label="Main menu">{links}</div></div>{switch}</div><!--/ac:bar-->')


def foot():
    links = "".join(f'<a href="{esc(u)}">{esc(n)}</a>' for n, u in SITE["footer"])
    return (f'<!--ac:foot--><div class="ac-foot" role="contentinfo"><div class="ac-in"><p>{esc(SITE["note"])}</p>'
            f'<p class="ac-links">{links}</p></div></div><!--/ac:foot-->')


def save(path, text):
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return 0
    path.write_text(text, encoding="utf-8")
    print("wrote", path.relative_to(ROOT))
    return 1


def build_page(source):
    m = re.match(r"---\n(.*?)\n---\n(.*)", source.read_text(encoding="utf-8"), re.S)
    if not m:
        sys.exit(f"{source.relative_to(ROOT)}: the file must start with a --- block holding title, summary and nav")
    meta, text = yaml.safe_load(m[1]), m[2]
    for need in ("title", "summary", "nav"):
        if not meta.get(need):
            sys.exit(f"{source.relative_to(ROOT)}: '{need}' is missing")
    out = OUTPUT.get(source.stem, f"{source.stem}.html")
    path = "/" + out.removesuffix("index.html")
    current = "/" + meta["nav"].lstrip("/")
    home = path == "/"
    body = markdown.Markdown(extensions=["extra", "sane_lists"]).convert(text).replace("<table>", '<div class="ac-table"><table>').replace("</table>", "</table></div>")
    parts = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', markdown.Markdown(extensions=["extra", "sane_lists", "toc"]).convert(text))
    if meta.get("contents"):  # a line of links to the sections of a long page
        links = "".join(f'<a href="#{i}">{t}</a>' for i, t in parts)
        body = f'<nav class="ac-jump" aria-label="On this page">{links}</nav>{body}'
        for i, t in parts:
            body = body.replace(f"<h2>{t}</h2>", f'<h2 id="{i}">{t}</h2>')
    full = f'{meta["title"]} | Statistics and research' if home else f'{meta["title"]} | {SITE["name"]}'
    data = f'<script type="application/ld+json">{json.dumps(PERSON)}</script>' if home else ""
    page = f"""<!doctype html>
<html lang="en" data-build="academic"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(full)}</title><meta name="description" content="{esc(meta["summary"])}">
<link rel="canonical" href="{ORIGIN}{path}">
<meta property="og:type" content="{"profile" if home else "website"}"><meta property="og:title" content="{esc(full)}"><meta property="og:description" content="{esc(meta["summary"])}"><meta property="og:url" content="{ORIGIN}{path}"><meta name="twitter:card" content="summary">
{data}{STYLE}</head>
<body class="ac"><a class="ac-skip" href="#main">Skip to content</a>
{bar(current)}
<main id="main" class="ac-in ac-text{" ac-home" if home else ""}"><h1>{esc(meta["title"])}</h1>
{body}
</main>
{foot()}
{"" if home else OPEN_JS}</body></html>
"""
    return save(ROOT / out, page)


def restyle(name, current):
    """Give an older page the shared header, footer and style. The text inside <main> is not touched."""
    path = ROOT / name
    s = path.read_text(encoding="utf-8")
    if "<!--ac:bar-->" in s:
        s = re.sub(r"<!--ac:bar-->.*?<!--/ac:bar-->", lambda _: bar(current, languages(name, s)), s, flags=re.S)
        s = re.sub(r"<!--ac:foot-->.*?<!--/ac:foot-->", lambda _: foot(), s, flags=re.S)
    else:
        a, b = s.index("<main"), s.rindex("</main>")
        head, main_, tail = s[:a], s[a:b], s[b:]
        head = re.sub(r"<header\b.*?</header>", "", head, count=1, flags=re.S)
        tail = re.sub(r"<footer\b.*?</footer>", "", tail, count=1, flags=re.S)
        # The evening dark mode and the reading toolbar gave each page a second look.
        head, tail = (re.sub(r'<link [^>]*href="/assets/(?:reading-shade|site-tools)\.css[^>]*>'
                             r'|<script [^>]*src="/assets/(?:reading-shade|site-tools)\.js[^>]*></script>', "", x) for x in (head, tail))
        spot = re.search(r"<body\b[^>]*>(\s*<a class=\"skip[^>]*>.*?</a>)?", head, re.S)
        head = head[:spot.end()] + bar(current, languages(name, s)) + head[spot.end():]
        s = head + main_ + tail.replace("</body>", foot() + "</body>", 1)
        s = re.sub(r"<body\b([^>]*)>", lambda m: "<body" + (re.sub(r'class="', 'class="ac-old ', m[1], count=1) if "class=" in m[1] else m[1] + ' class="ac-old"') + ">", s, count=1)
    s = re.sub(r'<link rel="stylesheet" href="/academic\.css[^"]*">', "", s).replace("</head>", STYLE + "</head>", 1)
    return save(path, s)


def main():
    n = sum(build_page(p) for p in sorted(SRC.glob("*.md")) if p.stem != "README")
    n += sum(restyle(name, current) for name, current in SITE["older_pages"].items())
    print(f"{n} page(s) written")


if __name__ == "__main__":
    main()
