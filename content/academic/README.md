# Academic site: how to edit

| Page | File |
|---|---|
| Home | `index.md` |
| Research | `research.md` |
| Talks | `presentations.md` |
| Teaching | `teaching.md` |
| Notes | `statistics.md` |

1. Edit the file and commit to `main`. The "Build East Bengal Renaissance" workflow also builds these pages.
2. Or run `python3 tools/build-academic.py` and commit the result.

- A new research project or talk: copy an existing `### Title` block. The line in `*single stars*` under the title is its status or date.
- `{#some-id}` after a title keeps its web address (`research.html#some-id`). Leave existing ones as they are; other pages link to them.
- New CV: replace `assets/CV_Khan_MIH_Updated.pdf` under the same name.
- Menu, footer and the older pages that share them: `site.json`.
- Look: `/academic.css`.
- Keep planned, accepted and delivered work clearly labelled.
