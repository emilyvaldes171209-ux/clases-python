for i in range(5):
    print(i)

#start, stop 
for i in range(5, 10):
    print(i)

#start, stop, step
for i in range(2, 20, 2):
    print(i)



for a in range (5):
    print(f"a = {a}")
    for b in range(20, 70, 10):
        print(f"b = {b}")


matriz = [
    [20, 30, 40, 50, 60],
    [20, 30, 40, 50, 60],
    [20, 30, 40, 50, 60],
    [20, 30, 40, 50, 60],
    [20, 30, 40, 50, 60]
]


#else con bucles for y while 

numero = int(input("introduce un numero:"))
for variable_auxiliar in range(numero):
        print(f"variable auxiliar = {variable_auxiliar}")
        if variable_auxiliar > 4:
            break
else:
    print("el bucle termino sin interrupcion")
