class Persona:
    def __init__(self, nombre="", fecha_nacimiento="", anio_graduacion=0):
        self.nombre = nombre
        self.fecha_nacimiento = fecha_nacimiento
        self.anio_graduacion = anio_graduacion

    def get_datos(self):
        return self.nombre, self.fecha_nacimiento, self.anio_graduacion

    def visualizar(self):
        print(f"Nombre: {self.nombre} | Nacimiento: {self.fecha_nacimiento} | Graduación: {self.anio_graduacion}")

p2 = Persona("Camila", "16/11/2005", 2027)
p2.visualizar()