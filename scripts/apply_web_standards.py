#!/usr/bin/env python3
"""Bring East Bengal Renaissance and Bijnan Parishad article pages up to common
newsroom web standards without touching the article text.

Run from the repository root:  python3 scripts/apply_web_standards.py
Safe to run again: every change is skipped when the page already has it.

Per article page it adds, only where missing:
- self canonical, reciprocal bn/en hreflang plus x-default (when both editions exist)
- meta description (first paragraph, trimmed), Open Graph and Twitter card tags,
  with the publication's share card as the default image
- schema.org Article JSON-LD (headline, dates, language, publisher, image)
- a machine-readable <time datetime> around the visible publication date
- a skip link, width/height on local images, a link to the corrections policy
- /assets/article-standards.css (self-hosted Bangla fonts, readable line length)
"""
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://hkikramul.github.io"
PUBS = {
    "east-bengal-renaissance": {"bn": "পূর্ববঙ্গ নবজাগরণ", "en": "East Bengal Renaissance",
                                "card": "/east-bengal-renaissance/share-card.jpg"},
    "bijnan-parishad": {"bn": "পূর্ববঙ্গ বিজ্ঞান পরিষদ", "en": "East Bengal Bijnan Parishad",
                        "card": "/bijnan-parishad/share-card.jpg"},
}
POLICY = {"bn": "/east-bengal-renaissance/editorial-policy.html#corrections",
          "en": "/east-bengal-renaissance/editorial-policy-en.html#corrections"}
POLICY_LABEL = {"bn": "সংশোধন ও সম্পাদকীয় নীতি", "en": "Corrections and editorial policy"}
SKIP_LABEL = {"bn": "মূল লেখায় যান", "en": "Skip to article"}
NOT_ARTICLES = {"index.html", "index-en.html", "en.html", "app-library.html", "offline.html",
                "editor.html", "editor-en.html", "404.html"}
BN_DIGITS = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")
MONTHS = {m: i + 1 for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july", "august",
     "september", "october", "november", "december"])}
MONTHS.update({m: i + 1 for i, m in enumerate(
    ["জানুয়ারি", "ফেব্রুয়ারি", "মার্চ", "এপ্রিল", "মে", "জুন", "জুলাই", "আগস্ট",
     "সেপ্টেম্বর", "অক্টোবর", "নভেম্বর", "ডিসেম্বর"])})
MONTHS.update({"জানুয়ারী": 1, "ফেব্রুয়ারী": 2, "আগষ্ট": 8})
MON = "|".join(sorted(MONTHS, key=len, reverse=True))
D = r"[0-9০-৯]"
DATE_RE = re.compile(r"(?<![0-9০-৯])(?:(%s{1,2})\s+(%s),?\s+(%s{4})|(%s)\s+(%s{1,2}),\s+(%s{4}))" % (D, MON, D, MON, D, D), re.I)
UPDATED_RE = re.compile(r"(হালনাগাদ|সংশোধিত|সংশোধন|আপডেট|updated|revised|corrected|last modified)[^।.|]{0,24}$", re.I)


def attr_escape(s):
    return html.escape(s, quote=True)


