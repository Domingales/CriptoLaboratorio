import unittest
from research.filter_reporting import evaluation_window

class ReviewWindowTests(unittest.TestCase):
    def test_extended_source_is_distinct_from_registered_period(self):
        registered = {"review_period": "2025-01-01 to 2026-09-30"}
        source = {"holdout_start": "2025-01-01T00:00:00Z",
                  "source_end_exclusive": "2026-12-01T00:00:00Z"}
        events = [{"period": "validation", "time": 0},
                  {"period": "holdout", "time": 1793491200000},
                  {"period": "holdout", "time": 1796083200000}]
        result = evaluation_window(registered, source, events)
        self.assertEqual(result["registered_review_period"], registered["review_period"])
        self.assertEqual(result["source_end_exclusive"], "2026-12-01T00:00:00Z")
        self.assertEqual(result["first_holdout_decision_utc"], "2026-11-01T00:00:00+00:00")
        self.assertEqual(result["last_holdout_decision_utc"], "2026-12-01T00:00:00+00:00")
        self.assertEqual(result["holdout_events"], 2)
        self.assertEqual(registered, {"review_period": "2025-01-01 to 2026-09-30"})

    def test_empty_review_does_not_invent_coverage(self):
        result = evaluation_window({"review_period": "registered"},
                                   {"holdout_start": "start", "source_end_exclusive": "end"},
                                   [{"period": "validation", "time": 0}])
        self.assertIsNone(result["first_holdout_decision_utc"])
        self.assertIsNone(result["last_holdout_decision_utc"])
        self.assertEqual(result["holdout_events"], 0)

if __name__ == "__main__":
    unittest.main()
