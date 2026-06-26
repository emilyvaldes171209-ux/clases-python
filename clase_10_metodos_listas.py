#append() → Añade un elemento al final de la lista.
#insert() → Inserta un elemento en una posición específica.
#remove() → Elimina la primera aparición de un valor concreto.
#pop() → Elimina y devuelve un elemento por su índice (por defecto el úl>mo).
#index() → Devuelve la posición donde aparece un valor por primera vez.
#reverse() → Invierte el orden de los elementos de la lista.
#copy() → Crea y devuelve una copia independiente de la lista.
#clear() → Elimina todos los elementos de la lista (la deja vacía).


lista_lenguaje = ["Python", "Java", "C++", "JavaScript", "go"]

for i in lista_lenguaje:
    print(i)

print("---------------------------------------------------------")

#1. Añiadir elementos a la lista 
lista_lenguaje.append("Kotlin")
lista_lenguaje.append("Rust")

for i in lista_lenguaje:
    print(i)
print("---------------------------------------------------------")

#2. Insertar un elemento en una posición específica
lista_lenguaje.insert(2, "swift")

for i in lista_lenguaje:
    print(i)
print("---------------------------------------------------------")

#3. Eliminar la primera aparición de un valor concreto
lista_lenguaje.remove("Java")

for i in lista_lenguaje:
    print(i)

print("---------------------------------------------------------")
#4. Elimina y devuelve un elemento por su índice (por defecto el último)
eliminado = lista_lenguaje.pop(3)
print("Elemento eliminado:", eliminado)

for i in lista_lenguaje:
    print(i)

print("---------------------------------------------------------")

#5. Devuelve la posición donde aparece un valor por primera vez
posicion = lista_lenguaje.index("Go")
print("indice del lenguaje Go es:", posicion)

print("---------------------------------------------------------")

#6. Invierte el orden de los elementos de la lista
lista_lenguaje.reverse()

print("Ejemplo de reverse: ")
for i in lista_lenguaje:
    print(i)

print("---------------------------------------------------------")

#7. Crea y devuelve una copia independiente de la lista
copia_lista = lista_lenguaje.copy()

print("Ejemplo con Copy:")
for i in copia_lista:
    print(i)

print("---------------------------------------------------------")

#8. Elimina todos los elementos de la lista (la deja vacía)
lista_lenguaje.clear()

print("Ejemplo con Clear:")
for i in lista_lenguaje:
    print(i)