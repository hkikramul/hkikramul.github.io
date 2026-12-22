# East Bengal Renaissance: how to publish

The site is a plain list of articles, newest first. You only write the article; the home
page, archive, topics, search, RSS, sitemap and share tags are made for you.

## New article

1. Copy `_template.md` to `bn/<slug>.md`. English is optional: use `_template-en.md` in `en/<slug>.md` only if requested. The slug is the web address:
   small English letters, digits and hyphens, for example `river-rights`.
2. Fill in the block at the top and write the text below it. Use the same `date`, `category`, `published_at`, `written_at` and
   `writing_timezone` in both files (when applicable).
3. Commit to `main`. The "Build East Bengal Renaissance" workflow publishes
   `/east-bengal-renaissance/<slug>.html` and `<slug>-en.html`.

The approved Bangla edition publishes without an English translation. If supplied, a published English edition is linked reciprocally; an English draft does not hold back Bangla. `draft: true` in Bangla holds the article back. The repository is public, so drafts can be read there.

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

## Fast route (approved article only)

Copy `_template.md` for Bangla and, optionally, `_template-en.md` for English. Both are
source templates, not publishable drafts. Use the same slug and real publication timestamp for editions that exist. Use
`python3 tools/build-ebr.py --check-article SLUG [SLUG ...]` to validate only the
selected articles (metadata, parity when translated, compact visuals and timestamps), without reading the legacy archive or writing any page. It is not
a factual or translation-quality check. For a correction to a previously published date-only article, put `--allow-date-only` before `--check-pair`; never invent a historical timestamp. Review citations, rights, editorial
classification, caption/source and uncertainty manually. Commit approved edition(s)
and any necessary queue entry together. The existing main-branch build handles
listings and deployment; do not regenerate or commit the whole site manually.
Routine builds leave legacy HTML alone. For an intentional shared-masthead/footer
maintenance operation, explicitly run `python3 tools/build-ebr.py --restyle-legacy`
and inspect its diff. No scheduled or unapproved publishing.

## Compact figures

Optional `ebr-visual` fenced JSON blocks render as responsive static HTML with
the existing visual stylesheet. Use one only where it clarifies evidence.
Provide a localized title and caption (including source, scope, unit, uncertainty
or illustrative status as applicable). Keep both language editions equivalent.
Example values below are **fictional demonstrations**, never evidence.

```ebr-visual
{"type":"bars","title":"Illustrative comparison","unit":"Hypothetical hours","items":[["A",2],["B",5]],"caption":"Fictional example, not measured data."}
```

Other types use two-string rows:

- `timeline`: date/period and documented event; order rows chronologically.
- `process`: step and explanation, in actual sequence.
- `comparison`: comparable label and detail; use when juxtaposition aids understanding.
- `bars`: label and nonnegative number with a common unit (zero baseline).
- `burden`: illustrative calculator with shared local controls and static fallback.

```ebr-visual
{"type":"burden","title":"Administrative costs","visits":3,"fare":150,"income":600,"fees":200,"caption":"Hypothetical example in taka; not a study estimate. Excludes unmeasured losses."}
```

Existing handwritten figures, SVG charts and custom interactions remain
supported and untouched. Use them when compact components cannot communicate
the evidence faithfully. No forced visual quotas, invented data or generic
decorative diagrams. Preview charts and interactive controls when used.
The compact checker verifies types, row counts and numeric values across
editions; human review must verify translated meaning, units and sources.


## Mathematical typesetting (KaTeX)

Write inline TeX as `\(x_i\)` and display TeX on its own paragraph as `\[ \frac{a}{b} \]` (or `$$ ... $$`). Use explicit math delimiters rather than single dollar signs, which can indicate currency. Do not include blank lines inside one equation. The Markdown builder protects TeX from Markdown punctuation and loads locally hosted KaTeX only when there is math. In custom HTML figures, use a span with `class="ebr-math"` and `data-ebr-math="TeX"`; add `class="ebr-math ebr-math-display"`, `data-ebr-display="true"` and `tabindex="0"` for display equations. Keep a readable text fallback and explain symbols in prose. Never introduce equations merely for decoration or change the model when reformatting. The page paper remains visible behind the equation; wide displays scroll horizontally and KaTeX supplies MathML.

## Shared visual styles

Generated pages load the site stylesheet before the visual stylesheet. Figures
with the `editorial-visual` class or `data-editorial-visual` attribute receive
the shared visual CSS. Calculators marked with `data-ev-calculator` also receive
the shared script. The builder fingerprints these files and the site CSS so
updated assets get new URLs on rebuild.

Changes to the builder, shared visual assets or site CSS trigger the EBR build
on main. The workflow runs the visual publishing tests before regenerating
pages. Edit Markdown and shared assets at their source paths. Routine builds
leave legacy article HTML untouched.
