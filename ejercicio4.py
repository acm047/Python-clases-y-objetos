class Persona:
    def __init__(self, nombre="", fecha_nacimiento="", profesion=""):
        self.nombre = nombre
        self.fecha_nacimiento = fecha_nacimiento
        self.profesion = profesion

    def get_datos(self):
        return self.nombre, self.fecha_nacimiento, self.profesion

    def visualizar(self):
        print(f"Nombre: {self.nombre} | Nacimiento: {self.fecha_nacimiento} | Profesión: {self.profesion}")

p = Persona("Angie", "16/11/2005", "Desarrolladora")
p.visualizar()