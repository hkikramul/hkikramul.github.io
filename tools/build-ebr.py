#!/usr/bin/env python3
"""Build the East Bengal Renaissance site: home, archive, topics, search, articles.

    pip install markdown pyyaml
    python3 tools/build-ebr.py           # build
    python3 tools/build-ebr.py --check   # validate the sources only, write nothing

Sources (edit these):
    content/ebr/bn/<slug>.md, content/ebr/en/<slug>.md   one article, two editions
    content/ebr/pages/{bn,en}/<slug>.md                  standing pages
    content/ebr/site.json                                names, menu, footer, topics
    content/ebr/legacy-articles.json                     topic and date of older HTML articles

Output goes to east-bengal-renaissance/. Older HTML articles keep their address and
text; update their shared bar/footer explicitly with --restyle-legacy. See content/ebr/README.md.
"""
import datetime as dt
import html
import json
import re
import subprocess
import sys
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import markdown
import yaml
from ebr_visuals import expand_visuals
from ebr_assets import asset_url, visual_assets
from markdown.extensions import Extension
from markdown.inlinepatterns import InlineProcessor
from markdown.util import AtomicString
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "content" / "ebr"
SITE = json.loads((SRC / "site.json").read_text(encoding="utf-8"))
OUT = ROOT / SITE["base"].strip("/")
ORIGIN, BASE = SITE["origin"], SITE["base"]
CATS = SITE["categories"]
LANGS = ("bn", "en")
VERSION = "20261224-v3"
CARD = BASE + "share-card.jpg"
DHAKA = ZoneInfo("Asia/Dhaka")
BN_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
MONTHS = {
    "bn": "জানুয়ারি ফেব্রুয়ারি মার্চ এপ্রিল মে জুন জুলাই আগস্ট সেপ্টেম্বর অক্টোবর নভেম্বর ডিসেম্বর".split(),
    "en": "January February March April May June July August September October November December".split(),
}
T = {
    "bn": dict(skip="মূল অংশে যান", menu="প্রধান মেনু", other="English", older="পুরনো লেখা →", newer="← নতুন লেখা",
               page="পৃষ্ঠা {} / {}", archive="আর্কাইভ", archive_d="সব লেখা, বছর ও মাস ধরে।", topics="বিষয়",
               topics_d="বিষয় ধরে সব লেখা।", undated="প্রকাশের তারিখ লেখা নেই", search="সার্চ",
               search_d="শিরোনাম ও সারাংশে খুঁজুন।", ph="কী খুঁজছেন?", none="কিছু পাওয়া যায়নি। অন্য শব্দে খুঁজে দেখুন।",
               found="টি লেখা", nojs="সার্চের জন্য জাভাস্ক্রিপ্ট দরকার।", related="সম্পর্কিত", share="শেয়ার করুন",
               copy="লিংক কপি করুন", copied="কপি হয়েছে", updated="হালনাগাদ", count="{}টি লেখা",
               corr="ভুল চোখে পড়লে জানান: সংশোধন ও সম্পাদকীয় নীতি", next="পরের লেখা", prev="আগের লেখা",
               foot="তথ্যসূত্র", desk="সম্পাদকীয় ডেস্ক", start="শুরু করুন এখান থেকে", latest="নতুন লেখা", all="সব {}টি লেখা →", first="প্রথম প্রকাশ"),
    "en": dict(skip="Skip to content", menu="Main menu", other="বাংলা", older="Older posts →", newer="← Newer posts",
               page="Page {} / {}", archive="Archive", archive_d="Everything published, by year and month.", topics="Topics",
               topics_d="Everything published, by topic.", undated="No publication date recorded", search="Search",
               search_d="Search titles and summaries.", ph="What are you looking for?", none="Nothing found. Try another word.",
               found=" articles", nojs="Search needs JavaScript.", related="Related", share="Share",
               copy="Copy link", copied="Copied", updated="Updated", count="{} articles",
               corr="Seen a mistake? Corrections and editorial policy", next="Next", prev="Previous",
               foot="Sources", desk="Editorial desk", start="Start here", latest="Latest", all="All {} articles →", first="First published in"),
}
OLD_HOME_ANCHORS = ["grassroots", "research", "mindful-living", "programmes", "historical-archives", "critiques-audits",
                    "knowledge-technology", "data-trackers", "publications", "approach", "1971", "labour"]
OLD_ARCHIVE_ANCHORS = {"science": "science", "news": "news", "personal": "society"}
HOME_HIDDEN = set(SITE.get("not_on_home", []))

esc = lambda s: html.escape(str(s), quote=True)
num = lambda n, lang: str(n).translate(BN_DIGITS) if lang == "bn" else str(n)
suffix = lambda lang: "-en" if lang == "en" else ""
other = lambda lang: "en" if lang == "bn" else "bn"


def on_home(item):
    """Archive-only articles and hidden topics stay in the archive and search, off the home list."""
    if any(item[l]["url"] in SITE.get("start_here", []) for l in LANGS if l in item):
        return False  # already at the top of the home page
    return not item.get("archive_only") and item["category"] not in HOME_HIDDEN


def nice_date(iso, lang):
    d = dt.date.fromisoformat(iso)
    return f"{num(d.day, lang)} {MONTHS[lang][d.month - 1]}{',' if lang == 'bn' else ''} {num(d.year, lang)}"


def parse_instant(value):
    """A recorded instant needs an offset; never guess a missing time zone."""
    moment = dt.datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    if moment.tzinfo is None or moment.utcoffset() is None:
        raise ValueError("timestamp needs an explicit UTC offset")
    return moment


def sort_key(item):
    # Date-only entries have no defensible time within the day.
    return (item.get("date") or "", parse_instant(item["published_at"]).timestamp() if item.get("published_at") else float("-inf"))


