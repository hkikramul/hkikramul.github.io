# One publishing system

## Shared mission

The central theme across the three editorial publications is grassroots community life in the Bengal delta: sustainable agriculture, land, rivers, ecosystems, cooperative livelihoods, history, philosophy, labour, accessible science and evidence-based policy. EBR leads the emerging research and community-action agenda; Bijnan Parishad supports it through independent science education; The Commons Wire reports on the politics and material conditions of everyday life. Preserve their distinct scopes, editorial independence, language rules and archives. See [the central agenda](https://hkikramul.github.io/east-bengal-renaissance/index-en.html#grassroots) and AGENTS.md for practical principles. This does not change the academic profile or the separate biomedical institute vision.

## Permanent homes
Brand roles (owner decision, 9 December 2026). Route every piece to the one brand whose role it fits; anything that fits none is not published.
- The Commons Wire (https://thecommonswire.com, separate repository `hkikramul/the-commons-wire`): working-class political news only. Reporting, news analysis, editorials, opinion on current politics, fact-checks and labelled satire (the Yellow Journalism desk). Its rules live in that repository's AGENTS.md. `/lokbani/` and `/yellow-journalism/` here only forward to it.
- East Bengal Renaissance (`east-bengal-renaissance/`): central grassroots think tank for the Bengal delta. Community-led agrarian, ecological and cooperative research, history and philosophy are priorities. Research essays, critiques and audits of published claims, history (1971, colonial Bengal, Indigenous history), policy research and proposals, and critical readings of knowledge and technology (history of mathematics, AI and society). Bangla, English, or paired editions.
- East Bengal Bijnan Parishad / পূর্ববঙ্গ বিজ্ঞান পরিষদ (`bijnan-parishad/`, formerly `/making-sense/` and briefly `/biggan-jiggasha/`; both now only forward): natural science for communities, prioritizing agroecology, soil, water, biodiversity and public scientific literacy. Biology and life sciences, health and medicine, ecology and environment, food and nutrition, the senses and the brain, and the science behind technology, with attention to who funds, owns and benefits from the science. Bangla, English, or paired editions.
- Debabrata Basu (`debabrata-basu/`, academic site, moved Dec 2026): English-only long-term personal founding vision; update only when a real milestone occurs.
- Probash Watch (`east-bengal-renaissance/probash-watch/`): EBR subsection; maintain dashboard source and public data here only. Follow its UPDATE_POLICY.md.
- Academic profile (root): biography, CV, research records, publications, teaching, contact. Statistics teaching notes, methods protocols and reading lists live at `statistics/`.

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
