import json
import unittest
from ebr_visuals import expand_visuals, figure

def fenced(spec):
    return "```ebr-visual\n" + json.dumps(spec) + "\n```\n"

class VisualTests(unittest.TestCase):
    def test_legacy_and_code_unchanged(self):
        source = '<figure class="editorial-visual">Old</figure>\n````markdown\n```ebr-visual\nnot json\n```\n````\n'
        self.assertEqual(expand_visuals(source, "en"), (source, []))

    def test_all_static_types(self):
        for kind in ("timeline", "process", "comparison"):
            s = dict(type=kind, title="Title", caption="Source & limit", items=[["A", "<script>"], ["B", "Detail"]])
            markup, sig = figure(s, "en")
            self.assertIn("&lt;script&gt;", markup)
            self.assertIn("Source &amp; limit", markup)
            self.assertEqual(sig, (kind, 2))
            self.assertNotIn("<script>", markup)

    def test_bars(self):
        s = dict(type="bars", title="Title", unit="hours", caption="Example", items=[["A", 2], ["B", 5]])
        html, sig = expand_visuals(fenced(s), "bn")
        self.assertIn("width:40.000000%", html)
        self.assertIn("২", html)
        self.assertEqual(sig, [("bars", (2, 5))])
        s["items"][0][1] = -1
        with self.assertRaises(ValueError):
            figure(s, "en")

    def test_burden(self):
        s = dict(type="burden",title="Illustration",caption="Not observed",visits=3,fare=150,income=600,fees=200)
        html, sig = figure(s, "en")
        self.assertIn("৳2,450", html)
        self.assertIn("data-ev-calculator", html)
        self.assertIn("<noscript>", html)
        self.assertEqual(sig, ("burden", (3,150,600,200)))

    def test_bad_input(self):
        for source in ["```ebr-visual\n{}", "```ebr-visual\nnot json\n```\n", fenced({"type":"bars","title":"x","caption":"x","items":[]})]:
            with self.assertRaises(ValueError):
                expand_visuals(source, "en")

if __name__ == "__main__":
    unittest.main()
