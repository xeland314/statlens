from scipy import stats
import numpy as np
from typing import Tuple, Optional

class ConfidenceIntervals:
    @staticmethod
    def mean_z(mean: float, std_dev: float, n: int, confidence: float) -> Tuple[float, float, float]:
        """Calculates CI for mean when variance is known (Z-distribution)."""
        alpha = 1 - confidence
        z_score = stats.norm.ppf(1 - alpha / 2)
        margin_of_error = z_score * (std_dev / np.sqrt(n))
        return mean - margin_of_error, mean + margin_of_error, z_score

    @staticmethod
    def mean_t(mean: float, std_sample: float, n: int, confidence: float) -> Tuple[float, float, float]:
        """Calculates CI for mean when variance is unknown (t-distribution)."""
        alpha = 1 - confidence
        df = n - 1
        t_score = stats.t.ppf(1 - alpha / 2, df)
        margin_of_error = t_score * (std_sample / np.sqrt(n))
        return mean - margin_of_error, mean + margin_of_error, t_score

    @staticmethod
    def proportion_z(p_hat: float, n: int, confidence: float) -> Tuple[float, float, float]:
        """Calculates CI for proportion (Z-distribution)."""
        alpha = 1 - confidence
        z_score = stats.norm.ppf(1 - alpha / 2)
        margin_of_error = z_score * np.sqrt((p_hat * (1 - p_hat)) / n)
        return p_hat - margin_of_error, p_hat + margin_of_error, z_score

    @staticmethod
    def variance_chi2(s_sq: float, n: int, confidence: float) -> Tuple[float, float, float, float]:
        """Calculates CI for variance (Chi-square distribution)."""
        alpha = 1 - confidence
        df = n - 1
        chi2_lower = stats.chi2.ppf(alpha / 2, df)
        chi2_upper = stats.chi2.ppf(1 - alpha / 2, df)
        
        ci_lower = (df * s_sq) / chi2_upper
        ci_upper = (df * s_sq) / chi2_lower
        return ci_lower, ci_upper, chi2_lower, chi2_upper