def local_time_label(moment, lang, zone_label):
    clock = f"{moment.hour:02d}:{moment.minute:02d}"
    return f"{nice_date(moment.date().isoformat(), lang)}, {num(clock, lang)} {zone_label}"


def bd_time_label(moment, lang):
    label = "বাংলাদেশ সময় (UTC+০৬:০০)" if lang == "bn" else "Bangladesh time (UTC+06:00)"
    return local_time_label(moment.astimezone(DHAKA), lang, label)


def publication_label(item, lang):
    if item.get("published_at"):
        return bd_time_label(parse_instant(item["published_at"]), lang)
    return nice_date(item["date"], lang) if item.get("date") else ""


def publication_time(item, lang):
    value = item.get("published_at") or item.get("date")
    return f'<time datetime="{esc(value)}">{esc(publication_label(item, lang))}</time>' if value else ""


def writing_note(item, lang):
    p = item[lang]
    if not p.get("written_at"):
        return ""
    local = parse_instant(p["written_at"]).astimezone(ZoneInfo(p["writing_timezone"]))
    dhaka = local.astimezone(DHAKA)
    offset = local.strftime("%z")
    zone_label = f"{local.tzname()} (UTC{offset[:3]}:{offset[3:]})"
    if lang == "bn":
        zone_label = num(zone_label, lang)
    place = (esc(p["writing_location"]) + " · ") if p.get("writing_location") else ""
    label = "লেখা সম্পন্ন: " if lang == "bn" else "Writing completed: "
    local_text = f'<time datetime="{esc(local.isoformat())}">{esc(local_time_label(local, lang, zone_label))}</time>'
    bd_text = f'<time datetime="{esc(dhaka.isoformat())}">{esc(bd_time_label(dhaka, lang))}</time>'
    times = bd_text if p["writing_timezone"] == "Asia/Dhaka" else f"{local_text} · {bd_text}"
    return f'<div class="ebr-meta">{label}{place}{times}</div>'


def clean_title(t):
    names = "|".join(re.escape(SITE[l]["name"]) for l in LANGS) + "|পূর্ববঙ্গ বিজ্ঞান পরিষদ|East Bengal Bijnan Parishad|The Commons Wire|দ্য কমনস ওয়্যার|Md Ikramul Haq Khan"
    return re.sub(rf"\s+[|·]\s+(?:{names}).*$", "", t).strip()


def clip(s, n=230):
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0].rstrip(",;:—–- ") + "…"


# ---------- reading the sources ----------
def read_md(path):
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"---\s*\n(.*?)\n---\s*\n?(.*)", raw, re.S)
    if not m:
        raise ValueError(f"{path}: the file must start with a --- block holding title, date and category")
    meta = yaml.safe_load(m[1]) or {}
    return {k: v for k, v in meta.items() if v not in (None, "")}, m[2]


# Protect TeX before Markdown escapes, emphasis and smart punctuation.
class MathInlineProcessor(InlineProcessor):
    def __init__(self, pattern, display=False):
        super().__init__(pattern)
        self.display = display

    def handleMatch(self, m, data):
        tex = m.group(1).strip()
        if not tex:
            return None, None, None
        node = ET.Element("span", {"class": "ebr-math" + (" ebr-math-display" if self.display else ""),
                                   "data-ebr-math": tex})
        if self.display:
            node.set("data-ebr-display", "true")
            node.set("tabindex", "0")
        node.text = AtomicString(tex)
        return node, m.start(0), m.end(0)


class EBRMathExtension(Extension):
    def extendMarkdown(self, md):
        # Backtick code has priority 190, escape processing 180.
        md.inlinePatterns.register(MathInlineProcessor(r"(?<!\\)\\\((.+?)\\\)"), "ebr_math_inline", 185)
        md.inlinePatterns.register(MathInlineProcessor(r"(?s)(?<!\\)\\\[(.+?)\\\]", True), "ebr_math_display", 184)
        md.inlinePatterns.register(MathInlineProcessor(r"(?s)(?<!\$)\$\$(.+?)\$\$(?!\$)", True), "ebr_math_dollars", 183)


def render_md(text, lang):
    md = markdown.Markdown(extensions=["extra", "sane_lists", "smarty", EBRMathExtension()],
                           extension_configs={"smarty": {"smart_dashes": False}})
    body = md.convert(text)
    return body.replace('<div class="footnote">\n<hr />', f'<section class="footnote sources" id="sources"><h2>{T[lang]["foot"]}</h2>') \
               .replace("</ol>\n</div>", "</ol>\n</section>") if 'class="footnote"' in body else body


