import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from movimento_diario.core import chart_svg, demo_records, reminders, summarize
from movimento_diario.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")
KEYS = ["title", "subtitle", "ring", "minutes", "steps", "ringhint", "week",
        "totalmin", "activedays", "streak", "breaks", "reminders", "rembreaks",
        "remstretch", "remwater", "try", "tryhint", "analyze", "limits", "ok", "err"]


class TestMovimento(unittest.TestCase):
    def test_demo_week(self):
        s = summarize(demo_records())
        self.assertEqual(s["days_recorded"], 7)
        self.assertEqual(s["total_active_minutes"], 211)
        self.assertEqual(s["total_steps"], 44400)
        self.assertEqual(s["active_days"], 7)
        self.assertEqual(s["goal_days"], 4)
        self.assertEqual(s["streak_days"], 7)
        self.assertEqual(s["total_breaks"], 32)
        self.assertEqual(s["best_day"]["date"], "2026-12-13")
        self.assertEqual(s["last_day"]["ring_percent"], 93.3)

    def test_streak_breaks_on_gap_and_rest(self):
        recs = [
            {"date": "2026-12-01", "active_minutes": 20},
            {"date": "2026-12-02", "active_minutes": 20},
            {"date": "2026-12-04", "active_minutes": 20},
            {"date": "2026-12-05", "active_minutes": 0},
            {"date": "2026-12-06", "active_minutes": 20},
        ]
        s = summarize(recs)
        self.assertEqual(s["streak_days"], 2)
        self.assertEqual(s["active_days"], 4)

    def test_ring_caps_at_100_and_custom_goal(self):
        s = summarize([{"date": "2026-12-17", "active_minutes": 90}], goal_minutes=30)
        self.assertEqual(s["last_day"]["ring_percent"], 100.0)
        s2 = summarize([{"date": "2026-12-17", "active_minutes": 15}], goal_minutes=60)
        self.assertEqual(s2["last_day"]["ring_percent"], 25.0)

    def test_reminders_general_only(self):
        s = summarize([{"date": "2026-12-17", "active_minutes": 10, "breaks": 0,
                        "stretch_minutes": 0, "water_glasses": 0}])
        self.assertEqual(reminders(s), ["breaks", "stretch", "hydration"])
        self.assertEqual(reminders(summarize(demo_records())), [])

    def test_errors(self):
        with self.assertRaises(ValueError):
            summarize([])
        with self.assertRaises(ValueError):
            summarize([{"date": "17/12/2026", "active_minutes": 10}])
        with self.assertRaises(ValueError):
            summarize([{"date": "2026-12-17", "active_minutes": -5}])
        with self.assertRaises(ValueError):
            summarize([{"date": "2026-12-17"}, {"date": "2026-12-17"}])
        with self.assertRaises(ValueError):
            summarize(demo_records(), goal_minutes=0)

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_records()), chart_svg(demo_records()))
        self.assertIn("personal goal 30 min", chart_svg(demo_records()))

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1110-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(needle, PAGE)
        for key in KEYS:
            self.assertEqual(len(re.findall(r'(?<![A-Za-z])' + key + r':["\']', PAGE)), 3, key)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/semana.json"), encoding="utf-8") as fh:
            data = json.load(fh)
        s = summarize(data["records"], data.get("goal_minutes", 30))
        self.assertEqual(s["total_active_minutes"], 211)


if __name__ == "__main__":
    unittest.main()
