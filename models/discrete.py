from scipy import stats
import numpy as np
from .base import Distribution

class Binomial(Distribution):
    def __init__(self, n: int, p: float):
        super().__init__("Binomial", (n, p))
        self._calculate_fmp_cdf()
        self._calculate_plotting_ranges()
        self._calculate_moments()

    def _calculate_fmp_cdf(self) -> None:
        self._dist_obj = stats.binom(self.parameters[0], self.parameters[1])
        # Find a reasonable domain for visualization
        start = int(self._dist_obj.ppf(0.0001))
        end = int(self._dist_obj.ppf(0.9999)) + 1
        self._domain = np.arange(start, end)
        self._fmp = self._dist_obj.pmf(self._domain)
        self._cdf = self._dist_obj.cdf(self._domain)

    def _calculate_plotting_ranges(self) -> None:
        if self._domain is None or len(self._domain) == 0:
            return
            
        xmin, xmax = np.min(self._domain), np.max(self._domain)
        ymax = np.max(self._fmp) if self._fmp is not None else 1
        
        self._axes_fmp = [xmin - 0.5, xmax + 0.5, 0, ymax + 0.05]
        self._axes_cdf = [xmin - 0.5, xmax + 0.5, 0, 1.05]

class Poisson(Distribution):
    def __init__(self, mu: float):
        super().__init__("Poisson", (mu,))
        self._calculate_fmp_cdf()
        self._calculate_plotting_ranges()
        self._calculate_moments()

    def _calculate_fmp_cdf(self) -> None:
        self._dist_obj = stats.poisson(self.parameters[0])
        start = int(self._dist_obj.ppf(0.0001))
        end = int(self._dist_obj.ppf(0.9999)) + 1
        self._domain = np.arange(start, end)
        self._fmp = self._dist_obj.pmf(self._domain)
        self._cdf = self._dist_obj.cdf(self._domain)

    def _calculate_plotting_ranges(self) -> None:
        if self._domain is None or len(self._domain) == 0:
            return
            
        xmin, xmax = np.min(self._domain), np.max(self._domain)
        ymax = np.max(self._fmp) if self._fmp is not None else 1
        
        self._axes_fmp = [xmin - 0.5, xmax + 0.5, 0, ymax + 0.05]
        self._axes_cdf = [xmin - 0.5, xmax + 0.5, 0, 1.05]

class Bernoulli(Distribution):
    def __init__(self, p: float):
        super().__init__("Bernoulli", (p,))
        self._calculate_fmp_cdf()
        self._calculate_plotting_ranges()
        self._calculate_moments()

    def _calculate_fmp_cdf(self) -> None:
        self._dist_obj = stats.bernoulli(self.parameters[0])
        self._domain = np.array([0, 1])
        self._fmp = self._dist_obj.pmf(self._domain)
        self._cdf = self._dist_obj.cdf(self._domain)

    def _calculate_plotting_ranges(self) -> None:
        self._axes_fmp = [-0.5, 1.5, 0, 1.1]
        self._axes_cdf = [-0.5, 1.5, 0, 1.1]

class GeometricaI(Distribution):
    """Geometric distribution (number of failures before first success)."""
    def __init__(self, p: float):
        super().__init__("Geométrica I", (p,))
        self._calculate_fmp_cdf()
        self._calculate_plotting_ranges()
        self._calculate_moments()

    def _calculate_fmp_cdf(self) -> None:
        self._dist_obj = stats.geom(self.parameters[0])
        end = int(self._dist_obj.ppf(0.999))
        self._domain = np.arange(0, end)
        self._fmp = self._dist_obj.pmf(self._domain + 1)
        self._cdf = self._dist_obj.cdf(self._domain + 1)

    def _calculate_plotting_ranges(self) -> None:
        xmax = np.max(self._domain)
        ymax = np.max(self._fmp)
        self._axes_fmp = [-0.5, xmax + 0.5, 0, ymax * 1.1]
        self._axes_cdf = [-0.5, xmax + 0.5, 0, 1.1]

class GeometricaII(Distribution):
    """Geometric distribution (number of trials until first success)."""
    def __init__(self, p: float):
        super().__init__("Geométrica II", (p,))
        self._calculate_fmp_cdf()
        self._calculate_plotting_ranges()
        self._calculate_moments()

    def _calculate_fmp_cdf(self) -> None:
        self._dist_obj = stats.geom(self.parameters[0])
        end = int(self._dist_obj.ppf(0.999))
        self._domain = np.arange(1, end + 1)
        self._fmp = self._dist_obj.pmf(self._domain)
        self._cdf = self._dist_obj.cdf(self._domain)

    def _calculate_plotting_ranges(self) -> None:
        xmax = np.max(self._domain)
        ymax = np.max(self._fmp)
        self._axes_fmp = [0.5, xmax + 0.5, 0, ymax * 1.1]
        self._axes_cdf = [0.5, xmax + 0.5, 0, 1.1]

class BinomialNegativaI(Distribution):
    def __init__(self, k: int, p: float):
        super().__init__("Binomial Negativa I", (k, p))
        self._calculate_fmp_cdf()
        self._calculate_plotting_ranges()
        self._calculate_moments()

    def _calculate_fmp_cdf(self) -> None:
        self._dist_obj = stats.nbinom(self.parameters[0], self.parameters[1])
        end = int(self._dist_obj.ppf(0.999))
        self._domain = np.arange(0, end + 1)
        self._fmp = self._dist_obj.pmf(self._domain)
        self._cdf = self._dist_obj.cdf(self._domain)

    def _calculate_plotting_ranges(self) -> None:
        xmax = np.max(self._domain)
        ymax = np.max(self._fmp)
        self._axes_fmp = [-0.5, xmax + 0.5, 0, ymax * 1.1]
        self._axes_cdf = [-0.5, xmax + 0.5, 0, 1.1]
