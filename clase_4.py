#operadores de asignacion
# ==: es comparar
#asignacion simple
x = 5 
print(x)
print(f"El resultado es {x}")
print (f"el resultado de {x}")

cantidad = 30
unidades = 6 

suma = cantidad + unidades
print(f"El resultado de la suma es: {suma}")

#+= suma y asigna 
x = 5
x += 3 # x = x + 3
print(x)

#-= resta y asigna
x = 6
x -=4 # x = x - 4
print(x)

#*= multiplica y asigna
x = 9
x *=  4     # x = x * 4
print(x)

#/= divide y asigna
x = 9
x /= 3      # x = x / 3
print(x)

print()

print(" n ===========cadenas===========")

#asignacion simple
nombre = "Emily"
print(f"Mi nomre es {nombre}")
print(f'Mi nombre es {nombre}')
print(nombre)

#+= concatenacion de texto 
nombre = "Raquel"
primer_apellido = "lopez"
segundo_apellido = "Borreguero"

nombre += primer_apellido 
print(nombre)

nombre += primer_apellido + " " +  segundo_apellido
print(nombre)

# =
risas = "ja"
risas *=6
print(risas)