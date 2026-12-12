# Keeping these sites free and online permanently

The owner, Md. Ikramul Haq Khan, wants his websites to stay free for everyone
to read, including after his death. This file says where copies are kept and
what a successor should do. The Commons Wire has its own PRESERVATION.md in
https://github.com/hkikramul/the-commons-wire.

## Addresses (no paid domain involved)

- Academic profile: https://hkikramul.github.io/
- East Bengal Renaissance: https://hkikramul.github.io/east-bengal-renaissance/
- East Bengal Bijnan Parishad (পূর্ববঙ্গ বিজ্ঞান পরিষদ): https://hkikramul.github.io/bijnan-parishad/
- Source and full history: https://github.com/hkikramul/hkikramul.github.io

These addresses are free and last as long as the GitHub account exists.
Pages that link to https://thecommonswire.com/ (for example `/lokbani/` and
`/yellow-journalism/`) should be switched to
https://hkikramul.github.io/the-commons-wire/ if that domain lapses.

## Before switching on Zenodo for this repository

Zenodo publishes everything in the repository as one open record. This
repository also holds personal records (transcripts, CVs, certificates) and
third-party files (for example a book in `east-bengal-renaissance/books/`).
Decide which of these should stay out of a permanent public archive, and
remove or replace them first. Third-party material keeps its own rights; see
ASSET_RIGHTS.md.

## Who may give permission after the owner's death

The license already lets anyone copy and share the work free of charge, word
for word, for non-commercial purposes, with credit. Some uses need written
permission: commercial use, and translations or other altered versions.

While Md. Ikramul Haq Khan is alive, he gives that permission. After his
death, or if he can no longer act, permission may be given by his literary
executor:

- **Literary executor:** _(name to be added by the owner)_
- **How to reach them:** _(contact to be added by the owner)_

If no executor is named here, or none can be reached, the license terms still
apply as written: the work stays free to read, copy and share for
non-commercial purposes.

## Archive copies (all free, none depend on a paid domain)

| Where | What it keeps | How it is kept up to date |
|---|---|---|
| GitHub Pages | The live site | Served from this repository |
| Internet Archive, Wayback Machine (https://web.archive.org/) | Snapshots of each page | `.github/workflows/archive.yml`: changed pages after each update, every page each quarter |
| Software Heritage (https://archive.softwareheritage.org/) | The whole repository with its history | Same workflow asks it to archive the repository |
| Zenodo, run by CERN (https://zenodo.org/) | A complete, downloadable copy with a citable DOI | `.github/workflows/snapshot.yml` makes a release each quarter if the site changed; Zenodo copies every release once the repository is switched on there |

Every archived copy holds all pages, images and documents as plain files that
any browser can open. Many links on this site start with `/`, so to browse a
downloaded copy with working navigation, serve the folder at its root, for
example with `python3 -m http.server` and http://localhost:8000/.

## What the owner needs to do once

1. **Name a GitHub successor.** GitHub → Settings → Account → Successor
   settings. The successor can take over this repository after the owner's
   death (GitHub asks for a death certificate).
2. **Switch the repository on in Zenodo.** Sign in at https://zenodo.org with
   GitHub, open the GitHub page in Zenodo, and turn on this repository. Then
   run the "Quarterly snapshot release" workflow once from the Actions tab to
   create the first DOI. Add the DOI badge to README.md.
3. **Fill in the literary executor above.**
4. Optional: tell the executor and the GitHub successor where this file is.

## What a successor should do

- Leave the repository **public** and do not delete it. Archiving it in GitHub
  (Settings → Archive this repository) keeps it online and read-only.
- Keep the Actions workflows switched on if you can; they keep the archive
  copies current. GitHub pauses scheduled workflows after 60 days without
  activity: re-enable them from the Actions tab, or rely on the copies already
  made.
- Do not change the license to a more restrictive one.
