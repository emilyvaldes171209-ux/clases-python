#Diferencias entre listas y diccionarios 

listas = ["juan", 18, "salamanca"]
print(listas[2])

lista2 = {"nombre": "juan", "edad": 18, "ciudad": "salamanca"}
print(lista2["ciudad"])

print()

#operadores de comparacion
numero_a = 10
numero_b = 20

resultado = numero_a > numero_b
print(f"numero_a > numero_b ¨{resultado}")

resultado = numero_a < numero_b 
print(f"numero_a > numero_b ¨{resultado}")

resultado = numero_a != numero_b
print(f"numero_a ! numero_b ¨{resultado}")

resultado = numero_a == numero_b
print(f"numero_a == numero_b ¨{resultado}")

print()

#CONDICINAL IF/ELSE/ELIF
numero_c = 7
numero_d = 0
numero_e = 10 

if numero_c < 7: 
    numero_d = 7
elif numero_c < 4:
    numero_e = 2
else:
    numero_c = 5

print(f"numero_c: {numero_c}")
print(f"numeor_e: {numero_e}")
print(f"numeor_d: {numero_c}")

print(12 > 15) # False # ==, <, !=, <=
print(5 < 15000) # True # ==, >, >=, <=
print(120 != 120) # False # ==, >=, !=, <=
print(60 < 15) # False # ==, <, !=, >=
print(25.3421 == 25.3421) # True # ==, <, !=, <=

print()

#BUCLES: WHILE / FOR Y OPERADORES DE COMPARACION

numero_secreto = 13
numero_introducido = 0

while numero_secreto != numero_introducido:
    numero_secreto != numero_introducido
    numero_introducido = int(input("Introduce un numero: "))

print("¡Felicidades acertaste!")

frutas = ["manzana", "pera", "platano", "naranja"]
for fruta in frutas:
    print(fruta)

for numero_f in range(10):
    print(numero_f)

print()

#OPERADORES ARITMETICOS 

cantidad = 20
unidades = 6

#suma
total = cantidad + unidades
print(f"resultado de la suma: {total}")

#resta
resta = cantidad - unidades
print(f"resultado de la resta: {resta}")

#multiplicacion
multiplicacion = cantidad * unidades
print(f"resultado de la multiplicacion: {multiplicacion}")

#division
division = cantidad / unidades
print(f"resultado de la division: {division}")

#division entera
division_entera = cantidad // unidades
print(f"resultado de la division entera: {division_entera}")

#modulo
resto_division = cantidad % unidades
print(f"resultado de la division es: {resto_division}")

#potencia
potencia = cantidad ** 2
print(f"resultado de la potencia: {potencia}")