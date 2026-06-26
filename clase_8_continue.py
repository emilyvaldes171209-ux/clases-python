#Ejercicio: Inicio de sesión con PIN, año de nacimiento y contraseña

#Crea un programa que simule un inicio de sesión usando tres datos:

#Un PIN,

#El año de nacimiento,

#Y una contraseña.

#El programa debe repetirse hasta que los tres datos sean correctos.
#Si el usuario introduce algún dato incorrecto, el programa mostrará un mensaje de error y volverá
# a empezar desde el principio.

#Cuando los tres datos sean correctos, mostrará un mensaje de acceso correcto y terminará el bucle.

#el continue

PIN = "1234"
ANIO_NACIMIENTO = "2010"
CONTRASENIA = "contrasenia"

while True:
    pin = input("Introduce tu PIN: ")
    
    if pin != PIN:
        print("Acceso denegado")
        continue

    anio = input("Introduce tu año de nacimiento: ")
    if anio != ANIO_NACIMIENTO:
        print("Acceso denegado")
        continue
    
    contrasenia = input("Introduce tu contraseña: ")
    if contrasenia != CONTRASENIA:
        print("Acceso denegado")
        continue

    print("¡Has iniciado sesion en el sistema correctamente!")
    break