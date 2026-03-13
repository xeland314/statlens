from PySide6.QtWidgets import QWidget, QVBoxLayout
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.backends.backend_qtagg import NavigationToolbar2QT as NavigationToolbar
from matplotlib.figure import Figure
import numpy as np

class ChartWidget(QWidget):
    """
    A reusable widget for displaying Matplotlib charts in a PySide6 application.
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        
        # Setup Figure and Canvas
        self.figure = Figure(figsize=(5, 4), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        self.axes = self.figure.add_subplot(111)
        
        # Setup Layout and Toolbar
        layout = QVBoxLayout(self)
        self.toolbar = NavigationToolbar(self.canvas, self)
        layout.addWidget(self.toolbar)
        layout.addWidget(self.canvas)
        
        self.axes.grid(True, alpha=0.3)

    def clear(self):
        """Clear the current plot."""
        self.axes.clear()
        self.axes.grid(True, alpha=0.3)
        self.canvas.draw()

    def plot_discrete(self, domain, values, title, xlabel, ylabel, axes_limits):
        """Plot a discrete distribution using stem/vlines."""
        self.axes.clear()
        self.axes.vlines(domain, 0, values, colors='#2397d5', linestyle='--', lw=2, alpha=0.6)
        self.axes.plot(domain, values, 'bo', markersize=6)
        
        self.axes.set_title(title)
        self.axes.set_xlabel(xlabel)
        self.axes.set_ylabel(ylabel)
        self.axes.axis(axes_limits)
        self.axes.grid(True, alpha=0.3)
        self.canvas.draw()

    def plot_continuous(self, domain, values, title, xlabel, ylabel, axes_limits):
        """Plot a continuous distribution using standard line plot."""
        self.axes.clear()
        self.axes.plot(domain, values, color='#2397d5', lw=2)
        
        self.axes.set_title(title)
        self.axes.set_xlabel(xlabel)
        self.axes.set_ylabel(ylabel)
        self.axes.axis(axes_limits)
        self.axes.grid(True, alpha=0.3)
        self.canvas.draw()

    def highlight_discrete(self, domain, values):
        """Highlight a specific region in a discrete plot."""
        # Selection color from original: #d81c44
        self.axes.vlines(domain, 0, values, colors='#d81c44', linestyle='-', lw=3, alpha=0.8)
        self.axes.plot(domain, values, 'ro', markersize=7)
        self.canvas.draw()

    def highlight_continuous(self, domain, values):
        """Highlight a specific region in a continuous plot."""
        # Selection color from original: #2397d5 (shading)
        self.axes.fill_between(domain, values, facecolor='#2397d5', alpha=0.5)
        self.canvas.draw()
