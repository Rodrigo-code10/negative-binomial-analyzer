
import sys

from PySide6.QtCore import QEasingCurve, QPropertyAnimation
from PySide6.QtWidgets import QApplication

from src.interfaz import Ventana, ESTILO


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet(ESTILO)
    ventana = Ventana()
    ventana.setWindowOpacity(0.0)
    ventana.show()

    # Fade-in al abrir
    fade = QPropertyAnimation(ventana, b"windowOpacity")
    fade.setDuration(500)
    fade.setStartValue(0.0)
    fade.setEndValue(1.0)
    fade.setEasingCurve(QEasingCurve.OutCubic)
    fade.start()
    ventana._fade = fade  # evitar que el recolector la destruya

    sys.exit(app.exec())


if __name__ == "__main__":
    main()