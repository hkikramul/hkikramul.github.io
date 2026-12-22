"""Content-addressed URLs for the shared EBR publishing assets."""
import hashlib
import re
from pathlib import Path


def asset_url(root: Path, path: str) -> str:
    """Use file bytes so CSS/JS edits invalidate cached URLs on the next build."""
    digest = hashlib.sha256((root / path).read_bytes()).hexdigest()[:12]
    return f"/{path}?v={digest}"


def visual_assets(root: Path, markup: str) -> str:
    """Include assets for both authored HTML figures and expanded Markdown figures."""
    tags = []
    if re.search(r"\bdata-editorial-visual\s*=", markup, re.I):
        url = asset_url(root, "assets/editorial-visuals.css")
        tags.append(f'<link rel="stylesheet" href="{url}">')
    if re.search(r"\bdata-ev-calculator\s*=", markup, re.I):
        url = asset_url(root, "assets/editorial-visuals.js")
        tags.append(f'<script defer src="{url}"></script>')
    return "".join(tags)
