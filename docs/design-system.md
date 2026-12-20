# Network design layer (December 2026)

`/assets/design/network.css` is the last stylesheet on every East Bengal Renaissance (`data-site="ebr"`) and East Bengal Bijnan Parishad (`data-site="bp"`) page. It sets typography, colour, spacing, navigation and dark mode on top of the older page styles, without changing content, data visuals or app logic.

- New page: run `python3 scripts/apply_design_system.py` after adding it. The script is idempotent and skips forwarding pages, `admin/` and the Probash Watch app.
- Typefaces (all SIL OFL, self-hosted): Source Serif 4 and Source Sans 3 for Latin text (`assets/design/fonts`), Noto Serif Bengali and Noto Sans Bengali for Bangla (`assets/fonts`).
- EBR reads as a research institute: serif headings and body, river green with a clay accent. Bijnan Parishad reads as public science: sans-serif headings and body, blue-green with a meadow accent.
- Dark mode follows the reader's system setting. Charts and editorial visuals keep their light panel in dark mode so their original colours stay readable.
- Change the look by editing the tokens at the top of network.css, then bump `VERSION` in the script and rerun it so browsers fetch the new file.

## Calm reading revision (December 2026)
- Pages are white with neutral near-black text (#1a1a1a); colour is kept for links, kickers and small labels.
- Bangla body text uses Noto Sans Bengali for easier screen reading; EBR keeps serif headings.
- Tool rows (install, search, reading list, save, offline, RSS) are small grey text links, not boxed buttons.
- Legacy filled cards and dark hero banners are shown as plain light cards.
- Dark mode uses neutral greys; chart panels stay light with dark text. A Playwright contrast audit over every EBR/BP page found no text below 3:1 in light or dark mode after this pass.

## International publication theme (December 2026)
- Layout follows the conventions of major think tanks (EBR) and science magazines (BP): full-width coloured masthead band with white wordmark and navigation, a centred 1200px page, a light hero band, section headings with a thick coloured rule, and a three-column card grid. Own colours and type; no other publication's branding.
- Band colours: EBR #123a32 / #0d2c26, BP #0c4450 / #08343d. Text on the band is white (contrast above 9:1).
