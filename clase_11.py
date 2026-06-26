#parametros por posicion 
def resta (numero_1, numeor_2):
    print (numero_1 - numeor_2)
resta(10,5)
resta(5,10)

#·parametros por nombre
def saludo (nombre, veces):
    for i in range (veces):
        print (f"Hola {nombre}")
    pass

saludo(nombre="Rachel", veces=3)

print()
print()

#valores prederterminados
def saludo (nombre="amigo"):
    print (f"Hola {nombre}")
    
saludo()











