#Crea un programa en Python usando programación orientada a objetos.

#1. Crea una clase Circulo que reciba el radio en el constructor y 
#calcule automáticamente el área y el perímetro.
#. Añade métodos para mostrar el área y el perímetro.

#2. Crea una clase Rectangulo que reciba base y altura en el constructor
#  y calcule automáticamente el área y el perímetro.
# Añade métodos para mostrar el área y el perímetro.

#3. Crea al menos dos círculos y dos rectángulos y muestra sus resultados por pantalla.

'EJERCICIO 1:'
print()
#constantes
NUMERO_PI = 3.14
class Circulo():

    def __init__(self, radio):
        self.radio = radio
        self.area = radio * radio * NUMERO_PI
        self.perimetro = 2 * NUMERO_PI * radio

    def mostrar_area(self):
        print(f"El area del circulo es {self.area} " )
    
    def mostrar_perimetro(self):
        print(f"El perimetro del circulo es {self.perimetro} " )

circulo1 = Circulo(5)
circulo1.mostrar_area()
circulo1.mostrar_perimetro()

print()
print()
'EJERCICIO 2:'
print()

class Rectangulo():

    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
        self.area = base * altura
        self.perimetro = 2 * (base + altura)

    def mostrar_area(self):
        print(f"El area del rectangulo es {self.area}")
    
    def mostrar_perimetro(self):
        print(f"El perimetro del rectangulo es {self.perimetro}")

# Ejemplo de uso para verificar que funciona:
rectangulo1 = Rectangulo(20, 30)
rectangulo1.mostrar_area()
rectangulo1.mostrar_perimetro()


print()
print()
'EJERCICIO 3:'
print()

print("Resultados de los Círculos:")
circulo_pequeno = Circulo(3)
circulo_grande = Circulo(10)

circulo_pequeno.mostrar_area()
circulo_pequeno.mostrar_perimetro()
print() 
circulo_grande.mostrar_area()
circulo_grande.mostrar_perimetro()

print()

print("Resultados de los Rectángulos:")
rectangulo1 = Rectangulo(2, 8)
rectangulo2 = Rectangulo(5, 5)

rectangulo1.mostrar_area()
rectangulo1.mostrar_perimetro()
print() 
rectangulo2.mostrar_area()
rectangulo2.mostrar_perimetro()