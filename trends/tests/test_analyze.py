"""Logic tests on a tiny synthetic fixture. Fixture rows are fake and never reach the dashboard."""

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import analyze  # noqa: E402

CFG = json.loads((Path(__file__).resolve().parents[1] / "config.json").read_text())


def item(uid, source, title, day, upvotes=None, views=None, comments=None):
    return {"uid": uid, "source": source, "title": title, "url": f"https://example.test/{uid}",
            "published_at": f"2026-01-{day:02d}T12:00:00Z", "clusters": ["automation"],
            "community": "test", "metrics": {"upvotes": upvotes, "views": views,
                                              "comments": comments, "likes": None}}


RAW = {"fetched_at": "2026-01-30T12:00:00Z", "window_start": "2025-12-31T12:00:00Z", "items": [
    item("r1", "hn", "n8n workflow for invoice processing", 29, upvotes=500, comments=40),
    item("r2", "hn", "My n8n workflow keeps failing?", 28, upvotes=50, comments=12),
    item("r3", "hn", "How do I start with n8n workflow automation?", 27, upvotes=5, comments=3),
    item("h1", "hn", "Show HN: open source n8n workflow templates", 26, upvotes=120, comments=30),
    item("g1", "gnews", "Startup raises $20M for n8n workflow tools", 10),
    item("y1", "youtube", "Zapier vs Make in 2026", 5, views=10000),
    item("r4", "hn", "Zapier vs Make for a small agency?", 4, upvotes=20),
    item("r5", "hn", "Moving from Zapier vs Make pricing", 3, upvotes=10),
    item("r7", "hn", "Startups keep cutting costs", 2, upvotes=3),
    item("r8", "hn", "Tips for cutting costs in ops", 2, upvotes=4),
    item("r9", "hn", "Cutting costs with local models", 2, upvotes=9),
    item("r6", "hn", "How do I start with n8n workflow?", 29, upvotes=8),
    item("s1", "stackexchange", "n8n webhook node returns 404 behind nginx", 20, views=150),
]}


class AnalyzeTest(unittest.TestCase):
    def setUp(self):
        self.a = analyze.Analyzer(json.loads(json.dumps(RAW)), CFG)

    def test_window_filters_by_date(self):
        items, _ = self.a.window_items(7)
        self.assertEqual({i["uid"] for i in items}, {"r1", "r2", "r3", "h1", "r6"})

    def test_longer_phrase_absorbs_shorter(self):
        rows, _ = self.a.topics(30)
        keys = {r["key"] for r in rows}
        self.assertIn("n8n workflow", keys)
        self.assertNotIn("n8n", keys)  # covered >= 80% by "n8n workflow"
        self.assertIn("zapier", keys)

    def test_common_single_word_is_not_a_topic(self):
        rows, _ = self.a.topics(30)
        keys = {r["key"] for r in rows}
        self.assertNotIn("cutting", keys)      # common lowercase word
        self.assertIn("cutting cost", keys)    # but the phrase is kept

    def test_missing_metrics_lower_coverage_not_invented(self):
        rows, ev = self.a.topics(30)
        t = next(r for r in rows if r["key"] == "n8n workflow")
        self.assertEqual(t["mentions"], 6)
        self.assertAlmostEqual(t["metric_coverage"], 5 / 6, places=3)
        g = next(e for e in ev if e["key"] == "n8n workflow" and e["source"] == "Google News")
        self.assertIsNone(g["metric_value"])
        self.assertIsNone(g["engagement_pct"])

    def test_score_is_sum_of_parts_and_ranked(self):
        rows, _ = self.a.topics(30)
        for r in rows:
            parts = sum(r[f"{k}_part"] for k in analyze.WEIGHTS)
            self.assertAlmostEqual(r["score"], round(parts, 1), places=1)
        self.assertEqual(rows[0]["key"], "n8n workflow")
        self.assertEqual([r["rank"] for r in rows], list(range(1, len(rows) + 1)))

    def test_stackexchange_posts_count_as_questions(self):
        rows, ev = self.a.questions(30)
        self.assertIn("s1", {e["url"].rsplit("/", 1)[1] for e in ev})

    def test_questions_grouped(self):
        rows, ev = self.a.questions(30)
        top = rows[0]
        self.assertEqual(top["times_asked"], 2)  # r3 + r6 grouped
        self.assertTrue(all(e["url"].startswith("https://") for e in ev))
        self.assertFalse(any("Google News" in r["sources"] for r in rows))


if __name__ == "__main__":
    unittest.main()


class ResearchTest(unittest.TestCase):
    def test_research_is_listed_but_never_scored(self):
        raw = json.loads(json.dumps(RAW))
        for n, t in enumerate(["n8n workflow survey: 40% of firms automate", "n8n workflow report",
                               "n8n workflow outlook", "Senior Manager, n8n workflow - Sydney"]):
            raw["items"].append(item(f"x{n}", "research", t, 29))
        a = analyze.Analyzer(raw, CFG)
        rows, ev = a.topics(30)
        top = next(r for r in rows if r["key"] == "n8n workflow")
        self.assertEqual(top["mentions"], 6)                     # unchanged by research rows
        self.assertNotIn("Research publishers", top["sources"])
        res = a.research(30)
        self.assertEqual(len(res), 3)                            # job ad filtered out
        self.assertEqual(sum(r["has_figure"] for r in res), 1)   # "40%"
        self.assertTrue(all(r["metric"] == "none (missing)" for r in res))
