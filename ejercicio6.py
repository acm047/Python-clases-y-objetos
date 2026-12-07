class Hora:
    def __init__(self, h=0, m=0, s=0):
        self.h, self.m, self.s = h, m, s

    def avanzar(self):
        self.s += 1
        if self.s >= 60:
            self.s = 0
            self.m += 1
        if self.m >= 60:
            self.m = 0
            self.h = (self.h + 1) % 24

    def poner_a_cero(self):
        self.h = self.m = self.s = 0

    def ver(self):
        print(f"{self.h:02d}:{self.m:02d}:{self.s:02d}")

h = Hora(10, 59, 59)
h.avanzar()
h.ver()