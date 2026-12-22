"""Content-addressed URLs for the shared EBR publishing assets."""
import hashlib
from html.parser import HTMLParser
from pathlib import Path


def asset_url(root: Path, path: str) -> str:
    """Use file bytes so CSS/JS edits invalidate cached URLs on the next build."""
    digest = hashlib.sha256((root / path).read_bytes()).hexdigest()[:12]
    return f"/{path}?v={digest}"


class VisualMarkers(HTMLParser):
    """Find actual visual elements, including older class-only figures."""
    def __init__(self):
        super().__init__()
        self.visual = False
        self.calculator = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = (attrs.get("class") or "").split()
        if "data-editorial-visual" in attrs or (tag == "figure" and "editorial-visual" in classes):
            self.visual = True
        if "data-ev-calculator" in attrs:
            self.visual = True
            self.calculator = True

    handle_startendtag = handle_starttag


def visual_assets(root: Path, markup: str) -> str:
    """Include visual assets after the site stylesheet, even for class-only figures."""
    markers = VisualMarkers()
    markers.feed(markup)
    markers.close()
    tags = []
    if markers.visual:
        url = asset_url(root, "assets/editorial-visuals.css")
        tags.append(f'<link rel="stylesheet" href="{url}">')
    if markers.calculator:
        url = asset_url(root, "assets/editorial-visuals.js")
        tags.append(f'<script defer src="{url}"></script>')
    return "".join(tags)
