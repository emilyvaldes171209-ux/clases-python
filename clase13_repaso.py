#EJERCICIO_1
#Crea las siguientes variables y asígnales el valor 3 usando el tipo de dato correcto:
#    x_int → número entero
#    x_float → número decimal
#    x_str → texto
#Después, imprime las tres variables.

int(3)
float(3.0)
str = "3"

print(type(int))
print(type(float))
print(type(str))





#EJERCICIO_2
#Crea una variable llamada text_number que contenga el texto "290".
#Convierte ese texto a número entero y guárdalo en una variable llamada x.
#Muestra el valor de x.

text_number= "290"
x = int(text_number)
print(x)



#Escribe un programa que:
#    1. Pida al usuario la base y la altura de un triángulo.
#    2. Guarde esos valores en las variables:
#        - triangle_base
#        - triangle_height
#    3. Calcule el área del triángulo y guarde el resultado en la variable:
#        - triangle_area
#    4. Muestre por pantalla el siguiente mensaje:
#        El área del triángulo con base XX y altura YY es ZZ

triangle_base=float(input("introduce la base del triangulo :"))
triangle_height=float(input("introduce la atura del triangulo :"))

triangle_area=(triangle_base * triangle_height) / 2

print(f"el area del triangulo con base {triangle_base} y la altura {triangle_height} es {triangle_area}")


#Escribe un programa que:
#    1. Pida al usuario su edad.
#    2. Si la edad es 18 años o más, muestre el mensaje:
#        Eres mayor de edad
#    3. Si la edad es menor de 18, muestre el mensaje:
#        Todavía no eres mayor de edad. Te faltan XX años para serlo.
#Sustituye XX por el número de años que faltan.

edad = int(input("introduce tu edad :"))
if edad >= 18:
    print("eres mayor de edad")
else:
    mayor_edad= 18 - edad
    print(f"todavia no eres mayor de edad, te faltan {mayor_edad} años para serlo")


#   Escribe un programa que:
#   1. Pida al usuario un número entero que represente cuántas veces quiere tirar un dado.
#    2. Simule esas tiradas de un dado de 6 caras.
#    3. Muestre por pantalla el resultado de cada tirada.
#Cada tirada del dado debe ser un número aleatorio entre 1 y 6.

import random 

n = int(input("introduce el numero de veces qeu se tira el dado"))

for i in range (n) :
    resultado = random.randint(1,6)
    print(f"tirada {i+1}: {resultado}")


#Escribe una función llamada unir_palabras que reciba dos parámetros:
#•	texto → una cadena de texto (str)
#•	n → un número entero (int)
#La función debe devolver un nuevo texto que sea 
# el resultado de repetir texto n veces seguidas.   

def unir_palabras(texto: str, n: int) -> str:
    palabra_repetida= texto * n
    return palabra_repetida

print(unir_palabras("Manzana", 6 ))

#for
