class Lista:
    def __init__(self, limite=5):
        self.elementos = []
        self.limite = limite
    def agregar(self, elemento):
        if not self.esta_llena():
            self.elementos.append(elemento)
        else:
            print("La lista esta llena")
    def esta_vacia(self):
        return len(self.elementos) == 0
    def esta_llena(self):
        return len(self.elementos) >= self.limite
    def recorrer_y_mostrar(self):
        for item in self.elementos:
            print("Elemento:", item)
mi_lista = Lista(limite=3)
print("¿Vacia?:", mi_lista.esta_vacia())
mi_lista.agregar("Lunes")
mi_lista.agregar("Martes")
mi_lista.recorrer_y_mostrar()
print("¿Llena?:", mi_lista.esta_llena())
