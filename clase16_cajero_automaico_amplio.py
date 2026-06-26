def menu_principal():
    print("\n==============================")
    print("      CAJERO AUTOMÁTICO      ")
    print("==============================")
    print("\nSeleccione una opción:")
    print("1. Depósito")
    print("2. Retirada")
    print("3. Consultar saldo de la cuenta")
    print("4. Historial de transacciones")
    print("5. Salir")
 
 
def obtener_opcion_del_usuario():
    return int(input("Tu elección es: "))
 
 
def obtener_cantidad(texto):
    return float(input(texto))
 
 
def mostrar_saldo_cuenta(saldo):
    print(f"\nEl saldo de la cuenta es {saldo}")
 
 
def deposito(saldo):
    cantidad_deposito = obtener_cantidad("¿Cuánto le gustaría depositar?")
    saldo = saldo + cantidad_deposito
    mostrar_saldo_cuenta(saldo)
    return saldo
 
 
def retirada(saldo):
    cantidad_retirada = obtener_cantidad("¿Cuánto le gustaría retirar?")
 
    if cantidad_retirada > saldo:
        print("Operación no válida, no hay saldo suficiente en la cuenta")
        return saldo
    else:
        saldo = saldo - cantidad_retirada
        print(f"La cantidad retirada es {cantidad_retirada}")
        mostrar_saldo_cuenta(saldo)
        return saldo
 
 
def comprobar_datos_validos(base_datos_clientes, tarjeta, pin):
    for cliente in base_datos_clientes:
        if cliente[0] == tarjeta:
            return cliente[1] == pin
    return False
 
 
def obtener_saldo_cliente(base_datos_clientes, tarjeta):
    for cliente in base_datos_clientes:
        if cliente[0] == tarjeta:
            return cliente[2]
    return 0
 
 
def actualizar_historial_cliente(base_datos_clientes, tarjeta, transaccion):
    for cliente in base_datos_clientes:
        if cliente[0] == tarjeta:
            cliente[3].append(transaccion)
 
 
def mostrar_historial_cliente(base_datos_clientes, tarjeta):
    for cliente in base_datos_clientes:
        if cliente[0] == tarjeta:
            for i in range(len(cliente[3])):
                print(f"{i + 1}. {cliente[3][i]}")
 
 
saldo = 0
opcion = 0
 
base_datos_clientes = [
    ["0001", "1234", 0, []],
    ["0002", "1111", 120, []],
    ["0003", "3232", 1223.33, []]
]
 
tarjeta_introducida = input("Introduzca el número de tarjeta:")
pin_introducido = input("Introduzca el PIN:")
 
if comprobar_datos_validos(base_datos_clientes, tarjeta_introducida, pin_introducido):
 
    saldo = obtener_saldo_cliente(base_datos_clientes, tarjeta_introducida)
 
    while opcion != 5:
        menu_principal()
        opcion = obtener_opcion_del_usuario()
 
        if opcion == 1:
            saldo = deposito(saldo)
            actualizar_historial_cliente(base_datos_clientes, tarjeta_introducida, "Depósito")
 
        elif opcion == 2:
            saldo = retirada(saldo)
            actualizar_historial_cliente(base_datos_clientes, tarjeta_introducida, "Retirada")
 
        elif opcion == 3:
            mostrar_saldo_cuenta(saldo)
            actualizar_historial_cliente(base_datos_clientes, tarjeta_introducida, "Consulta de saldo")
 
        elif opcion == 4:
            mostrar_historial_cliente(base_datos_clientes, tarjeta_introducida)
 
        elif opcion == 5:
            print("Apagando el cajero automático")
 
        else:
            print("Datos no válidos")
 
else:
    print("Error: Tarjeta o PIN incorrectos")