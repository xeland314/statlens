import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QTabWidget, QMessageBox
)
from PySide6.QtGui import QAction

from .distributions_view import DistributionsView
from .intervals_view import IntervalsView
from .widgets.about_dialog import AboutDialog

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Distribuciones Estadísticas Modernas")
        self.resize(1150, 800)
        
        # Central setup
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)
        
        # Tabs
        self.tabs = QTabWidget()
        self.main_layout.addWidget(self.tabs)
        
        # Tab 1: Distributions
        self.dist_view = DistributionsView()
        self.tabs.addTab(self.dist_view, "Distribuciones de Probabilidad")
        
        # Tab 2: Confidence Intervals
        self.intervals_view = IntervalsView()
        self.tabs.addTab(self.intervals_view, "Intervalos de Confianza")
        
        self.setup_menu_bar()

    def setup_menu_bar(self):
        # Help menu
        help_menu = self.menuBar().addMenu("&Ayuda")
        about_action = QAction("&Acerca de", self)
        about_action.triggered.connect(self.about)
        help_menu.addAction(about_action)

    def about(self):
        dialog = AboutDialog(self)
        dialog.exec()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
