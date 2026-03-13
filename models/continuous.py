from scipy import stats
import numpy as np
from typing import Tuple
from .base import Distribution

class ContinuousDistribution(Distribution):
    def get_probability(self, x: float, operator: str) -> float:
        if not self._dist_obj: return 0.0
        if operator == "==":
            return 0.0
        elif operator in ["<", "<="]:
            return float(self._dist_obj.cdf(x))
        elif operator in [">", ">="]:
            return float(self._dist_obj.sf(x))
        return 0.0

    def get_highlight_data(self, x: float, operator: str) -> Tuple[np.ndarray, np.ndarray]:
        if self._domain is None: return np.array([]), np.array([])
        
        if operator in ["<", "<="]:
            mask = (self._domain <= x)
        elif operator in [">", ">="]:
            mask = (self._domain >= x)
        else:
            mask = np.zeros_like(self._domain, dtype=bool)
            
        return self._domain[mask], self._fmp[mask]

    def get_quantile(self, q: float) -> float:
        if not self._dist_obj: return 0.0
        return float(self._dist_obj.ppf(q))

class Normal(ContinuousDistribution):
    def __init__(self, mu: float, sigma: float):
        super().__init__("Normal", (mu, sigma))
        self._calculate_fmp_cdf()
        self._calculate_plotting_ranges()
        self._calculate_moments()

    def _calculate_fmp_cdf(self) -> None:
        self._dist_obj = stats.norm(loc=self.parameters[0], scale=self.parameters[1])
        start = self._dist_obj.ppf(0.0001)
        end = self._dist_obj.ppf(0.9999)
        self._domain = np.linspace(start, end, 200)
        self._fmp = self._dist_obj.pdf(self._domain)
        self._cdf = self._dist_obj.cdf(self._domain)

    def _calculate_plotting_ranges(self) -> None:
        if self._domain is None or len(self._domain) == 0:
            return
            
        xmin, xmax = np.min(self._domain), np.max(self._domain)
        ymax = np.max(self._fmp) if self._fmp is not None else 1
        
        self._axes_fmp = [xmin - 0.1, xmax + 0.1, 0, ymax * 1.1]
        self._axes_cdf = [xmin - 0.1, xmax + 0.1, 0, 1.05]

class Exponencial(ContinuousDistribution):
    def __init__(self, lambd: float):
        # Scipy expon uses scale = 1/lambda
        super().__init__("Exponencial", (lambd,))
        self._calculate_fmp_cdf()
        self._calculate_plotting_ranges()
        self._calculate_moments()

    def _calculate_fmp_cdf(self) -> None:
        self._dist_obj = stats.expon(scale=1.0/self.parameters[0])
        start = self._dist_obj.ppf(0)
        end = self._dist_obj.ppf(0.999)
        self._domain = np.linspace(start, end, 200)
        self._fmp = self._dist_obj.pdf(self._domain)
        self._cdf = self._dist_obj.cdf(self._domain)

    def _calculate_plotting_ranges(self) -> None:
        if self._domain is None or len(self._domain) == 0:
            return
            
        xmin, xmax = np.min(self._domain), np.max(self._domain)
        ymax = np.max(self._fmp) if self._fmp is not None else 1
        
        self._axes_fmp = [xmin, xmax, 0, ymax * 1.1]
        self._axes_cdf = [xmin, xmax, 0, 1.05]

class ChiCuadrado(ContinuousDistribution):
    def __init__(self, df: int):
        super().__init__("Chi cuadrado", (df,))
        self._calculate_fmp_cdf()
        self._calculate_plotting_ranges()
        self._calculate_moments()

    def _calculate_fmp_cdf(self) -> None:
        self._dist_obj = stats.chi2(self.parameters[0])
        start = self._dist_obj.ppf(0.001)
        end = self._dist_obj.ppf(0.999)
        self._domain = np.linspace(start, end, 200)
        self._fmp = self._dist_obj.pdf(self._domain)
        self._cdf = self._dist_obj.cdf(self._domain)

    def _calculate_plotting_ranges(self) -> None:
        xmin, xmax = np.min(self._domain), np.max(self._domain)
        ymax = np.max(self._fmp)
        self._axes_fmp = [0, xmax * 1.05, 0, ymax * 1.1]
        self._axes_cdf = [0, xmax * 1.05, 0, 1.1]

