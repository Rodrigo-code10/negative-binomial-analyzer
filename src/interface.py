#Ventana principal

from PySide6.QtCore import Qt, QEasingCurve, QVariantAnimation
from PySide6.QtWidgets import (
    QComboBox, QDoubleSpinBox, QFormLayout, QFrame, QGridLayout, QGroupBox,
    QHBoxLayout, QLabel, QMessageBox, QPushButton, QSpinBox, QStackedWidget, QTabWidget,
    QVBoxLayout, QWidget,
)

from . import distribution as dist
from .plotter import GraficaPMF
from .plotter import GraficaPMF
from .plotter_forma import GraficaForma

R_MIN, R_MAX = 1, 1000
K_MAX = 10000
P_MIN, P_MAX = 0.0001, 0.9999

TIPOS = ["P(X = k)", "P(X < k)", "P(X ≤ k)", "P(X > k)", "P(X ≥ k)",
         "Intervalo  k1 … k2"]
INTERVALOS = ["k1 ≤ X ≤ k2", "k1 < X < k2", "k1 < X ≤ k2", "k1 ≤ X < k2"]

ESTILO = """
QWidget {
    background-color: #1a1b26;
    color: #e6e8f0;
    font-family: "Segoe UI", "Inter", "Helvetica Neue", Arial, sans-serif;
    font-size: 14px;
}
QLabel { background: transparent; }
QLabel#titulo   { font-size: 22px; font-weight: 700; color: #ffffff; }
QLabel#subtitulo{ font-size: 13px; color: #8a8fb0; }

QGroupBox {
    background-color: #222436;
    border: 1px solid #323450;
    border-radius: 14px;
    margin-top: 16px;
    padding: 18px 14px 14px 14px;
    font-weight: 600;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 16px;
    padding: 0 8px;
    color: #9aa5ff;
}

QSpinBox, QDoubleSpinBox, QComboBox {
    background-color: #1a1b26;
    border: 1px solid #3a3d5c;
    border-radius: 8px;
    padding: 6px 10px;
    min-height: 22px;
    selection-background-color: #6c7bff;
}
QSpinBox:hover, QDoubleSpinBox:hover, QComboBox:hover { border: 1px solid #5560a8; }
QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus { border: 1px solid #7c8cff; }
QComboBox QAbstractItemView {
    background-color: #222436;
    border: 1px solid #3a3d5c;
    selection-background-color: #6c7bff;
    outline: none;
}

QPushButton {
    border: none;
    border-radius: 10px;
    padding: 10px 18px;
    font-weight: 600;
}
QPushButton#primario { background-color: #6c7bff; color: #ffffff; }
QPushButton#primario:hover   { background-color: #8290ff; }
QPushButton#primario:pressed { background-color: #5663e0; }
QPushButton#secundario { background-color: #2c2f48; color: #c9cdf0; }
QPushButton#secundario:hover   { background-color: #373a5a; }
QPushButton#secundario:pressed { background-color: #262941; }

QFrame#tarjeta {
    background-color: #1a1b26;
    border: 1px solid #323450;
    border-radius: 12px;
}
QFrame#tarjeta[activa="true"] { border: 1px solid #7c8cff; }
QLabel#tarjeta_titulo { color: #8a8fb0; font-size: 12px; }
QLabel#tarjeta_valor  { color: #ffffff; font-size: 20px; font-weight: 700; }

QTabWidget::pane { border: none; }
QTabBar::tab {
    background: #2c2f48; color: #c9cdf0;
    padding: 6px 14px; margin-right: 4px;
    border-top-left-radius: 8px; border-top-right-radius: 8px;
}
QTabBar::tab:selected { background: #6c7bff; color: #ffffff; }
"""


class Tarjeta(QFrame):

    def __init__(self, titulo, decimales=6):
        super().__init__()
        self.setObjectName("tarjeta")
        self.decimales = decimales
        self._anim = None

        lay = QVBoxLayout(self)
        lay.setContentsMargins(14, 10, 14, 10)
        lay.setSpacing(2)
        self.lbl_t = QLabel(titulo)
        self.lbl_t.setObjectName("tarjeta_titulo")
        self.lbl_v = QLabel("—")
        self.lbl_v.setObjectName("tarjeta_valor")
        self.lbl_v.setTextInteractionFlags(Qt.TextSelectableByMouse)
        lay.addWidget(self.lbl_t)
        lay.addWidget(self.lbl_v)

    def set_titulo(self, texto):
        self.lbl_t.setText(texto)

    def _texto(self, v):
        return f"{v:.{self.decimales}f}"

    def reset(self):
        if self._anim:
            self._anim.stop()
        self._marcar(False)
        self.lbl_v.setText("—")

    def _marcar(self, activa):
        self.setProperty("activa", activa)
        self.style().unpolish(self)
        self.style().polish(self)

    def animar_valor(self, valor, duracion=800):
        if valor is None:
            self.reset()
            self.lbl_v.setText("N/D")
            return
        if self._anim:
            self._anim.stop()
        self._marcar(True)
        anim = QVariantAnimation(self)
        anim.setStartValue(0.0)
        anim.setEndValue(float(valor))
        anim.setDuration(duracion)
        anim.setEasingCurve(QEasingCurve.OutCubic)
        anim.valueChanged.connect(lambda v: self.lbl_v.setText(self._texto(v)))
        anim.finished.connect(lambda: (self.lbl_v.setText(self._texto(valor)),
                                       self._marcar(False)))
        self._anim = anim
        anim.start()


