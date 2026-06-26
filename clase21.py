#Vamos a crear un programa con Programación Orientada a Objetos.
#1. Crea una clase llamada Coche
#2. La clase debe tener estas caracterís>cas del coche:
#• marca
#• modelo
#• logo de motor
#• caballos de potencia
#3. Crea una función dentro de la clase que muestre los datos del coche.
#4. Crea un objeto llamado coche1 con estos valores:
#- Ford - Focus - Diesel -
#180 5. Muestra la información del coche en pantalla.

class coche():
    marca=""
    modelo=""
    logo_de_motor=""
    caballos_de_potencia=0

    def __init__(self,marca, modelo, tipo_de_motor, caballos_de_potencia):
        print("Creando objeto Coche")
        self.modelo = modelo
        self.marca = marca
        self.tipo_de_motor = tipo_de_motor
        self.caballos_de_potencia = caballos_de_potencia


    #Creando el metodo mostrar para mostrar la informacion del coche
    def mostrar(self): #self es el objeto que se va a crear, es como una variable que se va a usar para mostrar los daots del coche
        print(self.marca)
        print(self.modelo)
        print(self.logo_de_motor)
        print(self.caballos_de_potencia)
        print()

'forma antigua'
#Creando el objeto coche1 y asignando los valores a sus atributos
#coche1 = coche()
#coche1.marca = "ford"
#coche1.modelo = "focus"                       
#coche1.logo_de_motor = "Diesel"
#coche1.caballos_de_potencia = 180

'nueva forma'
coche1 = coche("Ford","Focus", "Diesel", 180)
coche2= coche("Ferrari","288 GTO", "V8 biturbo", 400)
coche3 = coche("Toyota","mk4 Supra", "Yamaha", 280)
coche4 = coche("Porche","911 Gt3 rs", "Bóxer ", 525)
#Mostrando la informacion del coche1
coche1.mostrar()
coche2.mostrar()
coche3.mostrar()
coche4.mostrar()