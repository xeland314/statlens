import unittest
from models.intervals import ConfidenceIntervals

class TestIntervals(unittest.TestCase):
    def test_mean_z(self):
        # x_bar=100, sigma=15, n=25, conf=0.95 -> Z=1.96
        # me = 1.96 * (15/5) = 1.96 * 3 = 5.88
        lower, upper, score = ConfidenceIntervals.mean_z(100, 15, 25, 0.95)
        self.assertAlmostEqual(score, 1.9599639, places=4)
        self.assertAlmostEqual(lower, 94.1201, places=3)
        self.assertAlmostEqual(upper, 105.8799, places=3)

    def test_proportion_z(self):
        # phat=0.5, n=100, conf=0.95
        # me = 1.96 * sqrt(0.25/100) = 1.96 * 0.05 = 0.098
        lower, upper, score = ConfidenceIntervals.proportion_z(0.5, 100, 0.95)
        self.assertAlmostEqual(lower, 0.402, places=3)
        self.assertAlmostEqual(upper, 0.598, places=3)

    def test_variance_chi2(self):
        # s2=1, n=20, conf=0.95, df=19
        # chi2_low (0.025, 19) = 8.907, chi2_high (0.975, 19) = 32.852
        lower, upper, c_low, c_high = ConfidenceIntervals.variance_chi2(1.0, 20, 0.95)
        self.assertAlmostEqual(c_low, 8.9065, places=3)
        self.assertAlmostEqual(c_high, 32.8523, places=3)
        self.assertAlmostEqual(lower, 19/32.8523, places=3)
        self.assertAlmostEqual(upper, 19/8.9065, places=3)

if __name__ == '__main__':
    unittest.main()