def text(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def is_article(s, name):
    if name in NOT_ARTICLES or re.search(r'http-equiv="refresh"', s, re.I) or 'content="noindex' in s:
        return False
    if not re.search(r"<h1[\s>]", s):
        return False
    return bool(re.search(r"<article[\s>]", s) or re.search(
        r'<main[^>]*class="[^"]*(article-body|article-page|reading)', s))


def head_has(s, pattern):
    head = s.split("</head>", 1)[0]
    head = re.sub(r"<!-- standards:head -->.*?<!-- /standards:head -->", "", head, flags=re.S)
    return re.search(pattern, head)


def last(s, pattern):
    found = -1
    for m in re.finditer(pattern, s[-4000:]):
        found = m.start()
    return found


def find_dates(s):
    """Visible dates of 2000 or later near the headline: (start, end, iso, is_update)."""
    h1 = re.search(r"<h1[\s>]", s)
    start = h1.start() if h1 else 0
    window_end = min(len(s), start + 6000)
    out = []
    for m in DATE_RE.finditer(s, start, window_end):
        before = s[:m.start()]
        if before.rfind("<") > before.rfind(">"):
            continue  # inside a tag
        if any(last(before, "<" + t + r"[\s>]") > last(before, "</" + t + ">") for t in ("time", "figure", "figcaption", "blockquote", "cite", "li", "table")):
            continue  # already marked up, or a caption/quote/source date rather than the article's own
        if m.group(1):
            day, mon, year = m.group(1), m.group(2), m.group(3)
        else:
            mon, day, year = m.group(4), m.group(5), m.group(6)
        day, year = int(day.translate(BN_DIGITS)), int(year.translate(BN_DIGITS))
        month = MONTHS.get(mon.lower(), MONTHS.get(mon))
        if not month or year < 2000 or not 1 <= day <= 31:
            continue
        is_update = bool(UPDATED_RE.search(text(before[-160:])))
        out.append((m.start(), m.end(), "%04d-%02d-%02d" % (year, month, day), is_update))
    return out


def first_paragraph(s):
    h1 = re.search(r"<h1[\s>]", s)
    for m in re.finditer(r"<p(?:\s[^>]*)?>(.*?)</p>", s[h1.start() if h1 else 0:], re.S):
        tag = m.group(0)[:120]
        if re.search(r'class="[^"]*(tag|byline|kicker|meta|update|note|credit)', tag):
            continue
        t = text(m.group(1))
        if len(t) >= 80:
            if len(t) > 158:
                t = t[:155].rsplit(" ", 1)[0].rstrip(",;:—–-") + "…"
            return t
    return ""


def process(path):
    rel = path.relative_to(ROOT).as_posix()
    pub_key = rel.split("/", 1)[0]
    pub = PUBS[pub_key]
    s = orig = path.read_text(encoding="utf-8")
    if not is_article(s, path.name) or 'data-build="ebr"' in s:  # built pages already have all of this
        return None
    lang = (re.search(r'<html[^>]*\blang="([a-z]{2})', s) or [None, "bn"])[1]
    if lang != ("en" if path.stem.endswith("-en") else "bn"):
        return None  # language does not match the file-name convention; needs an editor
    url = ORIGIN + "/" + rel
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    if canon and canon.group(1) != url:
        return None  # a duplicate of a page published elsewhere; that page gets the metadata
    # A stray second <html><head> pair (left by an old template merge) is ignored by
    # browsers but hides the page language from validators.
    first_html = re.search(r"<html\b[^>]*>", s)
    if first_html:
        s = s[:first_html.end()] + s[first_html.end():].replace("<html><head>", "", 1)
    site = pub[lang]
    stem = path.stem[:-3] if path.stem.endswith("-en") else path.stem
    bn_path, en_path = path.with_name(stem + ".html"), path.with_name(stem + "-en.html")
    both = bn_path.is_file() and en_path.is_file()
    bn_url = ORIGIN + "/" + bn_path.relative_to(ROOT).as_posix()
    en_url = ORIGIN + "/" + en_path.relative_to(ROOT).as_posix()

    # --- broken hreflang targets (e.g. ?lang=en) are corrected in place
    if both:  # both editions sit side by side: hreflang must point to them
        s = re.sub(r'(<link rel="alternate" hreflang="en" href=")[^"]*(")', r"\g<1>%s\2" % en_url, s)
        s = re.sub(r'(<link rel="alternate" hreflang="bn" href=")[^"]*(")', r"\g<1>%s\2" % bn_url, s)

    title_m = re.search(r"<title>(.*?)</title>", s, re.S)
    h1_m = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
    headline = text(h1_m.group(1)) if h1_m else text(title_m.group(1)) if title_m else ""
    desc_m = re.search(r'<meta name="description" content="([^"]*)"', s)
    desc = html.unescape(desc_m.group(1)) if desc_m else first_paragraph(s)

    # --- dates
    dates = [] if re.search(r"<time[\s>]", s) else find_dates(s)  # pages that already mark dates are left alone
    pub_date = next((d for d in dates if not d[3]), None)
    upd_date = next((d for d in dates if d[3]), None)
    for d in sorted([x for x in (pub_date, upd_date) if x], key=lambda x: -x[0]):
        a, b, iso, is_upd = d
        cls = ' class="updated"' if is_upd else ""
        s = s[:a] + '<time%s datetime="%s">%s</time>' % (cls, iso, s[a:b]) + s[b:]
    times = re.findall(r'<time([^>]*)datetime="(\d{4}-\d{2}-\d{2})', s)
    published = next((t[1] for t in times if "updated" not in t[0]), "")
    modified = next((t[1] for t in times if "updated" in t[0]), "") or published

    # --- managed head block
    s = re.sub(r"<!-- standards:head -->.*?<!-- /standards:head -->\n?", "", s, flags=re.S)
    tags = []
    if not head_has(s, r'rel="canonical"'):
        tags.append('<link rel="canonical" href="%s">' % url)
    if both:
        if not head_has(s, r'rel="alternate" hreflang="bn"'):
            tags.append('<link rel="alternate" hreflang="bn" href="%s">' % bn_url)
        if not head_has(s, r'rel="alternate" hreflang="en"'):
            tags.append('<link rel="alternate" hreflang="en" href="%s">' % en_url)
        if not head_has(s, r'hreflang="x-default"'):
            tags.append('<link rel="alternate" hreflang="x-default" href="%s">' % en_url)
    if desc and not head_has(s, r'name="description"'):
        tags.append('<meta name="description" content="%s">' % attr_escape(desc))
    own_image = head_has(s, r'<meta property="og:image" content="([^"]+)"')
    image = own_image.group(1) if own_image else ORIGIN + pub["card"]
    og = [("og:type", "article"), ("og:title", headline), ("og:description", desc), ("og:url", url),
          ("og:site_name", site), ("og:locale", "bn_BD" if lang == "bn" else "en_GB")]
    if not own_image:
        og += [("og:image", image), ("og:image:width", "1200"), ("og:image:height", "630"), ("og:image:alt", site)]
    if published:
        og.append(("article:published_time", published))
    for prop, val in og:
        if val and not head_has(s, r'property="%s"' % re.escape(prop)):
            tags.append('<meta property="%s" content="%s">' % (prop, attr_escape(val)))
    if not head_has(s, r'name="twitter:card"'):
        tags.append('<meta name="twitter:card" content="summary_large_image">')
    if not head_has(s, r'application/rss\+xml') and (path.parent / "feed.xml").is_file():
        tags.append('<link rel="alternate" type="application/rss+xml" title="%s" href="%s/%s/feed.xml">'
                    % (attr_escape(site), ORIGIN, pub_key))
    if re.search(r'data-editorial-visual="', s) and not head_has(s, r"editorial-visuals\.css"):
        tags.append('<link rel="stylesheet" href="/assets/editorial-visuals.css">')
    if not head_has(s, r"/assets/article-standards\.css"):
        tags.append('<link rel="stylesheet" href="/assets/article-standards.css">')
    if not head_has(s, r'application/ld\+json'):
        org = {"@type": "Organization", "name": site, "url": "%s/%s/" % (ORIGIN, pub_key),
               "logo": {"@type": "ImageObject", "url": "%s/%s/app-icon-512.png" % (ORIGIN, pub_key)}}
        data = {"@context": "https://schema.org", "@type": "Article", "headline": headline[:110],
                "description": desc, "inLanguage": lang, "url": url, "mainEntityOfPage": url,
                "isAccessibleForFree": True, "image": [image], "publisher": org, "author": org}
        if published:
            data["datePublished"] = published
            data["dateModified"] = modified
        if both:
            data["workTranslation" if lang == "bn" else "translationOfWork"] = {
                "@id": en_url if lang == "bn" else bn_url}
        tags.append('<script type="application/ld+json">%s</script>'
                    % json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    if tags:
        s = s.replace("</head>", "<!-- standards:head -->" + "".join(tags) + "<!-- /standards:head -->\n</head>", 1)

    # --- skip link
    body_open = re.search(r"<body[^>]*>", s)
    has_skip = re.search(r'<a[^>]*class="[^"]*skip[^"]*"[^>]*href="#', s) or re.search(
        r'<a[^>]*href="#[^"]*"[^>]*class="[^"]*skip', s)
    if body_open and not has_skip:
        main = re.search(r"<main\b[^>]*>", s)
        target = None
        if main:
            idm = re.search(r'\bid="([^"]+)"', main.group(0))
            if idm:
                target = idm.group(1)
            elif not re.search(r'\bid="main"', s):
                s = s[:main.start()] + main.group(0).replace("<main", '<main id="main"', 1) + s[main.end():]
                target = "main"
        if target:
            body_open = re.search(r"<body[^>]*>", s)
            s = s[:body_open.end()] + '<a class="skip-link" href="#%s">%s</a>' % (target, SKIP_LABEL[lang]) + s[body_open.end():]

    # --- local images: width/height to prevent layout shift
    def size_img(m):
        tag = m.group(0)
        if re.search(r"\swidth=", tag) and re.search(r"\sheight=", tag):
            return tag
        src = re.search(r'\ssrc="([^"]+)"', tag)
        if not src or src.group(1).startswith(("http", "data:")):
            return tag
        p = (ROOT / src.group(1).lstrip("/")) if src.group(1).startswith("/") else (path.parent / src.group(1))
        try:
            if p.suffix.lower() == ".svg":
                svg = p.read_text(encoding="utf-8", errors="ignore")[:2000]
                vb = re.search(r'viewBox="\s*[-\d.]+[\s,]+[-\d.]+[\s,]+([\d.]+)[\s,]+([\d.]+)', svg)
                w, h = (round(float(vb.group(1))), round(float(vb.group(2)))) if vb else (None, None)
            else:
                from PIL import Image
                with Image.open(p) as im:
                    w, h = im.size
        except Exception:
            return tag
        if not w:
            return tag
        tag = re.sub(r'\s(width|height)="[^"]*"', "", tag)
        return tag.replace("<img", '<img width="%d" height="%d"' % (w, h), 1)
    s = re.sub(r"<img\b[^>]*>", size_img, s)

    # --- corrections policy link at the end of the article
    if 'class="standards-note"' not in s:
        note = '<p class="standards-note"><a href="%s">%s</a></p>' % (POLICY[lang], POLICY_LABEL[lang])
        idx = s.rfind("</article>")
        if idx == -1:
            idx = s.rfind("</main>")
        if idx != -1:
            s = s[:idx] + note + s[idx:]

    if s != orig:
        path.write_text(s, encoding="utf-8")
        return rel
    return ""


def main():
    changed = []
    for pub in PUBS:
        for path in sorted((ROOT / pub).glob("*.html")):
            r = process(path)
            if r:
                changed.append(r)
    print("%d article pages updated" % len(changed))
    if "-v" in sys.argv:
        print("\n".join(changed))


if __name__ == "__main__":
    main()
