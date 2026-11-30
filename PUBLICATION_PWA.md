# Publication web apps (PWA)
Both publication directories have independent web app manifests, icons, scoped service workers and reading lists. The academic portfolio is not converted.
- Homepage: Install app, Search articles, Reading list, RSS.
- Existing articles use /assets/publication-share.js, which loads /assets/publication-app.js; include the shared stylesheet and script when publishing new articles.
- Offline saving is opt-in. Local article HTML and eligible local assets are cached; external media, remote fonts or interactive widgets may be unavailable offline. Browser storage may be cleared/evicted. Reading lists are local to the device and publication. Removing an offline item deletes its HTML, not reusable cached assets.
- Network-first article navigation avoids serving stale articles when online. Core cache versions are per publication; saved cache is kept across core upgrades.
- Install guidance: Android Chrome menu, iOS Safari Share > Add to Home Screen, Chrome/Edge desktop install, macOS Safari File > Add to Dock where supported. No native app-store distribution.
- RSS and search are static files. After adding or changing articles, run `python3 tools/rebuild-publication-index.py` in a local checkout (Python 3.9+); commit the updated article-index.json and feed.xml for both sites along with new articles. Search also reads new homepage links live. Feed entries without documented publication dates omit pubDate rather than invent a date.
- No changes to GitHub Pages deployment settings, third-party analytics, accounts, push notifications or ads.
- Testing after deployment: open each home in a supported browser, install, open an article, save it offline, disconnect, reopen from reading list, reconnect, remove saved item, verify search and RSS.
