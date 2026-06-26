#Crea un programa que pregunte al usuario un número y determine si es positivo, negativo o igual a cero. Usa
#la estructura if - elif - else.

numero = float(input("Introduce un número: "))

if numero > 0:
    print("El número es positivo.")
elif numero < 0:
    print("El número es negativo.")
else:
    print("El número es igual a cero.")

if numero > 0:
    print("El número es positivo.")
else:
    if numero < 0:
        print("El número es negativo.")
    else:
        print("El número es igual a 0.")

