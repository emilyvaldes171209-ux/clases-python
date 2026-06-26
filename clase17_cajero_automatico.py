#Enunciado del ejercicio: Calculadora inteligente
#Desarrolla un programa en Python que permita interpretar una frase escrita en lenguaje natural y
#convertirla en una operación matemática, mostrando posteriormente el resultado por pantalla.
#El programa deberá leer una frase introducida por el usuario, reconocer los números y los operadores
#escritos con palabras y transformarlos en una expresión matemática válida.
#• Especificaciones
#El programa debe cumplir los siguientes requisitos:
#o Solicitar al usuario una frase por teclado.
#o Dividir la frase en palabras individuales.
#o Traducir cada palabra a su representación numérica o a su operador correspondiente.
#o Construir una expresión matemática a partir de las palabras traducidas.
#o Calcular el resultado de la operación de izquierda a derecha.
#o Mostrar el resultado final por pantalla.
#• Condiciones
#o El programa debe reconocer números escritos con palabras en el rango 0 a 19.
#o Debe reconocer los siguientes operadores:
#o Suma
#o Resta
#o Mul:plicación
#o División
#Las palabras que no correspondan a números u operadores deben ignorarse.
#No es necesario tener en cuenta la prioridad de las operaciones.
#• Restricciones técnicas
#o Se deben u:lizar listas para almacenar los números y operadores.
#o El uso de funciones es obligatorio.
#o Se recomienda el

#ejemplo
#base_datos = [
#    ["0", "cero", "nulo"],      # Fila 1
#    ["1", "uno"],               # Fila 2
#    ["+", "más", "sumar"]       # Fila 3
#]

#lista de sinonimos para numeoros y operadores
cero = ["0", "cero", "nulo", "ninguno"]
uno = ["1", "uno", "unidad"]
dos = ["2", "dos", "par"]
tres =["3", "tres"]
cuatro =["4", "cuatro"]
cinco =["5", "cinco"]
seis =["6", "seis"]
siete =["7", "siete"]
ocho =["8", "ocho"]
nueve =["9", "nueve"]
diez =["10", "diez"]
once =["11", "once"]
doce =["12", "doce"]
trece = ["13", "trece"]
catorce = ["14", "catorce"]
quince = ["15", "quince"]
dieciseis = ["16", "dieciseis", "dieciséis"]
diecisiete = ["17", "diecisiete"]
dieciocho = ["18", "dieciocho"]
diecinueve = ["19", "diecinueve"]
veinte = ["20", "veinte"]

mas = ["+", "mas", "sumar", "suma"]
menos = ["-", "menos", "restar", "resta"]
por = ["*", "por", "multiplicar", "multiplicacion"]
dividir = ["/", "partido", "dividir", "division", "dividido"]

#Combinamos todas las listas en una 
# lista base que utilizaremos para traducir
base_datos = [cero, uno, dos, tres, cuatro, cinco, seis,siete, ocho, nueve, diez,
              once, doce, trece, catorce, quince, dieciseis, diecisiete, dieciocho,
              diecinueve, veinte, mas, menos, por, dividir]

#Funcion que traduce las palabras a numeros u operadores 
def traducir (palabra):
    for simbolo in base_datos:
        for palabra_clave in simbolo:
            if palabra == palabra_clave:
                return simbolo[0]
    return ""

#Funcion que realiza las operaciones arirmeticas
def calcular (numero1, numero2, operador):
    if operador == '+':
        return numero1 + numero2
    if operador == '-':   
        return numero1 - numero2
    if operador == '*':
        return numero1 * numero2
    if operador == '/':
        return numero1 / numero2



#Funcion para transformar texto a operacion matematica
def calcular_desde_texto(texto):
    #Guarda el resultado final de la operacion (ejemplo 78)
    resultado = 0
    #Ejemplo "7" "34"
    numero = ""
    operacion = ""

    for caracter in texto:
        #Si el caracter es digito
        if caracter.isdigit():
            numero += caracter 
        #Si el caracter NO es digito
        elif numero:
            if operacion =="":
                resultado = int(numero)
            else:
                resultado = calcular(resultado, int(numero), operacion)
            numero = ""
            operacion = caracter

    if numero:
        if operacion == "":
            resultado = int(numero)
        else:
            resultado = calcular (resultado, int(numero), operacion)

    return resultado 

continuar = ""
while continuar !="n": 

    expresion = ""
    texto = input("Introduce texto: ")
    for palabra in texto.split(" "):
        expresion += traducir (palabra)

    print(expresion)
    print(calcular_desde_texto(expresion))

    continuacion = input("¿desea continuar (S / N)")
    print("Hasta luego!")