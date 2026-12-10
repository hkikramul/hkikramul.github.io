# Mandatory bilingual editorial publishing

Applies to all editorial content for The Commons Wire, East Bengal Renaissance and East Bengal Bijnan Parishad. This is an ongoing owner requirement, regardless of the language of the input or request.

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

## Design follows international standards; writing follows our method
Standing owner rule (10 December 2026). Design, layout, typography, navigation, visuals and accessibility follow established international newsroom and web practice: the conventions of major international publications such as Reuters, the BBC and The Guardian, WCAG 2.2 AA accessibility, responsive mobile-first layout, clear typographic hierarchy, and semantic HTML. Do not invent house design rules that depart from that practice, and do not add structural elements (boxes, cards, diagrams, banners) by formula. The writing itself, its questions, framing, sourcing and argument, follows this publication's own editorial methodology as set out in this file.

## Visuals: international newsroom practice
A visual is not required in any article. Follow common practice at international newsrooms such as Reuters, the BBC and The Guardian: use a visual only when it gives information or understanding that the text alone cannot give as well. Never add a diagram, flowchart, framework box or decorative card to satisfy a rule or to fill space.
- Appropriate: sourced data charts and tables of figures; timelines or chronologies when a piece depends on many dated events; maps; fact-check tables that compare specific claims with the record; authentic, credited or licensed photographs and archival images; diagrams of a real mechanism, study design, or legal or administrative procedure in science, technology and policy explainers.
- Not appropriate: generic flowcharts of an argument or of "how X leads to Y"; conceptual frameworks, lists of questions or principles drawn as graphics; decorative headline or quote cards; summary boxes that repeat the text. Put such content in prose or an ordinary list.
- Editorials, opinion, satire and short news pieces normally carry no in-body visual.
- When a visual is used: identify source, units, population, dates, uncertainty and limits; label a conceptual diagram as conceptual; give alt text or a text equivalent (WCAG 2.2); localize labels and captions in every edition; no AI-generated photography. Use /assets/editorial-visuals.css and a figure with class editorial-visual and data-editorial-visual naming the type. Every language edition carries the same visuals.

Follow docs/editorial-workflow.md. Prepare the editions, cross-link them, check mobile reading and accessibility, then publish on request. Produce short social and Substack copy and a photocard when requested or useful; do not publish to external platforms without a request. Maintain the existing low-frequency editorial schedule. Never interpret this workflow as permission to generate or publish articles independently.

For the legacy archive, audit actual files; prioritize missing editions and visuals in manageable groups. No automatic translation, fabricated chart, generic graphic or empty placeholder may be represented as an editorially completed revision. Maintain an audit report of gaps. Do not change existing URLs or delete originals.

## Evidence-led, people-centred editorial approach

Apply this approach to every original article and substantive revision where relevant, without announcing a philosophical school or thinker as the editorial lens. Exception (owner decision, 9 December 2026): East Bengal Renaissance names the traditions that inform its historical method (Fanon; Marx and Engels; Subaltern Studies; Romila Thapar; Gramsci) on its method page only, `east-bengal-renaissance/method.html` and `method-en.html`, applied to the Bengal delta. Articles and section pages still argue from evidence and concrete conditions without naming schools or thinkers as the lens. Explain concrete conditions rather than relying on labels: historical context, resources, ownership, institutions, labour, social relationships, tensions, and how these change over time. Ask who makes decisions, who does the work, who benefits, who bears costs, and whether people have the freedom and resources to shape their lives. Examine workable alternatives, collective agency, human dignity, equitable access and ecological sustainability. Do not assume a conflict or causal relationship without evidence.

Use logical clarity, intellectual independence, compassion and disciplined skepticism. Test the strongest plausible competing explanations, including those that challenge the publication's own judgments. Distinguish established facts, uncertain claims, interpretation and normative recommendations. Do not imply that advocacy is neutral reporting; label analysis and opinion. Do not rewrite evidence to fit a conclusion, selectively omit relevant facts, or change quotations, archival records or third-party authored material. A source's identity or authority is not proof of a claim.

