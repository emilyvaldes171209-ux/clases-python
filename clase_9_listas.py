calificaciones= [3, 5, 7,.8,6]

calificaciones = [
    3,
    4,
    7.8,
    6
]

print(calificaciones)

edades = [12, 15, 20]
nombre_alumnos = ["Emily", "Jorge", "Fabiana", "Ivan"]
x = [4, 5, 6] #ejemplo de nombrado incorrecto 

#listas homogeneas (todos iguales)
dias = [23, 12, 15]
print (dias)

#listas heterogeneas (diferentes tipos de datos )
datos_alumno = ["Emily", 15, True, 4,5]

for i in datos_alumno:
    print(type(i))
    print(i)

    #lista dentro de lista
lista_peliculas = ["star wars", 
                   "harri potter", 
                   "el señor de los anillos", 
                   "el hobbit", 
                   [8, 6], 
                   "matrix"]
print(lista_peliculas)

#Contador listas 
mi_lista = ["hola", "me", "llamo", "Emily"]
mi_lista2 = ["y", "estudio", "Python"]
mi_lista = mi_lista + mi_lista2

for i in mi_lista:
    print(i)

#creacion de listas a partir de variables 

numero1 = 6
numero2 = 9
lista_numeros = [numero1, numero2, 8, 4, 5]
print(lista_numeros)


#formas de organizar listas anidadas 

datos_alumnos = [
    ["Emily", "valdes", "Cuarto ESO", 15],
    ["Jorge", "fernandez", "tercero ESO", 13],
    ["Fabiana", "flores", "primero ESO", 11],
    ["Ivan", "mateo", "primero ESO", 12],
     ["Carlos", "lopez", "segundo ESO", 13] 
]


datos_alumnos = [
    ["Emily", "Carlos", "Fabiana", "Ivan"],
    ["valdes", "lopez", "flores", "mateo"],
    ["Cuarto ESO", "segundo ESO", "primero ESO", "primero ESO"],
    [15, 15, 15, 15]
]
print(datos_alumnos)

#Crea tres listas en Python e imprímelas en la terminal 
# para comprobar que se han creado correctamente:
#1. 2. 3. Primera lista: contiene 5 números aleatorios que se te ocurran.
#Segunda lista: contiene al menos 3 de tus juegos, películas
#  o canciones favoritas.
#Tercera lista: es una lista anidada que contiene 3 listas internas,
#  y cada una debe tener el nombre,
#apellido y edad de tres personas inventadas.

# Solución al ejercicio: crear y mostrar las tres listas
lista_numeros = [7, 2, 14, 9, 3]
lista_peliculas_favoritos = ["bojack horseman", "how to train your dragon", "Bohemian Rhapsody"]
lista_personas = [
    ["Ana", "García", 30],
    ["Luis", "Martín", 25],
    ["Sofía", "Ruiz", 22]
]

print("Primera lista (números):", lista_numeros)
print("Segunda lista (favoritos):", lista_peliculas_favoritos)
print("Tercera lista (personas):")
for persona in lista_personas:
    print(persona)


#los indices
lista_indices = ["hola", "me", "llamo", "Emily"]
print(lista_indices[0]) #hola
print(lista_indices[1]) #me
print(lista_indices[2]) #llamo
print(lista_indices[3]) #Emily

print()
print()

print(lista_indices[-1]) 
print(lista_indices[-2]) 
print(lista_indices[-3]) 
print(lista_indices[-4])

#start, stop, fin, 

numeros = [9, 1, 0, 2, 0, 3, 4, 5, 10, -1, 20, 32, -20, -3, -4]

#rango < inicio; fin) -> (2;8)
nueva_lista = numeros [2:8]
print(nueva_lista)


print(numeros[2:20])
print(numeros[10:3])
print(numeros[-13:-5])
print(numeros[:10])
print(numeros[5:])



# Crea un programa que pida al usuario N números y los guarde en una lista.
# Después, el programa debe mostrar por pantalla:
# - La lista completa introducida
# - La cantidad de elementos (len())
# - La suma de todos los números (sum())
# - El valor mínimo y el máximo (min(), max())
# - La lista ordenada de menor a mayor (sorted())
# - Los 3 primeros elementos usando slicing (lista[:3])
# Parte extra:
# - Calcula la media y muestra el resultado redondeado (round()).
# - Pide un número al usuario y muestra si está o no dentro de la lista (in).


numeros_usuario = []
cantidad = int(input("¿Cuántos números quieres introducir? "))

for i in range(cantidad):
    numero = int(input("Introduce un número: "))
    numeros_usuario.append(numero)

print("Lista completa:", numeros_usuario)
print("Cantidad de elementos:", len(numeros_usuario))
print("Suma de todos los números:", sum(numeros_usuario))
print("Valor mínimo:", min(numeros_usuario))
print("Valor máximo:", max(numeros_usuario))
print("Lista ordenada de menor a mayor:", sorted(numeros_usuario))
print("Los 3 primeros elementos:", numeros_usuario[:3])

# Parte extra
media = sum(numeros_usuario) / len(numeros_usuario)
print("Media:", round(media, 2))

numero_buscar = int(input("¿Qué número quieres buscar? "))
if numero_buscar in numeros_usuario:
    print("El número", numero_buscar, "está en la lista")
else:
    print("El número", numero_buscar, "no está en la lista")