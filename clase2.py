print("hola mundo")












#Uso de comilla simple y doble (ambos funciones)
nombre1= 'Juan'
print(nombre1)

nombre2= "ana"
print(nombre2)

#Diccionario: acceso a valores
persona={"nombre": "ana","edad": "26","color_pelo": "castaño"}
print(persona["nombre"])
print(persona["edad"])
print(persona["color_pelo"])
 
#lista : acceso a valores 
vocales=("a","e","i","o","u")
print(vocales[0])

print()

#Asignacion multiples a variables 
a, b, c = 1, 2, 3 
print(a, b, c)

#Mensaje multiple 
mensaje = """
            Hola esto es un mensaje que 
            nos ocupa
            varias
            lineas
            """

print(mensaje)

#El ; para ejecutar varias sentencias 
edad=34; print(edad)

#indicar un caracter separado 
print(1,2,3, sep="-")

print()

producto ="cesta"
cantidad= 45
precio= 32.67
print(f"El producto {producto} cantidad {cantidad} {precio}")

print("el producto %s cantidad %d precio %f" % (producto, cantidad, precio))

print("el producto{} cantidad{} precio {}".format(producto, cantidad, precio))

#convenciones para nombrer variables 
edad_usuario=25
edadusuario=25
PI=3.1416

#ERROR!!!
#2edad=12

#palabras reservas no pueden usarse como nombres de variables 
#def=34


edadUsuario=45
print(edadUsuario)

#CONVERSION DE TIPOS

#convertir float --> int 

print(int(16.8))

#convertir bool --> int 
activo = True
print(activo)

print(int(True))
print(int(False))

#convertir cadena -->
print(float("2.5"))

#convertir a string
print(str(25))

numero_conversion = (str(25))
print(type(numero_conversion))

#Identacion

edad=int(input("Introduce tu edad: ")) 

if edad >= 18:
    print ("Eres mayor de edad")
else:
    print("NO eres mayor de edad")

 #random    numero aleatorio 

print()

import random

n1 = random.randint(0,100)
n2 = random.randrange(0,100)
n3 = random.random()

print("Ejemplo con random en python: ")
print("randint", n1)
print("randrange", n2)
print("random", n3)

import datetime
import time 

print(datetime.datetime.today())
print(datetime.datetime.today)