# Escribe una función llamada es_par que tome un número como parámetro 
# y devuelva True si el número es par y False si es impar.
numero = int(input("Introduce un número: "))
def es_par(numero):
    if numero % 2 == 0:
        print("El numero es impar")

    else:
        print("El numero es par") 
print(es_par(numero))   






def dividir(a, b):
    if b==0:
        return "el divisor no puede ser 0"
    elif a % b ==0:
        return f"la division entre {a} y {b} es exacta"
    else:
        return
    






#Crea una función que reciba los siguientes argumentos:
#• nombre (str)
#• edad (int)
#• altura_m (float)
#La función debe devolver un texto con el siguiente formato:
#"María, 20 años, 1.75 m de altura"

def datos_personales(nombre, edad, altura_m):
    return f"{nombre}, {edad} años, {altura_m} m de altura"
print(datos_personales("María", 20, 1.75))
print(datos_personales("Juan", 25, 1.80))

Crea una función que solicite al usuario su nombre de usuario y su contraseña.
La función debe devolver:
• "Verdadero" si el usuario y la contraseña coinciden con los datos correctos.
• "Falso" en cualquier otro caso.
La función debe recibir como parámetros el usuario correcto y la contraseña correcta.

#Ejercicio_1:
#Crea una función que devuelva una lista de números aleatorios.
#El tamaño de la lista debe establecerse mediante un parámetro de la función.
#Además:
#dentro de ese rango.
#La función debe recibir

import random 

def lista_aleatoria(tamaño: int, minimo: int, maximo: int) -> list:
    lista_numeros = []
    for _ in range(tamaño):
        numero_aleatorio = random.randint(minimo, maximo)
        lista_numeros.append(numero_aleatorio)
    return lista_numeros

print()
print()
def lista_aleatoria(tamaño: int, minimo: int, maximo: int) -> list:
    lista_numeros = []
    for _ in range(tamaño): 
        lista_numeros.append(random.randint(minimo, maximo))
    return lista_numeros

longitud = int(input("Introduce el tamaño de la lista: "))
minimo = int(input("Introduce el valor mínimo: "))  
maximo = int(input("Introduce el valor máximo: "))

print(lista_aleatoria(longitud, minimo, maximo))
