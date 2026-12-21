#!/usr/bin/env python3
"""Attach the network design layer to East Bengal Renaissance and Bijnan Parishad pages.

Idempotent. For every HTML page of the two publications (not admin, not the
Probash Watch app, not forwarding pages) it
  * marks <html> with data-site="ebr" or data-site="bp", and
  * links /assets/design/network.css as the last stylesheet in <head>.
Content is never touched. Run again after adding pages:  python3 scripts/apply_design_system.py
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
VERSION = "20261222"
SITES = {"east-bengal-renaissance": "ebr", "bijnan-parishad": "bp"}
SKIP_PARTS = {"admin", "probash-watch"}
LINK_RE = re.compile(r'<link rel="stylesheet" href="/assets/design/network\.css[^"]*">')


def is_forwarding(html: str) -> bool:
    return bool(re.search(r'http-equiv=["\']refresh', html, re.I))


def apply(path: pathlib.Path, site: str) -> bool:
    html = path.read_text(encoding="utf-8")
    # Pages built by tools/build-ebr.py carry their own complete stylesheet.
    if is_forwarding(html) or "</head>" not in html or 'data-build="ebr"' in html:
        return False
    original = html
    link = f'<link rel="stylesheet" href="/assets/design/network.css?v={VERSION}">'
    html = LINK_RE.sub("", html)
    html = html.replace("</head>", link + "</head>", 1)
    m = re.search(r"<html\b[^>]*>", html, re.I)
    if m and "data-site=" not in m.group(0):
        tag = m.group(0)[:-1] + f' data-site="{site}">'
        html = html[: m.start()] + tag + html[m.end():]
    if html != original:
        path.write_text(html, encoding="utf-8")
        return True
    return False


def main() -> int:
    changed = 0
    for folder, site in SITES.items():
        for path in sorted((ROOT / folder).rglob("*.html")):
            if SKIP_PARTS & set(path.relative_to(ROOT / folder).parts):
                continue
            changed += apply(path, site)
    print(f"design layer applied to {changed} page(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
