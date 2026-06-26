#Crea una función que reciba los siguientes argumentos:
#- nombre (str)
#- edad (int)
#- altura_m (float)
#La función debe devolver un texto con el siguiente formato:
#"Juan, 20 años, 1.75 m de altura"

def datos_personales(nombre, edad, altura_m):
   return f"{nombre}, {edad} años, {altura_m} m de altura"
print(datos_personales("María", 20, 1.75))
print(datos_personales("Juan", 25, 1.80))


#Crea una función que solicite al usuario su nombre de usuario y
# su contraseña.
#La función debe devolver:
#• "Verdadero" si el usuario y la contraseña coinciden con los datos
# correctos.
#• "Falso" en cualquier otro caso.
#La función debe recibir como parámetros el usuario correcto y
# la contraseña correcta.

USUARIO_CORRECTO= "Raquel"
CONTRASENA_CORRECTA = "1234"

def log_in (usuario_correcto: str, contrasena_correcta: str) -> bool:
   
   usuario = input("introduce nombre: ")
   contrasenia = input("introduce contraseña: ")

   return usuario == usuario_correcto and contrasenia == contrasena_correcta

print(log_in(USUARIO_CORRECTO, CONTRASENA_CORRECTA)) 