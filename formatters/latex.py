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
            "Geométrica II": r"$P(X=x) = p(1-p)^{x-1}$",
            "Binomial Negativa": r"$P(X=x) = \binom{x+k-1}{x} p^k (1-p)^x$",
            "Log-Normal": r"$f(x) = \frac{1}{x\sigma\sqrt{2\pi}} e^{-\frac{(\ln x - \mu)^2}{2\sigma^2}}$",
            "Gamma": r"$f(x) = \frac{1}{\Gamma(a)b^a} x^{a-1} e^{-x/b}$",
            "Chi cuadrado": r"$f(x) = \frac{1}{2^{k/2}\Gamma(k/2)} x^{k/2-1} e^{-x/2}$",
            "t-Student": r"$f(x) = \frac{\Gamma(\frac{\nu+1}{2})}{\sqrt{\nu\pi}\Gamma(\frac{\nu}{2})} (1+\frac{x^2}{\nu})^{-\frac{\nu+1}{2}}$",
            "F": r"$f(x) = \frac{\sqrt{\frac{(d_1x)^{d_1}d_2^{d_2}}{(d_1x+d_2)^{d_1+d_2}}}}{x B(\frac{d_1}{2}, \frac{d_2}{2})}$"
        }
        return formulas.get(name, r"$\dots$")

    @staticmethod
    def get_summary_text(name: str) -> str:
        summaries = {
            "Binomial": "Número de éxitos en n intentos independientes con probabilidad p.",
            "Poisson": "Número de eventos independientes que ocurren en un intervalo fijo.",
            "Normal": "Distribución continua simétrica definida por la media y desviación estándar.",
            "Exponencial": "Tiempo entre eventos en un proceso de Poisson.",
            "Bernoulli": "Experimento aleatorio con dos posibles resultados (éxito/fracaso).",
            "Geométrica I": "Número de fracasos antes del primer éxito.",
            "Geométrica II": "Número de ensayos para obtener el primer éxito.",
            "Binomial Negativa": "Número de fracasos para obtener k éxitos.",
            "Log-Normal": "Distribución cuya variable logarítmica sigue una normal.",
            "Gamma": "Modelo común para tiempos de espera y fiabilidad.",
            "Chi cuadrado": "Suma de los cuadrados de k variables normales independientes.",
            "t-Student": "Estimación de la media de una población con distribución normal si el tamaño es pequeño.",
            "F": "Utilizada en el análisis de varianza (ANOVA)."
        }
        return summaries.get(name, "")

    @staticmethod
    def get_ci_formula(name: str) -> str:
        formulas = {
            "Media (Z)": r"$\bar{x} \pm z_{\alpha/2} \frac{\sigma}{\sqrt{n}}$",
            "Media (t)": r"$\bar{x} \pm t_{\alpha/2, n-1} \frac{s}{\sqrt{n}}$",
            "Proporción (Z)": r"$\hat{p} \pm z_{\alpha/2} \sqrt{\frac{\hat{p}(1-\hat{p})}{n}}$",
            "Varianza (chi^2)": r"$\left[ \frac{(n-1)s^2}{\chi_{\alpha/2, n-1}^2}, \frac{(n-1)s^2}{\chi_{1-\alpha/2, n-1}^2} \right]$"
        }
        return formulas.get(name, r"$\dots$")

    @staticmethod
    def get_ci_summary(name: str) -> str:
        summaries = {
            "Media (Z)": "Inferencia sobre la media poblacional con varianza conocida.",
            "Media (t)": "Inferencia sobre la media poblacional con varianza desconocida (tamaño pequeño).",
            "Proporción (Z)": "Estimación del parámetro p de una distribución binomial.",
            "Varianza (chi^2)": "Estimación de la dispersión de una población normal."
        }
        return summaries.get(name, "")
