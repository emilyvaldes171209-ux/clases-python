def saludar ():
    print("¡Hola! Bienvenidos al curso de python!")

saludar()


def duplica(num):
    x = num * 2
    return x

#print(x) ·ERROR no esta definida 
print(duplica(4))


#EJERCICIO
#Escribe un programa que muestre en la terminal un pequeño informe sobre varios empleados. Cada
#informe debe incluir el nombre, los apellidos y los años que esa persona lleva trabajando en la empresa. El
#mensaje debe seguir exactamente este formato: «La persona [Nombre] [Apellido] lleva [Años] años
#trabajando en nuestra empresa». Crea este informe para 5 empleados, utilizando datos inventados.

nombre = ["Roberto", "juan", "maria", "paco", "luis"]
apellido = ["García", "fernandez", "perez", "López", "Sánchez"]
años_empresa = [3, 5, 2, 1, 7]

for i in range(len(nombre)):
    print(f"La persona {nombre[i]} {apellido[i]} lleva {años_empresa[i]} años trabajando en nuestra empresa.")

#usando funciones 

def informe (nombre, apellido, años_empresa):
    print(f"La persona {nombre} {apellido} lleva {años_empresa} años trabajando en nuestra empresa.")

    for i in range(len(nombre)):
        informe (nombre[i], apellido[i], años_empresa[i])