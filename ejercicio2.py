class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return 3.1416 * (self.radio ** 2)

c = Circulo(float(input("Ingresa el radio: ")))
print("Área del círculo:", c.area())