import unittest
import numpy as np
from qscan import association, detector, metrics, similarity


class ScoringTests(unittest.TestCase):
    def test_fixed_false_alert_budget(self):
        result = metrics.at_budget([0, 0, 1, 1], [1, 2, 2, 3], 0)
        self.assertEqual((result["tp"], result["fp"]), (1, 0))

    def test_ensemble_clipping(self):
        parts = [dict(signal=k, threshold=0, scale=1, weight=0.5) for k in ("a", "b")]
        np.testing.assert_allclose(detector.mix_scores({"a": [100], "b": [-2]}, parts), [1])

    def test_tied_auc(self):
        self.assertEqual(metrics.auc([0, 1], [1, 1]), 0.5)


if __name__ == "__main__":
    unittest.main()
