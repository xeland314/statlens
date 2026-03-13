from typing import Any, Tuple, Optional

class ParameterValidator:
    """
    Validates parameters for various statistical distributions.
    This ensures that inputs like 'p' are between 0 and 1, or 'n' is positive.
    """
    
    @staticmethod
    def validate_binomial(n: Any, p: Any) -> Tuple[bool, Optional[str]]:
        try:
            n_val = int(n)
            p_val = float(p)
            if n_val <= 0:
                return False, "n debe ser un entero positivo mayor a 0."
            if not (0 <= p_val <= 1):
                return False, "p debe estar entre 0 y 1."
            return True, None
        except (ValueError, TypeError):
            return False, "Entrada inválida. Asegúrese de ingresar números válidos."

    @staticmethod
    def validate_poisson(mu: Any) -> Tuple[bool, Optional[str]]:
        try:
            mu_val = float(mu)
            if mu_val <= 0:
                return False, "\u03BB debe ser mayor a 0."
            return True, None
        except (ValueError, TypeError):
            return False, "Entrada inválida. Ingrese un número válido."

    @staticmethod
    def validate_normal(mu: Any, sigma: Any) -> Tuple[bool, Optional[str]]:
        try:
            mu_val = float(mu)
            sigma_val = float(sigma)
            if sigma_val <= 0:
                return False, "\u03C3 debe ser mayor a 0."
            return True, None
        except (ValueError, TypeError):
            return False, "Entrada inválida. Ingrese números válidos."
            
    @staticmethod
    def validate_exponencial(lambd: Any) -> Tuple[bool, Optional[str]]:
        try:
            l_val = float(lambd)
            if l_val <= 0:
                return False, "\u03BB debe ser mayor a 0."
            return True, None
        except (ValueError, TypeError):
            return False, "Entrada inválida."
