class Numero:
    def __init__(self, valor):
        self.valor = valor
        
    def cuadrado(self):
        return self.valor ** 2

    def cubo(self):
        return self.valor ** 3

    def mostrar(self):
        print(f"Número: {self.valor} | Cuadrado: {self.cuadrado()} | Cubo: {self.cubo()}")

n = Numero(int(input("Ingresa un número: ")))
n.mostrar()