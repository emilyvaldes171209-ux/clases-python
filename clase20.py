#Crear un pequeño programa donde guardaremos información 
#de varias personas.
#Cada persona tendrá:
#• nombre
#• apellido
#• edad
#Después mostraremos en pantalla quién es adulto y quién no.

nombre1 = "Emily"
apellido1 = "Valdes"
edad1 = 20

nombre2 = "jorge"
apellido2 = "Fernandez"
edad2 = 18

nombre3 = "Ivan"
apellido3 = "Mateo"
edad3 = 14

print(nombre1, apellido1)
if edad1 >= 18:
    print(f"¨{nombre1} tienes {edad1} años eres mayor de edad")
else:
    print(f"¨{nombre1} tienes {edad1} años NO eres mayor de edad")

print(nombre2, apellido2)
if edad2 >= 18:
    print(f"¨{nombre2} tienes {edad2} años eres mayor de edad")
else:
    print(f"¨{nombre2} tienes {edad2} años NO eres mayor de edad")

print(nombre3, apellido3)
if edad3 >= 18:
    print(f"¨{nombre3} tienes {edad3} años eres mayor de edad")
else:
    print(f"¨{nombre3} tienes {edad3} años NO eres mayor de edad")