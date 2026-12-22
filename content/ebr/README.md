# East Bengal Renaissance: how to publish

The site is a plain list of articles, newest first. You only write the article; the home
page, archive, topics, search, RSS, sitemap and share tags are made for you.

## New article

1. Copy `_template.md` to `bn/<slug>.md` and `en/<slug>.md`. The slug is the web address:
   small English letters, digits and hyphens, for example `river-rights`.
2. Fill in the block at the top and write the text below it. Use the same `date`, `category`, `published_at`, `written_at` and
   `writing_timezone` in both files (when applicable).
3. Commit to `main`. The "Build East Bengal Renaissance" workflow publishes
   `/east-bengal-renaissance/<slug>.html` and `<slug>-en.html`.

Nothing appears until both editions exist (owner rule: Bangla and English together).
`draft: true` also holds an article back. The repository is public, so drafts can be read there.

The same thing works from a form at https://app.pagescms.org ("EBR লেখা · বাংলা" and
"EBR article · English"): type the same slug in both.

| Field | Needed | Meaning |
|---|---|---|
| `title`, `summary` | yes | Shown on the home page, in search and when shared |
| `date` | yes | Bangladesh calendar date of publication, e.g. `2026-12-22`; leave verified legacy dates unchanged |
| `published_at` | new articles | Recorded editorial publication/submission instant in ISO 8601 with offset, e.g. `"2026-12-22T11:15:00+06:00"`; do not substitute build time |
| `written_at` | when recorded | Actual completion instant of the approved draft, e.g. `"2026-12-21T21:00:00-08:00"` |
| `writing_timezone` | if `written_at` | IANA zone, e.g. `America/Los_Angeles`, used to display local standard/daylight time accurately |
| `writing_location` | optional | City/country only if confirmed for public attribution (localized); never infer exact location |
| `category` | yes | One key from `categories` in `site.json` |
| `author` | no | Left out, the page says Editorial desk. The site's safety policy (`editor.html`): name a person only with their consent |
| `image`, `image_alt`, `image_credit` | no | Picture under the title, also the share picture |
| `updated` | no | Date of a substantive correction |

Publication timestamps are displayed in Bangladesh time (Asia/Dhaka, UTC+06:00) on the article and lists. If a writing-completion instant and local zone were recorded, the article also displays the corresponding local **and Bangladesh** date/time under its heading. The example timestamps above are illustrative, not historical records. Both editions share the same instants; retain original publication time during later corrections. Sort newest to oldest by Bangladesh date and exact publication instant; on the same date, recorded times precede date-only items, whose within-day order is unknown. Do not manufacture times for older articles or unknown draft completion moments. The location is optional and requires confirmed public attribution; a timezone by itself is not a location claim.

Long articles (1,500 words and four sections or more) get a contents list by themselves.

Sources are footnotes: `claim.[^1]` in the text and `[^1]: Author, Title…` at the end.

## Visual-first explainers

**Visual Storytelling 2.0:** Choose the format for the relationship being explained. Add `ev-story` plus a specific class such as `ev-compare`, `ev-causal`, `ev-bridge`, `ev-burden`, `ev-dialogue`, `ev-network`, `ev-generations`, `ev-labour`, `ev-methods` or `ev-evaluation` to intentional `editorial-visual ev-science` figures. See `bn/technology-for-whom-chi-2027.md` and its English pair for working structures. Use a genuine descriptive `data-editorial-visual` type. Avoid generic cards for their own sake; use accessible text, captions, accurate relationships and static fallbacks. For charts/maps that require other libraries, use vetted locally hosted versions, not remote dependencies. The shared EBR site stylesheet applies archival readability improvements without rewriting bespoke historical charts.

Write informative figures directly in the Markdown with `<figure class="editorial-visual" data-editorial-visual="chart">` and a localized `figcaption`. Use the shared `/assets/editorial-visuals.css`; the builder loads it automatically when needed. Accessible inline diagrams and charts can use SVG or HTML/CSS. Label observed data, hypothetical examples and proposed designs distinctly. Both languages need equivalent visuals and meaningful labels. For the supported reliability calculator, the builder loads `/assets/editorial-visuals.js`; the static default remains understandable without JavaScript.

## Changing the site

- Menu, tagline, footer, topics, posts per page: `site.json`
- The "Start here" list on the home page: `start_here` in `site.json` (Bangla page names, in order)
- Topics that stay off the home list: `not_on_home`. When a topic is merged, add it to `moved_topics` so its old address forwards
- To keep an older article only in the archive and search (off the home and topic lists), add `"archive_only": true` to its row in `legacy-articles.json`. Remove it to bring the article back
- Research page: `pages/bn/programmes.md`, `pages/en/programmes.md`
- Look: `east-bengal-renaissance/site.css`

## Older articles

Articles from before 21 December 2026 are still HTML files at their old addresses; edit them
directly. `legacy-articles.json` holds their topic and date, read from the page itself. Where
a page prints no date the entry has none, and the archive lists it under "no date recorded".
To move one to Markdown, create `bn/<slug>.md` and `en/<slug>.md` with the same slug.

## On your own computer

    pip install markdown pyyaml
    python3 tools/build-ebr.py --check
    python3 tools/build-ebr.py
