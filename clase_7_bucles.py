#print("hola bienvenido a este curso de python")x10


contador = 0 
while contador < 10:
    print("hola bienvenido a este curso de python")
    contador += 1 #contador = contador + 1

#la variable contador es para controlar nuestro bucle 

print()

#Crea un programa que pida al usuario un número entero y que imprima el texto «Coding Giants»
#exactamente tantas veces como indique el número introducido por el usuario.
#Muestra dos implementaciones diferentes y explica lo que ocurre en cada iteración del bucle.

numero = int(input("introduce un numero entere: "))
contador = 0
while contador < numero:
    print("Coding Giants")
    contador += 1
print()

#decrementando el numero 

numero = int(input("introduce numero: "))
while numero > 0:
    print("Coding Giants")
    numero -= 1  #numero = numero - 1



#Modifica el programa anterior para que pida un número y
# muestre una cuenta regresiva desde ese número
#hasta 0.
#Cuando la cuenta regresiva termine, el programa debe mostrar el mensaje “¡BOOM!”.

import time 

numero = int(input("introduce un numero: "))

while numero > 0:
    print(numero)
    numero -= 1
    time.sleep(1)  #pausa de 1 segundo entre cada numero

print("¡BOOM!")

#BREAK
import time 

while True:
    print("ahora no podre detenerme")
    time.sleep(1)
    break  #termina el bucle


#Crea un programa que solo finaliza cuando el usuario escribe la palabra salir.
#El programa debe:
#• Pedir continuamente al usuario que escriba algo.
#• Repetir (mostrar) en pantalla lo mismo que el usuario ha introducido, precedido por la palabra
#“Eco:”.
#• Terminar únicamente cuando el usuario escriba “salir”, mostrando entonces un mensaje de
#despedida.

while True:
    texto = input("Escribe algo: ")
    if texto == "salir":
        break
    print(texto)
print("¡Adiós!")


#Crea un programa en Python que haga que el ordenador elija un número al azar y el usuario tenga que
#adivinarlo.
#Cada vez que el usuario escriba un número, el programa debe responder con uno de los siguientes mensajes:
#• “Demasiado pequeño ” si el número introducido es menor que el número secreto.
#• “Demasiado grande ” si el número introducido es mayor.
#• “¡Felicidades, adivinaste el número!” si el número es correcto.
#Además, el programa debe mostrar cuántos intentos ha necesitado el usuario para acertar.

import random 
numero_secreto = random.randint(1, 100)  
intentos = 20
while intentos > 0:
    intento = int(input("Adivina el número (entre 1 y 100): "))
    intentos -= 1
    if intento < numero_secreto:
        print("Demasiado pequeño")
    elif intento > numero_secreto:
        print("Demasiado grande")
    else:
        print("¡Felicidades, adivinaste el número!")
        break

