class Animal():

    def __init__(self, edad, nombre):
        self.edad = edad
        self.nombre = nombre

    def sonido(self):
        print(f"{self.nombre} realiza un sonido.")

    def comer(self):
        print(f"{self.nombre} come.")

      
anim1= Animal(8,"Felix")
anim1.sonido()
anim1.comer()

class perro(Animal):
    def __init__(self, edad, nombre):
        super().__init__(edad, nombre)
        self.raza = "Golden Retriver"

    def mostrar_raza(self):
        print(f"{self.nombre} es de raza: {self.raza}")

perr1= perro(1,"max")
perr1.sonido()
perr1.comer()
perr1.mostrar_raza()

class Gato(Animal):
    def __init__(self, edad, nombre):
        super().__init__(edad, nombre)
        self.raza = "Persa"

    def mostrar_raza(self):
        print(f"{self.nombre} es de raza: {self.raza}")

gat1 = Gato(2, "kitty")
gat1.sonido()
gat1.comer()
gat1.mostrar_raza()

class Animal:
    def __init__(self, edad, nombre):
        self.edad = edad
        self.nombre = nombre

    def hacer_sonido(self):
        print("Hace un sonido")


class pajaro(Animal):
    def __init__(self, edad, nombre):
        super().__init__(edad, nombre)

    def hacer_sonido(self):
        super().hacer_sonido()
        print("Pio")

    def volar(self):
        print(f"{self.nombre} esta volando")


paj1 = pajaro(1, "Paco")
paj1.hacer_sonido()
paj1.volar()

class Aguila(pajaro):
    def __init__(self, edad, nombre):
        super().__init__(edad, nombre)
    
    def cazar(self):
        print(f"{self.nombre} caza muy rapido")
    
    def volar (self):
        self.volar
        print(f"{self.nombre} esta volando")

    def comer(self):
        self.comer
        print(f"{self.nombre} come.")

aguil1 = Aguila(5, "TRUENO")
aguil1.cazar()
aguil1.volar()
aguil1.comer()