class StudentT(ContinuousDistribution):
    def __init__(self, df: int):
        super().__init__("t-Student", (df,))
        self._calculate_fmp_cdf()
        self._calculate_plotting_ranges()
        self._calculate_moments()

    def _calculate_fmp_cdf(self) -> None:
        self._dist_obj = stats.t(self.parameters[0])
        start = self._dist_obj.ppf(0.001)
        end = self._dist_obj.ppf(0.999)
        self._domain = np.linspace(start, end, 200)
        self._fmp = self._dist_obj.pdf(self._domain)
        self._cdf = self._dist_obj.cdf(self._domain)

    def _calculate_plotting_ranges(self) -> None:
        xmin, xmax = np.min(self._domain), np.max(self._domain)
        ymax = np.max(self._fmp)
        self._axes_fmp = [xmin, xmax, 0, ymax * 1.1]
        self._axes_cdf = [xmin, xmax, 0, 1.1]

class LogNormal(ContinuousDistribution):
    def __init__(self, s: float, scale: float):
        super().__init__("Log-Normal", (s, scale))
        self._calculate_fmp_cdf()
        self._calculate_plotting_ranges()
        self._calculate_moments()

    def _calculate_fmp_cdf(self) -> None:
        self._dist_obj = stats.lognorm(self.parameters[0], scale=self.parameters[1])
        start = self._dist_obj.ppf(0.001)
        end = self._dist_obj.ppf(0.999)
        self._domain = np.linspace(start, end, 200)
        self._fmp = self._dist_obj.pdf(self._domain)
        self._cdf = self._dist_obj.cdf(self._domain)

    def _calculate_plotting_ranges(self) -> None:
        xmax = np.max(self._domain)
        ymax = np.max(self._fmp)
        self._axes_fmp = [0, xmax * 1.05, 0, ymax * 1.1]
        self._axes_cdf = [0, xmax * 1.05, 0, 1.1]

class Gamma(ContinuousDistribution):
    def __init__(self, a: float, scale: float):
        super().__init__("Gamma", (a, scale))
        self._calculate_fmp_cdf()
        self._calculate_plotting_ranges()
        self._calculate_moments()

    def _calculate_fmp_cdf(self) -> None:
        self._dist_obj = stats.gamma(self.parameters[0], scale=self.parameters[1])
        start = self._dist_obj.ppf(0.001)
        end = self._dist_obj.ppf(0.999)
        self._domain = np.linspace(start, end, 200)
        self._fmp = self._dist_obj.pdf(self._domain)
        self._cdf = self._dist_obj.cdf(self._domain)

    def _calculate_plotting_ranges(self) -> None:
        xmax = np.max(self._domain)
        ymax = np.max(self._fmp)
        self._axes_fmp = [0, xmax * 1.05, 0, ymax * 1.1]
        self._axes_cdf = [0, xmax * 1.05, 0, 1.1]

class FDist(ContinuousDistribution):
    def __init__(self, dfn: int, dfd: int):
        super().__init__("F", (dfn, dfd))
        self._calculate_fmp_cdf()
        self._calculate_plotting_ranges()
        self._calculate_moments()

    def _calculate_fmp_cdf(self) -> None:
        self._dist_obj = stats.f(self.parameters[0], self.parameters[1])
        start = self._dist_obj.ppf(0.001)
        end = self._dist_obj.ppf(0.999)
        self._domain = np.linspace(start, end, 200)
        self._fmp = self._dist_obj.pdf(self._domain)
        self._cdf = self._dist_obj.cdf(self._domain)

    def _calculate_plotting_ranges(self) -> None:
        xmax = np.max(self._domain)
        ymax = np.max(self._fmp)
        self._axes_fmp = [0, xmax * 1.05, 0, ymax * 1.1]
        self._axes_cdf = [0, xmax * 1.05, 0, 1.1]
