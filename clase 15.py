#Tarea 1: DECIMAL A BINARIO 

def binary(num):
    result=""
    #Repaso de operadores: +, -, *, / (devuelve el cociente), % (devuelve el resto)
    while(num>0):
        resto=num%2
        num=num//2
        result=str(resto)+result
    print(result)
#Llamar a la funcion
binary(41)


#Tarea 2: BINARIO A DECIMAL 

def decimal(num):
#la variable dec almacena el numero decimal 
    dec = 0
#la variable i representa el exponente del 2 
    i = 0 
    while(num>0):
        mod=num%10
        num=num//10
        dec+=mod*(2**i)
        i+=1
    print(dec)
decimal(101001)


#Tarea 3: NUMEROS PRIMOS 

def is_prime_number(num):
    if num<=1:
        return False
    #bucle que comprueba que los numeros del 2 hasta el numero introducido (num) son primos o no 
    for i in range(2,num):
        #Si es divisible en i 
     if num%i==0:
         return False
    return True 
print(is_prime_number(4))

#Tarea 4: PALINDROMOS (ejemplo: 4554, son numeros que se leen igual de 
#   izquierda a derecha que de derecha a izquierda)
def is_palindrome(num):
    num_str =str(num)
    #num[::1] recorre el numero de atras hacia delante 
    if num_str == num_str [::-1]:
        #notacion f-string para que imprima variables por terminal
        print(f"{num} es palindromo")
    else:
        print(f"{num} no es palindromo")
is_palindrome(4554)

#Tarea 5:

def is_anagram(a, b):
    list_a = list(a)
    list_b = list(b)
    list_a.sort()
    list_b.sort()
    if list_a == list_b:
        print("Es anagrama")
    else:
        print("No es anagrama")
is_anagram("amor","roma")