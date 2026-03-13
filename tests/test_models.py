import unittest
import numpy as np
from models.discrete import Binomial, Poisson
from models.continuous import Normal, Exponencial

class TestDistributions(unittest.TestCase):
    
    def test_binomial_basic(self):
        n, p = 10, 0.5
        dist = Binomial(n, p)
        self.assertEqual(dist.name, "Binomial")
        # Mean of Binomial is n*p
        self.assertAlmostEqual(dist.moments[0], 5.0)
        self.assertTrue(len(dist.domain) > 0)
        self.assertAlmostEqual(np.sum(dist.fmp), 1.0, places=4)

    def test_normal_basic(self):
        mu, sigma = 0, 1
        dist = Normal(mu, sigma)
        self.assertEqual(dist.name, "Normal")
        self.assertAlmostEqual(dist.moments[0], 0.0)
        self.assertAlmostEqual(dist.moments[1], 1.0)
        # Verify domain is centered around mu
        self.assertTrue(dist.domain[0] < 0 < dist.domain[-1])

    def test_poisson_logic(self):
        mu = 4.0
        dist = Poisson(mu)
        self.assertAlmostEqual(dist.moments[0], 4.0)
        self.assertAlmostEqual(dist.moments[1], 4.0)

    def test_exponencial_logic(self):
        lambd = 2.0
        dist = Exponencial(lambd)
        # Mean is 1/lambda = 0.5
        self.assertAlmostEqual(dist.moments[0], 0.5)

    def test_bernoulli_logic(self):
        from models.discrete import Bernoulli
        dist = Bernoulli(0.3)
        self.assertAlmostEqual(dist.moments[0], 0.3)
        self.assertAlmostEqual(dist.moments[1], 0.3 * 0.7)

    def test_chi2_logic(self):
        from models.continuous import ChiCuadrado
        dist = ChiCuadrado(5)
        self.assertAlmostEqual(dist.moments[0], 5.0)
        self.assertAlmostEqual(dist.moments[1], 10.0)

if __name__ == '__main__':
    unittest.main()
