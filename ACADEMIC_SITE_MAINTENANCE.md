# Academic website maintenance — owner decision 21 December 2026

The one active professional site is https://hkikramul.github.io/. It is for biography, CV, research, manuscripts, professional presentations, teaching, statistics learning resources and the founding vision at /debabrata-basu/. Public-interest journalism, general science communication, philosophy, society and personal essays belong in the one editorial home, EBR. The historic personal writing and science paths are archival; keep them accessible and link EBR rather than maintaining separate public sites. Private trackers and drafts stay private. Update only meaningful verified academic milestones. Keep existing URLs, preserve manuscript version history and don't infer completion from planned events.

# Academic website maintenance

From 21 December 2026 the profile, research, talks, teaching and statistics index pages are written in Markdown in content/academic/ and built by tools/build-academic.py; do not hand-edit those five HTML files (see content/academic/README.md). They no longer load the legacy content-loader.js, so stale CMS JSON cannot overwrite the revised layout. The legacy editor continues to serve other existing content; its old academic fields do not control these pages.

Keep homepage updates limited to meaningful research/teaching milestones. Update accepted versus delivered status after events. Keep working schedules, tentative conference targets and unpublished protocols in private planning files; Google Calendar holds scheduled commitments. Review links and dates each semester. General public science is now an EBR section; specialist professional learning resources belong to the academic site.

Preserve manuscript version history on research.html. Do not infer completion from scheduled work.

## Audience and content ownership
Academic site: biography, CV, research projects/manuscripts, delivered/accepted research presentations, teaching appointments/philosophy/course handouts, seminar records and project-specific scholarly references.
Legacy learning archive (maintenance goes through the academic site): introductory lessons and interactive tools, graduate tutorial notes, conceptual method explainers, general biomedical learning pathway, educator reading guide, statistics reading and research collections. Maintain full learning resources only there and link from academic pages.
পূর্ববঙ্গ বিজ্ঞান পরিষদ static page layout/text is edited in HTML; lessons and searchable resources still load from content/learning/lessons.json and resources.json via app.js. Legacy CMS text fields do not control revised static pages.

## Resource discovery
The menu and footer of every academic page come from content/academic/site.json; Focus tools is linked in the footer. notes.html is the searchable Study Resources entry point; পূর্ববঙ্গ বিজ্ঞান পরিষদ keeps the full graduate tutorial content, linked directly from the index. When adding a resource, add a matching resource-item to the index with a descriptive title, topic, data-search keywords and direct file/reference links. Keep individual expert links accessible. Preserve existing URLs and anchors. Do not label dated seminars upcoming after their date without checking their status; a seminar record does not imply attendance.


## Consolidated publishing structure
PUBLISHING_GUIDE.md defines current content ownership. Public affairs, social essays, general books/culture and films belong to EBR. Debabrata Basu is an English-only section of পূর্ববঙ্গ বিজ্ঞান পরিষদ. Probash Watch belongs to EBR. Preserve old HTML redirects.
