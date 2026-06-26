#funciones integradas

#len
palabra = "hola"
print(len(palabra)) 

#type
numero = 50
print(type(numero))

#range () genera una secuencia de numeros 

for numero in range(3):
    print(numero)


print()
print()
#int() float() str() bool()

print(int("2"))
print(float("7"))
print(str(6))
print(bool(0)) 

#sum() ---> suma los elementos iterable 
lista_numeros = [3, 5, 7, 8]
print(sum(lista_numeros))

#min() max() 
lista_numeros = [3, 5, 7, 8]
print(max(lista_numeros))
print(min(lista_numeros))

#sorted() ---> ordena los elementos de un iterable
lista_numeros = [3, 7, 9, 8, 5, 4]
print(sorted(lista_numeros))
print(sorted(lista_numeros, reverse=True))

#abs() ---> devuelve el valor absoluto de un numero 

print(abs(-10))

#round() ---> redondea un numero decimal al entero mas cercano
print(round(3.875657653243568790808987857, 3))

#filter() ---> filtra los elementos de un iterable que cumplen una condicion
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
pares= []

for numero in numeros:
    if numero % 2 == 0:
        pares.append(numero)

print(pares)

#Crea un programa que tenga tres números y:
#- Muestre cuál es el más grande.
#- Muestre cuál es el más pequeño.
#- Calcule la diferencia entre el mayor y el menor, pero usando abs() por si el resultado es negaCvo.
#- Finalmente, redondee la diferencia si Cene decimales.

