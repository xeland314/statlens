import pandas as pd
from typing import List
import numpy as np

class ExcelExporter:
    """
    ExcerExporter provides functionality to export distribution data
    to modern Excel files using pandas.
    """
    
    @staticmethod
    def export_stats(filename: str, domain: np.ndarray, fmp: np.ndarray, cdf: np.ndarray):
        if not filename.endswith('.xlsx'):
            filename += '.xlsx'
            
        df = pd.DataFrame({
            'x': domain,
            'Probabilidad': fmp,
            'Prob. Acumulada': cdf
        })
        
        # Modern pandas export (requires openpyxl)
        df.to_excel(filename, index=False, sheet_name='Resultados')
        return True
