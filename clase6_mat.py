#Crea un programa que pida al usuario dos números y un operador matemático (+, -, *, /).
#El programa debe mostrar el resultado de la operación o un mensaje de error si el operador no es válido.
#Si el usuario intenta dividir entre 0, debe mostrar un aviso especial.

numero_1 = float(input("Introduce el primer número: "))
numero_2 = float(input("Introduce el segundo número: "))
operador = input("Introduce un operador (+, -, *, /): ")

match operador:
    case '+':
        resultado = numero_1 + numero_2
        print(f"el resultado de la suma es {resultado}")
    case '-':
        resultado = numero_1 - numero_2
        print(f"El resultado de la resta es {resultado}")
    case '*':
        resultado = numero_1 * numero_2
        print(f"El resultado de la multiplicacion es {resultado}")
    case '/':
        if numero_2 != 0:
            resultado = numero_1 / numero_2
            print(f"El resultado de la division es {resultado}")
        else:
            print("Error: No se puede dividir entre 0.")
    case _:
        print("Error: Operador no válido.")