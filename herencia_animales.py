"""
En este ejercicio vamos a aprender cómo funciona la herencia en programación.

Primero crearemos una clase general llamada Animal, que tendrá características comunes a todos los animales, como su edad y su nombre.
Además, todos los animales podrán hacer un sonido y comer.

Después crearemos otras clases que heredan de Animal, es decir, que representan tipos específicos de animales.

Por ejemplo:
    - Perro → un tipo de Animal que tiene una raza y cuyo sonido es ladrar.
    - Gato → un tipo de Animal que también tiene una raza y cuyo sonido es maullar.

Gracias a la herencia, las nuevas clases podrán utilizar los atributos y métodos de la clase Animal 
sin tener que volver a escribirlos, y además podrán añadir sus propias características o modificar 
comportamientos, como el sonido que hace cada animal.

AMPLIACIÓN:
Crea una clase (Pájaro) y añade el método volar().
Esta clase debe heredar de la clase Animal.
Después, crea otra clase llamada (Águila) que herede de la clase Pájaro.
Esta clase debe tener un método cazar() (cazar), en el cual llamaremos al método volar() de la clase
padre o super clase.
Por último, crea un objeto de la clase Águila y llama a todos sus métodos.
"""
#Superclase --> Clase Animal es la plantilla a través de la cual vamos a generar objetos
class Animal():

    def __init__(self, edad, nombre):
        self.edad = edad
        self.nombre = nombre

    def hacer_sonido(self):
        print(f"{self.nombre} hace un sonido")

    def comer (self):
        print(f"{self.nombre} esta comiendo")


class Perro(Animal):
    def __init__(self, edad, nombre):
        super().__init__(edad, nombre)
        self.raza = "Yorsay"

    def mostrar_raza(self):
        print(f"{self.nombre} es de la raza: {self.raza}")

    def hacer_sonido(self):
        super().hacer_sonido()
        print("Guau Guau")


class Gato(Animal):
    def __init__(self, edad, nombre):
        super().__init__(edad, nombre)
        self.raza = "siamés"

    def mostrar_raza(self):
        print(f"{self.nombre} es de la raza: {self.raza}")
    
    def hacer_sonido(self):
        super().hacer_sonido()
        print ("miau miau")


class pajaro(Animal):
    def __init__(elf, volar, edad, nombre):
        super().__init_(edad, nombre, volar)

    def hacer_sonido(self):
        super().hacer_sonido()
        print("Pio")

    def volar (self):
        print(f"{self.nombre} esta volando")
    
class Aguila(pajaro):
    def __init__(self, edad, nombre):
        super().__init__(edad, nombre)
    
    def cazar(self):
        self.volar
        print(f"{self.nombre} caza muy rapido")
        



animal1= Animal(5, "Mika")
animal1.hacer_sonido()#Llamada a la función hacer_sonido
animal1.comer()
print()

perro1 = Perro(6, "Rex")
perro1.hacer_sonido()
perro1.comer()
perro1.mostrar_raza()
print()

gato1 = Gato(3, "michu")
gato1.hacer_sonido()
gato1.comer()
gato1.mostrar_raza()

