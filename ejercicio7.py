class Lista:
    def __init__(self, max_elementos=3):
        self.datos = []
        self.max_elementos = max_elementos
    def agregar(self, item):
        if len(self.datos) < self.max_elementos:
            self.datos.append(item)
    def esta_vacia(self):
        return len(self.datos) == 0
    def esta_llena(self):
        return len(self.datos) == self.max_elementos
    def mostrar(self):
        for item in self.datos:
            print(item)
lista = Lista()
print("Vacía:", lista.esta_vacia())
lista.agregar("A")
lista.agregar("B")
lista.mostrar()
print("Llena:", lista.esta_llena())