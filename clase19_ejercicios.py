"""
El objetivo de la tarea FizzBuzz es escribir un programa que 
muestre en pantalla los números del 1 al 100, 
pero en lugar de mostrar los números divisibles entre 3, debe escribir Fizz;
 los divisibles entre 5, Buzz; 
y los divisibles entre 3 y 5, FizzBuzz.
"""
print("ejercicio 1")

for numero in range (1, 101):
    if numero % 3 == 0 and numero % 5 == 0:
        print("FizzBuzz")
    elif numero % 3 == 0:
        print("fizz")

    elif numero % 5 == 0:
        print("buzz")
    else:
        print(numero)


print("ejercicio 2")
"""
Escribe un programa que muestre en pantalla el siguiente patrón:
1
2 2
3 3 3
4 4 4 4
5 5 5 5 5
6 6 6 6 6 6
"""

numero = int(input("Escribe un numero: "))
for n in range(numero + 1):
    for e in range(n):
        print(n, end=" ")
    print()


print("ejercicio 3")
"""
Escribe un programa que, dada una lista de números, muestre:
• El número más pequeño.
• El número más grande.
Debes recorrer la lista número por número y comparar cada 
valor para encontrar cuál es el menor y cuál es
el mayor.
Por ejemplo, si tenemos la lista:
[1, -8, 7, 11, 2, -6, 0]
El programa debería mostrar:
Número más pequeño: -8
Número más grande: 11
"""
numeros = [1, -8, 7, 11, 2, -6, 0]

menor = numeros[0]
mayor = numeros[0]

for i in numeros:
    if menor > i:
        menor = i
    if mayor < i:
        mayor = i
    
print("numero mas pequeño: ", menor)
print("numero mas grande: ", mayor)

print("Ejercicio 4")
"""
Tarea 4 – Contar palabras y letras

Dado un texto por ejemplo ("ABC example text for our program"), el programa debe:

    1. Mostrar el texto en pantalla.
    2. Contar cuántas palabras tiene (contando los espacios).
    3. Contar cuántas letras tiene (sin contar los espacios).
    4. Mostrar cuántas veces aparece cada letra utilizando un diccionario.

Importante:
No se deben diferenciar mayúsculas y minúsculas (por ejemplo, “A” y “a” cuentan como la misma letra).

Los espacios no se cuentan como letras.
"""
{"nombre":"Ana", "edad": "18"}

texto = "ABC example text for our program"
print(texto)

diccionario = {}
palabra = 1
letras = 0

for i in texto:
    i = i.lower()
    if i == '':
        palabra += 1
    
    else:
        letras += 1
        if i in diccionario:
            diccionario [i]+= 1
        else:
            diccionario [i]= 1

print("palabra",palabra, "letras",letras, "numero de veces que aparece cada letra", diccionario)


print()
print()
print("Ejercicio 5")
"""
El programa consiste en jugar a cara o cruz.
El jugador deberá adivinar qué saldrá a continuación.
Si acierta, el jugador recibirá el punto; si no acierta, el punto lo recibirá el ordenador.Docstring para 5__cara_cruz
"""
