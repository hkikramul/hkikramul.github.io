import tempfile
import unittest
from pathlib import Path

from ebr_assets import asset_url, visual_assets


class AssetTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "assets").mkdir()
        for name in ("editorial-visuals.css", "editorial-visuals.js"):
            (self.root / "assets" / name).write_text("original", encoding="utf-8")

    def test_asset_changes_change_url(self):
        path = "assets/editorial-visuals.css"
        before = asset_url(self.root, path)
        self.assertEqual(before, asset_url(self.root, path))
        (self.root / path).write_text("updated", encoding="utf-8")
        self.assertNotEqual(before, asset_url(self.root, path))

    def test_conditional_assets(self):
        self.assertEqual(visual_assets(self.root, "<p>Text</p>"), "")
        css = visual_assets(self.root, '<figure data-editorial-visual="chart"></figure>')
        self.assertIn("editorial-visuals.css?v=", css)
        self.assertNotIn(".js", css)
        both = visual_assets(self.root, "<figure data-editorial-visual='calculator' data-ev-calculator='burden'></figure>")
        self.assertIn("editorial-visuals.css?v=", both)
        self.assertIn("editorial-visuals.js?v=", both)

    def test_class_only_figures_and_escaped_examples(self):
        self.assertIn("editorial-visuals.css?v=", visual_assets(
            self.root, '<figure class="editorial-visual ev-story"><figcaption>Caption</figcaption></figure>'))
        self.assertEqual(visual_assets(self.root, '&lt;figure data-editorial-visual="chart"&gt;'), "")
        self.assertIn("editorial-visuals.js?v=", visual_assets(
            self.root, '<div data-ev-calculator="burden"></div>'))

    def test_missing_asset_fails_build(self):
        (self.root / "assets/editorial-visuals.css").unlink()
        with self.assertRaises(FileNotFoundError):
            visual_assets(self.root, '<figure data-editorial-visual="chart"></figure>')


if __name__ == "__main__":
    unittest.main()
