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
        self.ui.div.clicked.connect(lambda: self.agregar("/"))
        self.ui.coma.clicked.connect(lambda: self.agregar("."))
        self.ui.borrar.clicked.connect(self.borrar_ultimo)
        self.ui.delnum.clicked.connect(self.borrar_numero)   
        self.ui.percent.clicked.connect(self.porcentaje)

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
    def borrar_ultimo(self):
        self.expresion = self.expresion[:-1]
        self.ui.pantalla.setText(self.expresion)

    def borrar_numero(self):
        self.expresion = re.sub(r"[\d.]+$", "", self.expresion)
        self.ui.pantalla.setText(self.expresion)

    def porcentaje(self):
        m = re.search(r"([+\-*/])(\d+\.?\d*)$", self.expresion)
        if not m:
            return  
        operador = m.group(1)
        b = float(m.group(2))
        try:
            a = eval(self.expresion[:m.start()]) 
        except Exception:
            return
        if operador in "+-":
            valor = a * b / 100
        else:
            valor = b / 100 
        self.expresion = self.expresion[:m.start()] + operador + str(round(valor, 10))
        self.ui.pantalla.setText(self.expresion)
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = calculadora()
    ventana.show()
    sys.exit(app.exec())