class Ventana(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Distribución Binomial Negativa")
        self.resize(1100, 620)

        principal = QHBoxLayout(self)
        principal.setContentsMargins(22, 22, 22, 22)
        principal.setSpacing(20)

        izquierda = QVBoxLayout()
        izquierda.setSpacing(12)
        principal.addLayout(izquierda, 1)

        titulo = QLabel("Binomial Negativa")
        titulo.setObjectName("titulo")
        subtitulo = QLabel("Distribución de Pascal  ·  X ~ NB(r, p)")
        subtitulo.setObjectName("subtitulo")
        izquierda.addWidget(titulo)
        izquierda.addWidget(subtitulo)

        #Parametros
        caja_datos = QGroupBox("Parámetros")
        form = QFormLayout(caja_datos)
        form.setHorizontalSpacing(14)
        form.setVerticalSpacing(10)

        self.spin_r = QSpinBox()
        self.spin_r.setRange(R_MIN, R_MAX)
        self.spin_r.valueChanged.connect(self._ajustar_k)

        self.spin_p = QDoubleSpinBox()
        self.spin_p.setDecimals(4)
        self.spin_p.setSingleStep(0.01)
        self.spin_p.setRange(P_MIN, P_MAX)

        self.combo_tipo = QComboBox()
        self.combo_tipo.addItems(TIPOS)
        self.combo_tipo.currentIndexChanged.connect(self._cambiar_tipo)

        #k
        self.spin_k = QSpinBox()
        self.spin_k.setRange(R_MIN, K_MAX)
        pag_k = QWidget()
        f0 = QFormLayout(pag_k)
        f0.setContentsMargins(0, 0, 0, 0)
        f0.addRow("k  (k ≥ r):", self.spin_k)

        #intervalo
        self.combo_int = QComboBox()
        self.combo_int.addItems(INTERVALOS)
        self.spin_k1 = QSpinBox()
        self.spin_k1.setRange(R_MIN, K_MAX)
        self.spin_k2 = QSpinBox()
        self.spin_k2.setRange(R_MIN, K_MAX)
        pag_int = QWidget()
        f1 = QFormLayout(pag_int)
        f1.setContentsMargins(0, 0, 0, 0)
        f1.addRow("Tipo:", self.combo_int)
        f1.addRow("k1:", self.spin_k1)
        f1.addRow("k2:", self.spin_k2)

        self.stack = QStackedWidget()
        self.stack.addWidget(pag_k)
        self.stack.addWidget(pag_int)

        form.addRow("r :", self.spin_r)
        form.addRow("p :", self.spin_p)
        form.addRow("Calcular:", self.combo_tipo)
        form.addRow(self.stack)
        izquierda.addWidget(caja_datos)

        #botones
        botones = QHBoxLayout()
        botones.setSpacing(10)
        btn_calcular = QPushButton("Calcular")
        btn_calcular.setObjectName("primario")
        btn_calcular.setCursor(Qt.PointingHandCursor)
        btn_calcular.clicked.connect(self.calcular)
        btn_limpiar = QPushButton("Limpiar")
        btn_limpiar.setObjectName("secundario")
        btn_limpiar.setCursor(Qt.PointingHandCursor)
        btn_limpiar.clicked.connect(self.limpiar)
        botones.addWidget(btn_calcular, 2)
        botones.addWidget(btn_limpiar, 1)
        izquierda.addLayout(botones)

        #resultados
        caja_res = QGroupBox("Resultados")
        grid = QGridLayout(caja_res)
        grid.setSpacing(10)
        self.t_prob = Tarjeta("Probabilidad", 6)
        self.t_media = Tarjeta("Media", 4)
        self.t_var = Tarjeta("Varianza", 4)
        self.t_desv = Tarjeta("Desv. estándar", 4)
        self.t_asim = Tarjeta("Asimetría", 4)
        self.t_curt = Tarjeta("Curtosis", 4)
        grid.addWidget(self.t_prob, 0, 0, 1, 2)
        grid.addWidget(self.t_media, 1, 0)
        grid.addWidget(self.t_var, 1, 1)
        grid.addWidget(self.t_desv, 2, 0)
        grid.addWidget(self.t_asim, 2, 1)
        grid.addWidget(self.t_curt, 3, 0)
        izquierda.addWidget(caja_res)
        izquierda.addStretch()

        #grafica
        self.caja_grafica = QGroupBox("Gráfica")
        self.lay_grafica = QVBoxLayout(self.caja_grafica)
        self.grafica = GraficaPMF()
        self.grafica_asim = GraficaForma("asimetria")
        self.grafica_curt = GraficaForma("curtosis")
        self.tabs = QTabWidget()
        self.tabs.addTab(self.grafica, "Distribución")
        self.tabs.addTab(self.grafica_asim, "Asimetría")
        self.tabs.addTab(self.grafica_curt, "Curtosis")
        self.lay_grafica.addWidget(self.tabs)
        principal.addWidget(self.caja_grafica, 2)

        self.limpiar()

    #logica de la interfaz(revisar a profundidad)
    def _cambiar_tipo(self):
        self.stack.setCurrentIndex(1 if self.combo_tipo.currentIndex() == 5 else 0)

    def _ajustar_k(self):
        r = self.spin_r.value()
        for s in (self.spin_k, self.spin_k1, self.spin_k2):
            s.setMinimum(r)

    def calcular(self):
        r, p = self.spin_r.value(), self.spin_p.value()
        modo = self.combo_tipo.currentIndex()

        if modo == 0:
            k = self.spin_k.value()
            prob = dist.BinNeg_Igual(r, p, k)
            titulo = f"P(X = {k})"
            resaltar = lambda x: x == k
            k_max = k
        elif modo <= 4:
            k = self.spin_k.value()
            op = modo - 1                      # 0:<  1:≤  2:>  3:≥
            prob = dist.BinNeg_Operandos(op, r, p, k)
            simbolo = ["<", "≤", ">", "≥"][op]
            titulo = f"P(X {simbolo} {k})"
            resaltar = [lambda x: x < k, lambda x: x <= k,
                        lambda x: x > k, lambda x: x >= k][op]
            k_max = k
        else:
            k1, k2 = self.spin_k1.value(), self.spin_k2.value()
            if k1 > k2:
                QMessageBox.warning(self, "Datos inválidos",
                                    "k1 debe ser menor o igual que k2.")
                return
            op = self.combo_int.currentIndex()
            prob = dist.BinNeg_Intervalo(op, r, p, k1, k2)
            izq = "≤" if op in (0, 3) else "<"
            der = "≤" if op in (0, 2) else "<"
            titulo = f"P({k1} {izq} X {der} {k2})"
            resaltar = [lambda x: k1 <= x <= k2, lambda x: k1 < x < k2,
                        lambda x: k1 < x <= k2, lambda x: k1 <= x < k2][op]
            k_max = k2

        mu = dist.media(r, p)
        var = dist.varianza(r, p)
        sigma = dist.desv_estandar(r, p)
        a3 = dist.alfa_3(r, p)
        a4 = dist.alfa_4(r, p)

        #rango de la grafica(desde r hasta cubrir k y la cola principal)
        hasta = max(k_max + 2, int(mu + 4 * sigma))
        hasta = min(hasta, r + 300)            # tope
        xs = list(range(r, hasta + 1))
        ys = [dist.BinNeg_Igual(r, p, x) for x in xs]

        self.t_prob.set_titulo(titulo)
        self.t_prob.animar_valor(prob)
        self.t_media.animar_valor(mu)
        self.t_var.animar_valor(var)
        self.t_desv.animar_valor(sigma)
        self.t_asim.animar_valor(a3)
        self.t_curt.animar_valor(a4)
        self.grafica.graficar(xs, ys, resaltar, mu, var, sigma)
        self.grafica_asim.graficar(xs, ys, mu, sigma, a3, a4)
        self.grafica_curt.graficar(xs, ys, mu, sigma, a3, a4)

    def limpiar(self):
        self.spin_r.setValue(3)
        self.spin_p.setValue(0.5)
        self._ajustar_k()
        self.combo_tipo.setCurrentIndex(0)
        self.spin_k.setValue(5)
        self.spin_k1.setValue(3)
        self.spin_k2.setValue(6)
        for t in (self.t_prob, self.t_media, self.t_var,
                  self.t_desv, self.t_asim, self.t_curt):
            t.reset()
        self.t_prob.set_titulo("Probabilidad")
        self.grafica.limpiar()
        self.grafica_asim.limpiar()
        self.grafica_curt.limpiar()