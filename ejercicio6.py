class Hora:
    def __init__(self, h=0, m=0, s=0):
        self.h = h
        self.m = m
        self.s = s
    def avanzar(self):
        self.s += 1
        if self.s == 60:
            self.s = 0
            self.m += 1
        if self.m == 60:
            self.m = 0
            self.h = (self.h + 1) % 24
    def poner_a_cero(self):
        self.h = self.m = self.s = 0
    def visualizar(self):
        print(f"{self.h}:{self.m}:{self.s}")
hora = Hora(10, 20, 59)
hora.visualizar()
hora.avanzar()
hora.visualizar()
hora.poner_a_cero()
hora.visualizar()