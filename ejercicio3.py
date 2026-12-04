class Calculadora:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def calcular(self):
        print("Suma:", self.a + self.b)
        print("Resta:", self.a - self.b)
        print("Producto:", self.a * self.b)
        if self.b != 0:
            print("División:", self.a / self.b)
        else:
            print("División: no se puede dividir por cero")
calc = Calculadora(float(input("Número 1: ")), float(input("Número 2: ")))
calc.calcular()