def load_posts(only=None):
    posts, errors, waiting = [], [], []
    slugs = {lang: {p.stem: p for p in (SRC / lang).glob("*.md") if not p.name.startswith("_")} for lang in LANGS}
    for slug in sorted((set(slugs["bn"]) | set(slugs["en"])) if only is None else only):
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug) or slug.endswith("-en"):
            errors.append(f"{slug}: use only small English letters, digits and hyphens in the file name, without -en")
            continue
        item = {"slug": slug, "md": True}
        for lang in LANGS:
            if slug not in slugs[lang]:
                continue
            path = slugs[lang][slug]
            try:
                meta, body = read_md(path)
            except (ValueError, yaml.YAMLError) as e:
                errors.append(str(e))
                continue
            for need in ("title", "date", "category", "summary"):
                if need not in meta:
                    errors.append(f"{path.relative_to(ROOT)}: '{need}' is missing")
            try:
                meta["date"] = dt.date.fromisoformat(str(meta.get("date", ""))[:10]).isoformat()
            except ValueError:
                errors.append(f"{path.relative_to(ROOT)}: write the date as 2026-12-31")
            try:
                if meta.get("published_at"):
                    published = parse_instant(meta["published_at"]).astimezone(DHAKA)
                    if meta.get("date") != published.date().isoformat():
                        raise ValueError("date must match the Bangladesh calendar date of published_at")
                    meta["published_at"] = published.isoformat()
                if meta.get("written_at"):
                    if not meta.get("writing_timezone"):
                        raise ValueError("written_at requires an IANA writing_timezone")
                    written = parse_instant(meta["written_at"])
                    zone = ZoneInfo(str(meta["writing_timezone"]))
                    meta["written_at"] = written.astimezone(zone).isoformat()
                    if meta.get("published_at") and written > parse_instant(meta["published_at"]):
                        raise ValueError("written_at cannot be after published_at")
                elif meta.get("writing_timezone") or meta.get("writing_location"):
                    raise ValueError("writing_timezone/location require a recorded written_at")
            except (ValueError, TypeError, ZoneInfoNotFoundError) as e:
                errors.append(f"{path.relative_to(ROOT)}: invalid publication/writing time: {e}")
            if meta.get("category") is not None and str(meta["category"]) not in CATS:
                errors.append(f"{path.relative_to(ROOT)}: category must be one of {', '.join(CATS)}")
            meta["category"] = str(meta.get("category"))
            try:
                body, visuals = expand_visuals(body, lang)
            except ValueError as e:
                errors.append(f"{path.relative_to(ROOT)}: {e}")
                continue
            item[lang] = {**meta, "visuals": visuals, "body": body, "url": f"{slug}{suffix(lang)}.html"}
        # Bangla is the primary edition; an English translation is optional.
        if "bn" not in item or item["bn"].get("draft"):
            waiting.append(f"{slug}: waiting for approved Bangla edition")
            continue
        if item.get("en", {}).get("draft"):
            item.pop("en")
        if "en" in item:
            if item["bn"].get("date") != item["en"].get("date") or item["bn"]["category"] != item["en"]["category"]:
                errors.append(f"{slug}: date and category must be the same in both editions")
            for field in ("published_at", "written_at", "writing_timezone"):
                if item["bn"].get(field) != item["en"].get(field):
                    errors.append(f"{slug}: {field} must match in both editions")
            if bool(item["bn"].get("writing_location")) != bool(item["en"].get("writing_location")):
                errors.append(f"{slug}: writing_location must be supplied in both editions or neither")
            if item["bn"]["visuals"] != item["en"]["visuals"]:
                errors.append(f"{slug}: compact visual types, row counts and bar values must match in both editions")
        item["date"], item["category"] = item["bn"].get("date"), item["bn"]["category"]
        if item["bn"].get("published_at"):
            item["published_at"] = item["bn"]["published_at"]
        posts.append(item)
    return posts, errors, waiting


def page_meta(path):
    s = path.read_text(encoding="utf-8")
    def meta(key):
        m = re.search(rf'<meta (?:name|property)="{key}" content="([^"]*)"', s)
        return html.unescape(m[1]) if m else ""
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    return {"title": clean_title(meta("og:title") or html.unescape(t[1] if t else path.stem)),
            "summary": meta("description") or meta("og:description")}


def load_legacy(taken):
    items, errors = [], []
    for row in json.loads((SRC / "legacy-articles.json").read_text(encoding="utf-8")):
        if any(row.get(l) in taken for l in LANGS):
            continue  # the article has moved to Markdown
        item = {"category": row["category"], "date": row.get("date"), "md": False,
                "archive_only": row.get("archive_only", False)}
        if row["category"] not in CATS:
            errors.append(f"legacy-articles.json: unknown category {row['category']}")
        for lang in LANGS:
            if lang in row:
                path = OUT / row[lang]
                if not path.is_file():
                    errors.append(f"legacy-articles.json: {row[lang]} does not exist")
                    continue
                item[lang] = {**page_meta(path), "url": row[lang]}
        items.append(item)
    return items, errors


# ---------- shared page parts ----------
def href(target):
    if re.match(r"(https?:|mailto:|/|#)", target):
        return target
    return BASE + target.removeprefix("./")


def bar(lang, alt, current=""):
    c, t = SITE[lang], T[lang]
    links = "".join(f'<a href="{href(u)}"{" aria-current=page" if u == current else ""}>{esc(n)}</a>' for n, u in c["nav"])
    home = href(c["nav"][0][1])
    switch = f'<a class="ebr-lang" href="{href(alt)}" lang="{other(lang)}" hreflang="{other(lang)}">{t["other"]}</a>' if alt else ""
    return (f'<!--ebr:bar--><div class="ebr-bar" role="banner"><div class="ebr-in"><a class="ebr-name" href="{home}">{esc(c["name"])}</a>'
            f'<div class="ebr-tag">{esc(c["tagline"])}</div>'
            f'<div class="ebr-nav" role="navigation" aria-label="{t["menu"]}">{links}{switch}</div></div></div><!--/ebr:bar-->')


def contents(page):
    """The script that adds a contents list, for long articles with several sections and no list of their own."""
    body = re.sub(r"<!--ebr:(bar|foot)-->.*?<!--/ebr:\1-->|<(script|style|svg)\b.*?</\2>", " ", page[max(page.find("<body"), 0):], flags=re.S)
    has_own = re.search(r'class="[^"]*\b(toc|contents|ebr-toc|reading-jumps)\b', body)
    long = len(re.sub(r"<[^>]+>", " ", body).split()) >= 1500 and len(re.findall(r"<h2\b", body)) >= 4
    return f'<script defer src="{BASE}contents.js?v={VERSION}"></script>' if long and not has_own else ""


def foot(lang, related="", extra=""):
    c = SITE[lang]
    links = "".join(f'<a href="{href(u)}">{esc(n)}</a>' for n, u in c["footer"])
    return (f'<!--ebr:foot--><div class="ebr-foot" role="contentinfo"><div class="ebr-in">{related}<div class="ebr-copy">© '
            f'{num(2026, lang)} {esc(c["name"])}</div><div class="ebr-links">{links}</div></div></div>{extra}<!--/ebr:foot-->')


