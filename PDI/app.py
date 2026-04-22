import sys
from PyQt6.QtWidgets import QApplication, QMainWindow
from calculadora_ui import *

class calculadora(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.expresion = ""

        self.ui.n1.clicked.connect(lambda: self.agregar("1"))
        self.ui.n2.clicked.connect(lambda: self.agregar("2"))
        self.ui.n3.clicked.connect(lambda: self.agregar("3"))
        self.ui.n4.clicked.connect(lambda: self.agregar("4"))
        self.ui.n5.clicked.connect(lambda: self.agregar("5"))
        self.ui.n6.clicked.connect(lambda: self.agregar("6"))
        self.ui.n7.clicked.connect(lambda: self.agregar("7"))
        self.ui.n8.clicked.connect(lambda: self.agregar("8"))
        self.ui.n9.clicked.connect(lambda: self.agregar("9"))
        self.ui.n0.clicked.connect(lambda: self.agregar("0"))

        self.ui.suma.clicked.connect(lambda: self.agregar("+"))
        self.ui.resta.clicked.connect(lambda: self.agregar("-"))
        self.ui.por.clicked.connect(lambda: self.agregar("*"))
        self.ui.div.clicked.connect(lambda: self.agregar("÷"))

        self.ui.igual.clicked.connect(self.calcular)

        self.ui.clear.clicked.connect(self.limpiar)
    
    def agregar(self, valor):
        self.expresion += valor
        self.ui.pantalla.setText(self.expresion)

    def calcular(self):
        try:
            resultado = str(eval(self.expresion))
            self.ui.pantalla.setText(resultado)
            self.expresion = resultado
            except Exception:
                self.ui.pantalla.setText("Error")
                self.expresion = ""
    def limpiar(self):
        self.expresion = ""
        self.ui.pantalla.setText("")
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Calculadora()
    ventana.show()
    sys.exit(app.exec())