Mathematics requires valid deductions from stated assumptions; statistics requires sound design, estimation, uncertainty and interpretation; natural science requires empirical evidence and testable explanations. Apply social analysis only to relevant questions of access, institutions, applications or consequences, not to the validity of a theorem or empirical result. Preserve accurate names and titles in historical discussion, quotations and citations when they are the subject or necessary attribution, not as ideological branding.

For the archive, revise original articles in matched Bangla and English editions after reading the actual text; preserve original URLs, credits, references and publication dates. Record substantive updates transparently. Update public headings, summaries and metadata consistently when the framing changes. Never report a page as revised merely because a policy changed. Do not add generic ideological paragraphs to unrelated articles. Prioritize useful, manageable revisions over mass mechanical rewriting.


## Standing free-expression and safety standard

Apply this as a standing editorial and community-participation filter across East Bengal Renaissance, East Bengal Bijnan Parishad and The Commons Wire. Keep the publications' positions and editorial classifications transparent; openness to participation is not endorsement of a participant's views.

- Welcome good-faith disagreement, pointed criticism, questions and competing political, religious and social viewpoints. Do not exclude, reject or block a participant solely because they hold fascist or fascist-enabling views, or because an account is new, pseudonymous, private or locked. Consider participation case by case where safety or context requires it.
- Distinguish pseudonymity from impersonation or deception. Do not treat privacy alone as evidence of bad faith.
- Moderate conduct rather than viewpoint: threats of violence, calls or coordination for violence, targeted harassment, stalking, doxxing, impersonation, spam, coercion and block-evasion are grounds for removal or blocking. Do not equate sharp criticism, satire or offensive political disagreement by itself with a threat or harassment.
- Prefer evidence-led counterspeech to ideological exclusion. Critique specific claims, actions, organizations and policies; do not use “fascist” as a free-floating insult or label a person or group without explaining the evidence and criteria.
- Protect readers' ability to speak and respond, while making clear that a participant's presence is not an endorsement and that editorial platforms may remove conduct that breaches their published safety rules.
- When explaining U.S. free-speech principles, distinguish the First Amendment's limits on government from a private account's or publication's moderation choices. Do not claim the First Amendment guarantees a right to post on a private account.
- The line “I disapprove of what you say, but I will defend to the death your right to say it” is Evelyn Beatrice Hall's 1906 summary of Voltaire's attitude, not a verified verbatim Voltaire quotation. Attribute it accurately or paraphrase the principle without quotation marks.

Use this standard in future writing and revisions. Do not mass-rewrite unrelated historical content or turn a personal moderation preference into a site's public policy unless the user asks for that publication-level change.


## Indigenous-centred historical and anthropological analysis

Apply this filter to historical, anthropological, and Indigenous-related writing across East Bengal Renaissance, East Bengal Bijnan Parishad, and The Commons Wire. Use this guiding principle: “Study Indigenous history through the changing relations among land, labour, culture and state power, while allowing the people whose history is being studied to shape the questions, interpretation and use of the research.”

- Treat Indigenous peoples as diverse, changing political communities, not as timeless, isolated cultures or only as victims. Do not assume a single Indigenous worldview or speak for a whole community.
- Trace how land, labour, livelihood, customary institutions, culture, and state power interact and change over time. Identify who controls resources and decisions, who benefits, who bears costs, and how communities exercise agency.
- Where feasible, let community members and Indigenous scholars help shape research questions, source interpretation, terminology, and how findings are used. Respect community protocols, privacy, knowledge restrictions, and a community’s right to decline participation or sharing.
- Read state, colonial, legal, census, and administrative records critically and alongside community histories, oral accounts, languages, place names, customary practices, and other relevant sources. Identify gaps and unequal conditions of record-making; corroborate factual claims and distinguish evidence from interpretation.
- Do not reduce culture, spirituality, kinship, or customary law to economics alone; analyze how they shape social relations and material life. Do not assume that recognition of an identity by itself proves a specific land title, legal conclusion, or political claim.
- Name communities as they identify themselves where that information is available; explain contested state categories and relevant legal distinctions accurately. Preserve internal differences of class, gender, generation, region, religion, and political opinion.
- Apply this filter only where relevant. Do not insert generic Indigenous-history language into unrelated articles or use it as a substitute for sourcing, fact-checking, or consultation.