def shell(lang, *, title, desc, path, main, alt=None, current="", kind="website", head="", script="", robots=""):
    visual_head = visual_assets(ROOT, main)
    if 'data-ebr-math=' in main:
        head = (head or f'<meta property="og:image" content="{ORIGIN}{CARD}">') + '<link rel="stylesheet" href="/assets/vendor/katex/katex.min.css"><link rel="stylesheet" href="/assets/ebr-math.css?v=1"><script defer src="/assets/vendor/katex/katex.min.js"></script><script defer src="/assets/vendor/katex/contrib/auto-render.min.js"></script><script defer src="/assets/ebr-math.js?v=1"></script>'
    url = ORIGIN + BASE + path
    names = SITE[lang]["name"]
    full = title if title.startswith(names) else f"{title} | {names}"
    alts = ""
    if alt is not None:
        pair = {lang: url, other(lang): ORIGIN + BASE + alt}
        alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{esc(pair[l])}">' for l in LANGS) + \
               f'<link rel="alternate" hreflang="x-default" href="{esc(pair["bn"])}">'
    return f"""<!doctype html>
<html lang="{lang}" data-build="ebr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(full)}</title><meta name="description" content="{esc(clip(desc, 300))}">{robots}
<link rel="canonical" href="{esc(url)}">{alts}
<meta property="og:type" content="{kind}"><meta property="og:site_name" content="{esc(names)}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(clip(desc, 300))}"><meta property="og:url" content="{esc(url)}"><meta property="og:locale" content="{'bn_BD' if lang == 'bn' else 'en_US'}">
{head or f'<meta property="og:image" content="{ORIGIN}{CARD}">'}<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{asset_url(ROOT, BASE.strip("/") + "/site.css")}">{visual_head}<link rel="alternate" type="application/rss+xml" title="RSS" href="{BASE}feed.xml"><link rel="manifest" href="{BASE}manifest.webmanifest"><link rel="icon" href="{BASE}app-icon-192.png"><link rel="apple-touch-icon" href="{BASE}app-icon-192.png"></head>
<body class="ebr"><a class="ebr-skip" href="#main">{T[lang]['skip']}</a>
{bar(lang, alt, current)}
{main}
{foot(lang)}
{script}</body></html>
"""


def line(item, lang):
    """date · topic"""
    cat = f'<a href="{href(topic_path(item["category"], lang))}">{esc(CATS[item["category"]][LANGS.index(lang)])}</a>'
    when = publication_time(item, lang)
    when = (when + " · ") if when else ""
    return f'<div class="ebr-meta">{when}{cat}</div>'


def pick_note(item, lang, mine):
    """Topic name beside a start-here pick; a section's own page gets a link to all its articles."""
    label = CATS[item["category"]][LANGS.index(lang)]
    if item[lang]["title"].casefold() != label.casefold():
        return esc(label)
    count = sum(i["category"] == item["category"] and not i.get("archive_only") for i in mine)
    return f'<a href="{href(topic_path(item["category"], lang))}">{T[lang]["all"].format(num(count, lang))}</a>'


def entry(item, lang):
    e = item[lang]
    text = f'<p>{esc(clip(e["summary"]))}</p>' if e.get("summary") else ""
    return f'<li><h2><a href="{href(e["url"])}">{esc(e["title"])}</a></h2>{line(item, lang)}{text}</li>'


topic_path = lambda cat, lang: ("en/" if lang == "en" else "") + f"topic/{cat}/"
page_path = lambda n, lang: ("index-en.html" if lang == "en" else "") if n == 1 else ("en/" if lang == "en" else "") + f"page/{n}/"


# ---------- writing ----------
written = []


def write(path, text):
    f = OUT / (path + "index.html" if path == "" or path.endswith("/") else path)
    f.parent.mkdir(parents=True, exist_ok=True)
    if not f.exists() or f.read_text(encoding="utf-8") != text:
        f.write_text(text, encoding="utf-8")
        written.append(f)
    return f


def home_main(lang):
    """A deliberately curated front page; current-affairs reporting stays in the archive."""
    home = SITE[lang]["home"]
    archive = f"archive{suffix(lang)}.html"
    paths = "".join(
        f'<section class="ebr-path"><h3>{esc(title)}</h3><p>{esc(desc)}</p><ul>'
        + "".join(f'<li><a href="{esc(href(url))}">{esc(label)}</a></li>' for label, url in links)
        + "</ul></section>"
        for title, desc, links in home["paths"]
    )
    return (f'<main id="main" class="ebr-in ebr-home"><header class="ebr-home-intro">'
            f'<h1>{esc(home["heading"])}</h1><p>{esc(home["intro"])}</p></header>'
            f'<section class="ebr-home-paths" id="reading-paths"><h2>{esc(home["paths_heading"])}</h2>'
            f'<div class="ebr-path-grid">{paths}</div></section>'
            f'<div class="ebr-home-archive"><p>{esc(home["archive_caption"])} '
            f'<a href="{esc(href(archive))}">{esc(home["archive_link"])}</a></p></div></main>')


