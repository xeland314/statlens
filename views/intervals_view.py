from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QComboBox, QLabel, 
    QDoubleSpinBox, QPushButton, QGroupBox, QFormLayout, QMessageBox, QSplitter
)
from PyQt5.QtCore import Qt
from models.intervals import ConfidenceIntervals
from formatters.latex import LaTeXFormatter
from .widgets.formula_widget import FormulaWidget

class IntervalsView(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.main_layout = QVBoxLayout(self)
        self.setup_ui()

    def setup_ui(self):
        # Use QSplitter for resizable panels
        self.splitter = QSplitter(Qt.Horizontal)
        self.main_layout.addWidget(self.splitter)
        
        # Left Side: Controls
        self.controls_widget = QWidget()
        self.controls_panel = QVBoxLayout(self.controls_widget)
        self.splitter.addWidget(self.controls_widget)
        
        # Right Side: Results & Info
        self.display_widget = QWidget()
        self.display_panel = QVBoxLayout(self.display_widget)
        self.splitter.addWidget(self.display_widget)
        
        self.setup_controls()
        self.setup_display()
        self.on_type_changed()

    def setup_controls(self):
        group_sel = QGroupBox("Configuración del Intervalo")
        layout = QVBoxLayout(group_sel)
        
        self.type_combo = QComboBox()
        self.type_combo.addItems([
            "Media (Z)", "Media (t)", "Proporción (Z)", "Varianza (chi^2)"
        ])
        self.type_combo.currentTextChanged.connect(self.on_type_changed)
        layout.addWidget(QLabel("Tipo de estimación:"))
        layout.addWidget(self.type_combo)
        
        self.params_form = QFormLayout()
        self.param_widgets = {}
        layout.addLayout(self.params_form)
        
        self.btn_calculate = QPushButton("Calcular Intervalo")
        self.btn_calculate.clicked.connect(self.calculate)
        layout.addWidget(self.btn_calculate)
        
        self.controls_panel.addWidget(group_sel)
        self.controls_panel.addStretch()

    def setup_display(self):
        # Info Group
        info_group = QGroupBox("Información y Fórmula")
        info_layout = QVBoxLayout(info_group)
        self.formula_display = FormulaWidget()
        info_layout.addWidget(self.formula_display)
        self.summary_label = QLabel()
        self.summary_label.setWordWrap(True)
        info_layout.addWidget(self.summary_label)
        self.display_panel.addWidget(info_group)
        
        # Results Group
        results_group = QGroupBox("Resultado")
        res_layout = QVBoxLayout(results_group)
        self.res_label = QLabel("Resultado: -")
        self.res_label.setStyleSheet("font-weight: bold; font-size: 18px; color: #2397d5;")
        self.res_label.setAlignment(Qt.AlignCenter)
        res_layout.addWidget(self.res_label)
        
        self.stats_label = QLabel()
        self.stats_label.setStyleSheet("color: #666;")
        res_layout.addWidget(self.stats_label)
        
        self.display_panel.addWidget(results_group)
        self.display_panel.addStretch()

    def on_type_changed(self):
        name = self.type_combo.currentText()
        # Clear form
        while self.params_form.count():
            item = self.params_form.takeAt(0)
            if item.widget():
                item.widget().setParent(None)
        self.param_widgets = {}
        
        # Common alpha
        self.add_param("conf", "Nivel de confianza (0-1):", 0.95, 0, 1, 0.01)
        
        if name == "Media (Z)":
            self.add_param("mean", "Media muestral (x̄):")
            self.add_param("std", "Desv. Est. poblacional (σ):")
            self.add_param("n", "Tamaño muestra (n):", 30, 1, 999999, 1)
        elif name == "Media (t)":
            self.add_param("mean", "Media muestral (x̄):")
            self.add_param("std", "Desv. Est. muestral (s):")
            self.add_param("n", "Tamaño muestra (n):", 10, 1, 999999, 1)
        elif name == "Proporción (Z)":
            self.add_param("phat", "Proporción muestral (p̂):", 0.5, 0, 1, 0.01)
            self.add_param("n", "Tamaño muestra (n):", 100, 1, 999999, 1)
        elif name == "Varianza (chi^2)":
            self.add_param("s2", "Varianza muestral (s²):", 1.0, 0, 999999, 0.1)
            self.add_param("n", "Tamaño muestra (n):", 20, 2, 999999, 1)
            
        self.formula_display.set_formula(LaTeXFormatter.get_ci_formula(name))
        self.summary_label.setText(LaTeXFormatter.get_ci_summary(name))
        self.res_label.setText("Resultado: -")
        self.stats_label.clear()

    def add_param(self, key, label, value=0.0, min_v=-999999, max_v=999999, step=0.1):
        spin = QDoubleSpinBox()
        spin.setRange(min_v, max_v)
        spin.setValue(value)
        spin.setSingleStep(step)
        spin.setDecimals(4)
        self.params_form.addRow(label, spin)
        self.param_widgets[key] = spin

    def calculate(self):
        name = self.type_combo.currentText()
        try:
            conf = self.param_widgets['conf'].value()
            if name == "Media (Z)":
                lower, upper, score = ConfidenceIntervals.mean_z(
                    self.param_widgets['mean'].value(),
                    self.param_widgets['std'].value(),
                    int(self.param_widgets['n'].value()),
                    conf
                )
                self.stats_label.setText(f"Z crítico: {score:.4f}")
            elif name == "Media (t)":
                lower, upper, score = ConfidenceIntervals.mean_t(
                    self.param_widgets['mean'].value(),
                    self.param_widgets['std'].value(),
                    int(self.param_widgets['n'].value()),
                    conf
                )
                self.stats_label.setText(f"t crítico: {score:.4f} (df={int(self.param_widgets['n'].value())-1})")
            elif name == "Proporción (Z)":
                lower, upper, score = ConfidenceIntervals.proportion_z(
                    self.param_widgets['phat'].value(),
                    int(self.param_widgets['n'].value()),
                    conf
                )
                self.stats_label.setText(f"Z crítico: {score:.4f}")
            elif name == "Varianza (chi^2)":
                lower, upper, chi_low, chi_high = ConfidenceIntervals.variance_chi2(
                    self.param_widgets['s2'].value(),
                    int(self.param_widgets['n'].value()),
                    conf
                )
                self.stats_label.setText(f"chi^2 crítico: [{chi_low:.4f}, {chi_high:.4f}]")
                
            self.res_label.setText(f"IC {conf*100:.0f}%: [{lower:.6f}, {upper:.6f}]")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error en el cálculo: {str(e)}")
