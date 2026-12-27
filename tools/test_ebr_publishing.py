"""Regression tests for the article shell and visual asset refresh."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("ebr_builder", Path(__file__).with_name("build-ebr.py"))
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


class PublishingTests(unittest.TestCase):
    def test_visual_styles_follow_site_styles_and_refresh(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            site = root / builder.BASE.strip("/") / "site.css"
            visual = root / "assets/editorial-visuals.css"
            script = root / "assets/editorial-visuals.js"
            for path in (site, visual, script):
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("original", encoding="utf-8")
            original_root = builder.ROOT
            try:
                builder.ROOT = root
                body = ('<main><div class="ebr-body"><figure class="editorial-visual">'
                        '<div data-ev-calculator="burden">Example</div>'
                        '<figcaption>Source</figcaption></figure></div></main>')

                def render():
                    return builder.shell("bn", title="Example", desc="Summary",
                                         path="example.html", main=body, kind="article")

                before = render()
                self.assertLess(before.index("/site.css?v="), before.index("/editorial-visuals.css?v="))
                self.assertIn("/editorial-visuals.js?v=", before)
                self.assertIn(body, before)
                visual.write_text("updated visual styles", encoding="utf-8")
                after = render()
                self.assertNotEqual(before, after)
                self.assertIn(body, after)
                self.assertIn(builder.asset_url(root, "assets/editorial-visuals.css"), after)
                script.write_text("updated controls", encoding="utf-8")
                self.assertIn(builder.asset_url(root, "assets/editorial-visuals.js"), render())
                self.assertNotEqual(after, render())
            finally:
                builder.ROOT = original_root

    def test_curated_home_uses_reading_paths_not_latest_feed(self):
        for lang in ("bn", "en"):
            page = builder.home_main(lang)
            self.assertEqual(page.count('class="ebr-path"'), 8)
            self.assertIn('id="reading-paths"', page)
            self.assertIn('reading.html#porashona-bd', page)
            self.assertIn(f'archive{builder.suffix(lang)}.html', page)
            self.assertNotIn('class="ebr-list"', page)
            self.assertNotIn('class="ebr-pager"', page)

    def test_plain_article_has_no_visual_dependencies(self):
        page = builder.shell("en", title="Example", desc="Summary", path="example.html",
                             main="<main><p>Text</p></main>")
        self.assertNotIn("editorial-visuals", page)


if __name__ == "__main__":
    unittest.main()
