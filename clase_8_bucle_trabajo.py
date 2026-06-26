#Crea un programa que imprima tu edad en años naturales consecuFvos desde tu fecha de nacimiento
#hasta hoy.
#El programa debe usar:
# una variable edad, y
# un bucle for con la función range().

edad = 15

for i in range(edad + 1):
    print(i)
    anio = 2025 - edad + i 
    print(f"En el año {anio} tendré {i} años.")



#Rellena las llamadas a la función range() para obtener los números indicados en los comentarios.
#Utiliza la versión más corta posible de range.
#Puedes probar tu solución utilizando un bucle for como en el ejemplo anterior.
# 0, 1, 2, 3, 4  
range(5)

# 0, 1, 2, 3, 4, 5, 6, 7, 8, 9  
range(10)

# 5, 6, 7, 8, 9, 10, 11, 12  
range(5, 13)

# -5, -4, -3  
range(-5, -2)

# 2, 4, 6, 8, 10  
range(2, 11, 2)

# 0, 5, 10, 15  
range(0, 16, 5)

# -9, -6, -3, 0, 3  
range(-9, 4, 3)

# -100, -25, 50, 125 
range(-100, 126, 75)

print()
print()


#Crea un programa que imprima la tabla de multiplicar del 1 al 10, en forma de cuadrícula.
#Utiliza dos bucles for anidados para recorrer las filas y las columnas.

#Además, emplea el método str(número).center(n) para centrar el texto de cada número y alinear 
#correctamente la tabla.

for a in range(1, 11):
    linea = ""
    for b in range(1, 11):
        linea +=str(a * b).center(4) + " | "
    print(linea)