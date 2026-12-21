# Two active websites: one editorial home, one academic home

## Permanent homes (21 December 2026)

- East Bengal Renaissance: all public writing and civic research. The consolidated [archive](https://hkikramul.github.io/east-bengal-renaissance/archive-en.html) includes earlier EBR writing, Bijnan Parishad public science, The Commons Wire reporting and personal essays. New articles in Bangla and English are published only in EBR. Historic source paths and the archived copies remain available, retaining attribution, dates, sources and existing translations. No separate publishing and no new independent project websites.
- Academic website: https://hkikramul.github.io/ — biography, CV, scholarly research, teaching, presentations, statistics resources and the Debabrata Basu founding vision. Maintain professional learning materials at /statistics/ and never move private trackers or working documents into public pages.
- Observatories: use one EBR Integrated Research Observatory. Historic Bijnan and Commons Wire observatories are research tracks, not new sites or separately scheduled projects. Keep distinct datasets and methods where required.
- Family, home and self-care first; professional responsibilities second; civic work only with remaining capacity. No per-site or per-section quota. Preserve the old URLs and archive records rather than deleting them. Maintain a single EBR search index/feed and archive manifest.

## One home per article
Choose the destination before drafting. Link from other sites with a title and short introduction. Preserve original publication dates and sources. Record a substantive revision date only when the content changes. Keep existing reader controls and accessible layouts.

## Languages
Publish in Bangla, English, or both. Never promise a translation that does not exist. Use a visible বাংলা | English switch and alternate links for paired editions. Apply substantive corrections to both editions. Debabrata Basu remains English-only.

## Professional research and editorial standard

This standard applies across East Bengal Renaissance, East Bengal Bijnan Parishad, The Commons Wire and other published work. It is non-negotiable for new writing and for substantive revisions. “Academic approach” means transparent methods and evidence, not a claim that a public article has been peer reviewed.

- Define the question, scope, relevant period, evidence base and limits. Separate documented facts from interpretation, inference, opinion and recommendation.
- Support material factual claims with traceable sources. Choose primary documents, original research, peer-reviewed scholarship, academic books, official records or responsible reporting according to the question. Check sources directly, record full publication details, and ensure each citation supports the attached claim. A source’s institutional status does not make it neutral or infallible.
- Compare evidence where possible; disclose uncertainty, contradictory evidence, selection choices, conflicts of interest and credible alternative explanations. Never omit contrary evidence merely because it weakens the author’s preferred interpretation.
- For historical research, evaluate provenance, authorship, date, genre, purpose, audience, transmission and preservation of each source. Situate sources in their material, institutional and political contexts; compare primary evidence with relevant scholarship; acknowledge historiographical disagreement; consider archival silences and unequal preservation; avoid anachronism, essentialism and teleological claims.
- For empirical or policy analysis, describe data provenance, population, definitions, time frame, methods and limitations. Do not imply causal conclusions beyond what the design supports.
- Clearly label reporting, analysis, opinion and satire. Verify factual claims in every genre. “Research-based” does not mean “peer reviewed” unless that review actually occurred.
- For historical writing, use a consistent citation style with precise page or section references and a full bibliography. Chicago notes-and-bibliography is a useful humanities convention, but not a mandatory universal style. Pair substantive Bangla and English revisions and preserve citations, dates and qualifications.
- Record substantive revision dates, publish corrections transparently, and do not change original publication dates. Existing work will be audited in manageable topic-based batches; a page is marked revised only after its claims, citations and limitations have been checked.

Reference standards: [American Historical Association, Statement on Standards of Professional Conduct](https://www.historians.org/resource/statement-on-standards-of-professional-conduct/) and [Chicago Manual of Style, Citation Quick Guide](https://www.chicagomanualofstyle.org/tools_citationguide.htmlBook).

## Sharing and article layout

Publications should show one share panel only, after the complete article and references. Do not place share links above the article or repeat them at both the beginning and end. Keep accessible labels and provide a direct canonical link.

## Editing
HTML controls page layouts and editorial text. `bijnan-parishad/app.js` still loads lesson and resource data from `content/learning/lessons.json` and `resources.json`. Old academic/CMS text fields do not control revised static pages. Update the actual HTML, and use JSON only where explicitly loaded. Probash Watch remains a compiled React app: edit source/ and rebuild when changing app functionality; public data updates need no rebuild.

## Publishing and review
After publishing, moving or retiring pages, run `python3 tools/rebuild-publication-index.py` and `python3 tools/build-sitemap.py`, and commit sitemap.xml with the change.
Use PUBLISHING_QUEUE.md for all ideas: Idea → Draft → Review → Published. One current priority across the system is enough. In a weekly 30-minute review, check corrections and broken links, inspect scheduled output, then choose the next priority. There is no per-section publication quota.

## Migration
`publishing-migration.json` maps the moved files. Old public HTML addresses forward to their corresponding pages, preserving hash/query through `/assets/redirect.js`; ordinary links and canonical URLs use the new addresses. The general reading anthology was split: statistical history/research collections remain in পূর্ববঙ্গ বিজ্ঞান পরিষদ; other reading moved to EBR. Old reading anchors provide forwarding links. Do not republish data or full articles at legacy addresses. Scheduled news writes must use the nested Probash Watch path.

## Shared reading and accessibility
All public pages load /assets/edition.js, reading-shade.js, site-tools.js and shared CSS. Do not add separate theme algorithms or autoplay. Automatic display uses solar elevation only after a visitor explicitly requests geolocation; otherwise a local-clock 18:00–20:00 fade-in and 06:00–08:00 fade-out. The same stored automatic/light/dark preference applies across this origin. Coordinates remain in memory.

## Bilingual mirrors
The English cover uses the same HTML/CSS and images as Bangla with `?lang=en`. Text-node maps in assets/translations translate the source in place. Existing independently published -en.html article pairs remain linked. Every new or edited Bengali paragraph needs a matching English entry, including dynamic controls, labels and alt text. Retain citation links, dates, factual qualifiers and the full text. Do not silently present an English summary as a complete translation. The academic profile and Debabrata Basu remain English-only. Probash Watch is native Bangla/English; additional country languages are explicitly opt-in external machine translations, not verified native editions.

## Audio, rights and privacy
Speech uses local browser voices by default; visitors may opt into online voices with disclosure. No form inputs are narrated. Optional procedural ambient sound is CC0, off by default, and stops for narration/media or hidden pages. The national anthem has its own user-controlled player and separate rights notice; never reuse it as ambient sound. Respect reduced-motion preferences. Read ASSET_RIGHTS.md and the public reuse/privacy policy before adding third-party material. No blanket promise of legal compliance. Owner decision (9 December 2026): original writing and graphics by the owner and the publications' editorial desks are licensed CC BY-NC-ND 4.0 unless an item says otherwise (see /reuse-privacy.html#free-to-read); third-party material, personal photographs, guest work and names/logos are excluded. Do not relicense anything else. Do not restore analytics or third-party media auto-loading without revising the actual privacy behavior and notice.

## Visual tone

The shared delta-inspired design direction is warm paper, muted river and meadow colors, spacious reading, clear accessibility and no unnecessary stimulation. Apply the standing rule in AGENTS.md to new design work, while preserving editorial content, archival images, functional data visuals and distinct publication identities.
