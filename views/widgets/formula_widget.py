from PySide6.QtWidgets import QWidget, QVBoxLayout
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

class FormulaWidget(QWidget):
    """
    A widget that renders LaTeX strings using Matplotlib's text rendering.
    This provides high-quality mathematical typography without external dependencies.
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        
        # Setup Figure with a smaller size and transparent background if possible
        self.figure = Figure(figsize=(4, 0.8), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        self.axes = self.figure.add_subplot(111)
        self.axes.axis('off')
        
        layout = QVBoxLayout(self)
        layout.addWidget(self.canvas)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Set background color to match typical UI (or transparent)
        self.figure.patch.set_facecolor('none')
        self.axes.patch.set_facecolor('none')

    def set_formula(self, latex_str: str):
        """Render a LaTeX string in the widget."""
        self.axes.clear()
        self.axes.axis('off')
        
        # Map some common names to better display if needed or just use the latex
        # Matplotlib requires $...$ for LaTeX
        if not (latex_str.startswith('$') and latex_str.endswith('$')):
            latex_str = f"${latex_str}$"
            
        try:
            self.axes.text(0.5, 0.5, latex_str, 
                           fontsize=14, 
                           ha='center', va='center',
                           transform=self.axes.transAxes)
        except Exception:
            # Fallback for invalid LaTeX strings
            self.axes.text(0.5, 0.5, "Error en fórmula", ha='center', va='center')
            
        self.canvas.draw()
