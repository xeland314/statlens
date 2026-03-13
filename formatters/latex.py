class LaTeXFormatter:
    """
    Utility class to generate LaTeX formula strings for distributions.
    This replaces the hardcoded rendering in the old main script.
    """
    
    @staticmethod
    def get_fmp_formula(name: str) -> str:
        formulas = {
            "Binomial": r"$P(X=x) = \binom{n}{x} p^x (1-p)^{n-x}$",
            "Poisson": r"$P(X=x) = \frac{e^{-\lambda} \lambda^x}{x!}$",
            "Normal": r"$f(x) = \frac{1}{\sigma\sqrt{2\pi}} e^{-\frac{1}{2}\left(\frac{x-\mu}{\sigma}\right)^2}$",
            "Exponencial": r"$f(x) = \lambda e^{-\lambda x}$",
            "Bernoulli": r"$P(X=x) = p^x (1-p)^{1-x}$",
            "Geométrica I": r"$P(X=x) = p(1-p)^x$",
            "Geométrica II": r"$P(X=x) = p(1-p)^{x-1}$"
        }
        return formulas.get(name, r"$\dots$")

    @staticmethod
    def get_summary_text(name: str) -> str:
        summaries = {
            "Binomial": "Número de éxitos en n intentos independientes con probabilidad p.",
            "Poisson": "Número de eventos independientes que ocurren en un intervalo fijo.",
            "Normal": "Distribución continua simétrica definida por la media y desviación estándar.",
            "Exponencial": "Tiempo entre eventos en un proceso de Poisson."
        }
        return summaries.get(name, "")
