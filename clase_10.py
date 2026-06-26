#Crea un programa que pida al usuario N números y los guarde en una lista.
#Después, el programa debe mostrar por pantalla:
#La lista completa introducida
#La cantidad de elementos (len())
#La suma de todos los números (sum())
#El valor mínimo y el máximo (min(), max())
#La lista ordenada de menor a mayor (sorted())
#Los 3 primeros elementos usando slicing (lista[:3])
#Parte extra:
#Calcula la media y muestra el resultado redondeado (round()).
#Pide un número al usuario y muestra si está o no dentro de la lista (in).

lista_numeros = []
n = int(input("¿Cuántos números quieres insertar en la lista? "))

for i in range(n):
    valor = int(input(f"Introduce el número {i+1}: "))
    lista_numeros.append(valor)

#lista completa 
print(f"Lista completa:", (lista_numeros))

#cantidad de elementos
print(f"la lista tiene la cantidad de elementos:", {len(lista_numeros)})

#suma de todos los números
print(f"La suma de todos los números es:", {sum(lista_numeros)})

#valor mínimo y máximo
print(f"El valor mínimo es:", {min(lista_numeros)})
print(f"El valor máximo es:", {max(lista_numeros)})

#lista ordenada de menor a mayor
print(f"La lista ordenada de menor a mayor es:, {sorted(lista_numeros)}")

#los 3 primeros elementos usando slicing
print(f"Los 3 primeros elementos son:, {lista_numeros[:3]}")

#calcular la media y mostrar el resultado redondeado (round())
media = sum(lista_numeros) / len(lista_numeros)
print(f"La media es: {media}")

#pedir un número al usuario y mostrar si está o no dentro de la lista (in)
numero_buscar = int(input("Introduce un número a buscar"))
print(f"¿esta el número en la lista? {numero_buscar in lista_numeros}")