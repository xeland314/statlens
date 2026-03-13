import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QComboBox, QLabel, QDoubleSpinBox, QPushButton, QTableWidget, 
    QTableWidgetItem, QHeaderView, QMessageBox, QFileDialog, QGroupBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction

from models.discrete import Binomial, Poisson
from models.continuous import Normal, Exponencial
from validators.inputs import ParameterValidator
from formatters.latex import LaTeXFormatter
from exporters.excel import ExcelExporter
from .widgets.chart_widget import ChartWidget
from .widgets.formula_widget import FormulaWidget
from .widgets.about_dialog import AboutDialog

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Distribuciones Estadísticas Modernas")
        self.resize(1100, 750)
        
        # Central setup
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QHBoxLayout(self.central_widget)
        
        # Right Side: Charts
        self.charts_layout = QVBoxLayout()
        self.chart_fmp = ChartWidget()
        self.chart_cdf = ChartWidget()
        self.charts_layout.addWidget(self.chart_fmp)
        self.charts_layout.addWidget(self.chart_cdf)
        self.main_layout.addLayout(self.charts_layout, 2)
        
        # Left Side: Controls
        self.controls_panel = QVBoxLayout()
        self.main_layout.addLayout(self.controls_panel, 1)
        
        self.setup_controls()
        self.setup_prob_calculator()
        self.setup_inverse_calculator()
        self.setup_menu_bar()
        self.current_distribution = None

    def setup_menu_bar(self):
        # Help menu
        help_menu = self.menuBar().addMenu("&Ayuda")
        about_action = QAction("&Acerca de", self)
        about_action.triggered.connect(self.about)
        help_menu.addAction(about_action)

    def about(self):
        dialog = AboutDialog(self)
        dialog.exec()

    def setup_controls(self):
        # Distribution Selection
        group_sel = QGroupBox("Selección de Distribución")
        layout_sel = QVBoxLayout(group_sel)
        self.dist_combo = QComboBox()
        self.dist_combo.addItems([
            "Ninguna", "Binomial", "Poisson", "Bernoulli", 
            "Geométrica I", "Geométrica II", "Binomial Negativa",
            "Normal", "Log-Normal", "Exponencial", 
            "Gamma", "Chi cuadrado", "t-Student", "F"
        ])
        self.dist_combo.currentTextChanged.connect(self.on_distribution_changed)
        layout_sel.addWidget(self.dist_combo)
        self.controls_panel.addWidget(group_sel)
        
        # Dynamic Parameters
        self.params_group = QGroupBox("Parámetros")
        self.params_layout = QVBoxLayout(self.params_group)
        self.controls_panel.addWidget(self.params_group)
        
        # Formulas/Information
        self.info_group = QGroupBox("Información")
        self.info_layout = QVBoxLayout(self.info_group)
        self.formula_display = FormulaWidget()
        self.info_layout.addWidget(self.formula_display)
        self.summary_label = QLabel("Seleccione una distribución para ver el resumen.")
        self.summary_label.setWordWrap(True)
        self.info_layout.addWidget(self.summary_label)
        self.controls_panel.addWidget(self.info_group)
        
        # Actions
        btn_layout = QHBoxLayout()
        self.btn_calculate = QPushButton("Calcular y Graficar")
        self.btn_calculate.clicked.connect(self.calculate)
        self.btn_export = QPushButton("Exportar Excel")
        self.btn_export.clicked.connect(self.export_to_excel)
        btn_layout.addWidget(self.btn_calculate)
        btn_layout.addWidget(self.btn_export)
        self.controls_panel.addLayout(btn_layout)
        
        # Results Table
        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["x", "Probabilidad", "Acumulada"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.controls_panel.addWidget(self.table)
        
        # Initial state
        self.param_widgets = {}
        self.on_distribution_changed("Ninguna")

    def setup_prob_calculator(self):
        # Probability Calculator UI
        self.prob_group = QGroupBox("Calculadora de Probabilidades")
        layout = QVBoxLayout(self.prob_group)
        
        h_layout = QHBoxLayout()
        self.prob_op_combo = QComboBox()
        self.prob_op_combo.addItems(["P(X < x)", "P(X \u2264 x)", "P(X > x)", "P(X \u2265 x)", "P(X = x)"])
        
        self.prob_x_input = QDoubleSpinBox()
        self.prob_x_input.setRange(-999999, 999999)
        self.prob_x_input.setDecimals(4)
        
        btn_calc_prob = QPushButton("Calcular")
        btn_calc_prob.clicked.connect(self.calculate_probability)
        
        h_layout.addWidget(self.prob_op_combo)
        h_layout.addWidget(self.prob_x_input)
        h_layout.addWidget(btn_calc_prob)
        layout.addLayout(h_layout)
        
        self.prob_result_label = QLabel("Resultado: -")
        self.prob_result_label.setStyleSheet("font-weight: bold; font-size: 14px; color: #d81c44;")
        layout.addWidget(self.prob_result_label)
        
        self.controls_panel.insertWidget(5, self.prob_group)

    def setup_inverse_calculator(self):
        self.inverse_group = QGroupBox("Calculadora Inversa (Cuantiles)")
        layout = QVBoxLayout(self.inverse_group)
        
        info = QLabel("Encuentre x tal que P(X \u2264 x) = q")
        info.setStyleSheet("font-style: italic; color: #666;")
        layout.addWidget(info)
        
        h_layout = QHBoxLayout()
        h_layout.addWidget(QLabel("Probabilidad q:"))
        self.inv_q_input = QDoubleSpinBox()
        self.inv_q_input.setRange(0, 1)
        self.inv_q_input.setSingleStep(0.05)
        self.inv_q_input.setDecimals(4)
        self.inv_q_input.setValue(0.5)
        
        btn_calc_inv = QPushButton("Calcular x")
        btn_calc_inv.clicked.connect(self.calculate_quantile)
        
        h_layout.addWidget(self.inv_q_input)
        h_layout.addWidget(btn_calc_inv)
        layout.addLayout(h_layout)
        
        self.inv_result_label = QLabel("Resultado x: -")
        self.inv_result_label.setStyleSheet("font-weight: bold; font-size: 14px; color: #2397d5;")
        layout.addWidget(self.inv_result_label)
        
        self.controls_panel.insertWidget(6, self.inverse_group)

    def calculate_quantile(self):
        if not self.current_distribution:
            QMessageBox.warning(self, "Aviso", "Primero debe calcular la distribución base.")
            return
            
        q_val = self.inv_q_input.value()
        x_res = self.current_distribution.get_quantile(q_val)
        self.inv_result_label.setText(f"Resultado x: {x_res:.6f}")
        
        # Highlight on plot
        self.calculate() # Refresh base plot
        h_domain, h_values = self.current_distribution.get_highlight_data(x_res, "<=")
        
        if len(h_domain) > 0:
            if self.dist_combo.currentText() in ["Binomial", "Poisson", "Bernoulli", "Geométrica I", "Geométrica II", "Binomial Negativa"]:
                self.chart_fmp.highlight_discrete(h_domain, h_values)
            else:
                self.chart_fmp.highlight_continuous(h_domain, h_values)

    def calculate_probability(self):
        if not self.current_distribution:
            QMessageBox.warning(self, "Aviso", "Primero debe calcular la distribución base.")
            return
            
        op_text = self.prob_op_combo.currentText()
        # Extract operator
        op_map = {
            "P(X < x)": "<",
            "P(X \u2264 x)": "<=",
            "P(X > x)": ">",
            "P(X \u2265 x)": ">=",
            "P(X = x)": "=="
        }
        operator = op_map[op_text]
        x_val = self.prob_x_input.value()
        
        prob = self.current_distribution.get_probability(x_val, operator)
        self.prob_result_label.setText(f"Resultado: {prob:.6f}")
        
        # Redraw and Highlight
        self.calculate() # Refresh base plot
        
        # Get highlight data
        h_domain, h_values = self.current_distribution.get_highlight_data(x_val, operator)
        
        if len(h_domain) > 0:
            if self.dist_combo.currentText() in ["Binomial", "Poisson", "Bernoulli", "Geométrica I", "Geométrica II", "Binomial Negativa"]:
                self.chart_fmp.highlight_discrete(h_domain, h_values)
            else:
                self.chart_fmp.highlight_continuous(h_domain, h_values)

    def on_distribution_changed(self, name):
        # Clear previous widgets
        for i in reversed(range(self.params_layout.count())): 
            self.params_layout.itemAt(i).widget().setParent(None)
        self.param_widgets = {}
        
        # Clear visuals
        self.chart_fmp.clear()
        self.chart_cdf.clear()
        self.table.setRowCount(0)
        if hasattr(self, 'prob_result_label'):
            self.prob_result_label.setText("Resultado: -")
        if hasattr(self, 'inv_result_label'):
            self.inv_result_label.setText("Resultado x: -")
        self.current_distribution = None
        
        formula = LaTeXFormatter.get_fmp_formula(name)
        summary = LaTeXFormatter.get_summary_text(name)
        
        self.formula_display.set_formula(formula)
        self.summary_label.setText(summary)
        
        if name == "Binomial":
            self.add_param("n", "Intentos (n)")
            self.add_param("p", "Probabilidad (p)")
        elif name == "Poisson":
            self.add_param("mu", "Tasa (\u03BB)")
        elif name == "Binomial Negativa":
            self.add_param("k", "Éxitos (k)")
            self.add_param("p", "Probabilidad (p)")
        elif name in ["Bernoulli", "Geométrica I", "Geométrica II"]:
            self.add_param("p", "Probabilidad (p)")
        elif name == "Normal":
            self.add_param("mu", "Media (\u03BC)")
            self.add_param("sigma", "Desv. Est. (\u03C3)")
        elif name == "Log-Normal":
            self.add_param("s", "Forma (s)")
            self.add_param("scale", "Escala (scale)")
        elif name == "Gamma":
            self.add_param("a", "Alfa (\u03B1)")
            self.add_param("scale", "Escala (\u03B2)")
        elif name == "F":
            self.add_param("dfn", "df Numerador")
            self.add_param("dfd", "df Denominador")
        elif name in ["Exponencial", "Chi cuadrado", "t-Student"]:
            label = "Tasa (\u03BB)" if name == "Exponencial" else "Grados de libertad (df)"
            self.add_param("val1", label)

    def add_param(self, key, label):
        lbl = QLabel(label)
        spin = QDoubleSpinBox()
        spin.setRange(-999999, 999999)
        spin.setDecimals(4)
        self.params_layout.addWidget(lbl)
        self.params_layout.addWidget(spin)
        self.param_widgets[key] = spin

    def calculate(self):
        name = self.dist_combo.currentText()
        if name == "Ninguna": return
        
        # Validation and Creation
        try:
            if name == "Binomial":
                valid, msg = ParameterValidator.validate_binomial(self.param_widgets['n'].value(), self.param_widgets['p'].value())
                if not valid: raise ValueError(msg)
                self.current_distribution = Binomial(int(self.param_widgets['n'].value()), self.param_widgets['p'].value())
            elif name == "Poisson":
                valid, msg = ParameterValidator.validate_poisson(self.param_widgets['mu'].value())
                if not valid: raise ValueError(msg)
                self.current_distribution = Poisson(self.param_widgets['mu'].value())
            elif name == "Binomial Negativa":
                from models.discrete import BinomialNegativaI
                self.current_distribution = BinomialNegativaI(int(self.param_widgets['k'].value()), self.param_widgets['p'].value())
            elif name == "Bernoulli":
                valid, msg = ParameterValidator.validate_binomial(1, self.param_widgets['p'].value())
                if not valid: raise ValueError(msg)
                from models.discrete import Bernoulli
                self.current_distribution = Bernoulli(self.param_widgets['p'].value())
            elif name == "Geométrica I":
                valid, msg = ParameterValidator.validate_binomial(1, self.param_widgets['p'].value())
                if not valid: raise ValueError(msg)
                from models.discrete import GeometricaI
                self.current_distribution = GeometricaI(self.param_widgets['p'].value())
            elif name == "Geométrica II":
                valid, msg = ParameterValidator.validate_binomial(1, self.param_widgets['p'].value())
                if not valid: raise ValueError(msg)
                from models.discrete import GeometricaII
                self.current_distribution = GeometricaII(self.param_widgets['p'].value())
            elif name == "Normal":
                valid, msg = ParameterValidator.validate_normal(self.param_widgets['mu'].value(), self.param_widgets['sigma'].value())
                if not valid: raise ValueError(msg)
                self.current_distribution = Normal(self.param_widgets['mu'].value(), self.param_widgets['sigma'].value())
            elif name == "Log-Normal":
                from models.continuous import LogNormal
                self.current_distribution = LogNormal(self.param_widgets['s'].value(), self.param_widgets['scale'].value())
            elif name == "Exponencial":
                valid, msg = ParameterValidator.validate_exponencial(self.param_widgets['val1'].value())
                if not valid: raise ValueError(msg)
                self.current_distribution = Exponencial(self.param_widgets['val1'].value())
            elif name == "Gamma":
                from models.continuous import Gamma
                self.current_distribution = Gamma(self.param_widgets['a'].value(), self.param_widgets['scale'].value())
            elif name == "Chi cuadrado":
                from models.continuous import ChiCuadrado
                self.current_distribution = ChiCuadrado(int(self.param_widgets['val1'].value()))
            elif name == "t-Student":
                from models.continuous import StudentT
                self.current_distribution = StudentT(int(self.param_widgets['val1'].value()))
            elif name == "F":
                from models.continuous import FDist
                self.current_distribution = FDist(int(self.param_widgets['dfn'].value()), int(self.param_widgets['dfd'].value()))
        except ValueError as e:
            QMessageBox.warning(self, "Error de Validación", str(e))
            return

        # Update Graphs
        dist = self.current_distribution
        if name in ["Binomial", "Poisson"]:
            self.chart_fmp.plot_discrete(dist.domain, dist.fmp, f"PMF {name}", "x", "P(X=x)", dist.axes_fmp)
            self.chart_cdf.plot_discrete(dist.domain, dist.cdf, f"CDF {name}", "x", "P(X\u2264x)", dist.axes_cdf)
        else:
            self.chart_fmp.plot_continuous(dist.domain, dist.fmp, f"PDF {name}", "x", "f(x)", dist.axes_fmp)
            self.chart_cdf.plot_continuous(dist.domain, dist.cdf, f"CDF {name}", "x", "F(x)", dist.axes_cdf)
            
        # Update Table
        self.table.setRowCount(len(dist.domain))
        for i in range(len(dist.domain)):
            self.table.setItem(i, 0, QTableWidgetItem(f"{dist.domain[i]:.4f}"))
            self.table.setItem(i, 1, QTableWidgetItem(f"{dist.fmp[i]:.4f}"))
            self.table.setItem(i, 2, QTableWidgetItem(f"{dist.cdf[i]:.4f}"))

    def export_to_excel(self):
        if not self.current_distribution:
            QMessageBox.information(self, "Aviso", "Primero debe calcular una distribución.")
            return
            
        path, _ = QFileDialog.getSaveFileName(self, "Guardar Excel", "", "Excel Files (*.xlsx)")
        if path:
            dist = self.current_distribution
            ExcelExporter.export_stats(path, dist.domain, dist.fmp, dist.cdf)
            QMessageBox.information(self, "Éxito", "Datos exportados correctamente.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
