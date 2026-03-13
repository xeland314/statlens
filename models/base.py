from abc import ABC, abstractmethod
import numpy as np
from typing import Tuple, List, Optional, Any

class Distribution(ABC):
    """
    Base abstract class for all statistical distributions.
    This provides a consistent interface for the statistical properties
    and plotting ranges.
    """
    
    def __init__(self, name: str, parameters: Tuple[Any, ...] = ()):
        self._name = name
        self._parameters = parameters
        self._dist_obj = None  # Scipy frozen distribution object
        
        # Core data
        self._domain: Optional[np.ndarray] = None
        self._fmp: Optional[np.ndarray] = None  # PDF for continuous, PMF for discrete
        self._cdf: Optional[np.ndarray] = None
        
        # Statistics
        self._mean: float = 0.0
        self._var: float = 0.0
        self._skew: float = 0.0
        self._kurt: float = 0.0
        
        # Plotting axes limits [xmin, xmax, ymin, ymax]
        self._axes_fmp: List[float] = [0, 1, 0, 1]
        self._axes_cdf: List[float] = [0, 1, 0, 1]

    @abstractmethod
    def get_probability(self, x: float, operator: str) -> float:
        """Calculate probability based on operator (<, <=, >, >=, ==)."""
        pass

    @abstractmethod
    def get_highlight_data(self, x: float, operator: str) -> Tuple[np.ndarray, np.ndarray]:
        """Get the domain and values to highlight in the plot."""
        pass

    @abstractmethod
    def get_quantile(self, q: float) -> float:
        """Calculate the value x such that P(X <= x) = q."""
        pass

    @abstractmethod
    def _calculate_fmp_cdf(self) -> None:
        """Calculate the probability and cumulative density/mass functions."""
        pass

    @abstractmethod
    def _calculate_plotting_ranges(self) -> None:
        """Calculate the default axes limits for plotting."""
        pass

    def _calculate_moments(self) -> None:
        """Fetch moments from the scipy distribution object."""
        if self._dist_obj:
            m, v, s, k = self._dist_obj.stats(moments='mvsk')
            self._mean = float(m)
            self._var = float(v)
            self._skew = float(s)
            self._kurt = float(k)

    @property
    def name(self) -> str:
        return self._name

    @property
    def parameters(self) -> Tuple[Any, ...]:
        return self._parameters

    @property
    def domain(self) -> np.ndarray:
        return self._domain if self._domain is not None else np.array([])

    @property
    def fmp(self) -> np.ndarray:
        return self._fmp if self._fmp is not None else np.array([])

    @property
    def cdf(self) -> np.ndarray:
        return self._cdf if self._cdf is not None else np.array([])

    @property
    def moments(self) -> Tuple[float, float, float, float]:
        return (self._mean, self._var, self._skew, self._kurt)

    @property
    def axes_fmp(self) -> List[float]:
        return self._axes_fmp

    @property
    def axes_cdf(self) -> List[float]:
        return self._axes_cdf