def build_lists(items):
    keep = set()
    for lang in LANGS:
        t, c = T[lang], SITE[lang]
        mine = [i for i in items if lang in i]
        front = [i for i in mine if on_home(i)]
        dated = [i for i in mine if i.get("date")]
        # home, page by page
        size = SITE["posts_per_page"]
        pages = [front[i:i + size] for i in range(0, len(front), size)]
        counts = {l: -(-sum(l in i and on_home(i) for i in items) // size) for l in LANGS}
        for n, chunk in enumerate(pages, 1):
            newer = f'<a rel="prev" href="{href(page_path(n - 1, lang)) if n > 2 else href(c["nav"][0][1])}">{t["newer"]}</a>' if n > 1 else "<span></span>"
            older = f'<a rel="next" href="{href(page_path(n + 1, lang))}">{t["older"]}</a>' if n < len(pages) else "<span></span>"
            begin = ""
            if n == 1:
                picks = [i for u in SITE.get("start_here", []) for i in mine if i.get("bn", i[lang])["url"] == u]
                begin = (f'<section class="ebr-start"><h2>{t["start"]}</h2><ul>' + "".join(
                    f'<li><a href="{href(i[lang]["url"])}">{esc(i[lang]["title"])}</a> <span>{pick_note(i, lang, mine)}</span></li>'
                    for i in picks) + f'</ul></section><h2 class="ebr-label">{t["latest"]}</h2>') if picks else ""
            main = (f'<main id="main" class="ebr-in"><h1 class="ebr-sr">{esc(c["name"])}</h1>{begin}<ul class="ebr-list">'
                    + "".join(entry(i, lang) for i in chunk)
                    + f'</ul><div class="ebr-pager">{newer}<span>{t["page"].format(num(n, lang), num(len(pages), lang))}</span>{older}</div></main>')
            if n == 1 and c.get("home"):
                main = home_main(lang)
            script = ""
            if n == 1:
                script = ("<script>(function f(){onhashchange=f;var h=location.hash.slice(1);if(" + json.dumps(OLD_HOME_ANCHORS)
                          + f'.indexOf(h)>-1)location.replace("{BASE}programmes{suffix(lang)}.html#"+h)}})()</script>')
            ld = {"@context": "https://schema.org", "@type": "ResearchOrganization", "name": SITE["en"]["name"],
                  "alternateName": SITE["bn"]["name"], "url": ORIGIN + BASE, "description": c["description"],
                  "publishingPrinciples": f"{ORIGIN}{BASE}method{suffix(lang)}.html", "knowsLanguage": ["bn", "en"]}
            head = f'<meta property="og:image" content="{ORIGIN}{CARD}">' + \
                   (f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if n == 1 else "")
            title = f'{c["name"]} | {c["tagline"]}' + (f' | {t["page"].format(num(n, lang), num(len(pages), lang))}' if n > 1 else "")
            keep.add(write(page_path(n, lang), shell(lang, title=title, desc=c["description"], path=page_path(n, lang), main=main,
                     alt=page_path(n, other(lang)) if n <= counts[other(lang)] else None, current=c["nav"][0][1] if n == 1 else "",
                     head=head, script=script)))
        # archive, by year and month
        rows, year, month = [], None, None
        for i in dated:
            y, m = i["date"][:4], int(i["date"][5:7])
            if y != year:
                rows.append(("</ul>" if month else "") + f'<h2 id="y{y}">{num(y, lang)}</h2>')
                year, month = y, None
            if m != month:
                rows.append(("</ul>" if month else "") + f'<h3>{MONTHS[lang][m - 1]}</h3><ul class="ebr-rows">')
                month = m
            if i.get("published_at"):
                stamp = parse_instant(i["published_at"]).astimezone(DHAKA)
                label = "বাংলাদেশ সময়" if lang == "bn" else "Bangladesh time"
                clock = num(f"{stamp.hour:02d}:{stamp.minute:02d}", lang)
                archive_time = f' <span class="ebr-meta">· {clock} {label}</span>'
                rows.append(f'<li><time datetime="{esc(i["published_at"])}">{num(int(i["date"][8:]), lang)}</time><div><a href="{href(i[lang]["url"])}">{esc(i[lang]["title"])}</a>{archive_time}</div></li>')
            else:
                rows.append(f'<li><time datetime="{i["date"]}">{num(int(i["date"][8:]), lang)}</time><a href="{href(i[lang]["url"])}">{esc(i[lang]["title"])}</a></li>')
        rows.append("</ul>")
        rest = [i for i in mine if not i.get("date")]
        if rest:
            rows.append(f'<h2 id="undated">{t["undated"]}</h2><ul class="ebr-rows ebr-plain">'
                        + "".join(f'<li><a href="{href(i[lang]["url"])}">{esc(i[lang]["title"])}</a></li>' for i in rest) + "</ul>")
        main = (f'<main id="main" class="ebr-in"><div class="ebr-head"><h1>{t["archive"]}</h1><p>{t["archive_d"]} {t["count"].format(num(len(mine), lang))}{"।" if lang == "bn" else "."}</p></div>'
                + "".join(rows) + "</main>")
        script = ("<script>(function(){var m=" + json.dumps({k: BASE + topic_path(v, lang) for k, v in OLD_ARCHIVE_ANCHORS.items()})
                  + ";var u=m[location.hash.slice(1)];if(u)location.replace(u)})()</script>")
        name = f"archive{suffix(lang)}.html"
        keep.add(write(name, shell(lang, title=t["archive"], desc=t["archive_d"], path=name, main=main,
                                   alt=f"archive{suffix(other(lang))}.html", current=name, script=script)))
        # topics
        groups = {k: [i for i in mine if i["category"] == k and not i.get("archive_only")] for k in CATS}
        main = (f'<main id="main" class="ebr-in"><div class="ebr-head"><h1>{t["topics"]}</h1><p>{t["topics_d"]}</p></div>'
                + "".join(f'<section class="ebr-topic"><h2><a href="{href(topic_path(k, lang))}">{esc(CATS[k][LANGS.index(lang)])}</a></h2>'
                          f'<p>{esc(CATS[k][2 + LANGS.index(lang)])}</p><ul>'
                          + "".join(f'<li><a href="{href(i[lang]["url"])}">{esc(i[lang]["title"])}</a></li>' for i in v[:3])
                          + f'</ul><a class="ebr-more" href="{href(topic_path(k, lang))}">{t["all"].format(num(len(v), lang))}</a></section>'
                          for k, v in groups.items() if v) + "</main>")
        name = f"topics{suffix(lang)}.html"
        keep.add(write(name, shell(lang, title=t["topics"], desc=t["topics_d"], path=name, main=main,
                                   alt=f"topics{suffix(other(lang))}.html", current=name)))
        for k, v in groups.items():
            if not v:
                continue
            label = CATS[k][LANGS.index(lang)]
            main = (f'<main id="main" class="ebr-in"><div class="ebr-head"><h1>{esc(label)}</h1><p>{esc(CATS[k][2 + LANGS.index(lang)])} {t["count"].format(num(len(v), lang))}</p></div>'
                    f'<ul class="ebr-list">' + "".join(entry(i, lang) for i in v) + "</ul></main>")
            both = any(other(lang) in i and i["category"] == k and not i.get("archive_only") for i in items)
            keep.add(write(topic_path(k, lang), shell(lang, title=label, desc=f'{label}: {c["description"]}', path=topic_path(k, lang),
                                                      main=main, alt=topic_path(k, other(lang)) if both else None)))
        # search
        index = [[i[lang]["title"], href(i[lang]["url"]), publication_label(i, lang),
                  CATS[i["category"]][LANGS.index(lang)], clip(i[lang].get("summary", ""))] for i in mine]
        write(f"search-index-{lang}.json", json.dumps(index, ensure_ascii=False, separators=(",", ":")) + "\n")
        name = f"search{suffix(lang)}.html"
        main = (f'<main id="main" class="ebr-in"><div class="ebr-head"><h1>{t["search"]}</h1><p>{t["search_d"]}</p></div>'
                f'<form class="ebr-search" role="search"><input id="q" name="q" type="search" autocomplete="off" aria-label="{t["search"]}" placeholder="{t["ph"]}"></form>'
                f'<div id="n" class="ebr-meta" role="status"></div><ul id="r" class="ebr-list"></ul><noscript><p>{t["nojs"]}</p></noscript></main>')
        keep.add(write(name, shell(lang, title=t["search"], desc=t["search_d"], path=name, main=main,
                                   alt=f"search{suffix(other(lang))}.html", current=name,
                                   script=SEARCH_JS.replace("@DATA", f"{BASE}search-index-{lang}.json")
                                   .replace("@NONE", json.dumps(t["none"], ensure_ascii=False))
                                   .replace("@FOUND", json.dumps(t["found"], ensure_ascii=False)))))
    # topics that were merged into another one keep a forwarding page
    for lang in LANGS:
        for gone, now in SITE.get("moved_topics", {}).items():
            to = href(topic_path(now, lang))
            keep.add(write(topic_path(gone, lang), f'<!doctype html><html lang="{lang}" data-build="ebr"><head><meta charset="utf-8"><title>{esc(CATS[now][LANGS.index(lang)])}</title>'
                     f'<meta name="robots" content="noindex"><link rel="canonical" href="{ORIGIN}{to}"><meta http-equiv="refresh" content="0;url={to}"></head><body><a href="{to}">{esc(CATS[now][LANGS.index(lang)])}</a></body></html>\n'))
    # list pages that no longer exist (a topic was emptied, the page count fell)
    for folder in ("page", "topic", "en/page", "en/topic"):
        for f in (OUT / folder).rglob("index.html"):
            if f not in keep:
                f.unlink()


SEARCH_JS = """<script>(function(){
var q=document.getElementById('q'),r=document.getElementById('r'),n=document.getElementById('n'),bn=document.documentElement.lang==='bn',data=[];
function norm(s){return s.normalize('NFC').toLowerCase()}
function digits(v){return bn?String(v).replace(/[0-9]/g,function(d){return '০১২৩৪৫৬৭৮৯'[d]}):String(v)}
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e}
function run(){
 var words=norm(q.value).split(/\\s+/).filter(Boolean);r.textContent='';n.textContent='';
 if(!words.length||!data.length)return;
 var hits=[];
 data.forEach(function(d,i){var a=norm(d[0]),b=norm(d[3]+' '+d[4]),s=0;
  for(var k=0;k<words.length;k++){if(a.indexOf(words[k])>-1)s+=3;else if(b.indexOf(words[k])>-1)s+=1;else return}
  hits.push([s,i])});
 hits.sort(function(x,y){return y[0]-x[0]||x[1]-y[1]});
 n.textContent=hits.length?digits(hits.length)+@FOUND:@NONE;
 hits.slice(0,60).forEach(function(h){var d=data[h[1]],li=el('li'),t=el('h2'),a=el('a','',d[0]);a.href=d[1];t.append(a);
  li.append(t,el('div','ebr-meta',(d[2]?d[2]+' · ':'')+d[3]));if(d[4])li.append(el('p','',d[4]));r.append(li)});
 history.replaceState(null,'',location.pathname+'?q='+encodeURIComponent(q.value));
}
q.form.addEventListener('submit',function(e){e.preventDefault();run()});q.addEventListener('input',run);
q.value=new URLSearchParams(location.search).get('q')||'';
fetch('@DATA').then(function(x){return x.json()}).then(function(d){data=d;run()});
if(!q.value)q.focus();
})()</script>"""

SHARE_JS = """<script>document.querySelector('.ebr-copylink').addEventListener('click',function(){var b=this;navigator.clipboard.writeText(document.querySelector('link[rel=canonical]').href).then(function(){b.textContent=b.dataset.done})})</script>"""


def build_posts(items):
    for lang in LANGS:
        t = T[lang]
        mine = [i for i in items if lang in i]
        for at, i in enumerate(mine):
            if not i["md"]:
                continue
            p, twin = i[lang], i.get(other(lang))
            url = ORIGIN + BASE + p["url"]
            image = p.get("image")
            share = image if image and image.startswith("http") else ORIGIN + (href(image) if image else CARD)
            published = i.get("published_at") or i["date"]
            ld = {"@context": "https://schema.org", "@type": "Article", "headline": p["title"], "description": p["summary"],
                  "datePublished": published, "dateModified": str(p["updated"])[:10] if p.get("updated") else published, "inLanguage": lang, "image": share,
                  "mainEntityOfPage": url, "author": {"@type": "Person" if p.get("author") else "Organization", "name": p.get("author") or SITE[lang]["name"]},
                  "publisher": {"@type": "Organization", "name": SITE["en"]["name"], "url": ORIGIN + BASE}}
            head = (f'<meta property="og:image" content="{esc(share)}"><meta property="article:published_time" content="{esc(published)}">'
                    f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")}</script>')
            figure = ""
            if image:
                cap = f'<figcaption>{esc(p["image_credit"])}</figcaption>' if p.get("image_credit") else ""
                figure = f'<figure><img src="{esc(href(image))}" alt="{esc(p.get("image_alt", ""))}">{cap}</figure>'
            upd = f' · {t["updated"]} {nice_date(str(p["updated"])[:10], lang)}' if p.get("updated") else ""
            near = ""
            if at + 1 < len(mine):
                near += f'<a rel="prev" href="{href(mine[at + 1][lang]["url"])}"><span>{t["prev"]}</span>{esc(mine[at + 1][lang]["title"])}</a>'
            if at:
                near += f'<a rel="next" href="{href(mine[at - 1][lang]["url"])}"><span>{t["next"]}</span>{esc(mine[at - 1][lang]["title"])}</a>'
            fb = "https://www.facebook.com/sharer/sharer.php?u=" + url
            main = (f'<main id="main" class="ebr-in ebr-feature"><article class="ebr-post"><header><h1>{esc(p["title"])}</h1>{line(i, lang)}'
                    f'<div class="ebr-meta">{esc(p.get("author") or t["desk"])}{upd}</div>{writing_note(i, lang)}<p class="ebr-deck">{esc(p["summary"])}</p></header>{figure}'
                    f'<div class="ebr-body">{render_md(p["body"], lang)}</div>'
                    f'<div class="ebr-share"><a href="{esc(fb)}" rel="noopener">{"ফেসবুকে " if lang == "bn" else ""}{t["share"]}{" on Facebook" if lang == "en" else ""}</a>'
                    f'<button type="button" class="ebr-copylink" data-done="{t["copied"]}">{t["copy"]}</button>'
                    f'<a href="{href("editorial-policy" + suffix(lang) + ".html#corrections")}">{t["corr"]}</a></div></article>'
                    f'<nav class="ebr-near" aria-label="{t["related"]}">{near}</nav></main>')
            write(p["url"], shell(lang, title=p["title"], desc=p["summary"], path=p["url"], main=main, alt=twin["url"] if twin else None, kind="article",
                                  head=head, script=SHARE_JS + contents(main)))


def build_pages():
    for lang in LANGS:
        for path in sorted((SRC / "pages" / lang).glob("*.md")):
            meta, body = read_md(path)
            name = f"{path.stem}{suffix(lang)}.html"
            alt = f"{path.stem}{suffix(other(lang))}.html" if (SRC / "pages" / other(lang) / path.name).exists() else None
            main = f'<main id="main" class="ebr-in"><div class="ebr-head"><h1>{esc(meta["title"])}</h1></div><div class="ebr-body">{render_md(body, lang)}</div></main>'
            write(name, shell(lang, title=meta["title"], desc=meta["summary"], path=name, main=main, alt=alt, current=name))


# ---------- older HTML articles: same bar and footer, text untouched ----------
GENERIC = re.compile(r"^(index(-en)?|en|our-commitment(-en)?|editorial-policy(-en)?|method(-en)?|editor(-en)?|reading|society|films|"
                     r"civic-library|archive(-en)?|app-library|observatories(-en)?|reuse-privacy(-en)?)\.html$")


def top_level(s, start, end):
    """(tag, from, to) of header/nav/footer that are direct children of <body> or of a direct child <div>."""
    found, stack = [], []
    void = {"img", "br", "hr", "input", "meta", "link", "source", "wbr", "path", "circle", "rect", "line", "use"}
    raw = None
    for m in re.finditer(r"<!--.*?-->|<(/?)([a-zA-Z][\w-]*)\b((?:[^>\"']|\"[^\"]*\"|'[^']*')*)>", s[start:end], re.S):
        if not m[2]:
            continue
        tag, close, a, b = m[2].lower(), bool(m[1]), start + m.start(), start + m.end()
        if raw:
            if close and tag == raw:
                raw = None
            continue
        if not close and tag in ("script", "style", "svg") and not m[3].endswith("/"):
            raw = tag
            continue
        if tag in void or m[3].endswith("/"):
            continue
        if not close:
            stack.append((tag, a, m[3]))
        else:
            for k in range(len(stack) - 1, -1, -1):
                if stack[k][0] == tag:
                    parents = [x[0] for x in stack[:k]]
                    if tag in ("header", "nav", "footer") and parents in ([], ["div"]):
                        found.append((tag, stack[k][1], b))
                    del stack[k:]
                    break
    return found


def restyle(path, twin, source="", listed=False):
    """Replace the page's own site header and footer by the shared ones. Returns True when changed."""
    s = original = path.read_text(encoding="utf-8")
    if re.search(r'http-equiv=["\']refresh', s, re.I) or 'data-build="ebr"' in s or "</head>" not in s:
        return False
    m = re.search(r'<html[^>]*\blang=["\'](\w+)', s)
    lang = "en" if m and m[1] == "en" else "bn"
    open_body = re.search(r"<body\b[^>]*>", s) or re.search(r"</head>", s)
    if "<!--ebr:bar-->" in s:
        related = re.search(r'<div class="ebr-rel">.*?</div>', s, re.S)
        s = re.sub(r"<!--ebr:bar-->.*?<!--/ebr:bar-->", lambda _: bar(lang, twin), s, flags=re.S)
        more = contents(s) if listed else ""
        s = re.sub(r"<!--ebr:foot-->.*?<!--/ebr:foot-->", lambda _: foot(lang, related[0] if related else "", more), s, flags=re.S)
    else:
        end = s.rfind("</body>")
        end = len(s) if end < 0 else end
        parts = top_level(s, open_body.end(), end)
        links = []
        for _, a, b in parts:
            for h, text in [] if source else re.findall(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', s[a:b], re.S):
                text = re.sub(r"<[^>]+>", "", text).strip(" ←→↗·")
                name = h.split("#")[0].removeprefix(ORIGIN).removeprefix(BASE).removeprefix("./")
                local = re.fullmatch(r"[\w-]+\.html", name) and not GENERIC.match(name) and name not in (path.name, twin)
                text = re.sub(r"^(Related|সম্পর্কিত)\s*:\s*", "", text)
                if re.search(r"বাংলা(য়|\s|$)|English", text):
                    continue  # a link to the other language; the bar has its own
                if local and (OUT / name).is_file() and text and (h, text) not in links:
                    links.append((h, text))
        related = ('<div class="ebr-rel">' + T[lang]["related"] + ": " + " · ".join(f'<a href="{h}">{x}</a>' for h, x in links) + "</div>") if links else ""
        for _, a, b in sorted(parts, key=lambda p: -p[1]):
            s = s[:a] + s[b:]
        open_body = re.search(r"<body\b[^>]*>", s) or re.search(r"</head>", s)
        skip = re.match(r'\s*<a class="skip(?:-link)?"[^>]*>.*?</a>', s[open_body.end():], re.S)
        at = open_body.end() + (skip.end() if skip else 0)
        s = s[:at] + bar(lang, twin) + source + s[at:]
        at = s.rfind("</body>")
        at = len(s) if at < 0 else at
        s = s[:at] + foot(lang, related, contents(s) if listed else "") + s[at:]
    s = re.sub(rf'<link rel="stylesheet" href="{BASE}site\.css[^"]*">', "", s)
    s = s.replace("</head>", f'<link rel="stylesheet" href="{BASE}site.css?v={VERSION}"></head>', 1)
    if s != original:
        path.write_text(s, encoding="utf-8")
        written.append(path)
        return True
    return False


def restyle_all():
    files = {p.name for p in OUT.glob("*.html")}
    rows = json.loads((SRC / "legacy-articles.json").read_text(encoding="utf-8"))
    listed = {row[lang] for row in rows for lang in LANGS if lang in row}
    n = 0
    for name in sorted(files - {"offline.html", "app-library.html"}):
        stem = name[:-5]
        twin = f"{stem[:-3]}.html" if stem.endswith("-en") else f"{stem}-en.html"
        if twin not in files:
            twin = f"{stem[:-3]}-bn.html" if stem.endswith("-en") else (f"{stem[:-3]}-en.html" if stem.endswith("-bn") else "")
        n += restyle(OUT / name, twin if twin in files and not is_forward(OUT / twin) else "", listed=name in listed)
    # Articles that came from the two earlier sites: same bar, with the first publication named.
    names = {"commons-wire": ("The Commons Wire", "The Commons Wire"), "personal": ("ব্যক্তিগত লেখা", "Personal writing"),
             "science": ("পূর্ববঙ্গ বিজ্ঞান পরিষদ", "East Bengal Bijnan Parishad")}
    origin = {r["url"].split(BASE, 1)[1]: r["original_url"] for r in json.loads((OUT / "archive" / "manifest.json").read_text(encoding="utf-8"))}
    for row in rows:
        for lang in LANGS:
            url = row.get(lang, "")
            if url.startswith("archive/"):
                label = names[url.split("/")[1]][LANGS.index(lang)]
                where = f'<a href="{esc(origin[url])}">{label}</a>' if url in origin else label
                note = f'<div class="ebr-from ebr-in">{T[lang]["first"]}: {where}</div>'
                n += restyle(OUT / url, row.get(other(lang), ""), note, listed=True)
    return n


def is_forward(path):
    return bool(re.search(r'http-equiv=["\']refresh', path.read_text(encoding="utf-8"), re.I))


def main():
    if "--check-article" in sys.argv or "--check-pair" in sys.argv:
        flag = "--check-article" if "--check-article" in sys.argv else "--check-pair"
        slugs = sys.argv[sys.argv.index(flag) + 1:]
        if not slugs or any(s.startswith("-") for s in slugs):
            print("Usage: python3 tools/build-ebr.py --check-article SLUG [SLUG ...]")
            return 1
        posts, errors, waiting = load_posts(set(slugs))
        errors += waiting
        for post in posts:
            if not post.get("published_at") and "--allow-date-only" not in sys.argv:
                errors.append(f"{post['slug']}: record the actual publication timestamp")
        if errors:
            print("Please fix:\n  " + "\n  ".join(errors))
            return 1
        print(f"{len(posts)} article(s) validated (English optional); no pages written.")
        return 0
    posts, errors, waiting = load_posts()
    legacy, more = load_legacy({p[l]["url"] for p in posts for l in LANGS if l in p})
    errors += more
    for w in waiting:
        print("Not published yet:", w)
    if errors:
        print("Please fix:\n  " + "\n  ".join(errors))
        return 1
    items = sorted(posts + legacy, key=sort_key, reverse=True)
    if "--check" in sys.argv:
        print(f"Sources are fine: {len(posts)} Markdown article(s), {len(legacy)} older article(s)")
        return 0
    build_lists(items)
    build_posts(items)
    build_pages()
    # Routine publishing never rewrites legacy HTML. Shared navigation changes
    # can be deliberately propagated with --restyle-legacy.
    n = restyle_all() if "--restyle-legacy" in sys.argv else 0
    for tool in ("rebuild-publication-index.py", "build-sitemap.py"):
        subprocess.run([sys.executable, str(ROOT / "tools" / tool)], check=True)
    print(f"{len(items)} articles listed; {len(written)} page(s) written, of which {n} older article(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

