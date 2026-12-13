import math
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PySide6.QtWidgets import QApplication
from src import distribution as d
from src.plotter import GraficaPMF
from src.interfaz import Ventana

# Se crea una única instancia de QApplication para probar gráfica e interfaz
_app = QApplication.instance() or QApplication(sys.argv)


class TestDistribucion(unittest.TestCase):
    """Pruebas matemáticas de la distribución Binomial Negativa."""

    def test_pmf_valores_exactos(self):
        # Para r=3, p=0.5:
        # P(X=3) = 0.125, P(X=4) = 0.1875, P(X=5) = 0.1875
        self.assertAlmostEqual(d.BinNeg_Igual(3, 0.5, 3), 0.125, places=10)
        self.assertAlmostEqual(d.BinNeg_Igual(3, 0.5, 4), 0.1875, places=10)
        self.assertAlmostEqual(d.BinNeg_Igual(3, 0.5, 5), 0.1875, places=10)
        # Casos inválidos / fuera de rango
        self.assertEqual(d.BinNeg_Igual(3, 0.5, 2), 0)   # k < r
        self.assertEqual(d.BinNeg_Igual(0, 0.5, 3), 0)   # r < 1
        self.assertEqual(d.BinNeg_Igual(3, 0.0, 3), 0)   # p <= 0

    def test_pmf_suma_uno(self):
        total = sum(d.BinNeg_Igual(3, 0.5, k) for k in range(3, 200))
        self.assertAlmostEqual(total, 1.0, places=9)

    def test_operandos(self):
        # r=3, p=0.5, k=5
        self.assertAlmostEqual(d.BinNeg_Operandos(0, 3, 0.5, 5), 0.3125, places=10)  # X < 5
        self.assertAlmostEqual(d.BinNeg_Operandos(1, 3, 0.5, 5), 0.5000, places=10)  # X <= 5
        self.assertAlmostEqual(d.BinNeg_Operandos(2, 3, 0.5, 5), 0.5000, places=10)  # X > 5
        self.assertAlmostEqual(d.BinNeg_Operandos(3, 3, 0.5, 5), 0.6875, places=10)  # X >= 5

    def test_intervalos(self):
        # r=3, p=0.5, k1=3, k2=6
        p3 = d.BinNeg_Igual(3, 0.5, 3)
        p4 = d.BinNeg_Igual(3, 0.5, 4)
        p5 = d.BinNeg_Igual(3, 0.5, 5)
        p6 = d.BinNeg_Igual(3, 0.5, 6)

        self.assertAlmostEqual(d.BinNeg_Intervalo(0, 3, 0.5, 3, 6), p3 + p4 + p5 + p6, places=12)  # [3, 6]
        self.assertAlmostEqual(d.BinNeg_Intervalo(1, 3, 0.5, 3, 6), p4 + p5, places=12)            # (3, 6)
        self.assertAlmostEqual(d.BinNeg_Intervalo(2, 3, 0.5, 3, 6), p4 + p5 + p6, places=12)       # (3, 6]
        self.assertAlmostEqual(d.BinNeg_Intervalo(3, 3, 0.5, 3, 6), p3 + p4 + p5, places=12)       # [3, 6)

        # Casos borde de intervalos
        self.assertAlmostEqual(d.BinNeg_Intervalo(0, 3, 0.5, 4, 4), p4, places=12)  # k1 == k2 cerrado
        self.assertEqual(d.BinNeg_Intervalo(1, 3, 0.5, 4, 4), 0)                    # k1 == k2 abierto
        self.assertEqual(d.BinNeg_Intervalo(0, 3, 0.5, 6, 3), 0)                    # k1 > k2

    def test_estadisticos(self):
        # r=3, p=0.5
        self.assertAlmostEqual(d.media(3, 0.5), 6.0, places=10)
        self.assertAlmostEqual(d.varianza(3, 0.5), 6.0, places=10)
        self.assertAlmostEqual(d.desv_estandar(3, 0.5), math.sqrt(6.0), places=10)
        self.assertAlmostEqual(d.alfa_3(3, 0.5), math.sqrt(1.5), places=10)
        self.assertAlmostEqual(d.alfa_4(3, 0.5), 31 / 6, places=10)

        # p = 1 (asimetría y curtosis no definidas)
        self.assertIsNone(d.alfa_3(3, 1))
        self.assertIsNone(d.alfa_4(3, 1))


class TestGraficaEInterfaz(unittest.TestCase):
    """Pruebas de estabilidad para GraficaPMF y Ventana."""

    def test_grafica_pmf(self):
        grafica = GraficaPMF()
        xs = list(range(3, 15))
        ys = [d.BinNeg_Igual(3, 0.5, x) for x in xs]

        grafica.graficar(xs, ys, resaltar=lambda x: x == 5, duracion=50)
        # Verifica que se hayan dibujado tantas barras como elementos en xs
        self.assertEqual(len(grafica.ax.patches), len(xs))

        grafica.limpiar()
        self.assertEqual(len(grafica.ax.patches), 0)

    def test_ventana_todos_los_modos(self):
        ventana = Ventana()
        ventana.spin_r.setValue(3)
        ventana.spin_p.setValue(0.5)
        ventana.spin_k.setValue(5)

        # Probar los 5 modos simples: =, <, <=, >, >=
        for modo in range(5):
            ventana.combo_tipo.setCurrentIndex(modo)
            ventana.calcular()
            self.assertGreater(len(ventana.grafica.ax.patches), 0)

        # Probar los 4 tipos de intervalo
        ventana.combo_tipo.setCurrentIndex(5)
        ventana.spin_k1.setValue(3)
        ventana.spin_k2.setValue(6)
        for tipo_int in range(4):
            ventana.combo_int.setCurrentIndex(tipo_int)
            ventana.calcular()
            self.assertGreater(len(ventana.grafica.ax.patches), 0)

        # Probar botón limpiar
        ventana.limpiar()
        self.assertEqual(len(ventana.grafica.ax.patches), 0)
        ventana.close()


if __name__ == "__main__":
    print("=== EJECUTANDO PRUEBAS DE BINOMIAL NEGATIVA ===")
    unittest.main(verbosity=2)

#python tests/test_distribution.py comando prueba debe dar todo ok