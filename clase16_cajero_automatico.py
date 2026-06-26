#Desarrolla un programa que simule el funcionamiento 
# básico de un cajero automático.
#El programa debe mostrar un menú con distintas 
#opciones y permitir al usuario interactuar con él mientras
#no seleccione la opción de salir.
#El cajero comenzará con un saldo inicial de 0 euros
#y deberá permitir las siguientes operaciones:
#• Realizar un depósito, sumando una cantidad
#introducida por el usuario al saldo.
#• Realizar una retirada, restando una cantidad 
#al saldo, siempre que haya dinero suficiente.
#• Consultar el saldo actual de la cuenta.
#• Salir del cajero automático, finalizando el programa.
#El programa debe utilizar funciones para organizar 
#el código y un bucle que mantenga el menú activo hasta
#que el usuario decida salir.


def menu_principal():
    print("===========================")
    print("==. CAJETO AUTOMÁTICO.   ==")
    print("===========================")
    print("\n Selecciona una de estas opciones: ")
    print("1. Sacar dinero")
    print("2. Insertar dinero")
    print("3. Consultar saldo de la cuenta")
    print("4. Salir")

def obtener_opcion_usuario():
    return int(input("Tu eleccion es: "))

#funcion para obntener la cantidad de dinero 
def obtener_cantidad(texto):
    return float(input(texto))

#funcion para mostrar el saldo 
def mostrar_saldo_cuenta(saldo):
    print(f"\n El saldo de la cuenta es {saldo}")

#ingresar dinero
def ingresar_saldo(saldo):
    cantidad_ingresada = obtener_cantidad("¿Cuanto dinero quiere ingresar?")
    saldo = saldo + cantidad_ingresada
    mostrar_saldo_cuenta(saldo)
    return saldo 

#funcion retirar dinero
def retirar_dinero(saldo):
    cantidad_retirada = obtener_cantidad("¿Cuanta cantidad quierees retirar?")

    if cantidad_retirada > saldo:
        print("Operacion cancelada, no hay saldo suficiente en la cuneta")
        return saldo
    else:
        saldo = saldo - cantidad_retirada
        print(f"La cantidad retirada es {cantidad_retirada}")
        mostrar_saldo_cuenta(saldo)
        return saldo 


#Variables para el cajero 
saldo = 0
opcion = 0

while opcion != 4:
    menu_principal()
    opcion = obtener_opcion_usuario()

    if opcion == 1:
        retirar_dinero(saldo)
        pass
    elif opcion == 2:
        saldo = ingresar_saldo(saldo)
        pass
    elif opcion == 3:
        mostrar_saldo_cuenta(saldo)
        pass
    elif opcion == 4:
        print("Apagando el cajero")
        pass
    else:
        print("Datos invalidos")
        pass