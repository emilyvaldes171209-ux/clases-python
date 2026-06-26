"""
PREGUNTAS
"""

"""
1. ¿Qué es una variable?
Una variables es como una caja con nombre donde se guarda informacion
"""

edad = 12
print(edad)

"""
2. ¿Para qué sirve un if?
el if es una condicion,para tomar deciciones
"""
edad =18

if edad >= 18:
    print("Eres mayor de edad")

else:
    print("eres menor de edad")

"""
3. ¿Cuál es la diferencia entre for y while?
for era para cuendo sabes cuantas veces quieres repetir algo, y el while no 
"""
for i in range(5):
    print(i)

contador = 0

while contador < 5: 
    print(contador)
    contador += 1

"""
4. ¿Qué hace el operador %?
devuelve el resto de una division
"""
for i in range (1, 6):
    if i % 2 == 0:
        print(i, "es par")
    else:
        print(i, "es impar")

"""
5. ¿Qué es una lista en Python?
una lista de python es como una caja donde guardas varias cosas
"""
print("ejercicio 5")
numeros = [1, 2, 3]
print(numeros)
print(numeros[1])

"""
6. ¿Cómo generamos un número aleatorio?
con la libreria random 
"""
import random
print(random.randint(1, 3))
print(random.random)
print(random.randrange)

"""
7. Si quiero repetir algo 10 veces, ¿qué tipo de bucle usarías?
usaria el for
"""
for i in range(10):
    print("hola")

"""
8. ¿Cuándo usarías while en vez de for?
cuando no se cuentas veces se repetira el bucle
"""
respuesta = ""
while respuesta != "salir":
    respuesta = input("escribe la palabra salir del terminal: ")