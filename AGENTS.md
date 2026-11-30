# Mandatory bilingual editorial publishing

Applies to all editorial content for The Commons Wire, East Bengal Renaissance and Biggan Jiggasha. This is an ongoing owner requirement, regardless of the language of the input or request.

## Required workflow
- Publish every new article, report, feature, editorial, review, explainer, archive entry or other substantive website content in both Bangla (bn) and English (en). Apply substantive edits and corrections to both editions. Do not publish just one language, even if the request names only that language.
- Write two complete, editorially equivalent editions; preserve the author's voice, attribution, source links, data, quotes, uncertainty, image credits, corrections, date and editorial classifications. Do not introduce claims or falsely attribute translated text.
- Keep the established static HTML convention: `slug.html` (Bangla) and `slug-en.html` (English) in the same directory. Use `<html lang="bn">` and `<html lang="en">` respectively. Both versions must be independently readable without JavaScript.
- Include visible reciprocal language links and reciprocal `rel="alternate" hreflang="bn"` and `rel="alternate" hreflang="en"` head metadata in both pages. Each page needs its own canonical URL, localized title, description and social metadata.
- Add both editions to the appropriate homepage/section listing. Update RSS/sitemap if maintained by that publication. Preserve existing styles, navigation and accessibility. Do not introduce a global language widget unless requested.
- Use authentic or properly licensed images, not synthetic photographic depictions. Localize alt text and captions, retain attribution.
- Prepare and validate both editions before publishing together, ideally in one commit. Check language attributes, reciprocal links, metadata, references and homepage links. If publishing fails, report exactly what was committed and what remains unverified.
- This rule applies going forward and to subsequent substantive article edits. Existing archives may be migrated separately; never fabricate missing translations or silently rewrite historical material.
- A translation is editorial work, not a runtime machine-translation toggle. The repository policy documents the default; the automated check, if present, validates file structure, not translation quality. No independent publication is authorized without an editorial request.
