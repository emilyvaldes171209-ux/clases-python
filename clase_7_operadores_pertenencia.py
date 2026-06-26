#operadores de pertencia 

#in 

texto = input ("introduce texto: ")

if 'a' in texto or 'd' in texto or 'f' in texto:
    print("El texto contiene al menos alguna de las letras indicadas")
else:
    print("El texto no contiene las letras indicadas")

#Ejemplo con listas

fruta = input("introduce una fruta: ")
listado_frutas = ["manzana", "banana", "pera", "naranja", "kiwi"]
if fruta in listado_frutas:
    print("La fruta está en el listado")
else:
    print("La fruta no está en el listado")

#not in
if "fresa" not in listado_frutas:
    print("La fresa no está disponible por ahora")



#BUCLE 
contador = 0
while contador < 5:
    print("Hola")
    contador += 1



