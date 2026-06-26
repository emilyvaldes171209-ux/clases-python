# Crea un programa sencillo que pida al usuario dos
# números y muestre el resultado de dividir el primero
# entre el segundo por pantalla.
# El programa debe comprobar que la operación pueda
# realizarse correctamente y mostrar el resultado.

dividendo = float(input("introduce el dividendo: "))
divisor = float(input("introduce el divisor: "))

if divisor != 0:
    resultado = dividendo / divisor
    print(f"resultado de la division es: {resultado}") #otra manera
    print(f"resultado de la division es: ", resultado)

if divisor == 0:
    print("No se puede realizar la operacion de division")


print()
#estructura IF evaluacion contenido variable 

variable = 19

if variable:
    print("contiene informacion")
else:
    print("no contiene informacion")


print()

#evaluar booleano

variable = 20 
if variable == True:
    print("contiene informacion")
else:
    print("no contiene informacion")

#IF abreviado 

num1 = 5
num2 = 10
if num1 > num2:
    print(f"{num1} es mayor que {num2}")
    

dividendo = float(input("introduce el dividendo: "))
divisor = float(input("introduce el divisor: "))

if divisor != 0:
    resultado = dividendo / divisor
    print(f"resultado de la division es: {resultado}") 
else:

    print("No se puede realizar la operacion de division")
    

#IF - else abraviado 

a = 2
b = 330

if (a > b):
    print("A")
else:
    print("8")

print("A") if a > b else print("B")
    




